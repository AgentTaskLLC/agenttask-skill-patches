"""Read market data from files the user supplies. No network access.

Added by AgentTask. The author's scripts used to request each dataset from a
paid data service. This module answers the same requests from a folder of CSV or
JSON files instead. See references/local-data-files.md for the file names.

Lookup order for a dataset called ``name`` and a ticker ``AAPL``:

1. ``<folder>/<name>/AAPL.json`` or ``AAPL.csv``: one file per ticker
2. ``<folder>/<name>.json`` or ``<name>.csv``: one table with a ``symbol`` column
"""

from __future__ import annotations

import csv
import json
import re
from datetime import datetime
from pathlib import Path

_PREFIX = "local://data/"
_NUMBER = re.compile(r"^-?\$?(?:\d{1,3}(?:,\d{3})+|\d+)?(?:\.\d+)?(?:[eE][-+]?\d+)?$")
_TEXT_COLUMNS = {"symbol", "ticker", "date", "name", "cik", "companyName", "cusip"}
_HEADERS = {
    "date": "date",
    "symbol": "symbol",
    "ticker": "symbol",
    "open": "open",
    "high": "high",
    "low": "low",
    "close": "close",
    "close/last": "close",
    "adj close": "adjClose",
    "adj_close": "adjClose",
    "adjclose": "adjClose",
    "volume": "volume",
}
_MINIMUMS = {
    "marketCapMoreThan": "marketCap",
    "priceMoreThan": "price",
    "volumeMoreThan": "volume",
    "dividendMoreThan": "lastAnnualDividend",
    "betaMoreThan": "beta",
}
_MAXIMUMS = {
    "marketCapLowerThan": "marketCap",
    "priceLowerThan": "price",
    "volumeLowerThan": "volume",
    "dividendLowerThan": "lastAnnualDividend",
    "betaLowerThan": "beta",
}
_FLAGS = ("isEtf", "isFund", "isActivelyTrading")
_LABELS = ("sector", "industry", "country", "exchange")


def _cell(column: str, text):
    if not isinstance(text, str):
        return text
    text = text.strip()
    if text == "" or text.lower() in {"nan", "null", "none", "n/a"}:
        return None
    if column == "date":
        for fmt in ("%m/%d/%Y", "%Y/%m/%d"):
            try:
                return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
            except ValueError:
                continue
        return text
    if column in _TEXT_COLUMNS:
        return text
    if text.lower() in {"true", "false"}:
        return text.lower() == "true"
    if re.search(r"\d", text) and _NUMBER.match(text):
        plain = text.replace("$", "").replace(",", "")
        return int(plain) if re.fullmatch(r"-?\d+", plain) else float(plain)
    return text


def _load(path: Path) -> list:
    """Return a list of rows; raise ValueError when the file cannot be read."""
    if path.suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        if isinstance(data, dict) and isinstance(data.get("historical"), list):
            data = data["historical"]
        return data if isinstance(data, list) else [data]
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = []
        for raw in csv.DictReader(handle):
            row = {}
            for header, text in raw.items():
                if header is None:
                    continue
                name = _HEADERS.get(header.strip().lower(), header.strip())
                row[name] = _cell(name, text)
            rows.append(row)
        return rows


def _find(folder: Path, stem: str):
    for suffix in (".json", ".csv"):
        candidate = folder / f"{stem}{suffix}"
        if candidate.is_file():
            return candidate
    return None


def _same(left, right) -> bool:
    return str(left).upper().replace("-", ".") == str(right).upper().replace("-", ".")


def _symbol_rows(root: Path, name: str, symbol: str):
    """Rows for one ticker, or None when no file covers the dataset."""
    clean = re.sub(r"[^A-Za-z0-9.\-^=]", "", symbol)
    stems = [clean, clean.upper(), clean.lstrip("^"), clean.replace("-", "."), clean.replace(".", "-")]
    for stem in stems:
        if stem.strip("."):
            path = _find(root / name, stem)
            if path:
                return [
                    {"symbol": symbol, **row} if isinstance(row, dict) else row
                    for row in _load(path)
                ]
    path = _find(root, name)
    if path:
        return [
            row
            for row in _load(path)
            if isinstance(row, dict) and _same(row.get("symbol", ""), symbol)
        ]
    return None


def _number(row: dict, field: str):
    value = row.get(field)
    if value is None and field == "marketCap":
        value = row.get("mktCap")
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def _year_quarter(row: dict):
    year, quarter = row.get("year"), row.get("quarter")
    day = str(row.get("date") or "")[:10]
    if (year is None or quarter is None) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
        year, quarter = int(day[:4]), (int(day[5:7]) - 1) // 3 + 1
    return str(year), str(quarter).lstrip("Qq")


def _apply_params(rows: list, name: str, params: dict) -> list:
    low, high = params.get("from"), params.get("to")
    if low or high:
        rows = [
            r
            for r in rows
            if isinstance(r, dict)
            and r.get("date")
            and (not low or str(r["date"])[:10] >= str(low)[:10])
            and (not high or str(r["date"])[:10] <= str(high)[:10])
        ]
    if "year" in params and "quarter" in params:
        wanted = (str(params["year"]), str(params["quarter"]))
        rows = [r for r in rows if isinstance(r, dict) and _year_quarter(r) == wanted]
    if name == "company-screener":
        for key, field in _MINIMUMS.items():
            if params.get(key) is not None:
                floor = float(params[key])
                rows = [r for r in rows if (_number(r, field) or 0) >= floor]
        for key, field in _MAXIMUMS.items():
            if params.get(key) is not None:
                cap = float(params[key])
                rows = [r for r in rows if _number(r, field) is not None and _number(r, field) <= cap]
        for key in _FLAGS:
            if params.get(key) is not None:
                wanted_flag = str(params[key]).lower()
                rows = [r for r in rows if r.get(key) is None or str(r[key]).lower() == wanted_flag]
        for key in _LABELS:
            if params.get(key):
                allowed = {part.strip().lower() for part in str(params[key]).split(",")}
                rows = [
                    r
                    for r in rows
                    if {
                        str(r.get(key) or "").lower(),
                        str(r.get(key + "ShortName") or "").lower(),
                    }
                    & allowed
                ]
    if "page" in params:
        size = int(params.get("limit") or 10)
        start = int(params["page"]) * size
        return rows[start : start + size]
    if str(params.get("part", "0")) != "0":
        return []
    if params.get("limit"):
        rows = rows[: int(params["limit"])]
    return rows


def read_dataset(data_dir, url: str, params: dict | None = None):
    """Return ``(rows, None)`` or ``(None, reason)`` for one dataset request."""
    params = dict(params or {})
    if not url.startswith(_PREFIX):
        return None, "no file for this dataset"
    if not data_dir:
        return None, "no data folder given"
    root = Path(data_dir)
    name = url[len(_PREFIX) :].strip("/").replace("/", "-")
    names = [name]
    period = str(params.get("period") or "").lower()
    if period.startswith("q"):
        names = [f"{name}-quarter"]
    elif period:
        names = [f"{name}-annual", name]

    symbols = str(params.get("symbol") or params.get("symbols") or "")
    try:
        rows = None
        if symbols:
            for part in [s for s in symbols.split(",") if s.strip()]:
                for option in names:
                    found = _symbol_rows(root, option, part.strip())
                    if found is not None:
                        rows = (rows or []) + found
                        break
        else:
            for option in names:
                path = _find(root, option)
                if path:
                    rows = _load(path)
                    break
    except (OSError, ValueError, csv.Error) as exc:
        return None, f"could not read {names[0]}: {type(exc).__name__}: {exc}"
    if rows is None:
        wanted = f"{names[0]}/{symbols}.csv or {names[0]}.csv" if symbols else f"{names[0]}.csv"
        return None, f"no file {wanted} (or .json) in the data folder"
    if symbols and "," not in symbols and all(isinstance(r, dict) and r.get("date") for r in rows):
        rows = sorted(rows, key=lambda r: str(r["date"]), reverse=True)  # newest first
    return _apply_params(rows, name, params), None
