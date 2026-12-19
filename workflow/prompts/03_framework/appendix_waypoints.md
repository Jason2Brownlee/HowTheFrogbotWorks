# Write the waypoint file format appendix

## Attach or paste

- The current build/project.zip, including workflow/.
- Nothing else. No paper or prior chat is needed.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names appendix_waypoints. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Write the waypoint file format appendix.
Write content/docs/appendix-b-waypoint-format.md, titled 'Appendix B — Waypoint file format', weight 920, from the stored 0.12c source. Give the grammar of map_dm4.qc, map_dm6.qc and map_ztndm3.qc as LoadMarkers reads it: N and the marker queue (LSQ, AddToQue), including the finding that a map's own entities are numbered first in spawn order and the placed markers after them (workflow/research/example.md §3, C26), links .P0–.P5, link descriptions .D0–.D5 with every bit value from defs.qc and what reads it, the unnamed bits 1, 2 and 8 that dm6 carries and nothing reads, and SHORT_HAZARD's missing reader (C27), zones Z1–Z16, goal indices G1–G24, .T marker types, .view_ofs_z and the dm6_door record. Count markers, links, described links by bit, zones and goals per map with a small reproducible script under workflow/tools that reproduces the counts in workflow/research/example.md §1 and record the counts in workflow/research/waypoints.md. Say in one sentence that the MANUAL build's SaveMarkers writes this format and is otherwise out of scope. Excerpt no more than a few lines of one map file. Do not explain routing; Chapter 2 does that and will link here. Classify nothing new; the counts feed the map-data rows of workflow/research/classification.md.

Finish when a QuakeC programmer could read or write a waypoint file for a new map from the appendix alone, and the per-map counts are reproducible.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
