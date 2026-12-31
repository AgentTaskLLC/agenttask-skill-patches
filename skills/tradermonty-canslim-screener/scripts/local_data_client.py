#!/usr/bin/env python3
# Derived from the author's generated client. AgentTask replaced its HTTP transport
# with files the user supplies (local_data_reader.py).
"""
Local data client for CANSLIM Screener

Provides rate-limited access to user-supplied data files endpoints
required for CANSLIM component analysis (C, A, N, M).

Features:
- Reads CSV or JSON files; makes no network request
- Session caching for duplicate requests
- Error handling and logging
"""

import os
import re
import sys
import time
from datetime import date, datetime, timedelta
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


class _NoSession:
    """Stands in for the HTTP session of the original client."""

    def close(self) -> None:
        return None


class LocalDataClient:
    """Reads market data files supplied by the user; makes no network request."""

    BASE_URL = "local://legacy/api/v3"
    STABLE_URL = "local://data"
    RATE_LIMIT_DELAY = 0.3  # 300ms between requests (200 requests/minute max)

    def _redact_secret(self, text) -> str:
        """No credential exists in this copy; kept so callers need no change."""
        return str(text)

    def __init__(self, data_dir: Optional[str] = None):
        """
        Initialize local data files client

        Args:
            data_dir: market data folder (defaults to MARKET_DATA_DIR environment variable)

        Raises:
            ValueError: If market data folder not provided and not in environment
        """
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
        self.cache = {}  # Simple in-memory cache for session
        self.last_call_time = 0
        self.rate_limit_reached = False
        # Why the last request returned nothing, as an evaluation_coverage
        # reason: rate_limited, plan_gated, provider_error or missing_data.
        self._last_error: Optional[str] = None
        self.retry_count = 0
        self.max_retries = 1
        # Circuit breaker: track consecutive failures per endpoint URL prefix
        self._endpoint_failures: dict[str, int] = {}
        self._endpoint_errors: dict[str, str] = {}
        self._disabled_endpoints: set[str] = set()
        self._ENDPOINT_FAILURE_THRESHOLD = 3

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
            self._last_error = "missing_data"
            self._last_failure_kind = "missing_file"
            if not quiet:
                print(f"ERROR: {error}", file=sys.stderr)
            return None
        if not data:
            self._last_error = "missing_data"
        return data

    def _request_with_fallback(self, endpoint_key, symbols_str, extra_params=None):
        """Try stable endpoint first, fall back to v3 with circuit breaker."""
        params = dict(extra_params) if extra_params else {}
        endpoints = _ENDPOINTS[endpoint_key]
        is_single = "," not in symbols_str

        for i, (base_url, url_builder) in enumerate(endpoints):
            if base_url in self._disabled_endpoints:
                self._last_error = (
                    "rate_limited"
                    if self.rate_limit_reached
                    else self._endpoint_errors.get(base_url, "provider_error")
                )
                continue

            url, final_params = url_builder(base_url, symbols_str, dict(params))
            is_last = i == len(endpoints) - 1
            data = self._rate_limited_get(url, final_params, quiet=not is_last)
            if not data:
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
                    self._last_error = "invalid_data"
                    self._record_endpoint_failure(base_url)
                    continue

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
            self._last_error = "invalid_data"
            self._record_endpoint_failure(base_url)
        return None

    def _record_endpoint_failure(self, base_url: str) -> None:
        self._endpoint_errors[base_url] = self._last_error or "provider_error"
        failures = self._endpoint_failures.get(base_url, 0) + 1
        self._endpoint_failures[base_url] = failures
        if failures >= self._ENDPOINT_FAILURE_THRESHOLD:
            self._disabled_endpoints.add(base_url)

    def get_income_statement(
        self, symbol: str, period: str = "quarter", limit: int = 8
    ) -> Optional[list[dict]]:
        """
        Fetch income statement data (quarterly or annual)

        Args:
            symbol: Stock ticker (e.g., "AAPL")
            period: "quarter" or "annual"
            limit: Number of periods to fetch (default 8 for quarterly, 5 for annual)

        Returns:
            List of income statement records (most recent first), or None on error

        Example:
            quarterly = client.get_income_statement("AAPL", period="quarter", limit=8)
            # Returns last 8 quarters (2 years) for YoY comparison
        """
        cache_key = f"income_{symbol}_{period}_{limit}"

        if cache_key in self.cache:
            return self.cache[cache_key]

        params = {"period": period, "limit": limit}
        # stable: /income-statement?symbol=&period=&limit= ; v3 fallback: path-style
        data = self._rate_limited_get(
            f"{self.STABLE_URL}/income-statement", {**params, "symbol": symbol}, quiet=True
        )
        if not data:
            data = self._rate_limited_get(f"{self.BASE_URL}/income-statement/{symbol}", params)

        if data:
            self.cache[cache_key] = data

        return data

    def get_quote(self, symbols: str) -> Optional[list[dict]]:
        """
        Fetch real-time quote data

        Args:
            symbols: Single ticker or comma-separated list (e.g., "AAPL" or "AAPL,MSFT,GOOGL")

        Returns:
            List of quote records, or None on error

        Example:
            quote = client.get_quote("AAPL")
            # Returns [{"symbol": "AAPL", "price": 185.92, "yearHigh": 198.23, ...}]

            quotes = client.get_quote("^GSPC,^VIX")
            # Batch fetch S&P 500 and VIX
        """
        cache_key = f"quote_{symbols}"

        if cache_key in self.cache:
            return self.cache[cache_key]

        data = self._request_with_fallback("quote", symbols)

        if data:
            self.cache[cache_key] = data

        return data

    def get_historical_prices(self, symbol: str, days: int = 365) -> Optional[dict]:
        """
        Fetch historical daily price data

        Args:
            symbol: Stock ticker (e.g., "AAPL")
            days: Number of days of history to fetch (default 365 for 52-week analysis)

        Returns:
            Dict with 'symbol' and 'historical' (list of daily OHLCV records), or None

        Example:
            prices = client.get_historical_prices("AAPL", days=365)
            # prices['historical'][0] = most recent day
            # prices['historical'][251] = 252 trading days ago (~1 year)
        """
        cache_key = f"prices_{symbol}_{days}"

        if cache_key in self.cache:
            return self.cache[cache_key]

        data = self._request_with_fallback("historical", symbol, {"timeseries": days})

        if data:
            self.cache[cache_key] = data

        return data

    def get_profile(self, symbol: str) -> Optional[list[dict]]:
        """
        Fetch company profile (sector, industry, description)

        Args:
            symbol: Stock ticker

        Returns:
            List with single profile dict, or None on error

        Example:
            profile = client.get_profile("AAPL")
            # profile[0] = {"symbol": "AAPL", "companyName": "Apple Inc.", "sector": "Technology", ...}
        """
        cache_key = f"profile_{symbol}"

        if cache_key in self.cache:
            return self.cache[cache_key]

        # stable: /profile?symbol= ; v3 fallback: /profile/{symbol}
        data = self._rate_limited_get(f"{self.STABLE_URL}/profile", {"symbol": symbol}, quiet=True)
        if not data:
            data = self._rate_limited_get(f"{self.BASE_URL}/profile/{symbol}")

        if data:
            # /stable/profile renamed mktCap -> marketCap; expose mktCap so the
            # screener (profile[0]["mktCap"]) keeps working on either endpoint.
            for p in data:
                if isinstance(p, dict) and "mktCap" not in p and "marketCap" in p:
                    p["mktCap"] = p["marketCap"]
            self.cache[cache_key] = data

        return data

    @staticmethod
    def _recent_13f_quarters(as_of=None, count: int = 4):
        """Yield the most recent completed (year, quarter) 13F periods, newest first.

        13F filings lag the quarter end by ~45 days, so the just-completed
        quarter may not be filed yet; the caller walks back until data exists.
        """
        d = as_of or date.today()
        year = d.year
        quarter = (d.month - 1) // 3  # current quarter (1-4) minus 1 = last completed
        if quarter == 0:
            quarter, year = 4, year - 1
        for _ in range(count):
            yield year, quarter
            quarter -= 1
            if quarter == 0:
                quarter, year = 4, year - 1

    def get_institutional_holders(self, symbol: str) -> Optional[dict]:
        """Fetch institutional sponsorship summary (CANSLIM 'I' component).

        Returns a dict::

            {"num_holders": int, "ownership_pct": float | None,
             "top_holders": [{"holder": str, "shares": int, "change": int}, ...]}

        /stable has no single endpoint returning the full holder list (the
        per-holder endpoint is paginated 10/page). Instead this uses
        institutional-ownership/symbol-positions-summary for the holder count
        (investorsHolding) and ownership % (ownershipPercent) — more accurate
        than summing a list — plus extract-analytics/holder (page 0) for the
        top names used in superinvestor detection. Falls back to the v3
        institutional-holder list for legacy keys. Returns None on failure.
        """
        cache_key = f"institutional_{symbol}"
        if cache_key in self.cache:
            return self.cache[cache_key]

        result = None
        # --- /stable: latest available 13F quarter ---
        for year, quarter in self._recent_13f_quarters():
            qp = {"symbol": symbol, "year": year, "quarter": quarter}
            summary = self._rate_limited_get(
                f"{self.STABLE_URL}/institutional-ownership/symbol-positions-summary",
                qp,
                quiet=True,
            )
            if isinstance(summary, list) and summary:
                top = self._rate_limited_get(
                    f"{self.STABLE_URL}/institutional-ownership/extract-analytics/holder",
                    {**qp, "page": 0},
                    quiet=True,
                )
                top_holders = [
                    {
                        "holder": h.get("investorName"),
                        "shares": h.get("sharesNumber"),
                        "change": h.get("changeInSharesNumber"),
                    }
                    for h in (top or [])
                    if isinstance(h, dict)
                ]
                result = {
                    "num_holders": summary[0].get("investorsHolding"),
                    "ownership_pct": summary[0].get("ownershipPercent"),
                    "top_holders": top_holders,
                }
                break

        # --- v3 fallback (legacy keys): full holder list ---
        if result is None:
            v3 = self._rate_limited_get(f"{self.BASE_URL}/institutional-holder/{symbol}")
            if isinstance(v3, list) and v3:
                result = {
                    "num_holders": len(v3),
                    "ownership_pct": None,  # calculator derives from shares/profile
                    "top_holders": v3[:10],  # already {holder, shares, change}
                }

        if result is not None:
            self.cache[cache_key] = result
        return result

    def calculate_ema(self, prices: list[float], period: int = 50) -> float:
        """
        Calculate Exponential Moving Average

        Args:
            prices: List of prices (most recent first)
            period: EMA period (default 50)

        Returns:
            EMA value. Fewer than ``period`` prices returns the simple average.

        Raises:
            ValueError: If prices is empty or period < 1.

        Note:
            This is a helper method for market direction (M component).
            Uses standard EMA formula: EMA = Price * k + EMA_prev * (1-k)
            where k = 2 / (period + 1)
        """
        if not prices:
            raise ValueError("prices must not be empty")
        if period < 1:
            raise ValueError("period must be >= 1")
        if len(prices) < period:
            return sum(prices) / len(prices)  # Fallback to simple average

        # Reverse to oldest-first for calculation
        prices_reversed = prices[::-1]

        # Initialize with SMA
        sma = sum(prices_reversed[:period]) / period
        ema = sma

        # Calculate EMA
        k = 2 / (period + 1)
        for price in prices_reversed[period:]:
            ema = price * k + ema * (1 - k)

        return ema

    def clear_cache(self):
        """Clear session cache (useful for refreshing data)"""
        self.cache = {}
        print("Cache cleared", file=sys.stderr)

    def get_api_stats(self) -> dict:
        """
        Get file reads statistics for current session

        Returns:
            Dict with cache size and estimated file reads made
        """
        return {
            "cache_entries": len(self.cache),
            "rate_limit_reached": self.rate_limit_reached,
            "retry_count": self.retry_count,
        }


def test_client():
    """Test local data client with sample queries"""
    print("Testing local data Client...")

    client = LocalDataClient()

    # Test 1: Quote
    print("\n1. Testing quote endpoint (AAPL)...")
    quote = client.get_quote("AAPL")
    if quote:
        print(f"✓ Quote: {quote[0]['symbol']} @ ${quote[0]['price']:.2f}")
    else:
        print("✗ Quote failed")

    # Test 2: Quarterly income statement
    print("\n2. Testing quarterly income statement (AAPL)...")
    quarterly = client.get_income_statement("AAPL", period="quarter", limit=8)
    if quarterly:
        latest = quarterly[0]
        print(f"✓ Latest quarter: {latest['date']}, EPS: ${latest.get('eps', 'N/A')}")
    else:
        print("✗ Quarterly income statement failed")

    # Test 3: Annual income statement
    print("\n3. Testing annual income statement (AAPL)...")
    annual = client.get_income_statement("AAPL", period="annual", limit=5)
    if annual:
        latest = annual[0]
        print(f"✓ Latest year: {latest['date']}, EPS: ${latest.get('eps', 'N/A')}")
    else:
        print("✗ Annual income statement failed")

    # Test 4: Historical prices
    print("\n4. Testing historical prices (AAPL)...")
    prices = client.get_historical_prices("AAPL", days=365)
    if prices and "historical" in prices:
        print(f"✓ Fetched {len(prices['historical'])} days of price history")
        if len(prices["historical"]) > 0:
            latest = prices["historical"][0]
            print(f"  Latest: {latest['date']}, Close: ${latest['close']:.2f}")
    else:
        print("✗ Historical prices failed")

    # Test 5: Market indices (batch)
    print("\n5. Testing market indices (^GSPC, ^VIX)...")
    indices = client.get_quote("^GSPC,^VIX")
    if indices:
        for idx in indices:
            print(f"✓ {idx['symbol']}: {idx['price']:.2f}")
    else:
        print("✗ Market indices failed")

    # Test 6: Cache
    print("\n6. Testing cache (repeat AAPL quote)...")
    quote2 = client.get_quote("AAPL")
    if quote2:
        print("✓ Cache working (no file reads made)")

    # Stats
    stats = client.get_api_stats()
    print("\nAPI Stats:")
    print(f"  Cache entries: {stats['cache_entries']}")
    print(f"  Rate limit reached: {stats['rate_limit_reached']}")

    print("\n✓ All tests completed")


if __name__ == "__main__":
    test_client()
