# Running example: the dm6 duel

[Chapter map](chapter_map.md#5-chapter-sequence) · [Brief](brief.json) · [Style guide, visual roles](../style.md#conventions-for-this-book) · [Legend figure](../../static/figures/legend_diagram_vocabulary.svg) · [Claims](claims.md)

Task `example` (Fix a running example and the diagram vocabulary), 19 December 2026. This is a hand trace of the stored 0.12c source under stated assumptions. Nothing was compiled or run, no demo was recorded, and the dm6 BSP was not available. Every step names the function that performs it; every value that the code fixes is computed from the code; every value that depends on the map's geometry or on chance is an assumption listed in [§2](#2-fixed-assumptions). Later chapters reuse this scenario, these names and these marker numbers. A chapter that needs a different case uses a variant from [§6](#6-variants) and says so.

## 1. The choice of map

| | dm4 | dm6 | ztndm3 |
|---|---:|---:|---:|
| Placed markers (`N`) | 60 | 73 | 81 |
| Entity markers before them (items, spawn points, doors, triggers) | 54 | 51 | 51 |
| Links (`.P0`–`.P5`) | 331 | 446 | 467 |
| Link descriptions (`.D0`–`.D5`) | 26 | 168 | 10 |
| … carrying a bit that 0.12c names | 26 | 80 | 10 |
| … carrying only bits 1, 2 or 8, which 0.12c never names or reads | 0 | 88 | 0 |
| `JUMP_LEDGE` links | 4 | 6 | 3 |
| Bits present | DIFFICULT, WAIT_GROUND, SHORT_HAZARD, JUMP_LEDGE, LOOKAHEAD | DIFFICULT, NO_LOOK, WAIT_GROUND, DM6_DOOR, JUMP_LEDGE, LOOKAHEAD, HIGH_ENOUGH | DIFFICULT, WAIT_GROUND, JUMP_LEDGE, LOOKAHEAD |
| Zones, goal indices | 12, 18 | 13, 16 | 11, 20 (G1–G22, gaps) |
| Map-specific code in the AI | none | `dm6_door` (11 runtime references), `DM6_DOOR` bit, task zone 1 | none |

Counts come from a short script over `map_dm4.qc`, `map_dm6.qc` and `map_ztndm3.qc` (regular expressions on `N('…')`, `.P<n>=m<k>`, `.D<n>=<value>`, `Z<n>(` and `G<n>(`); the appendix task makes the script permanent. *Correction, 19 December 2026 (appendix task):* the script is `workflow/tools/waypoints.py` and reproduces every count here ([waypoints.md](waypoints.md)). The row above used to say "reads"; it counts named bits, and since `SHORT_HAZARD` has no reader, dm4 has 24 descriptions with a bit some code tests by name. The D totals match [boundary.md §2](boundary.md#2-competing-answers-and-how-a-reader-can-tell-them-apart) (168, 26, 10).

**Decision: dm6.** It is the only map on which a single short route meets every description bit that 0.12c reads at runtime except `SHORT_HAZARD` (which nothing reads, [§3](#3-findings-made-while-tracing)), and the only map on which the general AI code reads map-specific state (`dm6_door`), so Chapters 4, 5 and 6 can show the special case on the same map as everything else. dm4 would give a simpler graph and the only `SHORT_HAZARD` links, but no `NO_LOOK`, `HIGH_ENOUGH` or door, so Chapter 5's door test and Chapter 6's `EvalLook` filter would need a second map. ztndm3 has the fewest descriptions and is not one of id's maps, so fewer readers can load it. Against dm6: half its descriptions carry inert bits that the book must explain once, and like the other two maps its entity markers (m1–m51) cannot be identified without the BSP.

## 2. Fixed assumptions

| Id | Assumption | Why it is safe or what it costs |
|---|---|---|
| E1 | `QUAKEWORLD` build (`qwprogs.dat`), default cvars: `sv_maxspeed` 320, `sv_gravity` 800, `sv_friction` 4, `sv_accelerate` 10, `sv_stopspeed` 100. | Project rule A9. The NetQuake branch is variant V1. |
| E2 | `deathmatch 1`, `teamplay 0`, `samelevel 0`: `game_rl_pref`, `game_look_cheat`, `game_lava_cheat` and the powerup and rune options are off. | Server options stay outside the five classes; V5, V6 and V7 switch them on. |
| E3 | Two clients: one Frogbot at skill 100 (*the bot*) and one human QuakeWorld client (*the opponent*). | Skill 100 is the readme's default, "the hardest noncheating skill" (`readme.txt`, Skill settings). With two clients every list loop has one rival. |
| E4 | m1–m51 are the entity markers queued by `AddToQue` in BSP order at spawn time; m52–m124 are the 73 `N()` markers in file order ([§3](#3-findings-made-while-tracing), finding 1). Which item, spawn point or door each of m1–m51 is cannot be read from the stored files. | The trace names entity markers only by number, zone and goal index. A dm6 entity list would make them concrete (open item). |
| E5 | When the goal changes, the bot holds the rocket launcher with 5 rockets and 25 shells, 100 health, no armor; the opponent holds the shotgun with 25 shells, 100 health, no armor. | The pickup is offstage because the launcher's marker is one of the unidentified m1–m51. Values follow from id's start inventory and `weapon_touch` (+5 rockets). |
| E6 | At the goal change the opponent stands in zone 12 near m58 (299, −1088, 112), and the opponent's score beats every item's ([§4, beat 4](#beat-4-the-goal-changes-to-the-opponent-chapter-4)). | The inequality is stated so a chapter can check it once item positions are known. |
| E7 | The bot's route reaches m121 (776, −1085, −40) and continues m121 → m57 → m122 → m120 → m58. Between m121 and m57 the floor rises (stairs, ramp or plat) so that the bot can be within 45.56 units below m57 while on the ground. | The 96-unit rise exceeds a standing jump; the code jumps only from higher ground (beat 6). The geometry is unverified without the BSP. |
| E8 | Line of sight exists between the bot on the m57 → m122 leg and the opponent near m58; nothing else blocks the rocket. | Needed for `Visible_360` and the clear shot. |
| E9 | Random draws are described by their range, not by a value, except where a beat says "suppose". | The trace shows which branch a draw selects, not a recorded run. |

## 3. Findings made while tracing

1. **Marker numbers follow spawn order.** `AddToQue` (`marker.qc` 209) numbers every queued entity; items (`StartItem`, `items.qc` 111), spawn points (`info_player_deathmatch`, `client.qc` 707), doors, plats, buttons and triggers (`triggers.qc`, including `trigger_teleport`) queue themselves when the engine spawns them, before `InitFrogbots` calls `LoadMarkers` (`lists.qc` 172); `worldspawn` schedules `InitFrogbots` as the `dropper` entity's think 0.2 s after spawn (`world.qc` 38–39). `AddToQue_apply` shifts each block of 50 so that, after `LSQ` pads the last block, mN is the N-th queued entity. In `map_dm6.qc` every goal index (G1–G16 on m10 … m51) and every `.view_ofs_z` override sits on m1–m51, and the 73 `N()` calls fill m52–m124 exactly. So on dm6, m1–m51 are the map's own entities and m52–m124 are Field's placed waypoints. This is a code reading plus a consistency check, not a check against the BSP.
2. **A marker's point is its origin.** `spawn_marker` gives every placed marker size (−80 −80 −24)–(80 80 32) and `.view_ofs` (81 81 25). We infer from the engine's link code, which widens a non-item entity's absolute box by one unit on each side, that `absmin + view_ofs` equals the marker's origin; Chapter 2 confirmed this against the engine's link code (C39). Travel times are unaffected either way, because both ends carry the same offset.
3. **dm6 carries inert description bits.** 88 of dm6's 168 descriptions contain only bits 1, 2 or 8, and 56 more combine them with read bits (33 = `NO_LOOK` + 1, 2049 = `LOOKAHEAD` + 1, 257 = `DM6_DOOR` + 1, 265 = `DM6_DOOR` + 8 + 1). 0.12c defines no name for these bits, its `MANUAL` editor cannot set them (`marker.qc` 1470–1484 and 2561–2606 cycle only the eight named bits), and no runtime code tests them. We infer they come from an earlier editor; dm6 is the oldest of the three maps' data, since 0.00 played only dm6 ([Appendix A, Table A.1](../../content/docs/appendix-a-release-history.md)); 0.13 keeps only `DM6_DOOR` and `JUMP_LEDGE` from the file (`SAVED_DESCRIPTION` = 1280 in 0.13 `defs.qc`). Chapter 5's bit table must count read bits and list the inert ones separately.
4. **`SHORT_HAZARD` has no reader.** The bit (512) is defined in `defs.qc` and set by the editor, and dm4 carries it twice, but no function outside the editor tests it. Chapters 5 and 8 should say so rather than explain it.

   *Correction, 19 December 2026 (appendix task), to findings 3 and 4:* no code tests bits 1, 2, 8 or 512 by value, but they are not inert. `frogbot_marker_touch` copies the chosen link's whole description into `.path_state` and calls `BestLook` only when it is 0, so a link carrying only these bits makes the bot keep its look target at that marker (C29, [waypoints.md §3](waypoints.md#3-findings-and-corrections)). 0.13's `SAVED_DESCRIPTION` is the mask its editor applies when saving, not when loading.
5. **The `JUMP_LEDGE` window is exact.** `AvoidHazards` (`botthink.qc` 40–56) presses jump only when the bot is on the ground, its linked marker is more than 18 units above its origin, and (vertical speed + 270)² × 0.000625 ≥ that height. From rest the upper limit is 270² / (2 × 800) = 45.5625 units, the apex of a standing jump. A `JUMP_LEDGE` link whose rise exceeds that (m121 → m57 rises 96) is climbed partly by other means; the bit only times the jump.
6. **The dm6 door marker is used only while the door is shut.** `EvalPath` (`botai.qc` 814–818) and `EvalLook` (43–47) skip the door marker m41 when `dm6_door.takedamage` is false (door open); `DM6_DOOR` links are skipped until `dm6_door.origin_x` ≤ −64 (line 828). Zone 1 (m44–m47, m112) is the only zone whose route-time record carries a task mask (`Z1_task`, built in `Calc_G_time_2_apply` from the descriptions along the shortest path).
7. **Chasing a player keeps route time in play.** When the goal is a client, `UpdateGoal` gives it `saved_respawn_time` 0, so `goal_late_time` in `frogbot_marker_touch` is negative and `EvalPath` always applies the route-time terms (lines 877–883).

## 4. The trace

Each beat names the chapter that owns it, the frame stage, the functions in order with file and line, and the decisive branch the beat reaches. Lineage labels follow [lineage.md §10](lineage.md#10-where-the-lineage-table-should-live-in-the-book): all functions below are Field's code unless marked.

### Beat 0: dm6 is loaded (Chapter 2)

Stage: load, over several frames before any bot exists.

1. The engine spawns dm6's entities. Each item, spawn point, door and trigger calls `AddToQue`, becoming m1–m51 (finding 1). The spawn functions are id's code as modified by Field; for example `weapon_rocketlauncher` sets `.desire = goal_rocketlauncher1` because `deathmatch` is 1 (`items.qc` 785).
2. 0.2 s after `worldspawn`, the engine runs the `dropper` entity's think, `InitFrogbots` (`lists.qc` 146), which spawns the bot pool and the `postphysics` entity, then calls `LoadMarkers` (`marker.qc` 333).
3. `LoadMarkers` matches `mapname == "dm6"` and calls `map_dm6`: 73 `N()` calls (`N` → `spawn_marker`, `AddToQue`), `LSQ()`, then the assignments: zones (`Z1`…`Z13`), goals (`G1`…`G16`), links, descriptions, three `.T = UNREACHABLE` markers and `dm6_door = m41`.
4. `LoadMarkers` spawns 20 loader entities (`spawn_load`); `Calc_G_time_1` computes each link's `.P<n>_time` with `TravelTime` (`marker.qc` 403): distance / `sv_maxspeed`, or 0.5 s from a teleport trigger. Then `Calc_G_time_2` repeats `Calc_G_time_2_apply` 40 markers per think until a full pass changes nothing, and sets `markers_loaded`.

Example values (finding 2; `sv_maxspeed` 320):

| Link | Description | Rise | Distance | `TravelTime` |
|---|---|---:|---:|---:|
| m121 → m57 | 3204 = DIFFICULT + WAIT_GROUND + JUMP_LEDGE + LOOKAHEAD | +96 | 116.57 | 0.3643 s |
| m57 → m122 | 8192 = HIGH_ENOUGH | +57 | 166.09 | 0.5190 s |
| m122 → m120 | 0 | +15 | 159.72 | 0.4991 s |
| m120 → m58 | 0 | −16 | 97.33 | 0.3042 s |
| total | | | | 1.6866 s |

Decisive branches reached: which markers, links and descriptions exist (map data); `TravelTime`'s division by `sv_maxspeed` (derived); the relaxation in `Calc_G_time_2_apply` (general logic) and the `Z1_task` mask it builds (general logic over map data).

### Beat 1: the bot joins and spawns (Chapter 1)

Stage: connect and spawn, then the bot's first thinks.

1. `AddBot` (`botimp.qc` 776) takes a pool entity, sets `FL_FROGBOT`, and calls `ClientConnect_apply` (`client.qc` 1535; Field's code with KasCam lines): `Add_client` puts the bot on Field's client list, `.desire = goal_client` because `deathmatch` ≤ 3, `.T = UNREACHABLE`.
2. `SetAttribs` (`botimp.qc` 32) at skill 100: `cheat_aim` 0, `accuracy` 22.5, `mouse_accel` 10, `dodge_amount` 1, `mouse_vel` 57.29578, `look_anywhere` 1, `stop_turn_speed` 540, `lookahead_time` 30, `prediction_error` 0, `firing_reflex` 0.1.
3. `PutClientInServer` (`client.qc` 562) → `SelectSpawnPoint` (497; id's code as modified by Field) picks an `info_player_deathmatch` (one of m1–m51, by chance); the bot gets `MOVETYPE_STEP`, `.touch = thud_touch`, and `.state = 0`.
4. Every server frame from now on: the engine calls `StartFrame` (`world.qc` 234), which sets `real_frametime = time − old_time` (QuakeWorld), `marker_time` every 0.1 s, the products `sv_accelerate · real_frametime`, `sv_friction · real_frametime`, `mouse_friction = 5400 · real_frametime`, sets `postphysics.nextthink = 0.001`, and calls `FrameAI` (`botai.qc` 1662). `FrameAI` runs three passes over the client list: pre-physics (friction, `VelocityForArrow`, `AvoidHazards`), the think (only when `time ≥ .frogbot_nextthink`, then rescheduled 0.19 + 0.02 · `random()` s later, line 1808), and the pre-think emulation (`PlayerPreThink_apply`, ground flags, water gravity). The engine then moves entities, runs the `postphysics` think, `FrogbotPostPhysics` (`botphys.qc` 347), which calls `PlayerPostThink_apply`.
5. First think: `.touch_marker_time` has passed, so `LocateMarker` (`marker.qc` 82) finds the nearest visible marker. `AWARE_SURROUNDINGS` is clear (`.state = 0`), so the think resets `look_object`, `linked_marker`, `goalentity`, `goal_refresh_time` and sets the flag (`botai.qc` 2193–2201). The bot does nothing else this think.

Decisive branches reached: the think interval; `marker_time`; the per-frame products; the `if (postphysics)` gate (true because dm6 is supported); the QuakeWorld `real_frametime`; every `SetAttribs` formula.

*Correction, 19 December 2026 (Chapter 1 technical core), to steps 4 and 5 and the line above:* the `if (postphysics)` gate does not depend on the map; it is true on every map once `InitFrogbots` has run, and map support is tested by `invalid_map`, which keeps `markers_loaded` false so that `AddBot` refuses (C33). At the first think `.touch_marker_time` has *not* passed: `PutClientInServer` sets `.touch_marker` to the spawn spot and `.touch_marker_time` to `time + 5`, so `LocateMarker` is not called; the think only runs the reset block. A fresh pool entity has `.frogbot_nextthink` 0, so the first think comes on the first `FrameAI` after `AddBot`, and the next is set `time + 0.2` (C36). Step 2's list omits nothing, but above skill 100 `.accuracy` is not set (C34, variant V7).

*Correction, 19 December 2026 (Chapter 1 joining repair, review 001 F1-F4), to step 1:* before the opponent can add a bot, `LoadFrogbot` runs from the start of the level until it has read back any saved bots; meanwhile `AddBot` ignores a human's command (C33). The `addbot` impulse (23) goes `ImpulseCommands` → admin-code check → `AddBots` → `AddBot` (`botimp.qc` 1543-1548). With no name typed, that call takes no entity: `AddRandomBot` (720-742) stuffs `wait;init` and `wait;addbot`, `init` (`frogbot.cfg`) sets the count of `.bot` profiles, the next `addbot` makes `SpawnBot` (698-712) stuff `botN`, and the profile (e.g. `bots/bro.bot`) sets name and colours and types `addbot` again; only that call takes a pool entity. In QuakeWorld the pool holds 24 entities whatever the server's limit, so the bot takes the 24th (`InitParameters` 104-121; C32). ~~In QuakeWorld `InitFrogbots` runs as the world entity's think, not `dropper`'s (C48, inferred for the engine side).~~ (Withdrawn; see the next note.)

*Correction, 20 December 2026 (review 002 R1-R2), to step 1 and the note above:* the previous note's struck sentence is wrong. id's QuakeWorld engine calls `StartFrame` once before it loads the map (`sv_init.c` 384-387), so `InitParameters` runs then, counts exactly the 32 client slots, caps the count at 24 and creates `dropper`; `worldspawn` then sets `dropper`'s think, and `InitFrogbots` runs as `dropper`'s think 0.2 s later, as in NetQuake (C48; engine source read, not run; the 1998 servers may differ, L23). The pool of 24 and the bot's 24th entry stand. 24 is the most players with which a bot can still be added; a human who joins a full server displaces the newest bot (C32).

### Beat 2: the bot picks its enemy (Chapter 3)

Stage: second think, `FrameAI`'s SetEnemy block (`botai.qc` 1850–1904).

`enemy_` is world and `look_object_` is not a client, so the block calls `BestEnemy` (`botai.qc` 107). The opponent is the only client with another `realteam`. Its score is the route time from the opponent's `touch_marker` to the bot's (`zone_marker`, `sub_arrival_time`), capped at 5 + `random()`; if a traceline between them is blocked, the route time the other way is added. The opponent wins by default: `.enemy` = opponent, `.enemy_time = time + 1`, `.enemy_dist = predict_time · 160` (`half_sv_maxspeed`).

Decisive branches reached: the teammate test (`realteam`), the route-time score and its 5-second cap (general logic over Chapter 2's tables; the 5 is a tuned constant).

*Correction, 19 December 2026 (Chapter 3 technical core):* the first term of the score runs the other way, from the bot's `touch_marker` (`from_marker = touch_marker_`) to the opponent's (`to_marker`); the time added when the trace is blocked is the one from the opponent's marker to the bot's (`botai.qc` 117-122, 135-142). `.enemy_dist` is the smaller term over all candidates times 160, which is half the route length to the nearest enemy. With one candidate the choice is unaffected. The bot picks the opponent without seeing or hearing it (C49, C55).

### Beat 3: the first goal and the pickup (Chapter 4)

Stage: same think, SetGoalentity block (`goal_refresh_time` was reset to 0).

`UpdateGoal` (`botai.qc` 303) asks the opponent's `.desire` (`goal_client`, `client.qc` 1513): both players have `total_damage` 100 and `firepower` 10 (shotgun with 25 shells), and the bot is not looking at the opponent, so `enemy_desire` = (100 · 10 − 100 · 10) · 0.01 = 0. The opponent's `.enemy` is not the bot, so there is no repulsion. `UpdateGoal` then scores each goal's virtual goal from the bot's marker (`EvalGoal`): score = desire · (30 − t) / (t + 5) for route time t < 30 s. A fresh spawn's `UpdateWeapons` values make the launcher the strongest desire: `desire_rocketlauncher` = 100 − 10 = 90 for the bot, plus the opponent's 90 through `virtual_enemy` (`goal_rocketlauncher1`, `items.qc` 759). E5 assumes the bot then reaches and takes the launcher: `weapon_touch` (`items.qc` 523; id's code as modified by Field) adds 5 rockets, sets `UPDATE_WEAPONS`, calls `UpdateGoalEntity` and schedules the respawn 30 s later. At the next think `UpdateWeapons` (`botai.qc` 665) gives firepower 5 · 8 = 40, plus 10 for 25 shells, plus the attack bonus 50, so 100; `desire_rocketlauncher` becomes 100 − 50 = 50.

Decisive branches reached: the desire formulas and their literals (tuned), the desire-over-time score (general logic), `prediction_error` 0 (skill setting), item respawn timing.

*Correction, 19 December 2026 (Chapter 4 technical core):* the launcher is not the strongest desire at spawn. With both players at 100 health, no armor and the shotgun with 25 shells, the bot's desires (own plus the opponent's) are red armor 400, yellow armor 300, quad and ring 300 each, rocket launcher 180, lightning gun 135, megahealth 100, green armor 85.7, grenade launcher 80, rockets 40. E5's pickup therefore also assumes the launcher's score wins: for example, against a yellow armor 10 s away (score 400) the launcher must be under 5.9 s away. The opponent's `.enemy` *is* the bot, because `FrameAI` runs `BestEnemy` for humans (2181-2190, C37); there is no repulsion only because the opponent's desire is 0 (C63).

### Beat 4: the goal changes to the opponent (Chapter 4)

Stage: the think after the pickup (`UpdateGoalEntity` set `goal_refresh_time` to 0).

`goal_client` now gives `enemy_desire` = (100 · 100 − 100 · 10) · 0.01 = 90 while the bot is not looking at the opponent, and (200 · 100 − 100 · 10) · 0.01 = 190 once it is. With route time t_e to the opponent the score is 90 · (30 − t_e) / (t_e + 5). E6 assumes this beats every item; the launcher itself drops out because its 30 s respawn exceeds `lookahead_time`. `EvalClient2` and `EvalGoal2` then test chaining the opponent with the best item and keep the opponent. `self.goalentity` = opponent; `goal_respawn_time = time` (finding 7).

Decisive branches reached: `goal_client` (not `goal_client6`: `deathmatch` is 1, a server option), the chaining test, the respawn wait (none for a client).

*Correction, 19 December 2026 (Chapter 4 technical core):* the launcher does not drop out. Its 30 s respawn is counted from the pickup, so a think later the wait is just under 30 s, below `lookahead_time`, and the launcher stays a candidate through its own marker at desire 50 + 90 = 140 with a score below 1. E6 must also beat the yellow armor (300), red armor (400), powerups (300) and rockets (70), whose desires exceed the opponent's 90. Once the opponent is the best goal and within 5 s, `EvalClient2` pairs it with itself and no item can be chained first (C61).

*Correction, 21 December 2026 (review 007 Correction F, applied by follow_0041_01):* at E2 (`samelevel 0`) the powerup option is off, so the quad, ring and pentagram are removed at load and never priced (C132). The desires at spawn and E6's comparison exclude them: E6 should read "the opponent's score beats every item present at E2's settings", that is the armor, health, weapons and ammunition, and the powerups (300) above are not part of it. The earlier notes stand otherwise.

### Beat 5: choosing the link at m121 (Chapter 5)

Stage: a later think, SetPath block, when the bot's touch marker becomes m121.

`marker_touch` → `check_marker` (`marker.qc` 44–60, only on `marker_time` frames) set `.touch_marker` = m121. `old_linked_marker` differs, so `frogbot_marker_touch` (`botai.qc` 901) runs. It computes `current_goal_time` from m121 to the opponent's marker, then `EvalPath` (812) for each link:

| Link | Description | What `EvalPath` does |
|---|---|---|
| P0 → m57 | 3204 | `LOOKAHEAD`: scores the route time from m57's `.P0`, m122; `HIGH_ENOUGH` not set. Best score: toward the goal and shortest. |
| P1 → m41 | 0 | `from_marker == dm6_door` and the door is shut (`takedamage` true), so it is scored like any marker. |
| P2 → m23 | 0 | Scored; leads to zone 9's goal G11, away from the opponent. |
| P3 → m112 | 256 = DM6_DOOR | `dm6_door.origin_x` is 0 > −64: rejected (`return`). |

Each score is direction agreement + `random()`, minus 2.5 if an explosion alert covers the marker, plus `lookahead_time − total_goal_time` when the link improves the route time (finding 7). E7 assumes m57 wins. `.path_state` = 3204, `.linked_marker` = m57. Because `DIFFICULT` is set, the bot sets `NOTARGET_ENEMY` and looks at m57 (`botai.qc` 1082–1087) instead of calling `BestLook`. `CheckTasks` does nothing: the goal is not in zone 1. SetArrows then aims `dir_move` at m57; dodging is skipped because `DIFFICULT` is set (line 1961); `BestArrowForDirection` (`botutil.qc` 8) picks the arrow nearest that direction, here `FORWARD`, since the bot is looking at m57.

Decisive branches reached: the description bits `DIFFICULT`, `LOOKAHEAD`, `DM6_DOOR`, `WAIT_GROUND` (next beat) and the door tests (map data); the route-time comparison (general logic); the explosion window (not triggered: V4).

*Correction, 19 December 2026 (Chapter 5 technical core):* the score above is incomplete. A dangerous marker loses 2.5 points and gets no route-time term at all; a link whose total exceeds the current route time by more than 1.25 s, without improving, loses its total; nothing is added when the bot would be early (C66, C70, C73). With `LOOKAHEAD` the P0 link's total is the m121 → m57 time plus the route time from m122, 1.1676 s against 1.6866 s through m57, because the m57 → m122 leg is left out (C67). The term is 30 − 1.1676 = 28.83 at skill 100. P1 and P2 cannot be scored without m41's and m23's positions, so E7 stays an assumption. V4's penalty likewise replaces the route-time term rather than adding to it.

### Beat 6: the jump (Chapters 7 and 8)

Stage: pre-physics pass of the frames between m121 and m57, then the engine move and post-physics.

Each frame `FrameAI` clears `.button2`, applies `DoFriction` (`botphys.qc` 275), then `VelocityForArrow` (76) turns `.arrow` into ground acceleration (`sv_accelerate · real_frametime`, `sv_maxspeed`), with its `DIFFICULT` air-circle branch when airborne. `AvoidHazards` (`botthink.qc` 36) takes its `JUMP_LEDGE` branch: while on the ground with m57 more than 18 units above the bot's origin, it presses jump as soon as (velocity_z + 270)² × 0.000625 ≥ the rise, that is within 45.5625 units from rest (finding 5). E7 places that moment partway up the rise. The same frame's pre-think pass runs `PlayerPreThink_apply` (`client.qc` 955–1013): on the ground with `FL_JUMPRELEASED`, it clears `FL_ONGROUND`, plays the jump sound through Field's `sound` wrapper, and adds 270 to `velocity_z`. The engine moves the `MOVETYPE_STEP` bot. On landing the engine's touch calls `thud_touch` (`botphys.qc` 333), which swaps `FL_ONGROUND` for `FL_THUD` to stop the landing sound; `FrogbotPostPhysics` restores `FL_ONGROUND` and runs `obstruction` and the step retry with `walkmove`. When the bot touches m57 on the ground, `WAIT_GROUND` lets the touch register (`frogbot_marker_touch` 903–906).

Decisive branches reached: the `JUMP_LEDGE` jump and 0.000625 = 0.5 / `sv_gravity` (map data, derived); the ground branch of `VelocityForArrow` and the engine constants copied into QuakeC (derived); the `FL_THUD` handshake (Chapter 7 traces it against the engine). Hazard prediction (`FallSpot`, `CanJumpOver`, `AvoidEdge`) is skipped this frame because the `JUMP_LEDGE` branch returns; on the frames before the jump it runs and finds no fall (assumption: the rise is not an edge).

*Correction and addition, 19 December 2026 (Chapter 7 technical core):* the engine moves the bot on every frame, not only in the air: the pre-think pass removes `FL_ONGROUND` from every living bot before the move (`botai.qc` 2310-2319), because the engine's `MOVETYPE_STEP` rule moves only entities without it; the slide re-detects the floor each frame (C90). `thud_touch` acts only on a frame when the bot lands without having stood on the ground before the move, and it hides the landing from the engine's monster sound `demon/dland2.wav`; the bot's own landing sound comes from `PlayerPostThink_apply` (C90). In the air on the `DIFFICULT` link from m121, `VelocityForArrow` ignores the key and bends the horizontal velocity toward m57 by at most about 30 units/s per frame (C96). On m57 → m122 (166.09 units, 0.5190 s at 320), a bot already at full speed keeps exactly 320 units/s on flat ground; from rest it reaches 320 after five 0.03-s frames and arrives about 0.04 s late (C99). The 57-unit rise is climbed by the step retry if it is stairs (C95); its shape stays unknown (E7). Water plays no part on the route.

*Addition, 19 December 2026 (Chapter 8 technical core):* at m121 the remaining rise (96) is outside the `JUMP_LEDGE` window (18 to 45.5625 units from rest), so no jump is pressed there and the wall branch is skipped on this link; at least 50.4375 units must be gained before the ledge jump if vertical speed at the trigger is zero (stairs by the step retry, or a slope), and the jump is pressed on the first frame the remaining rise is within the window. The test checks only the ideal apex height; Chapter 7's airborne step retry (C95) may lift a bot whose feet are within 18 units of the lip, so it is the margin for early or late contact. Whether this jump uses it depends on E7 (C111). Variant V9 is traced in Chapter 8 §8.5-8.7; on the ground `CanJumpOver` also refuses landings within 84 units of the bot itself (C106).

*Addition, 22 December 2026 (rewrite_05):* the three references around the jump are, in the order `.touch_marker`, `.old_linked_marker`, `.linked_marker`: m121, m121, m57 on the way; m57, m121, m57 in the air (held by `WAIT_GROUND`) and still after landing; m57, m57, m122 after the step. The middle state assumes that the bot is in the air at its first think with m57 as the touch marker. Over about 12 units of height below the jump point the boxes already overlap while the bot is on the ground, and a think there would run the step early, with `HIGH_ENOUGH` refusing m122 (C150).

### Beat 7: m57 → m122, hearing the opponent (Chapters 5 and 3)

Stage: the think at m57, then any frame on which the opponent fires.

At m57, `frogbot_marker_touch` clears `NOTARGET_ENEMY` and `EvalPath` scores P0 → m122 with 8192 = `HIGH_ENOUGH`: the link counts only if the bot's origin is no more than 18 units below m57's point, true on m57's floor. `.path_state` = 8192, which is non-zero but neither `DIFFICULT` nor `DM6_DOOR`, so the bot keeps its look object and does not call `BestLook` (`botai.qc` 1080–1096).

E6 has the opponent fire near m58, 414.8 units away. id's `W_Attack` as replaced by Field (`weapons.qc` 961) calls `sound` with `msg_entity` = opponent. Field's wrapper (`botai.qc` 94) plays it through `sound_apply` and calls `check_sound` (65): the bot is not `NOTARGET_ENEMY`, its `.enemy` is the opponent, it is not already looking at the opponent, and 414.8 < 1000, so `Visible_360` (`botutil.qc` 102) traces from eye height (22) to the opponent and, with E8, sets `.look_object` = opponent. On the next think the SetEnemy block confirms visibility with `Visible_360` and sets `.enemy_dist` to the true distance. The opponent's rocket also gets `RocketAlert` as its think (V4).

Decisive branches reached: the hearing radius 1000 (tuned), the line-of-sight test, the absence of a field-of-view test when hearing (`Visible_360`; seeing uses `Visible_infront`, V3), the look cheat path not taken (server option off).

*Note, 19 December 2026 (Chapter 3 technical core):* at this point the opponent is the bot's goal (beat 4), so SetEnemy's next think would test it with `Visible_360` anyway (`botai.qc` 1873-1876). Under E8, hearing moves the change of look object earlier by at most one think interval (about 0.2 s); the new look object is read by the next think's SetMouse and by the fire think (C55).

### Beat 8: weapon, aim and fire (Chapter 6)

Stage: the think after hearing, then fire thinks every 0.1 s, then post-physics.

SetMouse (`botai.qc` 2003–2172): the look object is the enemy, so `try_shoot`; with the rocket launcher and the target more than 96 units away, it traces to the opponent's feet and, if clear, sets `SHOOT_GROUND` and aims 38 units lower. A clear trace sets `CLEAR_SHOT`. The aim error minus a tenth of the current turn speed, times `mouse_accel` 10, plus or minus 5400, sets `pitchaccel` and `yawaccel`; for the launcher it leads the target by `track_yawspeed · rel_dist / 1000`. `PlayerPostThink_apply`'s turning block integrates these with `mouse_friction` and zeroes `.arrow` if the turn exceeds `stop_turn_speed` 540.

SelectWeapon runs on 40% of thinks (`random() < 0.4`): `path_state` lacks `DM6_DOOR`, `HURT_SELF` is clear, so `DesiredWeapon` (1429): `rl_pref` off; no lightning gun; the launcher has rockets and `RocketSafe` (1397) gives splash = 80 − 0.25 · 414.8 < 0, safe; `desired_weapon` = launcher. `CheckNewWeapon` sets `impulse` 7 only if the bot is not already holding it, and `PlayerPostThink_apply` passes it to id's `W_ChangeWeapon` as replaced by Field.

The fire think every `firing_reflex` = 0.1 s calls `SetFireButton` (1196): `attack_finished` has passed, no impulse is pending, the look object is an enemy, `CLEAR_SHOT` is set. For the launcher it traces 600 units forward; if that hits a wall it checks the splash around the endpoint (160 units) for the bot itself and the opponent. It compares the predicted yaw with lead (rocket speed 1000) against the plain yaw and keeps the smaller error. The tolerance is `risk = random()² · (22.5 + 1440 / rel_dist)` degrees, 25.97 · `random()²` at 414.8 units; `cheat_aim` is 0. If both pitch and yaw errors are within it, `button0_` is set, copied to `.button0` (line 2253), and `PlayerPostThink_apply` (`client.qc` 1148) calls `W_Attack`, which spawns the rocket at 1000 units/s with `RocketAlert` as its think, plays `sgun1.wav` through the wrapper, and sets `attack_finished` 0.8 s ahead.

Decisive branches reached: every skill field on the path at skill 100 (`look_anywhere` only in V2), the aim tolerance formula and its literals 1440 = 90 · 16 and 0.666667 (continuous weapons only), the 600-unit band in `DesiredWeapon` (not used here: the launcher wins first), `RocketSafe`'s 80 − 0.25 · distance, the lead with the projectile speed (derived from id's rocket speed).

*Correction, 19 December 2026 (Chapter 6 technical core):* the tolerance's distance term uses `rel_dist` = distance − 16, so at 414.8 units the ceiling is 22.5 + 1440/398.8 = 26.11 degrees, not 25.97, and the errors are measured to the opponent's `absmin + view_ofs`, 16 to 17 units off its origin (C85). If the 600-unit trace along the view meets the floor beside the opponent (about 415 units, fraction 0.69), the blast check widens the tolerance by 1/0.69 ≈ 1.45, to a ceiling of about 37.9 degrees. The lead in SetMouse is 18.3 degrees for an opponent crossing at 320 units/s; the fire test takes the smaller of the plain and led yaw errors and never leads pitch (C84). `.prediction_error` plays no part (C84). `RocketSafe` refuses rockets only when the splash estimate reaches `.total_damage`, so it is a guard against suicide (C80). A bot that catches its own splash loses its look at the opponent for at least one think (C86).

### Beat 9: the whole bot (Chapter 9)

No new trace. Chapter 9 points back to the beats above when it states the partition: beat 0 is map data plus computed route times; beats 3 and 4 are the tuned desire table; beats 1 and 8 are the skill dial; beats 6 and 7 are physics and perception rules derived from the engine. *Corrected by the Chapter 9 core (19 December 2026): the ledger does not support "perception derived from the engine". Beat 6 is a `JUMP_LEDGE` bit (map data) and then the emulated physics (derived constants and general logic); beat 7's hearing is a tuned 1000-unit radius over general logic, and perception as a whole is mostly general logic (13 of 25 rows) with 9 tuned constants and 2 derived. Chapter 9 §9.3 points back by chapter section, not by beat.*

## 5. Each chapter's slice

| Chapter | Slice | Beats | Main-line decisive branch reached | Only in a variant |
|---|---|---|---|---|
| 1 One server frame | from `AddBot` to the first aware think; one frame's order | 1 | think interval, per-frame products, `SetAttribs` | NetQuake `frametime`, death and respawn (V1, V8) |
| 2 Waypoint graph | dm6's load and the route's four links with their times | 0 | link data, `TravelTime`, relaxation | teleport 0.5 s (none on the route) |
| 3 Noticing an enemy | `BestEnemy` at the second think; hearing the opponent's shot at m57 | 2, 7 | route-time score, 1000-unit hearing | `Visible_infront`'s 120° test (V3), look cheat (V6) |
| 4 Choosing a goal | launcher first, then the opponent | 3, 4 | desire table, desire-over-time score, `goal_client` | `goal_client6` (V5), dm6 door task (V2) |
| 5 Following a route | m121 → m57 → m122 → m120 → m58 | 5, 7 | `DIFFICULT`, `LOOKAHEAD`, `WAIT_GROUND`, `HIGH_ENOUGH`, `DM6_DOOR` rejection, route-time terms | explosion avoidance (V4), dodging (beat 8 frames on flat ground), `NO_LOOK` (V2) |
| 6 Looking and firing | from hearing to the rocket leaving | 8 | aim tolerance, launcher choice, `RocketSafe`, mouse | `BestLook`, door shotgun case (V2), `cheat_aim` (V7) |
| 7 Moving like a player | the frames from m121 to landing at m57 | 6 | ground acceleration, friction, jump, `FL_THUD` | NetQuake `DoubleFriction` (V1), water |
| 8 Avoiding hazards | the `JUMP_LEDGE` jump | 6 | `JUMP_LEDGE` window | `CanJumpOver`, `AvoidEdge` at a real edge (V9), lava cheat (V6) |
| 9 Logic, data and constants | pointers only | all | | |

## 6. Variants

| Id | Variant | What changes | Use in |
|---|---|---|---|
| V1 | NetQuake build | `real_frametime = frametime`; `DoubleFriction` and `game_qwphysics`; the `.aiment` display shadow; `BestArrowForDirection` withholds back arrows until `teleport_time`; `game_qwaim` offsets. | 1, 7 |
| V2 | The dm6 door task | The goal is an item in zone 1 (G5 on m44 or G6 on m47). `Z1_task` carries `DM6_DOOR`, so `CheckTasks` (`botai.qc` 1059–1075) traces to the door and sets `DM6_DOOR` in `.path_state`; the bot looks at m41 with `NOTARGET_ENEMY`; `SelectWeapon` returns early; `SetFireButton` picks the shotgun first; SetMouse aims 38 units low; id's `door_killed` (as modified by Field) opens it; once `origin_x` ≤ −64 the `DM6_DOOR` links to m112 pass `EvalPath`. Also exercises `BestLook`/`EvalLook` with `NO_LOOK` links in zone 9. | 4, 5, 6 |
| V3 | Seeing instead of hearing | SetEnemy's `Visible_infront`: line of sight and `v_forward · direction > 0.5` (a 120° cone), or seen within the last 3 s. | 3 |
| V4 | Explosion alert | The opponent's rocket thinks `RocketAlert` every 0.5 s, projecting 600 · velocity ahead; `ExplodeAlert` sets `.arrow_time` on markers within 200 units in line of sight; `EvalPath` subtracts 2.5 from those links. | 5 |
| V5 | `deathmatch 4` | `goal_client6` (300 − enemy's `total_damage`); `UpdateWeapons` sets firepower 100 or 800 with quad; the launcher is removed from the map. | 4 |
| V6 | Server cheats | `lookcheat`: `Visible_360` and `Visible_infront` succeed through `NonTeleport`. `lava_cheat`: `AvoidEdge` zeroes the horizontal velocity. Both reported outside the five classes. | 3, 8 |
| V7 | Skill other than 100 | `SetAttribs` at skill 50: accuracy 33.75, `mouse_accel` 6, `look_anywhere` 0.5, `lookahead_time` 17.5, `prediction_error` 0.5, `firing_reflex` 1/6 s. Above 100, `cheat_aim` = (skill − 100) · 0.01. | 1, 6 |
| V8 | The opponent kills the bot | `PlayerDie` and id's death machinery, `PlayerDeathThink`, `respawn` → `PutClientInServer`; `.state = 0` again, so the next think repeats beat 1's reset. | 1 |
| V9 | A real edge | On a frame where `FallSpot` predicts a deeper fall ahead than here, `AvoidHazards` tries `CanJumpOver` without and with a jump, else `AvoidEdge` reverses the arrow and holds it 0.15 s. | 8 |

## 7. Names to reuse

- *the bot*: the Frogbot in the example (skill 100). *the opponent*: the human player. *the dm6 duel*: the scenario.
- Markers by number in code font: `m121`, `m57`, `m122`, `m120`, `m58`, the door marker `m41`, the pit marker `m112`. Write "marker m121" on first use in a chapter.
- *the route*: m121 → m57 → m122 → m120 → m58. *the jump*: beat 6. *the shot*: beat 8.
- Description bits by their `defs.qc` names in code font; the unnamed bits as *bits 1, 2 and 8*.

## 8. Open

- Identify dm6's entities (m1–m51): an entity list from `dm6.bsp`, if Jason can extract one from his own copy, would name the spawn points, the launcher's marker and the zone 1 items, and confirm E7's geometry. Until then chapters keep E4–E8 as stated assumptions.
- Finding 2 (marker point equals origin) is confirmed by Chapter 2 (C39) against the NetQuake link code.
- Which earlier editor wrote dm6's bits 1, 2 and 8 is unknown; only the 0.12c and 0.13 sources were read.
