# Waypoint data counts

[Appendix B](../../content/docs/appendix-b-waypoint-format.md) · [Running example](example.md#1-the-choice-of-map) · [Classification ledger](classification.md) · [Claims](claims.md)

Task `appendix_waypoints` (Write the waypoint file format appendix), 19 December 2026. Source: the stored 0.12c files `workflow/code/0.12c/src/map_dm4.qc`, `map_dm6.qc` and `map_ztndm3.qc`, read with the loader in `marker.qc`, the bit constants in `defs.qc` and every reader found by searching all `.qc` files outside `#ifdef MANUAL` blocks. Nothing was compiled or run, and no BSP file was read.

## 1. How to reproduce

From the project root, with Python 3 and nothing else:

```sh
python3 workflow/tools/waypoints.py --check
```

The script splits each map function on semicolons and requires every statement to match one of the nine forms in Appendix B, Table B.1, so it doubles as a grammar check for a new file. `--check` compares nine counts per map with the table in [example.md §1](example.md#1-the-choice-of-map) and exits non-zero on any difference; `--json` prints every count. Run on 19 December 2026: all counts match, no grammar or consistency problem on any map.

`python3 -I workflow/tools/zone_reach.py` lists the same-zone pairs that an in-zone lookup reads as "no route" although the link graph has a route (finding 8).

The entity/waypoint split assumes the placed waypoints fill the top of the numbering (C26): entity markers = highest marker number referenced − number of `N` calls. The script reports how many goals and `.view_ofs_z` overrides fall below that boundary (all of them on all three maps), which is the consistency check behind C26.

## 2. Counts (script output)

| | dm4 | dm6 | ztndm3 |
|---|---:|---:|---:|
| Placed markers (`N`) | 60 | 73 | 81 |
| Entity markers before them | 54 | 51 | 51 |
| First placed marker | m55 | m52 | m52 |
| Last marker | m114 | m124 | m132 |
| Links (`.P0`–`.P5`) | 331 | 446 | 467 |
| Described links (`.D0`–`.D5`) | 26 | 168 | 10 |
| … with a named bit | 26 | 80 | 10 |
| … with a bit some code tests by name | 24 | 80 | 10 |
| … with only unnamed bits (1, 2, 8) | 0 | 88 | 0 |
| … with an unnamed bit at all | 0 | 144 | 0 |
| Distinct description values | 5 | 15 | 5 |
| Zones | 12 | 13 | 11 |
| Zoned markers | 113 | 123 | 131 |
| Largest zone (markers) | 25 | 19 | 24 |
| Goal indices | 18 | 16 | 20 |
| `G` calls | 23 | 20 | 28 |
| `.view_ofs_z` overrides | 10 | 5 | 9 |
| `.T` assignments | 20 | 3 | 0 |

| Bit | Name | dm4 | dm6 | ztndm3 |
|---:|---|---:|---:|---:|
| 1 | unnamed 1 | 0 | 125 | 0 |
| 2 | unnamed 2 | 0 | 19 | 0 |
| 4 | DIFFICULT | 15 | 10 | 4 |
| 8 | unnamed 8 | 0 | 1 | 0 |
| 32 | NO_LOOK | 0 | 47 | 0 |
| 128 | WAIT_GROUND | 7 | 1 | 1 |
| 256 | DM6_DOOR | 0 | 5 | 0 |
| 512 | SHORT_HAZARD | 2 | 0 | 0 |
| 1024 | JUMP_LEDGE | 4 | 6 | 3 |
| 2048 | LOOKAHEAD | 9 | 15 | 4 |
| 8192 | HIGH_ENOUGH | 0 | 1 | 0 |

- dm4: zones [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]; goals [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]; links by slot {'P0': 112, 'P1': 93, 'P2': 63, 'P3': 39, 'P4': 16, 'P5': 8}; .T values [1]; dm6_door none; problems none
- dm6: zones [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]; goals [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]; links by slot {'P0': 123, 'P1': 112, 'P2': 89, 'P3': 69, 'P4': 39, 'P5': 14}; .T values [1]; dm6_door ['m41']; problems none
- ztndm3: zones [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]; goals [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 22]; links by slot {'P0': 131, 'P1': 129, 'P2': 102, 'P3': 67, 'P4': 28, 'P5': 10}; .T values []; dm6_door none; problems none

"Named bit" means any bit `defs.qc` names (4, 32, 128, 256, 512, 1024, 2048, 8192); "tested by name" excludes `SHORT_HAZARD` (512), which no runtime code tests. Description values per map: dm4 4 ×8, 132 ×3, 512 ×2, 1156 ×4, 2048 ×9; dm6 1 ×69, 2 ×19, 4 ×8, 32 ×5, 33 ×42, 256 ×1, 257 ×3, 265 ×1, 1024 ×3, 1025 ×1, 2048 ×4, 2049 ×9, 3076 ×1, 3204 ×1, 8192 ×1; ztndm3 4 ×2, 132 ×1, 1024 ×2, 1028 ×1, 2048 ×4.

## 3. Findings and corrections

1. **Non-zero descriptions are never inert (C29, qualifies C27).** `frogbot_marker_touch` copies the chosen link's whole description into `.path_state` (`botai.qc` 891, 1047) and calls `BestLook` only when `.path_state` is 0 (1080–1096). So a link carrying only bits 1, 2 or 8, or only `SHORT_HAZARD`, makes the bot keep its current look target at that marker instead of choosing a new one. C27 stands for "no code tests these bits by value"; the earlier wording "nor reads" and example.md's "never names or reads" overstate it. Applies to 88 links on dm6 and 2 on dm4. The running example already used this effect for `HIGH_ENOUGH` at m57 (example.md beat 7), so the trace is unaffected. Chapters 5 and 6 should state the effect once and say whether it matters on dm6.
2. **Goals 19–24 are preassigned by item spawn functions (C30).** `item_cells` G19, `weapon_supernailgun` G20, `weapon_supershotgun` G21, `weapon_nailgun` G22, `item_spikes` G23, `item_shells` G24 (`items.qc` 624, 662, 700, 942, 982, 1062; `item_weapon` 1108, 1130). `SaveMarkers` omits a goal that equals the item's default. So the file counts (18, 16, 20) are the goals written, not the goals present at run time; ztndm3's `G20` and `G22` add other items to the supernailgun and nailgun groups.
3. **Queue membership versus marker status.** All 19 `AddToQue` call sites are spawn functions (items through `StartItem`, `info_player_deathmatch`, `func_door`, `func_door_secret`, `func_button`, `func_plat`, `func_train`, `info_teleport_destination`, `trigger_teleport`, `trigger_changelevel`, `trigger_multiple`, `trigger_once`, `trigger_secret`, `trigger_counter`, `trigger_setskill`, `trigger_onlyregistered`, `trigger_hurt`, `trigger_push`, plus `N`). Only some set `FL_MARKER`; triggers other than teleporters never do. Each map has exactly one queued entity with no zone and no links (dm4 m50, dm6 m50, ztndm3 m2), consistent with such a trigger. Items that a deathmatch mode removes are flagged (`FL_REMOVE`) rather than removed at spawn (for example `item_weapon`), which keeps the numbering independent of the mode; we infer this is deliberate.
4. **Link times need a zone.** `Calc_G_time_1` computes `.Pn_time` only for markers with `.Z_` set (`marker.qc` 433). Every linked marker in the three files has a zone.
5. **Sub-zone limit.** `Set_sub_arrival_time` handles S1–S32; a 33rd marker in a zone would fall into the S32 branch. The largest zones are 25 (dm4), 19 (dm6) and 24 (ztndm3).
6. **0.13's mask is a save mask.** `SAVED_DESCRIPTION` (1280) is used in 0.13 `manual.qc` when the editor writes a description, not when a map loads. example.md finding 3 says "keeps only DM6_DOOR and JUMP_LEDGE from the file"; the appendix words it as the editor writing back only those bits.
7. **Row label in example.md §1.** "carrying a bit that 0.12c reads" is 26 on dm4 only if `SHORT_HAZARD` counts as read; by C27 it is 24. The row now reads "carrying a bit that 0.12c names". The other counts are unchanged.

8. **In-zone lookups can read "no route" (C122, review 004 F1; task `follow_0029_01`, 20 December 2026).** `Calc_G_time_1` starts every sub-zone time but the marker's own at 1000 (`marker.qc` 520-551), and `Calc_G_time_2_apply` relaxes `.S1_time` to `.S32_time` only across a link whose two ends share a zone (613-647). A sub-zone time is therefore the shortest time over the zone's own links. A lookup from A to B in A's zone uses A itself as the nearest member (time 0), so it returns A's in-zone time to B, which stays 1000 when the zone's links do not lead from A to B even if the full graph does. `workflow/tools/zone_reach.py` (reads only links and zones) counts these ordered pairs. Output, run 20 December 2026 with `python3 -I workflow/tools/zone_reach.py`:

```text
dm4: 77 of 1436 ordered same-zone pairs read 1000 although the link graph has a route; 14 target markers
  m1 (zone 4): from 6 members of its zone
  m3 (zone 3): from 4 members of its zone
  m5 (zone 10): from 7 members of its zone
  m6 (zone 8): from 6 members of its zone
  m7 (zone 2): from 17 members of its zone
  m8 (zone 2): from 13 members of its zone
  m9 (zone 2): from 17 members of its zone
  m25 (zone 10): from 1 members of its zone
  m31 (zone 10): from 1 members of its zone
  m38 (zone 10): from 1 members of its zone
  m52 (zone 10): from 1 members of its zone
  m68 (zone 10): from 1 members of its zone
  m98 (zone 10): from 1 members of its zone
  m100 (zone 10): from 1 members of its zone
dm6: 71 of 1432 ordered same-zone pairs read 1000 although the link graph has a route; 5 target markers
  m2 (zone 7): from 18 members of its zone
  m4 (zone 12): from 15 members of its zone
  m22 (zone 7): from 18 members of its zone
  m42 (zone 9): from 18 members of its zone
  m53 (zone 13): from 2 members of its zone
ztndm3: 29 of 2076 ordered same-zone pairs read 1000 although the link graph has a route; 2 target markers
  m4 (zone 7): from 22 members of its zone
  m5 (zone 4): from 7 members of its zone
```

A separate listing of in-links (not kept as a script) found that 13 of the 21 targets are entered only from another zone (dm4 m1, m3, m5, m6, m7, m9; dm6 all five; ztndm3 both), and 12 have exactly one outgoing link (dm4 m1, m3, m5, m7, m9 and m25; dm6 m2, m4, m22 and m42; ztndm3 m4 and m5), 11 of them with no in-zone in-link, the pattern of a teleporter trigger zoned with its destination (m25 is an item, goal 8, reached in-zone; dm4 m5's one link leads to m6 in another zone); that identity is inference until the BSP entity lists are read. A teleporter is never a lookup's destination (`marker_touch` is not its touch function and `LocateMarker` skips it, `marker.qc` 92). dm6 m53 and dm4 m68, m98, m100 are placed waypoints, so their cases are not teleporters; dm4's zone 10 falls into two in-zone pieces. The other eight targets (dm4 m8 in zone 2; m25, m31, m38, m52, m68, m98 and m100 in zone 10) are reached in-zone from some members and not from others (review 005 F1, F8; recounted by follow_0033_01, 20 December 2026). The running example is unaffected: zone 12's own links lead from m57 to m58. Only lookups from inside the target's zone are counted; a lookup from outside can also read 1000 when its nearest member cannot reach the target in-zone, which needs positions. Derived from code and map data, not run.

The random-graph model `workflow/tools/route_model.py` now also prints this sentinel case. Run 20 December 2026: of 419,650 pairs with a route over 30 graphs, 54,132 exact, 3,846 finite overshoots, 361,672 read 1000 or more. The model draws zones at random, so its zones are seldom connected and these are not book figures; Chapter 2 says only that most model pairs with a route read 1000 and that the model cannot size the effect on a real map.

9. **ztndm3's numbering agrees with its BSP (C141, task `waypoint_libraries`, 21 December 2026).** `ztndm3.bsp` from `frogmaps.lha` holds 51 queued deathmatch entities, the number `map_ztndm3.qc` leaves before m52, and m2 is a `trigger_once`. See [waypoint_libraries.md](waypoint_libraries.md) §3. This supersedes finding 3's "consistent with" for ztndm3 only.

## 4. Feed to the classification ledger

All of the following are *map data* under the classification test and are counted here rather than reclassified: marker positions (`N`), links, descriptions (by bit), zones, goal numbers written in the file, `.T` and `.view_ofs_z` overrides, and `dm6_door`. Goals 19–24 assigned in `items.qc` are part of the item spawn code, and the chapter that owns item spawn functions classifies them. Chapter 2's core cites §2 for its map-data rows; Chapter 5 cites Table B.2 for the per-bit counts.
