# Proof the linked PDF

## Attach or paste

- The current build/project.zip, including workflow/.
- If the build is local, attach build/manuscript.pdf and relevant typesetting warnings. Mention whether a separate print interior is wanted.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/context.md and only the task-specific material below. Confirm that workflow/next.md names pdf. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Proof the linked PDF.
Set the print edition to A4 (8.27 × 11.69 in), which KDP accepts. Update paperback.yaml, print_pdf.py (which still tests for 6 × 9) and any preview text, with KDP's gutter for the page count. Run make pdf. Check title and copyright, contents, reading order, headings, running heads, footnotes, printed URLs, internal links, table breaks, glyphs, math, vector labels, grayscale and margins on the rendered pages. Resolve warnings in source. If a print interior is wanted, include a make paperback proof here where feasible. Recheck EPUB only where the shared source changed. Long tables must continue on the next page with their header row repeated. Figures must stay beside the text that introduces them. Test the widest tables (A.1, B.4 and Chapters 5 to 7) and Appendix C first.

Finish when a readable A4 linked PDF has been inspected and residual print risks recorded.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip with every edit in it, small reader edits included. Ask for a manual change only when make apply cannot make it, and say why. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
