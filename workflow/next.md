# Make the excerpt checker find every labeled excerpt

## Attach or paste

- The current build/project.zip, including workflow/.
- No extra files.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names follow_0020_03. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Make the excerpt checker find every labeled excerpt.
Fix workflow/tools/check_excerpts.py (finding F9 of workflow/research/reviews/001_code_check_chapter_01.md): accept a From label naming a .qc file anywhere in the paragraph immediately before a ```c block, not only on a line that starts with From, and exit non-zero, naming the line, for any ```c block without a label. Run it on chapters 1-8 and report the segment counts; fix any newly exposed mismatch only by recording it for that chapter's code check, not by editing other chapters here. Update the tool's docstring.

Finish when the checker reports all 4 Chapter 1 blocks and the Chapter 2 block at line 311 as checked, and fails on an unlabeled c block.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
