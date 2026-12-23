---
name: deadlines
description: Show upcoming and overdue deadlines from the user's Markdown to-do file, or add and complete a deadline line. Use when the user asks what is due, starts the day ("good morning", "おはよう"), asks about 期限 or 締切, or mentions a new task with a due date.
---

# Deadlines

Deadlines live in a Markdown to-do file, one line each. A script counts the days. Never work out weekdays or remaining days yourself.

## Find the to-do file

Use the file the user names. Otherwise use `backlog.md` in the current project. If neither exists, ask which file to use, or offer to create `backlog.md`. Do not search other folders.

If the user only greeted you and there is no to-do file, just greet them back. Do not ask about files.

## Show what is due

Run the script with the path of the to-do file:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/deadline_check.py" backlog.md
```

Add `--lang ja` when the user writes in Japanese. You can pass several files. On Windows, use `py -3` if `python3` is not available.

- Report every deadline in the output, with the remaining days exactly as printed.
- If the output says a file was not found or a date could not be read, tell the user. Do not report it as "nothing due".

## Add a deadline

When a task with a due date comes up, propose one line and add it once the user agrees:

```
- due: 2026-12-10 | lead: 3 days | Send the quote to Company A
```

In Japanese files:

```
- 期限: 2026-12-10 ｜ リード: 3日 ｜ A社へ見積書を送る
```

`lead` is how many days ahead the line starts to appear. The default is 7. Match the style already used in the file.

## Complete a deadline

Wrap the finished part in `~~ ~~` and note the date. Do not delete the line, because it is the record of what was done.
