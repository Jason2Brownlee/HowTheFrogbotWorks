# Reader round 4: Jason's notes on Chapter 4

[Research guide](README.md) · [Style guide](../style.md) · [Plan](../plan.md)

Jason read Chapter 4 in the local Hugo site and sent three short notes on 21 December 2026 (reader_04). They are paraphrased here with the disposition of each. The notes file itself stays out of the repository.

| Note (paraphrase) | Disposition |
|---|---|
| Replace the ASCII art with real diagrams in the defined vocabulary. | **Adopted**: the §4.1 text sketch is Figure 4.1 (`f21_goal_flow.svg`, generator `workflow/tools/goal_flow_svg.py`), the same eight nodes (four groups of Field's functions and the four results they write, each read by the next group), with the sketch's labels kept inside the boxes and a guide bracket marking the rows that run inside `UpdateGoal`. No other text art was in the chapter. |
| Add more pictures to explain code, flow and abstract concepts. | **Adopted**: one generated figure for each excerpted function whose control flow branches: `goal_armor2` (4.3, `armor_desire_svg.py`), the desire lines of `UpdateWeapons` as a data flow (4.4, `weapon_desires_svg.py`), `goal_client` (4.5, `enemy_desire_svg.py`), `EvalGoal`'s scoring lines (4.6, `eval_goal_score_svg.py`) and its tests (4.8, `eval_goal_tests_svg.py`), `EvalGoal2` in both orders (4.9, `eval_goal2_svg.py`). `UpdateGoal`, not excerpted, gets a flow of its candidates and passes (4.2, `update_goal_svg.py`). For the abstract concept, Figure 4.7 (`score_factor_svg.py`) plots the exact factor (L − t)/(t + 5) at skills 0, 50 and 100, which needed a fifth figure kind, *plots*, added to style.md and the legend (`legend_svg.py`) together, with one phrase added to the Introduction's alt text; it also settles the open item that the teaching pass might add a worked table of the factor. Not drawn on purpose: the SetGoalentity block (one test) and `UpdateTotalDamage`'s opening lines (one minimum); the dm6 duel, whose item positions are unknown, gets a before-and-after price table instead (Table 4.17), because a picture would imply positions. No figure in the opening answer or the practical section. |
| Break up or replace large tables. | **Adopted**: Table 4.1 (17 functions) split by stage: the think pass (4.1, §4.1), functions that make a candidate (4.4, §4.3) and functions at a pickup, hit or death (4.15, §4.8), all with linked Explained-in cells. Table 4.2 split into fields (4.2) and globals (4.3). The desire-function table split into health and armor (4.6) and weapons and ammunition (4.8); the powerup, `goal_NULL`, backpack and enemy rows moved into the prose and excerpts that already state them. The tuned-constant table and the 33-row ledger table are replaced by ledger tables beside their prose: candidates (4.5), health and armor (4.7), weapons (4.9), powerups (4.10), the enemy (4.11), the score (4.12), the tests (4.13), chaining (4.14), the refresh (4.16); each tuned row keeps its value, unit and rationale, and §4.10 keeps the totals. Rows and counts unchanged (2, 23, 5, 2, 15; 7 server options); partition.py unchanged. |

## Style rules applied from the Chapter 1 round

- *Field only for authorship*: "Field copies the bot's fields" (§4.2) became "the think copies", "walks Field's client list" (§4.8) "the Frogbot's client list", and "Field's desire for a rune" (§4.11) "the desire for a rune". Remaining uses are lineage labels, his comments (`// SetGoalentity`, `EvalClient2`), the release he wrote, and a design intent the text attributes to him.
- *Split tables, linked cells*: as above.
- *A figure for each excerpted function that branches*: as above.

## Small fixes taken with the round

- Table 4.1's note no longer names an internal file.
- Open item "§4.8/C62, combat.qc 149 also refreshes a bot whose goal and enemy are both world": checked against `combat.qc` 144–153. The test is `targ.goalentity == targ.enemy`, which the text's "while the bot's goal is its enemy (or it has neither)" already states; closed with no change.
- §4.5 and Figure 4.6 now say that for an item that is there the predicted wait never raises the route time (new derivation C135); C63 gains the after-pickup prices of Table 4.17 (lightning gun 95, grenade launcher 90, rockets 70).
- Cross-references: Chapter 6 Table 6.1's `armor_touch` row now links Table 4.15; Chapter 9 Table 9.1's Chapter 4 row links §4.10; classification.md's Chapter 4 header and chapter_map.md name the new tables; C134's limit names Table 4.12.

No note needed new investigation, so no task was queued.
