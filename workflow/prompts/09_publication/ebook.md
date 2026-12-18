# Proof the reflowable EPUB

## Attach or paste

- The current build/project.zip, including workflow/.
- If the build is local, attach build/ebook.epub and any actionable validator or device notes. Otherwise no extra file.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names ebook. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Proof the reflowable EPUB.
Build make epub and run make epubcheck when available. Inspect the package and reading order, linked navigation, cover or title treatment, notes and return links, bibliography, equations, image scaling and tables. Inspect representative pages on an available reader. Correct format-specific defects at their source. If tools are missing, request the exact local build and diagnostics as a separate follow-up.

Finish when the EPUB has been built and checked, with untested reader behavior explicitly recorded.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
