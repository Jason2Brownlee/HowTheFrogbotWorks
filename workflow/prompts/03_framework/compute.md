# Decide whether running the bot would change the explanation

## Attach or paste

- The current build/project.zip, including workflow/.
- Nothing else. No paper or prior chat is needed.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names compute. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Decide whether running the bot would change the explanation.
Name any claim in the current chapters that reading the code cannot settle, such as the effect of a jump-prediction formula or a timing constant. Decide whether a bounded executable check would settle it, for example compiling 0.12c with a QuakeC compiler, an instrumented run that prints traces, or a small re-implementation of one formula under workflow/models. Set report.experiment to false. If a check is worth doing, add one bounded task to insert with exact commands for me to run locally, otherwise record why the book can proceed without one.

Finish when each code-unsettled claim is either scheduled for one bounded check or narrowed in the book.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
