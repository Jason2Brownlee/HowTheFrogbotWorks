# Generate the file and function index appendix

## Attach or paste

- The current build/project.zip, including workflow/.
- Nothing else. No paper or prior chat is needed.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names appendix_index. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Generate the file and function index appendix.
Write content/docs/appendix-c-function-index.md, titled 'Appendix C — File and function index', weight 930. Generate it with a small standard-library script under workflow/tools from workflow/research/code_inventory.json and the final homes in workflow/research/chapter_map.md §4: one row per function, grouped by file, with lines, frame stage, home chapter as a working link, and the lineage label in the style guide's words (mapping in lineage.md §10). Add a short section on how the labels were measured and their limits (lineage.md §4), and the file classes table (lineage.md §7). Link each chapter's first mention of the index only after the file exists. Check that every function named in a chapter appears with the same home.

Finish when every function the book names has one row, one home and one lineage label that agree with the chapters.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
