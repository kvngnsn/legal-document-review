#!/usr/bin/env python3
"""Deterministic calendar checks for legal-document-review.

This script reports calendar facts only:

* the weekday of a date, and whether a document's stated weekday matches it
  ("Monday, March 9, 2027" when March 9, 2027 is a Tuesday);
* dates that are not real calendar dates ("February 30, 2027");
* dates that fall on a weekend or on a possible holiday;
* the number of calendar days and court days between two dates;
* a raw due date (service date + N days + any service-method days).

Whether a period is legally long enough, or which computation rule applies,
depends on a rule that the user or a checklist supplies. Nothing here decides
that. Every holiday hit is a prompt to verify court closures, not a finding.

Standard library only. Python 3.8 or later.

Usage:
  python3 scripts/date_check.py weekday 2027-03-09 [--claimed Monday]
  python3 scripts/date_check.py scan FILE [--jurisdiction VA] [--json]
  python3 scripts/date_check.py interval --start 2027-03-02 --end 2027-03-09 \
      [--min-days 14] [--method mail] [--jurisdiction VA] [--json]
  python3 scripts/date_check.py due --served 2027-01-04 --days 21 \
      [--method mail] [--jurisdiction VA] [--json]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from typing import Dict, List, Optional, Tuple

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

_WEEKDAY_ALIASES = {
    "mon": 0, "monday": 0,
    "tue": 1, "tues": 1, "tuesday": 1,
    "wed": 2, "weds": 2, "wednesday": 2,
    "thu": 3, "thur": 3, "thurs": 3, "thursday": 3,
    "fri": 4, "friday": 4,
    "sat": 5, "saturday": 5,
    "sun": 6, "sunday": 6,
}

_MONTH_ALIASES = {
    "jan": 1, "january": 1, "feb": 2, "february": 2, "mar": 3, "march": 3,
    "apr": 4, "april": 4, "may": 5, "jun": 6, "june": 6, "jul": 7, "july": 7,
    "aug": 8, "august": 8, "sep": 9, "sept": 9, "september": 9,
    "oct": 10, "october": 10, "nov": 11, "november": 11, "dec": 12, "december": 12,
}

DATA_NOTE = "Rules/data as of the AttorneyOS snapshot, Nov 2026."
CALENDAR_ONLY = (
    "Calendar facts only. Legal effect needs a rule from the checklist or the user. "
    "Verify holidays against the court's own closing calendar."
)

# ---------------------------------------------------------------------------
# Holidays (ported from the source calendar module)
# ---------------------------------------------------------------------------

FEDERAL_LABEL = "federal list, 5 U.S.C. 6103"
VA_LABEL = "Virginia addition from the source list; verify current Va. Code 2.2-3300"
LEE_JACKSON_NOTE = (
    "verify: the source list includes Lee-Jackson Day, but Virginia removed it as a "
    "state holiday in 2020 (and added Election Day, which the source list omits)"
)


def _observed(day: dt.date) -> dt.date:
    """Saturday holiday -> preceding Friday; Sunday holiday -> following Monday."""
    if day.weekday() == 5:
        return day - dt.timedelta(days=1)
    if day.weekday() == 6:
        return day + dt.timedelta(days=1)
    return day


def _nth_weekday(year: int, month: int, weekday: int, n: int) -> dt.date:
    """Nth occurrence of weekday (0 = Monday) in a month."""
    first = dt.date(year, month, 1)
    offset = (weekday - first.weekday()) % 7
    return first + dt.timedelta(days=offset + 7 * (n - 1))


def _last_weekday(year: int, month: int, weekday: int) -> dt.date:
    nxt = dt.date(year + (month // 12), (month % 12) + 1, 1)
    last = nxt - dt.timedelta(days=1)
    return last - dt.timedelta(days=(last.weekday() - weekday) % 7)


def federal_holidays(year: int) -> Dict[dt.date, str]:
    """Observed federal holidays whose holiday year is `year`.

    An observed date can fall in the prior calendar year (New Year's Day on a
    Saturday is observed on December 31).
    """
    return {
        _observed(dt.date(year, 1, 1)): "New Year's Day",
        _nth_weekday(year, 1, 0, 3): "Martin Luther King Jr. Day",
        _nth_weekday(year, 2, 0, 3): "Washington's Birthday",
        _last_weekday(year, 5, 0): "Memorial Day",
        _observed(dt.date(year, 6, 19)): "Juneteenth",
        _observed(dt.date(year, 7, 4)): "Independence Day",
        _nth_weekday(year, 9, 0, 1): "Labor Day",
        _nth_weekday(year, 10, 0, 2): "Columbus Day",
        _observed(dt.date(year, 11, 11)): "Veterans Day",
        _nth_weekday(year, 11, 3, 4): "Thanksgiving Day",
        _observed(dt.date(year, 12, 25)): "Christmas Day",
    }


def va_additions(year: int) -> Dict[dt.date, str]:
    """The source's Virginia-only additions. Ported as-is; see LEE_JACKSON_NOTE."""
    thanksgiving = _nth_weekday(year, 11, 3, 4)
    return {
        _nth_weekday(year, 1, 4, 3): "Lee-Jackson Day",
        thanksgiving + dt.timedelta(days=1): "Day after Thanksgiving",
        _observed(dt.date(year, 12, 24)): "Christmas Eve",
    }


def _is_va(jurisdiction: Optional[str]) -> bool:
    j = (jurisdiction or "").upper()
    return j == "VA" or j.startswith("VA-") or j.startswith("VA_")


def holiday_names(day: dt.date, jurisdiction: Optional[str] = None) -> List[str]:
    """Possible-holiday labels for a date. Empty list when none."""
    out: List[str] = []
    for year in (day.year, day.year + 1):
        name = federal_holidays(year).get(day)
        if name:
            out.append(f"{name} ({FEDERAL_LABEL})")
        if _is_va(jurisdiction):
            va_name = va_additions(year).get(day)
            if va_name:
                label = f"{va_name} ({VA_LABEL})"
                if va_name == "Lee-Jackson Day":
                    label += f" [{LEE_JACKSON_NOTE}]"
                out.append(label)
    return out


def is_court_day(day: dt.date, jurisdiction: Optional[str] = None) -> bool:
    return day.weekday() < 5 and not holiday_names(day, jurisdiction)


def next_court_day(day: dt.date, jurisdiction: Optional[str] = None) -> dt.date:
    while not is_court_day(day, jurisdiction):
        day += dt.timedelta(days=1)
    return day


def day_flags(day: dt.date, jurisdiction: Optional[str] = None) -> List[str]:
    flags = []
    if day.weekday() >= 5:
        flags.append(f"weekend ({WEEKDAYS[day.weekday()]})")
    for name in holiday_names(day, jurisdiction):
        flags.append(f"possible holiday: {name}")
    return flags


# ---------------------------------------------------------------------------
# Virginia Rule 1:7 service-method additions (from the source rulebook text)
# ---------------------------------------------------------------------------

VA_RULE_1_7 = {
    "hand": (0, "Rule 1:7(a)(1): manual delivery no later than 5:00 p.m. (or same-day commercial delivery)"),
    "fax": (0, "Rule 1:7(a)(2): facsimile completed no later than 5:00 p.m."),
    "email": (0, "Rule 1:7(a)(3): electronic mail transmitted no later than 5:00 p.m."),
    "overnight": (1, "Rule 1:7(b)(1): commercial delivery service before midnight for next-day delivery"),
    "after-5pm": (1, "Rule 1:7(b)(2): manual delivery, fax, or email completed after 5:00 p.m. but before midnight"),
    "mail": (3, "Rule 1:7(c): service by mail"),
}
RULE_1_7_SCOPE = (
    "[VA] Rule 1:7 adds days when a party must act within a prescribed period after "
    "service of a paper upon counsel of record. Whether it applies to this period is a "
    "legal question: verify."
)


def service_days_added(method: Optional[str], jurisdiction: Optional[str]) -> Optional[Tuple[int, str]]:
    """Days added for the service method, or None when not modeled."""
    if not method or not _is_va(jurisdiction):
        return None
    return VA_RULE_1_7.get(method.lower())


# ---------------------------------------------------------------------------
# Date mentions in text
# ---------------------------------------------------------------------------

_WD = r"(?:mon|tues?|wed(?:s|nes)?|thu(?:rs?)?|fri|sat(?:ur)?|sun)(?:day)?\.?"
_MON = (
    r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?"
    r"|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\.?"
)
_SUFFIX = r"(?:st|nd|rd|th)?"
_PRE = rf"(?:(?P<wd1>{_WD})\s*,?\s+(?:the\s+)?)?"
_POST = rf"(?:\s*\(\s*(?P<wd2>{_WD})\s*\))?"

_PATTERNS = [
    # Monday, March 9, 2027 / Mar. 9th, 2027 (Tuesday)
    re.compile(rf"\b{_PRE}(?P<mon>{_MON})\s+(?P<day>\d{{1,2}}){_SUFFIX},?\s+(?P<year>\d{{4}})\b{_POST}", re.I),
    # Tuesday, the 9th day of March, 2027
    re.compile(rf"\b{_PRE}(?P<day>\d{{1,2}}){_SUFFIX}\s+day\s+of\s+(?P<mon>{_MON})\s*,?\s+(?P<year>\d{{4}})\b{_POST}", re.I),
    # 3/9/2027
    re.compile(rf"\b{_PRE}(?P<mnum>\d{{1,2}})/(?P<day>\d{{1,2}})/(?P<year>\d{{4}})\b{_POST}", re.I),
    # 2027-03-09
    re.compile(rf"\b{_PRE}(?P<year>\d{{4}})-(?P<mnum>\d{{2}})-(?P<day>\d{{2}})\b{_POST}", re.I),
]


def _weekday_index(word: Optional[str]) -> Optional[int]:
    if not word:
        return None
    return _WEEKDAY_ALIASES.get(word.lower().rstrip(".").strip())


def _month_index(match: "re.Match[str]") -> Optional[int]:
    gd = match.groupdict()
    if gd.get("mnum"):
        return int(gd["mnum"])
    return _MONTH_ALIASES.get((gd.get("mon") or "").lower().rstrip("."))


def find_dates(text: str, jurisdiction: Optional[str] = None) -> List[dict]:
    """Every date mention in `text`, in order, with weekday checks and flags."""
    spans: List[Tuple[int, int]] = []
    found: List[dict] = []
    for pattern in _PATTERNS:
        for m in pattern.finditer(text):
            start, end = m.span()
            if any(start < e and end > s for s, e in spans):
                continue
            spans.append((start, end))
            month = _month_index(m)
            claimed_idx = _weekday_index(m.group("wd1") or m.group("wd2"))
            entry = {
                "text": m.group(0),
                "line": text.count("\n", 0, start) + 1,
                "offset": start,
                "iso": None,
                "weekday": None,
                "claimed_weekday": WEEKDAYS[claimed_idx] if claimed_idx is not None else None,
                "weekday_mismatch": False,
                "invalid": False,
                "flags": [],
            }
            try:
                day = dt.date(int(m.group("year")), month or 0, int(m.group("day")))
            except (TypeError, ValueError):
                entry["invalid"] = True
                entry["flags"].append("not a real calendar date")
                found.append(entry)
                continue
            entry["iso"] = day.isoformat()
            entry["weekday"] = WEEKDAYS[day.weekday()]
            if claimed_idx is not None and claimed_idx != day.weekday():
                entry["weekday_mismatch"] = True
                entry["flags"].append(
                    f"weekday mismatch: text says {WEEKDAYS[claimed_idx]}, {day.isoformat()} is a {WEEKDAYS[day.weekday()]}"
                )
            entry["flags"].extend(day_flags(day, jurisdiction))
            found.append(entry)
    found.sort(key=lambda e: e["offset"])
    return found


# ---------------------------------------------------------------------------
# Intervals and due dates
# ---------------------------------------------------------------------------


def parse_iso(value: str) -> dt.date:
    try:
        return dt.date.fromisoformat(value)
    except ValueError as exc:
        raise SystemExit(f"date must be YYYY-MM-DD, got {value!r}") from exc


def interval(start: dt.date, end: dt.date, jurisdiction: Optional[str] = None,
             min_days: Optional[int] = None, method: Optional[str] = None) -> dict:
    """Calendar days and court days from `start` (excluded) to `end` (included)."""
    calendar_days = (end - start).days
    court_days = 0
    step = 1 if calendar_days >= 0 else -1
    day = start
    for _ in range(abs(calendar_days)):
        day += dt.timedelta(days=step)
        if is_court_day(day, jurisdiction):
            court_days += step
    result = {
        "start": start.isoformat(),
        "start_weekday": WEEKDAYS[start.weekday()],
        "end": end.isoformat(),
        "end_weekday": WEEKDAYS[end.weekday()],
        "calendar_days": calendar_days,
        "court_days": court_days,
        "end_flags": day_flags(end, jurisdiction),
        "jurisdiction": jurisdiction,
        "notes": [CALENDAR_ONLY],
    }
    if min_days is not None:
        result["min_days"] = min_days
        result["meets_min_calendar_days"] = calendar_days >= min_days
        result["shortfall_days"] = max(0, min_days - calendar_days)
    added = service_days_added(method, jurisdiction)
    if method:
        result["method"] = method
        if added is None:
            result["notes"].append(
                f"No service-method addition is modeled for method {method!r} in jurisdiction "
                f"{jurisdiction!r}. Supply the governing rule."
            )
        else:
            days, label = added
            result["service_days_if_rule_1_7_applies"] = days
            result["notes"].append(f"{label}: {days} day(s). {RULE_1_7_SCOPE}")
            if min_days is not None:
                result["min_days_if_rule_1_7_applies"] = min_days + days
                result["meets_min_if_rule_1_7_applies"] = calendar_days >= min_days + days
    return result


def due_date(served: dt.date, days: int, method: Optional[str] = None,
             jurisdiction: Optional[str] = None) -> dict:
    """Raw due date = served + days (+ service-method days when modeled)."""
    added = service_days_added(method, jurisdiction)
    extra = added[0] if added else 0
    raw = served + dt.timedelta(days=days + extra)
    rolled = next_court_day(raw, jurisdiction)
    result = {
        "served": served.isoformat(),
        "served_weekday": WEEKDAYS[served.weekday()],
        "period_days": days,
        "service_days_added": extra,
        "due_raw": raw.isoformat(),
        "due_raw_weekday": WEEKDAYS[raw.weekday()],
        "due_flags": day_flags(raw, jurisdiction),
        "next_court_day_if_rolled": rolled.isoformat(),
        "jurisdiction": jurisdiction,
        "notes": [CALENDAR_ONLY],
    }
    if added:
        result["notes"].append(f"{added[1]}: {added[0]} day(s) added. {RULE_1_7_SCOPE}")
    elif method:
        result["notes"].append(
            f"No service-method addition is modeled for method {method!r} in jurisdiction "
            f"{jurisdiction!r}. Supply the governing rule."
        )
    if rolled != raw:
        result["notes"].append(
            "The raw due date is not a court day. Rolling forward to the next court day is "
            "how the source deadline engine rounds filing deadlines; verify the governing "
            "computation rule."
        )
    return result


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _print(obj: dict, as_json: bool) -> None:
    if as_json:
        print(json.dumps(obj, indent=2))
        return
    for key, value in obj.items():
        if key == "notes":
            continue
        print(f"{key}: {value}")
    for note in obj.get("notes", []):
        print(f"note: {note}")


def _scan_report(path: str, mentions: List[dict], jurisdiction: Optional[str]) -> str:
    lines = [f"Dates found in {path} (jurisdiction {jurisdiction or 'not set'}):"]
    if not mentions:
        lines.append("  (none)")
    for m in mentions:
        head = f"  line {m['line']}: \"{m['text']}\""
        if m["invalid"]:
            lines.append(f"{head} -> INVALID DATE")
            continue
        flags = f"  ** {'; '.join(m['flags'])}" if m["flags"] else ""
        lines.append(f"{head} -> {m['iso']} ({m['weekday']}){flags}")
    mismatches = sum(1 for m in mentions if m["weekday_mismatch"])
    invalid = sum(1 for m in mentions if m["invalid"])
    weekend = sum(1 for m in mentions if any(f.startswith("weekend") for f in m["flags"]))
    holiday = sum(1 for m in mentions if any(f.startswith("possible holiday") for f in m["flags"]))
    lines.append(
        f"Summary: {mismatches} weekday mismatch(es); {invalid} invalid date(s); "
        f"{weekend} weekend date(s); {holiday} possible holiday(s)."
    )
    lines.append(CALENDAR_ONLY)
    lines.append(DATA_NOTE)
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Deterministic calendar checks (calendar facts only).")
    sub = parser.add_subparsers(dest="command", required=True)

    p_wd = sub.add_parser("weekday", help="weekday of a date; optional check against a claimed weekday")
    p_wd.add_argument("date")
    p_wd.add_argument("--claimed")
    p_wd.add_argument("--jurisdiction")
    p_wd.add_argument("--json", action="store_true")

    p_scan = sub.add_parser("scan", help="find dates in a text file and check weekdays")
    p_scan.add_argument("file")
    p_scan.add_argument("--jurisdiction")
    p_scan.add_argument("--json", action="store_true")

    p_int = sub.add_parser("interval", help="days between two dates")
    p_int.add_argument("--start", required=True, help="e.g. date of service or date of the notice")
    p_int.add_argument("--end", required=True, help="e.g. date of the deposition or hearing")
    p_int.add_argument("--min-days", type=int, help="minimum days from a rule or order the user supplied")
    p_int.add_argument("--method", choices=sorted(VA_RULE_1_7))
    p_int.add_argument("--jurisdiction")
    p_int.add_argument("--json", action="store_true")

    p_due = sub.add_parser("due", help="served date + N days (+ service-method days)")
    p_due.add_argument("--served", required=True)
    p_due.add_argument("--days", type=int, required=True)
    p_due.add_argument("--method", choices=sorted(VA_RULE_1_7))
    p_due.add_argument("--jurisdiction")
    p_due.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)

    if args.command == "weekday":
        day = parse_iso(args.date)
        out = {
            "date": day.isoformat(),
            "weekday": WEEKDAYS[day.weekday()],
            "flags": day_flags(day, args.jurisdiction),
            "notes": [CALENDAR_ONLY],
        }
        if args.claimed:
            idx = _weekday_index(args.claimed)
            out["claimed_weekday"] = args.claimed
            out["weekday_mismatch"] = idx is None or idx != day.weekday()
        _print(out, args.json)
        return 0

    if args.command == "scan":
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
        mentions = find_dates(text, args.jurisdiction)
        if args.json:
            print(json.dumps({"file": args.file, "jurisdiction": args.jurisdiction,
                              "dates": mentions, "notes": [CALENDAR_ONLY, DATA_NOTE]}, indent=2))
        else:
            print(_scan_report(args.file, mentions, args.jurisdiction))
        return 0

    if args.command == "interval":
        out = interval(parse_iso(args.start), parse_iso(args.end), args.jurisdiction,
                       args.min_days, args.method)
        _print(out, args.json)
        return 0

    if args.command == "due":
        out = due_date(parse_iso(args.served), args.days, args.method, args.jurisdiction)
        _print(out, args.json)
        return 0

    return 2  # pragma: no cover


if __name__ == "__main__":
    sys.exit(main())
