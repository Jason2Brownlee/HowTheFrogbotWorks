---
title: "Chapter 9: Logic, data and constants across the whole bot"
weight: 90
---

*How much of the Frogbot's skill is general logic rather than map data, tuned numbers and the skill setting, and how much of its code is Field's own?*

By count, about half of what decides its behavior is general logic or the engine's own rules. Of the 274 inputs that this book counts at default settings, 45 per cent are map data or numbers chosen by hand. Another 47 per cent are computed from the game or follow from those rules, and 8 per cent are the skill setting. The count gives each kind's share of the recorded inputs. It does not say how often a rule runs in a game, or how much each adds to the bot's play.

The map data says where the bot can go and which connections are hard. The hand-chosen numbers set what it wants and most of its timing, and the code explains almost none of them. Skill mostly affects looking, aiming and firing, along with how far away a goal can be and how much the bot dodges. The logic works out travel times, checks what is in sight, compares goals and steps, and turns keys into motion.

By our estimate, about three quarters of the code the bot runs each frame is Field's, and so is all of the bot's own decision-making. Most of the rest is id Software's code for what every player shares, such as doors, weapons, damage and death.

## 9.1 What is counted {#sec-9-1}

Each of [Chapter 1](01-one-server-frame.md) to [Chapter 8](08-avoiding-hazards.md) provides tables of decisive inputs: for every branch that changes what the bot does on its path, the input the branch reads and its class. The five classes are the book's: *map data* (a waypoint field or a named map), *tuned constant* (a literal with no derivation in code or comment), *derived constant* (a literal tied to an engine rule), *skill setting* (a field `SetAttribs` sets from the bot's skill) and *general logic* (computed from game state). A branch gated by a server setting is a *server option* and is counted apart. This chapter adds no row.

Four things are easily confused here, and only the first is counted.

- A **decisive-input row** is one entry in a chapter's table: one thing that a branch reads and that changes what the bot does.
- A **literal** is a number written in the source. One row can cover several, as the row for the weapon ratings does.
- A **branch** is a test in the code. Several branches can share one row.
- A **runtime execution** is one pass through a branch while the game runs. Nothing here counts those, so no figure in this chapter says how often a rule is applied in play.

A computed value can depend on both a literal and a field stored on the bot, such as `.lookahead_time`. The classification names the decisive input, not every ingredient of its calculation.

Effects possible only with powerups enabled are counted with server options. The powerup option is assumed off at the engine default of `samelevel 0`. This chapter sums the chapters' tables. The script `workflow/tools/partition.py` in the book's repository reproduces the sums and checks each chapter's own count.

Rows are not equal. One map-data row in [Chapter 2](02-the-waypoint-graph.md) stands for the 331 to 467 links of a waypoint file; one tuned row in [Chapter 4](04-choosing-a-goal.md) holds a dozen weapon ratings; one general-logic row may be a whole relaxation loop. A skill field is counted where `SetAttribs` sets it ([Chapter 1](01-one-server-frame.md)) and again where a decision reads it. An input that a later chapter meets again is counted once, in the earlier chapter. Everything is for the QuakeWorld build at default settings, `deathmatch 1`, as in the running example. So a count says how many of the recorded inputs belong to each class, not how much of the bot's play that input carries.

## 9.2 The decisive inputs by class {#sec-9-2}

[Table 9.1](#table-9-1) sums the chapters' tables by class.

###### Table 9.1 — Decisive inputs by class and chapter, at default settings {#table-9-1}

| Ch. | Map | Tuned | Derived | Skill | Logic |
| --- | ---: | ---: | ---: | ---: | ---: |
| [1](01-one-server-frame.md#table-1-9) | 1 | 9 | 4 | 10 | 4 |
| [2](02-the-waypoint-graph.md#sec-2-10) | 9 | 7 | 6 | 0 | 7 |
| [3](03-noticing-an-enemy.md#sec-3-9) | 1 | 9 | 2 | 0 | 12 |
| [4](04-choosing-a-goal.md#sec-4-10) | 2 | 23 | 4 | 2 | 14 |
| [5](05-following-a-route.md#table-5-10) | 8 | 15 | 4 | 2 | 15 |
| [6](06-looking-and-firing.md#table-6-13) | 5 | 14 | 9 | 7 | 16 |
| [7](07-moving-like-a-player.md#table-7-9) | 3 | 6 | 11 | 0 | 9 |
| [8](08-avoiding-hazards.md#table-8-9) | 3 | 9 | 5 | 0 | 7 |
| **Total** | **32** | **92** | **45** | **21** | **84** |
| Share of counted rows | 11.7% | 33.6% | 16.4% | 7.7% | 30.7% |

Map = map data; tuned and derived = constants; skill = skill setting; logic = general logic. Chapter numbers link to the original tables.

[Table 9.2](#table-9-2) gives the denominators, exclusions and overlap for the same rows.

###### Table 9.2 — Default totals and excluded options {#table-9-2}

| Ch. | Logic over map data | Counted | Hand-chosen % | Options |
| --- | ---: | ---: | ---: | ---: |
| [1](01-one-server-frame.md#table-1-9) | 0 | 28 | 36 | 2 |
| [2](02-the-waypoint-graph.md#sec-2-10) | 4 | 29 | 55 | 1 |
| [3](03-noticing-an-enemy.md#sec-3-9) | 2 | 24 | 42 | 3 |
| [4](04-choosing-a-goal.md#sec-4-10) | 1 | 45 | 56 | 9 |
| [5](05-following-a-route.md#table-5-10) | 1 | 44 | 52 | 0 |
| [6](06-looking-and-firing.md#table-6-13) | 0 | 51 | 37 | 5 |
| [7](07-moving-like-a-player.md#table-7-9) | 0 | 29 | 31 | 1 |
| [8](08-avoiding-hazards.md#table-8-9) | 0 | 24 | 50 | 1 |
| **Total** | **8** | **274** | **45** | **22** |

*Logic over map data is already included in the logic column of [Table 9.1](#table-9-1). Hand-chosen means map data plus tuned constants, divided by counted rows. Options are excluded. [Chapter 1](01-one-server-frame.md)'s ten skill rows are the formulas in `SetAttribs`; the other eleven are the places that read them.*

The 45 per cent leaves out the skill rows, and that choice matters. Field also set the end points of five of the ten skill formulas by hand: those of `.accuracy`, `.mouse_accel`, `.stop_turn_speed`, `.lookahead_time` and `.firing_reflex` ([§1.5](01-one-server-frame.md#sec-1-5)). Counting those five formula rows as hand-chosen gives 129 of 274 rows, 47 per cent. Adding the six rows that read those fields gives 135, 49 per cent, and counting all 21 skill rows gives 145, 53 per cent. The counts therefore support *about half*, not a clear majority on either side.

Three things stand out. Tuned constants are the largest class overall and appear in every chapter; they lead in goal choice, where half the rows are tuned, and in hazard avoidance, and tie with general logic in route following. Skill reads occur in [Chapter 4](04-choosing-a-goal.md), [Chapter 5](05-following-a-route.md) (including the dodge) and [Chapter 6](06-looking-and-firing.md); four chapters have no skill rows. Movement is the least hand-chosen stage: 20 of its 29 rows are engine rules or general logic, because the bot's movement code copies the engine.

## 9.3 What each class decides {#sec-9-3}

The partition can be stated as a finding, and each part of it rests on rows named in the chapters.

**Map data decides where a bot can go, which links are hard and how to take them, and one door.** The 32 map-data rows fall into six groups.

- One is the test of whether the map has waypoints at all (`LoadMarkers`, `marker.qc`, [§1.3](01-one-server-frame.md#sec-1-3)).
- Eight are what the loader reads from a waypoint file: the waypoints' positions, links, descriptions, zones, goal numbers, types and heights and the order in which the map's entities queue ([§2.10](02-the-waypoint-graph.md#sec-2-10)).
- Six are run-time reads of the same graph: the goal numbers in `UpdateGoal`, the links that `EvalPath` and `BestLook` choose among, the marker positions in `VelocityForArrow` and `AvoidHazards`, and the `UNREACHABLE` markers in `CanJumpOver`.
- Nine are description bits that mark a hard link and change how the bot takes it: `DIFFICULT` (in `frogbot_marker_touch` and `FrameAI` for looking and dodging, and in `VelocityForArrow` for turning in the air), `WAIT_GROUND`, `HIGH_ENOUGH`, `LOOKAHEAD`, `NO_LOOK`, `JUMP_LEDGE` in `AvoidHazards`, the target-holding rule for any description, and `NOTARGET_ENEMY`, which a `DIFFICULT` or `DM6_DOOR` link sets for `SetEnemy` and `check_sound`.
- One is a map's entities at run time, the train flag in `FrameAI`'s pre-think pass.
- The remaining seven serve one door on dm6, and [Table 9.3](#table-9-3) lists them.

Nearly a quarter of the map-data rows are about one door on one of three maps, written into general code. The waypoint files hold no travel times: those are computed ([§2.5](02-the-waypoint-graph.md#sec-2-5)).

###### Table 9.3 — One door, seven map-data rows {#table-9-3}

| Where | What it does about the door | Part of the bot | Explained in |
|---|---|---|---|
| `map_dm6` | records marker m41 as `dm6_door` | waypoint data | [§B.6](appendix-b-waypoint-format.md#sec-b-6) |
| `EvalGoal` | rejects a goal behind the shut door while an armed enemy is in view | goal choice | [§4.6](04-choosing-a-goal.md#sec-4-6) |
| `EvalPath` | refuses the door's marker while it is open, and `DM6_DOOR` links from the wrong side | route following | [§5.5](05-following-a-route.md#sec-5-5) |
| `frogbot_marker_touch` | starts the task of opening the door when the goal lies in zone 1 | route following | [§5.7](05-following-a-route.md#sec-5-7) |
| `EvalLook` | skips links that the door's state makes useless to look along | looking | [§6.3](06-looking-and-firing.md#sec-6-3) |
| `FrameAI`, SetMouse | aims at the shut door, and stops once it is open | aiming | [§6.4](06-looking-and-firing.md#sec-6-4) |
| `SetFireButton`, `SelectWeapon` | choose a weapon to shoot the door with | weapon choice and trigger | [§6.7](06-looking-and-firing.md#sec-6-7) |

*Each row is one of the 32 map-data rows. The table shows one fact about one level reaching into five parts of the bot.*

The count of rows understates how much hand-placed data there is. The three waypoint files, `map_dm4.qc`, `map_dm6.qc` and `map_ztndm3.qc`, are QuakeC functions of 13,436 tokens together, nearly half as large as all the code a bot runs each frame (28,735 tokens, [§9.5](#sec-9-5)).

**Tuned numbers decide what the bot wants, and when it acts.** [Chapter 4](04-choosing-a-goal.md) has 23 of the 92 tuned rows: the weapon ratings and ammunition desires in `UpdateWeapons`, the armor and health weights in `UpdateTotalDamage`, the enemy desires in the `goal_*` functions, and the 5-second offset in `EvalGoal`'s score ([§4.10](04-choosing-a-goal.md#sec-4-10)). The other 69 are spread over every stage, and most are periods, holds, timeouts, radii and probabilities: the think every 0.19 to 0.21 seconds, the 5-second waypoint timeout, the 3-second memory of a sighting, the 1,000-unit hearing radius, the 0.15-second hazard hold, the 84-unit landing clearance.

The rationale is rarely recoverable. The readme identifies skill 100 as the hardest noncheating skill; the 84-unit spawn radius and the 27-unit lift of a teleport destination come from id, without an explanation of their values. The 40-marker batch in `Calc_G_time_2` limits work per think, and we infer that the 600-second trace scale in `RocketAlert` need only reach a wall. Neither inference establishes why that exact number was chosen. Several comments restate a number without saying why. For the rest the rationale cannot be recovered from the code.

**One skill number scales looking, aiming and firing, the goal horizon and dodging.** `SetAttribs` (`botimp.qc`) turns the skill into ten fields by straight lines ([§1.5](01-one-server-frame.md#sec-1-5)). Seven of the eleven reads are on the look-aim-fire path: `.look_anywhere`, `.mouse_vel`, `.mouse_accel`, `.stop_turn_speed`, `.firing_reflex`, `.accuracy` and, above skill 100, `.cheat_aim` ([§6.9](06-looking-and-firing.md#sec-6-9)). The other four are `.lookahead_time`, read by `EvalGoal` and `EvalPath` as the time horizon of their scores, `.prediction_error` in `EvalGoal`'s respawn timing, and `.dodge_amount` in `FrameAI`'s dodge. Perception, route times, movement and hazard avoidance read no skill field: the same inputs to those routines are processed by the same rules at skills 0 and 200, though skill-dependent decisions upstream can change those inputs.

[Figure 9.1](#f41) follows one skill field from the entity to two decisions. The name `lookahead_time_` here is a shared working variable, not another field on the bot. `FrameAI` copies the current bot's horizon into it before the decision work.

###### Figure 9.1 — One skill field, two decision sites {#f41}

![SetAttribs writes the bot's lookahead time; FrameAI copies it to lookahead_time_, which EvalGoal and EvalPath read](/figures/f41_skill_horizon.svg)

*Data-flow schematic, not a call graph. Only the horizon is shown; other inputs and call paths are omitted.*

At skill 100 the horizon is 30 seconds. If an item's adjusted `goal_time` is 30 seconds or more, `EvalGoal` does not enter the score calculation. At 20 seconds, the score is its desire multiplied by `(30 - 20) / (20 + 5)`, or 0.4 times its desire. The 30 comes from skill, the 5 is tuned, and the arithmetic and comparison are general logic. A larger score still has to beat `best_score`; passing the horizon does not guarantee selection.

**General logic computes the routes, perceives, chooses and moves.** Route times are computed at load from the links' straight-line lengths and the server's speed limit (with a fixed 0.5-second teleporter edge), then by relaxation (`TravelTime`, `Calc_G_time_1`, `Calc_G_time_2`, [§2.6](02-the-waypoint-graph.md#sec-2-6)); four of [Chapter 2](02-the-waypoint-graph.md)'s seven general-logic rows run over map data. Half of perception is general logic, 12 of 24 rows, with line-of-sight traces and route-time distances in `BestEnemy` ([§3.9](03-noticing-an-enemy.md#sec-3-9)). Goal, link and weapon choice are general formulas over tuned inputs: desire over time in `EvalGoal`, direction and route-time terms in `EvalPath`, distance bands in `DesiredWeapon`. The emulated physics is general logic and derived constants together, 20 of [Chapter 7](07-moving-like-a-player.md)'s 29 rows, because Field copied the engine's friction, acceleration, air and water rules into QuakeC ([§7.9](07-moving-like-a-player.md#sec-7-9)); gaps and lava are judged by a simulated flight under the engine's gravity ([§8.6](08-avoiding-hazards.md#sec-8-6)).

The dm6 duel illustrates the same partition. It was traced by hand from the code and is not a recorded game. The route from m121 to m58 is chosen over links whose descriptions were placed by hand, `JUMP_LEDGE`, `HIGH_ENOUGH` and the refused `DM6_DOOR` link, with route times the code computed ([§5.11](05-following-a-route.md#sec-5-11)). Under the example's assumptions, the launcher and then the opponent are chosen by the tuned desire table over those times ([§4.9](04-choosing-a-goal.md#sec-4-9)). The jump onto m57 is pressed because the link is marked, and flown by the emulated physics ([§8.9](08-avoiding-hazards.md#sec-8-9), [§7.10](07-moving-like-a-player.md#sec-7-10)). The opponent is heard within a tuned 1,000 units ([§3.8](03-noticing-an-enemy.md#sec-3-8)), and the rocket's timing and error come from skill 100 through the emulated mouse ([§6.10](06-looking-and-firing.md#sec-6-10)).

## 9.4 Server options {#sec-9-4}

Twenty-two of the 296 distinct rows (7 per cent) are server options or effects reachable only with powerups enabled: nine in goal choice, five in looking and firing, three in perception, two in [Chapter 1](01-one-server-frame.md) and one each in [Chapter 2](02-the-waypoint-graph.md), [Chapter 7](07-moving-like-a-player.md) and [Chapter 8](08-avoiding-hazards.md). These rows are outside the default partition, not evidence that options leave the balance unchanged. Other option settings would require a separate count.

## 9.5 Whose code it is {#sec-9-5}

We compared each function on a bot's frame path with id's QuakeC token by token, after removing comments and layout. A function's tokens that survive in order from its id counterpart count as id's; tokens in lines Field marks as Zoid's capture-the-flag code count as third-party; the rest count as Field's. [Table 9.4](#table-9-4) groups those tokens by the chapter in which each function is explained. In a function classed *replaced*, where the comparison finds less than half of the text matching id's counterpart, the matcher also counts short common runs such as `self.x =`, so id's share there is an upper estimate; the lower figure counts id's text only in functions classed unchanged or modified.

The frame path here is every function whose stage in [Appendix C](appendix-c-function-index.md#table-c-1) is *frame*. It is read from the calls in the source and is not a measured execution trace. Touch and think functions identified only as engine callbacks, such as the explosion alerts and `teleport_touch`, are left out; adding those that the chapters explain gives 221 functions and 29,934 tokens, with a 74–79% Field estimate and [Chapter 5](05-following-a-route.md) at 62–65%. [Appendix C](appendix-c-function-index.md) also gives each function's lineage label, and [§C.2](appendix-c-function-index.md#sec-c-2) the rules and limits of the comparison.

[Figure 9.2](#f42) contrasts a replacement with an unchanged helper. The lineage label counts a whole function once; the token estimate can still credit matching text inside a replacement to id.

###### Figure 9.2 — Function labels versus token attribution {#f42}

![DropBackpack counts as one Field function but retains matching id text; crandom counts as one unchanged id function](/figures/f42_lineage_units.svg)

*Conceptual comparison of two recorded function labels; box sizes do not represent code length. The replacement's matching tokens enter only the upper estimate of id's share.*

###### Table 9.4 — Frame-path code by lineage and chapter, QuakeWorld build {#table-9-4}

| Explained in | Tokens | Field's | id's | CTF-marked |
| --- | ---: | ---: | ---: | ---: |
| [Chapter 1](01-one-server-frame.md) | 4,771 | 74–77% | 23–25% | 1% |
| [Chapter 2](02-the-waypoint-graph.md) | 860 | 100% | 0% | 0% |
| [Chapter 3](03-noticing-an-enemy.md) | 674 | 100% | 0% | 0% |
| [Chapter 4](04-choosing-a-goal.md) | 4,277 | 96–100% | 0–4% | 0% |
| [Chapter 5](05-following-a-route.md) | 2,725 | 57% | 43% | 0% |
| [Chapter 6](06-looking-and-firing.md) | 7,332 | 54–67% | 28–40% | 6% |
| [Chapter 7](07-moving-like-a-player.md) | 3,879 | 89–94% | 2–8% | 4% |
| [Chapter 8](08-avoiding-hazards.md) | 2,074 | 100% | 0% | 0% |
| Named once, no decision | 1,606 | 53–54% | 46–47% | 0% |
| Third-party, cut | 537 | 4% | 0% | 96% |
| **Total** | **28,735** | **73–78%** | **18–23%** | **4%** |

[Table 9.5](#table-9-5) counts functions rather than tokens. A long function and a tiny helper each count as one.

###### Table 9.5 — Frame-path functions by lineage, QuakeWorld build {#table-9-5}

| Explained in | Field's | Modified id | Unchanged id | Third-party | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Chapter 1](01-one-server-frame.md) | 6 | 12 | 6 | 0 | 24 |
| [Chapter 2](02-the-waypoint-graph.md) | 49 | 0 | 0 | 0 | 49 |
| [Chapter 3](03-noticing-an-enemy.md) | 6 | 0 | 0 | 0 | 6 |
| [Chapter 4](04-choosing-a-goal.md) | 38 | 0 | 0 | 0 | 38 |
| [Chapter 5](05-following-a-route.md) | 4 | 15 | 1 | 0 | 20 |
| [Chapter 6](06-looking-and-firing.md) | 14 | 14 | 8 | 0 | 36 |
| [Chapter 7](07-moving-like-a-player.md) | 8 | 1 | 0 | 0 | 9 |
| [Chapter 8](08-avoiding-hazards.md) | 8 | 0 | 0 | 0 | 8 |
| Named once, no decision | 10 | 1 | 0 | 0 | 11 |
| Third-party, cut | 1 | 0 | 0 | 6 | 7 |
| **Total** | **144** | **43** | **15** | **6** | **208** |

*Tokens are counted without comments or whitespace. Each function counts whole under one chapter in both tables, even if several chapters explain parts of it. So all 2,448 tokens of `FrameAI` stand under [Chapter 1](01-one-server-frame.md), and the rows do not measure how much code each behavior takes. A range runs from id's share counted only in unchanged and modified functions to id's share including replaced ones. "Named once, no decision" is messages and scoring such as `ClientObituary`; "third-party, cut" is the rune code and the hook's frame. A function on Field's capture-the-flag lines keeps its own label in [Table 9.5](#table-9-5). The NetQuake build gives 209 functions, 29,201 tokens, 74–79% Field's, 17–22% id's and 4% CTF-marked.*

Across both builds Field's share of the frame path lies between 73 and 79 per cent, id's surviving text between about 17 and 23 per cent, and lines marked as Zoid's CTF code are about 4 per cent. The bot's own decisions are Field's code throughout: perception, the waypoint graph's run-time lookups and hazard avoidance contain no id text, in goal choice id's text survives only in `DropBackpack`, which Field replaced, and every function in which the bot chooses a link, a look target, a weapon or the moment to fire is Field's.

id's text lies where the bot uses the game's own machinery as any player does: death, respawn and gibs in [Chapter 1](01-one-server-frame.md), doors, buttons and triggers in [Chapter 5](05-following-a-route.md), and weapons and damage in [Chapter 6](06-looking-and-firing.md). Field changed most of that too: only 15 of the 208 functions are id's unchanged, almost all animation frames and small helpers such as `crandom`.

The frame path is not the whole bot. The load stage of [Chapter 2](02-the-waypoint-graph.md) runs once per map and is off the frame path: 58 functions at the *load* stage and explained in [Chapter 2](02-the-waypoint-graph.md), with 21,842 tokens in the QuakeWorld build. `StartItem` and `trigger_teleport` are id's code as modified by Field; the others are Field's new or replacement functions. This excludes other map-spawn functions, callbacks, housekeeping and unused helpers. The three waypoint files account for 13,436 of those tokens.

Field's id base is id's QuakeC 1.06 (id Software, 1996), not one clean base per build. Frogbot Physics 0.00 (Field, 1998a), his first released code, ships id's 1.06 `player.qc` and `misc.qc` byte for byte, and the source read here carries 1.06's changes over 1.01 (id Software, 2012). But the text both builds share also carries QuakeWorld progs code, such as deathmatch 4's rules in `W_FireAxe` and `W_FireLightning`, `LightningHit` and `respawn`, so the NetQuake build is 1.06 with QuakeWorld code merged in, and the QuakeWorld build is the same text with a few QuakeWorld-only branches. Which QuakeWorld progs Field used cannot be identified from the sources in hand.

## 9.6 The competing answers, judged by the counts {#sec-9-6}

Before reading the chapters, a reader could expect any of four answers to the [book's question](00-introduction.md). Each now has a verdict.

**Clean layers**, each behavior in one cluster of functions with data flowing one way from perceiving to moving: *not supported*. Most functions belong to one stage and are explained in one chapter, so the stages can be told apart. But `FrameAI`, the longest function on the frame path, holds blocks of six of them, and decisive inputs cross from stage to stage. The dm6 door's seven map-data rows sit in goal choice, route following and looking and firing. A route link's `DIFFICULT` bit changes perception (`NOTARGET_ENEMY`), looking, dodging and air turning. A fast turn on the look path releases the movement key ([§6.5](06-looking-and-firing.md#sec-6-5)), and the hazard check runs before the think on the key the previous think chose ([§1.4](01-one-server-frame.md#sec-1-4)), so control does not flow one way.

**A tangle**, decisive branches spread across files that do not match responsibilities: *supported for files, not for behaviors*. Half the frame path by size is in id-named files, and 39 frame-path functions there have no id counterpart, among them the 26 `goal_*` desire functions in `items.qc`. But the 274 counted rows identify source locations, and each chapter's path closes on a short list of functions, so the behaviors are traceable once one ignores filenames.

**Data and constants**, decisive branches that mostly read hand-placed data or tuned literals: *supported for what the bot wants, when it acts and where it may go; rejected for how it routes, perceives and moves*. Map data and tuned constants are 124 of 274 rows, 45 per cent, or up to 53 per cent if the skill rows are counted with them ([§9.2](#sec-9-2)). They are more than half the rows in goal choice, route following and the waypoint graph. Without a waypoint file no bot loads, and seven map-data rows serve one door. But route costs are computed, half of perception's rows are general logic, and the movement is two-thirds engine rules and general logic, with no skill read.

**Mostly id's code**: *rejected*. The estimated Field share of the statically identified frame path is 73 to 79 per cent by tokens, and all of the bot's own decision-making is Field's code; id's text survives in the doors, weapons, damage and death that every player shares.

## 9.7 What must travel with the bot {#sec-9-7}

For a QuakeC programmer, the partition is also a packing list. To move the bot to a new map or a new mod, five groups of code and data go with it, besides the driver that runs them each frame (`StartFrame`, `FrameAI` and the client list in `lists.qc`).

1. **Waypoint data and its loader.** A waypoint file per supported map, made with the waypoint editor of the `MANUAL` build, and its entry in `LoadMarkers` (`marker.qc`) and `preprogs.src`. The editor's `SaveMarkers` prints QuakeC to the console; capture it (for example with `-condebug`), put it in the waypoint file, and recompile. Field's source notes say so plainly: "The map file must be in the compile list and be loaded in LoadMarkers (in marker.qc). You have to recompile." With the file come the loader, `TravelTime`, the route-time stages and the zone and goal lookups ([Chapter 2](02-the-waypoint-graph.md), [Appendix B](appendix-b-waypoint-format.md#sec-b-8)). The dm6-specific door handling does not automatically support doors on a new map; adapt it if needed.
2. **The desire table.** `UpdateWeapons` and `UpdateTotalDamage` (`botai.qc`), the `goal_*` functions in `items.qc` and `goal_client` in `client.qc`, with the goal numbers that the waypoint file and item setup assign ([Chapter 4](04-choosing-a-goal.md)). A mod with other weapons or items needs new ratings and desires, and the code gives no rule for choosing them.
3. **The skill formulas.** `SetAttribs` (`botimp.qc`) and the ten fields it sets; seven are read in `BestLook`, `SetMouse`, the turning block of `PlayerPostThink_apply`, the fire think and `SetFireButton`, and the other three fields fill four rows, two in `EvalGoal` and one each in `EvalPath` and the dodge in `FrameAI`; `EvalGoal2` and `UpdateGoal` reuse `EvalGoal`'s horizon and add no row ([§1.5](01-one-server-frame.md#sec-1-5), [§6.9](06-looking-and-firing.md#sec-6-9)).
4. **The physics emulation and its engine constants.** `botphys.qc`, the passes of `FrameAI` around the engine's move, `PlayerPreThink_apply` and `PlayerPostThink_apply`, and the products `StartFrame` prepares ([Chapter 7](07-moving-like-a-player.md)). Several engine values are written as literals, among them gravity 800, stop speed 100, the jump speed 270, the air limit 30 and the player's box, so a server or mod that changes them leaves the bot moving by the old rules ([§7.9](07-moving-like-a-player.md#sec-7-9)). The hazard simulation depends on the same values ([Chapter 8](08-avoiding-hazards.md)).
5. **The builtin and message wrappers.** Field's `sound` (`botai.qc`), which also feeds the bot's hearing, and `remove`, `stuffcmd`, `sprint` and `bprint` (`defs.qc`). `sound`, `remove` and `stuffcmd` call renamed builtins; `remove` takes `self`, `stuffcmd` uses `msg_entity` and checks `FL_PLAYER`. `sprint` checks the player and message level and writes `MSG_PRINT` via `WriteByte` and `WriteString`; `bprint` finds players and calls `sprint`. Convert the target mod's calls accordingly. Set `msg_entity` to the intended sound source before `sound`: a stale value can misattribute sound and hearing, and bypassing the wrapper omits hearing ([§3.6](03-noticing-an-enemy.md#sec-3-6)).

## 9.8 Changing the Frogbot: three worked changes {#sec-9-8}

Here are three changes taken from requirement to test: supporting a new map, changing what the bot wants, and moving it into another mod. We built and ran the first two on MVDSV 0.35, a modern QuakeWorld server (QW-Group, 2022), with two bots at skill 100 and no human, on maps whose levels we have. Those runs show that the pieces connect. They do not show that the bot plays well, or what a 1998 server would do. The third is a plan, checked against a port that other people made.

### Support a new map {#change-map}

*Requirement: bots join and play on ztndm5.* No bot logic changes. Take the published file for the map and strip any guard lines ([§B.9](appendix-b-waypoint-format.md#sec-b-9)), or write one by the steps of [§B.8](appendix-b-waypoint-format.md#sec-b-8). Then declare `map_ztndm5` in `marker.qc`, give `LoadMarkers` a branch for it, add the name to `InvalidMap`'s message and list the file in `preprogs.src`.

Everything in the file hangs on marker numbers, and those depend on how many of the level's own entities joined the queue first ([§B.2](appendix-b-waypoint-format.md#sec-b-2)). A revised level shifts them, and so does a mod whose spawn functions call `AddToQue` once more or once less. The code offers a check: `LoadMarkers` stores the count in `item_marker_index` before it calls the map function. If the file refers to its last waypoint, that count must equal the file's highest marker number minus its number of `N` calls. For ztndm5 that is 72 − 35 = 37, and the server counted 37.

With the published files added, two bots kept choosing goals for a minute in each of four runs on ztndm5 and four on ztndm1. Without its file, ztndm5 got no bots. When we queued one extra entity before the level's own, the server stopped on both maps with a `NULL function` error in `EvalGoal`, before any bot had a goal.

Other mistakes are quieter. A zone whose members cannot all reach each other gives wrong route times ([§2.7](02-the-waypoint-graph.md#sec-2-7)), a bot has no test that would make it jump up an unmarked ledge, and a door like dm6's needs new code. The change is wrong if the counts differ, if the `zone_reach.py` script reports a member you expected bots to reach, or if a bot keeps retrying one link ([Chapter 5](05-following-a-route.md#practical-meaning)).

### Change what the bot wants {#change-priority}

*Requirement: value the megahealth more.* The smallest edit is in its desire function. From `items.qc`:

```c
void() goal_health2 =
{
    goal_desire = self.desire_health2;
};
```

Return twice that value. Nothing else reads `.desire_health2`, so no other price moves. Weapons are less isolated: `UpdateWeapons` derives the lightning gun's desire from the rocket launcher's, and the rockets' too once the bot holds the launcher. Avoid tuning `.firepower` or `.total_damage` to change a price, because they also decide whether the bot hunts its enemy ([the enemy, §4.4](04-choosing-a-goal.md#the-enemy)).

Predict the effect before you run it. A fresh bot prices the megahealth at 100 and the launcher at 180 ([§4.9](04-choosing-a-goal.md#sec-4-9)). By [the score in §4.1](04-choosing-a-goal.md#the-score) at skill 100, a launcher 10 seconds away scores 240. The megahealth used to beat it only from closer than 5.3 seconds; at twice the desire it wins from closer than 10.9. That leaves out goals fetched on the way and the penalty for an item a stronger enemy will reach first.

On ztndm3 the logged desire of a bot with 100 health and no armor rose from 100 to 200, less that penalty where it applied. The megahealth was the goal in 82 of 877 choices, against 51 of 893 before, over 16 one-minute games of each build. A repeat with 8 games of each gave 37 of 451 against 22 of 456. So the bot wants it more. Whether it wins more is untested.

Two limits stay. An item without a goal number is never wanted, and a megahealth that has been taken is not priced until its owner's extra health has worn off ([§4.5](04-choosing-a-goal.md#sec-4-5)). To test your own change, log `goal_desire` and `goal_time` inside `EvalGoal`; `UpdateGoal` later clears the winner's saved desire. The change is wrong if any other item's desire moves for the same inventories.

### Port the bot into another mod {#change-port}

*Requirement: bots in a mod played in rounds.* This plan is illustrative; we did not build it. A documented case exists. Frogbot Clan Arena joined the Frogbot to such a mod, and its version 0.83 of June 1999 moved it from 0.12c, the release this book reads, to 0.13 (McChesney, 1999).

First choose which source tree is the base. Clan Arena kept the Frogbot's and added the mod. In its 0.92kt source the round system has its own file, `arena.qc`, the largest one added, while the files for the client list, marker loading, route fields and route lookup are still 0.13's, byte for byte (ParboiL, 2002). We recommend the same direction, because the Frogbot's changes run through most of id's files, whereas a round system is mostly its own code. The other way, you carry everything in [§9.7](#sec-9-7) into the mod. Either way, [Table 9.6](#table-9-6) lists where the mod's code must learn about bots.

###### Table 9.6 — What a mod must do differently for bots {#table-9-6}

| When the mod… | For bots it must… | Otherwise |
|---|---|---|
| finds players by the class name `player` | walk `first_client` and `.next`; a bot's class name is `frogbot` | bots are left out of rounds and counts |
| adds code to `PlayerPreThink` or `PlayerPostThink` | put it in `PlayerPreThink_apply` or `PlayerPostThink_apply` | it runs for humans only |
| tests in a touch function for a player | test `.client_` | bots cannot use the object |
| sets health or armor | call `UpdateTotalDamage` | the bot decides on old values |
| gives weapons or ammunition | set `UPDATE_WEAPONS` in the player's `.state` | the same |
| adds an item | supply the five parts listed in [Chapter 4](04-choosing-a-goal.md#practical-meaning) | the item is never a goal |
| adds or alters a weapon | extend `UpdateWeapons` and `DesiredWeapon`, and check the literals in the aiming code ([Chapter 6](06-looking-and-firing.md#practical-meaning)) | it is ignored, or aimed by the old numbers |

*Derived from the source. Sound and message calls also need converting ([§9.7](#sec-9-7)).*

Expect trouble where players come and go. Clan Arena's notes for versions 0.81 and 0.82, before that move, list these among the bugs fixed or attempted: "Bots still adding to team & showing up on scoreboard even after removed", "Scoreboard getting mixed up" and "Quakeworld crashing when adding too many bots" (McChesney, 1999). They do not give causes.

The engine is part of the port too. On DarkPlaces the unmodified NetQuake build never finished loading ztndm3. `LSQ` loops until `floor(que_size * 0.02) * 50` equals `que_size`, and there 150 × 0.02 came out just under 3. We infer that this engine calculates in double precision, where the single-precision 0.02 is slightly too small. Dividing by 50 instead let the load finish; we ran no bots there. An engine that moves bots as clients removes the movement code altogether ([§9.9](#sec-9-9)).

So test in this order. Run the unmodified Frogbot on your server. Add the mod's code and play it with humans only. Then run two bots through several rounds with no human, remove one, and compare the mod's count of living players with a walk of `first_client`. The port is wrong if those counts differ, if a bot keeps a goal or an enemy that has left, or if a human and a bot given the same damage and items end with different health or weapons.

## What this means in practice {#practical-meaning}

The bot's skill is not hidden in one place, so the kind of input tells you where to work. To change where it goes or how it takes a hard connection, edit the waypoint file. To change what it goes for, edit the prices. To change how well it aims and how quickly it fires, start with the skill setting, though more is not better in every respect. To change how it moves, you have to change a copy of the engine's rules, and in an engine that can run bots as players you would drop that copy, as KTX did.

Do not read the counts as a ranking. Whether a map has a waypoint file is one entry out of 274, yet without that file there is no bot. To find out which kind of input matters most in a game, change one kind at a time and play the versions against each other. We have not done that.

If you write QuakeC, [§9.8](#sec-9-8) takes three changes from requirement to test: a new map, a new price and a new mod. [§9.7](#sec-9-7) lists what has to travel with the bot.

## 9.9 Frogbot 0.13 and the bots of today {#sec-9-9}

In 0.13 the partition moves further from the skill setting. In its `SetAttribs` a skill from 0 to 20 reaches only the firing interval, the accuracy and, above 10, a fast-aim fraction; a fixed `smartness` sets the other fields at the values 0.12c gives skill 100 ([§1.10](01-one-server-frame.md#sec-1-10)); a `JUMP_LEDGE` link now also forbids dodging ([§8.12](08-avoiding-hazards.md#sec-8-12)). Today's bots descend from 0.13 through Frogbot Clan Arena and KTX's C translation ([§A.4](appendix-a-release-history.md#sec-a-4)). KTX keeps the map data, a hand-made waypoint file for each supported map, and drops the movement emulation: its bots are clients that the server's own player physics moves. Of the partition this chapter reports, the hand-placed part survived and the part that copies the engine did not.
