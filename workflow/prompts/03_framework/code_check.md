# Check the chapter against the code

## Attach or paste

- The current build/project.zip, including workflow/.
- Nothing else. No paper or prior chat is needed.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names code_check. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Check the chapter against the code.
Act as a skeptical QuakeC programmer with the stored source open. Verify that every excerpt matches the source exactly apart from marked omissions, that every call-graph edge and caller exists, that each behavioral claim follows from the code path rather than a comment or readme, that nothing from 0.13 or id's base is presented as 0.12c or as Field's, and that no relevant caller, branch or special case is missing. File the review under workflow/research/reviews/. Also check that each decisive input carries the right classification (map data, tuned constant, derived constant, skill setting, general logic) and that nothing outside the stopping rule in project.md was added.

Finish when every excerpt and claim in the chapter is confirmed against the code or a repair is queued.

Act as an independent reviewer. Read the entire relevant snapshot first. Follow the gate rubric in workflow/instructions.md. Return a verdict with evidence and prioritized repairs. Queue each necessary correction and a focused recheck. Do not demand approval or start the repairs here.

Planning preview only. The preceding task will supply the named subject before this prompt becomes active.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
