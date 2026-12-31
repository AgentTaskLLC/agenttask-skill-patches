#!/usr/bin/env python3
"""
local data Earnings Calendar Fetcher

Retrieves upcoming earnings announcements from user-supplied data files,
filters by market cap (>$2B), and outputs structured JSON data.

Usage:
    # With environment variable
    export MARKET_DATA_DIR="path/to/market-data"
    python fetch_earnings_local.py 2025-11-03 2025-11-09

    # With market data folder as argument
    python fetch_earnings_local.py 2025-11-03 2025-11-09 path/to/market-data

    # Help
    python fetch_earnings_local.py --help
"""

import json
import math
import os
import sys
from datetime import datetime
from typing import Optional

from local_data_client import LocalDataClient

# Machine-readable zero-result reasons (Issue #969). One ZERO_RESULT_REASON=<code> line on
# stderr; an unknown code falls back to exit 1. Same convention as earnings-trade-analyzer
# (docs/dev/provider-contracts.md).
_ZERO_RESULT_REASONS = {
    "calendar_fetch_failed": 1,
    "no_profiles_returned": 1,
    "profiles_missing_required_field:marketCap": 1,
    "profiles_missing_required_field:exchange": 1,
    "incomplete_profile_evaluation": 1,
    "no_earnings_rows": 0,
    "earnings_calendar_empty_unverified": 0,
    "all_below_market_cap_floor": 0,
    "all_non_us_exchange": 0,
    "mixed_filters_rejected_all": 0,
}

_UNEVALUATED_CODES = {
    "no_profile": "no_profiles_returned",
    "no_cap": "profiles_missing_required_field:marketCap",
    "no_exchange": "profiles_missing_required_field:exchange",
}


def _emit_zero_result(reason: str) -> int:
    """Print the single machine-readable reason line to stderr; return its exit code."""
    print(f"ZERO_RESULT_REASON={reason}", file=sys.stderr)
    return _ZERO_RESULT_REASONS.get(reason, 1)


def _usable_market_cap(profile) -> Optional[float]:
    """Return the profile's marketCap if it is a finite non-bool number, else None."""
    cap = profile.get("marketCap") if isinstance(profile, dict) else None
    if isinstance(cap, bool) or not isinstance(cap, (int, float)):
        return None
    if isinstance(cap, float) and not math.isfinite(cap):
        return None
    return cap


def _classify_symbol(profile, min_cap: float, us_only: bool, us_exchanges) -> str:
    """Decision for one symbol: a rejecting filter, or why it could not be evaluated."""
    if not isinstance(profile, dict) or not profile:
        return "no_profile"
    cap = _usable_market_cap(profile)
    if cap is None:
        return "no_cap"
    if cap < min_cap:
        return "below_cap"
    if not us_only:
        return "passed"
    exchange = profile.get("exchange")
    if not isinstance(exchange, str):
        return "no_exchange"
    return "passed" if exchange in us_exchanges else "non_us"


def explain_empty_filter(earnings, profiles, min_cap, us_only, us_exchanges) -> str:
    """Reason code for a run whose market-cap/exchange filter left zero rows.

    Inverse accounting: a symbol counts as evaluated only if a named criterion rejected it
    on usable data. Any symbol that could not be evaluated (no profile, no usable
    marketCap, missing exchange) makes the run a data failure (exit 1), never a quiet day.
    """
    symbols = {e.get("symbol") for e in earnings if isinstance(e, dict) and e.get("symbol")}
    if not symbols:
        return "no_earnings_rows"
    decisions = {
        s: _classify_symbol(profiles.get(s), min_cap, us_only, us_exchanges) for s in symbols
    }
    unevaluated = {d for d in decisions.values() if d in _UNEVALUATED_CODES}
    if unevaluated:
        if len(unevaluated) == 1 and all(d in unevaluated for d in decisions.values()):
            return _UNEVALUATED_CODES[next(iter(unevaluated))]
        return "incomplete_profile_evaluation"
    rejected = set(decisions.values())
    if rejected == {"below_cap"}:
        return "all_below_market_cap_floor"
    if rejected == {"non_us"}:
        return "all_non_us_exchange"
    return "mixed_filters_rejected_all"


class EarningsCalendarFiles:
    """local data Earnings Calendar pipeline over the vendored local data client."""

    MIN_MARKET_CAP = 2_000_000_000  # $2B
    US_EXCHANGES = ["NYSE", "NASDAQ", "AMEX", "NYSEArca", "BATS", "NMS", "NGM", "NCM"]

    def __init__(self, data_dir: str, us_only: bool = True):
        """
        Initialize local data pipeline

        Args:
            data_dir: market data folder
            us_only: If True, filter for US stocks only (default: True)
        """
        self.data_dir = data_dir
        self.us_only = us_only
        # Header auth (deliberate change from query-param, Issue #495): the
        # key never appears in a URL — including error/exception texts.
        self._local = LocalDataClient(data_dir=data_dir)

    def fetch_earnings_calendar(self, start_date: str, end_date: str) -> Optional[list[dict]]:
        """
        Fetch earnings calendar from local data files

        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)

        Returns:
            List of earnings announcements or None on error
        """
        data = self._local.get_earnings_calendar(start_date, end_date)
        if data is None:
            error = (self._local._last_error or "unknown error").strip()
            if "HTTP 401" in error:
                print("❌ ERROR: Unusable market data folder", file=sys.stderr)
                print(
                    "See references/local-data-files.md for the folder layout",
                    file=sys.stderr,
                )
            elif "HTTP 429" in error or "rate limit" in error.lower():
                print("❌ ERROR: Rate limit exceeded", file=sys.stderr)
                print("File read limit reached.", file=sys.stderr)
            else:
                print(f"❌ ERROR: Unexpected error: {error}", file=sys.stderr)
            return None

        # Check if response is error message
        if isinstance(data, dict) and "Error Message" in data:
            print(f"❌ Data error: {data['Error Message']}", file=sys.stderr)
            return None

        print(f"✓ Retrieved {len(data)} earnings announcements", file=sys.stderr)
        return data

    def fetch_company_profiles(self, symbols: list[str]) -> dict[str, dict]:
        """
        Fetch company profiles per symbol (the /stable profile endpoint does
        not support comma batching)

        Args:
            symbols: List of ticker symbols

        Returns:
            Dictionary mapping symbol to profile data
        """
        profiles = {}

        print(f"✓ Fetching profiles for {len(symbols)} companies...", file=sys.stderr)

        for i, symbol in enumerate(symbols):
            try:
                data = self._local.get_company_profiles([symbol])
            except Exception as e:
                print(
                    f"  ⚠️  Warning: Failed to fetch profile for {symbol}: {str(e)}",
                    file=sys.stderr,
                )
                continue
            if not data:
                # The generated client surfaces transport/HTTP failures via
                # _last_error without raising; keep the old per-symbol warn.
                error = self._local._last_error or "no data found in the folder"
                print(
                    f"  ⚠️  Warning: Failed to fetch profile for {symbol}: {error}",
                    file=sys.stderr,
                )
                continue
            first = next(iter(data.values()))
            if isinstance(first, dict) and first.get("symbol"):
                profiles[first.get("symbol", symbol)] = first

            if (i + 1) % 50 == 0:
                print(f"  ✓ Fetched {i + 1}/{len(symbols)} profiles", file=sys.stderr)

        print(f"✓ Retrieved {len(profiles)} company profiles", file=sys.stderr)
        return profiles

    def filter_by_market_cap(self, earnings: list[dict], profiles: dict[str, dict]) -> list[dict]:
        """
        Filter earnings by minimum market cap and enrich with company data

        Args:
            earnings: List of earnings announcements
            profiles: Dictionary of company profiles

        Returns:
            Filtered and enriched list of earnings
        """
        filtered = []

        for earning in earnings:
            symbol = earning.get("symbol")
            if not symbol:
                continue

            profile = profiles.get(symbol)

            # Filter by market cap and exchange
            if profile:
                market_cap = _usable_market_cap(profile)
                if market_cap is None or market_cap < self.MIN_MARKET_CAP:
                    continue

                exchange = profile.get("exchange", "N/A")

                # Filter by US exchanges if us_only is True
                if self.us_only and exchange not in self.US_EXCHANGES:
                    continue

                # Enrich with profile data
                earning["marketCap"] = market_cap
                earning["companyName"] = profile.get("companyName", symbol)
                earning["sector"] = profile.get("sector", "N/A")
                earning["industry"] = profile.get("industry", "N/A")
                earning["exchange"] = exchange

                filtered.append(earning)

        if self.us_only:
            print(
                f"✓ Filtered to {len(filtered)} US mid-cap+ companies (>${self.MIN_MARKET_CAP / 1e9:.0f}B)",
                file=sys.stderr,
            )
        else:
            print(
                f"✓ Filtered to {len(filtered)} mid-cap+ companies (>${self.MIN_MARKET_CAP / 1e9:.0f}B)",
                file=sys.stderr,
            )

        return filtered

    def normalize_timing(self, time_value: Optional[str]) -> str:
        """
        Normalize timing values to BMO/AMC/TAS

        Args:
            time_value: Raw time value from API

        Returns:
            Normalized timing: BMO, AMC, or TAS
        """
        if not time_value:
            return "TAS"

        time_lower = time_value.lower()

        if time_lower in ["bmo", "pre-market", "before market open"]:
            return "BMO"
        elif time_lower in ["amc", "after-market", "after market close"]:
            return "AMC"
        else:
            return "TAS"

    def format_market_cap(self, market_cap: float) -> str:
        """
        Format market cap in human-readable format

        Args:
            market_cap: Market cap in dollars

        Returns:
            Formatted string (e.g., "$3.0T", "$150B")
        """
        if market_cap >= 1e12:
            return f"${market_cap / 1e12:.1f}T"
        elif market_cap >= 1e9:
            return f"${market_cap / 1e9:.1f}B"
        elif market_cap >= 1e6:
            return f"${market_cap / 1e6:.0f}M"
        else:
            return f"${market_cap:,.0f}"

    def process_earnings(self, earnings: list[dict]) -> list[dict]:
        """
        Process and standardize earnings data

        Args:
            earnings: Raw earnings data

        Returns:
            Processed earnings data
        """
        processed = []

        for earning in earnings:
            # Normalize timing
            timing = self.normalize_timing(earning.get("time"))

            # Format market cap
            market_cap = earning.get("marketCap", 0)
            market_cap_formatted = self.format_market_cap(market_cap)

            processed_earning = {
                "symbol": earning.get("symbol"),
                "companyName": earning.get("companyName", earning.get("symbol")),
                "date": earning.get("date"),
                "timing": timing,
                "marketCap": market_cap,
                "marketCapFormatted": market_cap_formatted,
                "sector": earning.get("sector", "N/A"),
                "industry": earning.get("industry", "N/A"),
                "epsEstimated": earning.get("epsEstimated"),
                "revenueEstimated": earning.get("revenueEstimated"),
                "fiscalDateEnding": earning.get("fiscalDateEnding"),
                "exchange": earning.get("exchange", "N/A"),
            }

            processed.append(processed_earning)

        return processed

    def sort_earnings(self, earnings: list[dict]) -> list[dict]:
        """
        Sort earnings by date, timing, and market cap

        Args:
            earnings: Processed earnings data

        Returns:
            Sorted earnings data
        """
        # Define timing order
        timing_order = {"BMO": 1, "AMC": 2, "TAS": 3}

        return sorted(
            earnings,
            key=lambda x: (
                x.get("date", ""),
                timing_order.get(x.get("timing", "TAS"), 3),
                -x.get("marketCap", 0),  # Descending market cap
            ),
        )


def get_data_dir() -> Optional[str]:
    """
    Get market data folder from environment or command line

    Returns:
        market data folder or None
    """
    # Method 1: Command line argument (position 3)
    if len(sys.argv) >= 4:
        data_dir = sys.argv[3]
        print("✓ market data folder provided via command line argument", file=sys.stderr)
        return data_dir

    # Method 2: Environment variable
    data_dir = os.environ.get("MARKET_DATA_DIR")
    if data_dir:
        print("✓ market data folder loaded from MARKET_DATA_DIR environment variable", file=sys.stderr)
        return data_dir

    # Not found
    print("❌ ERROR: No market data folder found", file=sys.stderr)
    print("", file=sys.stderr)
    print("Options:", file=sys.stderr)
    print("1. Set environment variable: export MARKET_DATA_DIR='path/to/market-data'", file=sys.stderr)
    print("2. Pass as argument: python fetch_earnings_local.py START END path/to/market-data", file=sys.stderr)
    print(
        "3. See references/local-data-files.md for the folder layout",
        file=sys.stderr,
    )
    return None


def validate_date(date_str: str) -> bool:
    """
    Validate date format (YYYY-MM-DD)

    Args:
        date_str: Date string

    Returns:
        True if valid, False otherwise
    """
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def print_usage():
    """Print usage instructions"""
    print("Usage:", file=sys.stderr)
    print("  python fetch_earnings_local.py START_DATE END_DATE [DATA_DIR]", file=sys.stderr)
    print("", file=sys.stderr)
    print("Arguments:", file=sys.stderr)
    print("  START_DATE  Start date in YYYY-MM-DD format", file=sys.stderr)
    print("  END_DATE    End date in YYYY-MM-DD format", file=sys.stderr)
    print("  DATA_DIR    (Optional) market data folder (or use MARKET_DATA_DIR env var)", file=sys.stderr)
    print("", file=sys.stderr)
    print("Examples:", file=sys.stderr)
    print("  export MARKET_DATA_DIR='path/to/market-data'", file=sys.stderr)
    print("  python fetch_earnings_local.py 2025-11-03 2025-11-09", file=sys.stderr)
    print("", file=sys.stderr)
    print("  python fetch_earnings_local.py 2025-11-03 2025-11-09 path/to/market-data", file=sys.stderr)
    print("", file=sys.stderr)
    print("Output:", file=sys.stderr)
    print("  JSON data is written to stdout", file=sys.stderr)
    print("  Progress messages are written to stderr", file=sys.stderr)


def main():
    """Main execution"""
    # Check for help flag
    if len(sys.argv) > 1 and sys.argv[1] in ["-h", "--help", "help"]:
        print_usage()
        sys.exit(0)

    # Validate arguments
    if len(sys.argv) < 3:
        print("❌ ERROR: Missing required arguments", file=sys.stderr)
        print("", file=sys.stderr)
        print_usage()
        sys.exit(1)

    start_date = sys.argv[1]
    end_date = sys.argv[2]

    # Validate dates
    if not validate_date(start_date):
        print(f"❌ ERROR: Invalid start date format: {start_date}", file=sys.stderr)
        print("Expected format: YYYY-MM-DD", file=sys.stderr)
        sys.exit(1)

    if not validate_date(end_date):
        print(f"❌ ERROR: Invalid end date format: {end_date}", file=sys.stderr)
        print("Expected format: YYYY-MM-DD", file=sys.stderr)
        sys.exit(1)

    # Get market data folder
    data_dir = get_data_dir()
    if not data_dir:
        sys.exit(1)

    print("", file=sys.stderr)
    print(f"📅 Fetching earnings calendar: {start_date} to {end_date}", file=sys.stderr)
    print("", file=sys.stderr)

    # Initialize client
    client = EarningsCalendarFiles(data_dir)

    # Step 1: Fetch earnings calendar
    print("Step 1: Fetching earnings calendar...", file=sys.stderr)
    earnings = client.fetch_earnings_calendar(start_date, end_date)
    if not isinstance(earnings, list):
        sys.exit(_emit_zero_result("calendar_fetch_failed") or 1)

    if len(earnings) == 0:
        print("⚠️  Warning: No earnings announcements found for date range", file=sys.stderr)
        print(json.dumps([], indent=2))
        sys.exit(_emit_zero_result("earnings_calendar_empty_unverified"))

    # Step 2: Fetch company profiles
    print("", file=sys.stderr)
    print("Step 2: Fetching company profiles...", file=sys.stderr)
    symbols = list(set([e.get("symbol") for e in earnings if e.get("symbol")]))
    profiles = client.fetch_company_profiles(symbols)

    # Step 3: Filter by market cap
    print("", file=sys.stderr)
    print("Step 3: Filtering by market cap...", file=sys.stderr)
    filtered_earnings = client.filter_by_market_cap(earnings, profiles)

    if len(filtered_earnings) == 0:
        print("⚠️  Warning: No companies with market cap >$2B found", file=sys.stderr)
        print(json.dumps([], indent=2))
        reason = explain_empty_filter(
            earnings, profiles, client.MIN_MARKET_CAP, client.us_only, client.US_EXCHANGES
        )
        sys.exit(_emit_zero_result(reason))

    # Step 4: Process earnings data
    print("", file=sys.stderr)
    print("Step 4: Processing earnings data...", file=sys.stderr)
    processed_earnings = client.process_earnings(filtered_earnings)

    # Step 5: Sort earnings
    print("", file=sys.stderr)
    print("Step 5: Sorting by date, timing, and market cap...", file=sys.stderr)
    sorted_earnings = client.sort_earnings(processed_earnings)

    print(f"✓ Final dataset: {len(sorted_earnings)} companies", file=sys.stderr)

    # Output JSON to stdout
    print("", file=sys.stderr)
    print("✓ Complete! Writing JSON output...", file=sys.stderr)
    print(json.dumps(sorted_earnings, indent=2))


if __name__ == "__main__":
    main()
