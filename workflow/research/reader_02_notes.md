# Reader round 2: Jason's notes on Chapter 2

[Research guide](README.md) · [Style guide](../style.md) · [Plan](../plan.md)

Jason read Chapter 2 in the local Hugo site and sent informal notes on 20 December 2026 (reader_02). They are paraphrased here with the disposition of each. The notes file itself stays out of the repository.

| Note (paraphrase) | Disposition |
|---|---|
| Replace the ASCII art (the §2.1 load sequence) with a diagram in the vocabulary the Introduction defines. | **Adopted**: Figure 2.1 (`f06_load_pipeline.svg`, generator `workflow/tools/load_pipeline_svg.py`), a call graph in five time bands. Every edge of the old sketch is kept; its detail of band 2 moves to §2.4 and Table 2.4, and bands 3 and 4 get their own flows (Figures 2.3 and 2.4). |
| Table 2.1 is too long; split it up or replace it. | **Adopted**: split by stage into Table 2.2 (making markers, §2.3), Table 2.4 (reading a map file, §2.4), Table 2.8 (route computation, §2.6) and Table 2.10 (think-pass readers, §2.7), each beside its prose, with linked "Explained in" cells where the home differs. No row was dropped. |
| Add many more pictures to explain things: abstract ideas and code flow. | **Adopted**: six further generated figures. Code flow: marker routes (2.2, covers `PlaceItem`'s branch), `Calc_G_time_1` with `TravelTime` (2.3), one `Calc_G_time_2` think with the apply test (2.4), `AssignVirtualGoal` (2.7). Abstract ideas: what `Zn()` stores and how a lookup reads it (2.5, the function-field dispatch), and a real dm6 case where the two-level lookup reads 1000 (2.6, m66 to m53). Not drawn on purpose: `LoadMarkers`' three-way name test (a note in Figure 2.1 band 2 and Table 2.4 carry it) and `Set_sub_arrival_time`'s nested tests (a lookup table from index to function, shown as one row of Figure 2.5); `spawn_marker`, `info_player_deathmatch`, `TravelTime` alone and the `G1`/`S1_time_`/`Z1_marker` one-liners have at most one branch. |
| Replace the ASCII art in §2.9 with a real picture in our vocabulary. | **Adopted**: Figure 2.8 (`f13_dm6_fragment.svg`), a map view. The six placed waypoints are drawn at their stored x and height (their y differs by at most 5 units, so a side view is exact to that); map entities without stored positions sit in dotted schematic outlines. It adds what the sketch lacked: description names, link times, zone 1's entry link and a scale. |
| Table 2.5 is too long; split it up or replace it. | **Adopted**: split by stage into Tables 2.3 (box and point, §2.3), 2.6 (map file data, §2.4), 2.9 (route computation, §2.6) and 2.11 (lookups, §2.8). §2.10 keeps the totals and links the four. Ledger rows and class counts unchanged (30 rows: map data 9, tuned 7, derived 6, general logic 7, server option 1). |

## Style rules applied from the Chapter 1 round

- *Field only for authorship*: one change, "Earlier in the function Field sets" became "the code sets" (§2.5). Remaining uses are his comments, his typing of the files, lineage labels and his design choices.
- *Split tables, linked cells*: as above.
- *A figure for each excerpted function that branches*: as above; no figure in the opening answer or the practical section.

## Small fixes taken with the round

- §2.3: the 300-entity limit of `AddToQue_apply` is stated (review 005 §11).
- §2.11: "Zoid's capture-the-flag precaching" became "capture-the-flag precaching, inside lines Field marks `// CTF`" (review 005 §11; the attribution rests on the readme credit, not a diff).
- Cross-references: Table 2.4 is now Table 2.7 in Chapters 5, 7 and 8 and claim C67; Chapter 9's link to Table 2.5 now points to §2.10.

No note needed new investigation, so no task was queued.
