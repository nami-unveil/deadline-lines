#!/usr/bin/env python3
"""Markdown のやることの一覧から「期限行」を拾い、近づいている期限を出す。

AI に「今日は何曜日で、どの期限が近いか」を頭の中で数えさせると、
1日ずれたり、期限を落としたりする。判定はこのスクリプトに任せ、
AI には出力をそのままタスクとして扱わせる。

期限行の書式（日付の部分だけが厳密。内容は自由）:
    - 期限: 2026-12-10 ｜ リード: 3日 ｜ 見積書を送る

使い方:
    python3 deadline_check.py                      # ./backlog.md を読む
    python3 deadline_check.py todo.md work.md      # 複数の一覧を読む
    python3 deadline_check.py --date 2026-12-01    # 任意の日として試す

必要なもの: Python 3.9 以上（標準ライブラリだけで動く）
祝日は判定しない。
"""

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

WEEKDAY_JA = ["月", "火", "水", "木", "金", "土", "日"]
DEFAULT_LEAD = 7

DEADLINE_RE = re.compile(
    r"期限:\s*(\d{4})-(\d{2})-(\d{2})"
    r"(?:\s*[｜|]\s*リード:\s*(\d+)\s*日)?"
    r"(?:\s*[｜|]\s*(.*))?"
)
HEADING_RE = re.compile(r"^(#{2,4})\s+(.*)$")


def collect_deadlines(path, today, default_lead):
    """一覧から期限行を集め、(残り日数, 見出し, 内容, 期限日) のリストを返す。"""
    found = []
    heading = path.stem
    done_section = False
    in_code = False
    for line in path.read_text(encoding="utf-8").splitlines():
        # 書き方の説明（``` で囲んだ見本）の中は拾わない
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m_head = HEADING_RE.match(line)
        if m_head:
            level, title = len(m_head.group(1)), m_head.group(2).strip()
            if level == 2:
                # 「## 完了」で始まる節より下は拾わない
                done_section = title.startswith("完了")
            if level >= 3:
                heading = title
            continue
        if done_section:
            continue
        # 取り消し線のついた行は、済んだものとして拾わない
        if "~~" in line:
            continue
        m = DEADLINE_RE.search(line)
        if not m:
            continue
        try:
            due = dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            print(f"（注意）日付として読めない期限行: {line.strip()}")
            continue
        lead = int(m.group(4)) if m.group(4) else default_lead
        note = (m.group(5) or "").strip().replace("**", "")
        days = (due - today).days
        if days <= lead:
            found.append((days, heading, note, due))
    return found


def main():
    parser = argparse.ArgumentParser(description="期限行から、近づいている期限を出す")
    parser.add_argument("files", nargs="*", default=["backlog.md"], help="読む一覧（既定: ./backlog.md）")
    parser.add_argument("--date", help="今日として扱う日付（YYYY-MM-DD）")
    parser.add_argument("--lead", type=int, default=DEFAULT_LEAD, help=f"リードを省いた行の既定（日・既定 {DEFAULT_LEAD}）")
    args = parser.parse_args()

    today = dt.date.fromisoformat(args.date) if args.date else dt.date.today()

    deadlines = []
    for name in args.files:
        path = Path(name)
        if not path.is_file():
            # 見つからないことを「期限なし」と取り違えないよう、はっきり出す
            print(f"（注意）一覧が見つからない: {path}")
            continue
        deadlines.extend(collect_deadlines(path, today, args.lead))
    deadlines.sort(key=lambda x: x[0])

    print(f"{today.isoformat()}（{WEEKDAY_JA[today.weekday()]}）")
    print()
    if not deadlines:
        print("■ 近づいている期限: なし")
    else:
        print("■ 近づいている期限")
        for days, heading, note, due in deadlines:
            if days < 0:
                mark = f"⚠️ {-days}日超過"
            elif days == 0:
                mark = "★ 今日"
            else:
                mark = f"あと{days}日"
            label = note if note else heading
            print(f"  - [{mark}] {due.isoformat()} {label}（{heading}）")
    print()
    print("※ 祝日は判定していない。カレンダーの予定を優先する。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
