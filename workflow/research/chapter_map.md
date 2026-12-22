# Chapter map

[Research guide](README.md) · [Boundary](boundary.md) · [Code inventory](code_inventory.md) · [Lineage](lineage.md) · [Brief](brief.json)

Task `map` (Map the code onto chapters), 19 December 2026. Inputs: [boundary.md](boundary.md), [code_inventory.md](code_inventory.md) and [code_inventory.json](code_inventory.json), [lineage.md](lineage.md), the stored 0.12c source (spot reads of `world.qc` `StartFrame`, `botai.qc` `FrameAI`, `UpdateGoal`, `ExplodeAlert`, `botimp.qc` `SetAttribs`, `marker.qc` `TravelTime`, `client.qc` `PlayerPostThink_apply` lines 1355–1366, `defs.qc` path-state constants, `botphys.qc` `thud_touch`). Nothing was compiled or run. The prompts for each chapter pass are generated from `brief.json` `chapters` and the report of this task.

## 1. Decisions

1. **Nine chapters, ordered by dependency within the frame.** Chapter 1 gives the whole frame and the bot's life cycle; Chapter 2 the load-time waypoint graph that every later decision reads; Chapters 3 to 6 the think stage in the order `FrameAI` runs it (enemy, goal, path and arrow, look, weapon and fire); Chapter 7 the emulated movement; Chapter 8 the hazard checks; Chapter 9 the whole-bot partition. Inside `FrameAI` the pre-physics pass (friction, `VelocityForArrow`, `AvoidHazards`) runs *before* the think, on the arrow the previous think chose. The book still explains choice before motion, because movement and hazards consume `.arrow`, `.button2` and `.v_angle`, and the reader needs to know what those mean. Chapter 1 shows the true order; Chapter 8 ends with the inputs the engine receives.
2. **Movement before hazards.** `AvoidHazards` predicts the bot's next position from the velocity `VelocityForArrow` has just set and calls `NewVelocityForArrow`, so the hazard chapter depends on the movement chapter.
3. **One canonical home per function** ([§4](#4-function-homes)). The two drivers that contain several behaviors, `FrameAI` and `PlayerPostThink_apply`, have one home each (Chapters 1 and 7) for lineage and file location, and each inline block is classified in the chapter of its behavior ([§3](#3-blocks-explained-outside-their-functions-home)).
4. **The partition is its own short chapter** (Chapter 9), because it answers the second and third parts of the book's question and must sum the chapters' classification sections. It owns no function.
5. **Server options sit outside the five classes.** Branches gated by a server setting (`game_look_cheat`, `game_lava_cheat`, the deathmatch mode, teamplay, rune and powerup options) are recorded as *server option* and counted separately. The partition is reported for default settings. Reversible: if the counts show options matter, Chapter 9 can report a second partition. *Measured by the Chapter 9 core (19 December 2026): 22 of 296 ledger rows are server options, so one partition is reported (C118).*
6. **Runes are cut.** `goal_rune` is Field's code, but the rune mode is an optional game mode built on Zoid's CTF runes; it gets one sentence in Chapter 4. Reversible by a recorded scope change.
7. **id's game machinery is labeled, not walked.** Weapons, damage, death, doors, buttons and triggers on the frame path get their lineage label and a contract sentence in the chapter where the bot reaches them; the chapter depth rule stops there.
8. **Appendices.** A, Release history (exists, weight 910). B, Waypoint file format (`appendix-b-waypoint-format.md`, weight 920). C, File and function index (`appendix-c-function-index.md`, weight 930), which carries the full lineage table proposed in [lineage.md §10](lineage.md#10-where-the-lineage-table-should-live-in-the-book). Each chapter labels the functions on its own path. The glossary (`97-glossary.md`) stays where the style guide puts it.
9. **Scheduling.** Appendix B is written after the running-example task and before the chapter cores, so Chapter 2 can link to it. Appendix C is generated after the whole walkthrough is reconciled, when homes are final.

## 2. Shared rules for every chapter task

- **Files.** Each chapter is `content/docs/NN-slug.md` with weight NN×10 and title `Chapter N: …` as in [§5](#5-chapter-sequence). Do not create another chapter's file or link to a page that does not exist yet.
- **Homes.** A function is explained in full only in its home chapter ([§4](#4-function-homes)). Elsewhere it gets a link and a contract sentence. If a core reading shows a better home, move it in this file and say so in the report.
- **Classification ledger.** Each technical core adds a section `## Chapter N` to [classification.md](classification.md): one row per decisive branch with function, file and line, the input read, its class (*map data*, *tuned constant*, *derived constant*, *skill setting*, *general logic*, or *server option* outside the count), the value and unit, and the recoverable rationale or "none recoverable". Chapter 9 sums these rows; code_check_09 counts powerup-only effects with server options at assumed defaults.
- **Lineage labels.** Take `lineage_QUAKEWORLD` (else `lineage_QUAKE`) from [code_inventory.json](code_inventory.json) and map it as [lineage.md §10](lineage.md#10-where-the-lineage-table-should-live-in-the-book): unchanged → *id's code*; modified → *id's code as modified by Field*; replaced and new → *Field's code*; third-party → *third-party code*. For a replaced function, confirm by reading whether any id text survives; the token figure is an upper estimate.
- **Builds.** Follow QUAKEWORLD; give the NetQuake branch one labeled sentence unless it changes the behavior.
- **0.13.** Today's bots descend from 0.13 through Frogbot Clan Arena and KTX and move by the engine's physics ([Appendix A §A.4](../../content/docs/appendix-a-release-history.md#sec-a-4)). Where a chapter's subject changed in 0.13, write one paragraph headed or opening *In 0.13*, using `workflow/code/0.13/` and [code_inventory.md §7](code_inventory.md#7-012c-against-013). Never a second walkthrough.
- **Cuts.** Anything in [§6](#6-cut-by-the-stopping-rule) gets at most the one sentence named there.

## 3. Blocks explained outside their function's home

| Function (home) | Block | Explained in |
|---|---|---|
| `FrameAI` (Ch. 1) | Pre-physics friction and `VelocityForArrow` call | Ch. 7 |
| `FrameAI` (Ch. 1) | Remove_Obstacles / Restore_Obstacles around `AvoidHazards` (lines 1673, 1780) | Ch. 8 |
| `FrameAI` (Ch. 1) | SetEnemy | Ch. 3 |
| `FrameAI` (Ch. 1) | SetGoalentity | Ch. 4 |
| `FrameAI` (Ch. 1) | Weapon update, `UPDATE_WEAPONS` and `DELAY_UPDATE_WEAPONS` (lines 1812–1819) | Ch. 4 |
| `FrameAI` (Ch. 1) | SetPath, SetArrows and dodging (lines 1970–1982) | Ch. 5 |
| `FrameAI` (Ch. 1) | SetMouse, SelectWeapon, fire think every `firing_reflex` | Ch. 6 |
| `EvalGoal` (Ch. 4) | Its route-time lookup, quoted as the example of a zone lookup | Ch. 2 (excerpt only); explained and classified in Ch. 4 |
| `FrameAI` (Ch. 1) | Pre-think emulation and gravity correction | Ch. 7 |
| `FrameAI` (Ch. 1) | Stuck-bot recovery in the pre-think pass (lines 2263–2281: `JUMPSPEED`, `unstick_time` against `numberofclients`, impulse 11) | Ch. 7 (classification); `ClientKill` stays in Ch. 1 |
| `FrameAI` (Ch. 1) | Think pass for human clients (`LocateMarker`, `BestEnemy` when `.enemy_time` runs out, lines 1823–1827, 2181–2191, 2202–2210) | Ch. 3 says what reads a human's `.enemy` |
| `T_Damage` (Ch. 6) | Turning the victim to its attacker and switching `.enemy` (`combat.qc` 144–158) | Ch. 3 (explained and classified); the rest of `T_Damage` in Ch. 6 |
| `FrameAI` (Ch. 1) | SetMouse's aim trace making a blocking enemy client the new enemy (lines 2071–2081) | Ch. 3 (classified, one paragraph); Ch. 6 explains SetMouse |
| `PlayerPostThink_apply` (Ch. 7) | Turning: `yawspeed`, `mouse_friction`, `stop_turn_speed` (lines 1355–1366) | Ch. 6 |
| `PlayerPostThink_apply` (Ch. 7) | Weapon fire through `W_Attack` | Ch. 6 |
| `armor_touch` (Ch. 4) | The `HURT_SELF` lines (`items.qc` 317–330) | Ch. 6 |

*Chapter 8 core (19 December 2026):* homes unchanged. The `FrameAI` obstacle blocks are explained in Chapter 8 as planned (C101). `InitParameters` (`botimp.qc` 124-134), which spawns `dropper` and `platform`, keeps its home; Chapter 8 names it once. The brief's 0.13 wording "RunAlongEdge and FallSpot are removed" was corrected: both are gone as functions, but `FallSpot` is replaced by `PredictSpot`, `FallSpotGround` and `FallSpotAir`, and the edge run survives inline (C112). `SHORT_HAZARD` and `HIGH_ENOUGH` are not read on Chapter 8's path.

*Chapter 7 core (19 December 2026):* homes unchanged. `CheckParameters` keeps its cut row (Chapter 1), but its movement lines (`botimp.qc` 436-444, 513-557: the floor of 10 on the bot's `sv_accelerate`, the `sv_friction` cap, `sv_maxspeed` 320-400, `sv_maxstrafespeed`, `sv_gravity` forced to 800) are classified in Chapter 7. `train_touch` (`plats.qc`) is named once in Chapter 7 for `FL_ONTRAIN`; it keeps no home. The engine's `MOVETYPE_STEP` move, `SV_FlyMove`, `SV_Impact`, `SV_CheckWaterTransition` and the `walkmove` builtin are named by contract from id's engine source (L23).

*Chapter 6 core (19 December 2026):* the `armor_touch` row was added, because its `HURT_SELF` lines start the self-damage shot that `SelectWeapon`, SetMouse and `SetFireButton` complete; the brief's "rocket-jump special case" was this shot and was reworded. `SetWeapon`, listed as cut, is on the weapon-change path (`W_ChangeWeapon` calls it) but only sets `.weapon` at default settings; it keeps its cut row and Chapter 6 names it once. `.prediction_error` is not read on Chapter 6's path (C84), so the brief's list of skill settings was corrected. `BestLook`'s test survives inline in 0.13 (C89); the 0.13 row below was updated.

*Chapter 5 core (19 December 2026):* `teleport_touch` was given a home in Chapter 5, because it writes a teleporter's `.arrow_time` (read by `EvalPath`) and re-locates bots heading for it; its path label E is ours (an engine touch). Of id's movers listed for Chapter 5, only the dm6 door chain (`door_killed`, `door_use`, `door_go_up`, `door_go_down`, `SUB_CalcMove`, `SUB_UseTargets`) is confirmed on a supported map (C76); `button_fire`, `button_killed`, `multi_trigger`, `multi_killed`, `multi_use`, `fd_secret_use`, `LaunchLaser` and `spikeshooter_use` keep their Chapter 5 home for lineage only and get one sentence there. The grenade and rocket launches are inside `W_Attack` (Chapter 6), not separate `W_Fire*` functions. `BestLook` and `EvalLook` stay in Chapter 6.

*Chapter 4 core (19 December 2026):* the weapon-update row was added (Chapter 1's Table 1.2 already sends it to Chapter 4), and `LocateDynamicItem`, the dropped backpack's think, was given a home here. The item touch functions (`health_touch`, `armor_touch`, `weapon_touch`, `ammo_touch`, `powerup_touch`, `BackpackTouch`) and the item spawn functions get their lineage labels in Chapter 4's Table 4.1 (Tables C.36 and C.37 since rewrite_04) and no home of their own, as decision 7 says for id's game machinery. The brief's "teammate discount" is a zeroing that fires only under `teamplay`, so it is recorded as a server option.

*Chapter 3 core (19 December 2026):* the `T_Damage` and SetMouse rows were added because both write `.enemy`, so the noticing chapter classifies them; their homes do not move. The chapter's brief said every sound can alert bots; the code shows hearing only turns a listener toward a source that is already its enemy, so the brief and the later Chapter 3 prompts were reworded.

*Chapter 1 core (19 December 2026):* the two rows above were added from the reading of `FrameAI`; the `CopyToBodyQue` row below was corrected, because the generator had taken the NetQuake definition's label although the QuakeWorld build has its own `CopyToBodyQue` on the frame path.

## 4. Function homes

Every function on a bot's frame path in either build (211 names; label F in [code_inventory.md §6](code_inventory.md#6-path-build-and-third-party-flags)) plus the load, connect and engine-callback functions the chapters need: 291 rows (284 from the map task; follow_0029_02 added `trigger_teleport`, `info_teleport_destination` and `GetSource`, review 004 F2; recounted by the integrate task, where this text had said 287). "Appendix C only" means messages and scoring that do not change behavior; "cut" means third-party or rune code named once. Generated from code_inventory.json by the map task; Appendix C regenerates it from the final homes.

| Home | File | Function | Path Q/QW | Lineage (QW build, else QUAKE) |
|---|---|---|---|---|
| Ch. 1 | `botai.qc` | `FrameAI` | F/F | Field's code |
| Ch. 1 | `botimp.qc` | `SetAttribs` | C/C | Field's code |
| Ch. 1 | `botimp.qc` | `AddBot` | C/C | Field's code |
| Ch. 1 | `client.qc` | `ResetItems` | F/F | Field's code |
| Ch. 1 | `client.qc` | `NewItems` | F/F | Field's code |
| Ch. 1 | `client.qc` | `respawn` | F/F | id's code as modified by Field |
| Ch. 1 | `client.qc` | `ClientKill` | F/F | id's code as modified by Field |
| Ch. 1 | `client.qc` | `SelectSpawnPoint` | F/F | id's code as modified by Field |
| Ch. 1 | `client.qc` | `PutClientInServer` | F/F | Field's code |
| Ch. 1 | `client.qc` | `PlayerDeathThink` | F/F | id's code as modified by Field |
| Ch. 1 | `client.qc` | `ClientConnect_apply` | C/C | Field's code |
| Ch. 1 | `lists.qc` | `AddToList` | F/F | Field's code |
| Ch. 1 | `lists.qc` | `Add_client` | C/C | Field's code |
| Ch. 1 | `lists.qc` | `EntityAt` | C/C | Field's code |
| Ch. 1 | `lists.qc` | `InitFrogbots` | L/L | Field's code |
| Ch. 1 | `player.qc` | `DeathBubbles` | F/F | id's code as modified by Field |
| Ch. 1 | `player.qc` | `DeathSound` | F/F | id's code as modified by Field |
| Ch. 1 | `player.qc` | `VelocityForDamage` | F/F | id's code as modified by Field |
| Ch. 1 | `player.qc` | `ThrowGib` | F/F | id's code as modified by Field |
| Ch. 1 | `player.qc` | `GibPlayer` | F/F | id's code as modified by Field |
| Ch. 1 | `player.qc` | `PlayerDie` | F/F | id's code as modified by Field |
| Ch. 1 | `player.qc` | `set_suicide_frame` | F/F | id's code as modified by Field |
| Ch. 1 | `player.qc` | `player_diea1` | F/F | id's code |
| Ch. 1 | `player.qc` | `player_dieb1` | F/F | id's code |
| Ch. 1 | `player.qc` | `player_diec1` | F/F | id's code |
| Ch. 1 | `player.qc` | `player_died1` | F/F | id's code |
| Ch. 1 | `player.qc` | `player_diee1` | F/F | id's code |
| Ch. 1 | `player.qc` | `player_die_ax1` | F/F | id's code |
| Ch. 1 | `world.qc` | `StartFrame` | F/F | Field's code |
| Ch. 1 | `world.qc` | `CopyToBodyQue` | F/F | id's code as modified by Field (QW version, `world.qc` 425); the NetQuake version (348) is Field's code |
| Ch. 2 | `client.qc` | `info_player_deathmatch` | L/L | Field's code |
| Ch. 2 | `items.qc` | `StartItem` | L/L | id's code as modified by Field |
| Ch. 2 | `items.qc` | `PlaceItem` | L/L | Field's code |
| Ch. 2 | `triggers.qc` | `trigger_teleport` | L/L | id's code as modified by Field |
| Ch. 2 | `triggers.qc` | `info_teleport_destination` | L/L | Field's code |
| Ch. 2 | `triggers.qc` | `GetSource` | E/E | Field's code |
| Ch. 2 | `map_dm4.qc` | `map_dm4` | L/L | Field's code |
| Ch. 2 | `map_dm6.qc` | `map_dm6` | L/L | Field's code |
| Ch. 2 | `map_ztndm3.qc` | `map_ztndm3` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `spawn_marker` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `N` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `LSQ` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `AddToQue_apply` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `AddToQue` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `ExistsPath` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `AssignVirtualGoal` | E/E | Field's code |
| Ch. 2 | `marker.qc` | `set_view_ofs_z` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `InvalidMap` | C/C | Field's code |
| Ch. 2 | `marker.qc` | `LoadMarkers` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `spawn_load` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `TravelTime` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Calc_G_time_1` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Calc_G_time_2_apply` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Calc_G_time_2` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G1` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G2` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G3` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G4` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G5` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G6` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G7` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G8` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G9` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G10` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G11` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G12` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G13` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G14` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G15` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G16` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G17` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G18` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G19` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G20` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G21` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G22` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G23` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `G24` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `S1_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S2_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S3_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S4_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S5_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S6_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S7_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S8_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S9_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S10_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S11_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S12_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S13_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S14_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S15_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S16_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S17_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S18_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S19_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S20_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S21_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S22_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S23_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S24_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S25_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S26_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S27_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S28_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S29_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S30_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S31_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `S32_time_` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Set_sub_arrival_time` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z1_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z1` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z2_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z2` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z3_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z3` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z4_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z4` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z5_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z5` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z6_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z6` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z7_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z7` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z8_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z8` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z9_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z9` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z10_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z10` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z11_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z11` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z12_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z12` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z13_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z13` | L/L | Field's code |
| Ch. 2 | `marker.qc` | `Z14_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z14` | X/X | Field's code |
| Ch. 2 | `marker.qc` | `Z15_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z15` | X/X | Field's code |
| Ch. 2 | `marker.qc` | `Z16_marker` | F/F | Field's code |
| Ch. 2 | `marker.qc` | `Z16` | X/X | Field's code |
| Ch. 3 | `botai.qc` | `check_sound` | F/F | Field's code |
| Ch. 3 | `botai.qc` | `sound` | F/F | Field's code |
| Ch. 3 | `botai.qc` | `BestEnemy` | F/F | Field's code |
| Ch. 3 | `botutil.qc` | `NonTeleport` | F/F | Field's code |
| Ch. 3 | `botutil.qc` | `Visible_360` | F/F | Field's code |
| Ch. 3 | `botutil.qc` | `Visible_infront` | F/F | Field's code |
| Ch. 4 | `botai.qc` | `EvalGoal` | F/F | Field's code |
| Ch. 4 | `botai.qc` | `EvalGoal2` | F/F | Field's code |
| Ch. 4 | `botai.qc` | `UpdateGoal` | F/F | Field's code |
| Ch. 4 | `botai.qc` | `UpdateGoalEntity` | E/E | Field's code |
| Ch. 4 | `botai.qc` | `UpdateTotalDamage` | F/F | Field's code |
| Ch. 4 | `botai.qc` | `UpdateWeapons` | F/F | Field's code |
| Ch. 4 | `client.qc` | `goal_client` | F/F | Field's code |
| Ch. 4 | `client.qc` | `goal_client6` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_NULL` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_health0` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_health2` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_armor1` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_armor2` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_armorInv` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_supershotgun1` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_supershotgun2` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_nailgun1` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_nailgun2` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_supernailgun1` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_supernailgun2` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_grenadelauncher1` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_grenadelauncher2` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_rocketlauncher1` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_rocketlauncher2` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_lightning1` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_lightning2` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_shells` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_spikes` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_rockets` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_cells` | F/F | Field's code |
| Ch. 4 | `items.qc` | `lose_artifact_invulnerability` | F/F | Field's code |
| Ch. 4 | `items.qc` | `lose_artifact_envirosuit` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_artifact_invisibility` | F/F | Field's code |
| Ch. 4 | `items.qc` | `lose_artifact_invisibility` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_artifact_super_damage` | F/F | Field's code |
| Ch. 4 | `items.qc` | `lose_artifact_super_damage` | F/F | Field's code |
| Ch. 4 | `items.qc` | `InitDynamicItem` | F/F | Field's code |
| Ch. 4 | `items.qc` | `goal_health_backpack` | F/F | Field's code |
| Ch. 4 | `items.qc` | `DropBackpack` | F/F | Field's code (replaces id's; id's toss and two-minute removal survive) |
| Ch. 4 | `items.qc` | `LocateDynamicItem` | E/E | Field's code |
| Ch. 5 | `botai.qc` | `EvalPath` | F/F | Field's code |
| Ch. 5 | `botai.qc` | `frogbot_marker_touch` | F/F | Field's code |
| Ch. 5 | `botai.qc` | `ExplodeAlert` | E/E | Field's code |
| Ch. 5 | `botai.qc` | `GrenadeAlert2` | E/E | Field's code |
| Ch. 5 | `botai.qc` | `GrenadeAlert1` | E/E | Field's code |
| Ch. 5 | `botai.qc` | `RocketAlert` | E/E | Field's code |
| Ch. 5 | `botutil.qc` | `BestArrowForDirection` | F/F | Field's code |
| Ch. 5 | `buttons.qc` | `button_fire` | F/F | id's code as modified by Field |
| Ch. 5 | `buttons.qc` | `button_killed` | F/F | id's code as modified by Field |
| Ch. 5 | `doors.qc` | `door_go_down` | F/F | id's code as modified by Field |
| Ch. 5 | `doors.qc` | `door_go_up` | F/F | id's code as modified by Field |
| Ch. 5 | `doors.qc` | `door_use` | F/F | id's code as modified by Field |
| Ch. 5 | `doors.qc` | `door_killed` | F/F | id's code as modified by Field |
| Ch. 5 | `doors.qc` | `fd_secret_use` | F/F | id's code as modified by Field |
| Ch. 5 | `marker.qc` | `check_marker` | E/E | Field's code |
| Ch. 5 | `marker.qc` | `marker_touch` | E/E | Field's code |
| Ch. 5 | `marker.qc` | `LocateMarker` | F/F | Field's code |
| Ch. 5 | `misc.qc` | `LaunchLaser` | F/F | id's code as modified by Field |
| Ch. 5 | `misc.qc` | `spikeshooter_use` | F/F | id's code as modified by Field |
| Ch. 5 | `subs.qc` | `SUB_CalcMove` | F/F | id's code as modified by Field |
| Ch. 5 | `subs.qc` | `SUB_UseTargets` | F/F | id's code as modified by Field |
| Ch. 5 | `triggers.qc` | `multi_trigger` | F/F | id's code as modified by Field |
| Ch. 5 | `triggers.qc` | `multi_killed` | F/F | id's code as modified by Field |
| Ch. 5 | `triggers.qc` | `multi_use` | F/F | id's code |
| Ch. 5 | `triggers.qc` | `spawn_tfog` | F/F | id's code as modified by Field |
| Ch. 5 | `triggers.qc` | `spawn_tdeath` | F/F | id's code as modified by Field |
| Ch. 5 | `triggers.qc` | `teleport_touch` | E/E | Field's code (replaces id's; keeps 45% of id's tokens) |
| Ch. 6 | `botai.qc` | `EvalLook` | F/F | Field's code |
| Ch. 6 | `botai.qc` | `BestLook` | F/F | Field's code |
| Ch. 6 | `botai.qc` | `SetFireButton` | F/F | Field's code |
| Ch. 6 | `botai.qc` | `RocketSafe` | F/F | Field's code |
| Ch. 6 | `botai.qc` | `DesiredWeapon` | F/F | Field's code |
| Ch. 6 | `botai.qc` | `CheckNewWeapon` | F/F | Field's code |
| Ch. 6 | `botai.qc` | `SelectWeapon` | F/F | Field's code |
| Ch. 6 | `combat.qc` | `CanDamage` | F/F | id's code as modified by Field |
| Ch. 6 | `combat.qc` | `TeamArmorDam` | F/F | Field's code |
| Ch. 6 | `combat.qc` | `T_Damage` | F/F | Field's code |
| Ch. 6 | `combat.qc` | `T_RadiusDamage` | F/F | Field's code |
| Ch. 6 | `mathutil.qc` | `FixedAngle` | F/- | Field's code |
| Ch. 6 | `player.qc` | `muzzleflash` | -/F | id's code |
| Ch. 6 | `player.qc` | `player_shot1` | F/F | id's code |
| Ch. 6 | `player.qc` | `player_axe1` | F/F | id's code |
| Ch. 6 | `player.qc` | `player_axeb1` | F/F | id's code |
| Ch. 6 | `player.qc` | `player_axec1` | F/F | id's code |
| Ch. 6 | `player.qc` | `player_axed1` | F/F | id's code |
| Ch. 6 | `player.qc` | `player_nail1` | F/F | id's code as modified by Field |
| Ch. 6 | `player.qc` | `player_light1` | F/F | id's code as modified by Field |
| Ch. 6 | `player.qc` | `player_rocket1` | F/F | id's code |
| Ch. 6 | `player.qc` | `PlayerPain` | F/F | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `crandom` | F/F | id's code |
| Ch. 6 | `weapons.qc` | `SpawnBlood` | F/- | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `FireBullets` | F/F | Field's code |
| Ch. 6 | `weapons.qc` | `W_FireShotgun` | F/F | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `LightningHit` | F/F | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `LightningDamage` | F/F | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `W_FireLightning` | F/F | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `launch_spike` | F/F | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `W_FireSpikes` | F/F | Field's code |
| Ch. 6 | `weapons.qc` | `W_SetCurrentAmmo` | F/F | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `W_BestWeapon` | F/F | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `W_Attack` | F/F | Field's code |
| Ch. 6 | `weapons.qc` | `W_ChangeWeapon` | F/F | Field's code |
| Ch. 6 | `weapons.qc` | `CycleWeaponCommand` | F/F | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `CycleWeaponReverseCommand` | F/F | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `SuperDamageSound` | F/F | id's code as modified by Field |
| Ch. 7 | `botphys.qc` | `obstruction` | F/F | Field's code |
| Ch. 7 | `botphys.qc` | `VelocityForArrow` | F/F | Field's code |
| Ch. 7 | `botphys.qc` | `DoubleFriction` | F/- | Field's code |
| Ch. 7 | `botphys.qc` | `DoFriction` | F/F | Field's code |
| Ch. 7 | `botphys.qc` | `thud_touch` | E/E | Field's code |
| Ch. 7 | `botphys.qc` | `FrogbotPostPhysics` | F/F | Field's code |
| Ch. 7 | `client.qc` | `PlayerPreThink_apply` | F/F | Field's code |
| Ch. 7 | `client.qc` | `PlayerPostThink_apply` | F/F | Field's code |
| Ch. 7 | `lists.qc` | `SetPlayerInfo` | -/F | Field's code |
| Ch. 7 | `player.qc` | `player_run_` | F/F | id's code as modified by Field |
| Ch. 7 | `player.qc` | `player_run` | F/F | Field's code |
| Ch. 8 | `botthink.qc` | `NewVelocityForArrow` | F/F | Field's code |
| Ch. 8 | `botthink.qc` | `AvoidHazards` | F/F | Field's code |
| Ch. 8 | `botthink.qc` | `AvoidEdge` | F/F | Field's code |
| Ch. 8 | `botthink.qc` | `RunAlongEdge` | F/F | Field's code |
| Ch. 8 | `botutil.qc` | `FallSpot` | F/F | Field's code |
| Ch. 8 | `botutil.qc` | `TestTopBlock` | F/F | Field's code |
| Ch. 8 | `botutil.qc` | `TestBottomBlock` | F/F | Field's code |
| Ch. 8 | `botutil.qc` | `CanJumpOver` | F/F | Field's code |
| Appendix C only | `client.qc` | `NextLevel` | F/F | Field's code |
| Appendix C only | `client.qc` | `ClientObituary` | F/F | id's code as modified by Field |
| Appendix C only | `defs.qc` | `stuffcmd` | F/F | Field's code |
| Appendix C only | `defs.qc` | `sprint` | F/F | Field's code |
| Appendix C only | `defs.qc` | `bprint` | F/F | Field's code |
| Appendix C only | `lists.qc` | `UpdateFrags` | F/F | Field's code |
| Appendix C only | `names.qc` | `print_block` | F/F | Field's code |
| Appendix C only | `names.qc` | `WriteName_apply` | F/F | Field's code |
| Appendix C only | `names.qc` | `WriteName` | F/F | Field's code |
| Appendix C only | `names.qc` | `sprint_netname` | F/F | Field's code |
| Appendix C only | `names.qc` | `bprint_netname` | F/F | Field's code |
| cut (one sentence) | `items.qc` | `goal_rune` | F/F | Field's code |
| cut (one sentence) | `items.qc` | `Do_DropRune` | F/F | third-party code |
| cut (one sentence) | `items.qc` | `DropRune` | F/F | third-party code |
| cut (one sentence) | `player.qc` | `player_chain1` | F/F | third-party code |
| cut (one sentence) | `weapons.qc` | `SetWeapon` | F/F | third-party code |
| cut (one sentence) | `weapons.qc` | `RegenerationSound` | F/F | third-party code |
| cut (one sentence) | `weapons.qc` | `HasteSound` | F/F | third-party code |

## 5. Chapter sequence

| # | File | Weight | Title | Question |
|---|---|---:|---|---|
| 1 | `01-one-server-frame.md` | 10 | One server frame for one bot | *What does the server run for a Frogbot on one frame, and in what order?* |
| 2 | `02-the-waypoint-graph.md` | 20 | The waypoint graph and its route times | *What does the bot know about a map before its first move, and which of that knowledge is typed in by hand?* |
| 3 | `03-noticing-an-enemy.md` | 30 | Noticing and choosing an enemy | *How does a Frogbot notice another player, and how does it pick whom to fight?* |
| 4 | `04-choosing-a-goal.md` | 40 | Choosing what to go for | *How does the bot decide which item or player to go for next?* |
| 5 | `05-following-a-route.md` | 50 | Following a route through the waypoints | *Once it has a goal, how does the bot choose its next waypoint and the direction key to press?* |
| 6 | `06-looking-and-firing.md` | 60 | Looking, aiming and firing | *Where does the bot look, which weapon does it hold, and when does it press fire?* |
| 7 | `07-moving-like-a-player.md` | 70 | Moving like a player | *How does Field's QuakeC turn a chosen direction key and jump button into the motion the engine would give a player?* |
| 8 | `08-avoiding-hazards.md` | 80 | Avoiding ledges, gaps and lava | *How does the bot avoid falling, and when does it decide to jump?* |
| 9 | `09-logic-data-and-constants.md` | 90 | Logic, data and constants across the whole bot | *How much of the Frogbot's skill is general logic rather than map data, tuned numbers and the skill setting, and how much of its code is Field's own?* |

The detailed focus of each chapter (owned functions, decisive branches, excerpts, diagrams, 0.13 contrast, evidence, example and the payoff for both reading paths) is in `brief.json` `chapters` and in each generated prompt.

## 6. Cut by the stopping rule

At most one sentence each, in the chapter named:

- KasCam (`kascam.qc`), the grappling hook (`hook.qc`, `player_chain1`), observer modes (`observ.qc`) and the CTF code (`teamplay.qc`, the rune functions `Do_DropRune`, `DropRune`, `SetWeapon`, `RegenerationSound`, `HasteSound`): Ch. 1, identifying sentence.
- Rune mode, including Field's `goal_rune`: Ch. 4.
- The `MANUAL` waypoint editor (`FrogbotManual`, `SaveMarkers` and the rest of `marker.qc` lines 1426–2786 under `MANUAL`): Appendix B, one sentence on what writes the format.
- Match mode (`match.qc`), impulse commands and console aliases (`ImpulseCommands`, `SetImpulses1/2`), parameter housekeeping (`CheckParameters`, `InitParameters`, `SetGame`), saved bots and `.bot` profiles (`LoadFrogbot`, `SaveFrogbot`, `SpawnBot`, `localsave`), bot removal: Ch. 1.
- Scoreboard and messages (`names.qc`, `SetColorName`, `UpdateFrags`, `ClientObituary`, `NextLevel`, builtin wrappers `sprint`, `bprint`, `stuffcmd`): Appendix C rows only, plus one sentence in Ch. 1.
- The `frogbot` command that hands a human to `FrameAI` (`BecomeBot`, `ToggleFrogbot`, NetQuake only): Ch. 1.
- QuakeWorld proxy messages (`SetPlayerInfo`) and NetQuake display shadows (`.aiment`) and cameras: Ch. 7.
- `plats.qc` (no frame-path function), body-queue assignment, intermission and level change: not mentioned unless a chapter's reading needs them.
- The frogfix1 bug fix (L12) and other third-party packages (L14): out of scope; Appendix A already names what it needs.

## 7. 0.13 contrasts planned

| Chapter | What changed in 0.13 (code_inventory.md §7–8) |
|---|---|
| 1 | `StartFrame` staged init; `FrameAI` split into `FrogbotPrePhysics1/2`, `ThinkTime`; `SetAttribs` skill 0–20 with `smartness = 10` |
| 2 | `LoadMap` replaces `LoadMarkers`; teleport 0 s; water speed; `Calc_G_time_3_path`–`Calc_G_time_14`; `route_lookup.qc` |
| 3 | `BestEnemy` 40% similar in `botenemy.qc`; `NonTeleport` removed |
| 4 | `UpdateGoal`, `EvalGoal` in `botgoals.qc`; `UpdateWeapons` in `botweap.qc` |
| 5 | `EvalPath`, `frogbot_marker_touch` in `botpath.qc`; `LOOKAHEAD`, `HIGH_ENOUGH` dropped; dodge with `NO_DODGE` in `botthink.qc`; `route_lookup.qc` next-marker tables read only at load (C75) |
| 6 | `BestLook` removed as a function, its `look_anywhere` test inline in `botpath.qc`; `SetFireButton` 45% similar in `botweap.qc`; `.mouse_vel`, `.mouse_accel` dropped; `.fast_aim` replaces `.cheat_aim` |
| 7 | Air turning gated by speed > 100 or `AIR_ACCELERATION` instead of `DIFFICULT`, capped at 270°/s under `AIR_ACCELERATION`, `frametime`; QW `double_botphysics` (1 in the stored source) halves the movement step; plus the KTX paragraph (engine physics) (C100) |
| 8 | `AvoidHazards` doubled in `bothazd.qc`; `FallSpot` replaced by `PredictSpot`, `FallSpotGround`, `FallSpotAir`; `RunAlongEdge` inline; `JUMP_LEDGE` implies `NO_DODGE` (C112) |
| 9 | What KTX keeps (waypoints) and drops (movement emulation) |

## 8. Open

- Resolved by the Chapter 7 core: `thud_touch` and the `FL_THUD`/`FL_ONGROUND` handshake were traced against id's engine source (C90, C91).
- The F labels over-include (for example door and trap functions reached through damage). Chapters 5 and 6 confirm which id movers and traps a bot reaches on dm4, dm6 and ztndm3 before naming them. Chapter 5 confirmed only the dm6 door chain (C76); the rest need the maps' entity lists.
- Resolved by the Chapter 2 core: item spawn functions are goal markers (`StartItem` queues, `PlaceItem` sets `FL_MARKER`; C47).
- ~~The server-option rule (decision 5) is new; if the ledger shows option-gated branches are numerous, Chapter 9 reports both partitions.~~ Closed by the Chapter 9 core: 22 of 296 rows, one partition.

## 9. Homes of the other functions the book names

Added by the appendix_index task, 22 December 2026, so that every function the book names has one row and one home in Appendix C. The 80 rows below are read by [function_index.py](../tools/function_index.py) together with [§4](#4-function-homes). They stay out of §4 because `partition.py` counts §4's rows for Tables 9.3 and 9.4, and none of these functions belongs to the walkthrough.

Rules: the home is the chapter that says most about the function; the item spawn and touch functions go to Chapter 4, which gives their labels; the rune, hook and scoreboard functions follow [§6](#6-cut-by-the-stopping-rule). The seven rows cut in §4 get the home of the sentence that covers them, and keep *cut* there. Chapter 9 owns no function (decision 4), so `remove`, which it packs with the other wrappers, joins them in Appendix C. A new function name in a chapter needs a row here or in §4; `python3 workflow/tools/function_index.py --check` reports a missing one.

| Home | File | Function | Path Q/QW | Lineage (QW build, else QUAKE) |
|---|---|---|---|---|
| Ch. 1 | `botimp.qc` | `InitParameters` | C/C | Field's code |
| Ch. 1 | `botimp.qc` | `SaveFrogbot` | C/C | Field's code |
| Ch. 1 | `botimp.qc` | `LoadFrogbot` | C/C | Field's code |
| Ch. 1 | `botimp.qc` | `CheckParameters` | C/C | Field's code |
| Ch. 1 | `botimp.qc` | `SpawnBot` | C/C | Field's code |
| Ch. 1 | `botimp.qc` | `AddRandomBot` | C/C | Field's code |
| Ch. 1 | `botimp.qc` | `AddBots` | H/H | Field's code |
| Ch. 1 | `botimp.qc` | `RemoveBot` | C/C | Field's code |
| Ch. 1 | `botimp.qc` | `AutoRemoveBot` | H/H | Field's code |
| Ch. 1 | `botimp.qc` | `RemoveAllBots` | H/H | Field's code |
| Ch. 1 | `botimp.qc` | `BecomeBot` | H/H | Field's code |
| Ch. 1 | `botimp.qc` | `ToggleFrogbot` | H/H | Field's code |
| Ch. 1 | `botimp.qc` | `SetImpulses1` | H/H | Field's code |
| Ch. 1 | `botimp.qc` | `SetImpulses2` | H/H | Field's code |
| Ch. 1 | `botimp.qc` | `ImpulseCommands` | H/H | Field's code |
| Ch. 1 | `client.qc` | `PlayerPreThink` | H/H | Field's code |
| Ch. 1 | `client.qc` | `PlayerPostThink` | H/H | Field's code |
| Ch. 1 | `client.qc` | `ClientConnect` | C/C | Field's code |
| Ch. 1 | `client.qc` | `ClientDisconnect` | C/C | Field's code |
| Ch. 1 | `items.qc` | `Do_DropRune` | F/F | third-party code |
| Ch. 1 | `items.qc` | `DropRune` | F/F | third-party code |
| Ch. 1 | `observ.qc` | `SpectatorConnect` | -/H | third-party code |
| Ch. 1 | `player.qc` | `player_chain1` | F/F | third-party code |
| Ch. 1 | `player.qc` | `PlayerDead` | E/E | id's code as modified by Field |
| Ch. 1 | `weapons.qc` | `RegenerationSound` | F/F | third-party code |
| Ch. 1 | `weapons.qc` | `HasteSound` | F/F | third-party code |
| Ch. 1 | `world.qc` | `worldspawn` | L/L | id's code as modified by Field |
| Appendix B | `buttons.qc` | `func_button` | L/L | id's code as modified by Field |
| Appendix B | `client.qc` | `trigger_changelevel` | L/L | id's code as modified by Field |
| Ch. 2 | `client.qc` | `LoadPlayer_apply` | H/H | Field's code |
| Appendix B | `doors.qc` | `func_door` | L/L | id's code as modified by Field |
| Appendix B | `doors.qc` | `func_door_secret` | L/L | id's code as modified by Field |
| Ch. 2 | `items.qc` | `SUB_regen` | E/E | id's code as modified by Field |
| Ch. 2 | `marker.qc` | `FrogbotManual` | -/- | Field's code (`MANUAL` only, by file) |
| Appendix B | `plats.qc` | `func_plat` | L/L | id's code as modified by Field |
| Appendix B | `plats.qc` | `func_train_find` | L/L | Field's code |
| Appendix B | `triggers.qc` | `trigger_multiple` | L/L | Field's code |
| Appendix B | `triggers.qc` | `trigger_hurt` | L/L | id's code as modified by Field |
| Appendix B | `triggers.qc` | `trigger_push` | L/L | id's code as modified by Field |
| Ch. 3 | `triggers.qc` | `play_teleport` | E/E | id's code as modified by Field |
| Ch. 4 | `client.qc` | `ForceGib` | C/C | Field's code |
| Ch. 4 | `items.qc` | `item_health` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `health_touch` | E/E | Field's code |
| Ch. 4 | `items.qc` | `item_megahealth_rot` | E/E | id's code as modified by Field |
| Ch. 4 | `items.qc` | `armor_touch` | E/E | Field's code |
| Ch. 4 | `items.qc` | `item_armor1` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `weapon_touch` | E/E | id's code as modified by Field |
| Ch. 4 | `items.qc` | `weapon_supershotgun` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `weapon_nailgun` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `weapon_supernailgun` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `weapon_rocketlauncher` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `ammo_touch` | E/E | id's code as modified by Field |
| Ch. 4 | `items.qc` | `item_shells` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `item_spikes` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `item_cells` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `item_weapon` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `powerup_touch` | E/E | Field's code |
| Ch. 4 | `items.qc` | `item_artifact_invulnerability` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `item_artifact_envirosuit` | L/L | id's code as modified by Field |
| Ch. 4 | `items.qc` | `BackpackTouch` | E/E | id's code as modified by Field |
| Ch. 4 | `items.qc` | `goal_rune` | F/F | Field's code |
| Ch. 4 | `match.qc` | `MatchStartItem` | L/L | Field's code |
| Ch. 5 | `items.qc` | `RuneTouch` | E/E | third-party code |
| Ch. 5 | `plats.qc` | `plat_center_touch` | E/E | id's code as modified by Field |
| Ch. 5 | `weapons.qc` | `Missile_Remove` | E/E | Field's code |
| Ch. 5 | `weapons.qc` | `GrenadeExplode` | E/E | id's code as modified by Field |
| Ch. 5 | `weapons.qc` | `GrenadeTouch` | E/E | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `W_FireAxe` | E/E | id's code as modified by Field |
| Ch. 6 | `weapons.qc` | `SetWeapon` | F/F | third-party code |
| Ch. 7 | `plats.qc` | `train_touch` | E/E | Field's code |
| Ch. 7 | `plats.qc` | `func_train` | L/L | id's code as modified by Field |
| Appendix B | `marker.qc` | `SaveMarkers` | -/- | Field's code (`MANUAL` only, by file) |
| Appendix B | `triggers.qc` | `trigger_once` | L/L | id's code as modified by Field |
| Appendix B | `triggers.qc` | `trigger_secret` | L/L | Field's code |
| Appendix B | `triggers.qc` | `trigger_counter` | L/L | Field's code |
| Appendix B | `triggers.qc` | `trigger_setskill` | L/L | id's code as modified by Field |
| Appendix B | `triggers.qc` | `trigger_onlyregistered` | L/L | id's code as modified by Field |
| Appendix C | `defs.qc` | `remove` | E/E | Field's code |
| Appendix C | `defs.qc` | `bprint_ftos` | C/C | Field's code |
| Appendix C | `lists.qc` | `SetColorName` | C/C | Field's code |

Stages the path label gets wrong, by the chapters' own tables or a reading of the caller:

| Correction | File | Function | Path Q/QW | Reason |
|---|---|---|---|---|
| Stage: connect | `lists.qc` | `AddToList` | F/F | Its F label comes only from a dropped rune (`Do_DropRune`); Table 1.2 gives *connect*. |
| Stage: load | `botimp.qc` | `InitParameters` | C/C | It runs once, before the map's entities spawn (§1.9). |
| Stage: load | `triggers.qc` | `GetSource` | E/E | Table C.32 gives *at map load*; it is a think 0.1 s after the destination spawns. |
| Stage: callback | `match.qc` | `MatchStartItem` | L/L | `PlaceItem` installs it as a think at load; it runs at a match start (`match.qc`). |
