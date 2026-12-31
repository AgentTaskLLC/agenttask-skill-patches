#!/usr/bin/env python3
"""Load events, calendar and universe for the two input paths into one ``Loaded`` record."""

from __future__ import annotations

from datetime import date
from pathlib import Path
from typing import Any

import breakout_events as be
import session_calendar as sc

LATE_START_SESSIONS = 5  # a security whose first bar is later than this after the anchor


class Loaded:
    """Everything the computation needs, whatever path produced it."""

    def __init__(self, mode: str):
        self.mode = mode
        self.events: list = []
        self.calendar: list = []
        self.coverage: list | None = None
        self.detect_from: int | None = None
        self.data_through: date | None = None
        self.events_through: date | None = None
        self.events_tolerance = 0
        self.warnings: list = []
        self.universe: dict = {}
        self.provenance: dict = {}
        self.fetch: dict | None = None
        self.fetch_incomplete: list = []


def check_calendar(calendar: list, label: str) -> None:
    """A supplied calendar must match the exchange sessions over its span."""
    missing, extra = sc.compare_with_exchange(calendar)
    if missing or extra:
        parts = []
        if missing:
            parts.append(f"missing exchange sessions: {sc.describe(missing)}")
        if extra:
            parts.append(f"dates that are not exchange sessions: {sc.describe(extra)}")
        raise be.DataError(f"{label} does not match the exchange calendar ({'; '.join(parts)})")


def load_research(args: Any, label: str) -> Loaded:
    out = Loaded("events")
    out.calendar = be.read_calendar(args.calendar)
    check_calendar(out.calendar, "calendar")
    out.events = be.read_events_csv(args.events)
    latest = max((e.signal for e in out.events), default=None)
    out.events_through = args.events_through
    out.data_through = args.events_through
    out.events_tolerance = 0
    out.universe = {
        "name": label,
        "kind": "research_events",
        "point_in_time": None,
        "survivorship_bias": None,
        "securities": len({e.security for e in out.events}),
        "events": len(out.events),
    }
    out.provenance = {
        "path": "research_events",
        "data_source": Path(args.events).name,
        "calendar_source": Path(args.calendar).name,
        "universe_method": "not observable from an events file",
        "universe_size": None,
        "symbols_requested": None,
        "symbols_succeeded": None,
        "last_bar_date": None,
        "latest_signal_date": latest,
        "events_through": args.events_through,
    }
    out.warnings.append(
        "Events-only input: price coverage and data freshness cannot be observed, so data_through "
        "is null unless --events-through is given. Completeness is judged only from the latest "
        "event date or --events-through."
    )
    return out


def late_starters(book: be.BarBook, calendar: list) -> list:
    """Security ids whose first bar is well after the calendar start (IPOs or truncated data)."""
    index_of = {d: i for i, d in enumerate(calendar)}
    late = []
    for sid, per in book.bars.items():
        firsts = [index_of[d] for d in per if d in index_of]
        if firsts and min(firsts) > LATE_START_SESSIONS:
            late.append(sid)
    return sorted(late)


def analyse_bars(out: Loaded, rows: list, snapshots: list) -> None:
    book = be.load_bars(rows)
    result = be.detect_events(book, snapshots, out.calendar)
    out.events = result.events
    out.coverage = be.coverage_by_position(book, snapshots, out.calendar)
    out.detect_from = be.first_detection_position(book, snapshots, out.calendar)
    in_calendar = (d for per in book.bars.values() for d in per if d <= out.calendar[-1])
    out.data_through = max(in_calendar, default=None)
    gaps = be.internal_gap_count(book, out.calendar)
    if gaps:
        out.warnings.append(
            f"{gaps} calendar session(s) have no bar inside securities' histories; "
            "those securities are skipped for the affected signals and outcomes."
        )
    if result.stats["off_calendar_bars"]:
        out.warnings.append(
            f"{result.stats['off_calendar_bars']} bar(s) fall on dates outside the calendar and were ignored."
        )
    if book.duplicates_collapsed:
        out.warnings.append(
            f"{book.duplicates_collapsed} identical duplicate bar row(s) were collapsed."
        )
    late = late_starters(book, out.calendar)
    if late:
        out.warnings.append(
            f"{len(late)} security(ies) start more than {LATE_START_SESSIONS} sessions after the "
            f"calendar start (e.g. {', '.join(late[:5])}); their 20-session cooldown phase can "
            "differ from a run that has earlier data."
        )
    out.provenance.update(
        {
            "universe_size": len(snapshots[-1].members),
            "snapshots": len(snapshots),
            "bars_securities": len(book.bars),
            "securities_starting_after_calendar_start": len(late),
            "last_bar_date": out.data_through,
            "signals_without_next_session": result.stats["signals_without_next_session"],
            "cooldown_skipped": result.stats["cooldown_skipped"],
            "detection_start_position": out.detect_from,
        }
    )


def load_daily_bars(args: Any, label: str) -> Loaded:
    out = Loaded("daily_bars")
    out.calendar = be.read_calendar(args.calendar)
    check_calendar(out.calendar, "calendar")
    snapshots = be.load_universe(be.read_table(args.universe, be.UNIVERSE_COLUMNS, "universe"))
    rows = be.read_table(args.daily_bars, be.BAR_COLUMNS, "daily_bars")
    out.universe = {
        "name": label,
        "kind": "point_in_time_snapshots",
        "point_in_time": True,
        "survivorship_bias": False,
        "securities": len({s for snap in snapshots for s in snap.members}),
        "snapshots": len(snapshots),
    }
    out.provenance = {
        "path": "daily_bars",
        "data_source": Path(args.daily_bars).name,
        "calendar_source": Path(args.calendar).name,
        "universe_method": "caller-supplied snapshots (not verified by this tool)",
        "symbols_requested": None,
        "symbols_succeeded": None,
    }
    analyse_bars(out, rows, snapshots)
    return out
