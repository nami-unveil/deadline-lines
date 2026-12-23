---
name: deadlines
description: Show upcoming and overdue deadlines from the user's Markdown to-do file, or add and complete a deadline line. Use when the user asks what is due, starts the day ("good morning", "おはよう"), asks about 期限 or 締切, or mentions a new task with a due date.
---

# Deadlines

Deadlines live in a Markdown to-do file, one line each:

```
- due: 2026-12-10 | lead: 3 days | Send the quote to Company A
- 期限: 2026-12-10 ｜ リード: 3日 ｜ A社へ見積書を送る
```

`lead` is how many days ahead the line starts to appear. The default is 7.

## Never count days in your head

Counting weekdays and remaining days from memory produces answers that look right and are off by one. Always do both of these with a tool that runs commands or code:

1. Get today's date and weekday from the system clock.
2. Calculate the difference in days between today and each due date.

If you have no tool that can do this, say so and list the due dates without weekdays or remaining days.

## Find the to-do file

Use the file the user names. Otherwise use `backlog.md` in the current project. If neither exists, ask which file to use, or offer to create `backlog.md`. Do not search other folders.

If the user only greeted you and there is no to-do file, just greet them back. Do not ask about files.

## Show what is due

Read the whole file and collect every deadline line, except:

- lines struck through with `~~ ~~`
- lines inside code blocks
- lines under a level-2 heading that starts with `Done`, `Completed`, or `完了`

Then report, in the user's language, earliest due date first:

- overdue deadlines, with the number of days overdue
- deadlines due today
- deadlines whose remaining days are equal to or less than their `lead`, with the number of days left

Before you answer, check that every remaining deadline line in the file was either reported or is still outside its lead time. If a date does not exist, such as 2026-02-30, tell the user. If the file could not be read, say that. Never report it as "nothing due". Public holidays are not considered.

## Add a deadline

When a task with a due date comes up, propose one line and add it once the user agrees. Match the language and separators already used in the file.

## Complete a deadline

Wrap the finished part in `~~ ~~` and note the date. Do not delete the line, because it is the record of what was done.
