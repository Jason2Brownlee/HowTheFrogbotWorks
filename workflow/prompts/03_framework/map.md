# Map the code onto chapters

## Attach or paste

- The current build/project.zip, including workflow/.
- Nothing else. No paper or prior chat is needed.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names map. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Map the code onto chapters.
Using the code inventory, lineage and workflow/research/boundary.md, design the shortest dependency-ordered sequence of chapters that follows one bot through one server frame, from StartFrame to its emulated movement. Use the behavior as the unit and group chapters by stage of the frame. Give each chapter one answerable question about the code, the files and functions it owns, the decisive branches it will classify (map data, tuned constant, derived constant, skill setting, general logic), the excerpts and diagrams it will need, its reader payoff for both reading paths and a stable numbered Markdown filename. Each function has one canonical home. Plan a short chapter or section that reports the whole-bot partition between logic, data and constants. Decide what belongs in appendices, such as the release history, the lineage table (workflow/research/lineage.md §10 proposes the file and function index appendix plus a per-chapter label), the waypoint file format and a file and function index. Apply the stopping rule in project.md and list anything cut. Record this in brief.chapters and report.chapters with enough detail in each focus to drive a fresh chat. Do not add empty chapters or links to absent pages. Appendix A §A.4 records that today's bots descend from 0.13 through FBCA and KTX and move by the engine's physics; where a chapter's subject changed in 0.13, plan a labeled one-paragraph contrast rather than a second walkthrough.

Finish when the map covers the full question and expands into one prompt per chapter for each pass.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
