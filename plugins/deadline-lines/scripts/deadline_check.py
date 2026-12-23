#!/usr/bin/env python3
"""List upcoming and overdue deadlines written as single lines in Markdown files.

Line format (only the date is strict):
    - due: 2026-12-10 | lead: 3 days | Send the quote
    - 期限: 2026-12-10 ｜ リード: 3日 ｜ 見積書を送る

Usage:
    python3 deadline_check.py                    # reads ./backlog.md
    python3 deadline_check.py todo.md work.md    # reads several files
    python3 deadline_check.py --lang ja          # Japanese output
    python3 deadline_check.py --date 2026-12-01  # pretend today is this date

Python 3.9+, standard library only. Reads files and never writes them.
Public holidays are not considered.
"""

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

DEFAULT_LEAD = 7

DEADLINE_RE = re.compile(
    r"(?:期限|\bdue):\s*(\d{4})-(\d{2})-(\d{2})"
    r"(?:\s*[｜|]\s*(?:リード|lead):\s*(\d+)\s*(?:日|days?|d)?)?"
    r"(?:\s*[｜|]\s*(.*))?",
    re.IGNORECASE,
)
HEADING_RE = re.compile(r"^(#{2,4})\s+(.*)$")
DONE_HEADINGS = ("完了", "done", "completed")

TEXT = {
    "en": {
        "weekdays": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "today_line": "{date} ({weekday})",
        "none": "Upcoming deadlines: none",
        "title": "Upcoming deadlines",
        "overdue": "{n} day(s) overdue",
        "today": "today",
        "left": "{n} day(s) left",
        "item": "  - [{mark}] {due} {label} ({heading})",
        "missing": "WARNING: file not found: {path}",
        "bad_date": "WARNING: could not read this date: {line}",
        "note": "Public holidays are not considered.",
    },
    "ja": {
        "weekdays": ["月", "火", "水", "木", "金", "土", "日"],
        "today_line": "{date}（{weekday}）",
        "none": "近づいている期限: なし",
        "title": "近づいている期限",
        "overdue": "{n}日超過",
        "today": "今日",
        "left": "あと{n}日",
        "item": "  - [{mark}] {due} {label}（{heading}）",
        "missing": "（注意）一覧が見つからない: {path}",
        "bad_date": "（注意）日付として読めない期限行: {line}",
        "note": "祝日は判定していない。",
    },
}


def collect_deadlines(path, today, default_lead, text):
    """Return (days left, heading, note, due date) for each line inside its lead time."""
    found = []
    heading = path.stem
    done_section = False
    in_code = False
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m_head = HEADING_RE.match(line)
        if m_head:
            level, title = len(m_head.group(1)), m_head.group(2).strip()
            if level == 2:
                done_section = title.lower().startswith(DONE_HEADINGS)
            heading = title
            continue
        if done_section or "~~" in line:
            continue
        m = DEADLINE_RE.search(line)
        if not m:
            continue
        try:
            due = dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            print(text["bad_date"].format(line=line.strip()))
            continue
        lead = int(m.group(4)) if m.group(4) else default_lead
        note = (m.group(5) or "").strip().replace("**", "")
        days = (due - today).days
        if days <= lead:
            found.append((days, heading, note, due))
    return found


def main():
    parser = argparse.ArgumentParser(description="List deadlines found in Markdown files")
    parser.add_argument("files", nargs="*", default=["backlog.md"], help="files to read (default: ./backlog.md)")
    parser.add_argument("--date", help="date to treat as today (YYYY-MM-DD)")
    parser.add_argument("--lead", type=int, default=DEFAULT_LEAD, help=f"days ahead for lines without a lead (default: {DEFAULT_LEAD})")
    parser.add_argument("--lang", choices=sorted(TEXT), default="en", help="output language (default: en)")
    args = parser.parse_args()

    # Windows consoles may default to an encoding that cannot print Japanese.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    text = TEXT[args.lang]
    today = dt.date.fromisoformat(args.date) if args.date else dt.date.today()

    deadlines = []
    missing = False
    for name in args.files:
        path = Path(name)
        if not path.is_file():
            # Say so clearly, so a missing file is never mistaken for "nothing due".
            print(text["missing"].format(path=path))
            missing = True
            continue
        deadlines.extend(collect_deadlines(path, today, args.lead, text))
    deadlines.sort(key=lambda item: item[0])

    print(text["today_line"].format(date=today.isoformat(), weekday=text["weekdays"][today.weekday()]))
    print()
    if deadlines:
        print(text["title"])
        for days, heading, note, due in deadlines:
            if days < 0:
                mark = text["overdue"].format(n=-days)
            elif days == 0:
                mark = text["today"]
            else:
                mark = text["left"].format(n=days)
            print(text["item"].format(mark=mark, due=due.isoformat(), label=note or heading, heading=heading))
    elif not missing:
        print(text["none"])
    print()
    print(text["note"])
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
