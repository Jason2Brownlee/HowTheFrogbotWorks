# Classification ledger

[Chapter map](chapter_map.md) · [Boundary](boundary.md#2-competing-answers-and-how-a-reader-can-tell-them-apart) · [Brief](brief.json)

One section per chapter, added by that chapter's technical core and corrected by its code check. Chapter 9 sums the rows; it does not reclassify. The classes are defined in [boundary.md §2](boundary.md#2-competing-answers-and-how-a-reader-can-tell-them-apart): *map data*, *tuned constant*, *derived constant*, *skill setting*, *general logic*. A branch gated by a server setting is recorded as *server option* and counted separately ([chapter_map.md §1](chapter_map.md#1-decisions), decision 5).

Row format, one row per decisive input:

| Function | File:line | Branch or formula | Input | Class | Value and unit | Rationale |
|---|---|---|---|---|---|---|

No chapter has been measured yet.

**Map data counts.** The per-map counts of markers, links, descriptions by bit, zones, goals, `.T` and `.view_ofs_z` that map-data rows cite are in [waypoints.md §2](waypoints.md#2-counts-script-output), reproducible with `workflow/tools/waypoints.py`; the format is in [Appendix B](../../content/docs/appendix-b-waypoint-format.md). They are counts, not new rows: each chapter still records its own decisive inputs here.
