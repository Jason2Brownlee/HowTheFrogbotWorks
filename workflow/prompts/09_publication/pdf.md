# Proof the linked PDF

## Attach or paste

- The current build/project.zip, including workflow/.
- If the build is local, attach build/manuscript.pdf and relevant typesetting warnings. Mention whether a separate print interior is wanted.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names pdf. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Proof the linked PDF.
Run make pdf. Check title and copyright, contents, reading order, headings, running heads, footnotes, printed URLs, internal links, table breaks, glyphs, math, vector labels, grayscale and margins on the rendered pages. Resolve warnings in source. If a print interior is wanted, queue a separate make paperback proof. Recheck EPUB only where the shared source changed.

Finish when a readable 6 × 9 linked PDF has been inspected and residual print risks recorded.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
