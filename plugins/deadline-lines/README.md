# Deadline Lines

Ask Claude "what is due?" and see overdue and upcoming deadlines. You keep each deadline as one line in a Markdown to-do file. The skill tells Claude to take today's date from the system clock and to calculate the days, instead of counting them from memory.

```
- due: 2026-12-10 | lead: 3 days | Send the quote to Company A
```

## Install

In Claude Code 2.1.275 or later:

```
/plugin install deadline-lines --marketplace nami-unveil/deadline-lines
```

## What you can ask

- "Good morning. What is due?" shows overdue and upcoming deadlines.
- "The quote is due on December 10." adds a deadline line once you agree.
- "I sent the quote." marks the line as done and keeps it as a record.

`lead` sets how many days ahead a deadline starts to appear. Without it, a deadline appears 7 days ahead.

## 日本語での使い方

やることの一覧（Markdown）に、期限を1行で書いておきます。Claudeは今日の日付をパソコンの時計から取り、残り日数を計算して答えます。

```
- 期限: 2026-12-10 ｜ リード: 3日 ｜ A社へ見積書を送る
```

- 「おはよう」「期限は？」で、過ぎた期限と近い期限を出します
- 「見積書は12月10日まで」と話すと、確認のうえで1行足します
- 済んだ期限は取り消し線で囲み、記録として残します

## What it does and reads

- The plugin contains one skill, which is written instructions. It ships no scripts and installs nothing.
- Claude reads the to-do file you name, `backlog.md` by default, and runs a date calculation with the tools it already has.
- Claude edits your to-do file only when you ask it to add or complete a deadline.
- The plugin sends nothing to other services and collects no data.

## Privacy

See the [Privacy Policy](https://github.com/nami-unveil/deadline-lines/blob/main/plugins/deadline-lines/PRIVACY.md).

## Troubleshooting

- **Claude asks for a file**: tell it which file holds your deadlines.
- **A deadline does not appear**: check that the date is written as `YYYY-MM-DD`. Lines inside code blocks, struck-through lines, and lines under a `## Done` or `## 完了` heading are skipped.
- **Public holidays** are not considered.

Questions and problems: https://github.com/nami-unveil/deadline-lines/issues

## License

MIT
