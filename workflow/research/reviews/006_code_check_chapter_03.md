# Review 006 — Chapter 3 checked against the code

[Chapter 3](../../../content/docs/03-noticing-an-enemy.md) · [Claims](../claims.md) · [Classification](../classification.md#chapter-3) · [Lineage](../lineage.md) · [Example](../example.md)

Task `code_check_03`, 20 December 2026. This is the chapter's only code check (plan entry `"recheck": false`). Reviewer stance: a skeptical QuakeC programmer with the stored 0.12c source open (`workflow/code/0.12c/src`, tabs read as four spaces), the stored 0.13 source for §3.11, `lineage.json` for labels and `code_inventory.md` §8 for the 0.13 rows. Two engine and compiler files were fetched for this review to settle what a value-less `return` yields (F5, F6) and what calling a null function field does (F9); they are recorded as L24. Nothing was compiled or run.

**Verdict: `repair`.** Every excerpt matches the source. Every caller and call-graph edge in Table 3.1 exists, and every lineage label agrees with `lineage.json` under the mapping of lineage.md §10. The classification in Table 3.3 recounts as 1 map data, 9 tuned, 2 derived, 0 skill, 13 general logic and 2 server-option rows, as the ledger says, and every decisive input carries a defensible class. No skill field is read on any path of the chapter. The chapter's main answer stands: whom to fight is chosen from route times between waypoints, perception only decides what the bot looks at, and only `lookcheat` lets it see through walls. But one sentence the reader is likely to act on is false: §3.4 says that while `NOTARGET_ENEMY` is set the bot "neither chooses, sees nor hears an enemy", and two writers of `.enemy` ignore the bit (F1). Three further statements are incomplete in ways that a reader would get wrong (F2 the bot itself as look target, already stated in Chapter 6; F3 dead candidates; F4 the lookup and the cap behind "shortest route"). The 0.13 paragraph calls `check_sound` unchanged, but in 0.13 it tests the return value of a function that no longer returns one (F5). Six small defects follow (F6–F11). All corrections are queued as one repair task, Correction E in §9, with exact replacement text and no recheck.

## 1. Intended answer, reconstructed from the page

A bot chooses its enemy in `BestEnemy` without seeing or hearing anyone: for each player of another `.realteam` with a waypoint, the score is the capped route time from the bot's waypoint to the player's, plus the capped time back when an eye-to-eye trace is blocked; the lowest score wins and is held for one second. The SetEnemy block of `FrameAI` keeps that enemy while it can be seen (`Visible_360` when the enemy is the goal, `Visible_infront` with a 120-degree cone and a 3-second memory otherwise) and calls `BestEnemy` again only when there is no enemy or the enemy has been unseen past `.enemy_time`. Hearing is Field's `sound` wrapper, which calls `check_sound`; a sound from a player turns any listener that already has that player as its enemy, within 1000 units and in sight, toward it. A hit turns the victim toward a stronger attacker and makes a foe its enemy. With `lookcheat`, `NonTeleport` lets both visibility tests succeed through walls.

What a reader could wrongly infer from the current page:

- that a bot on a `DIFFICULT` or door step cannot acquire an enemy at all (F1);
- that the only non-enemy player a bot can be looking at is a teammate who hurt it (F2);
- that a bot can choose a dead player as its enemy (F3);
- that the chosen enemy is always the one with the shortest real route (F4);
- that hearing in 0.13 works as in 0.12c (F5).

## 2. Excerpts

Checked twice: `workflow/tools/check_excerpts.py` (10 blocks, 11 segments, 0 failing, 0 unlabeled), and by placing every block at its source lines and confirming that it stays inside the function its caption names.

| Excerpt | Source lines | Result |
|---|---|---|
| `BestEnemy`, the first term | `botai.qc` 115-128 | exact; a fragment, labelled as such |
| `BestEnemy`, line-of-sight term and choice | `botai.qc` 130-150 | exact |
| `BestEnemy`, the results | `botai.qc` 157-163 | exact |
| SetEnemy, look target a player | `botai.qc` 1850-1869 | exact |
| SetEnemy, otherwise | `botai.qc` 1870-1904 | exact; 36 lines, a block rather than a function, acceptable under the excerpt rule because it is the whole branch |
| `Visible_infront`, whole | `botutil.qc` 135-168 | exact (header comment lines 128-134 not quoted) |
| `NonTeleport`, whole | `botutil.qc` 82-94 | exact |
| `defs.qc`, builtin and replacement | `defs.qc` 1160-1161 | exact |
| `check_sound` and `sound` | `botai.qc` 65-86, 94-99 | exact; the omission marker covers the comment header 87-93; 29 lines with the marker, inside the brief's 30 |
| `T_Damage`, the turn block | `combat.qc` 144-158 | exact; ends before the block's closing brace (159), which the caption's "the block" covers |

## 3. Call graph and callers

All confirmed by `grep` over every `.qc` file outside comments.

| Edge or caller in the chapter | Source | Result |
|---|---|---|
| `StartFrame` → `FrameAI` | `world.qc` 286 | exists |
| SetEnemy → `Visible_360` (1855, 1875), `Visible_infront` (1890), `BestEnemy` (1882, 1897, 1903) | `botai.qc` | exist; no other caller of the three in the tree |
| `FrameAI`, human think → `BestEnemy` | `botai.qc` 2189 | exists; reached only for a human that can take damage and has `AWARE_SURROUNDINGS` (1821, 1833, 2204-2208) |
| `Visible_360`, `Visible_infront` → `NonTeleport` | `botutil.qc` 114, 147 | exist, only under `game_look_cheat` |
| `sound` → `sound_apply`, `check_sound` | `botai.qc` 96, 98 | exist |
| `button_fire`, `multi_trigger`, `play_teleport` → `check_sound` | `buttons.qc` 46; `triggers.qc` 29, 235 | exist; the teleport case also needs `spawn_tfog`'s `tfog.enemy = e` (`triggers.qc` 242), not named (F7) |
| `check_sound` → `Visible_360` | `botai.qc` 79 | exists |
| 106 live `sound` calls in 11 files | recount by script | 106 in buttons 1, client 18, combat 3, doors 13, hook 16, items 11, misc 3, plats 6, player 14, triggers 3, weapons 18; each function assigns `msg_entity` earlier; teamplay.qc's five five-argument calls sit inside `/* */` blocks |
| `T_Damage` 144-158 | `combat.qc` | inside `if (targ.client_)` (116), so clients only, as the chapter says; runs before the invulnerability and team-protection returns |
| SetMouse aim-trace switch | `botai.qc` 2065-2081 | exists; not gated on `NOTARGET_ENEMY` (F1) |
| `ResetItems` | `client.qc` 115-131; callers 399, 457, 1657, `player.qc` 596 | as Chapter 1 Table 1.7 says; runs at death, suicide and disconnect, not at respawn (F11) |
| `frogbot_marker_touch` sets and clears `NOTARGET_ENEMY` | `botai.qc` 1078-1093; `.path_state` assigned at 1047 | as stated; SetArrows' own `DIFFICULT` bit (1938) is overwritten at 1047 before the test, so it never sets the bit |
| `PlayerPain` clears the bit | `player.qc` 354 | exists; reached through `T_Damage`'s `th_pain` (`combat.qc` 235) for a non-fatal hit on a vulnerable target |

## 4. Behavioral claims

| Claim (section) | Code path | Result |
|---|---|---|
| Lower score wins; over 5 s becomes 5 + `random()` (§3.3) | 123-126, 138-139, 146-150 | correct |
| `test_enemy != enemy_` is always true (§3.3) | callers 1881, 1896, 2185 set `world`; 1903 only when `world`; inside the loop `enemy_` is assigned after the test | correct |
| `.enemy_dist` = smallest term × `half_sv_maxspeed` (§3.3) | 140-141, 161; `botimp.qc` 553 | correct; "half the route length" holds only below the 5 s cap (F4) |
| "It ignores whether the candidate is alive" (§3.3) | `player.qc` 602; `botai.qc` 118, 1821-1826; `client.qc` 654 | misleading: dead players have no waypoint and are skipped (F3) |
| The bot's own waypoint is read untested (§3.3, not stated) | 120, 135-137 | special case missing: `.touch_marker` = world after the C121 spawn (F9) |
| SetEnemy branches (§3.4) | 1850-1904 | correct; a look target dropped to `world` here reaches `self.look_object` through `BestLook` (2005-2006, 1187) |
| "A player in sight who is not the enemy is ... a teammate" (§3.4) | `combat.qc` 144-146 | incomplete: also the bot itself after its own splash (F2; C86, §6.8) |
| "While it is set, the bot neither chooses, sees nor hears an enemy" (§3.4) | `botai.qc` 2075-2081; `combat.qc` 144-152 | false as stated (F1) |
| Human players' `BestEnemy` and readers of a human's `.enemy` (§3.4) | 2181-2191; 349; `client.qc` 120-131; `items.qc` 321 | correct |
| Invisibility, look cheat, eye height, nomonsters, cone, memory (§3.5) | `botutil.qc` 102-168; `client.qc` 658 | correct; the memory is per bot, not per target (F8) |
| `NonTeleport` semantics (§3.5) | `botutil.qc` 82-94; `marker.qc` 976-980 (`Z1_marker`: `middle_marker = from_marker.Z1_`) | correct; `from_marker` is the target's marker and the zone is the bot's |
| "the stored source does not say which compiler accepted this" (§3.5) | `readme.txt` "Compiler Credit" (497-502) | the readme does say: `meqcc`; id's `qcc` accepts it too (F6) |
| `sound` wrapper and `check_sound` (§3.6) | `defs.qc` 1160-1161; `botai.qc` 65-99 | correct; 1000 is straight-line 3-D; volume and attenuation unused |
| Button, trigger and teleport credit (§3.6) | `buttons.qc` 43-46, 61, 68; `triggers.qc` 26-29, 45-67, 232-245, 337, 344; `client.qc` 667 | correct, but the teleport credit depends on Field's change to `spawn_tfog`, and the flash also fires at every respawn (F7) |
| `T_Damage` turn block (§3.7) | `combat.qc` 144-158; `botai.qc` 785-793 | correct for other attackers; self-damage omitted (F2). The `.firepower` sentence omits the ×2 of the Strength rune (792, a server option) and the alternative branch (796-802); that is Chapter 4's description and is left to code_check_04 |
| dm6 duel (§3.8) | `map_dm6.qc` m57.D0 = 8192 (`HIGH_ENOUGH`); `weapons.qc` W_Attack sets `msg_entity = self` before each `sound` | correct under example assumptions E6-E8 |
| Table 3.3 and the partition sentence (§3.9) | ledger rows | recount exact (§6) |
| 0.13 paragraph (§3.11) | 0.13 `botenemy.qc` 93-193, `botutil.qc` 78-133; grep for `lookcheat` | each stated difference is right; one consequence is missing (F5) |

## 5. Lineage

`sound`, `check_sound`, `BestEnemy`, `NonTeleport`, `Visible_360`, `Visible_infront` and `FrameAI` are `new` in both builds (Field's code). `button_fire`, `multi_trigger`, `play_teleport` and `spawn_tfog` are `modified` (id's code as modified by Field). `T_Damage` is `replaced` (Field's code), keeping 274 of 615 tokens in the QuakeWorld build (45%) and 274 of 642 in the NetQuake build (43%); "about 45%" is right for the build the book follows. Nothing from 0.13 or id's base is presented as 0.12c or as Field's. `spawn_tfog` is missing from Table 3.1 (F7).

## 6. Classification

The 27 rows of Table 3.3 match the ledger row for row. Recount at default settings: map data 1 (`NOTARGET_ENEMY` from description bits), tuned 9 (1000 units, cosine 0.5, 3 s, the 5 s cap with its random tie-break, 1 s hold, factor 0.5, 600 units, 1 s and 2.5 s in `T_Damage`), derived 2 (eye height 22 from `.view_ofs_z`; `sv_maxspeed`), skill 0, general logic 13, server option 2 (`lookcheat`, `teamplay`). The brief's decisive branches are all present: hearing radius (tuned), the cosine literal (tuned), `game_look_cheat` (server option, outside the five classes), invisibility (general logic), the two `BestEnemy` terms with weight 1 (general logic over map data), `realteam` (general logic) and no skill read. None of the repairs below adds or reclassifies a row: the dead-candidate skip (F3) and the world-marker case (F9) follow from existing rows, and the self-look (F2) is the existing `T_Damage` row. `partition.py` needs no rerun for this chapter.

## 7. Stopping rule

Everything in the chapter lies on a bot's per-frame path on dm4, dm6 or ztndm3 in a shipped build, or classifies that path. The hook's sixteen `sound` calls and the wrappers of `remove`, `sprint`, `bprint` and `stuffcmd` get one sentence each, as the rule allows. Nothing outside the rule was added. §3.10's "Appendix C will list them" promises a page that does not exist yet (F11).

## 8. Findings

Priority 1 is a false or unsupported statement; 2 an omission that leads a reader to a wrong conclusion; 3 a copy or record fix.

**F1 (priority 1). `NOTARGET_ENEMY` does not stop every change of enemy.** §3.4: "While it is set, the bot neither chooses, sees nor hears an enemy." The bit gates only SetEnemy (`botai.qc` 1850) and `check_sound` (73). SetMouse's aim trace has no such test: a player of another team who blocks the trace toward the look target, which on such a step is the next waypoint or the door (1085-1092), becomes `.enemy` and `.look_object` (2075-2081). `T_Damage` also sets `.enemy` for a foe whose firepower beats the look target's (a waypoint rates 0), without a test of the bit (`combat.qc` 144-152), and a non-fatal hit on a vulnerable bot clears the bit through `PlayerPain` (`combat.qc` 235, `player.qc` 354). Consequence: a reader concludes that a bot on a hard jump or at the dm6 door cannot react to anyone. Repair E3. Acceptance: the sentence names both exceptions with their lines.

**F2 (priority 2). The bot can be its own look target.** §3.4: "A player in sight who is not the enemy is, for a bot, a teammate who has just hurt it". `T_Damage` sets `targ.look_object = attacker` before the team test (`combat.qc` 146), and `T_RadiusDamage` calls `T_Damage` with `targ == attacker` for the attacker's own splash (`combat.qc` 279-298). Chapter 6 §6.8 and C86 already follow this; Chapter 3, the home of the block, contradicts them. §3.7's account of the block also omits it. 0.13's `CheckCombatEnemy` adds `if (attacker != targ)` (0.13 `botenemy.qc` 66). Repair E4, E9. Acceptance: §3.4 and §3.7 name the self case and link §6.8.

**F3 (priority 2). Dead candidates are skipped.** §3.3: "It ignores whether the candidate is alive". There is no life test, but `PlayerDie` sets `.touch_marker = world` (`player.qc` 602), `FrameAI` relocates a player only while it can take damage (`botai.qc` 1821-1826), and only `PutClientInServer` restores a waypoint (`client.qc` 654). `BestEnemy` skips a candidate with no waypoint (118). Consequence: a reader concludes that a bot can pick a corpse. Repair E2. Acceptance: the sentence states the skip with the three locators.

**F4 (priority 2). "Shortest route" needs the lookup and the cap.** §3.3 calls the first term "the route time" and the practical section says the bot picks "the one with the shortest route". Chapter 2 §2.7 (C122) shows the lookup reads 1000 or more for some same-zone pairs that have a route; here the 5 s cap turns that into 5 to 6 seconds, the same as any distant candidate, and every candidate beyond 5 seconds is chosen at random. `.enemy_dist` is "half the route length" only below the cap (800 to 960 units at the default 320 units/s above it). The open record asked this check to keep the wording consistent with C122. Repair E1, E2, E13. Acceptance: §3.3 mentions the 1000 reading and the cap's effect; the practical sentence says "route time in Chapter 2's tables" and the cap.

**F5 (priority 2). In 0.13, `check_sound` tests a value that `Visible_360` no longer returns.** §3.11 calls `sound` and `check_sound` "unchanged". The text is unchanged (0.13 `botenemy.qc` 93-127), but 0.13's `Visible_360` is `void()` and reports through the global `enemy_visible` (0.13 `botutil.qc` 78-99), while `check_sound` still writes `if (Visible_360())` (0.13 `botenemy.qc` 107); every other caller was converted (0.13 `botthink.qc` 62-63, 87-88, 102-103). In id's compiler a value-less `return` and the end of a function emit `OP_RETURN` or `OP_DONE` with operand 0 (`qcc/pr_comp.c` 558-561, 730; `PR_Statement` writes 0 for a missing operand, 161), global 0 is the reserved null global (`qcc.h` 369), and the interpreter copies that operand into the return slot (`WinQuake/pr_exec.c` 638-642). Under id's tools the test is therefore always false and a sound never turns a listener in 0.13. Field compiled 0.13 with Mr Elusive's `meqcc` v1.2 (0.13 `readme.txt` 86-88), whose output was not checked, so the conclusion is an inference. Consequence: the chapter tells the reader that 0.13's hearing is the same; it may be dead. Repair E12. Acceptance: §3.11 says the text is unchanged, names the unconverted test and states the conclusion as inference with the compiler caveat; C128 records it.

**F6 (priority 3). The compiler is named in the readme.** §3.5: "as with `Zk_marker` in Chapter 2, the stored source does not say which compiler accepted this." The 0.12c readme's "Compiler Credit" says the mod was compiled with `meqcc` (`readme.txt` 497-502), and id's `qcc` accepts a returned value in a `void()` function because it does not compare a `return` expression with the function's type (`qcc/pr_comp.c` 556-566). Repair E7. The same sentence in Chapter 2 about `Zk_marker` (an `entity()` function with no `return`) is outside this task and is recorded as an open issue.

**F7 (priority 3). `spawn_tfog` is on the teleport path and the flash also fires at respawn.** The teleport flash credits its sound to `tfog.enemy`, which exists only because Field gave id's `spawn_tfog` a second argument and the line `tfog.enemy = e` (`triggers.qc` 239-242; `modified` in lineage.json). Its callers are `teleport_touch` (`triggers.qc` 337, 344) and `PutClientInServer` (`client.qc` 667), so the flash 0.2 seconds after every respawn is also a sound by the respawned player. Repair E5, E6, E10. Acceptance: Table 3.1 has a `spawn_tfog` row; §3.1 and §3.6 name the change and both callers.

**F8 (priority 3). The 3-second memory belongs to the bot, not to a target.** §3.5: "So a bot that has once seen its enemy keeps tracking it behind its back". `.visible_object_time` is set by any success of either test (`botutil.qc` 121, 157, 162), including `Visible_360` on a teammate the bot is watching after a hit (`botai.qc` 1854-1855) and on a heard enemy (79); `BestEnemy` resets it (157). Repair E8.

**F9 (priority 3). A bot whose own waypoint is the world entity.** §1.5 (C121) shows that a spawn can leave `.touch_marker` as the world entity for five seconds, and the open record left "what SetPath and `BestEnemy` do" untraced. In `BestEnemy` the first term then reads the world's zero fields (`from_marker.Zk_` and `.Zk_time` are 0, so `traveltime` = 0) for every candidate, and when the trace is blocked the second term calls `touch_marker_.zone_marker()` on the world, whose function field is 0; id's NetQuake interpreter answers `PR_RunError ("NULL function")` (`pr_exec.c` 621-622), which ends in `Host_Error ("Program error")`. Whether the trace from one unit above the map's origin is blocked depends on the map. Derivation, not run; the QuakeWorld server's copy was not read. Repair E1 (one sentence). The SetPath half stays with code_check_05.

**F10 (priority 3). Table 3.2 writers.** `.look_object` is also written by `frogbot_marker_touch` (`botai.qc` 1086, 1092) and cleared by `ResetItems` (`client.qc` 124); `.touch_marker` is also set by `teleport_touch` (`triggers.qc` 387) and `PutClientInServer` (`client.qc` 654) and cleared by `PlayerDie` (`player.qc` 602). Repair E11.

**F11 (priority 3). Two sentences in §3.10.** "releases other players' hold on a respawning player": `ResetItems` runs when a player dies, kills itself or leaves (callers in §3), not at respawn. "and Appendix C will list them" promises a page that does not exist. Repair E14.

Not defects: the two long excerpts (SetEnemy's second branch, 36 lines, and `Visible_infront`, 34 lines) are each one whole branch or function, which the excerpt rule allows; the text sketch in §3.1 is the reader round's to redraw, and its five rows match the prose.

## 9. Correction E (the one repair task)

Apply to `content/docs/03-noticing-an-enemy.md` in this order. Reread each anchor against the stored source before editing, and change a replacement if the reread shows it wrong. Each REPLACE quotes the exact current text.

**E1 (F9; §3.3, paragraph after the first excerpt).** REPLACE

```text
A candidate with no waypoint is skipped. A time over 5 seconds
```

with

```text
A candidate with no waypoint is skipped. The bot's own waypoint is not tested: after the rare spawn that leaves `.touch_marker` as the world entity for five seconds ([§1.5](01-one-server-frame.md#sec-1-5)), the first term reads the world's empty fields as 0 for every candidate, and a blocked trace makes the second term call the world's `.zone_marker`, which holds no function; id's NetQuake interpreter ends the game on such a call with a "NULL function" program error (`pr_exec.c` 621–622). This is a code reading, not a run. A time over 5 seconds
```

**E2 (F4; same paragraph).** REPLACE

```text
looked up as [§2.7](02-the-waypoint-graph.md#sec-2-7) explains.
```

with

```text
looked up as [§2.7](02-the-waypoint-graph.md#sec-2-7) explains. That lookup is usually the shortest route time, but §2.7 shows that it reads 1000 or more for some pairs in one zone whose own links do not reach the target; the cap below turns such a reading into 5 to 6 seconds, so a near candidate across such a gap scores like a distant one.
```

**E2b (F4; paragraph after the results excerpt).** REPLACE

```text
the product is half the route length in units to the nearest enemy.
```

with

```text
the product is half the route length in units to the nearest enemy while that route takes under 5 seconds; above the cap it is 800 to 960 units at the default `sv_maxspeed` of 320.
```

**E2c (F3; §3.3, last paragraph).** REPLACE

```text
It ignores whether the candidate is alive, invisible or in front of the bot, and it reads no skill field.
```

with

```text
It does not test whether the candidate is invisible or in front of the bot, and it reads no skill field. It has no test of life either, but a dead player is skipped all the same: `PlayerDie` clears its `.touch_marker` (`player.qc` 602), `FrameAI` relocates only a player that can take damage (`botai.qc` 1821–1826), and only `PutClientInServer` gives it a waypoint again (`client.qc` 654).
```

**E3 (F1; §3.4, the `NOTARGET_ENEMY` paragraph).** REPLACE

```text
While it is set, the bot neither chooses, sees nor hears an enemy. So a hand-placed bit in the map file makes it single-minded on hard jumps and at the door.
```

with

```text
While it is set, the bot runs no SetEnemy and hears nothing. Two writers of `.enemy` ignore the bit: SetMouse's aim trace still makes a player of another team who blocks the line to the waypoint or the door the enemy and the look target (`botai.qc` 2075–2081), and a hit still turns the bot through `T_Damage` ([§3.7](#sec-3-7)), whose call to `PlayerPain` also clears the bit unless the hit kills or the bot is invulnerable. So a hand-placed bit in the map file makes the bot single-minded on hard jumps and at the door, except toward a player who gets in its way or hurts it.
```

**E4 (F2; §3.4, paragraph after the first SetEnemy excerpt).** REPLACE

```text
A player in sight who is not the enemy is, for a bot, a teammate who has just hurt it ([§3.7](#sec-3-7)), and the bot keeps looking until `.enemy_time` passes.
```

with

```text
A player in sight who is not the enemy is, for a bot, a teammate who has just hurt it, or the bot itself after its own splash ([§3.7](#sec-3-7)), and the bot keeps looking until `.enemy_time` passes.
```

**E5 (F7; §3.1, paragraph after Table 3.1).** REPLACE

```text
The modification that matters here is two added lines in each that credit the sound to a player ([§3.6](#sec-3-6)).
```

with

```text
The modification that matters here is two added lines in each that credit the sound to a player, and for the teleport flash also Field's change to `spawn_tfog`, id's code as modified by Field, which records the player ([§3.6](#sec-3-6)).
```

**E6 (F7; Table 3.1).** ADD after the row that begins `` | `check_sound` | `botai.qc` 65–86 | ``

```text
| `spawn_tfog` | `triggers.qc` 239–263 | `teleport_touch` (`triggers.qc` 337, 344); `PutClientInServer` (`client.qc` 667) | at a teleport or respawn | id's code as modified by Field |
```

**E7 (F6; §3.5, paragraph after the `NonTeleport` excerpt).** REPLACE

```text
The function is declared `void()` yet returns values, which its callers test; as with `Zk_marker` in Chapter 2, the stored source does not say which compiler accepted this.
```

with

```text
The function is declared `void()` yet returns values, which its callers test. Field's readme says the mod was compiled with Mr Elusive's `meqcc` ("Compiler Credit"), and id's own `qcc` accepts the same text, because it does not compare a returned value with the function's type.
```

**E8 (F8; §3.5, the Memory paragraph).** REPLACE

```text
So a bot that has once seen its enemy keeps tracking it behind its back while the line stays clear.
```

with

```text
So a bot that has once seen its enemy keeps tracking it behind its back while the line stays clear. The memory belongs to the bot, not to a target: any success of either test opens it, including `Visible_360` on a teammate the bot is watching after a hit, and `BestEnemy` closes it.
```

**E9 (F2; §3.7, paragraph after the excerpt).** REPLACE

```text
If the attacker's rating is higher than that of whatever the victim is looking at (a waypoint rates 0), the victim looks at the attacker.
```

with

```text
If the attacker's rating is higher than that of whatever the victim is looking at (a waypoint rates 0), the victim looks at the attacker. The test does not exclude the victim itself, so a bot caught by its own rocket's splash can make itself its look target; [§6.8](06-looking-and-firing.md#sec-6-8) follows what that does to its aim.
```

**E10 (F7; §3.6, paragraph on id's three functions).** REPLACE

```text
and `play_teleport` does the same for the teleport flash, whose `.enemy` is the player who teleported (`buttons.qc` 43–46, `triggers.qc` 26–29 and 232–235).
```

with

```text
and `play_teleport` does the same for the teleport flash, whose `.enemy` is the player who teleported or respawned (`buttons.qc` 43–46, `triggers.qc` 26–29 and 232–235). The flash knows its player because Field gave id's `spawn_tfog` a second argument and the line `tfog.enemy = e` (`triggers.qc` 239–242); `teleport_touch` passes the teleporting player (337, 344) and `PutClientInServer` the respawning one (`client.qc` 667).
```

**E11 (F10; Table 3.2).** REPLACE the cell

```text
SetEnemy, `check_sound`, `T_Damage`, `BestLook` and SetMouse (Chapter 6) |
```

with

```text
SetEnemy, `check_sound`, `T_Damage`, `frogbot_marker_touch` (Chapter 5), `BestLook` and SetMouse (Chapter 6); cleared by `ResetItems` |
```

and REPLACE the cell

```text
marker touches (Chapter 5), `LocateMarker` every 5 s ([§1.4](01-one-server-frame.md#sec-1-4)) |
```

with

```text
marker touches and `teleport_touch` (Chapter 5), `LocateMarker` every 5 s ([§1.4](01-one-server-frame.md#sec-1-4)), the spawn spot in `PutClientInServer`; cleared by `PlayerDie` |
```

**E12 (F5, F2; §3.11).** REPLACE

```text
In 0.13, Field's later test version, `sound` and `check_sound` are unchanged but moved to `botenemy.qc`,
```

with

```text
In 0.13, Field's later test version, the text of `sound` and `check_sound` is unchanged but moved to `botenemy.qc`,
```

and REPLACE

```text
under the same comment "120 degree fov". Today's bots
```

with

```text
under the same comment "120 degree fov". `check_sound` was not converted: it still tests the return value of `Visible_360`, which now returns nothing. With id's own compiler a function that returns nothing yields 0, so a sound would never turn a listener in 0.13; Field compiled 0.13 with Mr Elusive's `meqcc`, whose output we have not checked, so this is an inference. 0.13's copy of the hit block, `CheckCombatEnemy`, adds the test `attacker != targ` that the block in [§3.7](#sec-3-7) lacks. Today's bots
```

**E13 (F4; What this means in practice, first paragraph).** REPLACE

```text
and picks as its enemy the one with the shortest route, counting the route twice for anyone out of sight.
```

with

```text
and picks as its enemy the one with the shortest route time in Chapter 2's tables, counting the route twice for anyone out of sight and treating every time over 5 seconds as 5 plus a random fraction.
```

**E14 (F11; §3.10).** REPLACE

```text
releases other players' hold on a respawning player.
```

with

```text
releases other players' hold on a player who dies, kills itself or leaves.
```

and REPLACE

```text
none of those wrappers alerts a bot, and Appendix C will list them.
```

with

```text
none of those wrappers alerts a bot.
```

**Records.** In claims.json: confirm C128-C131 (added by this review) against the applied text and set their homes; restore C53 and C54 from `qualified` to `supported` once E3 and E12 are applied. classification.md needs no row change (§6). Then run `python3 -I workflow/tools/check_excerpts.py content/docs/03-noticing-an-enemy.md` (expect 10 blocks, 11 segments, 0 failing: no code block changes), `python3 -I workflow/tools/partition.py` (Chapter 3 unchanged at 1, 9, 2, 0, 13 and 2 server options) and `make check`.

**Acceptance for the whole correction.** Every replacement above is applied after a reread of its anchor; no code block changes; the opening paragraph still answers the chapter's question unchanged (none of the findings alters it); the three checks pass.

## 10. Checks run

- `make begin` once; `workflow/next.md` names `code_check_03`, matching the head of plan.json.
- `check_excerpts.py` on Chapter 3: 10 blocks, 11 segments match, 0 fail, 0 unlabeled.
- Every caller and edge of §3 found by `grep -n` over all 32 `.qc` files; `sound` calls recounted by a throwaway script that strips `/* */` and `//` comments (106 in 11 files; each function assigns `msg_entity` before its call).
- Lineage labels read from lineage.json for both builds (§5).
- Table 3.3 recounted against the ledger (§6).
- 0.13 `botenemy.qc`, `botutil.qc` and `botthink.qc` read for every 0.13 statement; `grep` for `Visible_360`, `enemy_visible`, `lookcheat` in the 0.13 tree.
- id's `qcc` (`qcc/pr_comp.c`, `qcc.h`) and NetQuake `pr_exec.c` fetched from id's GitHub repositories on 20 December 2026 (L24) for F5, F6 and F9. Nothing compiled or run.

## 11. Open after this review

- Chapter 2 §2.7 says the stored source does not say which compiler accepted `Zk_marker` (an `entity()` function with no `return`); the 0.12c readme names `meqcc`, and id's `qcc` accepts a missing return (it emits `OP_DONE` with operand 0). For a later Chapter 2 pass.
- C128 (0.13 hearing) rests on id's compiler; `meqcc`'s code for a value-less return is unchecked.
- C131 (world waypoint ends the game) depends on whether the trace from one unit above the map origin is blocked on dm4, dm6 or ztndm3, and on the QuakeWorld server's interpreter, which was not read; the SetPath half of the C121 question stays with code_check_05.
- Chapter 3 §3.7's `.firepower` sentence omits the Strength rune's ×2 and the alternative branch of `UpdateWeapons` (`botai.qc` 792, 796-802); Chapter 4 owns the description (code_check_04).
