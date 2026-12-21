# Review 008 — Chapter 5 checked against the code

[Chapter 5](../../../content/docs/05-following-a-route.md) · [Claims](../claims.md) · [Classification](../classification.md#chapter-5) · [Lineage](../lineage.md) · [Example](../example.md)

Task `code_check_05`, 21 December 2026. This is the chapter's only code check (plan entry `"recheck": false`). Reviewer stance: a skeptical QuakeC programmer with the stored 0.12c source open (`workflow/code/0.12c/src`), the stored 0.13 source for §5.14, `code_inventory.json` (`lineage_QUAKE`, `lineage_QUAKEWORLD`, `in_013`, callers) for labels, `waypoints.py` for the per-map counts, and the running example's assumptions in [example.md](../example.md).

**Verdict: `repair`.** The chapter's main answer stands: at each new touch marker `frogbot_marker_touch` scores staying and the at most six hand-drawn links with `EvalPath`, a route-time bonus of *L* − total for a link that improves position, a penalty for one way off track, direction and noise of up to 3 points, a 2.5-point danger penalty from explosion alerts and a predicted rocket; the winning link's hand-typed description becomes `.path_state`; and SetArrows turns the direction to the linked marker, after a skill-and-firepower dodge, into the nearest of eight view-relative arrows. All 16 excerpts (18 segments) match the source, every line range in Tables 5.1, 5.4 and 5.5 is right, every lineage label agrees with `code_inventory.json`, Table 5.3 recounts exactly, and Table 5.5 recounts as the ledger says (8, 15, 4, 2, 15; no server option). Defects: §5.4 reads the goal-item and backpack branches as cases of staying, but they are the normal arrival at the linked marker (F1); a dangerous link scores down to −3.5, not −2.5, and can beat a safe link that has no route term (F2); the `LOOKAHEAD` paragraph moves the predicted-rocket test with the alert test, and its inferred purpose ("a ledge top or a landing") fits 2 of the 28 links, while 26 lead to the marker in front of a single-link map entity, Chapter 2's teleporter pattern (F3); the callers of `marker_touch` and `check_marker` are incomplete, and §5.10 says the touch functions of triggers and traps call `check_marker`, which they do not (F4); the dodge can turn the bot up to nearly 90 degrees, not 45 (F5); four statements in the 0.13 paragraph are loose (F6); "a recent explosion" and "a real explosion" name the wrong window (F7); plus small fixes (F8) and two special cases the chapter omits (F9). One repair task, Correction G (§9), carries exact replacement text. No manuscript text changed here.

## 1. Intended answer, reconstructed from the page

A bot keeps no plan. When a think finds a new touch marker, `frogbot_marker_touch` either returns early (waiting to land on a `WAIT_GROUND` link, walking into a present goal item, switching to a backpack, or passing an intermediate marker) or scores up to seven candidates. Each score is the cosine between the bot's velocity and the candidate's direction plus `random()`, then either −2.5 if the candidate is under an explosion alert or near a predicted rocket's landing point, or a route-time term from Chapter 2's tables: *L* − total for an improving link, − total for a link more than 1.25 s off the current route time, nothing if the bot would be early. The best candidate's description becomes `.path_state`, which can make the bot look at its next marker, ignore enemies, jump a ledge or shoot the dm6 door. Each think SetArrows aims at the linked marker, adds a dodge when a player faces the bot, and picks the nearest of eight arrows; after 5 s (0.3 s when staying) it relocates with `LocateMarker`.

What a reader could wrongly infer from the current page:

- that the goal-item and backpack early returns happen only after the bot chose to stay, so arriving at an item it was heading for always rescans the links (F1);
- that a dangerous link never beats a safe one (F2);
- that `LOOKAHEAD` is a ledge and landing marker, and that a predicted rocket is tested one marker ahead on such a link (F3);
- that only placed waypoints and spawn spots use `marker_touch`, so the dm6 door is not located by touch, and that triggers and traps report touches (F4);
- that a dodge never turns the bot more than 45 degrees off its link (F5);
- that 0.13 never switches `path_normal` off and that its runaway bot simply drops its goal (F6);
- that the danger window covers the aftermath of a blast (F7).

## 2. Excerpts

`workflow/tools/check_excerpts.py content/docs/05-following-a-route.md`: 16 blocks, 18 segments match, 0 fail, 0 unlabeled. Each block was also placed at its source lines and confirmed to sit inside the function its caption names.

| Excerpt | Source lines | Result |
|---|---|---|
| `FrameAI`, SetPath block | `botai.qc` 1913-1918 | exact |
| `check_marker` | `marker.qc` 44-60 | exact |
| `LocateMarker` | `marker.qc` 82-110 | exact |
| `frogbot_marker_touch`, opening | `botai.qc` 901-942 | exact |
| `frogbot_marker_touch`, set-up and first two candidates | `botai.qc` 976-1004 | exact |
| `EvalPath`, tests | `botai.qc` 812-843 | exact |
| `EvalPath`, direction, noise and danger | `botai.qc` 845-869 | exact |
| `EvalPath`, route time and choice | `botai.qc` 870-893 | exact |
| `ExplodeAlert` | `botai.qc` 1600-1629 | exact |
| `GrenadeAlert2`, `GrenadeAlert1`, `RocketAlert` | `botai.qc` 1631-1654 | exact |
| `frogbot_marker_touch`, rocket prediction | `botai.qc` 950-973 | exact |
| `frogbot_marker_touch`, result | `botai.qc` 1046-1053 | exact |
| `frogbot_marker_touch`, CheckTasks and look target | `botai.qc` 1059-1099 | exact |
| SetArrows, hazard and link branches | `botai.qc` 1924-1958 | exact |
| SetArrows, dodge, key and lost way | `botai.qc` 1959-1997 | exact |
| `BestArrowForDirection`, selection | `botutil.qc` 8-74, two omissions marked | exact |

## 3. Call graph and callers

Every function, caller and field writer was found by `grep -n` over the 32 `.qc` files and compared with `code_inventory.json`.

Confirmed: SetPath is the only caller of `frogbot_marker_touch` (1917-1918); `frogbot_marker_touch` the only caller of `EvalPath` (seven sites, 994-1043); `BestArrowForDirection` from SetArrows (1987) and `AvoidHazards`, `AvoidEdge`, `RunAlongEdge` (`botthink.qc` 90, 226, 272); `ExplodeAlert` only from the three alerts; `GrenadeAlert1` and `RocketAlert` as thinks set by `W_Attack` (`weapons.qc` 1121, 1181); `ExistsPath` only from `frogbot_marker_touch`; the door chain `door_killed` → `door_use` → `door_go_up` (`SUB_CalcMove`, `SUB_UseTargets`), `door_go_down` restoring `.takedamage` (`doors.qc` 66-180); `teleport_touch` 322-391 with `spawn_tfog`, `spawn_tdeath`, the 0.5 s mark and the relocation loop.

Incomplete (F4):

- `marker_touch` is also the touch of every `func_door` with health or a target name (`doors.qc` 440-448), which includes the dm6 door m41, and of every targeted `info_teleport_destination` (`GetSource`, `triggers.qc` 396-415). Table 5.1 and §5.3 name only placed waypoints and spawn spots.
- `check_marker` is also called by `plat_center_touch` and `train_touch` (`plats.qc` 78, 232). Table 5.1 and §5.3 name items, buttons, secret doors and teleporters. (`code_inventory.json` lists the caller set without `train_touch` and `teleport_touch`; the grep is the authority.)
- §5.10: of the id movers it names, only `button_touch` and `secret_touch` call `check_marker` (`buttons.qc` 59, `doors.qc` 594). `multi_touch`, the trigger functions and the traps have no touch that does.
- `LocateMarker`'s `items.qc` callers are `LocateDynamicItem`, `InitDynamicItem`, `BackpackTouch` and `RuneTouch` (rune mode, a server option); Table 5.1 says "the backpack functions". `MarkerDisplay` (`marker.qc` 1661) is `MANUAL` only.
- The nearest-waypoint block runs only while `.takedamage` is set (1821).

## 4. Behavioral claims

Checked against the code path, with the finding where one applies.

- **SetPath and the think rate.** `frogbot_nextthink` advances 0.19-0.21 s (1806-1810); SetPath runs when `.old_linked_marker != touch_marker_`. Confirmed.
- **The early returns (§5.4).** Line 910 tests `linked_marker_ == touch_marker_`, which is true both when the bot arrives at the marker it was heading for and when it chose to stay. The goal-item and backpack returns (912-927) therefore apply at a normal arrival. The chapter's "If the bot chose to stay at this marker" is wrong (F1). The goal-item return leaves `.old_linked_marker` unchanged, so it repeats every think until the item is taken.
- **The candidates.** Stay only with a goal (976-996); then P0-P5 (998-1044). The excerpt shows stay and P0, so five links remain, not four (F8a).
- **`goal_late_time`.** For a player goal `UpdateGoal` sets `.saved_respawn_time = 0` (332), so `.goal_respawn_time` is the time of the choice and `goal_late_time` is negative; §5.11 is right. For a present item the wait can be positive at low skill, up to route time × prediction error (C135), so "not in the future, so negative" is loose (F8b).
- **Scores.** `same_dir` ∈ [−1, 1] (0 at rest), `random()` ∈ [0, 1). A dangerous candidate scores [−3.5, −0.5), not [−2.5, −0.5) (F2). A safe candidate with no route term (early, neither, or staying) scores [−1, 2) and overlaps the dangerous range between −1 and −0.5; a way-off link scores −total + [−1, 2), always below a dangerous one when total > 5.5 s. The chapter's "takes it only when every alternative is also dangerous, early, or way off track" lists "early" as a case where the dangerous link wins, which it seldom does, and omits "neither" and staying (F2).
- **`LOOKAHEAD`.** `marker_pos` and `test_marker` are set before the swap (820-822), so the walk target, the direction term and the predicted-rocket test (857-859, which use `marker_pos`) stay with the target; only the `.arrow_time` test (848) and the route time (874-876) use the target's `.P0`. "Only the danger test and the route time move one marker ahead" is half right (F3a).
- **What `LOOKAHEAD` marks.** Counted from the map files: of 28 `LOOKAHEAD` links, 26 lead to a marker whose `.P0` is a map entity with exactly one link (dm4 m1, m3, m9; dm6 m2, m4, m22, m42; ztndm3 m4, m5), the pattern §2.7 and C122 read as a teleporter trigger; in 25 of the 26 that `.P0` link carries `DIFFICULT`. Only dm6's m41 → m121 and m121 → m57 lead toward a ledge. Through `.arrow_time`, the swap makes the teleporter's own danger marks count one link early: `ExplodeAlert` marks a teleporter whose destination is under a blast (1614-1623), and `teleport_touch` marks a used teleporter for 0.5 s (349-350). The chapter's inference ("a ledge top or a landing") rests on the one example (F3b). Recorded as C136 (inferred; the entity lists would confirm the teleporters).
- **Explosion alerts.** Timings, radius, rocket trace and removal confirmed (`weapons.qc` 1117-1122, 1181-1183; `combat.qc` 251 with `t_radius_damage` 120 at `weapons.qc` 383 and 588). `GrenadeTouch` explodes a grenade at once on any `DAMAGE_AIM` entity (612-619), so a grenade that hits a player in its first second never alerts, and an alert outlives an early blast (F8d). The window always ends at or before the explosion; the opening's "real explosion" and the practical section's "recent explosion" misname it (F7).
- **Rocket prediction.** Confirmed as written (952-973).
- **CheckTasks.** `.Z1_task` is the OR of descriptions along the zone-1 route (`marker.qc` 649); confirmed. The trace starts at origin + 16 along the direction from the origin to the door point less 40, so it passes 24 units below the point, not 40 (F8e). `.takedamage` is restored by `door_go_down` as soon as the door starts to close (`doors.qc` 70-74), so "shut" in §5.7 and §5.10 means "shut or closing" (F8f).
- **Look target.** Confirmed (1078-1096; C29). Special case not stated (F9b): a file `DM6_DOOR` link taken while the goal is not in zone 1 keeps the bit, because CheckTasks runs only for a zone-1 goal, so the bot looks at the open door with `NOTARGET_ENEMY` until SetMouse, later in the same think, removes both (2032-2044); the door stays the look target until something replaces it. All five `DM6_DOOR` links lead into zone 1, so this needs a choice made by noise or with no route term.
- **No candidate (F9a).** `new_path_state` is a global that nothing resets (grep: written only at 891, read at 1047). If no candidate scores, `linked_marker_` keeps the value copied at the think's start and `.path_state` takes the last description any bot chose. This needs no goal (so no stay candidate) and a marker without links or with every link refused. Each map has one entity marker without links (dm4 m50, dm6 m50, ztndm3 m2). Recorded as C137.
- **Touch marker `world` (open item from reviews 006 and 007).** After the spawn fallback, `goal_refresh_time` is 0 at the first aware think (2207), so `UpdateGoal` (1910-1911) runs before SetPath and calls the world's null `.desire` (C133). If an interpreter carried on, SetPath would add no new error: `world` has no links and the stay candidate is skipped by `if (from_marker)` (990), so the step falls into F9a's no-candidate case, and `.old_linked_marker` becomes `world`, which blocks further steps until a real touch. Recorded as C138 (derivation; the QuakeWorld interpreter is unread).
- **SetArrows.** Branches confirmed (1924-1997). The give-up time: the first edge think adds `DIFFICULT`, later ones abandon with p = 0.5, so the bot abandons at the third such think on average, 0.4 s after the first, or at the second if the link already has `DIFFICULT`; "after three thinks on average, about 0.6 seconds" overstates (F8g).
- **Dodge.** Conditions, sign and scale confirmed (1959-1982; `botimp.qc` 56; `.firepower` from `UpdateWeapons` 669-793, 10 for a player with 25 shells and the shotgun). A push of length up to 1 along ±`v_right` added to the unit `dir_move` turns it by up to half the angle between them: 45° when the link lies straight ahead of the view, up to nearly 90° when it lies to one side, and a full push against the link's side cancels the direction, so no key is pressed (F5).
- **`BestArrowForDirection`.** Diagonal 0.875 = 0.6585046 / 0.7525767 (41.19°), boundaries 20.6, 65.6, 114.4, 159.4, worst error 24.4°: confirmed. Left is `0 − test_right`, not tested "in the same way" as forward-right and right (F8h).
- **Description bits (Table 5.3).** `waypoints.py` reproduces every count (dm4 26 described links, dm6 168 with 88 only unnamed, ztndm3 10). `SHORT_HAZARD` is read only by the `MANUAL` editor (`marker.qc` 1477, 2578-2581). Bits 1, 2 and 8 are tested nowhere. `JUMP_LEDGE` acts in `AvoidHazards` (`botthink.qc` 40-61) only on the ground, with the next marker more than 18 units up and in reach. Confirmed.
- **Example (§5.11).** m121's links and descriptions, m57 → m122 = 8192, m122 → m120 and m120 → m58 undescribed, link times and *C* = 1.6866 s: confirmed against `map_dm6.qc` and Table 2.7. m23 is in m121's own zone 9 (`Z9(m23)`, `G11(m23)`), so "It leads into zone 9" is wrong (F8i).
- **Route-time readings.** The chapter never qualifies "route time" by C122: a lookup within one zone reads 1000 when the zone's own links do not lead to the target, and a candidate scored from such a marker is then way off track. One clause in §5.5 and "as the tables give it" in the practical section keep Chapter 5 consistent with Chapter 2, as the Chapter 2 open item asked (F8c, F8k).
- **"skill enters only as the horizon and the size of the dodge."** Skill also enters through Chapter 4's prediction error, which shifts `.goal_respawn_time` for an item that is still respawning and so the moment a dawdling bot hurries (C135, `botai.qc` 217, 536). One clause (F8j).

## 5. Lineage

Every label in Table 5.1 agrees with `code_inventory.json` for both builds: Field's code for the 11 Field rows (`teleport_touch` replaced, 0.46/0.45, written as 45%); id's code as modified by Field for the door chain (`door_use` 0.235 against `door_use`, 0.75 against `door_fire`; written as 24% as in lineage.md §2), `SUB_CalcMove`, `SUB_UseTargets`, `spawn_tfog`, `spawn_tdeath`, and in §5.10 `button_fire`, `button_killed`, `multi_trigger`, `multi_killed`, `fd_secret_use`, `LaunchLaser`, `spikeshooter_use`; id's code for `multi_use` (unchanged). Nothing from 0.13 or id's base is presented as 0.12c or as Field's: the grenade fuse, the rocket speed and lifetime are called id's; the NetQuake back-arrow rule is labelled as the build variant.

## 6. Classification

Table 5.5 and classification.md agree row for row, and `partition.py` gives Chapter 5: map data 8, tuned 15, derived 4, skill 2, general logic 15 (1 over map data), 44 counted, 52% hand-chosen, 0 server options. Each decisive input named in the brief has the brief's class: the link-description bits are map data; the route-time comparison general logic over map data; the dm6 door test map data (C10); the danger window general logic; the dodge a skill setting with a tuned 0.01; the `obstruction_normal` side-step general logic. `NO_LOOK` and `JUMP_LEDGE` are classified in Chapters 6 and 8, where they act. The 18 of `HIGH_ENOUGH` is a derived constant on an inferred link to the engine's `STEPSIZE`, as in Chapter 8; the limit is recorded. No row changes; Correction G only rewords the `LOOKAHEAD` row's rationale (F3).

## 7. Stopping rule

Nothing outside the rule was added. The `MANUAL` editor gets one sentence (§5.13). Runes appear only in F4's caller list, as a server option. The NetQuake back-arrow rule is one labelled paragraph, and 0.13 one labelled section.

## 8. Findings

Priority 1 is a false or unsupported statement; 2 an omission that leads a reader to a wrong conclusion; 3 a copy or record fix.

**F1 (priority 1). The goal-item and backpack returns are arrivals, not stays.** §5.4. Repair G1. Acceptance: both bullets say the touched marker is the one the bot was heading for or chose to stay at.

**F2 (priority 1). The danger range and its consequence.** §5.5 "Danger is strong". Repair G2. Acceptance: the range is −3.5 to −0.5 and the paragraph names the overlap with safe candidates that have no route term.

**F3 (priority 1). `LOOKAHEAD`: which tests move, and what the bit marks.** §5.5. Repair G3a, G3b; records C67 and C136. Acceptance: the predicted-rocket test stays with the target; the inference cites the 26-of-28 pattern and is labelled as inference.

**F4 (priority 2). Missing callers, and a false sentence about triggers and traps.** Table 5.1, §5.3, §5.10. Repair G4a-G4e.

**F5 (priority 2). The dodge's angle.** §5.8. Repair G5.

**F6 (priority 2). The 0.13 paragraph.** `path_normal` is switched off by load-time code (`route_calc.qc` 1289, 1389, 1605, 1898, outside comments); the runaway bot routes to a waypoint chosen from `.RA0`-`.RA7` (`botpath.qc` 206-283); the beQuiet penalty needs `pickup()` to succeed (59-63); `NO_DODGE` is also set when a gap jump is taken (`bothazd.qc` 427, 436); 0.13's dodge no longer scales with firepower (`botthink.qc` 169-203). Repair G6; record C75.

**F7 (priority 2). The danger window ends at the explosion.** Opening and practical section. Repair G7.

**F8 (priority 3). Small fixes.** G8a-G8l: five links remain, not four; `goal_late_time` for a present item; C122's 1000 reading; a grenade that hits a player; the door trace's offset; "shut" means shut or closing; the give-up time; how left is tested; m23's zone; skill and dawdling; Table 5.2's `.touch_marker` and `.path_state` writers; "as the tables give it".

**F9 (priority 3). Two special cases.** G9a (no candidate scores; C137, with the world-marker case C138), G9b (a `DM6_DOOR` link taken for a goal outside zone 1).

Not defects: the think interval; the 160 × 56 trigger box (`info_player_deathmatch`, `client.qc` 712-714, and §2.3); the 62%, 92% and 98% of §5.7; the 28.83 of §5.11 (30 − 1.1676); every Table 5.4 line number; the dodge sign inference, which is labelled; the 24% for `door_use`, which follows lineage.md's rounding of 0.235.

## 9. Correction G (the one repair task)

Apply to `content/docs/05-following-a-route.md` in this order, then to the records. Reread each anchor against the stored source before editing, and change a replacement if the reread shows it wrong. Each REPLACE quotes the exact current text.

**G7a (F7; opening paragraph).** REPLACE

```text
A link near a predicted or real explosion loses its bonus.
```

with

```text
A link near a grenade or rocket about to explode, or near where the enemy's next rocket is predicted to land, loses its bonus.
```

**G4a (F4; Table 5.1, nearest-waypoint row).** REPLACE

```text
| `FrameAI`, the nearest-waypoint block | `botai.qc` 1821–1827 | every think of a listed player, bot or human | think pass | Field's code |
```

with

```text
| `FrameAI`, the nearest-waypoint block | `botai.qc` 1821–1827 | every think of a listed player, bot or human, while it can take damage | think pass | Field's code |
```

**G4b (F4; Table 5.1, three rows).** REPLACE

```text
| `LocateMarker` | `marker.qc` 82–110 | `FrameAI` 1825 and 1994; `teleport_touch`; the backpack functions in `items.qc` | think pass; at a touch | Field's code |
| `marker_touch` | `marker.qc` 68–73 | the engine, when a player's box overlaps a placed waypoint or a spawn spot | engine physics, on frames with `marker_time` | Field's code |
| `check_marker` | `marker.qc` 44–60 | `marker_touch`; the touch functions of items, buttons, secret doors and teleporters | engine physics, on frames with `marker_time` | Field's code |
```

with

```text
| `LocateMarker` | `marker.qc` 82–110 | `FrameAI` 1825 and 1994; `teleport_touch`; the dropped-item functions in `items.qc` (`InitDynamicItem`, `LocateDynamicItem`, `BackpackTouch`; `RuneTouch` in the rune mode) | think pass; at a touch | Field's code |
| `marker_touch` | `marker.qc` 68–73 | the engine, when a player's box overlaps a placed waypoint, a spawn spot or a teleport destination, or touches a door with health or a name, such as the dm6 door (`doors.qc` 440–448) | engine physics, on frames with `marker_time` | Field's code |
| `check_marker` | `marker.qc` 44–60 | `marker_touch`; the touch functions of items, buttons, secret doors, lifts, trains and teleporters | engine physics, on frames with `marker_time` | Field's code |
```

**G8l (F8; Table 5.2, two rows).** REPLACE

```text
| `.touch_marker`, `touch_marker_` | entity | the waypoint the bot is at | `check_marker`; `LocateMarker` after 5 s without a touch; `teleport_touch` | SetPath, `frogbot_marker_touch`, `BestEnemy`, `UpdateGoal` |
```

with

```text
| `.touch_marker`, `touch_marker_` | entity | the waypoint the bot is at | `check_marker`; `LocateMarker` after 5 s without a touch; `teleport_touch`; `PutClientInServer` (the spawn spot) | SetPath, `frogbot_marker_touch`, `BestEnemy`, `UpdateGoal` |
```

and REPLACE

```text
| `.path_state` | bits | the chosen link's description, plus `DIFFICULT` or `DM6_DOOR` set at run time | `frogbot_marker_touch`, SetArrows, SetMouse | SetArrows, `AvoidHazards`, `VelocityForArrow`, SetMouse, `SetFireButton`, `SelectWeapon` |
```

with

```text
| `.path_state` | bits | the chosen link's description, plus `DIFFICULT` or `DM6_DOOR` set at run time | `frogbot_marker_touch`, SetArrows, SetMouse; cleared at a spawn and by `armor_touch` | SetArrows, `AvoidHazards`, `VelocityForArrow`, SetMouse, `SetFireButton`, `SelectWeapon` |
```

**G4c (F4; §5.3, first paragraph).** REPLACE

```text
For a placed waypoint or a spawn spot that is `marker_touch`, which calls `check_marker` only on frames when `marker_time` is true, every 0.1 seconds ([§1.3](01-one-server-frame.md#sec-1-3)). Items, buttons, secret doors and teleporters call `check_marker` from their own touch functions under the same test.
```

with

```text
For a placed waypoint, a spawn spot, a teleport destination and a door with health or a name, such as the dm6 door, that is `marker_touch`, which calls `check_marker` only on frames when `marker_time` is true, every 0.1 seconds ([§1.3](01-one-server-frame.md#sec-1-3)). Items, buttons, secret doors, lifts, trains and teleporters call `check_marker` from their own touch functions under the same test.
```

**G1 (F1; §5.4, two bullets).** REPLACE

```text
- **The goal item is here and not yet taken.** If the bot chose to stay at this marker and the marker is the goal item itself, and the item has no pending respawn think (`.nextthink` is 0, so it is present), the bot keeps walking into it.
- **A dropped backpack is here.** If the goal is a `dynamic_item` whose waypoint is this marker, the bot's linked marker becomes the backpack itself for 5 seconds, so it walks to the backpack's position rather than the waypoint's.
```

with

```text
- **The goal item is here and not yet taken.** If the touched marker is the one the bot was heading for, or chose to stay at, and it is the goal item itself, and the item has no pending respawn think (`.nextthink` is 0, so it is present), the bot keeps walking into it. `.old_linked_marker` is not updated, so the test repeats at each think until the item is taken.
- **A dropped backpack is here.** If the touched marker is the one the bot was heading for, or chose to stay at, and the goal is a `dynamic_item` whose waypoint is this marker, the bot's linked marker becomes the backpack itself for 5 seconds, so it walks to the backpack's position rather than the waypoint's.
```

**G8c, G8b, G8a (F8; §5.5, paragraph after the set-up excerpt).** REPLACE

```text
`current_goal_time` is the route time from here to the goal's waypoint, read from Chapter 2's tables through `.zone_marker` and `.sub_arrival_time` ([§2.7](02-the-waypoint-graph.md#sec-2-7)), in seconds.
```

with

```text
`current_goal_time` is the route time from here to the goal's waypoint, read from Chapter 2's tables through `.zone_marker` and `.sub_arrival_time` ([§2.7](02-the-waypoint-graph.md#sec-2-7)), in seconds. For some pairs of markers in one zone the tables read 1000 although a route exists (§2.7), and a candidate scored from such a marker is then way off track.
```

then REPLACE

```text
For an item that is present or a player, `.goal_respawn_time` is not in the future, so `goal_late_time` is negative.
```

with

```text
For a player goal the bot's `.goal_respawn_time` is the time of the choice, so `goal_late_time` is negative. For an item that is present it can lie ahead of the choice by up to the route time times the bot's prediction error ([§4.5](04-choosing-a-goal.md#sec-4-5)), so at low skill `goal_late_time` can be positive, but it stays below the route time at the choice.
```

then REPLACE

```text
The remaining four links are evaluated the same way (lines 1006–1044).
```

with

```text
The remaining five links are evaluated the same way (lines 1006–1044).
```

**G3a (F3; §5.5, `LOOKAHEAD` paragraph after the tests excerpt).** REPLACE

```text
Only the danger test and the route time move one marker ahead.
```

with

```text
Only the explosion-alert test, which reads `.arrow_time`, and the route time move one marker ahead; the test against a predicted rocket uses `marker_pos`, the target's point.
```

**G2 (F2; §5.5).** REPLACE

```text
**Danger is strong.** A dangerous link scores between −2.5 and −0.5. An improving safe link scores *L* − *t* plus up to 2, which is far higher whenever the goal is more than a few seconds inside the horizon. So in practice a bot avoids a dangerous link whenever any safe link improves its position, and takes it only when every alternative is also dangerous, early, or way off track.
```

with

```text
**Danger is strong.** A dangerous link scores between −3.5 and −0.5: −2.5 plus direction and noise, which run from −1 to 2. An improving safe link scores *L* − *t* plus the same −1 to 2, which is far higher whenever the goal is more than a few seconds inside the horizon. So in practice a bot avoids a dangerous link whenever any safe link improves its position. A safe candidate with no route term, staying put included, scores −1 to 2 and loses to a dangerous one only on a poor draw, since the two ranges overlap only between −1 and −0.5; a link way off track with a total above 5.5 seconds always scores lower. A bot takes a dangerous link mainly when every alternative is also dangerous or far off track.
```

**G3b (F3; §5.5, last paragraph).** REPLACE

```text
We infer that `LOOKAHEAD` marks links whose target is a poor place to judge from, a ledge top or a landing, and that the discount was not intended; the code gives neither reason.
```

with

```text
The map files suggest what the bit is for. Of the 28 `LOOKAHEAD` links on the three maps, 26 lead to a marker whose `.P0` goes to one of the map's own entities that has a single link, the pattern [§2.7](02-the-waypoint-graph.md#sec-2-7) reads as a teleporter trigger; only dm6's m41 → m121 and m121 → m57 lead toward a ledge. We infer that `LOOKAHEAD` mostly marks the approach to a teleporter, so that the bot judges the approach by the teleporter itself: by its route time through the destination, and by its `.arrow_time`, which `ExplodeAlert` sets when the destination is under a blast and `teleport_touch` sets for 0.5 seconds after each use ([§5.6](#sec-5-6)). Without the bit those dangers would count only once the bot stood in front of the teleporter, and the time left out is then only the short step into the trigger. The stored files do not name the entities, so the teleporters are not confirmed, and the code gives no reason for either use.
```

**G8d (F8; §5.6, first paragraph after the alert excerpts).** REPLACE

```text
So a grenade is dangerous to the route only during its last 1.5 seconds, and only around where it was at 1 and 1.75 seconds.
```

with

```text
So a grenade is dangerous to the route only during its last 1.5 seconds, and only around where it was at 1 and 1.75 seconds. A grenade that hits a player explodes at once (`GrenadeTouch`, `weapons.qc` 612–619): in its first second that is before any alert, and later the alert already set outlasts the blast.
```

**G8e, G8f (F8; §5.7, CheckTasks paragraph).** REPLACE

```text
and the door is shut, the step traces from 16 units above the bot toward a point 40 units below the door's marker point, up to 2048 units.
```

with

```text
and the door can be shot (`.takedamage`, set while it is shut and again as soon as it starts to close), the step traces up to 2048 units from 16 units above the bot, parallel to the line from the bot's origin to a point 40 units below the door's marker point, so the trace passes 24 units below that point.
```

**G9a (F9; §5.7, after the paragraph that follows the result excerpt).** REPLACE

```text
Both times are tuned constants without a recorded rationale.
```

with

```text
Both times are tuned constants without a recorded rationale. If no candidate scores, `linked_marker_` keeps the linked marker the bot already had and `.path_state` takes `new_path_state`, a global that still holds the description chosen by the last step of any bot. That needs a bot with no goal, because staying is a candidate only with a goal, at a marker without links or with every link refused. Each map has one map entity without links (dm4 m50, dm6 m50, ztndm3 m2). A bot whose touch marker is the world entity after the spawn fallback ([§1.5](01-one-server-frame.md#sec-1-5)) would reach the same case, but `UpdateGoal` fails on the world's missing desire function first ([§4.3](04-choosing-a-goal.md#sec-4-3)).
```

**G9b (F9; §5.7, look-target paragraph).** REPLACE

```text
With any other non-zero path state it does neither, and keeps the look target it had (C29).
```

with

```text
With any other non-zero path state it does neither, and keeps the look target it had (C29). A `DM6_DOOR` link from the file taken while the goal is outside zone 1 keeps its bit, because the door task runs only for a goal in zone 1, so the bot looks at the open door with `NOTARGET_ENEMY` until SetMouse, later in the same think, drops both ([§6.4](06-looking-and-firing.md#sec-6-4)); the door stays the look target until something replaces it.
```

**G8g (F8; §5.8, hazard paragraph).** REPLACE

```text
If the edge keeps turning the bot back, it gives up on the link after three thinks on average, about 0.6 seconds.
```

with

```text
If the edge keeps turning the bot back, it gives up on the link at the third such think on average, about 0.4 seconds after the first, or at the second if the link already carries `DIFFICULT` from the file.
```

**G5 (F5; §5.8, dodging paragraph).** REPLACE

```text
makes the push up to as long as the forward direction, that is up to 45 degrees off the link; at skill 0 there is no dodge at all.
```

with

```text
makes the push up to as long as the direction to the link. That turns the bot up to 45 degrees off the link when the link lies straight ahead of its view, and up to nearly 90 degrees when the link lies to one side, where a full push against that side cancels the direction and no key is pressed; at skill 0 there is no dodge at all.
```

**G8h (F8; §5.8, after the `BestArrowForDirection` excerpt).** REPLACE

```text
The omitted lines test forward-right, right and left in the same way. Back, back-left and back-right reuse the forward dot products with their signs changed.
```

with

```text
The omitted lines test forward-right and right in the same way. Left reuses the right dot product with its sign changed, and back, back-left and back-right reuse the forward ones in the same way.
```

**G4d, G8f (F4, F8; §5.10, first paragraph).** REPLACE

```text
Everything the path step needs from the door is in two fields: `.takedamage`, true while shut, and `.origin_x`, how far it has moved.
```

with

```text
Everything the path step needs from the door is in two fields: `.takedamage`, true while shut and again from the moment it starts to close, and `.origin_x`, how far it has moved. The door is also a marker that a bot touches: as a door with health it gets `marker_touch` ([§5.3](#sec-5-3)).
```

**G4e (F4; §5.10, second paragraph).** REPLACE

```text
are reachable from a bot in principle, and their touch functions call `check_marker`, but without the maps' entity lists we cannot confirm that a bot on dm4, dm6 or ztndm3 reaches any of them.
```

with

```text
are reachable from a bot in principle, and the touch functions of buttons and secret doors call `check_marker` (the triggers and traps have no touch function that does), but without the maps' entity lists we cannot confirm that a bot on dm4, dm6 or ztndm3 reaches any of them. The same holds for lifts and trains, whose touch functions `plat_center_touch` and `train_touch` (`plats.qc`) also call `check_marker`.
```

**G8i (F8; §5.11).** REPLACE

```text
- **P2 → m23, no description.** It leads into zone 9, away from the opponent.
```

with

```text
- **P2 → m23, no description.** m23 is an item, goal 11, in m121's own zone 9, away from the opponent.
```

**G6 (F6; §5.14).** Four REPLACEs in the one paragraph:

```text
though every assignment we found sets it on ("FIXME: AI set this")
```

with

```text
though every run-time assignment we found sets it on ("FIXME: AI set this") and only the load-time route calculation in `route_calc.qc` switches it off
```

```text
a 2.5-point penalty for a link to an item that is present and is not the goal ("try not to make noise").
```

with

```text
a 2.5-point penalty for a link to an item that is present, is not the goal and would be picked up ("try not to make noise").
```

```text
`frogbot_marker_touch` ignores the goal while the bot runs away.
```

with

```text
While the bot runs away, `frogbot_marker_touch` scores the links toward a run-away waypoint chosen from the marker's new `.RA0`–`.RA7` links instead of toward the goal.
```

```text
is switched off by a `NO_DODGE` bit that the loader adds to `JUMP_LEDGE` links, and its size no longer varies with skill, because
```

with

```text
is switched off by a `NO_DODGE` bit that the loader adds to `JUMP_LEDGE` links and the hazard code adds when it jumps a gap, and its size no longer varies with the enemy's firepower or with skill, because
```

**G7b, G8k (F7, F8; practical section, first paragraph).** REPLACE

```text
pick the one with the shortest total time to the goal among those that bring the bot closer, allowing a second or two of slack for momentum and chance, and treating any link near a recent explosion as nearly forbidden.
```

with

```text
pick the one with the shortest total time to the goal, as Chapter 2's tables give it, among those that bring the bot closer, allowing a second or two of slack for momentum and chance, and treating any link near a coming explosion as nearly forbidden.
```

**G8j (F8; practical section, second paragraph).** REPLACE

```text
and skill enters only as the horizon and the size of the dodge.
```

with

```text
and skill enters only as the horizon, the size of the dodge and, through Chapter 4's prediction error, the moment a bot that would be early stops dawdling.
```

**Records.**

- claims.json: C67 takes G3a ("the route time and the explosion alert of its target's .P0 … the predicted-rocket test, the walk and the direction term stay with the target"); C70's last sentence takes G2 (range −3.5 to −0.5; a safe candidate with no route term loses only on a poor draw); C73's last clause takes G8b; C75 takes G6. Set each back to `supported`. Confirm C136-C138, added by this review, against the applied text and set their homes (§5.5, §5.7, §5.7).
- classification.md, Chapter 5: the `LOOKAHEAD` row's rationale adds "26 of 28 lead to the approach of a single-link entity, read as a teleporter (C136)". No count changes.
- example.md: no change (E7 untouched; m23's zone is corrected only in the chapter).
- Run `python3 -I workflow/tools/check_excerpts.py content/docs/05-following-a-route.md` (expect 16 blocks, 18 segments, 0 failing; no code block changes), `python3 -I workflow/tools/partition.py` (Chapter 5 unchanged: 8, 15, 4, 2, 15; 0 server options) and `make check`.

**Acceptance for the whole correction.** Every replacement above is applied after a reread of its anchor; no code block changes; the opening still answers the chapter's question; the three checks pass with the counts above; C67, C70, C73, C75 and C136-C138 match the text.

## 10. Checks run

- `make begin` once; `workflow/status.json` and the head of plan.json name `code_check_05`, matching workflow/next.md and its prompt.
- `check_excerpts.py` on Chapter 5: 16 blocks, 18 segments match, 0 fail.
- Every function, caller and writer of `.touch_marker`, `.linked_marker`, `.arrow_time`, `.arrow_time2`, `.path_state`, `new_path_state`, `.obstruction_normal`, `.dodge_amount`, `dm6_door` and the eight named bits found by `grep -n` over the 32 `.qc` files; lineage and callers compared with `code_inventory.json`.
- Every line range in Tables 5.1, 5.2, 5.4 and 5.5 placed against the source.
- `waypoints.py`: all counts of Tables 5.3 and §5.7 reproduced. Throwaway scripts (not stored) listed the 28 `LOOKAHEAD` links with their targets' `.P0` and zones, the six `DM6_DOOR` and `HIGH_ENOUGH` links, and the markers without links.
- Arithmetic of §5.5, §5.8 and §5.11 recomputed by hand (score ranges, 41.19°, boundaries, 28.83, 0.5190).
- `partition.py`: Chapter 5 8, 15, 4, 2, 15 (1 over map data), 0 server options.
- 0.13 `botpath.qc`, `bothazd.qc`, `botthink.qc`, `botimp.qc`, `route_calc.qc` (block comments stripped), `route_lookup.qc` and `route_fields.qc` read for every statement of §5.14.

## 11. Open after this review

- C136: the teleporter reading of the `LOOKAHEAD` targets (dm4 m1, m3, m9; dm6 m2, m4, m22, m42; ztndm3 m4, m5) needs the BSP entity lists, like m1-m51.
- C137: whether a bot can touch the linkless entity (dm4 m50, dm6 m50, ztndm3 m2) while it has no goal needs the entity lists or a run.
- C138: the world-marker trace is a derivation; the QuakeWorld interpreter is unread, as for C131 and C133.
- Correction G changes no ledger row, so Chapter 9's counts for Chapter 5 are unaffected.
