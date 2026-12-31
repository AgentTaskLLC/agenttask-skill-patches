#!/usr/bin/env python3
# Derived from the author's generated client. AgentTask replaced its HTTP transport
# with files the user supplies (local_data_reader.py).
"""
Local data client for Market Top Detector

Reads user-supplied data files
for market top detection analysis.

Features:
- Reads CSV or JSON files; tries the optional yfinance package when one is missing
- Session caching for duplicate requests
- Batch quote support for ETF baskets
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


def _stable_quote_url(base, symbols_str, params):
    """stable/quote?symbol=^GSPC"""
    params["symbol"] = symbols_str
    return base, params


def _v3_quote_url(base, symbols_str, params):
    """api/v3/quote/^GSPC"""
    return f"{base}/{symbols_str}", params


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
    "quote": [
        ("local://data/quote", _stable_quote_url),
    ],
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


def _has_usable_history(data) -> bool:
    """True only when `data` is a dict carrying a non-empty `historical` list.

    A dict with an empty `historical` list (e.g. an index/ETF unavailable on the
    caller's data source) is treated as unusable so the caller can fall back to
    yfinance instead of caching an empty result.
    """
    return bool(
        isinstance(data, dict) and isinstance(data.get("historical"), list) and data["historical"]
    )


class _NoSession:
    """Stands in for the HTTP session of the original client."""

    def close(self) -> None:
        return None


class LocalDataClient:
    """Reads market data files supplied by the user; falls back to the optional yfinance package."""

    BASE_URL = "local://legacy/api/v3"
    RATE_LIMIT_DELAY = 0.3  # 300ms between requests

    _ENDPOINT_FAILURE_THRESHOLD = 3  # disable endpoint after N consecutive failures

    def _redact_secret(self, text) -> str:
        """No credential exists in this copy; kept so callers need no change."""
        return str(text)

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
        self.cache = {}
        self.last_call_time = 0
        self.rate_limit_reached = False
        self.retry_count = 0
        self.max_retries = 1
        self.api_calls_made = 0
        # Circuit breaker: track consecutive failures per endpoint URL prefix
        self._endpoint_failures: dict[str, int] = {}
        self._disabled_endpoints: set[str] = set()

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
        Non-last endpoints use quiet=True to suppress expected 403 stderr.
        """
        params = dict(extra_params) if extra_params else {}
        endpoints = _ENDPOINTS[endpoint_key]
        is_single = "," not in symbols_str

        for i, (base_url, url_builder) in enumerate(endpoints):
            # Circuit breaker: skip endpoints with too many consecutive failures
            if base_url in self._disabled_endpoints:
                continue

            url, final_params = url_builder(base_url, symbols_str, dict(params))
            is_last = i == len(endpoints) - 1
            data = self._rate_limited_get(url, final_params, quiet=not is_last)
            if not data:  # falsy (None, [], {}) — try next endpoint
                self._record_endpoint_failure(base_url)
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
                    self._record_endpoint_failure(base_url)
                    continue

            # Shape validation: reject truthy-but-wrong-shape responses
            valid = True
            if endpoint_key == "quote":
                if not isinstance(data, list) or len(data) == 0:
                    valid = False
                elif is_single and not any(
                    q.get("symbol", "").replace("-", ".") == symbols_str.replace("-", ".")
                    for q in data
                ):
                    valid = False

            if endpoint_key == "historical":
                if not isinstance(data, dict):
                    valid = False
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
                elif "historical" not in data:
                    valid = False
                elif is_single and data.get("symbol"):
                    if data["symbol"].replace("-", ".") != symbols_str.replace("-", "."):
                        valid = False

            if valid:
                self._endpoint_failures[base_url] = 0
                return data
            self._record_endpoint_failure(base_url)
        return None

    def _record_endpoint_failure(self, base_url: str) -> None:
        """Track consecutive failures and disable endpoint after threshold."""
        failures = self._endpoint_failures.get(base_url, 0) + 1
        self._endpoint_failures[base_url] = failures
        if failures >= self._ENDPOINT_FAILURE_THRESHOLD:
            self._disabled_endpoints.add(base_url)

    def get_quote(self, symbols: str) -> Optional[list[dict]]:
        """Fetch real-time quote data for one or more symbols (comma-separated).

        Falls back to a yfinance-derived quote when local data returns nothing (e.g. an
        index like ^GSPC/^VIX gated behind a paid data source). Fallback is
        single-symbol only — comma lists are left to local data.
        """
        cache_key = f"quote_{symbols}"
        if cache_key in self.cache:
            return self.cache[cache_key]

        data = self._request_with_fallback("quote", symbols)
        if not data and "," not in symbols:
            data = self._get_quote_from_yfinance(symbols)
        if data:
            self.cache[cache_key] = data
        return data

    def _get_quote_from_yfinance(self, symbol: str) -> Optional[list[dict]]:
        """Fallback quote derived from recent yfinance daily bars.

        Returns the local data quote shape (a list with one dict carrying
        price/previousClose/change/changesPercentage/open/high/low/volume/
        yearHigh/yearLow), or ``None`` when history is unavailable. Year
        high/low are approximated from ~252 daily bars.
        """
        hist = self._get_hist_from_yfinance(symbol, 260)
        if not _has_usable_history(hist):
            return None
        bars = hist["historical"]  # most-recent-first
        latest = bars[0]
        prev_close = bars[1]["close"] if len(bars) > 1 else latest["close"]
        price = latest["close"]
        change = price - prev_close
        pct = (change / prev_close * 100) if prev_close else 0.0
        window = bars[:252]
        year_high = max(b["high"] for b in window)
        year_low = min(b["low"] for b in window)
        return [
            {
                "symbol": symbol,
                "price": price,
                "previousClose": prev_close,
                "change": round(change, 4),
                "changesPercentage": round(pct, 4),
                "open": latest["open"],
                "dayHigh": latest["high"],
                "dayLow": latest["low"],
                "high": latest["high"],
                "low": latest["low"],
                "volume": latest["volume"],
                "yearHigh": year_high,
                "yearLow": year_low,
            }
        ]

    def get_historical_prices(self, symbol: str, days: int = 365) -> Optional[dict]:
        """Fetch historical daily OHLCV data.

        Falls back to yfinance when the local data endpoint returns no usable history
        (e.g. an index/ETF gated behind a paid data source). The yfinance path
        needs no account; a data folder is still required to build the client.
        """
        cache_key = f"prices_{symbol}_{days}"
        if cache_key in self.cache:
            return self.cache[cache_key]

        data = self._request_with_fallback("historical", symbol, {"timeseries": days})
        if not _has_usable_history(data):
            data = self._get_hist_from_yfinance(symbol, days)
        if _has_usable_history(data):
            self.cache[cache_key] = data
            return data
        return None

    def _get_hist_from_yfinance(self, symbol: str, days: int) -> Optional[dict]:
        """Fallback: fetch daily history via yfinance when local data is unavailable.

        Returns the local data-compatible shape ``{"symbol": ..., "historical": [...]}``
        with most-recent-first bars (date/open/high/low/close/adjClose/volume),
        or ``None`` on empty/error. ``yfinance`` is imported lazily so the local data
        success path never depends on it.
        """
        try:
            import yfinance as yf

            end = _et_today()
            start = end - timedelta(days=int(days * 1.5))  # cover weekends/holidays
            df = yf.download(
                symbol,
                start=start.isoformat(),
                end=end.isoformat(),
                auto_adjust=True,
                progress=False,
            )
            if df is None or df.empty:
                return None
            # yfinance returns MultiIndex columns for a single ticker.
            if hasattr(df.columns, "levels"):
                df.columns = df.columns.droplevel(1)
            historical = []
            for idx, row in df.iterrows():
                close = float(row["Close"])
                historical.append(
                    {
                        "date": idx.strftime("%Y-%m-%d"),
                        "open": float(row["Open"]),
                        "high": float(row["High"]),
                        "low": float(row["Low"]),
                        "close": close,
                        "adjClose": close,  # auto_adjust=True -> Close already adjusted
                        "volume": int(row["Volume"]),
                    }
                )
            if not historical:
                return None
            historical.reverse()  # yfinance ascending -> local data most-recent-first
            return {"symbol": symbol, "historical": historical[:days]}
        except Exception as e:
            print(
                self._redact_secret(f"WARNING: yfinance history fallback failed for {symbol}: {e}"),
                file=sys.stderr,
            )
            return None

    def get_batch_quotes(self, symbols: list[str]) -> dict[str, dict]:
        """Fetch quotes for a list of symbols.

        Note: The local data `/stable/quote` endpoint only accepts a single symbol per
        call. Passing comma-separated symbols silently returns []. The
        deprecated `/api/v3/quote/A,B,C` batch syntax now returns 403 for
        non-legacy keys (retired Aug 31, 2025). So we iterate one symbol at a
        time. Rate limiting in `_rate_limited_get` keeps this within plan
        limits.
        """
        results = {}
        for symbol in symbols:
            quotes = self.get_quote(symbol)
            if quotes:
                for q in quotes:
                    if q.get("symbol"):
                        results[q["symbol"]] = q
        return results

    def get_batch_historical(self, symbols: list[str], days: int = 50) -> dict[str, list[dict]]:
        """Fetch historical prices for multiple symbols"""
        results = {}
        for symbol in symbols:
            data = self.get_historical_prices(symbol, days=days)
            if data and "historical" in data:
                results[symbol] = data["historical"]
        return results

    def calculate_ema(self, prices: list[float], period: int) -> float:
        """Calculate EMA (thin wrapper around math_utils for backward compat)."""
        from calculators.math_utils import calc_ema

        return calc_ema(prices, period)

    def calculate_sma(self, prices: list[float], period: int) -> float:
        """Calculate SMA (thin wrapper around math_utils for backward compat)."""
        from calculators.math_utils import calc_sma

        return calc_sma(prices, period)

    def get_vix_term_structure(self) -> Optional[dict]:
        """
        Auto-detect VIX term structure by comparing VIX to VIX3M.

        Returns:
            Dict with ratio, classification, or None if VIX3M unavailable.
        """
        vix_quotes = self.get_quote("^VIX")
        vix3m_quotes = self.get_quote("^VIX3M")

        if not vix_quotes or not vix3m_quotes:
            return None

        vix_price = vix_quotes[0].get("price", 0)
        vix3m_price = vix3m_quotes[0].get("price", 0)

        if vix3m_price <= 0:
            return None

        ratio = vix_price / vix3m_price

        if ratio < 0.85:
            classification = "steep_contango"
        elif ratio < 0.95:
            classification = "contango"
        elif ratio <= 1.05:
            classification = "flat"
        else:
            classification = "backwardation"

        return {
            "vix": round(vix_price, 2),
            "vix3m": round(vix3m_price, 2),
            "ratio": round(ratio, 3),
            "classification": classification,
        }

    def get_api_stats(self) -> dict:
        return {
            "cache_entries": len(self.cache),
            "api_calls_made": self.api_calls_made,
            "rate_limit_reached": self.rate_limit_reached,
        }
