#!/usr/bin/env python3
# Derived from the author's generated client. AgentTask replaced its HTTP transport
# with files the user supplies (local_data_reader.py).
"""
Local data client for Pair Trade Screener

Answers the skill's dataset requests from files the user supplies.

Features:
- Reads CSV or JSON files; makes no network request
- Session caching for duplicate requests
- Pair screener and unbounded historical transport adapters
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

            if endpoint_key == "historical":
                issue = self._pair_history_issue(data, symbols_str)
                if issue:
                    self._last_error = issue
                    # A shaped 200 response is a response-contract problem for
                    # this symbol, not a provider outage: do not count it.
                    self._last_failure_kind = "response_contract"
                    self._warn_fallback(base_url, is_last, issue)
                    if is_last:
                        print(f"ERROR: Invalid historical response ({issue})", file=sys.stderr)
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

    # Pair-trade adapters retain latest-N-row semantics for sparse/delisted
    # symbols: fetch available history without a current-date window.
    #
    # Price basis: `/stable/historical-price-eod/full` serves dividend-unadjusted
    # `close` (no `adjClose`). Pair statistics need dividend-adjusted prices, so
    # the dividend-adjusted endpoint is tried first and the legacy path is only a
    # fallback. Every result carries `price_basis`:
    #   "dividend_adjusted" - dedicated dividend-adjusted endpoint (adjClose)
    #   "adj_close"         - provider-supplied adjClose on the fallback path
    #   "close"             - raw close; NOT dividend-adjusted (warned once per symbol)
    _PAIR_ADJUSTED_URL = (
        "local://data/historical-price-eod/dividend-adjusted"
    )
    _pair_window = None  # rows the caller will use; bounds history validation
    _pair_warned_unadjusted = None

    def fetch_pair_history(
        self, symbol: str, lookback_days: Optional[int] = None
    ) -> Optional[dict]:
        self._pair_window = lookback_days if lookback_days and lookback_days > 0 else None
        try:
            adjusted_passed_over = self._PAIR_ADJUSTED_URL in self._disabled_endpoints
            data = self._fetch_pair_adjusted(symbol)
            if data is None and not self.rate_limit_reached:
                data = self._request_with_fallback("historical", symbol)
                if data:
                    data["price_basis"] = self._pair_price_basis(data["historical"])
                elif adjusted_passed_over and not self.rate_limit_reached:
                    # The whole chain failed and the breaker passed over its first link.
                    self._note_skipped_symbol(self._PAIR_ADJUSTED_URL, symbol)
        finally:
            self._pair_window = None
        if data and data.get("price_basis") == "close":
            if self._pair_warned_unadjusted is None:
                self._pair_warned_unadjusted = set()
            if symbol not in self._pair_warned_unadjusted:
                self._pair_warned_unadjusted.add(symbol)
                print(
                    f"WARN: {symbol}: using raw close prices that are NOT dividend-adjusted "
                    "(dividend-adjusted history unavailable); hedge ratios and half-lives "
                    "may be distorted",
                    file=sys.stderr,
                )
        return data

    def _fetch_pair_adjusted(self, symbol: str) -> Optional[dict]:
        """Dividend-adjusted history, or None so the caller can fall back."""
        url = self._PAIR_ADJUSTED_URL
        if url in self._disabled_endpoints:
            # Do not report a skip: the caller falls back to the raw endpoint.
            return None
        raw = self._rate_limited_get(url, {"symbol": symbol}, quiet=True)
        if self.rate_limit_reached:
            return None  # quota is spent: fail fast, do not count against the endpoint
        rows, reason = self._pair_adjusted_rows(raw, symbol)
        if rows is None:
            reason = self._last_error or reason
            if self._failure_kind_counts_toward_breaker():
                self._record_endpoint_failure(url)
            elif raw is not None:
                # Shaped and empty 200 bodies are per-symbol contract problems.
                self._last_failure_kind = "response_contract"
            print(
                f"WARN: {url} unusable for {symbol} ({reason}); falling back to the legacy endpoint",
                file=sys.stderr,
            )
            return None
        self._endpoint_failures[url] = 0
        return {"symbol": symbol, "historical": rows, "price_basis": "dividend_adjusted"}

    def _pair_adjusted_rows(self, raw, symbol: str):
        """Return (rows, None) from a flat dividend-adjusted list, else (None, reason)."""
        if not isinstance(raw, list) or not raw:
            return None, "empty or non-list response"
        target = symbol.replace("-", ".")
        rows = []
        for row in raw:
            if not isinstance(row, dict):
                return None, "row is not an object"
            row_symbol = row.get("symbol")
            if row_symbol is not None and (
                not isinstance(row_symbol, str) or row_symbol.replace("-", ".") != target
            ):
                return None, "response symbol mismatch"
            in_window = self._pair_window is None or len(rows) < self._pair_window
            day, value = row.get("date"), row.get("adjClose")
            # Positive only: consumers read `adjClose or close`, and these rows carry
            # no close, so a zero here would raise at the consumer.
            if not (self._pair_valid_date(day) and self._pair_valid_price(value) and value > 0):
                if in_window:
                    return None, "invalid date or adjClose in requested window"
                continue  # rows beyond the requested window are never used
            rows.append({"date": day, "adjClose": value})
        if not rows:
            return None, "no usable rows"
        return rows, None

    def _pair_price_basis(self, rows) -> str:
        """'adj_close' only when every row the caller will use carries adjClose."""
        used = rows[: self._pair_window] if self._pair_window else rows
        if used and all(isinstance(r, dict) and r.get("adjClose") for r in used):
            return "adj_close"
        return "close"

    def fetch_pair_screener_rows(self, params: dict) -> Optional[list]:
        """Stable-only company screener; rows without a usable symbol are dropped."""
        data = self._rate_limited_get(
            "local://data/company-screener", params=dict(params)
        )
        if isinstance(data, list):
            rows = [
                row
                for row in data
                if isinstance(row, dict)
                and isinstance(row.get("symbol"), str)
                and row["symbol"].strip()
            ]
            if len(rows) != len(data):
                print(
                    f"WARN: dropped {len(data) - len(rows)} screener row(s) without a usable symbol",
                    file=sys.stderr,
                )
            return rows
        if data is not None:
            self._last_error = "unexpected screener response shape"
            print("ERROR: local data returned an unexpected screener response shape", file=sys.stderr)
        return None

    @staticmethod
    def _pair_valid_date(day) -> bool:
        """Accept YYYY-MM-DD, optionally followed by ' HH:MM:SS'."""
        if not isinstance(day, str):
            return False
        for fmt in ("%Y-%m-%d", "%Y-%m-%d %H:%M:%S"):
            try:
                parsed = datetime.strptime(day, fmt)
            except ValueError:
                continue
            return parsed.strftime(fmt) == day
        return False

    @staticmethod
    def _pair_valid_price(value) -> bool:
        import math

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return False
        try:
            return math.isfinite(value)
        except OverflowError:
            return False

    def _pair_history_issue(self, data, symbol: str) -> Optional[str]:
        """Validate this target's requested window before shared normalization runs."""
        if isinstance(data, list):
            histories = [data]
        elif isinstance(data, dict):
            if data.get("symbol") is not None and not isinstance(data["symbol"], str):
                return "non-string response symbol"
            response_symbol = data.get("symbol")
            if response_symbol and response_symbol.replace("-", ".") != symbol.replace("-", "."):
                return "response symbol mismatch"
            if "historical" in data:
                histories = [data["historical"]]
            elif "historicalStockList" in data:
                entries = data["historicalStockList"]
                if not isinstance(entries, list):
                    return "historicalStockList is not a list"
                histories = []
                for entry in entries:
                    if not isinstance(entry, dict) or not isinstance(entry.get("symbol"), str):
                        return "invalid historicalStockList entry"
                    if entry["symbol"].replace("-", ".") == symbol.replace("-", "."):
                        histories.append(entry.get("historical", []))
            else:
                return "missing historical rows"
        else:
            return "unexpected historical response shape"
        for history in histories:
            if not isinstance(history, list):
                return "historical rows are not a list"
            # Rows are newest first. Row structure is checked everywhere because the
            # shared normalizer reads every row. Date and price are checked only for
            # the rows the caller will use: flat responses are filtered to the target
            # before the window applies, so foreign rows must not consume it.
            used = 0
            target = symbol.replace("-", ".")
            for row in history:
                if not isinstance(row, dict):
                    return "historical row is not an object"
                if row.get("symbol") is not None and not isinstance(row["symbol"], str):
                    return "non-string historical row symbol"
                if (
                    isinstance(data, list)
                    and row.get("symbol")
                    and row["symbol"].replace("-", ".") != target
                ):
                    continue
                if self._pair_window and used >= self._pair_window:
                    continue
                used += 1
                if not self._pair_valid_date(row.get("date")):
                    return "invalid historical date"
                if not self._pair_valid_price(row.get("adjClose") or row.get("close")):
                    return "invalid historical price"
        return None

    def get_historical_prices(self, symbol: str, days: int = 730) -> Optional[dict]:
        """Fetch historical daily OHLCV data.

        Args:
            symbol: Stock symbol
            days: Number of trading days to fetch

        Returns:
            Dict with 'symbol' and 'historical' keys, where 'historical' is a
            list of price dicts (most-recent-first) with: date, open, high, low,
            close, adjClose, volume
        """
        cache_key = f"prices_{symbol}_{days}"
        if cache_key in self.cache:
            return self.cache[cache_key]

        data = self._request_with_fallback("historical", symbol, {"timeseries": days})
        if data:
            self.cache[cache_key] = data
        return data

    def get_api_stats(self) -> dict:
        """Return file reads statistics."""
        return {
            "cache_entries": len(self.cache),
            "api_calls_made": self.api_calls_made,
            "rate_limit_reached": self.rate_limit_reached,
        }
