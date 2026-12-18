# Map the code onto chapters

## Attach or paste

- The current build/project.zip, including workflow/.
- Nothing else. No paper or prior chat is needed.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names map. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Map the code onto chapters.
Using the code inventory and lineage, design the shortest dependency-ordered sequence of chapters that follows the bot from the engine's entry points to the commands it issues. Give each chapter one answerable question about the code, the files and functions it owns, the excerpts and diagrams it will need, its reader payoff for both reading paths and a stable numbered Markdown filename. Each function should have one canonical home. Decide what belongs in appendices, such as the release history, lineage tables and a function index. Record this in brief.chapters and report.chapters with enough detail in each focus to drive a fresh chat. Do not add empty chapters or links to absent pages.

Finish when the map covers the full question and expands into one prompt per chapter for each pass.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
