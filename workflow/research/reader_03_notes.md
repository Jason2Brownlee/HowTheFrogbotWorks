# Reader round 3: Jason's notes on Chapter 3

[Research guide](README.md) · [Style guide](../style.md) · [Plan](../plan.md)

Jason read Chapter 3 in the local Hugo site and sent three short notes on 20 December 2026 (reader_03). They are paraphrased here with the disposition of each. The notes file itself stays out of the repository.

| Note (paraphrase) | Disposition |
|---|---|
| Replace the ASCII art with real diagrams in the defined vocabulary. | **Adopted**: the §3.1 text sketch is Figure 3.1 (`f14_enemy_paths.svg`, generator `workflow/tools/enemy_paths_svg.py`), six nodes as the plan asked: check_sound, SetEnemy, T_Damage and BestEnemy (Field's code) writing `.look_object` and `.enemy` (data), with every condition of the sketch kept as an edge label and the call SetEnemy -> BestEnemy drawn. No other text art was in the chapter. |
| Add more pictures to explain code, flow and abstract concepts. | **Adopted**: one generated figure for each excerpted function whose control flow branches: `BestEnemy` (3.2, `best_enemy_svg.py`), the SetEnemy block (3.3, `set_enemy_svg.py`), `Visible_360`/`Visible_infront` with `NonTeleport` as one test (3.4, `visibility_svg.py`), the `sound` wrapper and `check_sound` (3.5, `hearing_svg.py`, call graph and loop) and the `T_Damage` block (3.7, `hit_turn_svg.py`). For the abstract concept, Figure 3.6 (`perception_svg.py`) is a top-down view to one scale of the 120-degree cone, the 1000-unit hearing range, a wall and four players, which needed a new figure kind, *perception views*, added to style.md and the legend (`legend_svg.py`) together, with one phrase added to the Introduction's alt text. Not drawn on purpose: `sound` alone and the `defs.qc` declarations (no branch); the dm6 duel in §3.8 (its one path is Figure 3.5's, and the positions are assumptions E6/E8). No figure in the opening answer or the practical section. |
| Break up large tables. | **Adopted**: Table 3.1 split by stage: think-pass functions stay in §3.1 (Table 3.1, with SetMouse's aim trace) and the functions run at a sound or a hit move to §3.6 (Table 3.7); both have linked Explained-in cells. Table 3.2 split into fields (3.2) and globals (3.3). The 27-row ledger table is split beside its prose: choice (3.4, §3.3), SetEnemy and SetMouse's switch (3.5, §3.4), seeing (3.6, §3.5), hearing (3.8, §3.6), a hit (3.9, §3.7); §3.9 keeps the totals. Rows and counts unchanged (1, 9, 2, 0, 13; 2 server options); partition.py unchanged. |

## Style rules applied from the Chapter 1 round

- *Field only for authorship*: "Field's QuakeC function `sound`" (opening) became "the mod's", "Field's `sound`" (§3.1) "the QuakeC function", "Field copies" (§3.2) "the think copies", "Field's client list" (§3.3) "the Frogbot's client list", "Field's mod" (practical section) "the Frogbot", and "uses only Field's fields" (T_Damage row) "is not in id's version" (`.enemy` and `.goalentity` are id's fields, so the old wording was also inexact). Remaining uses are lineage labels, his comments and readmes, and his changes to id's code and the builtin.
- *Split tables, linked cells*: as above.
- *A figure for each excerpted function that branches*: as above.

## Small fixes taken with the round

- Table 3.1's note no longer names an internal file (open issue from code_check_03 closed).
- §3.1 said "Everything in this chapter is Field's code", although `spawn_tfog`, `button_fire`, `multi_trigger` and `play_teleport` are id's code as modified by Field; it now says every function the chapter excerpts is Field's code.
- Cross-references: Chapter 9 Table 9.1 now links §3.9 (Table 3.3 is now the globals table); Chapter 6 §6.4's "classified in §3.1" now links Table 3.5, where the SetMouse row lives; classification.md's Chapter 3 header names the new tables.

No note needed new investigation, so no task was queued.
