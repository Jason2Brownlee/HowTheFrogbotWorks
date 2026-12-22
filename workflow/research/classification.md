# Classification ledger

[Chapter map](chapter_map.md) · [Boundary](boundary.md#2-competing-answers-and-how-a-reader-can-tell-them-apart) · [Brief](brief.json)

One section per chapter, added by that chapter's technical core and corrected by its code check. Chapter 9 sums the rows. Powerup-only effects are counted as server-option rows at default settings; their underlying class is retained in the rationale. The classes are defined in [boundary.md §2](boundary.md#2-competing-answers-and-how-a-reader-can-tell-them-apart): *map data*, *tuned constant*, *derived constant*, *skill setting*, *general logic*. A branch gated by a server setting is recorded as *server option* and counted separately ([chapter_map.md §1](chapter_map.md#1-decisions), decision 5).

Row format, one row per decisive input:

| Function | File:line | Branch or formula | Input | Class | Value and unit | Rationale |
|---|---|---|---|---|---|---|

## Chapter 1

Recorded by the Chapter 1 technical core (19 December 2026) from the stored 0.12c source, QuakeWorld build. Chapter text: [Chapter 1, §1.8 and Tables 1.6 and 1.8](../../content/docs/01-one-server-frame.md#sec-1-8). Claims C31-C36.

| Function | File:line | Branch or formula | Input | Class | Value and unit | Rationale |
|---|---|---|---|---|---|---|
| `StartFrame` | `world.qc`:241 | `real_frametime = time - old_time` (QW); NetQuake 237 copies `frametime` | clock | general logic | s | Why QW measures rather than reading `frametime`: none recoverable; a commented-out fixed value 0.0549254 (243) suggests experiment |
| `StartFrame` | `world.qc`:264-266 | `marker_time` when `time >= next_marker_time`, then `+ 0.1` | period | tuned constant | 0.1 s | none recoverable; we infer it bounds the cost of waypoint touches |
| `StartFrame` | `world.qc`:268 | `sv_accelerate * real_frametime` | `sv_accelerate` | derived constant | cvar (default 10) | engine's acceleration rule |
| `StartFrame` | `world.qc`:270-271 | `sv_friction * real_frametime`, `1 - …` | `sv_friction` | derived constant | cvar (default 4) | engine's friction rule |
| `StartFrame` | `world.qc`:272 | `* 100` | stop speed | derived constant | 100 units/s | Field's comment: `sv_stopspeed = 100`, the engine default, written as a literal; a changed `sv_stopspeed` is ignored |
| `StartFrame` | `world.qc`:269 | `mouse_friction = 5400 * real_frametime` | 5400 | tuned constant | degrees/s² | none recoverable; the same 5400 offsets nonzero turning accelerations in `FrameAI` 2164-2172 (Chapter 6) |
| `StartFrame` | `world.qc`:279 | `if (postphysics)` | load state | general logic | true once `InitFrogbots` has run | not map data: true on every map (C33) |
| `worldspawn` | `world.qc`:38 | `dropper.nextthink = time + 0.2` → `InitFrogbots` | delay | tuned constant | 0.2 s | none recoverable (load time, not per frame) |
| `InitParameters` | `botimp.qc`:120-121 | QW: `if (maxplayers > 24) maxplayers = 24`; the count (104-110) runs on the `StartFrame` the engine calls before loading the map, so it is exactly the 32 client slots and the cap always applies | `maxplayers` | tuned constant | 24 entities (pool size and the most players with which a bot can still be added; a human joining a full server displaces the newest bot) | none recoverable; QuakeWorld only. In both builds the count runs before the map's entities spawn; in NetQuake it runs in `worldspawn` and equals the server's player limit (review 001 F2; review 002 R1, R2; C32, C48) |
| `LoadMarkers` | `marker.qc`:336-352 | `mapname` is dm6, dm4 or ztndm3, else `invalid_map` | map name | map data | 3 maps | waypoint files (QuakeC, compiled into the progs) exist only for these (C07) |
| `AddBot` | `botimp.qc`:789, 791 | `markers_loaded`; `scoreboardsize >= maxplayers` | load state, player count | general logic | | |
| `FrameAI` | `botai.qc`:1808-1810 | next think `+ 0.19 + 0.02 * random()`, else `time + 0.2` | interval | tuned constant | 0.19 s, 0.02 s, 0.2 s | comment restates the range; we infer the jitter desynchronizes bots |
| `FrameAI` | `botai.qc`:1833, 2193-2201 | `AWARE_SURROUNDINGS` clear: reset and set flag | `.state` | general logic | | first think after `PutClientInServer` |
| `FrameAI` | `botai.qc`:2218 | dead bot: `random() < 0.5` → `.button2` | probability | tuned constant | 0.5 per think | none recoverable; feeds id's respawn rule in `PlayerDeathThink` |
| `FrameAI` | `botai.qc`:2328-2329 | in water or water jump: `velocity_z + 800 * real_frametime` | gravity | derived constant | 800 units/s² | Field's comment: `800 = sv_gravity` (default, written as a literal) |
| `PutClientInServer` | `client.qc`:656 | `.touch_marker_time = time + 5`; `FrameAI` 1823 relocates after it | timeout | tuned constant | 5 s | none recoverable; same 5 s in `check_marker` (`marker.qc` 58), Chapter 5 |
| `SelectSpawnPoint` | `client.qc`:516 | living player within 84 units → spot occupied | distance | tuned constant (id's) | 84 units | id's QuakeWorld code uses `findradius(spot.origin, 84)` |
| `SetAttribs` | `botimp.qc`:44 | `skill_ <= 100`, else `cheat_aim` | threshold | tuned constant | skill 100 | readme: "default 100 is the hardest noncheating skill" |
| `SetAttribs` | `botimp.qc`:47 | `.accuracy = 45 - 0.225 skill` | skill | skill setting | 45 → 22.5 degrees | 45, 0.225: tuned; none recoverable. Not set above skill 100 (C34) |
| `SetAttribs` | `botimp.qc`:51 | `.cheat_aim = (skill - 100) * 0.01` | skill | skill setting | 0 → 1 (skill 100 → 200) | 0.01 derived (rescales to a fraction) |
| `SetAttribs` | `botimp.qc`:55 | `.mouse_accel = 2 + 0.08 skill` | skill | skill setting | 2 → 10 s⁻² | 2, 0.08: tuned |
| `SetAttribs` | `botimp.qc`:56 | `.dodge_amount = 0.01 skill` | skill | skill setting | 0 → 1 | 0.01 derived (fraction) |
| `SetAttribs` | `botimp.qc`:57 | `.mouse_vel = 0.5729578 skill` | skill | skill setting | 0 → 57.29578 degrees per radian | derived: (180/π)/100, Field's comment line 58 |
| `SetAttribs` | `botimp.qc`:60 | `.look_anywhere = 0.01 skill` | skill | skill setting | 0 → 1 (probability) | 0.01 derived (fraction) |
| `SetAttribs` | `botimp.qc`:62 | `.stop_turn_speed = 135 + 4.05 skill` | skill | skill setting | 135 → 540 degrees/s | tuned; 540 is also the yaw-speed cap in `PlayerPostThink_apply` 1366-1369 |
| `SetAttribs` | `botimp.qc`:64 | `.lookahead_time = 5 + 0.25 skill` | skill | skill setting | 5 → 30 s | tuned |
| `SetAttribs` | `botimp.qc`:65 | `.prediction_error = 1 - 0.01 skill` | skill | skill setting | 1 → 0 | 0.01 derived (fraction) |
| `SetAttribs` | `botimp.qc`:67 | `.firing_reflex = 1 / (2 + 0.08 skill)` | skill | skill setting | 0.5 → 0.1 s | tuned; equals 1 / `.mouse_accel` |
| `ClientConnect_apply` | `client.qc`:1548 | `deathmatch <= 3` → `goal_client`, else `goal_client6` | `deathmatch` | server option | 1 in the example | outside the count |
| `NewItems` | `client.qc`:147, 156 | `pre_game`; `deathmatch <= 3` start inventory | `deathmatch`, match state | server option | 1 in the example | outside the count |

**Counts (excluding server options):** map data 1, tuned constant 9 (marker period, mouse friction, `InitFrogbots` delay, QuakeWorld player cap, think interval, dead-bot jump, touch-marker timeout, id's spawn radius, cheat threshold), derived constant 4 (accelerate product, friction product, stop speed, water gravity), skill setting 10, general logic 4 (frame length, `postphysics` gate, add-bot gates, first-think reset). Server options 2. The stuck-bot recovery (`FrameAI` 2273-2280) and ground flags are left to Chapter 7, which owns the pre-think emulation.

## Chapter 2

Recorded by the Chapter 2 technical core (20 December 2026) from the stored 0.12c source, QuakeWorld build. Chapter text: [Chapter 2, §2.10 and Tables 2.3, 2.6, 2.9 and 2.11](../../content/docs/02-the-waypoint-graph.md#sec-2-10). Claims C39-C48. The `LoadMarkers` dispatch on the map name is counted in Chapter 1. Each row is a row of the chapter's input tables (one Table 2.5 until reader_02 split it by stage into Tables 2.3, 2.6, 2.9 and 2.11 without changing any row); the Function column is its "Where" cell; the Branch column is blank where the table states the input in full. Per-map counts are in [waypoints.md §2](waypoints.md#2-counts-script-output).

| Function | File:line | Branch or formula | Input | Class | Value and unit | Rationale |
|---|---|---|---|---|---|---|
| map files | map_dm4/6/ztndm3.qc; marker.qc 333-379 | | positions of placed waypoints (`N`) | map data | 60, 73, 81 | typed or recorded with the editor; no comment |
| map files | map files | | links `.P0` to `.P5` | map data | 331, 446, 467 | same |
| map files | map files | | link descriptions `.D0` to `.D5` | map data | 26, 168, 10 | same |
| map files | map files; marker.qc 755-1000 | | zone numbers `Zn` | map data | 12, 13, 11 zones | same |
| map files | map files; items.qc (19-24) | | goal numbers `Gn` | map data | 18, 16, 20 numbers | same; items add 19 to 24 |
| map files | map files | | marker type `.T` | map data | 20, 3, 0 | same |
| map files | map files; marker.qc 297-301 | | `.view_ofs_z` overrides | map data | 10, 5, 9 | same |
| `map_dm6` | map_dm6.qc | | `dm6_door` | map data | m41, dm6 only | same |
| the map's BSP | engine spawn order | | which entities queue, and in what order | map data | 54, 51, 51 | the engine's spawn order, outside the files |
| `spawn_marker`, `info_player_deathmatch`, `GetSource` | marker.qc 12-36; client.qc 707-744; triggers.qc 396-415 | | box | tuned constant | (−80, −80, −24) to (80, 80, 32) units | none recoverable; we infer a forgiving touch |
| `spawn_marker`, `info_player_deathmatch`, `GetSource` | marker.qc 34; client.qc 716; triggers.qc 410 | | `.view_ofs` (81, 81, 25) | derived constant | units | the engine's one-unit box widening |
| `PlaceItem` | items.qc 62-99 | | `.view_ofs` x, y 31 | derived constant | 15 + 16 units | the engine's 15-unit item widening plus half a 32-unit box |
| `PlaceItem` | items.qc 62-99 (z 25 at 72); items.qc 112 | | `.view_ofs` z 25 | derived constant | units above the floor | 24 + 1 by the convention of the other markers (inferred); `FL_ITEM` does not widen z, so the point is 25 above the floor. Reclassed from tuned by follow_0029_02 (review 004 F6) |
| `trigger_teleport` | triggers.qc 436-466 (459-461) | teleporter without a `targetname` | `.view_ofs`: half the widened extent, z 25 | derived constant | units | the engine's one-unit widening; the point is the box's middle in x and y, 24 above its bottom. Added by follow_0029_02 (review 004 F2) |
| `GetSource` | triggers.qc 396-415 (404); id_qw/triggers.qc 470 | destination that some entity targets | destination origin raised `+ 27` | tuned constant (id's) | 27 units | id's `info_teleport_destination` raises it by the same amount; none recoverable. Added by follow_0029_02 (review 004 F2) |
| `set_view_ofs_z` | map files; marker.qc 297-301 | | `+ 23` and half extents | derived constant | units | we infer 24 − 1, a player's origin height less the widening; not stated |
| `TravelTime` | marker.qc 403-409 | | straight-line distance of the two points | general logic | units |  |
| `TravelTime` | marker.qc 403-409; botimp.qc 532-551 | | `sv_maxspeed` | derived constant | 320 to 400 units/s, set in `CheckParameters` | the engine's run speed |
| `TravelTime` | marker.qc 403-409 | | teleporter link time | tuned constant | 0.5 s | comment "destination is only path"; the figure none recoverable |
| `Calc_G_time_1` | marker.qc 417-576 | | "no route" | tuned constant | 1000 s | none recoverable |
| `Calc_G_time_2` | marker.qc 674-746 (678) | | markers visited per think | tuned constant | 40 | comment on the 100,000-instruction limit |
| `LoadMarkers` | marker.qc 333-379 | | loader entities | tuned constant | 20 | none recoverable |
| `Calc_G_time_2_apply` | marker.qc 584-666 | | relaxation: strictly shorter via a link | general logic |  |  |
| `Calc_G_time_2` | marker.qc 674-746 | | stop when a pass changes nothing | general logic |  |  |
| `Zn`, `Set_sub_arrival_time` | marker.qc 815-829, 963-972 | | sub-zone index is the order of calls | general logic over map data |  |  |
| `Zn_marker`, `Sn_time_` | marker.qc 755-1000 | | zone time plus in-zone time | general logic over map data |  |  |
| `AssignVirtualGoal`, `ExistsPath` | marker.qc 222-289 | | stand-in search in slot order; link adjacency | general logic over map data |  |  |
| spawn functions | items.qc 108-115 (`StartItem`), 62-99 (`PlaceItem`); client.qc 707-718; triggers.qc 396-466 (teleporters), 134-575 (other triggers queue only); doors.qc 441-449, 724; buttons.qc 158; plats.qc 177, 278; marker.qc 297-301 | | which entity kinds queue and set `FL_MARKER` | general logic over the BSP |  |  |
| table sizes | map files | | 6 links, 24 goals, 16 zones, 32 sub-zones, 300 markers, queue blocks of 50 | tuned constant | counts | none recoverable; QuakeC has no arrays |
| `PlaceItem`, `info_player_deathmatch` | items.qc 76-80, 150, 370, 409, 447, 626, 943, 1318, 1395, 1456; botimp.qc 72; client.qc 720 | | `FL_REMOVE` by `deathmatch` mode or the `powerup` option (value 1 of `samelevel`, off at an assumed default of 0); rune precaching | server option |  | outside the count |

**Counts (excluding server options):** map data 9, tuned constant 7 (one id's), derived constant 6, skill setting 0, general logic 7. Server options 1 row (`FL_REMOVE` by `deathmatch` mode or the `powerup` option; rune precaching). Table sizes are one tuned-constant row. Row classes were counted by script from the chapter's Table 2.5 (since reader_02, 20 December 2026, Tables 2.3, 2.6, 2.9 and 2.11; recounted, same totals). Corrected by follow_0029_02 (20 December 2026, review 004 F2 and F6): the item z 25 moved from tuned to derived, and the teleporter point (derived) and the destination's + 27 (tuned, id's) were added; before, tuned 7 and derived 4 over 27 rows, now 29 rows. Chapter 9’s Table 9.1 was reconciled by code_check_09.

**Map data counts.** The per-map counts of markers, links, descriptions by bit, zones, goals, `.T` and `.view_ofs_z` that map-data rows cite are in [waypoints.md §2](waypoints.md#2-counts-script-output), reproducible with `workflow/tools/waypoints.py`; the format is in [Appendix B](../../content/docs/appendix-b-waypoint-format.md). They are counts, not new rows: each chapter still records its own decisive inputs here.

## Chapter 3

Recorded by the Chapter 3 technical core (19 December 2026) from the stored 0.12c source; nothing in these functions branches on the build. Chapter text: [Chapter 3, §3.9 and Tables 3.4-3.6, 3.8 and 3.9](../../content/docs/03-noticing-an-enemy.md#sec-3-9) (split beside their prose by reader_03, 20 December 2026; rows unchanged). Claims C49-C55. The `T_Damage` block (home Chapter 6) and SetMouse's aim-trace switch (home Chapter 6) are classified here because they write `.enemy` ([chapter_map.md §3](chapter_map.md#3-blocks-explained-outside-their-functions-home)). No skill field is read on any of these paths.

| Function | File:line | Branch or formula | Input | Class | Value and unit | Rationale |
|---|---|---|---|---|---|---|
| `check_sound` | `botai.qc`:76 | `vlen(enemy_.origin - self.origin) < 1000` | hearing radius | tuned constant | 1000 units, straight line in 3-D | comment "ear shot"; the figure none recoverable; volume, attenuation and sample ignored |
| `check_sound` | `botai.qc`:67, 74 | `enemy_.client_`; `enemy_ == self.enemy` | the source is a player and already the listener's enemy | general logic | | |
| `sound` | `botai.qc`:94-99; 106 call sites | `enemy_ = msg_entity` | source named by `msg_entity` | general logic | | every live call assigns `msg_entity` earlier in its function |
| `Visible_360`, `Visible_infront`, `BestEnemy` | `botutil.qc`:118, 151; `botai.qc`:132 | `origin + '0 0 22'` at both ends | eye height | derived constant | 22 units | `PutClientInServer` sets `.view_ofs_z = 22` (`client.qc`:658) |
| `Visible_360`, `Visible_infront`, `BestEnemy` | same | `traceline(..., TRUE, self)`; `trace_fraction == 1` | world and brush entities block, players and items do not | general logic | | engine contract for nomonsters |
| `Visible_360`, `Visible_infront` | `botutil.qc`:104, 137 | `visible_object.takedamage` | target can take damage | general logic | | |
| `Visible_360`, `Visible_infront` | `botutil.qc`:106-110, 139-143 | `invisible_finished` and `attack_finished` | ring of shadows, visible within the refire delay | server option | | comment "invisible and not shooting"; underlying class: general logic; powerup option off at assumed defaults |
| `Visible_infront` | `botutil.qc`:155 | `v_forward * normalize(...) > 0.5` | field of view | tuned constant | cosine 0.5 = 60° half-angle, a 120° cone including pitch | header comment "120 degree fov" restates it; why 120, none recoverable |
| `Visible_360`, `Visible_infront` | `botutil.qc`:121, 157, 160-163 | `visible_object_time = time + 3` | memory of a sighting | tuned constant | 3 s | none recoverable |
| SetEnemy (`FrameAI`) | `botai.qc`:1873-1900 | `goalentity_ == enemy_` selects `Visible_360`, else `Visible_infront` | whether the enemy is the goal | general logic | | over Chapter 4's goal |
| SetEnemy, `check_sound` | `botai.qc`:1850, 73; set 1078-1093 | `NOTARGET_ENEMY` | chosen link's `DIFFICULT` or `DM6_DOOR` | map data | description bits | none in the code; we infer concentration on a hard move; cleared by `PlayerPain`, the next marker, or the open dm6 door |
| SetEnemy | `botai.qc`:1859 | `enemy_dist = vlen(...)` | true distance when the enemy is in view | general logic | units | |
| `BestEnemy` | `botai.qc`:115 | `realteam_ != test_enemy.realteam` | teammate test | general logic | | |
| `BestEnemy` | `botai.qc`:117-126 | route time from the bot's marker to the candidate's | route time | general logic over map data | s | Chapter 2's tables |
| `BestEnemy` | `botai.qc`:132-142 | route time back added when the trace is blocked | line of sight | general logic over map data | s, weight 1 | no literal weights the two terms |
| `BestEnemy` | `botai.qc`:123-124, 138-139 | `> 5` → `5 + random()` | cap and tie-break | tuned constant | 5 s, plus [0, 1) s | none recoverable |
| `BestEnemy` | `botai.qc`:130 | `test_enemy != enemy_` | spare the current enemy | general logic | never false in 0.12c | dead: every caller passes `enemy_` = world (1881, 1896, 1903, 2185) |
| `BestEnemy` | `botai.qc`:158 | `enemy_time = time + 1` | hold the choice | tuned constant | 1 s | none recoverable |
| `BestEnemy` | `botai.qc`:161; `botimp.qc`:553 | `predict_time * half_sv_maxspeed` | `sv_maxspeed` | derived constant | 320-400 units/s | the engine's run speed (C40) |
| `BestEnemy` | `botimp.qc`:553 | `sv_maxspeed * 0.5` | factor | tuned constant | 0.5 | none recoverable; makes `.enemy_dist` half the route length to the nearest enemy |
| `BestEnemy` | `botai.qc`:163 | `enemy_dist = 600` | no enemy | tuned constant | 600 units | none recoverable; equals `DesiredWeapon`'s threshold (1456, 1500) |
| `T_Damage` | `combat.qc`:144 | `targ.look_object.firepower < attacker.firepower` | attacker's weapon rating | general logic | | over Chapter 4's `UpdateWeapons` |
| `T_Damage` | `combat.qc`:151 | `enemy_time = time + 1` | hold after a hit by an enemy | tuned constant | 1 s | none recoverable |
| `T_Damage` | `combat.qc`:156 | `enemy_time = time + 2.5` | attention to a teammate who hurt the bot | tuned constant | 2.5 s | comment "being shot by this friend"; figure none recoverable |
| SetMouse (`FrameAI`) | `botai.qc`:2075-2081 | aim trace hits a client of another team | enemy blocking the aim | general logic | | Chapter 6 owns the block |
| `Visible_360`, `Visible_infront`, `NonTeleport` | `botutil.qc`:112-116, 145-149, 82-94 | `game_look_cheat` | `lookcheat` | server option | bit 512 of `samelevel`, off by default | readme 0.12: "experimental lookcheat command" |
| `Add_client` | `lists.qc`:76-82 | `.realteam` = team, else a counter | `teamplay` | server option | | |

*Counts at default settings: map data 1, tuned constant 9, derived constant 2, skill setting 0, general logic 12; server option 3.*

## Chapter 4

Recorded by the Chapter 4 technical core (19 December 2026) from the stored 0.12c source; nothing in these functions branches on the build except effects lines in the powerup code, which do not affect the choice. Chapter text: [Chapter 4, §4.10](../../content/docs/04-choosing-a-goal.md#sec-4-10); since reader_04 (21 December 2026) the rows are shown beside their prose, since rewrite_04 in Tables 4.3, 4.6, 4.10-4.14, 4.16 and 4.17, counts unchanged. Claims C56-C65. Every row is in `botai.qc` unless another file is named. Desire values are in *desire points*: hit points for health, armor, powerups and the enemy; points of the unitless 0-100 `.firepower` scale for weapons and ammunition (the two are added as one currency).

| Function | File:line | Branch or formula | Input | Class | Value and unit | Rationale |
|---|---|---|---|---|---|---|
| `UpdateGoal` | 356-403, 478-525 | `touch_marker_.Gk_.virtual_goal`, k = 1..24 | goal numbers 1-18 from the map file and which items share one | map data | dm6: 16 numbers on 20 markers (G10, G11, G12, G14 have two) | an item with no number is never a goal (C56) |
| `EvalGoal` | 207-215 | `Z_ == 1`, `touch_marker_.Z1_task & DM6_DOOR`, `dm6_door.takedamage` | dm6 door | map data | | we infer: do not turn to shoot the door with an armed enemy in view |
| `UpdateGoal` | 305 | `goal_refresh_time = time + 2 + random()` | refresh period | tuned constant | 2 s + [0, 1) s | none recoverable |
| `EvalGoal` | 226; also `UpdateGoal` 337, 446-447, 467; `EvalGoal2` 265-266, 285 | `/ (goal_time + 5)` | time offset in the score | tuned constant | 5 s | none recoverable; we infer it bounds the score of a near item |
| `EvalGoal2` | 250; `UpdateGoal` 431 | `goal_time2 <= 5` | window for a goal on the way | tuned constant | 5 s | none recoverable |
| `EvalGoal` | 198 | `traveltime <= goal_time - 1.25` | enemy's lead for repulsion | tuned constant | 1.25 s | none recoverable |
| `EvalGoal` | 211 | `enemy_.firepower >= 50` | armed enemy at the dm6 door | tuned constant | 50 rating points | none recoverable; equals one attack bonus |
| `goal_client` | `client.qc`:1520, 1522 | `* 0.01` | scale of the enemy desire | tuned constant | 0.01 per rating point | none recoverable |
| `goal_client` | `client.qc`:1519-1520 | `(self.total_damage + 100)` when `enemy_ == look_object_` | looking at the enemy | tuned constant | 100 hit points | none recoverable |
| `UpdateTotalDamage` | 611-613 | `2 * (...)` | green armor weight | tuned constant | factor 2 | none recoverable |
| `UpdateTotalDamage` | 645-647 | `2 * (...)` | health box weight | tuned constant | factor 2 | none recoverable |
| `UpdateWeapons` | 673-711 | firepower per round | weapon rating | tuned constant | rocket 8 (launcher), 6 (grenade launcher only, cap 50); cell 1; nail 0.1; shell 0.4, ceilings 20 (super shotgun, 50 shells) and 10 (shotgun, 25 shells) | none recoverable; the shell ceilings equal 0.4 x the threshold |
| `UpdateWeapons` | 677, 692, 713-714, 786-787 | attack bonus; cap | rating | tuned constant | +50 launcher with rockets; +50 lightning gun with >= 10 cells; cap 100 | none recoverable; bonus excluded from the desires |
| `UpdateWeapons` | 716-719 | `desire_rockets` | rockets carried | tuned constant | 20 - rockets; 5 from 15 rockets | floor meets the line; figures none |
| `UpdateWeapons` | 721-724 | `desire_cells` | cells carried | tuned constant | (50 - cells) x 0.2; 2.5 from 37.5 cells | floor meets the line; figures none |
| `UpdateWeapons` | 726-729 | `desire_rocketlauncher = 100 - firepower_` | rating before bonus | tuned constant | 100; at least `desire_rockets` | none recoverable |
| `UpdateWeapons` | 740-746 | `desire_grenadelauncher` | rating | tuned constant | 50 - rating; 0 from 50; at least `desire_rockets` (745-746) | none recoverable |
| `UpdateWeapons` | 755-764 | small ammunition, only when rating < 20 | nails, shells | tuned constant | nails 2.5 - 0.0125 x nails; shells 2.5 - 0.05 x shells, 0 from 50 | nails reach 0 at the 200 limit; figures none |
| `UpdateWeapons` | 766-777 | `desire_supershotgun`; nailguns = max with nails | rating | tuned constant | 20 - rating; 0 from 20; super shotgun at least `desire_shells` (776-777), nailguns at least `desire_nails` | none recoverable; shells and nails drop from up to 2.5 to 0 at rating 20 (a jump) |
| `FrameAI` | 1812-1816 | `DELAY_UPDATE_WEAPONS`: `random() < 0.2` | delayed update after firing | tuned constant | 0.2 per think (mean about 1 s) | none recoverable |
| item desire functions | `items.qc`:611-1058 | `+ virtual_enemy.desire_*` (x 1 or x 0.5) | weight on the enemy's desire | tuned constant | 1: launchers, rockets, yellow and red armor; 0.5: super shotgun, nailguns, lightning gun, cells; 0: green armor, health, shells, nails, powerups | none recoverable |
| `goal_armor2`, `goal_armorInv` | `items.qc`:394-401, 433-439 | denial when own desire is 0 | launcher with rockets, health, quad, own armor | tuned constant | health >= 50; yellow only if own `.total_armor` <= 100 | none recoverable; `armor_touch` then sets `HURT_SELF` (Ch. 6) |
| `item_artifact_envirosuit`, `item_artifact_invulnerability` | `items.qc`:1372, 1331 | `.desire = goal_NULL` | biosuit; the pentagram under the powerup option | tuned constant | desire 0: never a goal | none recoverable; the biosuit is present at default settings |
| `DropBackpack` | `items.qc`:1782-1789 | which ammunition backpack is a goal | cells, rockets, nails | tuned constant | cells > 5 x rockets; any rockets; nails >= 50 | none recoverable |
| `LocateDynamicItem` | `items.qc`:1536 | `nextthink = time + 1` while moving | backpack relocation | tuned constant | 1 s | none recoverable |
| `UpdateTotalDamage` | 567-573 | `min(health / (1 - armortype), health + armorvalue)` | damage absorbable | derived constant | hit points | id's armor rule, `combat.qc` 99-106 (ceil rounding ignored) |
| `UpdateTotalDamage` | 575-619 | armor gains and cut-offs | armor items | derived constant | 1 - armortype 0.2, 0.4, 0.7; armorvalue 200, 150, 100; total_armor 160, 90, 30 | the armor spawn functions and `armor_touch`'s refusal test |
| `UpdateTotalDamage` | 621-653 | health gains | health items | derived constant | +100 to 250 below 150; +25 to 100 below 75 | id's megahealth and health box rules; the 15-point box is priced as 25 |
| `goal_shells`, `goal_spikes`, `goal_rockets`, `goal_cells` | `items.qc`:934, 974, 1014, 1054 | 0 at the carrying limit | ammunition | derived constant | 100, 200, 100, 100 | `ammo_touch`'s limits |
| `UpdateWeapons` | 789-790 | `firepower_ * 4` with quad | quad damage | server option | factor 4 | id's quad; ignores `quad_factor` 8 (OctaPower option); acts only while a player has quad damage (none at default settings; book-wide rule for code_check_09); underlying class: derived constant; powerup option off at assumed defaults |
| `EvalGoal` | 224-226 | `lookahead_time_` as horizon and numerator | `.lookahead_time` | skill setting | 5-30 s | Table 1.6 |
| `EvalGoal` | 217 | `goal_time * prediction_error_ * random()` | `.prediction_error` | skill setting | 1-0 (0 at skill 100) | Table 1.6 |
| `UpdateGoal` | `items.qc`:624, 662, 700, 942, 982, 1062, 1108, 1130 | `G19`-`G24` in spawn functions | item kind | general logic | six kinds | same on every map (closes C30's open item) |
| `UpdateGoal` | 405-411; `items.qc` 1746-1814 | `dynamic_item` with a waypoint | dropped backpack | general logic | | id's 120 s removal kept |
| `UpdateGoal` | 317-354 | enemy with a waypoint is a candidate; `virtual_enemy` = enemy or `dropper` | `.enemy`, `.touch_marker` | general logic | | over Chapter 3; `dropper` holds a start inventory (`botimp.qc` 130-131) |
| `EvalGoal` | 176 | `goal_desire > 0` | desire | general logic | | |
| `EvalGoal`, `UpdateGoal` | 187-191, 328-330 | zone lookup from the bot's waypoint | route time | general logic over map data | s | Chapter 2's tables |
| `EvalGoal` | 217-220 | `goal_respawn_time` raises the time | respawn wait | general logic | id's 20 s (health, armor; the megahealth after its rot, `items.qc` 280-287), 30 s (weapons, ammunition) | id's respawn rules kept by Field's touch functions; a rotting megahealth is not its own stand-in (C134) |
| `EvalGoal` | 224-233 | `desire * (L - t) / (t + 5)`, skip if t >= L | score | general logic | | |
| `EvalGoal2`, `UpdateGoal` | 243-295, 424-476 | both orders of a pair | chaining | general logic | | |
| `UpdateGoal` | 416 vs 424-476 | "don't pick twice" for items, absent for the enemy | enemy self-pair | general logic | | dead-ends chaining when the enemy is best and within 5 s (C61) |
| `goal_client` | `client.qc`:1515-1518 | invisible or invulnerable enemy | powerup timers | server option | desire 0 | comment "can't see so how chase?"; acts only while the enemy has a powerup (none at default settings; book-wide rule for code_check_09); underlying class: general logic; powerup option off at assumed defaults |
| `goal_client` | `client.qc`:1520-1522 | `total_damage * firepower` against the enemy's | durability and rating | general logic | | |
| `UpdateGoal` | 347-351 | `enemy_.enemy == self` with desire <= 0 | repulsion | general logic | | |
| `UpdateWeapons` | 731-753, 776-783 | a held weapon gives its ammunition the weapon's desire; lightning = max | inventory | general logic | | |
| refresh events | `botai.qc` 553-554, 1873-1884, 2198; `combat.qc` 144-152; `client.qc` 118-127; item touches | `goal_refresh_time = 0` | events | general logic | | a respawn does not refresh; a `deathmatch 4` backpack is removed without `UpdateGoalEntity` (`items.qc` 1605-1619) |
| `UpdateGoal` | 535-536 | `.goalentity`, `.goal_respawn_time` | hand-on | general logic | | read by SetEnemy (Ch. 3) and `frogbot_marker_touch` (Ch. 5) |
| `ClientConnect_apply` | `client.qc`:1548-1551 | `goal_client` if `deathmatch <= 3`, else `goal_client6` (300 - enemy's `.total_damage`) | `deathmatch` | server option | 300 hit points tuned | |
| weapon spawn functions | `items.qc`:637-640 and the like | `goal_*1` if `deathmatch == 1`, else `goal_*2` (0 if held) | `deathmatch` | server option | | weapons stay in 2 and 3 |
| `EvalGoal` | 178-185; `marker.qc` 46-50 | teammate touched the respawning item | `teamplay` (`.realteam`) | server option | 0.25 sampling, 2.5 s | never fires without teamplay |
| powerup spawn functions; `goal_artifact_invisibility`, `goal_artifact_super_damage` | `items.qc`:1318, 1395, 1456; 1389, 1450; `botimp.qc` 72 | quad, ring and pentagram present only with `GAME_ENABLE_POWERUPS`; then quad and ring priced `200 + self.total_damage` | powerup option, value 1 of `samelevel` (off by default) | server option | 200 hit points tuned | removed at load otherwise (`PlaceItem` 76-80), never priced; a removed item keeps its goal number and gets a stand-in (C125, C132) |
| `UpdateWeapons` | 669, 795-803 | rating 100, or 800 with quad; desires not updated | `deathmatch 4` | server option | | |
| `DropBackpack` | `items.qc`:1746, 1792-1795; 1580-1586 | backpack priced by `goal_health_backpack` | `deathmatch 4` | server option | 20, 0 when invulnerable | a backpack gives 10 health there |
| item touch functions | `items.qc`:237-240, 280-286, 338-341, 910-918, 1222 | health, armor and ammunition: no respawn in `deathmatch 2`; ammunition 15 s in 3 and 5; quad 60 s, ring 300 s under the powerup option | `deathmatch`; powerup option | server option | | weapons stay in 2 and 3 (`items.qc` 544-552, 588-597) |

*Counts at default settings: map data 2, tuned constant 23, derived constant 4, skill setting 2, general logic 14; server option 9.* Revised 21 December 2026 by follow_0041_01 (review 007 Correction F): the quad's and ring's desire moved from the tuned rows to the powerup-option row; floors, respawn and refresh rows restated.

## Chapter 5

Recorded by the Chapter 5 technical core (19 December 2026) from the stored 0.12c source, QuakeWorld build. Chapter text: [Chapter 5, §5.12 and Tables 5.9-5.10](../../content/docs/05-following-a-route.md#sec-5-12). Claims C66-C77. Line numbers are `botai.qc` unless a file is named. Per-map link counts are from [waypoints.md §2](waypoints.md) (dm4, dm6, ztndm3).

| Function | File:line | Branch or formula | Input | Class | Value and unit | Rationale |
|---|---|---|---|---|---|---|
| `frogbot_marker_touch`, `EvalPath` | 998-1044 | candidates are `.P0`-`.P5` of the touched marker | links | map data | 331, 446, 467 links | the map file |
| `frogbot_marker_touch` | 903-906 | ignore a touch while airborne and not swimming | `WAIT_GROUND` | map data | 7, 1, 1 links | comment "when to register touch" |
| `EvalPath` | 832-836 | refuse while `origin_z + 18 <` the touched marker's point | `HIGH_ENOUGH`, `.view_ofs_z` | map data | 0, 1, 0 links | none in a comment |
| `EvalPath` | 838-842 | score from the target's `.P0` unless it is the goal's marker | `LOOKAHEAD` | map data | 9, 15, 4 links | comment "look ahead to .P0"; omits the second link's time (C67); 26 of 28 lead to the approach of a single-link entity, read as a teleporter (C136) |
| `frogbot_marker_touch`; `FrameAI` | 1082-1087; 1961 | look at the linked marker, `NOTARGET_ENEMY`, no dodge | `DIFFICULT` from the file | map data | 15, 10, 4 links | |
| `EvalPath` | 814-830 | door marker refused while open; `DM6_DOOR` links refused while `origin_x > -64` | `dm6_door`, `DM6_DOOR` | map data | m41; 0, 5, 0 links; 64 units | C10: dm6's geometry in general code |
| `frogbot_marker_touch` | 1059-1075 | door task when the goal is in zone 1 and `.Z1_task & DM6_DOOR` | task zone 1 | map data | dm6 only | `.Z1_task` built at load from the descriptions |
| `frogbot_marker_touch` | 1047, 1080-1096 | any non-zero description keeps the look target | description present | map data | 26, 168, 10 links | C29 |
| `EvalPath` | 834 | `+ 18` | step height | derived constant | 18 units | inferred: the engine's step height; not checked against engine source |
| `BestArrowForDirection` | `botutil.qc`:19, 26 | `normalize(v_forward ± v_right * 0.875)` | diagonal | derived constant | 0.875 (41.2°) | equals `VelocityForArrow`'s diagonal (`botphys.qc` 180-193); its own origin is Chapter 7's |
| `GrenadeAlert2` | 1633; `weapons.qc`:1122 | alert until `frogbot_nextthink` | grenade explosion | derived constant | 2.5 s | id's fuse |
| `RocketAlert` | 1648; `weapons.qc`:1182 | remove at `frogbot_nextthink` | rocket lifetime | derived constant | 5 s | id's rocket lifetime |
| `check_marker`; `PutClientInServer` | `marker.qc`:58; `client.qc`:656 | `touch_marker_time = time + 5` | time without a touch | tuned constant | 5 s | none recoverable |
| `LocateMarker` | `marker.qc`:87, 98 | `findradius(org, 1000)`; `+ 1000` if blocked | search radius; penalty | tuned constant | 1000 units; 1000 units | none recoverable |
| `frogbot_marker_touch`; `FrameAI` | 923, 1050-1052; 1934, 1995 | `linked_marker_time` | reach the link; pause after staying | tuned constant | 5 s; 0.3 s | none recoverable |
| `frogbot_marker_touch` | 983-986 | `goal_respawn_time - random() * 5` (goal within 2.5 s) or `* 10` | lateness margin | tuned constant | up to 5 or 10 s; threshold 2.5 s | none recoverable |
| `frogbot_marker_touch` | 982 | `current_goal_time + 1.25` | "way off track" | tuned constant | 1.25 s | none recoverable |
| `frogbot_marker_touch` | 955-967 | ready within 0.2 s; `random() < 0.5`; `'0 0 16'`; `v_forward * 500` | rocket prediction | tuned constant | 0.2 s; 0.5 per step; 16 units; 500 units | none recoverable |
| `EvalPath` | 845-846 | `same_dir + random()` | weights | tuned constant | 1 and 1 points | none recoverable |
| `EvalPath`; `ExplodeAlert` | 857; 1602 | `< 200`; `findradius(org, 200)` | danger radius | tuned constant | 200 units | none recoverable; `T_RadiusDamage` searches 160 (`combat.qc` 251) |
| `EvalPath` | 868 | `- 2.5` and no route terms | danger penalty | tuned constant | 2.5 points | none recoverable |
| `GrenadeAlert1` | 1640; `weapons.qc`:1120 | first alert at 1 s, next 0.75 s later | grenade alert timing | tuned constant | 1 s; 0.75 s | none recoverable |
| `RocketAlert` | 1647, 1652 | every 0.5 s; trace `velocity * 600` | rocket alert | tuned constant | 0.5 s; 600 (s of flight) | the scale only needs to reach a wall |
| `teleport_touch` | `triggers.qc`:349-350 | teleporter `.arrow_time = time + 0.5` | telefrag avoidance | tuned constant | 0.5 s | comment "avoid telefrag"; figure none |
| `frogbot_marker_touch` | 1065-1068 | `'0 0 40'`, `'0 0 16'`, `* 2048` | door trace | tuned constant | 40, 16, 2048 units | none recoverable |
| `FrameAI` | 1930 | `random() < 0.5` | abandon a link held at an edge | tuned constant | 0.5 per think | none recoverable |
| `FrameAI` | 1971, 1976-1978 | `fabs(yawerror) < 90`; `* 0.01` | dodge cone; scale on firepower | tuned constant | 90°; 0.01 per rating point | none recoverable |
| `EvalPath` | 880 | `lookahead_time_ - total_goal_time` | `.lookahead_time` | skill setting | 5-30 s | Table 1.6 |
| `FrameAI` | 1976-1978 | `self.dodge_amount * look_object_.firepower * 0.01` | `.dodge_amount` | skill setting | 0-1 | Table 1.6 |
| `check_marker`; `FrameAI` | `marker.qc`:52-59; 1823-1827 | nearest touched marker; locate after 5 s | touches | general logic | | |
| `LocateMarker` | `marker.qc`:82-110 | nearest marker in sight; teleporters excluded | positions | general logic | | |
| `frogbot_marker_touch` | 910-942 | goal item here, backpack here, intermediate marker | touch, goal | general logic | | |
| `EvalPath` | 845 | `self_dir * normalize(marker_pos - origin_)` | velocity | general logic | cosine | |
| `EvalPath`; `frogbot_marker_touch` | 872-883; 976-986 | early / improves / way off / neither | route times | general logic over map data | s | Chapter 2's tables (C66) |
| `EvalPath`; alerts | 848-869; 1600-1654 | marker `.arrow_time` and the predicted rocket | danger window | general logic | | C70 |
| `frogbot_marker_touch` | 952-973 | predict a rocket only when the enemy cannot see the bot | enemy weapon, sight | general logic | | C69 |
| `teleport_touch` | `triggers.qc`:347-363, 385-387 | teleporter marked; bots heading for it relocate; destination becomes the touch marker | teleport | general logic | | |
| `EvalPath`; `frogbot_marker_touch` | 887-892; 1046-1047 | best score; description becomes `.path_state` | scores | general logic | | |
| `FrameAI` | 1924-1940 | hazard holds the key; `DIFFICULT` then give up | `.arrow_time`, `.arrow_time2` | general logic | | with Chapter 8's timers (C74) |
| `FrameAI` | 1945-1957 | unit vector to the linked marker; zero while staying | positions | general logic | | |
| `FrameAI` | 1959-1972 | dodge on the ground, looking at a player facing the bot | look target, yaw | general logic | | C71 |
| `FrameAI` | 1973-1981 | side-step from a wall, inside the dodge test | `.obstruction_normal` | general logic | | Chapter 7 sets it |
| `BestArrowForDirection` | `botutil.qc`:8-74 | largest dot product of eight arrows | direction | general logic | | C72 |
| `FrameAI` | 1990-1997 | lost way: `LocateMarker`, clear the path | timer | general logic | | |

*Counts at default settings: map data 8, tuned constant 15, derived constant 4, skill setting 2, general logic 15; server option 0. The NetQuake build's back-arrow rule (`botutil.qc` 47-50, 71-73) is a build variant and is not counted. id's door functions are named by contract only and add no row.*

## Chapter 6

Recorded by the Chapter 6 technical core (19 December 2026) from the stored 0.12c source, QuakeWorld build. Chapter text: [Chapter 6, §6.11 and Tables 6.11-6.15](../../content/docs/06-looking-and-firing.md#sec-6-11). Claims C78-C89. Line numbers are `botai.qc` unless a file is named; "turning block" is `client.qc` `PlayerPostThink_apply` 1311-1390. Per-map link counts are dm4, dm6, ztndm3 from [waypoints.md](waypoints.md).

| Function | File:line | Branch or formula | Input | Class | Value and unit | Rationale |
|---|---|---|---|---|---|---|
| `BestLook` | 1142-1182 | candidates are the linked marker's `.P0`-`.P5` | links | map data | 331, 446, 467 links | the map file |
| `EvalLook` | 34-35 | skip a `NO_LOOK` link | `NO_LOOK` | map data | 0, 47, 0 links | the bit's name |
| `EvalLook` | 36-47 | skip `DM6_DOOR` links while the door is shut, m41 while it is open | `dm6_door`, `DM6_DOOR` | map data | dm6 only | comments "door closed", "door open"; C10 |
| `FrameAI` (SetMouse) | 2032-2045 | on a `DM6_DOOR` step aim 38 below the shut door and `try_shoot`; drop the bit once open | `DM6_DOOR`, `.takedamage` | map data | dm6 only | C10 |
| `SetFireButton`; `SelectWeapon` | 1220-1232; 1573-1574 | door weapon preference: shotgun, nailgun, super nailgun, lightning gun; no qualifying choice leaves stale global; `SelectWeapon` stands aside | `DM6_DOOR` | map data | dm6 only | none for the order; we infer splash avoidance |
| `BestLook` | 1117, 1122 | traces at `+ '0 0 22'` | eye height | derived constant | 22 units | `.view_ofs_z` (`client.qc` 658) |
| `BestLook` | 1139 | `velocity * inv_sv_maxspeed` | speed limit | derived constant | 1/320 s/unit | engine cvar |
| SetMouse; `SetFireButton` | 2019, 2065; 1288 | launch height `'0 0 16'` | launch offset | derived constant | 16 units | `W_Attack` 1187 (the 8 units forward are ignored) |
| SetMouse; `SetFireButton` | 2134-2142; 1280-1330 | flight time `rel_dist / 600` or `/ 1000` | projectile speed | derived constant | 600, 1000 units/s | `W_Attack` 1106-1110, 1175; `W_FireSpikes` 684, 729 |
| `SetFireButton` | 1304 | `<= 160` around the blast point | blast radius | derived constant | 160 units | `T_RadiusDamage` `damage_radius = t_radius_damage + 40` (`combat.qc` 251), 120 for rockets |
| `SetFireButton` | 1252, 1354, 1358 | `- 16`; `1440 = 90 * 16`; `360 = 22.5 * 16` | half width | derived constant | 16 units | inferred: `VEC_HULL_MAX` x (`defs.qc` 772); comments give the products only |
| `RocketSafe` | 1399 | `0.25 * self.enemy_dist` | slope | derived constant | 0.25 health/unit | `T_RadiusDamage`: half the distance, halved for the attacker (`combat.qc` 264, 282) |
| `RocketSafe` | 1405-1407 | `* quad_factor` under quad | quad | server option | 4 at deathmatch 1-3 | as `T_Damage` 67-68; underlying class: derived constant; powerup option off at assumed defaults |
| `DesiredWeapon` | 1456 | lightning gun only within 600 | reach | derived constant | 600 units | `W_FireLightning` trace (`weapons.qc` 547) |
| turning block | `client.qc`:1343, 1378 | round to `1.40625` | view step | derived constant | 360/256 degrees | Field's comment in `FixedAngle` (`mathutil.qc` 12); we infer one-byte network angles |
| `BestLook`; `EvalLook` | 1139; 49-50 | motion + facing; cosine + `random()` | weights | tuned constant | 1, 1; 1, 1 | none recoverable |
| SetMouse; `SetFireButton` | 2017-2023, 2038, 2060; 1250 | launcher ground shot | distance, depth | tuned constant | 96; 23; 38 (39) units | 24 of 39 is the hull depth (`VEC_HULL_MIN`); rest none recoverable |
| SetMouse | 2048-2055 | stretch a marker's horizontal offset to 320 | near marker | tuned constant | 320 units | none recoverable |
| SetMouse | 2153-2154 | `- speed * 0.1` | anticipation | tuned constant | 0.1 s | none recoverable |
| SetMouse | 2164-2172 | `± 5400` | offset | tuned constant | 5400 degrees/s² | equals `StartFrame`'s tuned `mouse_friction` (Chapter 1) |
| turning block | `client.qc`:1331-1334, 1366-1369 | caps | turn speed | tuned constant | 450 (pitch), 540 (yaw) degrees/s | none recoverable |
| turning block | `client.qc`:1338-1341, 1384-1387 | pitch limits; crosshair shift | pitch | tuned constant | 78.75, -71.71875; 2.8125 degrees | multiples of 360/256; comment "crosshair"; inferred engine pitch range, unchecked |
| `FrameAI` | 2178 | `random() < 0.4` | weapon check rate | tuned constant | 0.4 per think | none recoverable |
| `SelectWeapon`; `armor_touch` | 1580; `items.qc`:328 | `HURT_SELF` | health; time | tuned constant | 50 health; 0.5 s | none recoverable |
| `DesiredWeapon` | 1461-1462, 1500 | lightning gun pitch window; close-weapon band | angle; distance | tuned constant | ±15 degrees; 600 units | none; 600 reuses the lightning gun's reach |
| `RocketSafe` | 1399 | `80 - ...` | intercept | tuned constant | 80 health | none recoverable; derived value would be 60 |
| `SetFireButton` | 1200 | keep firing a continuous weapon | probability | tuned constant | 0.666667 per fire think | none recoverable |
| `SetFireButton` | 1290, 1311, 1318 | blast check | trace; scaling | tuned constant | 600 units; 1/f and f | none recoverable |
| `SetFireButton` | 1353-1354, 1358 | tolerance shape; 90 in 1440; 22.5 in the cheat tolerance | | tuned constant | u²; 90; 22.5 degrees | comments give products only |
| `BestLook` | 1109 | `random() < self.look_anywhere` | `.look_anywhere` | skill setting | 0-1 | Table 1.6 |
| SetMouse; turning block | 2098; `client.qc`:1328, 1361 | tracking scale | `.mouse_vel` | skill setting | 0-57.29578 | Table 1.6 |
| SetMouse | 2161-2162 | `angle_error * mouse_accel` | `.mouse_accel` | skill setting | 2-10 s⁻² | Table 1.6 |
| turning block | `client.qc`:1362 | fast turn releases the key | `.stop_turn_speed` | skill setting | 135-540 degrees/s | Table 1.6 |
| `FrameAI` | 2242-2244 | fire think period | `.firing_reflex` | skill setting | 0.5-0.1 s | Table 1.6 |
| `SetFireButton` | 1354 | tolerance ceiling | `.accuracy` | skill setting | 45-22.5 degrees | unset above skill 100 (C83) |
| `SetFireButton` | 1356-1374 | blend and pull | `.cheat_aim` | skill setting | 0-1 above skill 100 | C82, C83 |
| `BestLook` | 1115-1140 | toward a visible enemy, else motion and facing | enemy, velocity, view | general logic | | C79 |
| SetMouse; `frogbot_marker_touch` | 2005; 1095-1096 | call `BestLook` only without a look target or at a plain step without a player in view | look target | general logic | | |
| SetMouse | 2010-2063 | enemy's body or the floor; marker's point | look target | general logic | | |
| SetMouse | 2065-2074 | `CLEAR_SHOT` from the aim trace | trace | general logic | | the enemy switch (2075-2082) is counted in Chapter 3 |
| SetMouse; turning block | 2098-2148; 1328, 1361 | tracking (yaw divided by 3D distance) and lead by flight time | target velocity | general logic | | |
| SetMouse; turning block | 2152-2172; 1314-1379 | error, acceleration, friction, rounding | view | general logic | | C78 |
| turning block | `client.qc`:1362-1365 | fast turn: `.arrow = 0`, `.arrow_time` one frame | turn speed | general logic | | C87 |
| `DesiredWeapon` | 1450-1533 | weapon order with ammunition and `.enemy_dist` | inventory, distance | general logic | | C88 |
| `RocketSafe` | 1418 | splash against `.total_damage` | health and armor | general logic | | C80 |
| `CheckNewWeapon` | 1542-1563 | weapon to impulse 1-8 | weapon | general logic | | id's impulse numbers |
| `SetFireButton` | 1198-1245 | refire, pending change, team, `CLEAR_SHOT` | state | general logic | | |
| `SetFireButton` | 1245-1350 | errors; smaller of plain and led yaw | view, target | general logic | | C84, C85 |
| `SetFireButton` | 1288-1324 | blast check: enemy widens, self narrows, teammate refuses | players near the blast | general logic | | |
| `armor_touch`; `SelectWeapon`; SetMouse; `SetFireButton` | `items.qc`:317-330; 1576-1588; 2089-2090; 1234-1243 | `HURT_SELF` | armor, goal | general logic | | C81 |
| `FrameAI` | 2238-2251 | fire clock; one-frame press for non-continuous weapons | time | general logic | | |
| `SetFireButton` | 1365-1373 | pull moves `.v_angle` for this frame's shot only | | general logic | | C82 |
| `DesiredWeapon` | 1434-1448 | `rl_pref` | `gamemode` | server option | off | |
| `RocketSafe` | 1402-1403, 1409-1415 | team total health protection; Black and Earth Magic runes | `healthplay`, runes | server option | off | |
| SetMouse; `SetFireButton` | 2139-2143; 1328-1329 | haste rune doubles assumed nail speed | runes | server option | off | |
| `W_FireAxe`, `W_FireLightning`; `InitParameters` | `weapons.qc`:101-105, 493-504; `botimp.qc`:208-211 | `deathmatch 4` axe and discharge rules; `quad_factor` 8 | `deathmatch` | server option | off | id's QuakeWorld rules (lineage.md §3) |

*Counts at default settings: map data 5, tuned constant 14, derived constant 9, skill setting 7, general logic 16; server option 5. `.prediction_error` is not read on this path (C84). id's weapon and damage functions are named by contract only and add no row; SetMouse's enemy switch and `T_Damage`'s turn toward an attacker are counted in Chapter 3.*

## Chapter 7

Recorded by the Chapter 7 technical core (19 December 2026) from the stored 0.12c source, QuakeWorld build, with the engine contract read in id's GPL engine source (L23). Chapter text: [Chapter 7, §7.11 and Tables 7.8-7.11](../../content/docs/07-moving-like-a-player.md#sec-7-11). Claims C90-C100. Line numbers are `botphys.qc` unless a file is named; "pre-think pass" is `botai.qc` `FrameAI` 2258-2346 and "pre-physics pass" `botai.qc` 1682-1740. Rows marked *counted in Chapter N* repeat an input already in that chapter's section and are not counted again.

| Function | File:line | Branch or formula | Input | Class | Value and unit | Rationale |
|---|---|---|---|---|---|---|
| `VelocityForArrow` | 86 | air turning only on a `DIFFICULT` link | `.path_state` | map data | 15, 10, 4 links (dm4, dm6, ztndm3); also set at run time by SetArrows 1938 | the link's description (C74, C96) |
| `VelocityForArrow` | 96 | the circle passes through the linked marker's point | marker position | map data | coordinates | the map file |
| pre-think pass | `botai.qc`:2315-2316 | `FL_ONTRAIN` keeps `FL_ONGROUND`, so the engine does not move the bot | `train_touch` (`plats.qc` 234-235) | map data | maps with a `func_train`; unknown for the three maps | C90 |
| `VelocityForArrow` | 116, 184, 195 | key limit `sv_maxspeed` | cvar | derived constant | 320-400 units/s | *counted in Chapter 2* |
| `VelocityForArrow` | 123-128, 230-233 | air: component along the wish direction at most 30; step from the full wish speed | air rule | derived constant | 30 units/s | `SV_AirAccelerate`, `PM_AirAccelerate` (L23) |
| `VelocityForArrow` | 167, 222 | water: limit × 0.7; no key: down at 42 | water rule | derived constant | 0.7; 42 = 0.7 × 60 units/s | `SV_WaterMove`, `PM_WaterMove` (L23) |
| `VelocityForArrow` | 105 | `57.29578 = 180 / PI` | unit | derived constant | degrees per radian | comment |
| `FrameAI` | `botai.qc`:1700-1701 | deep water: velocity × (1 − `sv_friction` dt) | water friction | derived constant | `sv_friction` per s | NetQuake `SV_WaterMove` (L23); QuakeWorld players get `sv_waterfriction` × waterlevel (C94) |
| `PlayerPreThink_apply` | `client.qc`:937-941 | drag 0.8 × waterlevel × dt | drag | derived constant | 0.8 per s per level | id's NetQuake `WaterMove` (C94) |
| `PlayerPreThink_apply` | `client.qc`:960-1013 | jump +270 (`JUMPSPEED`); swim stroke 100, 80, 50 | jump | derived constant | units/s | id's `PlayerJump`; QuakeWorld engine 270 |
| `PlayerPreThink_apply` | `client.qc`:839-866 | water jump: traces 8 and 32 up, 24 ahead; 225 up; 50 toward the wall; 2 s | water jump | derived constant | units, units/s, s | id's NetQuake `CheckWaterJump` |
| `PlayerPreThink_apply` | `client.qc`:821-920 | air 12 s; drowning 2-15; lava 10 × level per 0.2 s (1 s with suit); slime 4 × level per s | damage | derived constant | health, s | id's `WaterMove` |
| pre-think pass; `PlayerPostThink_apply` | `botai.qc`:2322-2323; `client.qc`:1152-1176 | record falls below −300; 5 damage below −650 | landing | derived constant | units/s; health | id's `PlayerPreThink`, `PlayerPostThink`; the bot's copy never resets `.jump_flag` in the air |
| pre-think pass | `botai.qc`:2265, 2284, 2292 | water probes −24, +4, +22 | hull | derived constant | units | hull bottom, middle and eye height; the engine's lowest probe is −23 (C91) |
| `obstruction` | 29 | gravity in the air test | gravity | derived constant | 800 units/s² | comment `800 = sv_gravity`; the water correction (2329) is *counted in Chapter 1* |
| `StartFrame`; `DoFriction` | `world.qc`:268-272; 283 | acceleration and friction products; stop speed 100 | cvars | derived constant | | *counted in Chapter 1* |
| `VelocityForArrow` | 180-193 | diagonal 0.7525767 forward, 0.6585046 side | diagonal | tuned constant | ratio 0.875, 41.2 degrees | none recoverable; inferred: a player with forward speed 400 and side speed 350 |
| `CheckParameters` | `botimp.qc`:534-541 | side limit 346.666666 above that speed | `sv_maxstrafespeed` | tuned constant | units/s | none recoverable; a player's side speed would be 350 |
| `CheckParameters` | `botimp.qc`:440-441 | the bot's `sv_accelerate` never below 10 | floor | tuned constant | 10 per s | none recoverable; with the cvar below 10 bots out-accelerate players (C93) |
| `obstruction` | 11, 13, 21, 29 | change of 0.1 counts | tolerance | tuned constant | 0.1 units/s | none recoverable |
| `FrogbotPostPhysics` | 367 | step retry if on the ground before the move or waterlevel ≤ 1 | condition | tuned constant | waterlevel 1 | none recoverable; differs from both engines (C95) |
| pre-think pass | `botai.qc`:2273-2280 | stuck allowance | `numberofclients` | tuned constant | s, summed over stuck bots per frame | none recoverable |
| `DoFriction` | 277-321 | friction only on the ground; proportional above 100, fixed below | speed | general logic | | the engine's rule (C92) |
| `VelocityForArrow` | 147-224 | key bits to a wish direction relative to the view | `.arrow`, `.v_angle` | general logic | | |
| `VelocityForArrow` | 226-242 | step capped along the wish direction | velocity | general logic | | the engine's rule (C92) |
| `VelocityForArrow` | 89-131 | rotate the velocity along the circle through the marker | velocity, marker | general logic | | C96 |
| pre-think pass; `thud_touch`; `FrogbotPostPhysics` | `botai.qc`:2310-2319; 333-339; 354-355 | the ground-flag handshake with `MOVETYPE_STEP` | `.flags` | general logic | | C90 |
| pre-think pass; `FrogbotPostPhysics` | `botai.qc`:2332; 357-358 | water state hidden from the engine and restored | `.waterlevel` | general logic | | C91 |
| `PlayerPreThink_apply` | `client.qc`:955-1017 | jump on `.button2` with id's debounce | `.button2`, flags | general logic | | id's rule |
| `obstruction`; `FrogbotPostPhysics` | 9-66; 365-383 | wall contact and the `walkmove` step retry | velocities | general logic | | C95 |
| pre-think pass | `botai.qc`:2271-2281 | in a solid at the feet: vertical speed 270, then impulse 11 | contents | general logic | | `ClientKill` in Chapter 1 |
| `FrameAI` | `botai.qc`:1692-1695, 1716-1766 | `game_qwphysics` (NetQuake only) | `gamemode` | server option | off | |

*Counts at default settings, QuakeWorld build, excluding rows counted elsewhere: map data 3, tuned constant 6, derived constant 11, skill setting 0, general logic 9; server option 1. The NetQuake-only `DoubleFriction` (edge friction as the literal 2 along `.postvelocity`, C98), the teleporter back-key rule and the display shadows add no counted row. No skill field is read on this path.*

## Chapter 8

Recorded by the Chapter 8 technical core (19 December 2026) from the stored 0.12c source, QuakeWorld build (the NetQuake build compiles the same text for every function here), with the engine contract of `droptofloor` and `findradius` read in id's GPL engine source (L23). Chapter text: [Chapter 8, §8.10 and Tables 8.8-8.9](../../content/docs/08-avoiding-hazards.md#sec-8-10). Claims C101-C112. Line numbers are `botthink.qc` for `AvoidHazards`, `AvoidEdge` and `RunAlongEdge`, and `botutil.qc` for `FallSpot`, `TestTopBlock`, `TestBottomBlock` and `CanJumpOver`.

| Function | File:line | Branch or formula | Input | Class | Value and unit | Rationale |
|---|---|---|---|---|---|---|
| `AvoidHazards` | 40 | ledge jump only on a `JUMP_LEDGE` link | `.path_state` | map data | 4, 6, 3 links (dm4, dm6, ztndm3) | the link's description (C102) |
| `AvoidHazards` | 45, 112 | rise to the linked marker; fall threshold lowered to 36 below the marker if lower | marker position, `.view_ofs_z` | map data | coordinates | the map file |
| `CanJumpOver` | 415-418 | refuse a landing near an `UNREACHABLE` entity | `.T` of markers | map data | 20, 3, 0 markers; every client also | the map file; `client.qc` 1553 (C106) |
| `AvoidHazards` | 55 | apex test (v_z + 270)^2 x 0.000625 >= rise | gravity | derived constant | 0.000625 = 0.5 / 800 per unit | comment; `sv_gravity` forced to 800 (C93) |
| `AvoidHazards` | 47, 122, 175 | rise needing a jump; the probe's 18-unit lift | step height | derived constant | 18 units | inferred: the engine's `STEPSIZE` (as Chapter 5's `HIGH_ENOUGH`) |
| `CanJumpOver` | 352, 391, 397 | mid-step gravity | gravity | derived constant | 12800 = 800 x 16, 9600 = 800 x 12, 800 | comments (C105) |
| `FallSpot`; `TestTopBlock`; `TestBottomBlock`; `RunAlongEdge` | `botimp.qc` 125, 134; 225-264; 286-325; 250 | the player's box and its faces | hull | derived constant | corners +-16, top 32, feet 24, 24.1, slab 1 | `VEC_HULL_MIN`, `VEC_HULL_MAX` (`defs.qc` 771-772) |
| `FallSpot` | 189 | second drop from 256 lower | drop reach | derived constant | 256 units | the reach of the engine's `droptofloor` (L23) |
| `AvoidHazards` | 123, 133, 138, 170, 185, 194 | probe distances | look-ahead | tuned constant | 16, 32 units | none recoverable |
| `AvoidHazards` | 108, 112 | fall depth | depth | tuned constant | 36 units | none recoverable; equals 2 x `STEPSIZE`, the monster step's drop |
| `NewVelocityForArrow`; `AvoidEdge`; `RunAlongEdge` | 23; 228; 275 | hold of a hazard's key, copied into `.arrow_time2` | hold | tuned constant | 0.15 s | none recoverable |
| `AvoidHazards` | 70 | wall has stopped the bot | speed | tuned constant | 32 units/s | none recoverable |
| `AvoidHazards` | 79 | reverse in a corner | chance | tuned constant | 0.5 | none recoverable |
| `CanJumpOver` | 348, 390 | simulation step, refined step | step | tuned constant | 32, 8 units | none recoverable |
| `CanJumpOver` | 354 | most steps | count | tuned constant | 20 | none recoverable |
| `CanJumpOver` | 415 | landing clearance, the bot included | radius | tuned constant | 84 units | none recoverable; comment "don't jump onto/at other clients" (C106) |
| `RunAlongEdge` | 274 | heading that also holds the edge | n.d | tuned constant | 0.5 (60 degrees) | none recoverable |
| `AvoidHazards`; `CanJumpOver`; `RunAlongEdge` | 53, 157; 245 | jump speed | `JUMPSPEED` | derived constant | 270 units/s | *counted in Chapter 7* |
| `FallSpot` | 176-215 | floor, wall, lava or no floor below a point | geometry | general logic | | through `droptofloor` and `pointcontents` (C104) |
| `AvoidHazards` | 144-180, 187-205 | act only if the spot ahead is worse than here | `fall` | general logic | | |
| `AvoidHazards` | 63-96 | slide along a wall or back away | `.obstruction_normal`, `oldvelocity_` | general logic | | C103 |
| `CanJumpOver` | 354-449 | simulated flight, bent by `turning_speed` | velocity | general logic | | C105 |
| `AvoidEdge`; `RunAlongEdge` | 215-230; 250-275 | reverse the key, or mirror it in the edge | velocity, edge normal | general logic | | C108, C109 |
| `FrameAI` | `botai.qc`:1673-1680, 1780-1787 | players removed from the probes | `.solid` | general logic | | C101 |
| `AvoidHazards` | 67, 98, 104 | floor prediction skips water or zero horizontal speed; wall branch can return on water jump | `.waterlevel`, flags, speed | general logic | | |
| `AvoidEdge` | 222-223 | `lavacheat` zeroes old horizontal velocity before a changed key | `gamemode` | server option | off | Field's readme |

*Counts at default settings, QuakeWorld build, excluding the row counted in Chapter 7: map data 3, tuned constant 9, derived constant 5, skill setting 0, general logic 7; server option 1. `SHORT_HAZARD`, `HIGH_ENOUGH` and `NOT_JUMP_LEDGE` are not read on this path. No skill field is read.*

## Sums for Chapter 9

Added by the Chapter 9 technical core (19 December 2026). Chapter 9 sums the sections above and adds no row. The sums are produced by `python3 workflow/tools/partition.py` from the project root, which skips rows whose rationale is exactly *counted in Chapter N*, counts "tuned constant (id's)" as tuned and "general logic over map data" or "over the BSP" as general logic, and fails if any section's rows disagree with its own Counts line. Recomputed by code_check_09 (QuakeWorld build for the lineage table; `--build QUAKE` gives 209 functions, 29,201 tokens, 74-79% Field's):

    Table 9.1 rows (default settings)

    | Chapter | Map data | Tuned | Derived | Skill | General logic (over map data) | Counted | Hand-chosen % | Server option |
    |---|---:|---:|---:|---:|---:|---:|---:|---:|
    | 1 | 1 | 9 | 4 | 10 | 4 (0) | 28 | 36 | 2 |
    | 2 | 9 | 7 | 6 | 0 | 7 (4) | 29 | 55 | 1 |
    | 3 | 1 | 9 | 2 | 0 | 12 (2) | 24 | 42 | 3 |
    | 4 | 2 | 23 | 4 | 2 | 14 (1) | 45 | 56 | 9 |
    | 5 | 8 | 15 | 4 | 2 | 15 (1) | 44 | 52 | 0 |
    | 6 | 5 | 14 | 9 | 7 | 16 (0) | 51 | 37 | 5 |
    | 7 | 3 | 6 | 11 | 0 | 9 (0) | 29 | 31 | 1 |
    | 8 | 3 | 9 | 5 | 0 | 7 (0) | 24 | 50 | 1 |
    | Total | 32 | 92 | 45 | 21 | 84 (8) | 274 | 45 | 22 |
    | Share of counted rows, % | 11.7 | 33.6 | 16.4 | 7.7 | 30.7 | 100 | | |

    Hand-chosen rows if skill rows are added (section 9.2)

    - none: 124 of 274, 45%
    - tuned formulas: 129 of 274, 47%
    - tuned formulas and their reads: 135 of 274, 49%
    - all skill rows: 145 of 274, 53%

    Table 9.2 frame-path tokens, QUAKEWORLD build

    | Home | Functions | Tokens | Field's % | id's % (lower-upper) | CTF-marked % | Field's / modified id / id / third-party functions |
    |---|---:|---:|---:|---:|---:|---|
    | Ch. 1 | 24 | 4,771 | 74-77 | 23-25 | 1 | 6 / 12 / 6 / 0 |
    | Ch. 2 | 49 | 860 | 100 | 0 | 0 | 49 / 0 / 0 / 0 |
    | Ch. 3 | 6 | 674 | 100 | 0 | 0 | 6 / 0 / 0 / 0 |
    | Ch. 4 | 38 | 4,277 | 96-100 | 0-4 | 0 | 38 / 0 / 0 / 0 |
    | Ch. 5 | 20 | 2,725 | 57 | 43 | 0 | 4 / 15 / 1 / 0 |
    | Ch. 6 | 36 | 7,332 | 54-67 | 28-40 | 6 | 14 / 14 / 8 / 0 |
    | Ch. 7 | 9 | 3,879 | 89-94 | 2-8 | 4 | 8 / 1 / 0 / 0 |
    | Ch. 8 | 8 | 2,074 | 100 | 0 | 0 | 8 / 0 / 0 / 0 |
    | Appendix C only | 11 | 1,606 | 53-54 | 46-47 | 0 | 10 / 1 / 0 / 0 |
    | cut (one sentence) | 7 | 537 | 4 | 0 | 96 | 1 / 0 / 0 / 6 |
    | Total | 208 | 28,735 | 73-78 | 18-23 | 4 | 144 / 43 / 15 / 6 |

Chapter text: [Chapter 9, Tables 9.1 and 9.2](../../content/docs/09-logic-data-and-constants.md#sec-9-2). Claims C113-C120. Server options are 22 of 296 rows, so the book reports one partition (chapter_map.md decision 5). A code check that changes a row above must rerun the script and update Chapter 9.
