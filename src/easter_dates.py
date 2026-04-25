#!/usr/bin/env python3
"""Display Western and Orthodox Easter Sunday for a given year."""

from __future__ import annotations

import argparse
from datetime import date
from typing import Sequence


def gregorian_easter(year: int) -> date:
    """Return Western Easter Sunday for a Gregorian year."""
    a = year % 19
    b = year // 100
    c = year % 100
    d = b // 4
    e = b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i = c // 4
    k = c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = ((h + l - 7 * m + 114) % 31) + 1
    return date(year, month, day)


def orthodox_easter(year: int) -> date:
    """Return Orthodox Easter Sunday in the Gregorian calendar."""
    a = year % 4
    b = year % 7
    c = year % 19
    d = (19 * c + 15) % 30
    e = (2 * a + 4 * b - d + 34) % 7
    month = (d + e + 114) // 31
    day = ((d + e + 114) % 31) + 1
    return julian_to_gregorian(year, month, day)


def julian_to_gregorian(year: int, month: int, day: int) -> date:
    """Convert a Julian calendar date to the Gregorian calendar."""
    julian_day_number = julian_to_jdn(year, month, day)
    return jdn_to_gregorian(julian_day_number)


def julian_to_jdn(year: int, month: int, day: int) -> int:
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    return day + ((153 * m + 2) // 5) + 365 * y + y // 4 - 32083


def jdn_to_gregorian(julian_day_number: int) -> date:
    a = julian_day_number + 32044
    b = (4 * a + 3) // 146097
    c = a - (146097 * b) // 4
    d = (4 * c + 3) // 1461
    e = c - (1461 * d) // 4
    m = (5 * e + 2) // 153
    day = e - (153 * m + 2) // 5 + 1
    month = m + 3 - 12 * (m // 10)
    year = 100 * b + d - 4800 + (m // 10)
    return date(year, month, day)


def ordinal_suffix(day: int) -> str:
    if 10 <= day % 100 <= 20:
        return "th"
    return {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")


def format_date(value: date) -> str:
    return f"{value.day}{ordinal_suffix(value.day)} {value.strftime('%B %Y')}"


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Show Western and Orthodox Easter Sunday for a year."
    )
    parser.add_argument(
        "year",
        nargs="?",
        type=int,
        default=date.today().year,
        help="Gregorian year to display (defaults to the current year).",
    )
    args = parser.parse_args(argv)
    if not 1 <= args.year <= 9999:
        parser.error("year must be between 1 and 9999")
    return args


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    print(f"Christian Easter Sunday: {format_date(gregorian_easter(args.year))}")
    print(f"Orthodox Easter Sunday:  {format_date(orthodox_easter(args.year))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
