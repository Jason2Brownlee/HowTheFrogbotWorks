# Check the published Frogbot waypoint libraries

## Attach or paste

- The current build/project.zip, including workflow/.
- Nothing if the chat can read github.com/Jason2Brownlee/QuakeBotArchive (bin/frogbot); otherwise a listing of bin/frogbot (file names, sizes, dates) and the readme of each waypoint or editor package.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names waypoint_libraries. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Check the published Frogbot waypoint libraries.
Jason's Chapter 1 reading notes (20 Dec 2026) say that waypoint files for many more maps were released over the years, that the three maps Field shipped are more an example, and that collections of waypoints and editor files are in his Quake Bot Archive (https://github.com/Jason2Brownlee/QuakeBotArchive/tree/main/bin/frogbot). Treat the archive as evidence. List the waypoint collections and editor files there with their author, date, release and format, and decide which of them a Frogbot 0.12c build can use: 0.12c compiles map_*.qc into the progs and LoadMarkers dispatches on three map names, 0.13 replaces LoadMarkers with LoadMap (loadmap.qc), and later descendants use their own formats. Record each package in sources.json and the result as a claim. Then correct the Introduction's paragraph on hand-annotated maps, Chapter 1 §1.3 and Chapter 2 on what a new map needs, and Appendix A or B where the evidence calls for it. Claim no community use or preference beyond what the files show.

Finish when the Introduction, Chapters 1 and 2 and the appendices say which waypoint files exist for other maps and which release can load them, each backed by a recorded source.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
