---
title: "Appendix C — File and function index"
weight: 930
---

*You have a function or a file name. Which chapter explains it, and whose code is it?*

If you have a function's name, look it up in the alphabetical list in [§C.6](#sec-c-6). If you have a file, find it in [Table C.3](#table-c-3), follow its link, and read across the function's row. For the waypoint code, [§C.7](#sec-c-7) says who calls each function, [§C.8](#sec-c-8) does the same for noticing an enemy, [§C.9](#sec-c-9) for choosing a goal, [§C.10](#sec-c-10) for following a route, [§C.11](#sec-c-11) for looking, aiming and firing, [§C.12](#sec-c-12) for moving and [§C.13](#sec-c-13) for avoiding hazards. The index has 364 functions, every one that this book names and that the Frogbot's source defines. Each has one place that explains it and one lineage label.

## C.1 How to read a row {#sec-c-1}

**Lines** are line numbers in the 0.12c source files, from the first line of the definition to its closing brace.

**Stage** says when the function runs, in the words of [Table C.1](#table-c-1). It comes from the source's call graph, so it is coarser than the stage columns in the chapters, which name the pass or the event.

###### Table C.1 — The stages {#table-c-1}

| Stage | When the function runs |
|---|---|
| frame | During play, on a path that `StartFrame` or `FrogbotPostPhysics` can reach for a bot. This includes a hit, a death and a respawn. |
| callback | When the engine calls it, as a touch, a think, a blocked move or an animation frame that a bot's actions can set off. |
| connect | When a player or a bot joins or leaves, and in the housekeeping the server does about once a second. |
| load | While the map loads. |
| human | For human clients only, such as commands and cameras. |
| never called | Compiled, but no code or waypoint file calls it. |
| editor | In the `MANUAL` build's waypoint editor only. |

*The path is read from the calls in the source, not from a running game. It includes some functions that a bot may never reach on dm4, dm6 or ztndm3, such as those of traps the maps may not have.*

**Explained in** links to the section to read first. For 273 of the functions it lies in the chapter whose subject they belong to. Fourteen that print messages or keep the score are explained in [§C.3](#sec-c-3). The other 77 are named along the way, as callers, item code or commands, and the link leads to the section that says most about them, sometimes in a single sentence. A link to a whole chapter means that no one section covers the function.

Six small functions belong to code that [Chapter 1](01-one-server-frame.md) covers without giving their names: `DeathBubbles`, part of dying under water, and the rune and hook code in `DropRune`, `Do_DropRune`, `RegenerationSound`, `HasteSound` and `player_chain1`.

Thirteen more are named only by a pattern, so search the chapter for the pattern: `player_die*` in [§1.6](01-one-server-frame.md#sec-1-6), and `lose_artifact_*` and the weapon desires ending in *2*, such as `goal_supershotgun2`, in [§4.4](04-choosing-a-goal.md#sec-4-4).

A few long functions are explained in parts. `FrameAI` is introduced in [§1.4](01-one-server-frame.md#sec-1-4), but its blocks are explained where their decisions belong: noticing an enemy in [§3.4](03-noticing-an-enemy.md#sec-3-4), the goal in [§4.1](04-choosing-a-goal.md#sec-4-1), the route and arrow in [§5.1](05-following-a-route.md#sec-5-1) and [§5.8](05-following-a-route.md#sec-5-8), aim, weapon and fire in [§6.4](06-looking-and-firing.md#sec-6-4), [§6.6](06-looking-and-firing.md#sec-6-6) and [§6.7](06-looking-and-firing.md#sec-6-7), movement in [§7.1](07-moving-like-a-player.md#sec-7-1) and hazards in [§8.1](08-avoiding-hazards.md#sec-8-1). The turning in `PlayerPostThink_apply` is in [§6.5](06-looking-and-firing.md#sec-6-5), and the turn toward an attacker in `T_Damage` is in [§3.7](03-noticing-an-enemy.md#sec-3-7).

**Lineage** says whose code the function is, by the rules of [§C.2](#sec-c-2). Where the two builds differ, the row gives the QuakeWorld build's lines, stage and label, as the chapters do, and a note under the table gives the NetQuake label.

The index leaves out engine builtins such as `traceline`, functions that exist only in 0.13, and functions of id's that the Frogbot does not define, such as `WaterMove`.

## C.2 How the labels were measured {#sec-c-2}

A program compared each function with id's QuakeC. It resolved the preprocessor branches for one build at a time, removed comments and white space, and cut each function into tokens: names, numbers, strings and operators. It then matched the function to id's function of the same name, ignoring the endings such as `_apply` that Field added, in two sources, id's QuakeC 1.06 (id Software, 1996) and the QuakeWorld QuakeC that id released under the GPL in December 1999 (id Software, 1999), and kept the closer match. Similarity is twice the number of tokens that match in order, divided by the length of both versions together. It is 1 for identical code and 0 for nothing in common. [Table C.2](#table-c-2) turns that number into a label.

###### Table C.2 — From similarity to label {#table-c-2}

| Label | Class | Rule |
|---|---|---|
| id's code | unchanged | Every token is the same. |
| id's code as modified by Field | modified | Similarity of at least 0.5. Also a body of id's that Field renamed or moved, found by a similarity of at least 0.7 when both versions have 40 tokens or more. |
| Field's code | replaced | id has a function of that name, but similarity is below 0.5. |
| Field's code | new | id has no counterpart. |
| third-party code | third-party | The function belongs to a third-party file or sits inside lines that Field marks as someone else's, and matches no function of id's at 0.5 or more. |

The same words describe whole files in [Table C.3](#table-c-3). There, *modified* means that at least half of the file's tokens are id's surviving text, and *replaced* means fewer than half. What the labels add up to over a bot's frame is in [§9.5](09-logic-data-and-constants.md#sec-9-5).

The labels have limits.

- **Similarity measures shared text, not authorship.** Short runs such as `self.x =` match by chance, so in a function labeled *Field's code* some of the matching tokens are coincidence, and the matching share is an upper estimate of what survives of id's.
- **The thresholds are conventions.** `FireBullets` scores 0.51 in the NetQuake build and 0.47 in the QuakeWorld build, and so changes label between them. Read a label near the line as "about half".
- **A name can mislead.** `door_use` matches id's `door_use` at only 0.24, but it matches id's `door_fire` at 0.75, because Field moved that body into it. The comparison catches such a move only when most of the text survived.
- **Third-party labels rest on Field's own marks.** The original capture-the-flag, camera and hook sources were not available to compare, so the line between their authors' text and Field's inside those marks is untested.
- **One of the two bases is a stand-in.** Which QuakeWorld QuakeC Field worked from is not known. The comparison uses the only release available.

## C.3 Messages and scores {#sec-c-3}

Fourteen functions print messages, announce names or keep the score. None of them changes a decision a bot makes, so no chapter walks through them.

**Wrappers.** Field put his own functions in front of several builtins. `remove` takes no argument and removes `self`. `stuffcmd` sends a console command to the player in `msg_entity`, and `sprint` prints a line to that player if the player's message level allows it. Both first test `FL_PLAYER`, which a bot does not have, so nothing is sent to a bot. `bprint` finds every human player and calls `sprint` for each, and `bprint_ftos` does the same for a number. [§9.7](09-logic-data-and-constants.md#sec-9-7) says what a port to another mod must do about them.

**Names.** A human's name is a string, but a bot's is packed into numbers, up to three characters in each of five fields. `print_block` writes the characters of one such number, `WriteName_apply` writes the five in turn, and `WriteName` chooses between the packed name and the string. `sprint_netname` and `bprint_netname` print a name to one player or to all. `SetColorName` sends a bot's name and colors to the clients' scoreboards.

**Scores.** `ClientObituary` prints the death message and adjusts the frag counts. `UpdateFrags` ends the level if the frag limit is reached, and sends a bot's new score to every client. `NextLevel` ends the level by scheduling the map change.

## C.4 The files {#sec-c-4}

[Table C.3](#table-c-3) lists the 32 source files that `preprogs.src` compiles, in alphabetical order, with the table that indexes each. A file with no table holds no function that the book names. The classes are those of [§C.2](#sec-c-2), applied to a whole file. A class describes a file, not each function in it: `items.qc` counts as replaced, yet its spawn functions are id's code as modified by Field.

###### Table C.3 — The source files and how much of each is id's {#table-c-3}

| File | Functions | QuakeWorld class | id share | NetQuake class | id share |
|---|---|---|---:|---|---:|
| `botai.qc` | 23, [Table C.4](#table-c-4) | new | – | new | – |
| `botimp.qc` | 17, [Table C.5](#table-c-5) | new | – | new | – |
| `botphys.qc` | 6, [Table C.6](#table-c-6) | new | – | new | – |
| `botthink.qc` | 4, [Table C.7](#table-c-7) | new | – | new | – |
| `botutil.qc` | 8, [Table C.8](#table-c-8) | new | – | new | – |
| `buttons.qc` | 3, [Table C.9](#table-c-9) | modified | 70% | modified | 70% |
| `client.qc` | 22, [Table C.10](#table-c-10) | replaced | 38% | replaced | 31% |
| `combat.qc` | 4, [Table C.11](#table-c-11) | modified | 51% | replaced | 48% |
| `defs.qc` | 5, [Table C.12](#table-c-12) | replaced | 28% | replaced | 27% |
| `doors.qc` | 7, [Table C.13](#table-c-13) | modified | 65% | modified | 65% |
| `hook.qc` | none | third-party | – | third-party | – |
| `items.qc` | 58, [Table C.14](#table-c-14) | replaced | 48% | replaced | 44% |
| `kascam.qc` | none | not compiled | – | third-party | – |
| `lists.qc` | 7, [Table C.15](#table-c-15) | new | – | new | – |
| `map_dm4.qc` | 1, [Table C.16](#table-c-16) | new | – | new | – |
| `map_dm6.qc` | 1, [Table C.17](#table-c-17) | new | – | new | – |
| `map_ztndm3.qc` | 1, [Table C.18](#table-c-18) | new | – | new | – |
| `marker.qc` | 109, [Table C.19](#table-c-19) | new | – | new | – |
| `match.qc` | 1, [Table C.21](#table-c-21) | new | – | new | – |
| `mathutil.qc` | 1, [Table C.22](#table-c-22) | not compiled | – | new | – |
| `misc.qc` | 2, [Table C.23](#table-c-23) | modified | 90% | modified | 75% |
| `names.qc` | 5, [Table C.24](#table-c-24) | new | – | new | – |
| `observ.qc` | 1, [Table C.25](#table-c-25) | third-party | – | third-party | – |
| `plats.qc` | 5, [Table C.26](#table-c-26) | modified | 75% | modified | 74% |
| `player.qc` | 27, [Table C.27](#table-c-27) | modified | 82% | modified | 79% |
| `server.qc` | none | modified | 94% | modified | 94% |
| `subs.qc` | 2, [Table C.28](#table-c-28) | modified | 83% | modified | 87% |
| `teamplay.qc` | none | third-party | – | third-party | – |
| `triggers.qc` | 18, [Table C.29](#table-c-29) | modified | 69% | modified | 69% |
| `version.qc` | none | new | – | new | – |
| `weapons.qc` | 23, [Table C.30](#table-c-30) | replaced | 42% | modified | 52% |
| `world.qc` | 3, [Table C.31](#table-c-31) | modified | 72% | modified | 51% |

*The id share is the part of a file's tokens, after the build's preprocessor branches are resolved, that survive in order from id's file of the same name. A dash means that id has no such file. `server.qc` is compared with QuakeWorld's file in both builds, because id's 1.06 has none.*

## C.5 The index {#sec-c-5}

The files are in alphabetical order, and the functions of a file are in line order.

### C.5.1 `botai.qc` {#sec-c-5-1}

[Table C.4](#table-c-4) lists 23 functions. The file is Field's own and has no id counterpart.

###### Table C.4 — The functions of `botai.qc` {#table-c-4}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `EvalLook` | 30–57 | frame | [§6.3](06-looking-and-firing.md#sec-6-3) | Field's code |
| `check_sound` | 65–86 | frame | [§3.6](03-noticing-an-enemy.md#sec-3-6) | Field's code |
| `sound` | 94–99 | frame | [§3.6](03-noticing-an-enemy.md#sec-3-6) | Field's code |
| `BestEnemy` | 107–164 | frame | [§3.3](03-noticing-an-enemy.md#sec-3-3) | Field's code |
| `EvalGoal` | 172–235 | frame | [§4.5](04-choosing-a-goal.md#sec-4-5) | Field's code |
| `EvalGoal2` | 243–295 | frame | [§4.7](04-choosing-a-goal.md#sec-4-7) | Field's code |
| `UpdateGoal` | 303–540 | frame | [§4.3](04-choosing-a-goal.md#sec-4-3) | Field's code |
| `UpdateGoalEntity` | 548–557 | callback | [§4.8](04-choosing-a-goal.md#sec-4-8) | Field's code |
| `UpdateTotalDamage` | 565–657 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `UpdateWeapons` | 665–804 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `EvalPath` | 812–893 | frame | [§5.5](05-following-a-route.md#sec-5-5) | Field's code |
| `frogbot_marker_touch` | 901–1099 | frame | [§5.4](05-following-a-route.md#sec-5-4) | Field's code |
| `BestLook` | 1107–1188 | frame | [§6.3](06-looking-and-firing.md#sec-6-3) | Field's code |
| `SetFireButton` | 1196–1389 | frame | [§6.7](06-looking-and-firing.md#sec-6-7) | Field's code |
| `RocketSafe` | 1397–1421 | frame | [§6.6](06-looking-and-firing.md#sec-6-6) | Field's code |
| `DesiredWeapon` | 1429–1534 | frame | [§6.6](06-looking-and-firing.md#sec-6-6) | Field's code |
| `CheckNewWeapon` | 1542–1563 | frame | [§6.6](06-looking-and-firing.md#sec-6-6) | Field's code |
| `SelectWeapon` | 1571–1592 | frame | [§6.6](06-looking-and-firing.md#sec-6-6) | Field's code |
| `ExplodeAlert` | 1600–1629 | callback | [§5.6](05-following-a-route.md#sec-5-6) | Field's code |
| `GrenadeAlert2` | 1631–1636 | callback | [§5.6](05-following-a-route.md#sec-5-6) | Field's code |
| `GrenadeAlert1` | 1638–1643 | callback | [§5.6](05-following-a-route.md#sec-5-6) | Field's code |
| `RocketAlert` | 1645–1654 | callback | [§5.6](05-following-a-route.md#sec-5-6) | Field's code |
| `FrameAI` | 1662–2347 | frame | [§1.4](01-one-server-frame.md#sec-1-4) | Field's code |

### C.5.2 `botimp.qc` {#sec-c-5-2}

[Table C.5](#table-c-5) lists 17 functions. The file is Field's own and has no id counterpart.

###### Table C.5 — The functions of `botimp.qc` {#table-c-5}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `SetAttribs` | 32–68 | connect | [§1.5](01-one-server-frame.md#sec-1-5) | Field's code |
| `InitParameters` | 102–212 | load | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `SaveFrogbot` | 311–331 | connect | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `LoadFrogbot` | 339–413 | connect | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `CheckParameters` | 421–558 | connect | [§1.9](01-one-server-frame.md#sec-1-9) | Field's code |
| `SpawnBot` | 696–712 | connect | [§1.7](01-one-server-frame.md#sec-1-7) | Field's code |
| `AddRandomBot` | 720–742 | connect | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `AddBot` | 776–870 | connect | [§1.7](01-one-server-frame.md#sec-1-7) | Field's code |
| `AddBots` | 878–889 | human | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `RemoveBot` | 913–946 | connect | [§1.6](01-one-server-frame.md#sec-1-6) | Field's code |
| `AutoRemoveBot` | 948–954 | human | [§1.9](01-one-server-frame.md#sec-1-9) | Field's code |
| `RemoveAllBots` | 956–961 | human | [§1.9](01-one-server-frame.md#sec-1-9) | Field's code |
| `BecomeBot` | 969–1024 | human | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `ToggleFrogbot` | 1063–1069 | human | [§1.9](01-one-server-frame.md#sec-1-9) | Field's code |
| `SetImpulses1` | 1365–1415 | human | [§1.9](01-one-server-frame.md#sec-1-9) | Field's code |
| `SetImpulses2` | 1417–1457 | human | [§1.9](01-one-server-frame.md#sec-1-9) | Field's code |
| `ImpulseCommands` | 1465–1696 | human | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |

### C.5.3 `botphys.qc` {#sec-c-5-3}

[Table C.6](#table-c-6) lists 6 functions. The file is Field's own and has no id counterpart.

###### Table C.6 — The functions of `botphys.qc` {#table-c-6}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `obstruction` | 9–66 | frame | [§7.8](07-moving-like-a-player.md#sec-7-8) | Field's code |
| `VelocityForArrow` | 76–243 | frame | [§7.5](07-moving-like-a-player.md#sec-7-5) | Field's code |
| `DoubleFriction` | 252–266 | frame | [§7.4](07-moving-like-a-player.md#sec-7-4) | Field's code |
| `DoFriction` | 275–324 | frame | [§7.4](07-moving-like-a-player.md#sec-7-4) | Field's code |
| `thud_touch` | 333–339 | callback | [§7.3](07-moving-like-a-player.md#sec-7-3) | Field's code |
| `FrogbotPostPhysics` | 347–426 | frame | [§7.3](07-moving-like-a-player.md#sec-7-3) | Field's code |

*Only the NetQuake build compiles `DoubleFriction`.*

### C.5.4 `botthink.qc` {#sec-c-5-4}

[Table C.7](#table-c-7) lists 4 functions. The file is Field's own and has no id counterpart.

###### Table C.7 — The functions of `botthink.qc` {#table-c-7}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `NewVelocityForArrow` | 19–28 | frame | [§8.4](08-avoiding-hazards.md#sec-8-4) | Field's code |
| `AvoidHazards` | 36–207 | frame | [§8.3](08-avoiding-hazards.md#sec-8-3) | Field's code |
| `AvoidEdge` | 215–230 | frame | [§8.7](08-avoiding-hazards.md#sec-8-7) | Field's code |
| `RunAlongEdge` | 238–276 | frame | [§8.7](08-avoiding-hazards.md#sec-8-7) | Field's code |

### C.5.5 `botutil.qc` {#sec-c-5-5}

[Table C.8](#table-c-8) lists 8 functions. The file is Field's own and has no id counterpart.

###### Table C.8 — The functions of `botutil.qc` {#table-c-8}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `BestArrowForDirection` | 8–74 | frame | [§5.8](05-following-a-route.md#sec-5-8) | Field's code |
| `NonTeleport` | 82–94 | frame | [§3.5](03-noticing-an-enemy.md#sec-3-5) | Field's code |
| `Visible_360` | 102–126 | frame | [§3.5](03-noticing-an-enemy.md#sec-3-5) | Field's code |
| `Visible_infront` | 135–168 | frame | [§3.5](03-noticing-an-enemy.md#sec-3-5) | Field's code |
| `FallSpot` | 176–215 | frame | [§8.5](08-avoiding-hazards.md#sec-8-5) | Field's code |
| `TestTopBlock` | 223–276 | frame | [§8.6](08-avoiding-hazards.md#sec-8-6) | Field's code |
| `TestBottomBlock` | 284–337 | frame | [§8.6](08-avoiding-hazards.md#sec-8-6) | Field's code |
| `CanJumpOver` | 345–452 | frame | [§8.6](08-avoiding-hazards.md#sec-8-6) | Field's code |

### C.5.6 `buttons.qc` {#sec-c-5-6}

[Table C.9](#table-c-9) lists 3 functions. In the QuakeWorld build 70% of the file's tokens are id's surviving text.

###### Table C.9 — The functions of `buttons.qc` {#table-c-9}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `button_fire` | 37–52 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `button_killed` | 66–72 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `func_button` | 90–163 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | id's code as modified by Field |

### C.5.7 `client.qc` {#sec-c-5-7}

[Table C.10](#table-c-10) lists 22 functions. In the QuakeWorld build 38% of the file's tokens are id's surviving text.

###### Table C.10 — The functions of `client.qc` {#table-c-10}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `ResetItems` | 115–143 | frame | [§1.6](01-one-server-frame.md#sec-1-6) | Field's code |
| `NewItems` | 145–210 | frame | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `trigger_changelevel` | 354–362 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | id's code as modified by Field |
| `respawn` | 376–382 | frame | [§1.6](01-one-server-frame.md#sec-1-6) | id's code as modified by Field |
| `ClientKill` | 392–405 | frame | [§1.6](01-one-server-frame.md#sec-1-6) | id's code as modified by Field |
| `ForceGib` | 413–428 | connect | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `SelectSpawnPoint` | 497–553 | frame | [§1.2](01-one-server-frame.md#sec-1-2) | id's code as modified by Field |
| `PutClientInServer` | 562–670 | frame | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `info_player_deathmatch` | 707–744 | load | [§2.3](02-the-waypoint-graph.md#sec-2-3) | Field's code |
| `NextLevel` | 763–773 | frame | [§C.3](#sec-c-3) | Field's code |
| `PlayerDeathThink` | 777–806 | frame | [§1.6](01-one-server-frame.md#sec-1-6) | id's code as modified by Field |
| `PlayerPreThink_apply` | 815–1062 | frame | [§7.7](07-moving-like-a-player.md#sec-7-7) | Field's code |
| `PlayerPreThink` | 1064–1096 | human | [§1.4](01-one-server-frame.md#sec-1-4) | Field's code |
| `PlayerPostThink_apply` | 1105–1413 | frame | [§7.8](07-moving-like-a-player.md#sec-7-8) | Field's code |
| `PlayerPostThink` | 1415–1448 | human | [§1.4](01-one-server-frame.md#sec-1-4) | Field's code |
| `LoadPlayer_apply` | 1457–1499 | human | [§2.4](02-the-waypoint-graph.md#sec-2-4) | Field's code |
| `goal_client` | 1513–1523 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `goal_client6` | 1525–1533 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `ClientConnect_apply` | 1535–1562 | connect | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `ClientConnect` | 1564–1643 | connect | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `ClientDisconnect` | 1652–1693 | connect | [§1.6](01-one-server-frame.md#sec-1-6) | Field's code |
| `ClientObituary` | 1702–1949 | frame | [§C.3](#sec-c-3) | id's code as modified by Field |

*`ResetItems`, `NewItems`, `info_player_deathmatch` and `PlayerPreThink_apply` contain lines that Field marks as CTF code. `ClientConnect_apply` and `ClientDisconnect` contain lines that Field marks as KasCam code.*

### C.5.8 `combat.qc` {#sec-c-5-8}

[Table C.11](#table-c-11) lists 4 functions. In the QuakeWorld build 51% of the file's tokens are id's surviving text.

###### Table C.11 — The functions of `combat.qc` {#table-c-11}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `CanDamage` | 14–33 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `TeamArmorDam` | 43–51 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | Field's code |
| `T_Damage` | 61–239 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | Field's code |
| `T_RadiusDamage` | 247–300 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | Field's code |

### C.5.9 `defs.qc` {#sec-c-5-9}

[Table C.12](#table-c-12) lists 5 functions. In the QuakeWorld build 28% of the file's tokens are id's surviving text.

###### Table C.12 — The functions of `defs.qc` {#table-c-12}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `remove` | 1167–1170 | callback | [§C.3](#sec-c-3) | Field's code |
| `stuffcmd` | 1183–1187 | frame | [§C.3](#sec-c-3) | Field's code |
| `sprint` | 1297–1316 | frame | [§C.3](#sec-c-3) | Field's code |
| `bprint` | 1318–1328 | frame | [§C.3](#sec-c-3) | Field's code |
| `bprint_ftos` | 1331–1335 | connect | [§C.3](#sec-c-3) | Field's code |

### C.5.10 `doors.qc` {#sec-c-5-10}

[Table C.13](#table-c-13) lists 7 functions. In the QuakeWorld build 65% of the file's tokens are id's surviving text.

###### Table C.13 — The functions of `doors.qc` {#table-c-13}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `door_go_down` | 66–79 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `door_go_up` | 81–99 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `door_use` | 127–152 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `door_killed` | 174–180 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `func_door` | 323–451 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | id's code as modified by Field |
| `fd_secret_use` | 476–502 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `func_door_secret` | 635–727 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | id's code as modified by Field |

### C.5.11 `items.qc` {#sec-c-5-11}

[Table C.14](#table-c-14) lists 58 functions. In the QuakeWorld build 48% of the file's tokens are id's surviving text.

###### Table C.14 — The functions of `items.qc` {#table-c-14}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `SUB_regen` | 42–48 | callback | [§2.8](02-the-waypoint-graph.md#sec-2-8) | id's code as modified by Field |
| `goal_NULL` | 50–53 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `PlaceItem` | 62–99 | load | [§2.3](02-the-waypoint-graph.md#sec-2-3) | Field's code |
| `StartItem` | 108–115 | load | [§2.3](02-the-waypoint-graph.md#sec-2-3) | id's code as modified by Field |
| `goal_health0` | 138–141 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `goal_health2` | 143–146 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `item_health` | 148–189 | load | [§4.3](04-choosing-a-goal.md#sec-4-3) | id's code as modified by Field |
| `health_touch` | 191–262 | callback | [§4.8](04-choosing-a-goal.md#sec-4-8) | Field's code |
| `item_megahealth_rot` | 264–288 | callback | [§4.5](04-choosing-a-goal.md#sec-4-5) | id's code as modified by Field |
| `armor_touch` | 298–358 | callback | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `goal_armor1` | 363–366 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `item_armor1` | 368–384 | load | [§4.3](04-choosing-a-goal.md#sec-4-3) | id's code as modified by Field |
| `goal_armor2` | 388–405 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `goal_armorInv` | 427–443 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `weapon_touch` | 523–603 | callback | [§4.8](04-choosing-a-goal.md#sec-4-8) | id's code as modified by Field |
| `goal_supershotgun1` | 609–612 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `goal_supershotgun2` | 614–620 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `weapon_supershotgun` | 622–642 | load | [§4.3](04-choosing-a-goal.md#sec-4-3) | id's code as modified by Field |
| `goal_nailgun1` | 647–650 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `goal_nailgun2` | 652–658 | frame | [Chapter 4](04-choosing-a-goal.md) | Field's code |
| `weapon_nailgun` | 660–680 | load | [§4.3](04-choosing-a-goal.md#sec-4-3) | id's code as modified by Field |
| `goal_supernailgun1` | 685–688 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `goal_supernailgun2` | 690–696 | frame | [Chapter 4](04-choosing-a-goal.md) | Field's code |
| `weapon_supernailgun` | 698–718 | load | [§4.3](04-choosing-a-goal.md#sec-4-3) | id's code as modified by Field |
| `goal_grenadelauncher1` | 723–726 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `goal_grenadelauncher2` | 728–734 | frame | [Chapter 4](04-choosing-a-goal.md) | Field's code |
| `goal_rocketlauncher1` | 759–762 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `goal_rocketlauncher2` | 764–770 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `weapon_rocketlauncher` | 772–790 | load | [§4.3](04-choosing-a-goal.md#sec-4-3) | id's code as modified by Field |
| `goal_lightning1` | 796–799 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `goal_lightning2` | 801–807 | frame | [Chapter 4](04-choosing-a-goal.md) | Field's code |
| `ammo_touch` | 838–925 | callback | [§4.4](04-choosing-a-goal.md#sec-4-4) | id's code as modified by Field |
| `goal_shells` | 932–938 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `item_shells` | 940–967 | load | [§4.3](04-choosing-a-goal.md#sec-4-3) | id's code as modified by Field |
| `goal_spikes` | 972–978 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `item_spikes` | 980–1007 | load | [§4.3](04-choosing-a-goal.md#sec-4-3) | id's code as modified by Field |
| `goal_rockets` | 1012–1019 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `goal_cells` | 1052–1058 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `item_cells` | 1060–1087 | load | [§4.3](04-choosing-a-goal.md#sec-4-3) | id's code as modified by Field |
| `item_weapon` | 1098–1173 | load | [§4.3](04-choosing-a-goal.md#sec-4-3) | id's code as modified by Field |
| `powerup_touch` | 1203–1309 | callback | [§4.8](04-choosing-a-goal.md#sec-4-8) | Field's code |
| `item_artifact_invulnerability` | 1315–1333 | load | [§4.4](04-choosing-a-goal.md#sec-4-4) | id's code as modified by Field |
| `lose_artifact_invulnerability` | 1335–1354 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `item_artifact_envirosuit` | 1359–1374 | load | [§4.4](04-choosing-a-goal.md#sec-4-4) | id's code as modified by Field |
| `lose_artifact_envirosuit` | 1376–1381 | frame | [Chapter 4](04-choosing-a-goal.md) | Field's code |
| `goal_artifact_invisibility` | 1387–1390 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `lose_artifact_invisibility` | 1412–1442 | frame | [Chapter 4](04-choosing-a-goal.md) | Field's code |
| `goal_artifact_super_damage` | 1448–1451 | frame | [§4.4](04-choosing-a-goal.md#sec-4-4) | Field's code |
| `lose_artifact_super_damage` | 1480–1499 | frame | [Chapter 4](04-choosing-a-goal.md) | Field's code |
| `LocateDynamicItem` | 1517–1549 | callback | [§4.3](04-choosing-a-goal.md#sec-4-3) | Field's code |
| `InitDynamicItem` | 1568–1578 | frame | [§4.3](04-choosing-a-goal.md#sec-4-3) | Field's code |
| `goal_health_backpack` | 1580–1586 | frame | [§4.3](04-choosing-a-goal.md#sec-4-3) | Field's code |
| `BackpackTouch` | 1588–1718 | callback | [§4.8](04-choosing-a-goal.md#sec-4-8) | id's code as modified by Field |
| `DropBackpack` | 1726–1820 | frame | [§4.3](04-choosing-a-goal.md#sec-4-3) | Field's code |
| `goal_rune` | 1838–1844 | frame | [§4.11](04-choosing-a-goal.md#sec-4-11) | Field's code |
| `RuneTouch` | 1854–1894 | callback | [§5.3](05-following-a-route.md#sec-5-3) | third-party code (CTF) |
| `Do_DropRune` | 1910–1962 | frame | [Chapter 1](01-one-server-frame.md) | third-party code (CTF) |
| `DropRune` | 1970–1981 | frame | [Chapter 1](01-one-server-frame.md) | third-party code (CTF) |

*`item_megahealth_rot` contains lines that Field marks as CTF code.*

### C.5.12 `lists.qc` {#sec-c-5-12}

[Table C.15](#table-c-15) lists 7 functions. The file is Field's own and has no id counterpart.

###### Table C.15 — The functions of `lists.qc` {#table-c-15}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `AddToList` | 15–26 | connect | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `Add_client` | 64–83 | connect | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `EntityAt` | 129–138 | connect | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `InitFrogbots` | 146–173 | load | [§1.2](01-one-server-frame.md#sec-1-2) | Field's code |
| `UpdateFrags` | 181–193 | frame | [§C.3](#sec-c-3) | Field's code |
| `SetColorName` | 231–324 | connect | [§C.3](#sec-c-3) | Field's code |
| `SetPlayerInfo` | 373–411 | frame | [§7.12](07-moving-like-a-player.md#sec-7-12) | Field's code |

*Only the QuakeWorld build compiles `SetPlayerInfo`.*

### C.5.13 `map_dm4.qc` {#sec-c-5-13}

[Table C.16](#table-c-16) lists 1 function. The file is Field's own and has no id counterpart.

###### Table C.16 — The functions of `map_dm4.qc` {#table-c-16}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `map_dm4` | 1–22 | load | [§2.4](02-the-waypoint-graph.md#sec-2-4) | Field's code |

### C.5.14 `map_dm6.qc` {#sec-c-5-14}

[Table C.17](#table-c-17) lists 1 function. The file is Field's own and has no id counterpart.

###### Table C.17 — The functions of `map_dm6.qc` {#table-c-17}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `map_dm6` | 1–26 | load | [§2.4](02-the-waypoint-graph.md#sec-2-4) | Field's code |

### C.5.15 `map_ztndm3.qc` {#sec-c-5-15}

[Table C.18](#table-c-18) lists 1 function. The file is Field's own and has no id counterpart.

###### Table C.18 — The functions of `map_ztndm3.qc` {#table-c-18}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `map_ztndm3` | 1–27 | load | [§2.4](02-the-waypoint-graph.md#sec-2-4) | Field's code |

### C.5.16 `marker.qc` {#sec-c-5-16}

[Table C.19](#table-c-19) lists 21 functions. The file is Field's own and has no id counterpart. [Table C.20](#table-c-20) lists the 88 numbered functions of the zone, goal and sub-zone tables, which are copies of four short functions with other numbers ([§2.7](02-the-waypoint-graph.md#sec-2-7)).

###### Table C.19 — The functions of `marker.qc` {#table-c-19}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `spawn_marker` | 12–36 | load | [§2.3](02-the-waypoint-graph.md#sec-2-3) | Field's code |
| `check_marker` | 44–60 | callback | [§5.3](05-following-a-route.md#sec-5-3) | Field's code |
| `marker_touch` | 68–73 | callback | [§5.3](05-following-a-route.md#sec-5-3) | Field's code |
| `LocateMarker` | 82–110 | frame | [§5.3](05-following-a-route.md#sec-5-3) | Field's code |
| `N` | 119–125 | load | [§2.3](02-the-waypoint-graph.md#sec-2-3) | Field's code |
| `LSQ` | 133–138 | load | [§2.4](02-the-waypoint-graph.md#sec-2-4) | Field's code |
| `AddToQue_apply` | 146–207 | load | [§2.3](02-the-waypoint-graph.md#sec-2-3) | Field's code |
| `AddToQue` | 209–214 | load | [§2.3](02-the-waypoint-graph.md#sec-2-3) | Field's code |
| `ExistsPath` | 222–237 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `AssignVirtualGoal` | 245–289 | callback | [§2.8](02-the-waypoint-graph.md#sec-2-8) | Field's code |
| `set_view_ofs_z` | 297–301 | load | [§2.3](02-the-waypoint-graph.md#sec-2-3) | Field's code |
| `InvalidMap` | 309–317 | connect | [§2.4](02-the-waypoint-graph.md#sec-2-4) | Field's code |
| `LoadMarkers` | 333–379 | load | [§2.4](02-the-waypoint-graph.md#sec-2-4) | Field's code |
| `spawn_load` | 387–395 | load | [§2.4](02-the-waypoint-graph.md#sec-2-4) | Field's code |
| `TravelTime` | 403–409 | load | [§2.5](02-the-waypoint-graph.md#sec-2-5) | Field's code |
| `Calc_G_time_1` | 417–576 | load | [§2.5](02-the-waypoint-graph.md#sec-2-5) | Field's code |
| `Calc_G_time_2_apply` | 584–666 | load | [§2.6](02-the-waypoint-graph.md#sec-2-6) | Field's code |
| `Calc_G_time_2` | 674–746 | load | [§2.6](02-the-waypoint-graph.md#sec-2-6) | Field's code |
| `Set_sub_arrival_time` | 815–972 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `FrogbotManual` | 1426–1440 | editor | [§2.11](02-the-waypoint-graph.md#sec-2-11) | Field's code |
| `SaveMarkers` | 1937–1956 | editor | [§B.4](appendix-b-waypoint-format.md#sec-b-4) | Field's code |

*Only the `MANUAL` build compiles `FrogbotManual` and `SaveMarkers`, whose label rests on the file, not on a comparison.*

###### Table C.20 — The numbered functions of `marker.qc` {#table-c-20}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `G1` | 755 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G2` | 756 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G3` | 757 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G4` | 758 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G5` | 759 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G6` | 760 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G7` | 761 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G8` | 762 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G9` | 763 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G10` | 764 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G11` | 765 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G12` | 766 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G13` | 767 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G14` | 768 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G15` | 769 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G16` | 770 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G17` | 771 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G18` | 772 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G19` | 773 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G20` | 774 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G21` | 775 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G22` | 776 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G23` | 777 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `G24` | 778 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S1_time_` | 781 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S2_time_` | 782 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S3_time_` | 783 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S4_time_` | 784 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S5_time_` | 785 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S6_time_` | 786 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S7_time_` | 787 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S8_time_` | 788 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S9_time_` | 789 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S10_time_` | 790 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S11_time_` | 791 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S12_time_` | 792 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S13_time_` | 793 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S14_time_` | 794 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S15_time_` | 795 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S16_time_` | 796 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S17_time_` | 797 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S18_time_` | 798 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S19_time_` | 799 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S20_time_` | 800 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S21_time_` | 801 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S22_time_` | 802 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S23_time_` | 803 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S24_time_` | 804 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S25_time_` | 805 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S26_time_` | 806 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S27_time_` | 807 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S28_time_` | 808 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S29_time_` | 809 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S30_time_` | 810 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S31_time_` | 811 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `S32_time_` | 812 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z1_marker` | 976–980 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z1` | 982–1000 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z2_marker` | 1003–1007 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z2` | 1009–1027 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z3_marker` | 1030–1034 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z3` | 1036–1054 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z4_marker` | 1057–1061 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z4` | 1063–1081 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z5_marker` | 1084–1088 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z5` | 1090–1108 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z6_marker` | 1111–1115 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z6` | 1117–1135 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z7_marker` | 1138–1142 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z7` | 1144–1162 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z8_marker` | 1165–1169 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z8` | 1171–1189 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z9_marker` | 1192–1196 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z9` | 1198–1216 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z10_marker` | 1219–1223 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z10` | 1225–1243 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z11_marker` | 1246–1250 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z11` | 1252–1270 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z12_marker` | 1273–1277 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z12` | 1279–1297 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z13_marker` | 1300–1304 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z13` | 1306–1324 | load | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z14_marker` | 1327–1331 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z14` | 1333–1351 | never called | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z15_marker` | 1354–1358 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z15` | 1360–1378 | never called | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z16_marker` | 1381–1385 | frame | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |
| `Z16` | 1387–1405 | never called | [§2.7](02-the-waypoint-graph.md#sec-2-7) | Field's code |

### C.5.17 `match.qc` {#sec-c-5-17}

[Table C.21](#table-c-21) lists 1 function. The file is Field's own and has no id counterpart.

###### Table C.21 — The functions of `match.qc` {#table-c-21}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `MatchStartItem` | 144–149 | callback | [§4.11](04-choosing-a-goal.md#sec-4-11) | Field's code |

### C.5.18 `mathutil.qc` {#sec-c-5-18}

[Table C.22](#table-c-22) lists 1 function. The QuakeWorld build does not compile this file.

###### Table C.22 — The functions of `mathutil.qc` {#table-c-22}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `FixedAngle` | 10–18 | frame | [§6.5](06-looking-and-firing.md#sec-6-5) | Field's code |

*Only the NetQuake build compiles `FixedAngle`.*

### C.5.19 `misc.qc` {#sec-c-5-19}

[Table C.23](#table-c-23) lists 2 functions. In the QuakeWorld build 90% of the file's tokens are id's surviving text.

###### Table C.23 — The functions of `misc.qc` {#table-c-23}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `LaunchLaser` | 190–213 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `spikeshooter_use` | 215–232 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |

### C.5.20 `names.qc` {#sec-c-5-20}

[Table C.24](#table-c-24) lists 5 functions. The file is Field's own and has no id counterpart.

###### Table C.24 — The functions of `names.qc` {#table-c-24}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `print_block` | 149–167 | frame | [§C.3](#sec-c-3) | Field's code |
| `WriteName_apply` | 175–182 | frame | [§C.3](#sec-c-3) | Field's code |
| `WriteName` | 205–214 | frame | [§C.3](#sec-c-3) | Field's code |
| `sprint_netname` | 222–241 | frame | [§C.3](#sec-c-3) | Field's code |
| `bprint_netname` | 249–259 | frame | [§C.3](#sec-c-3) | Field's code |

### C.5.21 `observ.qc` {#sec-c-5-21}

[Table C.25](#table-c-25) lists 1 function. The file is third-party code.

###### Table C.25 — The functions of `observ.qc` {#table-c-25}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `SpectatorConnect` | 97–123 | human | [§1.9](01-one-server-frame.md#sec-1-9) | third-party code (observer modes) |

*Only the QuakeWorld build compiles `SpectatorConnect`.*

### C.5.22 `plats.qc` {#sec-c-5-22}

[Table C.26](#table-c-26) lists 5 functions. In the QuakeWorld build 75% of the file's tokens are id's surviving text.

###### Table C.26 — The functions of `plats.qc` {#table-c-26}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `plat_center_touch` | 72–85 | callback | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `func_plat` | 117–181 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | id's code as modified by Field |
| `train_touch` | 227–237 | callback | [§7.3](07-moving-like-a-player.md#sec-7-3) | Field's code |
| `func_train_find` | 239–281 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | Field's code |
| `func_train` | 294–327 | load | [§7.3](07-moving-like-a-player.md#sec-7-3) | id's code as modified by Field |

### C.5.23 `player.qc` {#sec-c-5-23}

[Table C.27](#table-c-27) lists 27 functions. In the QuakeWorld build 82% of the file's tokens are id's surviving text.

###### Table C.27 — The functions of `player.qc` {#table-c-27}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `player_run_` | 91–121 | frame | [§7.8](07-moving-like-a-player.md#sec-7-8) | id's code as modified by Field |
| `player_run` | 123–129 | frame | [§7.8](07-moving-like-a-player.md#sec-7-8) | Field's code |
| `muzzleflash` | 134–139 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code |
| `player_shot1` | 144–155 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code |
| `player_axe1` | 162 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code |
| `player_axeb1` | 167 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code |
| `player_axec1` | 172 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code |
| `player_axed1` | 177 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code |
| `player_chain1` | 183 | frame | [Chapter 1](01-one-server-frame.md) | third-party code (CTF) |
| `player_nail1` | 214–238 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `player_light1` | 268–291 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `player_rocket1` | 321–332 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code |
| `PlayerPain` | 352–438 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `DeathBubbles` | 467–475 | frame | [Chapter 1](01-one-server-frame.md) | id's code as modified by Field |
| `DeathSound` | 478–504 | frame | [§1.6](01-one-server-frame.md#sec-1-6) | id's code as modified by Field |
| `PlayerDead` | 507–512 | callback | [§1.6](01-one-server-frame.md#sec-1-6) | id's code as modified by Field |
| `VelocityForDamage` | 514–526 | frame | [§1.6](01-one-server-frame.md#sec-1-6) | id's code as modified by Field |
| `ThrowGib` | 528–544 | frame | [§1.6](01-one-server-frame.md#sec-1-6) | id's code as modified by Field |
| `GibPlayer` | 546–590 | frame | [§1.6](01-one-server-frame.md#sec-1-6) | id's code as modified by Field |
| `PlayerDie` | 592–643 | frame | [§1.6](01-one-server-frame.md#sec-1-6) | id's code as modified by Field |
| `set_suicide_frame` | 645–650 | frame | [§1.6](01-one-server-frame.md#sec-1-6) | id's code as modified by Field |
| `player_diea1` | 653 | frame | [Chapter 1](01-one-server-frame.md) | id's code |
| `player_dieb1` | 665 | frame | [Chapter 1](01-one-server-frame.md) | id's code |
| `player_diec1` | 675 | frame | [Chapter 1](01-one-server-frame.md) | id's code |
| `player_died1` | 691 | frame | [Chapter 1](01-one-server-frame.md) | id's code |
| `player_diee1` | 701 | frame | [Chapter 1](01-one-server-frame.md) | id's code |
| `player_die_ax1` | 711 | frame | [Chapter 1](01-one-server-frame.md) | id's code |

*Only the QuakeWorld build compiles `muzzleflash`. In the NetQuake build `player_shot1` and `player_rocket1` are id's code as modified by Field. In the NetQuake build `GibPlayer` is Field's code.*

### C.5.24 `subs.qc` {#sec-c-5-24}

[Table C.28](#table-c-28) lists 2 functions. In the QuakeWorld build 83% of the file's tokens are id's surviving text.

###### Table C.28 — The functions of `subs.qc` {#table-c-28}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `SUB_CalcMove` | 46–78 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `SUB_UseTargets` | 118–153 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |

### C.5.25 `triggers.qc` {#sec-c-5-25}

[Table C.29](#table-c-29) lists 18 functions. In the QuakeWorld build 69% of the file's tokens are id's surviving text.

###### Table C.29 — The functions of `triggers.qc` {#table-c-29}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `multi_trigger` | 20–41 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `multi_killed` | 43–47 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code as modified by Field |
| `multi_use` | 49–53 | frame | [§5.10](05-following-a-route.md#sec-5-10) | id's code |
| `trigger_multiple` | 131–137 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | Field's code |
| `trigger_once` | 152–158 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | id's code as modified by Field |
| `trigger_secret` | 181–187 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | Field's code |
| `trigger_counter` | 199–205 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | Field's code |
| `play_teleport` | 218–237 | callback | [§3.6](03-noticing-an-enemy.md#sec-3-6) | id's code as modified by Field |
| `spawn_tfog` | 239–263 | frame | [§5.6](05-following-a-route.md#sec-5-6) | id's code as modified by Field |
| `spawn_tdeath` | 304–320 | frame | [§5.6](05-following-a-route.md#sec-5-6) | id's code as modified by Field |
| `teleport_touch` | 322–391 | callback | [§5.6](05-following-a-route.md#sec-5-6) | Field's code |
| `GetSource` | 396–415 | load | [§2.3](02-the-waypoint-graph.md#sec-2-3) | Field's code |
| `info_teleport_destination` | 417–424 | load | [§2.3](02-the-waypoint-graph.md#sec-2-3) | Field's code |
| `trigger_teleport` | 436–466 | load | [§2.3](02-the-waypoint-graph.md#sec-2-3) | id's code as modified by Field |
| `trigger_setskill` | 480–486 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | id's code as modified by Field |
| `trigger_onlyregistered` | 500–506 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | id's code as modified by Field |
| `trigger_hurt` | 533–543 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | id's code as modified by Field |
| `trigger_push` | 572–587 | load | [§B.2](appendix-b-waypoint-format.md#sec-b-2) | id's code as modified by Field |

### C.5.26 `weapons.qc` {#sec-c-5-26}

[Table C.30](#table-c-30) lists 23 functions. In the QuakeWorld build 42% of the file's tokens are id's surviving text.

###### Table C.30 — The functions of `weapons.qc` {#table-c-30}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `crandom` | 39–42 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code |
| `SpawnBlood` | 57–66; NetQuake 50–53 | callback | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `W_FireAxe` | 74–136 | callback | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `FireBullets` | 188–288 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | Field's code |
| `W_FireShotgun` | 295–321 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `Missile_Remove` | 352–356 | callback | [§5.6](05-following-a-route.md#sec-5-6) | Field's code |
| `LightningHit` | 421–441 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `LightningDamage` | 449–478 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `W_FireLightning` | 481–578 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `GrenadeExplode` | 583–610 | callback | [§5.6](05-following-a-route.md#sec-5-6) | id's code as modified by Field |
| `GrenadeTouch` | 612–628 | callback | [§5.6](05-following-a-route.md#sec-5-6) | id's code as modified by Field |
| `launch_spike` | 642–660 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `W_FireSpikes` | 662–744 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | Field's code |
| `W_SetCurrentAmmo` | 852–917 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `W_BestWeapon` | 919–940 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `W_Attack` | 961–1215 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | Field's code |
| `SetWeapon` | 1218–1230 | frame | [§6.12](06-looking-and-firing.md#sec-6-12) | third-party code (CTF) |
| `W_ChangeWeapon` | 1239–1322 | frame | [§6.6](06-looking-and-firing.md#sec-6-6) | Field's code |
| `CycleWeaponCommand` | 1331–1408 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `CycleWeaponReverseCommand` | 1417–1490 | frame | [§6.8](06-looking-and-firing.md#sec-6-8) | id's code as modified by Field |
| `SuperDamageSound` | 1500–1532 | frame | [§6.7](06-looking-and-firing.md#sec-6-7) | id's code as modified by Field |
| `RegenerationSound` | 1541–1553 | frame | [Chapter 1](01-one-server-frame.md) | third-party code (CTF) |
| `HasteSound` | 1562–1574 | frame | [Chapter 1](01-one-server-frame.md) | third-party code (CTF) |

*In the NetQuake build `FireBullets` is id's code as modified by Field. In the NetQuake build `LightningHit` is Field's code. `W_FireSpikes`, `W_SetCurrentAmmo`, `W_Attack`, `W_ChangeWeapon` and `SuperDamageSound` contain lines that Field marks as CTF code.*

### C.5.27 `world.qc` {#sec-c-5-27}

[Table C.31](#table-c-31) lists 3 functions. In the QuakeWorld build 72% of the file's tokens are id's surviving text.

###### Table C.31 — The functions of `world.qc` {#table-c-31}

| Function | Lines | Stage | Explained in | Lineage |
|---|---|---|---|---|
| `worldspawn` | 32–226 | load | [§1.2](01-one-server-frame.md#sec-1-2) | id's code as modified by Field |
| `StartFrame` | 234–290 | frame | [§1.3](01-one-server-frame.md#sec-1-3) | Field's code |
| `CopyToBodyQue` | 425–439; NetQuake 348–409 | frame | [§1.6](01-one-server-frame.md#sec-1-6) | id's code as modified by Field |

*In the NetQuake build `CopyToBodyQue` is Field's code. `worldspawn` contains lines that Field marks as CTF code.*

## C.6 Functions by name {#sec-c-6}

If you know a function's name but not its file, start here. *Explained in* is the section that covers it. The numbered lookup functions of `marker.qc` are left out.

**A**

| Function | File | Explained in |
|---|---|---|
| `Add_client` | `lists.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `AddBot` | `botimp.qc` | [§1.7](01-one-server-frame.md#sec-1-7) |
| `AddBots` | `botimp.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `AddRandomBot` | `botimp.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `AddToList` | `lists.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `AddToQue` | `marker.qc` | [§2.3](02-the-waypoint-graph.md#sec-2-3) |
| `AddToQue_apply` | `marker.qc` | [§2.3](02-the-waypoint-graph.md#sec-2-3) |
| `ammo_touch` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `armor_touch` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `AssignVirtualGoal` | `marker.qc` | [§2.8](02-the-waypoint-graph.md#sec-2-8) |
| `AutoRemoveBot` | `botimp.qc` | [§1.9](01-one-server-frame.md#sec-1-9) |
| `AvoidEdge` | `botthink.qc` | [§8.7](08-avoiding-hazards.md#sec-8-7) |
| `AvoidHazards` | `botthink.qc` | [§8.3](08-avoiding-hazards.md#sec-8-3) |

**B**

| Function | File | Explained in |
|---|---|---|
| `BackpackTouch` | `items.qc` | [§4.8](04-choosing-a-goal.md#sec-4-8) |
| `BecomeBot` | `botimp.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `BestArrowForDirection` | `botutil.qc` | [§5.8](05-following-a-route.md#sec-5-8) |
| `BestEnemy` | `botai.qc` | [§3.3](03-noticing-an-enemy.md#sec-3-3) |
| `BestLook` | `botai.qc` | [§6.3](06-looking-and-firing.md#sec-6-3) |
| `bprint` | `defs.qc` | [§C.3](#sec-c-3) |
| `bprint_ftos` | `defs.qc` | [§C.3](#sec-c-3) |
| `bprint_netname` | `names.qc` | [§C.3](#sec-c-3) |
| `button_fire` | `buttons.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `button_killed` | `buttons.qc` | [§5.10](05-following-a-route.md#sec-5-10) |

**C**

| Function | File | Explained in |
|---|---|---|
| `Calc_G_time_1` | `marker.qc` | [§2.5](02-the-waypoint-graph.md#sec-2-5) |
| `Calc_G_time_2` | `marker.qc` | [§2.6](02-the-waypoint-graph.md#sec-2-6) |
| `Calc_G_time_2_apply` | `marker.qc` | [§2.6](02-the-waypoint-graph.md#sec-2-6) |
| `CanDamage` | `combat.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `CanJumpOver` | `botutil.qc` | [§8.6](08-avoiding-hazards.md#sec-8-6) |
| `check_marker` | `marker.qc` | [§5.3](05-following-a-route.md#sec-5-3) |
| `check_sound` | `botai.qc` | [§3.6](03-noticing-an-enemy.md#sec-3-6) |
| `CheckNewWeapon` | `botai.qc` | [§6.6](06-looking-and-firing.md#sec-6-6) |
| `CheckParameters` | `botimp.qc` | [§1.9](01-one-server-frame.md#sec-1-9) |
| `ClientConnect` | `client.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `ClientConnect_apply` | `client.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `ClientDisconnect` | `client.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `ClientKill` | `client.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `ClientObituary` | `client.qc` | [§C.3](#sec-c-3) |
| `CopyToBodyQue` | `world.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `crandom` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `CycleWeaponCommand` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `CycleWeaponReverseCommand` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |

**D**

| Function | File | Explained in |
|---|---|---|
| `DeathBubbles` | `player.qc` | [Chapter 1](01-one-server-frame.md) |
| `DeathSound` | `player.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `DesiredWeapon` | `botai.qc` | [§6.6](06-looking-and-firing.md#sec-6-6) |
| `Do_DropRune` | `items.qc` | [Chapter 1](01-one-server-frame.md) |
| `DoFriction` | `botphys.qc` | [§7.4](07-moving-like-a-player.md#sec-7-4) |
| `door_go_down` | `doors.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `door_go_up` | `doors.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `door_killed` | `doors.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `door_use` | `doors.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `DoubleFriction` | `botphys.qc` | [§7.4](07-moving-like-a-player.md#sec-7-4) |
| `DropBackpack` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `DropRune` | `items.qc` | [Chapter 1](01-one-server-frame.md) |

**E**

| Function | File | Explained in |
|---|---|---|
| `EntityAt` | `lists.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `EvalGoal` | `botai.qc` | [§4.5](04-choosing-a-goal.md#sec-4-5) |
| `EvalGoal2` | `botai.qc` | [§4.7](04-choosing-a-goal.md#sec-4-7) |
| `EvalLook` | `botai.qc` | [§6.3](06-looking-and-firing.md#sec-6-3) |
| `EvalPath` | `botai.qc` | [§5.5](05-following-a-route.md#sec-5-5) |
| `ExistsPath` | `marker.qc` | [§2.7](02-the-waypoint-graph.md#sec-2-7) |
| `ExplodeAlert` | `botai.qc` | [§5.6](05-following-a-route.md#sec-5-6) |

**F**

| Function | File | Explained in |
|---|---|---|
| `FallSpot` | `botutil.qc` | [§8.5](08-avoiding-hazards.md#sec-8-5) |
| `fd_secret_use` | `doors.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `FireBullets` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `FixedAngle` | `mathutil.qc` | [§6.5](06-looking-and-firing.md#sec-6-5) |
| `ForceGib` | `client.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `FrameAI` | `botai.qc` | [§1.4](01-one-server-frame.md#sec-1-4) |
| `frogbot_marker_touch` | `botai.qc` | [§5.4](05-following-a-route.md#sec-5-4) |
| `FrogbotManual` | `marker.qc` | [§2.11](02-the-waypoint-graph.md#sec-2-11) |
| `FrogbotPostPhysics` | `botphys.qc` | [§7.3](07-moving-like-a-player.md#sec-7-3) |
| `func_button` | `buttons.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `func_door` | `doors.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `func_door_secret` | `doors.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `func_plat` | `plats.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `func_train` | `plats.qc` | [§7.3](07-moving-like-a-player.md#sec-7-3) |
| `func_train_find` | `plats.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |

**G**

| Function | File | Explained in |
|---|---|---|
| `GetSource` | `triggers.qc` | [§2.3](02-the-waypoint-graph.md#sec-2-3) |
| `GibPlayer` | `player.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `goal_armor1` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_armor2` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_armorInv` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_artifact_invisibility` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_artifact_super_damage` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_cells` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_client` | `client.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_client6` | `client.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_grenadelauncher1` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_grenadelauncher2` | `items.qc` | [Chapter 4](04-choosing-a-goal.md) |
| `goal_health0` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_health2` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_health_backpack` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `goal_lightning1` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_lightning2` | `items.qc` | [Chapter 4](04-choosing-a-goal.md) |
| `goal_nailgun1` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_nailgun2` | `items.qc` | [Chapter 4](04-choosing-a-goal.md) |
| `goal_NULL` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_rocketlauncher1` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_rocketlauncher2` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_rockets` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_rune` | `items.qc` | [§4.11](04-choosing-a-goal.md#sec-4-11) |
| `goal_shells` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_spikes` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_supernailgun1` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_supernailgun2` | `items.qc` | [Chapter 4](04-choosing-a-goal.md) |
| `goal_supershotgun1` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `goal_supershotgun2` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `GrenadeAlert1` | `botai.qc` | [§5.6](05-following-a-route.md#sec-5-6) |
| `GrenadeAlert2` | `botai.qc` | [§5.6](05-following-a-route.md#sec-5-6) |
| `GrenadeExplode` | `weapons.qc` | [§5.6](05-following-a-route.md#sec-5-6) |
| `GrenadeTouch` | `weapons.qc` | [§5.6](05-following-a-route.md#sec-5-6) |

**H**

| Function | File | Explained in |
|---|---|---|
| `HasteSound` | `weapons.qc` | [Chapter 1](01-one-server-frame.md) |
| `health_touch` | `items.qc` | [§4.8](04-choosing-a-goal.md#sec-4-8) |

**I**

| Function | File | Explained in |
|---|---|---|
| `ImpulseCommands` | `botimp.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `info_player_deathmatch` | `client.qc` | [§2.3](02-the-waypoint-graph.md#sec-2-3) |
| `info_teleport_destination` | `triggers.qc` | [§2.3](02-the-waypoint-graph.md#sec-2-3) |
| `InitDynamicItem` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `InitFrogbots` | `lists.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `InitParameters` | `botimp.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `InvalidMap` | `marker.qc` | [§2.4](02-the-waypoint-graph.md#sec-2-4) |
| `item_armor1` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `item_artifact_envirosuit` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `item_artifact_invulnerability` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `item_cells` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `item_health` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `item_megahealth_rot` | `items.qc` | [§4.5](04-choosing-a-goal.md#sec-4-5) |
| `item_shells` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `item_spikes` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `item_weapon` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |

**L**

| Function | File | Explained in |
|---|---|---|
| `launch_spike` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `LaunchLaser` | `misc.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `LightningDamage` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `LightningHit` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `LoadFrogbot` | `botimp.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `LoadMarkers` | `marker.qc` | [§2.4](02-the-waypoint-graph.md#sec-2-4) |
| `LoadPlayer_apply` | `client.qc` | [§2.4](02-the-waypoint-graph.md#sec-2-4) |
| `LocateDynamicItem` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `LocateMarker` | `marker.qc` | [§5.3](05-following-a-route.md#sec-5-3) |
| `lose_artifact_envirosuit` | `items.qc` | [Chapter 4](04-choosing-a-goal.md) |
| `lose_artifact_invisibility` | `items.qc` | [Chapter 4](04-choosing-a-goal.md) |
| `lose_artifact_invulnerability` | `items.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `lose_artifact_super_damage` | `items.qc` | [Chapter 4](04-choosing-a-goal.md) |
| `LSQ` | `marker.qc` | [§2.4](02-the-waypoint-graph.md#sec-2-4) |

**M**

| Function | File | Explained in |
|---|---|---|
| `map_dm4` | `map_dm4.qc` | [§2.4](02-the-waypoint-graph.md#sec-2-4) |
| `map_dm6` | `map_dm6.qc` | [§2.4](02-the-waypoint-graph.md#sec-2-4) |
| `map_ztndm3` | `map_ztndm3.qc` | [§2.4](02-the-waypoint-graph.md#sec-2-4) |
| `marker_touch` | `marker.qc` | [§5.3](05-following-a-route.md#sec-5-3) |
| `MatchStartItem` | `match.qc` | [§4.11](04-choosing-a-goal.md#sec-4-11) |
| `Missile_Remove` | `weapons.qc` | [§5.6](05-following-a-route.md#sec-5-6) |
| `multi_killed` | `triggers.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `multi_trigger` | `triggers.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `multi_use` | `triggers.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `muzzleflash` | `player.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |

**N**

| Function | File | Explained in |
|---|---|---|
| `N` | `marker.qc` | [§2.3](02-the-waypoint-graph.md#sec-2-3) |
| `NewItems` | `client.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `NewVelocityForArrow` | `botthink.qc` | [§8.4](08-avoiding-hazards.md#sec-8-4) |
| `NextLevel` | `client.qc` | [§C.3](#sec-c-3) |
| `NonTeleport` | `botutil.qc` | [§3.5](03-noticing-an-enemy.md#sec-3-5) |

**O**

| Function | File | Explained in |
|---|---|---|
| `obstruction` | `botphys.qc` | [§7.8](07-moving-like-a-player.md#sec-7-8) |

**P**

| Function | File | Explained in |
|---|---|---|
| `PlaceItem` | `items.qc` | [§2.3](02-the-waypoint-graph.md#sec-2-3) |
| `plat_center_touch` | `plats.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `play_teleport` | `triggers.qc` | [§3.6](03-noticing-an-enemy.md#sec-3-6) |
| `player_axe1` | `player.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `player_axeb1` | `player.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `player_axec1` | `player.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `player_axed1` | `player.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `player_chain1` | `player.qc` | [Chapter 1](01-one-server-frame.md) |
| `player_die_ax1` | `player.qc` | [Chapter 1](01-one-server-frame.md) |
| `player_diea1` | `player.qc` | [Chapter 1](01-one-server-frame.md) |
| `player_dieb1` | `player.qc` | [Chapter 1](01-one-server-frame.md) |
| `player_diec1` | `player.qc` | [Chapter 1](01-one-server-frame.md) |
| `player_died1` | `player.qc` | [Chapter 1](01-one-server-frame.md) |
| `player_diee1` | `player.qc` | [Chapter 1](01-one-server-frame.md) |
| `player_light1` | `player.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `player_nail1` | `player.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `player_rocket1` | `player.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `player_run` | `player.qc` | [§7.8](07-moving-like-a-player.md#sec-7-8) |
| `player_run_` | `player.qc` | [§7.8](07-moving-like-a-player.md#sec-7-8) |
| `player_shot1` | `player.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `PlayerDead` | `player.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `PlayerDeathThink` | `client.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `PlayerDie` | `player.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `PlayerPain` | `player.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `PlayerPostThink` | `client.qc` | [§1.4](01-one-server-frame.md#sec-1-4) |
| `PlayerPostThink_apply` | `client.qc` | [§7.8](07-moving-like-a-player.md#sec-7-8) |
| `PlayerPreThink` | `client.qc` | [§1.4](01-one-server-frame.md#sec-1-4) |
| `PlayerPreThink_apply` | `client.qc` | [§7.7](07-moving-like-a-player.md#sec-7-7) |
| `powerup_touch` | `items.qc` | [§4.8](04-choosing-a-goal.md#sec-4-8) |
| `print_block` | `names.qc` | [§C.3](#sec-c-3) |
| `PutClientInServer` | `client.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |

**R**

| Function | File | Explained in |
|---|---|---|
| `RegenerationSound` | `weapons.qc` | [Chapter 1](01-one-server-frame.md) |
| `remove` | `defs.qc` | [§C.3](#sec-c-3) |
| `RemoveAllBots` | `botimp.qc` | [§1.9](01-one-server-frame.md#sec-1-9) |
| `RemoveBot` | `botimp.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `ResetItems` | `client.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `respawn` | `client.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `RocketAlert` | `botai.qc` | [§5.6](05-following-a-route.md#sec-5-6) |
| `RocketSafe` | `botai.qc` | [§6.6](06-looking-and-firing.md#sec-6-6) |
| `RunAlongEdge` | `botthink.qc` | [§8.7](08-avoiding-hazards.md#sec-8-7) |
| `RuneTouch` | `items.qc` | [§5.3](05-following-a-route.md#sec-5-3) |

**S**

| Function | File | Explained in |
|---|---|---|
| `SaveFrogbot` | `botimp.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `SaveMarkers` | `marker.qc` | [§B.4](appendix-b-waypoint-format.md#sec-b-4) |
| `SelectSpawnPoint` | `client.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `SelectWeapon` | `botai.qc` | [§6.6](06-looking-and-firing.md#sec-6-6) |
| `Set_sub_arrival_time` | `marker.qc` | [§2.7](02-the-waypoint-graph.md#sec-2-7) |
| `set_suicide_frame` | `player.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `set_view_ofs_z` | `marker.qc` | [§2.3](02-the-waypoint-graph.md#sec-2-3) |
| `SetAttribs` | `botimp.qc` | [§1.5](01-one-server-frame.md#sec-1-5) |
| `SetColorName` | `lists.qc` | [§C.3](#sec-c-3) |
| `SetFireButton` | `botai.qc` | [§6.7](06-looking-and-firing.md#sec-6-7) |
| `SetImpulses1` | `botimp.qc` | [§1.9](01-one-server-frame.md#sec-1-9) |
| `SetImpulses2` | `botimp.qc` | [§1.9](01-one-server-frame.md#sec-1-9) |
| `SetPlayerInfo` | `lists.qc` | [§7.12](07-moving-like-a-player.md#sec-7-12) |
| `SetWeapon` | `weapons.qc` | [§6.12](06-looking-and-firing.md#sec-6-12) |
| `sound` | `botai.qc` | [§3.6](03-noticing-an-enemy.md#sec-3-6) |
| `spawn_load` | `marker.qc` | [§2.4](02-the-waypoint-graph.md#sec-2-4) |
| `spawn_marker` | `marker.qc` | [§2.3](02-the-waypoint-graph.md#sec-2-3) |
| `spawn_tdeath` | `triggers.qc` | [§5.6](05-following-a-route.md#sec-5-6) |
| `spawn_tfog` | `triggers.qc` | [§5.6](05-following-a-route.md#sec-5-6) |
| `SpawnBlood` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `SpawnBot` | `botimp.qc` | [§1.7](01-one-server-frame.md#sec-1-7) |
| `SpectatorConnect` | `observ.qc` | [§1.9](01-one-server-frame.md#sec-1-9) |
| `spikeshooter_use` | `misc.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `sprint` | `defs.qc` | [§C.3](#sec-c-3) |
| `sprint_netname` | `names.qc` | [§C.3](#sec-c-3) |
| `StartFrame` | `world.qc` | [§1.3](01-one-server-frame.md#sec-1-3) |
| `StartItem` | `items.qc` | [§2.3](02-the-waypoint-graph.md#sec-2-3) |
| `stuffcmd` | `defs.qc` | [§C.3](#sec-c-3) |
| `SUB_CalcMove` | `subs.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `SUB_regen` | `items.qc` | [§2.8](02-the-waypoint-graph.md#sec-2-8) |
| `SUB_UseTargets` | `subs.qc` | [§5.10](05-following-a-route.md#sec-5-10) |
| `SuperDamageSound` | `weapons.qc` | [§6.7](06-looking-and-firing.md#sec-6-7) |

**T**

| Function | File | Explained in |
|---|---|---|
| `T_Damage` | `combat.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `T_RadiusDamage` | `combat.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `TeamArmorDam` | `combat.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `teleport_touch` | `triggers.qc` | [§5.6](05-following-a-route.md#sec-5-6) |
| `TestBottomBlock` | `botutil.qc` | [§8.6](08-avoiding-hazards.md#sec-8-6) |
| `TestTopBlock` | `botutil.qc` | [§8.6](08-avoiding-hazards.md#sec-8-6) |
| `ThrowGib` | `player.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `thud_touch` | `botphys.qc` | [§7.3](07-moving-like-a-player.md#sec-7-3) |
| `ToggleFrogbot` | `botimp.qc` | [§1.9](01-one-server-frame.md#sec-1-9) |
| `train_touch` | `plats.qc` | [§7.3](07-moving-like-a-player.md#sec-7-3) |
| `TravelTime` | `marker.qc` | [§2.5](02-the-waypoint-graph.md#sec-2-5) |
| `trigger_changelevel` | `client.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `trigger_counter` | `triggers.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `trigger_hurt` | `triggers.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `trigger_multiple` | `triggers.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `trigger_once` | `triggers.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `trigger_onlyregistered` | `triggers.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `trigger_push` | `triggers.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `trigger_secret` | `triggers.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `trigger_setskill` | `triggers.qc` | [§B.2](appendix-b-waypoint-format.md#sec-b-2) |
| `trigger_teleport` | `triggers.qc` | [§2.3](02-the-waypoint-graph.md#sec-2-3) |

**U**

| Function | File | Explained in |
|---|---|---|
| `UpdateFrags` | `lists.qc` | [§C.3](#sec-c-3) |
| `UpdateGoal` | `botai.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `UpdateGoalEntity` | `botai.qc` | [§4.8](04-choosing-a-goal.md#sec-4-8) |
| `UpdateTotalDamage` | `botai.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `UpdateWeapons` | `botai.qc` | [§4.4](04-choosing-a-goal.md#sec-4-4) |

**V**

| Function | File | Explained in |
|---|---|---|
| `VelocityForArrow` | `botphys.qc` | [§7.5](07-moving-like-a-player.md#sec-7-5) |
| `VelocityForDamage` | `player.qc` | [§1.6](01-one-server-frame.md#sec-1-6) |
| `Visible_360` | `botutil.qc` | [§3.5](03-noticing-an-enemy.md#sec-3-5) |
| `Visible_infront` | `botutil.qc` | [§3.5](03-noticing-an-enemy.md#sec-3-5) |

**W**

| Function | File | Explained in |
|---|---|---|
| `W_Attack` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `W_BestWeapon` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `W_ChangeWeapon` | `weapons.qc` | [§6.6](06-looking-and-firing.md#sec-6-6) |
| `W_FireAxe` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `W_FireLightning` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `W_FireShotgun` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `W_FireSpikes` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `W_SetCurrentAmmo` | `weapons.qc` | [§6.8](06-looking-and-firing.md#sec-6-8) |
| `weapon_nailgun` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `weapon_rocketlauncher` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `weapon_supernailgun` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `weapon_supershotgun` | `items.qc` | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `weapon_touch` | `items.qc` | [§4.8](04-choosing-a-goal.md#sec-4-8) |
| `worldspawn` | `world.qc` | [§1.2](01-one-server-frame.md#sec-1-2) |
| `WriteName` | `names.qc` | [§C.3](#sec-c-3) |
| `WriteName_apply` | `names.qc` | [§C.3](#sec-c-3) |

## C.7 Who calls the waypoint code {#sec-c-7}

[Chapter 2](02-the-waypoint-graph.md) explains how the waypoint graph is built and read. [Table C.32](#table-c-32) lists its functions by the moment at which they run.

###### Table C.32 — The functions of the waypoint load and lookups, with their callers {#table-c-32}

| Function | File | When | Called by |
|---|---|---|---|
| `spawn_marker` | `marker.qc` | map load | `N` |
| `AddToQue`, `AddToQue_apply` | `marker.qc` | map load | `N`, the spawn functions of queued entities; `LSQ` (the second only) |
| `info_player_deathmatch` | `client.qc` | map load | the engine, at spawn |
| `StartItem` | `items.qc` | map load | the item spawn functions |
| `PlaceItem` | `items.qc` | map load | the engine, as `StartItem`'s think 0.2 s after the item spawns |
| `trigger_teleport` | `triggers.qc` | map load | the engine, at spawn |
| `info_teleport_destination` | `triggers.qc` | map load | the engine, at spawn |
| `GetSource` | `triggers.qc` | map load | the engine, as `info_teleport_destination`'s think 0.1 s after it spawns |
| `set_view_ofs_z` | `marker.qc` | map load | `func_door`, `func_door_secret`, `func_button`, `func_plat`, `func_train_find` |
| `LoadMarkers` | `marker.qc` | `dropper`'s think | `InitFrogbots` |
| `map_dm6`, `map_dm4`, `map_ztndm3` | `map_dm6.qc`, `map_dm4.qc`, `map_ztndm3.qc` | `dropper`'s think | `LoadMarkers` |
| `N`, `LSQ` | `marker.qc` | `dropper`'s think | the map function |
| `G1` to `G24` | `marker.qc` | `dropper`'s think | the map function; for `G19` to `G24` also the item spawn functions `item_cells`, `item_shells`, `item_spikes`, `item_weapon`, `weapon_nailgun`, `weapon_supernailgun` and `weapon_supershotgun` |
| `Z1` to `Z16` | `marker.qc` | `dropper`'s think | the map function (`Z14` to `Z16` are compiled but no map calls them) |
| `Set_sub_arrival_time` | `marker.qc` | `dropper`'s think | `Z1` to `Z16` |
| `spawn_load` | `marker.qc` | `dropper`'s think | `LoadMarkers` |
| `InvalidMap` | `marker.qc` | when a bot is asked for | `AddBot`, `BecomeBot`, `LoadPlayer_apply` |
| `Calc_G_time_1` | `marker.qc` | loader's think | the engine, as the first loader's first think |
| `TravelTime` | `marker.qc` | loader's think | `Calc_G_time_1` |
| `Calc_G_time_2` | `marker.qc` | loader's think | the engine, as each loader's think on every later frame |
| `Calc_G_time_2_apply` | `marker.qc` | loader's think | `Calc_G_time_2` |
| `Z1_marker` to `Z16_marker`, `S1_time_` to `S32_time_` | `marker.qc` | play | `BestEnemy`, `EvalGoal`, `EvalGoal2`, `UpdateGoal`, `EvalPath`, `frogbot_marker_touch`, through `.zone_marker` and `.sub_arrival_time`; `NonTeleport` calls only `.zone_marker` |
| `ExistsPath` | `marker.qc` | play | `frogbot_marker_touch` |
| `AssignVirtualGoal` | `marker.qc` | play and map load | `PlaceItem`, `SUB_regen`, `MatchStartItem` and the item touch functions (`health_touch`, `item_megahealth_rot`, `armor_touch`, `weapon_touch`, `ammo_touch`, `powerup_touch`) |

*All of it is Field's code except `StartItem` and `trigger_teleport`, which are id's code as modified by Field. Both builds give the same label for every function in the table. Three of Field's functions replace one of id's and keep some of its text: `info_player_deathmatch` 7 tokens, `PlaceItem` 60 of its 145 and `info_teleport_destination` 16 of its 25. `info_player_deathmatch` contains lines that Field marks as CTF code.*

## C.8 Who calls the perception code {#sec-c-8}

[Chapter 3](03-noticing-an-enemy.md) explains how a bot notices and chooses an enemy. [Table C.33](#table-c-33) lists the functions of the think pass, and [Table C.34](#table-c-34) those that run at a sound or a hit, outside any think.

###### Table C.33 — The functions of the think pass that notice an enemy {#table-c-33}

| Function | File, lines | Called by | Explained in |
|---|---|---|---|
| `FrameAI` → SetEnemy | `botai.qc` 1846–1904 | `StartFrame` ([§1.4](01-one-server-frame.md#sec-1-4)); a bot's think with `AWARE_SURROUNDINGS` | [§3.4](03-noticing-an-enemy.md#sec-3-4) |
| `BestEnemy` | `botai.qc` 107–164 | SetEnemy (1882, 1897, 1903); `FrameAI`'s think for a human (2189) | [§3.3](03-noticing-an-enemy.md#sec-3-3) |
| `Visible_360` | `botutil.qc` 102–126 | SetEnemy (1855, 1875); `check_sound` at a sound | [§3.5](03-noticing-an-enemy.md#sec-3-5) |
| `Visible_infront` | `botutil.qc` 135–168 | SetEnemy (1890) | [§3.5](03-noticing-an-enemy.md#sec-3-5) |
| `NonTeleport` | `botutil.qc` 82–94 | `Visible_360`, `Visible_infront`, only with `game_look_cheat` | [the look cheat, §3.5](03-noticing-an-enemy.md#the-look-cheat-and-nonteleport) |
| `FrameAI` → SetMouse, the aim trace | `botai.qc` 2064–2081 | the bot's think | [§6.4](06-looking-and-firing.md#sec-6-4); its switch of enemy in [§3.4](03-noticing-an-enemy.md#sec-3-4) |

*All of it is Field's code, and none of these functions has a counterpart in id's QuakeC.*

###### Table C.34 — The functions that run at a sound or a hit {#table-c-34}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `sound` | `botai.qc` 94–99 | 106 calls in 11 files | Field's code, declared in place of id's builtin | [§3.6](03-noticing-an-enemy.md#sec-3-6) |
| `sound_apply` | `defs.qc` 1160 | `sound` | engine builtin #8, id's `sound` under another name | [§3.6](03-noticing-an-enemy.md#sec-3-6) |
| `check_sound` | `botai.qc` 65–86 | `sound`; `button_fire` (`buttons.qc`), `multi_trigger` and `play_teleport` (`triggers.qc`) | Field's code | [§3.6](03-noticing-an-enemy.md#sec-3-6) |
| `spawn_tfog` | `triggers.qc` 239–263 | `teleport_touch` (`triggers.qc` 337, 344); `PutClientInServer` (`client.qc` 667) | id's code as modified by Field | [§3.6](03-noticing-an-enemy.md#sec-3-6) |
| `T_Damage`, one block | `combat.qc` 144–158 | damage code | Field's code; it replaces id's `T_Damage` and keeps about 45% of id's tokens, but this block is not in id's version | [§3.7](03-noticing-an-enemy.md#sec-3-7); the rest in [Chapter 6](06-looking-and-firing.md) |

*`button_fire`, `multi_trigger` and `play_teleport` are id's code as modified by Field. The modification that matters here is two added lines in each that credit the sound to a player, and for the teleport flash also the change to `spawn_tfog` that records the player.*

## C.9 Who calls the goal code {#sec-c-9}

[Chapter 4](04-choosing-a-goal.md) explains how a bot chooses its goal. [Table C.35](#table-c-35) lists the functions of the think pass, [Table C.36](#table-c-36) those that make an item or a player a candidate, and [Table C.37](#table-c-37) those that run at a pickup, a hit or a death.

###### Table C.35 — The functions of the think pass that choose a goal {#table-c-35}

| Function | File, lines | Called by | Explained in |
|---|---|---|---|
| `FrameAI` → SetGoalentity | `botai.qc` 1906–1911 | `StartFrame` ([§1.4](01-one-server-frame.md#sec-1-4)); a bot's think with `AWARE_SURROUNDINGS` | [§4.1](04-choosing-a-goal.md#sec-4-1); refreshes in [§4.8](04-choosing-a-goal.md#sec-4-8) |
| `FrameAI`, the weapon-update block | `botai.qc` 1812–1819 | every think of a listed player, bot or human | [when the desires change, §4.8](04-choosing-a-goal.md#when-desires-change) |
| `UpdateGoal` | `botai.qc` 303–540 | `FrameAI` → SetGoalentity | [§4.3](04-choosing-a-goal.md#sec-4-3), [§4.7](04-choosing-a-goal.md#sec-4-7) |
| `EvalGoal` | `botai.qc` 172–235 | `UpdateGoal`, once per candidate item | [§4.5](04-choosing-a-goal.md#sec-4-5), [§4.6](04-choosing-a-goal.md#sec-4-6) |
| `EvalGoal2` | `botai.qc` 243–295 | `UpdateGoal`, once per candidate item | [§4.7](04-choosing-a-goal.md#sec-4-7) |
| `goal_client`, `goal_client6` | `client.qc` 1513–1533 | `UpdateGoal`, through the enemy's `.desire` | [the enemy, §4.4](04-choosing-a-goal.md#the-enemy) |
| `goal_NULL` and the 24 other item desires | `items.qc` 50–1586 | `EvalGoal`, through the item's `.desire` | [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `UpdateWeapons` | `botai.qc` 665–804 | the weapon-update block; `NewItems` at spawn | [weapons and ammunition, §4.4](04-choosing-a-goal.md#weapons-and-ammunition) |

*All of it is Field's code, although the desire functions sit in two of id's files. [Chapter 2](02-the-waypoint-graph.md) explains the goal tables that `UpdateGoal` reads ([§2.8](02-the-waypoint-graph.md#sec-2-8)), [Chapter 1](01-one-server-frame.md) explains `NewItems`, `ResetItems` and `SetAttribs` ([Table 1.2](01-one-server-frame.md#table-1-2) and [Table 1.8](01-one-server-frame.md#table-1-8)), and `check_marker`, which every touch function calls first, belongs to [Chapter 5](05-following-a-route.md).*

###### Table C.36 — The functions that make an item or a player a candidate {#table-c-36}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| Item spawn functions (`item_health`, `item_armor1`, `weapon_rocketlauncher`, `item_shells` and the rest) | `items.qc` 148–1478 | the engine, at map load | id's code as modified by Field | goal numbers in [§4.3](04-choosing-a-goal.md#sec-4-3); desires in [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `ClientConnect_apply` | `client.qc` 1535–1562 | `AddBot`, `ClientConnect` ([§1.2](01-one-server-frame.md#sec-1-2)) | Field's code, replacing id's `ClientConnect` | [§4.3](04-choosing-a-goal.md#sec-4-3); [the enemy, §4.4](04-choosing-a-goal.md#the-enemy) |
| `DropBackpack` | `items.qc` 1726–1820 | `PlayerDie` (`player.qc` 595), at a death | Field's code; it replaces id's `DropBackpack` and keeps id's toss, ammunition copy and two-minute removal (47% of id's tokens) | [§4.3](04-choosing-a-goal.md#sec-4-3) |
| `InitDynamicItem`, `LocateDynamicItem` | `items.qc` 1568–1578, 1517–1549 | `DropBackpack`; then the backpack's own think, every 1 s while it moves | Field's code | [§4.3](04-choosing-a-goal.md#sec-4-3) |

###### Table C.37 — The functions that run at a pickup, a hit or a death {#table-c-37}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `UpdateTotalDamage` | `botai.qc` 565–657 | `NewItems` at spawn; `health_touch`, `armor_touch`, `item_megahealth_rot`; `T_Damage` (`combat.qc` 188–234); the regeneration rune | Field's code | [health and armor, §4.4](04-choosing-a-goal.md#health-and-armor) |
| `UpdateGoalEntity` | `botai.qc` 548–557 | the item touch functions and `BackpackTouch`, with `self` the item | Field's code | [§4.8](04-choosing-a-goal.md#sec-4-8) |
| `weapon_touch`, `ammo_touch`, `BackpackTouch` | `items.qc` 523, 838, 1588 | the engine, when a player touches the item | id's code as modified by Field | [§4.8](04-choosing-a-goal.md#sec-4-8); respawn times in [§4.5](04-choosing-a-goal.md#sec-4-5) |
| `health_touch`, `armor_touch`, `powerup_touch` | `items.qc` 191, 298, 1203 | the engine, when a player touches the item | Field's code; each replaces id's function and keeps 41–49% of id's tokens | [§4.8](04-choosing-a-goal.md#sec-4-8); `armor_touch`'s `HURT_SELF` in [§4.4](04-choosing-a-goal.md#sec-4-4) |
| `lose_artifact_invulnerability`, `_envirosuit`, `_invisibility`, `_super_damage` | `items.qc` 1335–1499 | `ResetItems` at a death; `PlayerPostThink_apply` when a powerup runs out; for invulnerability also `ForceGib` at a match start | Field's code | [powerups, §4.4](04-choosing-a-goal.md#powerups) |

## C.10 Who calls the route code {#sec-c-10}

[Chapter 5](05-following-a-route.md) explains how a bot follows its route. [Table C.38](#table-c-38) lists the functions of the think pass, [Table C.39](#table-c-39) those that run when a player touches something or a projectile thinks, and [Table C.40](#table-c-40) id's movers on the route.

###### Table C.38 — The functions of the think pass that follow a route {#table-c-38}

| Function | File, lines | Called by | Explained in |
|---|---|---|---|
| `FrameAI`, the nearest-waypoint block | `botai.qc` 1821–1827 | every think of a listed player, bot or human, while it can take damage | [§5.3](05-following-a-route.md#sec-5-3) |
| `FrameAI` → SetPath | `botai.qc` 1913–1918 | `StartFrame` ([§1.4](01-one-server-frame.md#sec-1-4)); a bot's think with `AWARE_SURROUNDINGS` | [§5.1](05-following-a-route.md#sec-5-1) |
| `FrameAI` → SetArrows, with dodging | `botai.qc` 1920–1997 | as SetPath | [§5.8](05-following-a-route.md#sec-5-8) |
| `LocateMarker` | `marker.qc` 82–110 | `FrameAI` 1825 and 1994; `teleport_touch`; the dropped-item functions in `items.qc` (`InitDynamicItem`, `LocateDynamicItem`, `BackpackTouch`; `RuneTouch` in the rune mode) | [§5.3](05-following-a-route.md#sec-5-3) |
| `frogbot_marker_touch` | `botai.qc` 901–1099 | SetPath | [§5.4](05-following-a-route.md#sec-5-4) to [§5.7](05-following-a-route.md#sec-5-7) |
| `ExistsPath` | `marker.qc` 222–237 | `frogbot_marker_touch` | [§5.4](05-following-a-route.md#sec-5-4) |
| `EvalPath` | `botai.qc` 812–893 | `frogbot_marker_touch`, up to seven times per step | [§5.5](05-following-a-route.md#sec-5-5) |
| `BestArrowForDirection` | `botutil.qc` 8–74 | SetArrows; also `AvoidHazards`, `RunAlongEdge` and `AvoidEdge` in the pre-physics pass ([Chapter 8](08-avoiding-hazards.md)) | [§5.8](05-following-a-route.md#sec-5-8) |

*All of it is Field's code. `LocateMarker` also runs at a touch. `frogbot_marker_touch` and `EvalPath` read route times through the fields `.zone_marker` and `.sub_arrival_time`, whose functions are in [Table C.32](#table-c-32). `EvalLook` and `BestLook`, which the step calls when the chosen link has no description, are [Chapter 6](06-looking-and-firing.md)'s. `NewVelocityForArrow`, which turns a hazard's arrow into velocity, is [Chapter 8](08-avoiding-hazards.md)'s.*

###### Table C.39 — The functions that run at a touch or in a projectile's think {#table-c-39}

| Function | File, lines | Called by | Explained in |
|---|---|---|---|
| `marker_touch` | `marker.qc` 68–73 | the engine, when a player's box overlaps a placed waypoint, a spawn spot or a teleport destination, or touches a door with health or a name, such as the dm6 door (`doors.qc` 440–448) | [§5.3](05-following-a-route.md#sec-5-3) |
| `check_marker` | `marker.qc` 44–60 | `marker_touch`; the touch functions of items, buttons, secret doors, lifts, trains and teleporters, on frames with `marker_time` | [§5.3](05-following-a-route.md#sec-5-3) |
| `ExplodeAlert` | `botai.qc` 1600–1629 | `GrenadeAlert1`, `GrenadeAlert2`, `RocketAlert` | [§5.6](05-following-a-route.md#sec-5-6) |
| `GrenadeAlert1`, `GrenadeAlert2` | `botai.qc` 1638–1643, 1631–1636 | a grenade's think 1 s after launch (`W_Attack`, `weapons.qc` 1120–1122), then 0.75 s later | [§5.6](05-following-a-route.md#sec-5-6) |
| `RocketAlert` | `botai.qc` 1645–1654 | a rocket's think from launch, every 0.5 s (`W_Attack`, `weapons.qc` 1181–1183) | [§5.6](05-following-a-route.md#sec-5-6) |
| `teleport_touch` | `triggers.qc` 322–391 | the engine, when a player touches a teleporter | [§5.6](05-following-a-route.md#sec-5-6) |

*All of it is Field's code. `teleport_touch` replaces id's function and keeps 45% of id's tokens.*

###### Table C.40 — The functions of doors and teleporters on the route {#table-c-40}

| Function | File, lines | Called by | Explained in |
|---|---|---|---|
| `door_killed`, `door_use`, `door_go_up`, `door_go_down` | `doors.qc` 174–180, 127–152, 81–99, 66–79 | `T_Damage` when the door's health runs out; the door's own thinks | [§5.10](05-following-a-route.md#sec-5-10) |
| `SUB_CalcMove`, `SUB_UseTargets` | `subs.qc` 46–78, 118–153 | `door_go_up`, `door_go_down` | [§5.10](05-following-a-route.md#sec-5-10) |
| `spawn_tfog`, `spawn_tdeath` | `triggers.qc` 239–263, 304–320 | `teleport_touch`; `PutClientInServer` at every spawn | [§5.6](05-following-a-route.md#sec-5-6); the fog's sound in [§3.6](03-noticing-an-enemy.md#sec-3-6) |

*All of it is id's code as modified by Field.*

## C.11 Who calls the aiming and firing code {#sec-c-11}

[Chapter 6](06-looking-and-firing.md) explains how a bot looks, aims and fires. [Table C.41](#table-c-41) lists the functions of the think pass, and [Table C.42](#table-c-42) those that run on the fire clock, after physics or at a touch. The other three tables cover the shared weapon and damage code by contract, that is, by what each function promises the code that calls it: [Table C.43](#table-c-43) for choosing and holding a weapon, [Table C.44](#table-c-44) for the shot and [Table C.45](#table-c-45) for the hit.

###### Table C.41 — The functions of the think pass that look, aim and choose a weapon {#table-c-41}

| Function | File, lines | Called by | Explained in |
|---|---|---|---|
| `FrameAI` → SetMouse | `botai.qc` 1999–2172 | `StartFrame`; a bot's think with `AWARE_SURROUNDINGS` | [§6.4](06-looking-and-firing.md#sec-6-4) |
| `BestLook` | `botai.qc` 1107–1188 | SetMouse when there is no look target; `frogbot_marker_touch` 1096 ([§5.7](05-following-a-route.md#sec-5-7)) | [§6.3](06-looking-and-firing.md#sec-6-3) |
| `EvalLook` | `botai.qc` 30–57 | `BestLook`, once per link of the linked marker | [§6.3](06-looking-and-firing.md#sec-6-3) |
| `FrameAI` → SelectWeapon | `botai.qc` 2174–2179 | as SetMouse, on 40% of thinks | [§6.6](06-looking-and-firing.md#sec-6-6) |
| `SelectWeapon` | `botai.qc` 1571–1592 | `FrameAI` → SelectWeapon | [§6.6](06-looking-and-firing.md#sec-6-6) |
| `DesiredWeapon` | `botai.qc` 1429–1534 | `SelectWeapon` | [§6.6](06-looking-and-firing.md#sec-6-6) |
| `RocketSafe` | `botai.qc` 1397–1421 | `DesiredWeapon` | [§6.6](06-looking-and-firing.md#sec-6-6) |
| `CheckNewWeapon` | `botai.qc` 1542–1563 | `SelectWeapon`; in a fire decision, `SetFireButton` 1231 | [§6.6](06-looking-and-firing.md#sec-6-6) |

*All of it is Field's code.*

###### Table C.42 — The functions that fire, turn the view and set up self-damage {#table-c-42}

| Function | File, lines | Called by | Stage | Explained in |
|---|---|---|---|---|
| `FrameAI`, the fire check | `botai.qc` 2234–2254 | every frame, for each listed bot that can take damage; the fire decision only when due | think pass, after the think | [§6.7](06-looking-and-firing.md#sec-6-7) |
| `SetFireButton` | `botai.qc` 1196–1389 | the fire check, when due | fire decision | [§6.7](06-looking-and-firing.md#sec-6-7) |
| `PlayerPostThink_apply`, weapon and turning blocks | `client.qc` 1107–1149, 1311–1390 | `FrogbotPostPhysics` (home of both: [Chapter 7](07-moving-like-a-player.md)) | post-physics | [§6.5](06-looking-and-firing.md#sec-6-5) |
| `armor_touch`, the `HURT_SELF` lines | `items.qc` 317–330 | the engine, when a player touches armor | engine physics | [§6.6](06-looking-and-firing.md#sec-6-6) |

*All of it is Field's code. `PlayerPostThink_apply` replaces id's `PlayerPostThink` and keeps 17% of id's tokens; `armor_touch` replaces id's function and keeps 47% ([Table C.37](#table-c-37)).*

###### Table C.43 — Choosing and holding a weapon, by contract {#table-c-43}

| Function | File, lines | Contract | Lineage |
|---|---|---|---|
| `W_Attack` | `weapons.qc` 961–1215 | called by `PlayerPostThink_apply` 1148; fires the current weapon, sets `.attack_finished`; launches rockets (1000 units/s, `RocketAlert` as think) and grenades (600 forward, 200 up) itself | Field's code (replaces id's; about 38% of id's tokens; CTF rune lines) |
| `W_ChangeWeapon` | `weapons.qc` 1239–1322 | called by `PlayerPostThink_apply` 1130; maps impulses 1–9 to weapons, refuses a weapon the player lacks or cannot feed | Field's code (replaces id's; 36%); calls `SetWeapon`, CTF-marked third-party code that only sets `.weapon` at default settings |
| `W_SetCurrentAmmo` | `weapons.qc` 852–917 | sets `.currentammo`, the view model and the ammo icon | id's code as modified by Field |
| `W_BestWeapon` | `weapons.qc` 919–940 | best weapon with ammo when the current one runs dry; never a launcher | id's code as modified by Field |
| `CycleWeaponCommand`, `CycleWeaponReverseCommand` | `weapons.qc` 1331–1408, 1417–1490 | impulses 10 and 12; a bot never sends them | id's code as modified by Field |

*[Table C.43](#table-c-43), [Table C.44](#table-c-44) and [Table C.45](#table-c-45) give the lineage for the QuakeWorld build, or for NetQuake where a function exists only there. Percentages are the share of id's tokens a replaced function keeps.*

###### Table C.44 — Firing and animation, by contract {#table-c-44}

| Function | File | Contract | Lineage |
|---|---|---|---|
| `W_FireShotgun`, `FireBullets` | `weapons.qc` | 6 pellets of 4 damage with spread (0.04, 0.04); the super shotgun 14 with (0.14, 0.08) | id's code as modified by Field; `FireBullets` Field's code in the QuakeWorld build (replaces id's; 47%) |
| `W_FireSpikes`, `launch_spike` | `weapons.qc` | nails at 1000 units/s from 16 units above the origin, 9 or 18 damage | Field's code (replaces id's; 49%; CTF lines); id's code as modified by Field |
| `W_FireLightning`, `LightningDamage`, `LightningHit` | `weapons.qc` | 600-unit trace, 30 damage per cell; discharges all cells under water | id's code as modified by Field |
| `SpawnBlood`, `crandom` | `weapons.qc` | blood effect; a random number from −1 to 1 | id's code as modified by Field; id's code |
| `SuperDamageSound` | `weapons.qc` | quad sound, at most once a second | id's code as modified by Field (with CTF rune lines) |
| `player_shot1`, `player_axe1`–`player_axed1`, `player_rocket1`, `player_nail1`, `player_light1`, `muzzleflash` (QuakeWorld) | `player.qc` | attack animations; the nail and lightning frames refire while `.button0` is down | id's code; `player_nail1` and `player_light1` id's code as modified by Field |

###### Table C.45 — Damage and display, by contract {#table-c-45}

| Function | File | Contract | Lineage |
|---|---|---|---|
| `T_Damage` | `combat.qc` | called by the weapon functions and projectile touches; applies quad, armor (`TeamArmorDam`), knockback, health, pain or death | Field's code (replaces id's; 48%) |
| `T_RadiusDamage`, `CanDamage` | `combat.qc` | 120 − half the distance within 160 units, to targets `CanDamage` can see; half to the attacker, applied last | Field's code (replaces id's; 41%); id's code as modified by Field |
| `TeamArmorDam` | `combat.qc` | protects a teammate's armor under the `armorplay` option | Field's code |
| `PlayerPain` | `player.qc` | pain animation and sound | id's code as modified by Field |
| `FixedAngle` | `mathutil.qc` | NetQuake only: rounds a displayed angle | Field's code |

## C.12 Who calls the movement code {#sec-c-12}

[Chapter 7](07-moving-like-a-player.md) explains how a bot moves. [Table C.46](#table-c-46) lists the functions that run before the engine's move, and [Table C.47](#table-c-47) those that run during it and after it.

###### Table C.46 — The functions of friction, acceleration and the jump {#table-c-46}

| Function | File, lines | Called by | Explained in |
|---|---|---|---|
| `FrameAI`, the bot half of the pre-physics pass | `botai.qc` 1682–1740 | `StartFrame` | [§7.1](07-moving-like-a-player.md#sec-7-1) |
| `DoubleFriction` (NetQuake only) | `botphys.qc` 252–266 | pre-physics pass, 1695 | [§7.4](07-moving-like-a-player.md#sec-7-4) |
| `DoFriction` | `botphys.qc` 275–324 | pre-physics pass, 1699 | [§7.4](07-moving-like-a-player.md#sec-7-4) |
| `VelocityForArrow` | `botphys.qc` 76–243 | pre-physics pass, 1737; `NewVelocityForArrow` (`botthink.qc` 26, [Chapter 8](08-avoiding-hazards.md)) | [§7.5](07-moving-like-a-player.md#sec-7-5) |
| `FrameAI`, the pre-think pass | `botai.qc` 2258–2346 | `StartFrame` | [§7.3](07-moving-like-a-player.md#sec-7-3) |
| `PlayerPreThink_apply` | `client.qc` 815–1062 | pre-think pass, 2308; id's `PlayerPreThink` entry for humans | [§7.7](07-moving-like-a-player.md#sec-7-7) |

*All of it is Field's code. `PlayerPreThink_apply` replaces id's `PlayerPreThink` and keeps 15% of id's tokens, but its water, water-jump and jump blocks are id's NetQuake `WaterMove`, `CheckWaterJump` and `PlayerJump` written inline.*

###### Table C.47 — The functions that run in the engine's move and after it {#table-c-47}

| Function | File, lines | Called by | Explained in |
|---|---|---|---|
| `thud_touch` | `botphys.qc` 333–339 | the engine, as the bot's touch function during its move; installed by `PutClientInServer` (`client.qc` 626) | [§7.3](07-moving-like-a-player.md#sec-7-3) |
| `player_run_` | `player.qc` 91–121 | the engine, as the bot's think every 0.1 s, after its move | [§7.8](07-moving-like-a-player.md#sec-7-8) |
| `player_run` | `player.qc` 123–129 | the last frame of each weapon and pain animation; `W_SetCurrentAmmo` | [§7.8](07-moving-like-a-player.md#sec-7-8) |
| `FrogbotPostPhysics` | `botphys.qc` 347–426 | the engine, as the think of `postphysics`, whose `nextthink` `StartFrame` sets to 0.001 | [§7.3](07-moving-like-a-player.md#sec-7-3) |
| `obstruction` | `botphys.qc` 9–66 | `FrogbotPostPhysics` 359 | [§7.8](07-moving-like-a-player.md#sec-7-8) |
| `PlayerPostThink_apply` | `client.qc` 1105–1413 | `FrogbotPostPhysics` 385; id's `PlayerPostThink` entry for humans | [§7.8](07-moving-like-a-player.md#sec-7-8) |
| `SetPlayerInfo` (QuakeWorld only) | `lists.qc` 373–411 | `FrogbotPostPhysics` 402, under the proxy option | [§7.12](07-moving-like-a-player.md#sec-7-12) |

*All of it is Field's code except `player_run_`, which is id's code as modified by Field. `PlayerPostThink_apply` replaces id's `PlayerPostThink` and keeps 17% of id's tokens. Its weapon and turning blocks are explained in [§6.5](06-looking-and-firing.md#sec-6-5) and [§6.7](06-looking-and-firing.md#sec-6-7).*

## C.13 Who calls the hazard code {#sec-c-13}

[Chapter 8](08-avoiding-hazards.md) explains how a bot avoids falling. [Table C.48](#table-c-48) lists the functions that decide and turn the bot, and [Table C.49](#table-c-49) those that test the floor and simulate a flight.

###### Table C.48 — The functions that decide what to do about a hazard {#table-c-48}

| Function | File, lines | Called by | Explained in |
|---|---|---|---|
| `FrameAI`, the `Remove_Obstacles` and `Restore_Obstacles` blocks | `botai.qc` 1673–1680, 1780–1787 | `StartFrame` | [§8.1](08-avoiding-hazards.md#sec-8-1) |
| `AvoidHazards` | `botthink.qc` 36–207 | pre-physics pass, `botai.qc` 1738 | [§8.1](08-avoiding-hazards.md#sec-8-1) to [§8.5](08-avoiding-hazards.md#sec-8-5) |
| `NewVelocityForArrow` | `botthink.qc` 19–28 | `AvoidHazards` 91; `AvoidEdge` 227; `RunAlongEdge` 273 | [§8.4](08-avoiding-hazards.md#sec-8-4) |
| `BestArrowForDirection` | `botutil.qc` 8–74 | `AvoidHazards` 90; `AvoidEdge` 226; `RunAlongEdge` 272; SetArrows ([Table C.38](#table-c-38)) | [§5.8](05-following-a-route.md#sec-5-8) |
| `VelocityForArrow` | `botphys.qc` 76–243 | `NewVelocityForArrow` 26; the pre-physics pass ([Table C.46](#table-c-46)) | [§7.5](07-moving-like-a-player.md#sec-7-5) |
| `AvoidEdge` | `botthink.qc` 215–230 | `AvoidHazards` 165, 202; `RunAlongEdge` 255, 265 | [§8.7](08-avoiding-hazards.md#sec-8-7) |
| `RunAlongEdge` | `botthink.qc` 238–276 | `AvoidHazards` 179 | [§8.7](08-avoiding-hazards.md#sec-8-7) |

###### Table C.49 — The functions that probe the floor and simulate a flight {#table-c-49}

| Function | File, lines | Called by | Explained in |
|---|---|---|---|
| `FallSpot` | `botutil.qc` 176–215 | `AvoidHazards`, eight calls from 124 to 195; `CanJumpOver` 365, 383 | [§8.5](08-avoiding-hazards.md#sec-8-5) |
| `TestTopBlock` | `botutil.qc` 223–276 | `AvoidHazards` 129; `CanJumpOver` 370 | [§8.5](08-avoiding-hazards.md#sec-8-5) |
| `TestBottomBlock` | `botutil.qc` 284–337 | `CanJumpOver` 371 | [§8.6](08-avoiding-hazards.md#sec-8-6) |
| `CanJumpOver` | `botutil.qc` 345–452 | `AvoidHazards` 155, 158, 199; `RunAlongEdge` 243, 246 | [§8.6](08-avoiding-hazards.md#sec-8-6) |
| `droptofloor`, `traceline`, `pointcontents`, `findradius` | engine builtins | `FallSpot`; `TestTopBlock`, `TestBottomBlock`, `RunAlongEdge`; `FallSpot`; `CanJumpOver` | [§8.5](08-avoiding-hazards.md#sec-8-5) |

*In both tables every QuakeC function or block is Field's code, and both builds compile the same function text. Builtins belong to the engine.*
