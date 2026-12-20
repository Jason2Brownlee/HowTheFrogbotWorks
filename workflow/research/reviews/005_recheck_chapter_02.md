# Review 005 — Chapter 2 rechecked after the review 004 corrections

[Chapter 2](../../../content/docs/02-the-waypoint-graph.md) · [Review 004](004_code_check_chapter_02.md) · [Claims](../claims.md) · [Classification](../classification.md#chapter-2) · [Waypoints](../waypoints.md)

Task `recheck_0029`, 20 December 2026. Reviewer stance: a skeptical QuakeC programmer with the stored 0.12c source open (`workflow/code/0.12c/src`, CRLF stripped, a tab read as four spaces, the book's convention), id's QuakeWorld QuakeC (`workflow/code/id_qw`) for the one lineage contrast, the stored 0.13 source for §2.12, `code_inventory.json` and `lineage.json` for callers and labels, and the engine contracts already recorded in L23 (`SV_LinkEdict` widening, `ED_Alloc` slot reuse, think order). No engine file was re-fetched and nothing was compiled or run. Counts were redone with parsers written for this review, not by rerunning the project's own tools alone.

**Verdict: `limited`.** Every correction of review 004 (F1 to F8) is in place and reads correctly against the source. All 14 excerpts and 44 segments still match exactly. Every caller named in Table 2.1 exists, every lineage label and token count agrees with the inventory, every map-data count and the dm6 route arithmetic recompute, the 0.13 paragraph matches the stored 0.13 files, and nothing outside the stopping rule was added. The chapter's answer stands: where the bot can go is typed in, how long it takes is computed. Two P2 statements are still wrong or overstated, and seven P3 items remain, one of them in a research record. None changes a count, a class or the answer. One focused correction is queued (Correction D, §6); no manuscript change was made here.

## 1. Intended answer, reconstructed from the page

Before its first move a bot has a numbered list of markers for one of three maps, up to six links per marker with description bits, a zone and sub-zone index, and goal numbers. `LoadMarkers` dispatches on `mapname`; `Calc_G_time_1` turns links into seconds (distance / `sv_maxspeed`, or 0.5 s out of a teleporter) and seeds 72 tables per marker; twenty loader entities then run a Bellman-Ford-style relaxation, 40 markers per think, until a pass changes nothing. Readers combine a zone time and an in-zone time, and `AssignVirtualGoal` substitutes a stand-in for a respawning item. After review 004 the page also says that a lookup inside a zone can read the 1000 of "no route" where a route exists, and that teleporters and their destinations become markers by their own route.

What a reader could still wrongly infer:

- that Field typed the position of every marker, when 54, 51 and 51 of them are entities the level places (F2);
- that the 21 in-zone "no route" targets are markers the zone's own links never reach, when eight of them are reached from some members (F1);
- that `G1` to `G24` are called only from the map files (F3).

## 2. Review 004's findings, checked against the corrected text

| Review 004 | Where it landed | Result |
|---|---|---|
| F1 (P1), sub-zone times and the 1000 case | §2.6 paragraph "Given non-negative link times"; §2.7 "The scheme is two-level"; practical section | Present. `marker.qc` 613-647 relaxes `.S1_time` to `.S32_time` only when `m.Z_ == m_P.Z_`, and 520-551 starts the others at 1000. My own script (links and zones only, in-zone links restricted) gives 77 of 1,436, 71 of 1,432 and 29 of 2,076 ordered pairs, with 14, 5 and 2 targets: the figures in the chapter. One clause is wrong (F1 below). |
| F2 (P2), teleporter route | §2.3 paragraph, Table 2.1 rows, Table 2.5 rows | Present and exact against `triggers.qc` 396-466 (see §3). |
| F3, `LSQ` | §2.4 | Correct: `LSQ` (133-138) calls `AddToQue_apply` with `self = world` until `que_size` is a multiple of 50, which left-shifts the last block (dm6 m101-m124). |
| F4, `FL_REMOVE` | §2.3 | Correct: health and armor `deathmatch > 5` (items.qc 150, 370, 409, 447), six weapons `deathmatch > 3` (626, 664, 702, 738, 774, 811), five ammunition functions `deathmatch == 4 or 6` (944, 984, 1023, 1064, 1100), three powerups on `game_disable_powerups` (1317, 1394, 1455); `PlaceItem` 76-80 clears the model and sets `nextthink` -1 and leaves `.think`. |
| F5, items share the first loader's frame | §2.6 fourth bullet | Correct and labelled as inference. `InitFrogbots` (lists.qc 146-173) spawns the bot pool, the post-physics entity and runes, removes `path_corner` entities, and only then calls `LoadMarkers`, so the text's "bot entities and waypoints that `InitFrogbots` spawns" is right. |
| F6, classification | Table 2.5, ledger | Correct. `partition.py` reproduces 9 / 7 / 6 / 0 / 7 over 29 rows and 1 server-option row; the ledger rows match Table 2.5 line for line. |
| F7, link out of the site | Table 2.1 note | Fixed; no link in the chapter leaves the content tree. All 21 distinct internal links and anchors resolve (script). |
| F8, second `.Z1_task` reader | §2.7 | Correct: `botai.qc` 1061 lies inside `frogbot_marker_touch` (901-1106). |

## 3. Excerpts, edges, callers, lineage

**Excerpts.** `check_excerpts.py` reports 14 blocks, 44 segments, 0 failing, 0 unlabeled. An independent matcher (every `// [lines omitted]` splits a block; each segment must be a contiguous run of source lines, found in order after the previous segment) also finds all 44, with tab = four spaces. Source lines: `spawn_marker` 12-22, 34-36; `info_player_deathmatch` 707-718, 744; `PlaceItem` 62-74, 93-99; `LoadMarkers` 333-342, 349-355, 357-358, 376, 378-379; `map_dm6` 1-3, 10-11, 16, 25-26; `Calc_G_time_1` 417-418, 423, 425, 427-440, 476 and 478-479, 503, 520, 553, 558-569; `TravelTime` 403-409 (whole); `Calc_G_time_2_apply` 584-588, 613-615, 647, 649-650, 664-666; `Calc_G_time_2` 674-676, 680-689, 716-726, 730, 736-746; `G1`, `S1_time_`, `Z1_marker`, `Z1` 755, 781, 976-1000; `Set_sub_arrival_time` 815-829, 963-972; `EvalGoal` 187-191; `AssignVirtualGoal` 245-262, 273-289. The omitted stretches hold what the captions say (the `MANUAL` blocks, the `// CTF` precaching, the other five links, the other loaders and the commented-out maps).

**Edges and callers, confirmed by `grep` and by the enclosing function:** `LoadMarkers` ← `InitFrogbots` (lists.qc 172); `InvalidMap` ← `AddBot` (botimp.qc 784), `BecomeBot` (974), `LoadPlayer_apply` (client.qc 1486); `AssignVirtualGoal` ← `SUB_regen`, `PlaceItem`, `health_touch`, `item_megahealth_rot`, `armor_touch`, `weapon_touch`, `ammo_touch`, `powerup_touch`, `MatchStartItem`; `ExistsPath` ← `frogbot_marker_touch` (933, 937); `set_view_ofs_z` ← `func_door`, `func_door_secret`, `func_button`, `func_plat`, `func_train_find`; `AddToQue_apply` ← `AddToQue`, `LSQ`; `GetSource` is `info_teleport_destination`'s think. Every `.zone_marker()` call is on a `.touch_marker` or a goal or enemy marker (botai.qc 121, 136, 189, 196, 257, 277, 329, 438, 459, 874, 979; botutil.qc 89), and `LocateMarker` skips `trigger_teleport` (marker.qc 92), so "a teleporter is never a lookup's destination" holds, and the one `to_marker = linked_marker_` (botai.qc 936) feeds `ExistsPath` only. `item_marker_index` is read only inside the `MANUAL` block (marker.qc 1950).

**Lineage and tokens (`code_inventory.json`, `lineage.json`).** `info_player_deathmatch` replaced (7 of 139 tokens kept), `PlaceItem` replaced (60 of 145), `info_teleport_destination` replaced (16 of 25), `StartItem` and `trigger_teleport` modified, `GetSource` new, every other function in Table 2.1 new, in both builds. The chapter's labels and token counts agree. Nothing from 0.13 or id's base is presented as 0.12c or as Field's. The 0.13 paragraph matches `loadmap.qc` 29-109 (one `#ifdef MAP_` branch per name; `maps.h` defines only dm4, dm6 and ztndm3), `route_calc.qc` 184-202 (teleporter 0, `T_WATER` to `WATER_PATH` and `sv_maxwaterspeed`, `JUMP_LEDGE` adds `NO_DODGE`), `TravelTime` called from 0.13's `Calc_G_time_2` rather than `_1`, the fifteen declared stages (1-15), `Calc_G_time_3_path`'s `.S1_next`, and `route_lookup.qc` (`S_time_error` 1,000,000; `SightMarker`).

**New teleporter text against `triggers.qc`.** `trigger_teleport` (436-466): `AddToQue` first; a `targetname` removes it; otherwise `.view_ofs` = 0.5 × (absmax − absmin) with z 25 and `FL_MARKER`, so the point is the box's middle in x and y and 24 above its bottom under the one-unit widening. `info_teleport_destination` (417-424) queues and thinks `GetSource` 0.1 s later; `GetSource` (396-415) tests `find (world, target, self.targetname)`, raises the origin by `'0 0 27'` (id's `info_teleport_destination` does the same, id_qw/triggers.qc 470), gives `SOLID_TRIGGER`, `marker_touch`, the (-80, -80, -24)-(80, 80, 32) box and (81, 81, 25), or removes the entity. `trigger_multiple`, `trigger_once`, `trigger_secret`, `trigger_counter`, `trigger_setskill`, `trigger_onlyregistered`, `trigger_hurt`, `trigger_push` and `trigger_changelevel` (client.qc 357) queue and never set `FL_MARKER`.

## 4. Map data and the running example, recounted

My parser over the three map files (comments stripped) gives `N` 60 / 73 / 81, links 331 / 446 / 467, descriptions 26 / 168 / 10, zones 12 / 13 / 11, distinct goal indices 18 / 16 / 20, zoned markers 113 / 123 / 131, `.T` 20 / 3 / 0, `.view_ofs_z` 10 / 5 / 9, one `LSQ` each, no `Z14` to `Z16` call, `dm6_door` = m41 only. All agree with Tables 2.3 and 2.5 and with `waypoints.py`.

dm6, from the `N` coordinates (m52 is the first): Table 2.4 recomputes to the printed digits (rises +96, +57, +15, −16, −240; distances 116.57, 166.09, 159.72, 97.33, 264.89; times 0.3643, 0.5190, 0.4991, 0.3042, 0.8278). 3204 = 4 + 128 + 1024 + 2048. m58 is the eighth `Z12` call; m57, m122, m120 link inside zone 12 only to their chain neighbours, so `S8_time` at m57 = 1.3223 s and the lookup is at most 1.6866 s. Zone 1 is m44-m47 and m112 with goals 5 (m44) and 6 (m47); exactly five links enter it (from m29, m41, m98, m109, m121; all to m112; 257, 265, 257, 257, 256) and each carries bit 256, so `.Z1_task` has `DM6_DOOR` at every outside marker that reaches zone 1. m41's six descriptions are 1024, 1024, 3076, 1024, 1025, 265: five `JUMP_LEDGE` and one `DM6_DOOR`. The §2.9 sketch (m121's four links: m57, m41, m23, m112; m23 goal 11) matches the file.

`route_model.py` (run unchanged): the assertions hold on 30 graphs (goal, zone and in-zone sub-zone tables equal Dijkstra), and its sentinel line reads 54,132 exact, 3,846 finite overshoots and 361,672 pairs at 1000 or more of 419,650 pairs with a route, as C43 and the chapter's cautious sentence say.

## 5. Classification and the stopping rule

Table 2.5 has 29 counted rows (map data 9, tuned 7 of which the +27 is id's, derived 6, skill 0, general logic 7) and one server-option row, and the ledger has the same rows with the same classes. I found no row in the wrong class. In particular: the box and the 0.5 s, 1000, 40, 20 and table sizes are tuned with the recoverable rationale stated or "none"; the (81, 81, 25), the item (31, 31, 25), the teleporter point and `set_view_ofs_z`'s + 23 follow the engine's widening and are derived, with the two inferred conventions labelled as inferences; `sv_maxspeed` is derived (clamped to 320-400 by `CheckParameters`, botimp.qc 532-551); the relaxation, the stopping test and the two-level lookup are general logic, the last two over map data. The `FL_REMOVE` conditions are a server-option row, not a count.

Stopping rule: §2.11's one-sentence mentions (`MANUAL` editor, `NUMBER_*` constants, the `// CTF` lines), the one 0.13 paragraph and the KTX sentence stay inside it. The teleporter paragraph is needed for `TravelTime`'s first branch. The full `FL_REMOVE` list goes slightly beyond the default path (only the powerup case applies at `deathmatch 1`), but it is the project's server-option row and C125 makes it matter for Chapter 4, so I leave it.

## 6. Findings, prioritized

Priority 2 = false or overstated statement; 3 = imprecision, missing caller or copy.

**F1 (P2). §2.7 says the 21 targets are markers "that their zone's own links never reach".** That is false for eight of them. `zone_reach.py` and my own script show each is reached in-zone from some members: dm4 m8 (not from 13 members), m25, m31, m38, m52, m68, m98, m100 (not from 1 member each). Only 13 of the 21 have no in-link from their own zone at all. The counts, the mechanism and the "most of them entered only from another zone" clause are right. *Consequence:* a reader porting data would look for unreachable zone members and miss the split-zone case (dm4 zone 10 falls into two in-zone pieces, as waypoints.md notes). *Repair:* text in Correction D. *Accept:* the sentence says the targets are not reached from every member, and gives 13 and 8.

**F2 (P2). The opening answer overstates what Field typed.** The second sentence of the opening says "For each waypoint the list gives a position … Field typed or recorded all of that by hand". For the 54, 51 and 51 markers that are the level's own entities (items, spawn points, doors, teleporters), the position comes from the level's entity list through the engine's spawn functions, not from the file (§2.3 and Table 2.5's "the map's BSP" row say so). Goal numbers 19 to 24 for items are set in the item spawn code. The practical section's "typed in by Field" and "Nothing in that knowledge comes from the level's geometry" carry the same shortening. *Consequence:* the chapter's own question, which of the knowledge is typed by hand, gets a stronger yes than its body supports, and a port that reads "everything is in the file" would omit the entity-order dependence. *Repair:* text in Correction D. *Accept:* the opening and the practical section say that the links, descriptions, zones, file goal numbers and the placed waypoints are typed, and that the level supplies the entity markers and their order.

**F3 (P3). Table 2.1 omits callers of `G19` to `G24`.** The row reads "`G1` to `G24`, `Z1` to `Z16` | the map function". Item spawn functions call `G21` (`weapon_supershotgun`, items.qc 624), `G22` (`weapon_nailgun`, 662), `G20` (`weapon_supernailgun`, 700), `G24` (`item_shells`, 942; `item_weapon`, 1108), `G23` (`item_spikes`, 982; `item_weapon`, 1130) and `G19` (`item_cells`, 1062); the inventory agrees, and ztndm3's map file also calls `G20` and `G22`. Table 2.2 and Table 2.5 already say items add 19 to 24. *Repair:* split the row (Correction D).

**F4 (P3). §2.2 counts the typed-in rows wrongly.** "The first four rows are typed in" while Table 2.2's first five rows (`.P`, `.D`, `.Z_` group, `.G_`, `.T` and `.view_ofs_z`) are classed map data. *Repair:* Correction D.

**F5 (P3). §2.1 says "Everything in this chapter runs once".** The load does. The lookups (`Zn_marker`, `Sn_time_`, `ExistsPath`) run on later frames and `AssignVirtualGoal` runs at every pickup and respawn, as the sequence sketch below the sentence shows. *Repair:* Correction D.

**F6 (P3). §2.8 drops a condition.** "A marker whose think is `SUB_regen` stays its own virtual goal": the code requires `nextthink > 0` as well (marker.qc 273-289). A removed item has `.think` unchanged and `nextthink` −1, which is why §2.3 can say it is treated as waiting and falls through to `dropper`. *Repair:* Correction D.

**F7 (P3). The powerup default is stated as a fact.** §2.3 and Table 2.5 say "off by default (bit 1 of `samelevel`)". `GAME_ENABLE_POWERUPS` is 1 (defs.qc 1098), which is the lowest bit, and "bit 1" reads as the second. The archive's `frogbot.cfg` and `quake.rc` set no `samelevel`, and the readme gives no default (line 266: "toggles powerups on and off"). The default of 0 is the engine's cvar default; claims.json C125 records that limit and the chapter does not. The running example already fixes `samelevel 0` (E2). *Repair:* Correction D names the value and the assumption.

**F8 (P3, records). The count of "single outgoing link" targets is wrong in the records.** C122, waypoints.md §3 finding 8 and the status open item say 10 targets have exactly one outgoing link (dm4 m1, m3, m7, m9; dm6 m2, m4, m22, m42; ztndm3 m4, m5). The files give 12: dm4 also has m5 (→ m6, in another zone) and m25 (→ m98, an item with goal 8). Eleven of the twelve are among the 13 with no in-zone in-link; m25 is not a teleporter pattern. The chapter says only "Some", so the manuscript is not wrong. *Repair:* correct the three records (Correction D); the status line is corrected in this receipt's open list.

**F9 (P3). §2.11 names two readers of `.T`; there are three functions that matter.** `CanJumpOver` (botutil.qc 418), `LocateDynamicItem` and `InitDynamicItem` (items.qc 1529, 1571), and a pre-game branch of `T_Damage` (combat.qc 176: a bot with invincibility on an `UNREACHABLE` marker before the match starts kills itself). One clause names it. *Repair:* Correction D.

## 7. Claims checked and found sound

- `Calc_G_time_1` visits every entity in one think (the `count_` batch is commented out, lines 570-574), sets `dropper.flags = FL_MARKER` first and zero at the end, and hands the cursor to `Calc_G_time_2`.
- `Calc_G_time_2`: six apply calls per marker; `count_` counts markers only; wrap resets `m`; a wrap with `no_change` still TRUE ends the load, sets `markers_loaded = load_frogbots = TRUE` and removes the loaders through `.next`. The Bellman-Ford reading and the termination argument hold for non-negative times, zero-time links from zoneless markers included.
- `AssignVirtualGoal`: walks `.Z_head` / `.Z_next`; an item in no zone updates nothing; `dropper.desire = goal_NULL` (botimp.qc 127-128).
- `CheckParameters` clamps `sv_maxspeed` to 320-400 and runs before the first loader think in both builds (`check_parm_time` starts at 0; QuakeWorld runs `InitParameters` once before the map loads and `CheckParameters` after).
- `UpdateGoal` reads `.Gk_.virtual_goal` only (botai.qc 356-402, 478-524); no `.Gk_time` is read outside `marker.qc`.
- Item boxes: all 21 `setsize` calls in items.qc are 32 wide (0 0 0 to 32 32 56; -16 -16 0 to 16 16 56; -16 -16 -24 to 16 16 32), so the item point is the box's middle in x and y whichever origin convention a box uses, and 25 above its bottom after `droptofloor`.
- `func_door` becomes a marker only with `health` or a `targetname` (doors.qc 441-449); the secret door, button, plat and train functions set `FL_MARKER` and call `set_view_ofs_z`.
- Link targets in the chapter's sentences resolve: Chapters 1, 4 and 5 sections, Appendix A §A.4, Appendix B §B.2 to §B.5, §B.8, Tables B.2 and B.3.

## 8. Exact repairs for the queued correction

**Correction D (F1 to F9).** Every old string occurs exactly once in the file as it now stands.

**Opening paragraph (F2).** Replace

> Field typed or recorded all of that by hand, for three maps (dm4, dm6 and ztndm3), and the code has no way to make it from a level.

with

> For three maps (dm4, dm6 and ztndm3) Field typed or recorded the links, the descriptions, the zones, most goal numbers and the positions of the 60, 73 and 81 waypoints he added. The other 54, 51 and 51 markers are entities that the level itself places (items, spawn points, doors and teleporters): their positions come from the level, and the file refers to them by their order in the level's entity list. The code has no way to make any of this from a level.

**§2.2 (F4).** Replace

> The first four rows are typed in; everything below them is built by the loader.

with

> The first five rows are what the map file supplies; everything below them is built by the loader.

**§2.1 (F5).** Replace

> Everything in this chapter runs once, in the first moments of a level, before any Frogbot exists, and every later chapter reads what it leaves behind:

with

> The load in this chapter runs once, in the first moments of a level, before any Frogbot is added, and every later chapter reads what it leaves behind:

**Table 2.1 (F3).** Replace the row

> | `G1` to `G24`, `Z1` to `Z16` | `marker.qc` | the map function | load | Field's code (`Z14` to `Z16` are compiled but no map calls them) |

with the two rows

> | `G1` to `G24` | `marker.qc` | the map function; for `G19` to `G24` also the item spawn functions `item_cells`, `item_shells`, `item_spikes`, `item_weapon`, `weapon_nailgun`, `weapon_supernailgun` and `weapon_supershotgun` | load | Field's code |
> | `Z1` to `Z16` | `marker.qc` | the map function | load | Field's code (`Z14` to `Z16` are compiled but no map calls them) |

**§2.3, the `FL_REMOVE` sentence (F7).** Replace

> when the server's `powerup` option is off, as it is by default (bit 1 of `samelevel`).

with

> when the server's `powerup` option is off. The option is the bit of value 1 in the `samelevel` setting; the archive sets no value, so we take the engine's default of 0, which leaves it off.

**Table 2.5, last row (F7).** Replace

> `FL_REMOVE` by `deathmatch` mode or the `powerup` option (bit 1 of `samelevel`, off by default); rune precaching

with

> `FL_REMOVE` by `deathmatch` mode or the `powerup` option (value 1 of `samelevel`, off at an assumed default of 0); rune precaching

The classification ledger's matching row and claim C125 take the same wording.

**§2.7 (F1).** Replace

> The targets are 14, 5 and 2 markers that their zone's own links never reach, most of them entered only from another zone.

with

> The targets are 14, 5 and 2 markers that the zone's own links do not reach from every other member. Thirteen of the 21 have no link from their own zone at all, so they are entered only from another zone. The other eight, all on dm4, are reached from some members and not from others, because the zone's own links do not run from every member to them.

**§2.8 (F6).** Replace

> If none qualifies, a marker whose think is `SUB_regen` stays its own virtual goal, so a bot may wait for it, and anything else gets `dropper`, whose desire is `goal_NULL`

with

> If none qualifies, a marker whose think is `SUB_regen` and whose `.nextthink` is positive stays its own virtual goal, so a bot may wait for it, and anything else, a removed item (`.nextthink` of −1) included, gets `dropper`, whose desire is `goal_NULL`

**§2.11 (F9).** Replace

> is read by `CanJumpOver` (Chapter 8) and by the dynamic-item code (Chapter 4).

with

> is read by `CanJumpOver` (Chapter 8), by the dynamic-item code (Chapter 4) and by one pre-game branch of `T_Damage` (`combat.qc` 176), where a bot with invincibility standing on an `UNREACHABLE` marker kills itself before the match starts.

**Practical section, first paragraph (F2).** Replace

> a numbered list of waypoints with links, descriptions, zones and goals for dm4, dm6 or ztndm3, typed in by Field, and 72 route times

with

> a numbered list of waypoints with links, descriptions, zones and goals for dm4, dm6 or ztndm3, typed in by Field except for the positions of the level's own entities, and 72 route times

and replace

> Nothing in that knowledge comes from the level's geometry.

with

> Nothing in that knowledge comes from the level's geometry; the level supplies only where its own entities stand.

**Records (F8, F7).** In `workflow/research/claims.md` and `claims.json`, C122: replace "10 have a single outgoing link, the pattern of a teleporter trigger" with "12 have a single outgoing link (dm4 m1, m3, m5, m7, m9 and m25; dm6 m2, m4, m22 and m42; ztndm3 m4 and m5), 11 of them with no in-zone in-link, the pattern of a teleporter trigger; m25 is an item (goal 8)". In `waypoints.md` §3 finding 8, the same replacement for "10 have exactly one outgoing link (…)". In C125 and the Chapter 2 ledger row, "bit 1 of `samelevel`" becomes "value 1 of `samelevel`", and C125's limit (already present in claims.json) goes into claims.md. Rerun `partition.py`; the counts do not change.

## 9. Rival position, boundary case, dependency

*Rival position.* A defender of "never reach" would say a zone is meant to be one connected area, so only the pieces that cannot be entered at all matter. The code does not enforce connectedness, and the shipped dm4 zone 10 is split; the page's claim is about what the loader computes from the files.

*Boundary case.* A zoneless marker keeps all link times at zero and so offers zero-cost edges to its neighbours. That is the one place where "non-negative" is satisfied only because the time is never set; the chapter says so in its third bullet and the model's graphs have no zoneless markers. Nothing on the three maps is zoneless except one queued entity each (dm4 m50, dm6 m50, ztndm3 m2, per waypoints.md), so the effect is bounded by what those entities are.

*Dependency.* F1 and F2 both come back to the entity lists of dm4, dm6 and ztndm3, which are not in the project. Until they are, the chapter cannot say which of the 21 targets are teleporter triggers, destinations or items, nor which of m1 to m51 the duel's route passes.

## 10. What was not checked

The `SV_LinkEdict` widening and `ED_Alloc` slot reuse rest on L23 (id's 1999 engine source; the NetQuake copy for the widening) and were not re-read. The think order of items against the first loader is an inference the chapter labels, and I left it so. Nothing was compiled or run in an engine. Entity identities, positions and the geometry of the m121 → m57 rise need the BSPs. 0.13's stages after `Calc_G_time_3_path` and its later `route_lookup.qc` functions remain unread, as the chapter says.

## 11. Observations for later checks

- The `info_player_deathmatch` caption and §2.11 call the `// CTF` precaching Zoid's. The readme credits Zoid for "the CTF code" (line 494) and Field marks the lines, but no diff against Zoid's source exists (the status file's lineage item). The wording could say "marked CTF" until then.
- `AddToQue_apply` stores nothing beyond 300 entities in the shipped build (the error branch is `MANUAL` only), but still increments `que_size`. No supported map is near it (132 at most).
- Teleport destinations are lookup destinations: a destination that some entity targets becomes a marker with `marker_touch`, so bots can have it as their touch marker. The eight dm4 targets that some members cannot reach may include destinations that bots do land on. That needs the entity list.
