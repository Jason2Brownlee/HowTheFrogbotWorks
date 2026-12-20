# Review 004 — Chapter 2 checked against the code

[Chapter 2](../../../content/docs/02-the-waypoint-graph.md) · [Appendix B](../../../content/docs/appendix-b-waypoint-format.md) · [Claims](../claims.md) · [Classification](../classification.md#chapter-2) · [Waypoints](../waypoints.md)

Task `code_check_02`, 20 December 2026. Reviewer stance: a skeptical QuakeC programmer with the stored 0.12c source open (`workflow/code/0.12c/src`, CRLF stripped, tabs as four spaces), the stored 0.13 source for §2.12, `code_inventory.json` for lineage and callers, and the engine contracts already recorded in L23 (`SV_LinkEdict` widening, `ED_Alloc` slot reuse, think order). No engine file was re-fetched, and nothing was compiled or run. Map-data figures were recounted with `grep`, with an independent parser written for this review, and with a new script, `workflow/tools/zone_reach.py`, which reads only the links and zones of the three map files.

**Verdict: `repair`.** Every excerpt matches the source. Every caller in Table 2.1 exists. Every lineage label agrees with `code_inventory.json`. The map-data counts in Tables 2.3 and 2.5 recount exactly, the dm6 route arithmetic in Table 2.4 and §2.7 is right, and the 0.13 paragraph matches the stored 0.13 source. The chapter's main answer stands: the graph is typed in by hand and the times are computed. One claim the brief calls decisive is false, though. §2.7 says the two-level lookup always returns the length of a real route, equal to the shortest when the nearest zone member lies on one. The code relaxes sub-zone times only across links inside one zone, and all three map files have zones whose own links do not reach every member. A lookup inside such a zone reads the 1000 of "no route" where a route exists: 77, 71 and 29 member pairs on dm4, dm6 and ztndm3 (F1, P1). The chapter also leaves out the route by which teleporters, the subject of `TravelTime`'s first branch, become markers (F2, P2). Six smaller defects remain (F3–F8). Three focused corrections are queued, F1 alone, F2 with the related classification fix F6, and the P3 items together, followed by a recheck.

## 1. Intended answer, reconstructed from the page

Before its first move a bot has a hand-made graph for one of three maps: markers (the map's own queued entities, numbered in spawn order, plus `N` waypoints), up to six links per marker with description bits, a zone and sub-zone index per marker, and goal numbers for items. At load, `LoadMarkers` dispatches on `mapname`. `Calc_G_time_1` turns each link into seconds (distance / `sv_maxspeed`, or 0.5 s out of a teleporter) and seeds 72 tables per marker. Twenty loader entities then run `Calc_G_time_2` 40 markers at a time, a Bellman–Ford-style relaxation, until a whole pass changes nothing. Run-time readers combine a zone time and an in-zone time. `AssignVirtualGoal` substitutes a stand-in for a respawning item.

What a reader could wrongly infer from the current page:

- that every route lookup is a real route time, never a sentinel, whenever the map has a route (F1);
- that only waypoints, spawn spots, items and movers are markers, so they cannot tell where a teleporter's point is or why it is a marker (F2);
- that `LSQ` exists to make `m1` the first entity (F3);
- that only `deathmatch` above 5 flags items for removal (F4);
- that the first loader's place in the think order is the only ordering hazard (F5).

## 2. Excerpts

Checked twice: `workflow/tools/check_excerpts.py` (14 blocks, 44 segments, 0 failing, 0 unlabeled) and a second pass that placed every segment at its source lines and confirmed that each block stays inside the function its caption names.

| Excerpt | Source lines | Result |
|---|---|---|
| `spawn_marker` | `marker.qc` 12-22, 34-36 | exact; the omission is the `MANUAL` block 24-32 |
| `info_player_deathmatch` | `client.qc` 707-718, 744 | exact; the omission is the `// CTF` rune-precaching block 719-743 |
| `PlaceItem` | `items.qc` 62-74, 93-99 | exact; the omission (76-91) holds the `FL_REMOVE` and pre-game branches (F4) |
| `LoadMarkers` | `marker.qc` 333-342, 349-355, 357-358, 376, 378-379 | exact |
| `map_dm6` | `map_dm6.qc` 1-3, 10-11, 16, 25-26 | exact; lines 4-9 are the six omitted `N` lines; 73 `N` calls in all |
| `Calc_G_time_1`, link times | `marker.qc` 417-418, 423, 425, 427-440, 476 | exact |
| `TravelTime`, whole | `marker.qc` 403-409 | exact |
| `Calc_G_time_1`, starting values | `marker.qc` 478-479, 503, 520, 553, 558-569 | exact |
| `Calc_G_time_2_apply`, core | `marker.qc` 584-588, 613-615, 647, 649-650, 664-666 | exact; a script confirmed that the 24 goal lines, 32 sub-zone lines and 15 zone lines from Z2 on are copies with one index each, and that only the Z1 line differs (`Z1_task`) |
| `Calc_G_time_2` | `marker.qc` 674-676, 680-689, 716-726, 730, 736-746 | exact |
| `G1`, `S1_time_`, `Z1_marker`, `Z1` | `marker.qc` 755, 781, 976-1000 | exact; the 23, 31 and 15 siblings are digit-for-digit copies (checked by script) |
| `Set_sub_arrival_time` | `marker.qc` 815-829, 963-972 | exact |
| `EvalGoal` lookup | `botai.qc` 187-191 | exact |
| `AssignVirtualGoal` | `marker.qc` 245-262, 273-289 | exact |

## 3. Call graph and callers

All confirmed by `grep` and by the enclosing-function name: `LoadMarkers` ← `InitFrogbots` (`lists.qc` 172, last statement); `InvalidMap` ← `AddBot` (`botimp.qc` 784), `BecomeBot` (974), `LoadPlayer_apply` (`client.qc` 1486); `set_view_ofs_z` ← `func_door` (`doors.qc` 447), `func_door_secret` (724), `func_button` (`buttons.qc` 158), `func_plat` (`plats.qc` 177), `func_train_find` (278); `AssignVirtualGoal` ← `SUB_regen`, `PlaceItem`, `health_touch`, `item_megahealth_rot`, `armor_touch`, `weapon_touch`, `ammo_touch`, `powerup_touch` (`items.qc` 47, 93, 242, 287, 342, 596, 919, 1223), `MatchStartItem` (`match.qc` 148); `ExistsPath` ← `frogbot_marker_touch` (`botai.qc` 933, 937); `.zone_marker()` and `.sub_arrival_time()` ← `BestEnemy`, `EvalGoal`, `EvalGoal2`, `UpdateGoal`, `EvalPath`, `frogbot_marker_touch`; `NonTeleport` calls `.zone_marker()` only (`botutil.qc` 89); `worldspawn` schedules `InitFrogbots` (`world.qc` 38-39); `spawn_load` sets think `Calc_G_time_2` and `nextthink` 0.001 (`marker.qc` 387-395). `StartItem` ← the 19 item spawn functions listed in `code_inventory.json`. `Z14`-`Z16` have no caller, and no map file calls them. `marker.qc` has no `QUAKE` or `QUAKEWORLD` conditional at all, so the "both builds" statement holds. `sv_maxspeed` is set by `CheckParameters` in `StartFrame` before the first loader think in both builds (`world.qc` 249-261; `check_parm_time` starts at 0), so `TravelTime` never divides by an unset value.

Lineage: every Table 2.1 function is `new` in both builds except `info_player_deathmatch` and `PlaceItem` (`replaced`, so Field's code) and `StartItem` (`modified`), matching the labels shown. The 0.13 paragraph matches `loadmap.qc` 29-109 (one `#ifdef MAP_` per name; `maps.h` defines only `MAP_dm4`, `MAP_dm6`, `MAP_ztndm3`), `route_calc.qc` 184-202 (teleporter 0, `T_WATER` to `WATER_PATH` and `sv_maxwaterspeed`, `JUMP_LEDGE` adds `NO_DODGE`), the fifteen stage names from `Calc_G_time_path` to `Calc_G_time_14`, `Calc_G_time_3_path`'s `.S1_next`, and `route_lookup.qc` 5-37 and 241 (`S_time_error` returns 1,000,000; `SightMarker`). Nothing from 0.13 or id's code is presented as 0.12c or as Field's.

## 4. Findings, prioritized

Priority 1 = false statement about the build the book follows; 2 = missing branch, caller or special case; 3 = imprecision or copy.

**F1 (P1). A zone lookup can read "no route" where the map has one.** §2.7, paragraph "The scheme is two-level…", says: "The sum is the length of a real route, so it can never be less than the true shortest time. It equals it whenever the nearest member of B's zone lies on a shortest route from A to B." The §2.6 guarantee ("each entry is the shortest time over the link graph … or 1000 if there is no route") is stated for all 72 tables. *Evidence:* `Calc_G_time_2_apply` relaxes `.S1_time` to `.S32_time` only when `m.Z_ == m_P.Z_` (`marker.qc` 613-647), so a sub-zone entry is the shortest time over links whose two ends lie in the marker's zone, and it stays at `Calc_G_time_1`'s 1000 (520-551) when those links do not reach the member. A lookup from A in zone z to B in zone z takes `Zz_` = A itself with time 0 (set by `Zz`, kept by the strict test), so it returns exactly A's in-zone time to B. `workflow/tools/zone_reach.py` counts the ordered member pairs in which the link graph has a route from A to B and the zone's own links do not: **dm4 77 of 1,436, dm6 71 of 1,432, ztndm3 29 of 2,076**, with 14, 5 and 2 target markers. On dm6 they are m2, m4, m22, m42 (map entities) and m53 (a placed waypoint). m42 in zone 9, for example, has one in-link, from m47 in zone 1, so every other zone-9 member, m121 among them, reads 1000 to it. Several targets (dm6 m2 and m22, each with a single link to m1) have the link pattern of a teleporter trigger zoned with its destination but entered from another zone. That is an inference, because the entity list is unavailable. A teleporter is never a lookup's destination: `marker_touch` is not its touch function, and `LocateMarker` skips it (`marker.qc` 92). So which cases matter in play depends on what m4, m42, m53 and the dm4 and ztndm3 targets are. The two-level sum is therefore a real route's length only when the in-zone part exists, and the equality condition needs the remainder of the shortest route to stay inside the zone. The running example is unaffected, because zone 12's own links lead from m57 to m58 (checked). *Consequence:* a reader porting the data or adding a map is told that the lookup overshoots modestly at worst, and the practical section's list of data errors omits the one the shipped files contain. *Repair:* exact text in §6. *Accept:* §2.6 states the sub-zone tables' in-zone restriction; §2.7 states the 1000 case with the three counts and names `zone_reach.py`; the practical section lists "a zone whose own links do not reach one of its members"; a new claim records the derivation and counts (status: derived from code and map data, not run); `waypoints.md` gains the script's output.

**F2 (P2). Teleporters and teleport destinations are markers by a route the chapter omits.** §2.3 says a marker is placed by one of three routes plus a fourth for movers, and the closing sentence of §2.3 says "All three routes call `AddToQue`". `trigger_teleport` (`triggers.qc` 436-466, id's code as modified by Field) queues itself and then removes itself if it has a `targetname`, keeping its number. Otherwise it sets `FL_MARKER`, `.view_ofs` = half its widened extent in x and y and 25 in z, which puts its point at the middle of its box and 24 above its bottom. `info_teleport_destination` (417-424, replaced) queues itself, and 0.1 s later `GetSource` (396-415, Field's) gives it the spawn spot's box, touch and `.view_ofs` after raising its origin 27 units as id's version does, if some entity targets it, and removes it otherwise. Those triggers are what `TravelTime`'s first branch tests (`m.classname == "trigger_teleport"`). Table 2.1 lists neither function, and the ledger row "spawn functions — `items.qc` 62-115" cites only items. Eight other trigger kinds and `trigger_changelevel` also queue without becoming markers, which keeps numbering independent of marker status ([waypoints.md](../waypoints.md) records this; the chapter does not). *Consequence:* a QuakeC reader cannot tell how the teleporter branch's source gets a point, or that some queued numbers belong to non-markers or to entities removed at spawn. *Repair:* add one paragraph to §2.3, add the rows to Table 2.1, correct "three routes", add the classification rows (see F6). *Accept:* §2.3 names `trigger_teleport`, `info_teleport_destination` and `GetSource` with their points and removals; Table 2.1, Table 2.5 and the ledger agree.

**F3 (P3). `LSQ`'s purpose is misstated.** §2.4, after the `map_dm6` excerpt: "`LSQ()` pads the queue to a multiple of 50 so that `m1` is the first entity". Full blocks already hold their entries in order. `LSQ` (`marker.qc` 133-138) shifts the last, partly filled block down to its first number, so on dm6 it puts m101 to m124 in place. Appendix B §B.2 already says this correctly. *Repair and accept:* text in §6.

**F4 (P3). `FL_REMOVE` has more triggers than `deathmatch` above 5, and the item keeps its think.** §2.3, last sentence of the `PlaceItem` paragraph. `FL_REMOVE` is set for health and armor above `deathmatch` 5 (`items.qc` 150, 370, 409, 447), weapons above `deathmatch` 3 (626 and the like), ammunition in `deathmatch` 4 or 6 (943 and the like), and the invulnerability, invisibility and quad powerups when the powerups option is off (`game_disable_powerups`, 1318, 1395, 1456). `PlaceItem` then clears the model and sets `nextthink` to −1, leaving `.think` as it is (76-80). `AssignVirtualGoal` therefore sees the item as waiting but not on `SUB_regen` with a positive `nextthink`, so it is replaced by a linked same-goal item or `dropper`. *Repair:* text in §6; the Table 2.5 and ledger server-option row should name the powerups option. *Accept:* the sentence lists the three conditions and the −1.

**F5 (P3). Items share the first loader's frame.** §2.6, fourth bullet, names only the order among loaders. `StartItem` schedules `PlaceItem`, which sets `FL_MARKER`, at `time + 0.2` (`items.qc` 113). That is the same moment as `InitFrogbots` (`world.qc` 38), so an item counts as a marker in `Calc_G_time_1` only if its slot precedes the first loader's. The order resolves safely. `dropper`'s low slot runs `LoadMarkers` first (zones exist when `PlaceItem`'s `AssignVirtualGoal` runs). Slots freed during loading are refilled by the next entity spawned (`ED_Alloc`, L23), so only a few remain, and the `N` waypoints take them before the twenty loaders spawn. This is a derivation, not run, and it could fail only if more slots were free at that moment than the map has `N` waypoints (60, 73, 81). *Repair:* text in §6. *Accept:* the bullet names the item case and labels the inference.

**F6 (P3). The item point's 25 is a convention, not an unexplained tuning.** Table 2.5 and the ledger class `PlaceItem`'s `.view_ofs` z 25 as a tuned constant with "none recoverable". Every other Field marker puts its point 24 above its box's bottom by adding the engine's one-unit widening. Spawn spots and waypoints use 25 against a −24 floor offset widened to −25, movers use + 23 on the widened height, and the teleporter uses z 25. `StartItem`'s provisional `'17 17 25'` (`items.qc` 112) puts an unflagged item's point at the middle of its box and 24 above its bottom. `FL_ITEM` widens x and y by 15 and z not at all, so `PlaceItem` corrects x and y to 31 and keeps 25, which leaves an item's point 25 above the floor, one unit higher than the rest. This is inference, since no comment states it, but it recovers a rationale. *Repair:* reclass the row as a derived constant, "24 + 1 by the convention of the other markers (inferred); `FL_ITEM` does not widen z, so the point is 25 above the floor". Add F2's teleporter row (derived, same convention) and the destination's + 27 (id's constant, carried into `GetSource`). Restate Table 2.5's footnote counts and the ledger counts. *Accept:* the table, footnote and ledger agree, and Chapter 9's stale-count open item names Chapter 2.

**F7 (P3). A link leaves the site.** Line under Table 2.1: `[lineage.json](../../workflow/research/lineage.json)` points outside the Hugo content tree and will not resolve on the published site. Chapters 3 and 4 write the path as code. *Repair:* text in §6.

**F8 (P3). `.Z1_task` has a second reader.** §2.7, the zone-1 paragraph, names only `EvalGoal` (`botai.qc` 208). `frogbot_marker_touch` makes the same test at 1061. *Repair:* text in §6.

## 5. Claims checked and found sound

- Table 2.3 and the map-data rows of Table 2.5: `N` 60/73/81; links 331/446/467; descriptions 26/168/10 (the brief's figures from boundary.md §2, recounted); zones 12/13/11; distinct goal numbers 18/16/20; markers with a zone 113/123/131; `.T` 20/3/0; `.view_ofs_z` 10/5/9. The entity split (54/51/51) rests on §B.2, as the table note says.
- Table 2.4: all five rows recomputed from the `N` coordinates (m52 is the first `N` on dm6): slots, descriptions, zones, rises, distances and times agree to the printed digits. 3204 = 4 + 128 + 1024 + 2048, 8192 = `HIGH_ENOUGH`, 256 = `DM6_DOOR` (`defs.qc` 1578-1585).
- §2.7 running example: m58 is the eighth `Z12` call; zone 12's in-zone links from m57, m122 and m120 form the stated chain; `S8_time` at m57 = 1.3223 s; the lookup is at most 1.6866 s. Zone 1 is m44-m47 and m112, with goals 5 (m44) and 6 (m47); exactly five links enter it, from m29, m41, m98, m109 and m121, all to m112, with 257, 265, 257, 257 and 256. The `.Z1_task` induction holds: every outside marker with a finite zone-1 time carries bit 256.
- §2.3 geometry: `SV_LinkEdict` widening (1 in every direction; 15 in x and y only for `FL_ITEM`) gives the stated points for waypoints, spawn spots, items (every item box is 32 wide: `items.qc` `setsize` calls) and movers (`set_view_ofs_z` = top + 24). `func_door` becomes a marker only with `health` or a `targetname` (`doors.qc` 441-449).
- §2.5 and §2.6: seeding, sentinel `dropper`, `touch_marker = m`, the shared cursor, wrap-and-stop logic, loader removal through `.next`, the 100,000-instruction comments (148, 421, 678), "load 40 at a time" (742), the commented-out batch of 150 (570-574); `markers_loaded` gates `AddBot` (`botimp.qc` 789); `load_frogbots` makes `StartFrame` call `LoadFrogbot` (`world.qc` 282-283). The Bellman–Ford reading and the termination argument hold for non-negative times (zero-time links from zoneless markers included).
- §2.8: `UpdateGoal` reads `.Gk_.virtual_goal` at 356-402 and 478-524. No `.Gk_time` is read outside `marker.qc`. `dropper.desire = goal_NULL` and `dropper.virtual_goal = dropper` (`botimp.qc` 127-128), so a missing goal number resolves to a worthless goal.
- `CheckParameters` clamps `sv_maxspeed` to 320-400 (`botimp.qc` 532-551).
- Stopping rule: §2.11's one-sentence mentions, the single 0.13 paragraph and the KTX sentence stay within it; nothing outside the deathmatch frame path of the three maps is explained.

## 6. Exact repairs for the queued corrections

**Correction A (F1).**

In §2.6, paragraph beginning "Given non-negative link times", replace

> this stops, and when it stops each entry is the shortest time over the link graph from that marker to the nearest member of the destination, or 1000 if there is no route.

with

> this stops. When it stops, each goal and zone entry is the shortest time over the link graph from that marker to the nearest member of the destination, and each sub-zone entry is the shortest time over the links that stay inside the marker's own zone, or 1000 if there is no such route.

In §2.7, replace the paragraph beginning "The scheme is two-level." with

> The scheme is two-level. A route time from A to B is the shortest time from A to the member of B's zone that is nearest to A, plus the shortest time from that member to B over links that stay inside the zone. When that second part exists, the sum is the length of a real route, so it is never less than the true shortest time. It equals the true time when some shortest route from A to B passes that nearest member and then stays in the zone. When the zone's own links do not lead from that member to B, the second part is the 1000 of "no route", and the lookup reads 1000 or more although the map has a route. The code does not guard against this, and the shipped files contain it. Counting only the files' links and zones, a lookup from one member of a zone to another reads 1000 for 77 such pairs on dm4, 71 on dm6 and 29 on ztndm3, although the link graph has a route each time. The targets are 14, 5 and 2 markers that their zone's own links never reach, most of them entered only from another zone. Some have the single link of a teleporter trigger, which is never a lookup's destination. Whether the others matter in play depends on what they are, which needs the maps' entity lists. The script `workflow/tools/zone_reach.py` in the book's repository lists them. On the random graphs above, our model matched the shortest time exactly for most pairs and overshot it for the rest. The running example is not affected, because zone 12's own links lead from m57 to m58.

In "What this means in practice", last paragraph, replace

> A marker without a zone, a link to an entity that is not a marker, or a zone of more than 32 markers loads without an error and gives wrong times; the script `workflow/tools/waypoints.py` reports a marker with links and no zone and a zone of more than 32 markers, but a link to a non-marker needs the map file's entity list.

with

> A marker without a zone, a link to an entity that is not a marker, a zone of more than 32 markers, or a zone whose own links do not reach one of its members loads without an error and gives wrong times. The script `workflow/tools/waypoints.py` reports a marker with links and no zone and a zone of more than 32 markers, and `workflow/tools/zone_reach.py` reports the unreachable members. A link to a non-marker needs the map file's entity list.

**Correction B (F2, F6).** The text depends on how the teaching voice of §2.3 is kept. The repair writes it, guided by the facts in F2. Insert after the item paragraph and before the movers paragraph:

> Teleporters take a route of their own, in `triggers.qc`. `trigger_teleport` queues itself. A teleporter with a `targetname` then removes itself and keeps only its number. Any other teleporter sets `FL_MARKER` and a `.view_ofs` of half its widened extent in x and y and 25 in z, which puts its point at the middle of its box, 24 units above its bottom. `info_teleport_destination` queues itself, and 0.1 seconds later Field's `GetSource` gives it the spawn spot's box, touch function and `.view_ofs` if some entity targets it, after raising its origin 27 units as id's version does. Otherwise it removes it. Those triggers are the teleporters of `TravelTime`'s first branch. Other triggers, such as `trigger_push` and `trigger_hurt`, also queue but never become markers, so the numbering does not depend on which entities are markers.

Change "A marker is placed by one of three routes, and each gives it" to "A marker is placed by one of three main routes, and each gives it" and "All three routes call `AddToQue`" to "Every route calls `AddToQue`". Add Table 2.1 rows for `trigger_teleport` (`triggers.qc`, the engine at spawn, load, id's code as modified by Field) and `info_teleport_destination`, `GetSource` (`triggers.qc`, the engine at spawn and `GetSource` as its think 0.1 s later, load, Field's code). Reclass the item z 25 row and add the teleporter and destination rows in Table 2.5 and the ledger as F6 says, then restate the counts.

**Correction C (F3, F4, F5, F7, F8).**

§2.4, replace

> `LSQ()` pads the queue to a multiple of 50 so that `m1` is the first entity ([§B.2](appendix-b-waypoint-format.md#sec-b-2)).

with

> `LSQ()` pads the last, partly filled block of 50 with `world`, which moves that block's entries to the start of the block, so that `mN` is the N-th entity queued (on dm6, m101 to m124) ([§B.2](appendix-b-waypoint-format.md#sec-b-2)).

§2.3, replace

> An item that the `deathmatch` mode removes (`FL_REMOVE`, set by its spawn function above `deathmatch` 5) loses its model and its think but still gets `FL_MARKER` and its number, so links through it keep working.

with

> An item that a server setting removes keeps its place in the graph. Its spawn function sets `FL_REMOVE` for health and armor above `deathmatch` 5, weapons above `deathmatch` 3, ammunition in `deathmatch` 4 and 6, and three powerups when powerups are off. `PlaceItem` then clears its model and sets its `nextthink` to −1, so it never comes back, but it still gets `FL_MARKER` and its number, so links through it keep working. `AssignVirtualGoal` treats it as an item that is waiting.

§2.6, fourth bullet, replace

> **The order of the first thinks matters.** The first loader is the first of the twenty entities spawned, and we infer from the engine's order of thinks (not checked here) that it runs `Calc_G_time_1` before any other loader relaxes anything. Relaxation on uninitialized times would read zeros.

with

> **The order of the first thinks matters.** The first loader is the first of the twenty entities spawned, and we infer from the engine's order of thinks (not checked here) that it runs `Calc_G_time_1` before any other loader relaxes anything. Relaxation on uninitialized times would read zeros. The items share that frame: `StartItem` schedules `PlaceItem`, which makes an item a marker, for the same moment as `InitFrogbots`, so an item is initialized only if its entity slot comes before the first loader's. We infer that it does, because slots freed while the map loads are reused by the next entity spawned, and the waypoints that `N` spawns take any that remain before the loaders are created; this was not run.

Under Table 2.1, replace

> *Lineage is the QuakeWorld build's label from [lineage.json](../../workflow/research/lineage.json):

with

> *Lineage is the QuakeWorld build's label from `workflow/research/lineage.json`:

§2.7, zone-1 paragraph, replace

> which makes the test `touch_marker_.Z1_task & DM6_DOOR` in `EvalGoal` (`botai.qc` 208) on dm6 a test of

with

> which makes the test `touch_marker_.Z1_task & DM6_DOOR` in `EvalGoal` (`botai.qc` 208) and in `frogbot_marker_touch` (1061) on dm6 a test of

## 7. Rival position, boundary case, dependency

*Rival position.* A defender of the current §2.7 would say that zones are, by Field's intent, connected areas, so the 1000 case is a data error outside the code's contract. The code does not enforce that intent, the shipped files break it on all three maps, and the book's claim is about what the code computes from those files. The narrower statement also loses nothing the chapter needs.

*Boundary case.* A marker inside zone z looking up its own zone's members is the purest case, because the zone part is exactly 0 and the answer is the in-zone table alone. That is the case F1 counts, and it needs no positions. Lookups from outside the zone can also hit 1000, but only when the nearest member cannot reach the target in-zone, which needs positions to decide. They are not counted.

*Dependency.* F1's practical weight depends on the identity of m2, m4, m22, m42 (dm6), m1, m3, m5-m9, m25, m31, m38, m52 (dm4) and m4, m5 (ztndm3). That is the same missing BSP entity list the open items already name. m53 (dm6) and m68, m98, m100 (dm4) are placed waypoints, so at least those lookups are not teleporter cases.

## 8. Observations for later checks

- 0.13's `Calc_G_time_2` sets a link to `world` when its target is not a marker (`route_calc.qc` 226-231), the guard whose absence §2.6 notes for 0.12c. The 0.13 paragraph could say so in a clause, but this is optional.
- `trigger_teleport` with a `targetname` is removed rather than kept for firing (Field's change to id's behavior). Whether any of the three maps has one is unknown. This sits outside the chapter unless a supported map has one.
- A queued entity removed at spawn keeps its `mK` global, but `ED_Alloc` hands its slot to the next entity spawned, so `mK` then names that entity as well. Harmless unless a map file links to such a number. Recorded for Appendix B.
- `AssignVirtualGoal` treats any marker with a nonzero `nextthink` as waiting, and doors and trains in an item's zone have one while they move. Their stand-in is computed, but it is read only if a door is some goal's member. Every `Gk` call in the three files names a map entity (the highest is m51, m51 and m47), so whether any of those entities is a door needs the entity list. Not a finding.
