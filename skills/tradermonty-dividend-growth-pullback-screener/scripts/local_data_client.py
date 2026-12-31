#!/usr/bin/env python3
# Derived from the author's generated client. AgentTask replaced its HTTP transport
# with files the user supplies (local_data_reader.py).
"""
Local data client for dividend-growth-pullback-screener

Answers the skill's dataset requests from files the user supplies.

Features:
- Reads CSV or JSON files; makes no network request
- Session caching for duplicate requests
- Stable-only dividend/value routing and response aliases
"""

import os
import re
import sys
import time
from datetime import datetime, timedelta
from typing import Optional
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from local_data_reader import read_dataset

# Mirror of scripts/provider_contracts.py::redact_url (clients are standalone).
# Requires a `?`/`&` prefix, so this masks apikey=/data_dir= in URL query
# strings, not a rendered params dict (unreachable today: only
# RequestException text -- which can embed the full request URL -- is
# ever printed here, never a bare params repr()).
_APIKEY_RE = re.compile(r"([?&](?:apikey)=)[^&\s]+", re.IGNORECASE)


def _redact_key(text: str) -> str:
    """Mask apikey=/data_dir= query values so stderr never carries the key."""
    return _APIKEY_RE.sub(r"\1REDACTED", str(text))


# --- local data endpoint fallback: stable (new users) -> v3 (legacy users) ---


def _et_today(now=None):
    """America/New_York calendar date for provider query windows (issue #427).

    An explicit aware ``now`` wins (deterministic runs/tests); otherwise the
    current instant is converted to America/New_York. ``now`` must be
    timezone-aware when supplied. Fail-closed: missing TZ data raises
    RuntimeError naming the tzdata requirement instead of silently falling
    back to the runner's local clock.
    """
    try:
        tz = ZoneInfo("America/New_York")
    except ZoneInfoNotFoundError as exc:
        raise RuntimeError("America/New_York timezone data is missing; pip install tzdata") from exc
    if now is not None:
        if now.tzinfo is None:
            raise ValueError("now must be timezone-aware")
        return now.astimezone(tz).date()
    return datetime.now(tz).date()


def _stable_hist_url(base, symbols_str, params):
    """stable/historical-price-eod/full?symbol=^GSPC&from=...&to=..."""
    params["symbol"] = symbols_str
    # New stable EOD endpoint ignores `timeseries`; convert to from/to range
    # to bound the payload. Use 2x calendar days to cover N trading days
    # (trading-day/calendar-day ratio ~252/365 ~0.69, so *2 leaves headroom).
    days = params.pop("timeseries", None)
    if days is not None:
        today = _et_today()
        params["from"] = (today - timedelta(days=int(days) * 2)).isoformat()
        params["to"] = today.isoformat()
    return base, params


def _v3_hist_url(base, symbols_str, params):
    """api/v3/historical-price-full/^GSPC?timeseries=80"""
    return f"{base}/{symbols_str}", params


_ENDPOINTS = {
    "historical": [
        ("local://data/historical-price-eod/full", _stable_hist_url),
    ],
}


def _normalize_eod_flat_list(data, symbols_str: str, limit: Optional[int] = None):
    """Convert stable/historical-price-eod/full flat list to v3-compatible dict.

    Input  : [{"symbol": "SPY", "date": "...", "open": ..., ...}, ...]
    Output : {"symbol": "SPY", "historical": [{"date": ..., "open": ..., ...}, ...]}

    Returns the input unchanged if not a list (passthrough for v3 dict /
    historicalStockList responses). Returns None when no row matches the
    requested symbol; the caller will record the failure and try the next
    endpoint.

    If `limit` is provided (the original `timeseries=N` request), the
    `historical` list is truncated to the first `limit` entries. The new
    EOD endpoint ignores `timeseries` and returns the full available history,
    so the caller's date-range bounding plus this truncation together preserve
    the legacy "most-recent N rows" contract. Truncation assumes descending
    date order, which local_data_reader.py provides (it sorts newest first).

    Note: empty list ``[]`` does not reach this normalizer because the caller's
    ``if not data: continue`` falsy check handles it earlier in
    ``_request_with_fallback``.
    """
    if not isinstance(data, list):
        return data
    if not data:
        return None
    norm_target = symbols_str.replace("-", ".")
    matched_symbol = None
    historical = []
    for row in data:
        if not isinstance(row, dict):
            continue
        # Be permissive: single-symbol endpoint may omit per-row "symbol".
        # Treat missing symbol as belonging to the requested symbols_str.
        row_sym = row.get("symbol") or symbols_str
        if row_sym.replace("-", ".") != norm_target:
            continue
        matched_symbol = matched_symbol or row_sym
        historical.append({k: v for k, v in row.items() if k != "symbol"})
    if not historical:
        return None
    if limit is not None and limit > 0:
        historical = historical[:limit]
    return {"symbol": matched_symbol or symbols_str, "historical": historical}


class _NoSession:
    """Stands in for the HTTP session of the original client."""

    def close(self) -> None:
        return None


class LocalDataClient:
    """Reads market data files supplied by the user; makes no network request."""

    BASE_URL = "local://legacy/api/v3"
    RATE_LIMIT_DELAY = 0.3  # 300ms between requests

    _ENDPOINT_FAILURE_THRESHOLD = 3  # disable endpoint after N consecutive failures
    STABLE_URL = "local://data"

    def __init__(self, data_dir: Optional[str] = None):
        self.data_dir = (data_dir or os.getenv("MARKET_DATA_DIR") or "").strip()
        if self.data_dir and not os.path.isdir(os.path.expanduser(self.data_dir)):
            raise ValueError("Market data folder not found. Pass an existing folder.")
        self.data_dir = os.path.expanduser(self.data_dir)
        if not self.data_dir:
            raise ValueError(
                "market data folder required. Set MARKET_DATA_DIR environment variable "
                "or pass data_dir parameter."
            )
        self.session = _NoSession()
        self.timeout = 30
        self.cache: dict = {}
        self.last_call_time: float = 0
        self.rate_limit_reached = False
        self.retry_count = 0
        self.max_retries = 1
        self.api_calls_made = 0
        # Circuit breaker: track consecutive failures per endpoint URL prefix
        self._endpoint_failures: dict[str, int] = {}
        self._disabled_endpoints: set[str] = set()
        # Most recent transport-level failure reason; set by _rate_limited_get
        # so _request_with_fallback can surface suppressed errors even when
        # an endpoint was called with quiet=True.
        self._last_error: Optional[str] = None
        # Class of the most recent failure, so the endpoint breaker can
        # count provider outages only, not per-symbol client errors.
        self._last_failure_kind: Optional[str] = None
        # Symbols skipped because no remaining endpoint could serve them.
        self._skipped_symbols: list[str] = []

    def _redact_secret(self, text) -> str:
        """No credential exists in this copy; kept so callers need no change."""
        return str(text)

    def _rate_limited_get(
        self,
        url: str,
        params: Optional[dict] = None,
        quiet: bool = False,
        **_ignored,
    ) -> Optional[dict]:
        """Answer one dataset request from the user's files (AgentTask patch: no network)."""
        self._last_error = None
        self._last_failure_kind = None
        self.api_calls_made = getattr(self, "api_calls_made", 0) + 1  # counts file reads
        data, error = read_dataset(self.data_dir, url, params)
        if error is not None:
            self._last_error = error
            self._last_failure_kind = "missing_file"
            if not quiet:
                print(f"ERROR: {error}", file=sys.stderr)
            return None
        return data

    def _request_with_fallback(self, endpoint_key, symbols_str, extra_params=None):
        """Try stable endpoint first, fall back to v3 for legacy users.

        Returns parsed JSON in v3-compatible shape, or None if all fail.
        Non-last endpoints are called with quiet=True so the user isn't
        alarmed by an expected stable failure when v3 will catch it — but
        when a non-last endpoint DOES fail, a WARN line is emitted explaining
        why we're falling back. Otherwise users only see the (often misleading)
        last-endpoint error and have no clue what really went wrong.
        """
        params = dict(extra_params) if extra_params else {}
        endpoints = _ENDPOINTS[endpoint_key]
        is_single = "," not in symbols_str

        passed_over: list[str] = []
        for i, (base_url, url_builder) in enumerate(endpoints):
            # Circuit breaker: skip endpoints with too many consecutive failures.
            # Do not report the symbol yet: a later endpoint may still serve it.
            if base_url in self._disabled_endpoints:
                passed_over.append(base_url)
                continue

            url, final_params = url_builder(base_url, symbols_str, dict(params))
            is_last = i == len(endpoints) - 1
            data = self._rate_limited_get(url, final_params, quiet=not is_last)
            if not data:  # falsy (None, [], {}) — try next endpoint
                if data is None:
                    if self._failure_kind_counts_toward_breaker():
                        self._record_endpoint_failure(base_url)
                else:
                    self._endpoint_failures[base_url] = 0
                self._warn_fallback(base_url, is_last, self._last_error)
                continue

            # Normalize new stable EOD flat-list shape to v3-compatible dict.
            # No-op for v3 dict / historicalStockList responses.
            # `timeseries` (original request) is passed as `limit` so the
            # EOD endpoint's full-history response is truncated to the
            # legacy "most-recent N rows" contract.
            if endpoint_key == "historical":
                limit = params.get("timeseries") if isinstance(params, dict) else None
                data = _normalize_eod_flat_list(data, symbols_str, limit=limit)
                if not data:
                    self._last_failure_kind = "response_contract"
                    self._warn_fallback(
                        base_url,
                        is_last,
                        f"response had no rows matching '{symbols_str}'",
                    )
                    continue

            # Shape validation: reject truthy-but-wrong-shape responses
            valid = True
            shape_issue: Optional[str] = None
            if endpoint_key == "historical":
                if not isinstance(data, dict):
                    valid = False
                    shape_issue = "expected dict"
                elif "historicalStockList" in data:
                    # stable batch format -> v3 single format (exact match only)
                    norm = symbols_str.replace("-", ".")
                    found = None
                    for entry in data["historicalStockList"]:
                        if entry.get("symbol", "").replace("-", ".") == norm:
                            found = {
                                "symbol": entry.get("symbol"),
                                "historical": entry.get("historical", []),
                            }
                            break
                    if found:
                        self._endpoint_failures[base_url] = 0
                        return found
                    valid = False
                    shape_issue = f"'{symbols_str}' not in historicalStockList"
                elif "historical" not in data:
                    valid = False
                    shape_issue = "missing 'historical' key"
                elif is_single and data.get("symbol"):
                    if data["symbol"].replace("-", ".") != symbols_str.replace("-", "."):
                        valid = False
                        shape_issue = (
                            f"response symbol '{data['symbol']}' != requested '{symbols_str}'"
                        )

            if valid:
                self._endpoint_failures[base_url] = 0
                return data
            # Wrong shape or wrong symbol on a 200 is a per-call response
            # contract failure, not a provider outage: do not count it.
            self._last_failure_kind = "response_contract"
            self._warn_fallback(base_url, is_last, shape_issue or "unexpected response shape")
        # A request that ended on the rate limit was not refused by the breaker.
        if passed_over and not self.rate_limit_reached:
            for skipped_url in passed_over:
                self._note_skipped_symbol(skipped_url, symbols_str)
        return None

    def _warn_fallback(self, base_url: str, is_last: bool, reason: Optional[str]) -> None:
        """Emit a WARN line so users see why a non-last endpoint failed and the
        client is falling back. No-op when the failing endpoint is the last one
        (its error was already printed by _rate_limited_get with quiet=False)."""
        if is_last or not reason:
            return
        print(
            f"WARN: {base_url} failed ({reason}); falling back to next endpoint",
            file=sys.stderr,
        )

    def _record_endpoint_failure(self, base_url: str) -> None:
        """Track consecutive failures and disable endpoint after threshold."""
        failures = self._endpoint_failures.get(base_url, 0) + 1
        self._endpoint_failures[base_url] = failures
        if failures >= self._ENDPOINT_FAILURE_THRESHOLD:
            self._disabled_endpoints.add(base_url)

    def _failure_kind_counts_toward_breaker(self) -> bool:
        """Return True when the last failure is a provider-level outage.

        A 4xx for an unknown or delisted ticker, or a malformed body, is
        a per-symbol client error. Counting it would disable the endpoint
        for the rest of the run and silently drop every later symbol.
        """
        return self._last_failure_kind in {"transport", "http_429", "http_5xx"}

    def _note_skipped_symbol(self, base_url: str, symbols_str: str) -> None:
        """Report a symbol skipped because its endpoint is disabled."""
        entry = f"{base_url}:{symbols_str}"
        if entry not in self._skipped_symbols:
            self._skipped_symbols.append(entry)
            print(
                f"WARN: {base_url} disabled after repeated failures; skipping {symbols_str}",
                file=sys.stderr,
            )

    def get_endpoint_report(self) -> dict:
        """Return endpoint breaker state and the skipped-symbol report."""
        return {
            "failures": dict(self._endpoint_failures),
            "disabled_endpoints": sorted(self._disabled_endpoints),
            "skipped_symbols": list(self._skipped_symbols),
            "last_failure_kind": self._last_failure_kind,
        }

    def _request(self, url: str, params: dict, quiet: bool = False):
        """Compatibility entry point; HTTP/retry/redaction stays in the shared core."""
        return self._rate_limited_get(url, params=params, quiet=quiet)

    def _get(self, endpoint: str, params: Optional[dict] = None):
        """Route the dividend callers' existing names to supported stable endpoints."""
        if self.rate_limit_reached:
            return None
        query = dict(params or {})
        is_dividend = endpoint.startswith("historical-price-full/stock_dividend/")
        if is_dividend:
            name = "dividends"
            query["symbol"] = endpoint.rsplit("/", 1)[-1]
        elif endpoint == "stock-screener":
            name = "company-screener"
        else:
            name, separator, symbol = endpoint.partition("/")
            if separator:
                query["symbol"] = symbol
        allowed = {
            "company-screener",
            "income-statement",
            "balance-sheet-statement",
            "cash-flow-statement",
            "key-metrics",
            "ratios",
            "profile",
            "quote",
            "dividends",
        }
        if name not in allowed:
            # Endpoint strings are internal, but never interpolate an unknown
            # caller value into the URL or error text.
            print("ERROR: Unsupported dividend client endpoint", file=sys.stderr)
            return None
        data = self._request(f"{self.STABLE_URL}/{name}", query)
        if data is None:
            return None
        return self._normalize(endpoint, data)

    @staticmethod
    def _normalize(endpoint: str, data):
        """Keep legacy reader aliases without changing provider scale or sign."""
        if data is None:
            return None
        if endpoint.startswith("historical-price-full/stock_dividend/"):
            return {"historical": data} if isinstance(data, list) else data
        name = endpoint.partition("/")[0]
        if isinstance(data, list):
            for record in data:
                if not isinstance(record, dict):
                    continue
                if name == "key-metrics" and "roe" not in record and "returnOnEquity" in record:
                    record["roe"] = record["returnOnEquity"]
                if (
                    name == "cash-flow-statement"
                    and "dividendsPaid" not in record
                    and "netDividendsPaid" in record
                ):
                    record["dividendsPaid"] = record["netDividendsPaid"]
        return data

    def get_dividend_prices(self, symbol: str, days: int = 30) -> Optional[list[dict]]:
        """Most-recent-first history for the dividend adapters; no retired v3 retry."""
        url = f"{self.STABLE_URL}/historical-price-eod/full"
        if url in self._disabled_endpoints:
            # No fallback exists here, so the breaker alone refused the symbol; a
            # request that ended on the rate limit was not refused by the breaker.
            if not self.rate_limit_reached:
                self._note_skipped_symbol(url, symbol)
            return None
        today = _et_today()
        data = self._request(
            url,
            {
                "symbol": symbol,
                "from": (today - timedelta(days=days * 2 + 10)).isoformat(),
                "to": today.isoformat(),
            },
        )
        if isinstance(data, list) and data:
            self._endpoint_failures[url] = 0
            return data[:days]
        if self._failure_kind_counts_toward_breaker():
            self._record_endpoint_failure(url)
        elif data is not None:
            # Empty or malformed 200 bodies are per-symbol response problems.
            self._last_failure_kind = "response_contract"
        return None

    def get_historical_prices(self, symbol: str, days: int = 30) -> Optional[list[dict]]:
        """Fetch historical daily OHLCV data for a symbol.

        Args:
            symbol: Ticker symbol
            days: Number of trading days to fetch (default: 30)

        Returns:
            List of price dicts (most-recent-first) or None on failure.
        """
        cache_key = f"prices_{symbol}_{days}"
        if cache_key in self.cache:
            return self.cache[cache_key]

        data = self._request_with_fallback("historical", symbol, {"timeseries": days})
        if data and "historical" in data:
            result = data["historical"]
            self.cache[cache_key] = result
            return result
        return None

    def get_api_stats(self) -> dict:
        """Return file reads statistics."""
        return {
            "cache_entries": len(self.cache),
            "api_calls_made": self.api_calls_made,
            "rate_limit_reached": self.rate_limit_reached,
        }
