---
title: "Chapter 9: Logic, data and constants across the whole bot"
weight: 90
---

*How much of the Frogbot's skill is general logic rather than map data, tuned numbers and the skill setting, and how much of its code is Field's own?*

Less than half of what the bot decides rests on things Field chose by hand, but those choices are everywhere. Of the 276 decisive inputs that Chapters 1 to 8 classify at default settings, 32 are map data and 92 are tuned constants, 45 per cent together; 131 (47 per cent) are general logic or constants derived from the engine's rules; and 21 (8 per cent) are the skill setting. The map's waypoints decide where a bot can go, which links are hard and how to take them, and on dm6 how to deal with one door. Tuned numbers are the largest single class: they set what the bot wants and almost every timer and threshold it uses, and the code explains almost none of them. The skill number reaches only looking, aiming and firing, the horizon and timing of goal choice, and dodging. Route times, perception, the choice among goals and links, and the emulated physics are computed. By size, 73 to 79 per cent of the code a bot runs each frame is Field's, and so is all of the bot's own decision-making; id Software's surviving text is the game's own machinery of death, doors, weapons and damage. These are counts of kinds of dependence, not a measure of how much each part contributes to play, which the classification cannot give.

## 9.1 What is counted {#sec-9-1}

Each of Chapters 1 to 8 ends with a table of decisive inputs: for every branch that changes what the bot does on its path, the input the branch reads and its class. The five classes are the book's: *map data* (a waypoint field or a named map), *tuned constant* (a literal with no derivation in code or comment), *derived constant* (a literal tied to an engine rule), *skill setting* (a field `SetAttribs` sets from the bot's skill) and *general logic* (computed from game state). A branch gated by a server setting is a *server option* and is counted apart. This chapter adds no row and reclassifies none. It sums the chapters' tables, which the project keeps together in one ledger, and the sums are reproduced by a script over that ledger (`workflow/tools/partition.py`), which also checks each chapter's own count.

A row is one decisive input as a chapter recorded it, and rows are not equal. One map-data row in Chapter 2 stands for the 331 to 467 links of a map file; one tuned row in Chapter 4 holds a dozen weapon ratings; one general-logic row may be a whole relaxation loop. A skill field is counted where `SetAttribs` sets it (Chapter 1) and again where a decision reads it. An input that a later chapter meets again is counted once, in the earlier chapter. Everything is for the QuakeWorld build at default settings, `deathmatch 1`, as in the running example. So a count says how often a decision depends on a kind of input, not how much of the bot's play that input carries. For the same reason the tables below are tables and not area charts: an area would imply a quantity of skill that no row measures.

## 9.2 The decisive inputs by class {#sec-9-2}

[Table 9.1](#table-9-1) sums the chapters' tables by class.

###### Table 9.1 — Decisive inputs by class and chapter, at default settings {#table-9-1}

| Chapter | Map data | Tuned constant | Derived constant | Skill setting | General logic | … over map data | Counted | Map data and tuned, % | Server option |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [1 One server frame](01-one-server-frame.md#table-1-8) | 1 | 8 | 4 | 10 | 4 | 0 | 27 | 33 | 2 |
| [2 The waypoint graph](02-the-waypoint-graph.md#table-2-5) | 9 | 7 | 4 | 0 | 7 | 4 | 27 | 59 | 1 |
| [3 Noticing an enemy](03-noticing-an-enemy.md#table-3-3) | 1 | 9 | 2 | 0 | 13 | 2 | 25 | 40 | 2 |
| [4 Choosing a goal](04-choosing-a-goal.md#table-4-5) | 2 | 24 | 5 | 2 | 15 | 1 | 48 | 54 | 6 |
| [5 Following a route](05-following-a-route.md#table-5-5) | 8 | 15 | 4 | 2 | 15 | 1 | 44 | 52 | 0 |
| [6 Looking and firing](06-looking-and-firing.md#table-6-6) | 5 | 14 | 10 | 7 | 16 | 0 | 52 | 37 | 4 |
| [7 Moving like a player](07-moving-like-a-player.md#table-7-5) | 3 | 6 | 11 | 0 | 9 | 0 | 29 | 31 | 1 |
| [8 Avoiding hazards](08-avoiding-hazards.md#table-8-6) | 3 | 9 | 5 | 0 | 7 | 0 | 24 | 50 | 1 |
| **Total** | **32** | **92** | **45** | **21** | **86** | **8** | **276** | **45** | **17** |
| Share of counted rows | 11.6% | 33.3% | 16.3% | 7.6% | 31.2% | | 100% | | |

*"… over map data" counts the general-logic rows whose result is computed from waypoint data or the map's entities, such as route times; they are included in the general-logic column. Server options are outside the count. Chapter 1's ten skill rows are the formulas in `SetAttribs`; the other eleven are the places that read them.*

Three things stand out. Tuned constants are the largest class overall and appear in every chapter; they lead in goal choice, where half the rows are tuned, and in hazard avoidance, and tie with general logic in route following. Skill settings are read in only three stages, goal choice, route following and looking and firing; four chapters read none. Movement is the least hand-chosen stage: 20 of its 29 rows are engine rules or general logic, because Field's movement code copies the engine.

## 9.3 What each class decides {#sec-9-3}

The partition can be stated as a finding, and each part of it rests on rows named in the chapters.

**Map data decides where a bot can go, which links are hard and how to take them, and one door.** Of the 32 map-data rows, one is the test of whether the map has waypoints at all (`LoadMarkers`, `marker.qc`, [§1.3](01-one-server-frame.md#sec-1-3)); eight are what the loader reads from a map file, the waypoints' positions, links, descriptions, zones, goal numbers, types and heights and the order in which the map's entities queue ([§2.10](02-the-waypoint-graph.md#sec-2-10)); six are run-time reads of the same graph, the goal numbers in `UpdateGoal`, the links that `EvalPath` and `BestLook` choose among, the marker positions in `VelocityForArrow` and `AvoidHazards`, and the `UNREACHABLE` markers in `CanJumpOver`; nine are description bits that mark a hard link and change how the bot takes it: `DIFFICULT` (in `frogbot_marker_touch` and `FrameAI` for looking and dodging, and in `VelocityForArrow` for turning in the air), `WAIT_GROUND`, `HIGH_ENOUGH`, `LOOKAHEAD`, `NO_LOOK`, `JUMP_LEDGE` in `AvoidHazards`, the target-holding rule for any description, and `NOTARGET_ENEMY`, which a `DIFFICULT` or `DM6_DOOR` link sets for SetEnemy and `check_sound`. One is a map's entities at run time, the train flag in `FrameAI`'s pre-think pass. The remaining seven serve one door on dm6: `dm6_door` in `map_dm6`, and the tests in `EvalGoal`, `EvalPath`, `frogbot_marker_touch`, `EvalLook`, SetMouse in `FrameAI`, and `SetFireButton` with `SelectWeapon` ([§5.5](05-following-a-route.md#sec-5-5), [§6.3](06-looking-and-firing.md#sec-6-3)). Nearly a quarter of the map-data rows are about one door on one of three maps, written into general code. The map files hold no travel times: those are computed ([§2.5](02-the-waypoint-graph.md#sec-2-5)).

The count of rows understates how much hand-placed data there is. The three map files, `map_dm4.qc`, `map_dm6.qc` and `map_ztndm3.qc`, are QuakeC functions of 13,436 tokens together, nearly half as large as all the code a bot runs each frame (28,735 tokens, [§9.5](#sec-9-5)).

**Tuned numbers decide what the bot wants, and when it acts.** Chapter 4 has 24 of the 92 tuned rows: the weapon ratings and ammunition desires in `UpdateWeapons`, the armor and health weights in `UpdateTotalDamage`, the powerup and enemy desires in the `goal_*` functions, and the 5-second offset in `EvalGoal`'s score ([§4.10](04-choosing-a-goal.md#sec-4-10)). The other 68 are spread over every stage, and most are periods, holds, timeouts, radii and probabilities: the think every 0.19 to 0.21 seconds, the 5-second waypoint timeout, the 3-second memory of a sighting, the 1,000-unit hearing radius, the 0.15-second hazard hold, the 84-unit landing clearance. For at most four of the 92 rows does anything in the source explain the figure: the comment on QuakeC's instruction limit beside `Calc_G_time_2`'s 40 markers per think, the readme's skill 100 as the hardest skill without cheating, the 84-unit radius in `SelectSpawnPoint`, which is id's, and the 600-second trace scale in `RocketAlert`, which we infer only has to reach a wall. Several comments restate a number without saying why. For the rest the rationale cannot be recovered from the code.

**One skill number scales looking, aiming and firing, the goal horizon and dodging.** `SetAttribs` (`botimp.qc`) turns the skill into ten fields by straight lines ([§1.5](01-one-server-frame.md#sec-1-5)). Seven of the eleven reads are on the look-aim-fire path: `.look_anywhere`, `.mouse_vel`, `.mouse_accel`, `.stop_turn_speed`, `.firing_reflex`, `.accuracy` and, above skill 100, `.cheat_aim` ([§6.9](06-looking-and-firing.md#sec-6-9)). The other four are `.lookahead_time`, read by `EvalGoal` and `EvalPath` as the time horizon of their scores, `.prediction_error` in `EvalGoal`'s respawn timing, and `.dodge_amount` in `FrameAI`'s dodge. Perception, route times, movement and hazard avoidance read no skill field: a bot at skill 0 sees, hears, moves and jumps exactly as one at skill 200.

**General logic computes the routes, perceives, chooses and moves.** Route times are computed at load from the links' straight-line lengths and the server's speed limit by relaxation (`TravelTime`, `Calc_G_time_1`, `Calc_G_time_2`, [§2.6](02-the-waypoint-graph.md#sec-2-6)); four of Chapter 2's seven general-logic rows run over map data. Perception is the most computed stage, 13 of 25 rows, with line-of-sight traces and route-time distances in `BestEnemy` ([§3.9](03-noticing-an-enemy.md#sec-3-9)). Goal, link and weapon choice are general formulas over tuned inputs: desire over time in `EvalGoal`, direction and route-time terms in `EvalPath`, distance bands in `DesiredWeapon`. The emulated physics is general logic and derived constants together, 20 of Chapter 7's 29 rows, because Field copied the engine's friction, acceleration, air and water rules into QuakeC ([§7.9](07-moving-like-a-player.md#sec-7-9)); gaps and lava are judged by a simulated flight under the engine's gravity ([§8.6](08-avoiding-hazards.md#sec-8-6)).

The running example shows the same partition in one game. The route from m121 to m58 is chosen over links whose descriptions were placed by hand, `JUMP_LEDGE`, `HIGH_ENOUGH` and the refused `DM6_DOOR` link, with route times the code computed ([§5.11](05-following-a-route.md#sec-5-11)). The launcher and then the opponent are chosen by the tuned desire table over those times ([§4.9](04-choosing-a-goal.md#sec-4-9)). The jump onto m57 is pressed because the link is marked, and flown by the emulated physics ([§8.9](08-avoiding-hazards.md#sec-8-9), [§7.10](07-moving-like-a-player.md#sec-7-10)). The opponent is heard within a tuned 1,000 units ([§3.8](03-noticing-an-enemy.md#sec-3-8)), and the rocket's timing and error come from skill 100 through the emulated mouse ([§6.10](06-looking-and-firing.md#sec-6-10)).

## 9.4 Server options {#sec-9-4}

Seventeen rows are gated by a server setting, 6 per cent of the 293 rows in the ledger: six in goal choice (the deathmatch modes' enemy desire and rules for weapons, backpacks and respawns, and teamplay), four on the look-aim-fire path (`rl_pref`, the runes, `healthplay`, deathmatch 4's weapon rules), two each in Chapters 1 and 3 (the deathmatch mode's enemy desire and start inventory; `lookcheat` and teamplay), and one each in Chapters 2, 7 and 8 (`FL_REMOVE` by mode, `game_qwphysics` in NetQuake, `lavacheat`). They change the rules the bot plays under, not the balance of the partition, so this chapter reports one partition, at default settings.

## 9.5 Whose code it is {#sec-9-5}

The project compared each function on a bot's frame path with id's QuakeC token by token, after removing comments and layout. A function's tokens that survive in order from its id counterpart count as id's; tokens in lines Field marks as Zoid's capture-the-flag code count as third-party; the rest count as Field's. [Table 9.2](#table-9-2) groups those tokens by the chapter in which each function is explained. In a function classed *replaced*, where Field kept less than half of id's text, the matcher also counts short common runs such as `self.x =`, so id's share there is an upper estimate; the lower figure counts id's text only in functions classed unchanged or modified. The path is the one the headline uses: functions reached by calls from `StartFrame` on a bot's frame. Touch and think functions that the engine calls, such as the explosion alerts and `teleport_touch`, are left out; adding those that have a home chapter raises Chapter 5's Field's share to 62–65 per cent and moves no other chapter by more than a point.

###### Table 9.2 — Frame-path code by lineage and chapter, QuakeWorld build {#table-9-2}

| Explained in | Functions | Tokens | Field's | id's | CTF-marked | Functions: Field's / id's as modified by Field / id's / third-party |
|---|---:|---:|---:|---:|---:|---|
| Chapter 1 | 24 | 4,771 | 74–77% | 23–25% | 1% | 6 / 12 / 6 / 0 |
| Chapter 2 | 49 | 860 | 100% | 0% | 0% | 49 / 0 / 0 / 0 |
| Chapter 3 | 6 | 674 | 100% | 0% | 0% | 6 / 0 / 0 / 0 |
| Chapter 4 | 38 | 4,277 | 96–100% | 0–4% | 0% | 38 / 0 / 0 / 0 |
| Chapter 5 | 20 | 2,725 | 57% | 43% | 0% | 4 / 15 / 1 / 0 |
| Chapter 6 | 36 | 7,332 | 54–67% | 28–40% | 6% | 14 / 14 / 8 / 0 |
| Chapter 7 | 9 | 3,879 | 89–94% | 2–8% | 4% | 8 / 1 / 0 / 0 |
| Chapter 8 | 8 | 2,074 | 100% | 0% | 0% | 8 / 0 / 0 / 0 |
| Named once, no decision | 11 | 1,606 | 53–54% | 46–47% | 0% | 10 / 1 / 0 / 0 |
| Third-party, cut | 7 | 537 | 4% | 0% | 96% | 1 / 0 / 0 / 6 |
| **Total** | **208** | **28,735** | **73–78%** | **18–23%** | **4%** | **144 / 43 / 15 / 6** |

*Tokens are counted without comments or whitespace. A range runs from id's share counted only in unchanged and modified functions to id's share including replaced ones. "Named once, no decision" is messages and scoring such as `ClientObituary`; "third-party, cut" is the rune code and the hook's frame. A function on Field's capture-the-flag lines keeps its own label in the last column. The NetQuake build gives 209 functions, 29,201 tokens, 74–79% Field's, 17–22% id's and 4% CTF-marked.*

Across both builds Field's share of the frame path lies between 73 and 79 per cent, id's surviving text between about 17 and 23 per cent, and lines marked as Zoid's CTF code are about 4 per cent. The bot's own decisions are Field's code throughout: perception, the waypoint graph's run-time lookups and hazard avoidance contain no id text, in goal choice id's text survives only in `DropBackpack`, which Field replaced, and every function in which the bot chooses a link, a look target, a weapon or the moment to fire is Field's. id's text lies where the bot uses the game's own machinery as any player does: death, respawn and gibs in Chapter 1, doors, buttons and triggers in Chapter 5, and weapons and damage in Chapter 6. Field changed most of that too: only 15 of the 208 functions are id's unchanged, almost all animation frames and small helpers such as `crandom`.

The frame path is not the whole bot. The load stage of Chapter 2 runs once per map and is off the frame path: 61 functions and 22,161 tokens, all of them Field's code except `StartItem`, which is id's as modified by Field (`PlaceItem` and `info_player_deathmatch` replace id's functions). The three map files account for 13,436 of those tokens.

Field's id base is id's QuakeC 1.06, not one clean base per build. Frogbot Physics 0.00, Field's first released code, ships id's 1.06 `player.qc` and `misc.qc` byte for byte, and the source read here carries 1.06's changes over 1.01. But the text both builds share also carries QuakeWorld progs code, such as deathmatch 4's rules in `W_FireAxe` and `W_FireLightning`, `LightningHit` and `respawn`, so the NetQuake build is 1.06 with QuakeWorld code merged in, and the QuakeWorld build is the same text with a few QuakeWorld-only branches. Which QuakeWorld progs Field used cannot be identified from the sources in hand.

## 9.6 The competing answers, judged by the counts {#sec-9-6}

Before reading the chapters, a reader could expect any of four answers to the [book's question](00-introduction.md). Each now has a verdict.

**Clean layers**, each behavior in one cluster of functions with data flowing one way from perceiving to moving: *not supported*. Every function has one chapter as its home, so the stages can be separated, but decisive inputs cross them. The dm6 door's seven map-data rows sit in goal choice, route following and looking and firing. A route link's `DIFFICULT` bit changes perception (`NOTARGET_ENEMY`), looking, dodging and air turning. A fast turn on the look path releases the movement key ([§6.5](06-looking-and-firing.md#sec-6-5)), and the hazard check runs before the think on the key the previous think chose ([§1.4](01-one-server-frame.md#sec-1-4)), so control does not flow one way.

**A tangle**, decisive branches spread across files that do not match responsibilities: *supported for files, not for behaviors*. Half the frame path by size is in id-named files, and 39 frame-path functions there have no id counterpart, among them the 26 `goal_*` desire functions in `items.qc`. But each of the 276 rows names one function and line, and each chapter's path closes on a short list of functions, so the behaviors are traceable once one ignores filenames.

**Data and constants**, decisive branches that mostly read hand-placed data or tuned literals: *supported for what the bot wants, when it acts and where it may go; rejected for how it routes, perceives and moves*. Map data and tuned constants are 124 of 276 rows, 45 per cent, and more than half the rows in goal choice, route following and the waypoint graph. Without a map file no bot loads, and seven map-data rows serve one door. But route costs are computed, perception is mostly general logic, and the movement is two-thirds engine rules and general logic, with no skill read.

**Mostly id's code**: *rejected*. Field's share of the frame path is 73 to 79 per cent by tokens, and all of the bot's own decision-making is Field's code; id's text survives in the doors, weapons, damage and death that every player shares.

## 9.7 What must travel with the bot {#sec-9-7}

For a QuakeC programmer, the partition is also a packing list. To move the bot to a new map or a new mod, five groups of Field's code and data go with it, besides the driver that runs them each frame (`StartFrame`, `FrameAI` and the client list in `lists.qc`).

1. **Waypoint data and its loader.** A map file per map, made with the waypoint editor of the `MANUAL` build, and its entry in `LoadMarkers` (`marker.qc`). Field's source notes say so plainly: "The map file must be in the compile list and be loaded in LoadMarkers (in marker.qc). You have to recompile." With the file come the loader, `TravelTime`, the route-time stages and the zone and goal lookups ([Chapter 2](02-the-waypoint-graph.md), [Appendix B](appendix-b-waypoint-format.md#sec-b-8)). The dm6 door code must be removed or rewritten for any door that matters on the new map.
2. **The desire table.** `UpdateWeapons` and `UpdateTotalDamage` (`botai.qc`), the `goal_*` functions in `items.qc` and `goal_client` in `client.qc`, with the goal numbers that item spawn functions assign ([Chapter 4](04-choosing-a-goal.md)). A mod with other weapons or items needs new ratings and desires, and the code gives no rule for choosing them.
3. **The skill formulas.** `SetAttribs` (`botimp.qc`) and the ten fields it sets; seven are read in `BestLook`, SetMouse, the turning block of `PlayerPostThink_apply`, the fire think and `SetFireButton`, and three in `EvalGoal`, `EvalPath` and the dodge in `FrameAI` ([§1.5](01-one-server-frame.md#sec-1-5), [§6.9](06-looking-and-firing.md#sec-6-9)).
4. **The physics emulation and its engine constants.** `botphys.qc`, the passes of `FrameAI` around the engine's move, `PlayerPreThink_apply` and `PlayerPostThink_apply`, and the products `StartFrame` prepares ([Chapter 7](07-moving-like-a-player.md)). Several engine values are written as literals, among them gravity 800, stop speed 100, the jump speed 270, the air limit 30 and the player's box, so a server or mod that changes them leaves the bot moving by the old rules ([§7.9](07-moving-like-a-player.md#sec-7-9)). The hazard simulation depends on the same values ([Chapter 8](08-avoiding-hazards.md)).
5. **The wrapped builtins.** Field's `sound` (`botai.qc`), which also feeds the bot's hearing, and `remove`, `stuffcmd`, `sprint` and `bprint` (`defs.qc`), which call renamed builtins. id's calls in the target mod must be converted to these forms, and a sound call that does not first set `msg_entity` to its source gives the bot nothing to hear ([§3.6](03-noticing-an-enemy.md#sec-3-6)).

## 9.8 In 0.13 and today {#sec-9-8}

In 0.13, Field's later test version, the partition moves further from the skill setting. In its `SetAttribs` a skill from 0 to 20 reaches only the firing interval, the accuracy and, above 10, a fast-aim fraction; a fixed `smartness` sets the other fields at the values 0.12c gives skill 100 ([§1.10](01-one-server-frame.md#sec-1-10)); a `JUMP_LEDGE` link now also forbids dodging ([§8.12](08-avoiding-hazards.md#sec-8-12)). Today's bots descend from 0.13 through Frogbot Clan Arena and KTX's C translation ([§A.4](appendix-a-release-history.md#sec-a-4)). KTX keeps the map data, a hand-made waypoint file for each supported map, and drops the movement emulation: its bots are clients that the server's own player physics moves. Of the partition this chapter reports, the hand-placed part survived and the part that copies the engine did not.

## What this means in practice {#practical-meaning}

The bot's skill is not hidden in one place. Where it may go is written into the map by hand, and without that annotation it does not play at all. What it wants, and nearly every timer and distance it acts on, are numbers Field chose and did not explain. How well it aims and how quickly it fires is one dial. Everything between, how long a route takes, whom it notices, which goal and link score best and how a key press becomes motion, is computed, much of it by copying the engine's own rules.

If you want a different bot, the class of the input tells you where to work. To change where it goes or how it takes a hard link, edit the map file. To change what it fights for, edit the desire table. To make it a better or worse shot, move the skill. To change how it moves, you are changing an emulation of the engine, and in a modern engine you would drop it, as KTX did. The counts above tell you how often each kind of input decides something; they do not tell you which matters most in a game. That would take play, measured by changing one class at a time.
