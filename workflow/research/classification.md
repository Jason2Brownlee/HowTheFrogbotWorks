# Classification ledger

[Chapter map](chapter_map.md) · [Boundary](boundary.md#2-competing-answers-and-how-a-reader-can-tell-them-apart) · [Brief](brief.json)

One section per chapter, added by that chapter's technical core and corrected by its code check. Chapter 9 sums the rows; it does not reclassify. The classes are defined in [boundary.md §2](boundary.md#2-competing-answers-and-how-a-reader-can-tell-them-apart): *map data*, *tuned constant*, *derived constant*, *skill setting*, *general logic*. A branch gated by a server setting is recorded as *server option* and counted separately ([chapter_map.md §1](chapter_map.md#1-decisions), decision 5).

Row format, one row per decisive input:

| Function | File:line | Branch or formula | Input | Class | Value and unit | Rationale |
|---|---|---|---|---|---|---|

## Chapter 1

Recorded by the Chapter 1 technical core (19 December 2026) from the stored 0.12c source, QuakeWorld build. Chapter text: [Chapter 1, §1.8 and Table 1.3](../../content/docs/01-one-server-frame.md#sec-1-8). Claims C31-C36.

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
| `LoadMarkers` | `marker.qc`:336-352 | `mapname` is dm6, dm4 or ztndm3, else `invalid_map` | map name | map data | 3 maps | waypoint files exist only for these (C07) |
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

**Counts (excluding server options):** map data 1, tuned constant 8 (marker period, mouse friction, `InitFrogbots` delay, think interval, dead-bot jump, touch-marker timeout, id's spawn radius, cheat threshold), derived constant 4 (accelerate product, friction product, stop speed, water gravity), skill setting 10, general logic 4 (frame length, `postphysics` gate, add-bot gates, first-think reset). Server options 2. The stuck-bot recovery (`FrameAI` 2273-2280) and ground flags are left to Chapter 7, which owns the pre-think emulation.


**Map data counts.** The per-map counts of markers, links, descriptions by bit, zones, goals, `.T` and `.view_ofs_z` that map-data rows cite are in [waypoints.md §2](waypoints.md#2-counts-script-output), reproducible with `workflow/tools/waypoints.py`; the format is in [Appendix B](../../content/docs/appendix-b-waypoint-format.md). They are counts, not new rows: each chapter still records its own decisive inputs here.
