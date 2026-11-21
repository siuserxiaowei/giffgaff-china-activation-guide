#!/usr/bin/env python3
"""Generate an .ics calendar reminder for UK giffgaff 180-day keep-number rule.

Zero external dependencies (Python 3 standard library only).
"""

from __future__ import annotations

import argparse
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import uuid


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a giffgaff 180-day keep-number reminder (.ics)."
    )
    parser.add_argument(
        "--last-activity",
        type=str,
        default=date.today().isoformat(),
        help="Date of last chargeable SMS/call/top-up in YYYY-MM-DD format (default: today).",
    )
    parser.add_argument(
        "--remind-days",
        type=int,
        default=150,
        help="Days after last activity to trigger the reminder (default: 150, 30 days before 180-day cutoff).",
    )
    parser.add_argument(
        "--number",
        type=str,
        default="",
        help="Optional UK phone number label (e.g. +447123456789).",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="giffgaff-keep-number-reminder.ics",
        help="Output .ics file path (default: giffgaff-keep-number-reminder.ics).",
    )
    return parser.parse_args()


def build_ics(last_activity: date, remind_days: int, number: str) -> str:
    if not (1 <= remind_days <= 179):
        raise ValueError("--remind-days must be between 1 and 179.")

    remind_date = last_activity + timedelta(days=remind_days)
    deadline_date = last_activity + timedelta(days=180)
    end_date = remind_date + timedelta(days=1)
    dtstamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    uid = f"{uuid.uuid4()}@getgiffgaff.com"

    label = f" ({number.strip()})" if number.strip() else ""
    summary = f"giffgaff Keep-Number Action Due{label}"
    description = (
        f"Last chargeable activity: {last_activity.isoformat()}\\n"
        f"180-day deactivation deadline: {deadline_date.isoformat()}\\n"
        "Action: Send 1 chargeable SMS (approx. 0.30 GBP), make a short call, or top up Credit.\\n"
        "Note: Receiving free SMS does NOT reset the 180-day timer.\\n"
        "Guide & online calculator: https://getgiffgaff.com/tools/keep-number-reminder/"
    )

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//getgiffgaff.com//giffgaff Keep-Number Reminder//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{dtstamp}",
        f"DTSTART;VALUE=DATE:{remind_date.strftime('%Y%m%d')}",
        f"DTEND;VALUE=DATE:{end_date.strftime('%Y%m%d')}",
        f"SUMMARY:{summary}",
        f"DESCRIPTION:{description}",
        "BEGIN:VALARM",
        "TRIGGER:-PT0M",
        "ACTION:DISPLAY",
        f"DESCRIPTION:{summary}",
        "END:VALARM",
        "END:VEVENT",
        "END:VCALENDAR",
    ]
    return "\r\n".join(lines) + "\r\n"


def main() -> None:
    args = parse_args()
    last_activity = date.fromisoformat(args.last_activity)
    ics_content = build_ics(last_activity, args.remind_days, args.number)
    out_path = Path(args.output)
    out_path.write_text(ics_content, encoding="utf-8", newline="")
    remind_date = last_activity + timedelta(days=args.remind_days)
    deadline_date = last_activity + timedelta(days=180)
    print(f"Created: {out_path.resolve()}")
    print(f"Reminder date ({args.remind_days}d): {remind_date.isoformat()}")
    print(f"180-day deadline: {deadline_date.isoformat()}")


if __name__ == "__main__":
    main()
