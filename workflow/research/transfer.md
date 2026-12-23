# Trials behind the three worked changes (transfer)

Task `transfer`, 22 December 2026. Text: [Chapter 9](../../content/docs/09-logic-data-and-constants.md#three-changes). Claims C144-C148, source L31.

## 1. Method

[engine_trial.py](../tools/engine_trial.py) copies the stored 0.12c source, applies each variant and logging lines, builds the QuakeWorld branch with fteqcc and runs it on MVDSV 0.35. Two bots at skill 100 are restored by `LoadFrogbot` from `localinfo` values; no client connects. Maps come from `frogmaps.lha` (L26), waypoint files from `frogbotmaps.zip` (L25). No id Software data is needed. Neither archive nor any build is stored here.

A first set of runs used an earlier form of the logging with the same edits; the second used the script as stored. The pooled numbers below count both. Runs last about 57 seconds.

## 2. Baseline

The unmodified source builds and runs. Bots take score positions 23 and 22, which confirms the pool of 24 on this server.

## 3. New maps

| Build | Map | Runs | `item_marker_index` | Result |
|---|---|---:|---:|---|
| files added | ztndm5 | 4 | 37 | bots join and choose goals (98 choices in the first set, 115 in the second) |
| files added | ztndm1 | 4 | 35 | same (109 and 108) |
| one extra queued entity | ztndm5 | 3 | 38 | `NULL function` in `EvalGoal`, server stops, no goal chosen |
| one extra queued entity | ztndm1 | 1 | 36 | same |
| file not added | ztndm5 | 2 | 37 | no bots, server keeps running |

## 4. Megahealth desire doubled, ztndm3

| Set | Field's code | Doubled |
|---|---:|---:|
| first, 8 games each | 25 of 436 goal choices | 45 of 436 |
| second, 8 games each | 26 of 457 | 37 of 441 |
| pooled | 51 of 893 | 82 of 877 |
| third, 8 games each, final_review, 23 December 2026 | 22 of 456 | 37 of 451 |

The third set ran the stored script unchanged, from freshly downloaded archives. It is not in the pooled row, which the chapter quotes for its 16 games.

Logged desire at 100 health and no armor in the second set: 100 in 59 of 63 records, then 200 in 46 of 53. The rest are lower; `enemy_repel` is the only term added to a desire before the log line. The break-even times in the text are arithmetic: 180 x 20/15 = 240; 100(30 - t)/(t + 5) = 240 at t = 5.29; 200(30 - t)/(t + 5) = 240 at t = 10.91.

## 5. DarkPlaces

The NetQuake build stops in `LSQ` with the engine's runaway-loop error. Logging showed `que_size` 132 at entry and, at 150, `que_size * 0.02` about 6.7e-8 below 3, so the floor is 2 and the loop passes 150. With `/ 50` the loop ends and `LoadMarkers` continues. A C program with 32-bit floats gives equality at every multiple of 50 up to 600.

## 6. Not tested

The `MANUAL` editor, any 1998 compiler or server, any human player, any port into another mod, playing strength, dm4 and dm6 (no BSP files).

## 7. Lead

The headless setup can test several open items that ask for a run on ztndm3. dm4 and dm6 need Jason's own BSP files.
