# Deadline Lines

Ask Claude "what is due?" and get an answer you can trust. You keep each deadline as one line in a Markdown to-do file. A small script counts the days, so Claude does not have to guess weekdays or remaining days.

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

やることの一覧（Markdown）に、期限を1行で書いておきます。日数の計算はスクリプトがするので、Claudeが曜日や残り日数を数え間違えることがありません。

```
- 期限: 2026-12-10 ｜ リード: 3日 ｜ A社へ見積書を送る
```

- 「おはよう」「期限は？」で、過ぎた期限と近い期限を出します
- 「見積書は12月10日まで」と話すと、確認のうえで1行足します
- 済んだ期限は取り消し線で囲み、記録として残します

## What it runs and reads

- It runs one Python script, `scripts/deadline_check.py`. It needs Python 3.9 or later and no other packages.
- The script reads only the to-do files passed to it, `backlog.md` by default. It never writes files.
- Claude edits your to-do file only when you ask it to add or complete a deadline.
- The plugin sends nothing over the network and collects no data.

## Troubleshooting

- **"file not found"**: tell Claude which file holds your deadlines.
- **A deadline does not appear**: check that the date is written as `YYYY-MM-DD`. Lines inside code blocks, struck-through lines, and lines under a `## Done` or `## 完了` heading are skipped.
- **Public holidays** are not considered.

Questions and problems: https://github.com/nami-unveil/deadline-lines/issues

## License

MIT
