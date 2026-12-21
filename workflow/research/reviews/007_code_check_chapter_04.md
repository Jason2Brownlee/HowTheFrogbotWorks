# Review 007 — Chapter 4 checked against the code

[Chapter 4](../../../content/docs/04-choosing-a-goal.md) · [Claims](../claims.md) · [Classification](../classification.md#chapter-4) · [Lineage](../lineage.md) · [Example](../example.md)

Task `code_check_04`, 21 December 2026. This is the chapter's only code check (plan entry `"recheck": false`). Reviewer stance: a skeptical QuakeC programmer with the stored 0.12c source open (`workflow/code/0.12c/src`, tabs read as four spaces), the stored 0.13 source for §4.12, `code_inventory.json` (`lineage_QUAKE`, `lineage_QUAKEWORLD`, `in_013`) for labels, and the running example's assumptions in example.md. Nothing was compiled or run.

**Verdict: `repair`.** The chapter's main answer stands: a bot prices the nearest member of each goal number, its enemy and dropped backpacks by a desire function, scores desire × (L − t)/(t + 5) with the respawn wait folded into t, chains a goal within 5 seconds, and most of the desire table is hand-tuned while armor and health are exact arithmetic over id's damage rule. Every excerpt matches the source once three tab characters are written as spaces (F9). Every caller and edge in Table 4.1 exists and every lineage label agrees with `code_inventory.json`. But the running example and two general statements contradict the example's own settings: at E2 (`samelevel 0`) the server's powerup option is off, so the quad, ring and pentagram are removed at load and are never priced, yet §4.9 prices "quad and ring 300 each", E6 is stated against "every armor and powerup", and the practical section says a fresh bot wants powerups more than the launcher (F1). The 0.13 paragraph ends with a claim about today's bots that no file read supports (F2). Four further statements are false or incomplete in ways a QuakeC reader would act on (F3–F6), and five are small (F7–F11). All corrections are queued as one repair task, Correction F in §9, with exact replacement text and no recheck.

## 1. Intended answer, reconstructed from the page

Every 2 to 3 seconds, or at the next think after one of six events, `UpdateGoal` prices three kinds of candidate: for each goal number 1–24 the virtual goal of the member that Chapter 2's tables name as nearest to the bot's waypoint, every dropped backpack with a waypoint, and the bot's enemy if it has a waypoint. A desire function on each candidate (`.desire`) returns the bot's own desire and, for most items, the enemy's desire for it as a denial term. `EvalGoal` drops a candidate a teammate is waiting at (teamplay only), adds a stronger hunting enemy's negative desire to items that enemy reaches 1.25 s sooner, drops zone-1 items behind the shut dm6 door when an armed enemy is in view, raises the route time to the predicted respawn wait, and scores desire × (L − t)/(t + 5) for t < L. `EvalGoal2` and an inline copy for the enemy let a goal within 5 seconds come first when the pair outscores the best goal alone. Armor and health desires are the gain in absorbable damage under id's armor rule (two weights doubled); weapon, ammunition, powerup and enemy desires are tuned literals.

What a reader could wrongly infer from the current page:

- that a bot in the running example, or on any server at default settings, weighs the quad and the ring (F1);
- that the bots people play today still fetch by this table (F2);
- that a desire function reads only two fields, so a new one need only follow that pattern (F3);
- that shells and nails are never worth more than 2.5, and that every desire is continuous (F4);
- that nothing respawns in `deathmatch 2`, and that the megahealth is a candidate with a 20-second wait from the moment it is taken (F5);
- that `.firepower` never exceeds 100 (F6).

## 2. Excerpts

Checked twice: `workflow/tools/check_excerpts.py` and by placing every block at its source lines and confirming that it stays inside the function its caption names. The tool reports 8 blocks, 8 segments matching and 2 failing; the failures are the `goal_armor2` and `goal_client` blocks, whose manuscript lines keep a raw tab (chapter lines 110, 224, 226) where the tool, like every other excerpt in the book, expects four spaces. A copy with those tabs replaced gives 8 blocks, 10 segments, 0 failing.

| Excerpt | Source lines | Result |
|---|---|---|
| `FrameAI`, the SetGoalentity block | `botai.qc` 1906-1911 | exact |
| `goal_armor2` | `items.qc` 388-405 | exact apart from the tab at 391 (F9) |
| `UpdateTotalDamage`, opening lines | `botai.qc` 565-573 | exact; a fragment, labelled as such |
| `UpdateWeapons`, first desire lines | `botai.qc` 713-737 | exact |
| `goal_client` | `client.qc` 1513-1523 | exact apart from tabs before two comments (F9) |
| `EvalGoal`, scoring lines | `botai.qc` 187-191, omission marked, 217-233 | exact |
| `EvalGoal`, tests before the score | `botai.qc` 176-185, omission marked, 193-215 | exact |
| `EvalGoal2`, the first order | `botai.qc` 245-272 | exact |

## 3. Call graph and callers

Every caller in Table 4.1 was found by `grep -n` over the 32 `.qc` files and agrees with `code_inventory.json`: `UpdateGoal` only from the SetGoalentity block (1910-1911); `EvalGoal` and `EvalGoal2` only from `UpdateGoal`; `UpdateGoalEntity` from the health, armor, weapon, ammunition and powerup touches and `BackpackTouch` (and `RuneTouch`, outside the book); `UpdateTotalDamage` from `NewItems` (`client.qc` 208), `health_touch` 258, `item_megahealth_rot` 276, `armor_touch` 354, `T_Damage` (`combat.qc` 188, 200, 206, 234) and the regeneration rune in `PlayerPreThink_apply` (`client.qc` 1031, 1042); `UpdateWeapons` from `FrameAI` 1819 and `NewItems` 209; `DropBackpack` from `PlayerDie` (`player.qc` 595); `InitDynamicItem` from `DropBackpack` 1813 (and `Do_DropRune`); `goal_client`/`goal_client6` assigned in `ClientConnect_apply` 1548-1551. The `.goal_refresh_time = 0` writers are exactly 554, 1884, 2198, 2207 (`botai.qc`), `client.qc` 126, `combat.qc` 150 and `items.qc` 208, 315, 540, 855, 1220; §4.8 lists all of them, but three entries state their condition loosely (F7). `ResetItems` is called from `PlayerDie`, `PrepareToObserve` and `ClientDisconnect`, as §4.8 says.

One caller is missing: `lose_artifact_invulnerability` is also called by `ForceGib` (`client.qc` 417) at the start of a match in match mode (F10). Functions this chapter relies on but leaves to their homes are linked correctly: `AssignVirtualGoal`, `PlaceItem` and the goal tables (Chapter 2 §2.8), `check_marker` (Chapter 5), `NewItems` and `ResetItems` (Chapter 1).

## 4. Behavioral claims

Confirmed from the code path, not from comments: the candidate set (C56); the refresh period and the think interval; the 24 unrolled goal pairs (356-403, 478-525); the built-in goal numbers 19-24 (`items.qc` 624, 662, 700, 942, 982, 1062, 1108, 1130) and dm6's 16 numbers on 20 markers (G10, G11, G12, G14 twice); `DropBackpack`'s pricing and `LocateDynamicItem`'s relocation (C64); `virtual_enemy` and `dropper`'s start inventory; every row of Table 4.3 against its function; `UpdateTotalDamage`'s arithmetic and the fresh player's 200, 150, 100, 85.7 and 0; the rating formula of `UpdateWeapons` 673-711 and the attack bonus after the desires; `goal_client`'s formula and its two zero cases; the score, the factor values 6, 2.5, 4/3 and 0.4, and the 4.5 ratio; the skill ranges (`botimp.qc` 64-65); the teammate test and its sampling; the repulsion rule; the dm6 door test; both chaining orders and the enemy self-pair (C61, a derivation, re-derived here: with the enemy best and within 5 s the bar is twice its score, and an item-first pair can pass it only if t_item + t_item→enemy < t_enemy); the example's arithmetic at spawn and after the pickup (launcher under 5.86 s against a yellow armor 10 s away; opponent 90 or 190; launcher 140 with a wait just under 30 s; rockets 70).

Not confirmed, or confirmed only in part:

- §4.4 "Every item desire function reads at most two things" is false (F3).
- §4.4 the small-weapon sentence and "each desire is continuous" (F4).
- §4.5 the respawn sentence (F5).
- Table 4.2 `.firepower` "0–100" (F6).
- §4.8 three event descriptions (F7).
- §4.9, §4.4, the opening and the practical section on the powerups (F1).
- §4.12's last sentence (F2).

**The C125 trace (asked by the task).** The powerup option is `GAME_ENABLE_POWERUPS`, value 1 of `samelevel` (`defs.qc` 1098; `botimp.qc` 72, 141); E2 sets `samelevel 0`, and the engine's default is 0 (review 005 F7). Then `item_artifact_invulnerability`, `item_artifact_invisibility` and `item_artifact_super_damage` set `FL_REMOVE` (`items.qc` 1317-1318, 1394-1395, 1455-1456); the biosuit has no such test (1359-1374). `StartItem` has set `.think = PlaceItem`; when `PlaceItem` runs it still gives the item `FL_MARKER`, then clears the model and sets `.nextthink = -1` without touching `.think` (76-80), and calls `AssignVirtualGoal` (93). `powerup_touch` returns at once for an item with a non-zero `.nextthink` (1215), so the item can never be taken. `FL_REMOVE` is read nowhere else, so the goal tables count the removed item as a member of its goal number like any other. In `AssignVirtualGoal` (`marker.qc` 245-289), which runs over the item's zone at its own `PlaceItem` and at every later call by another item of the zone, the removed item is waiting (`.nextthink` non-zero); the first of its links P0-P5 with the same goal number and `.nextthink` 0 becomes its virtual goal, and otherwise, since its think is not `SUB_regen` and its `.nextthink` is not positive, `dropper` does. So from every waypoint where the removed powerup is the nearest member of its goal number, `UpdateGoal` evaluates either that linked member (priced by its own desire function, at its own route time) or `dropper`, whose `goal_NULL` gives 0 and stops `EvalGoal` at `goal_desire > 0` (176). A quad or ring is therefore never priced at E2, and a removed powerup that shares its goal number with an item it is not linked to hides that item from the waypoints for which the powerup is nearer (C132). The same holds for every item a server setting removes and for items consumed in `deathmatch 2` (`.nextthink = -1`). Whether dm4, dm6 or ztndm3 numbers a powerup at all, or together with another item, needs the BSP entity lists. **Answer:** yes. §4.4's treatment of the quad and the ring, §4.9's price list, E6 and the practical section should say that powerups are absent by default; E6's inequality then runs over armor, health, weapons and ammunition only (F1).

**A rare case not traced before (C133).** When `.touch_marker` is the world entity after the `SelectSpawnPoint` fallback (C121), `touch_marker_.G1_` and every other goal field read 0, the world entity, whose `.virtual_goal` is also the world; `EvalGoal` then calls `world.desire()`, a field that holds no function. FrameAI clears `.goal_refresh_time` at the first think after a spawn (2198), so the first aware think, about 0.2 s later, runs `UpdateGoal` while `.touch_marker_time` still holds the world waypoint for five seconds, unless a marker touch has replaced it. In id's NetQuake interpreter a call through a null function is `PR_RunError ("NULL function")` (L24, `pr_exec.c` 621-622), as C131 found for `BestEnemy`. Unlike C131, this needs no blocked trace. Derivation, not run; the QuakeWorld server's interpreter was not read (F8).

## 5. Lineage

Every label in Table 4.1 matches `code_inventory.json` for both builds under the mapping of lineage.md §10: `UpdateGoal`, `EvalGoal`, `EvalGoal2`, `UpdateGoalEntity`, `UpdateTotalDamage`, `UpdateWeapons`, every `goal_*` function, `goal_client`, `goal_client6`, `InitDynamicItem`, `LocateDynamicItem` and the `lose_artifact_*` functions are `new`; `health_touch` (0.41), `armor_touch` (0.47) and `powerup_touch` (0.43 NetQuake, 0.49 QuakeWorld) are `replaced`, so "keeps 41–49% of id's tokens" holds; `DropBackpack` is `replaced` (0.47) and `ClientConnect_apply` `replaced`; the item spawn functions, `weapon_touch`, `ammo_touch` and `BackpackTouch` are `modified`. §4.1 says that Field's goal functions sit in id-named files (lineage.md finding 2). Respawn times, the armor rule, the megahealth and health-box rules and the two-minute backpack removal are attributed to id. §4.12 is labelled 0.13 and every statement in it was checked against 0.13 `botgoals.qc` (EvalGoal 46-130, UpdateGoal 228-486) and `in_013` (77%, 64%, 90%, 99%, identical): the teammate, 1.25 s and dm6 door tests are inside one comment (52-94), `_runaway_` is defined (1) and drops a goal when enemy-to-bot² + goal_time² ≥ enemy-to-goal² (104-117), the enemy blocks are commented out (400-476), and `.teamflag` is written (480). Nothing from 0.13 or id's base is presented as 0.12c or as Field's, except the last sentence of §4.12, which extends 0.13's behaviour to today's bots (F2).

## 6. Classification

Table 4.5 matches the ledger row for row and recounts as 2 map data, 24 tuned, 5 derived, 2 skill, 15 general logic and 6 server options, as both say; Table 4.4 has 24 rows. Every decisive branch named in the brief is present with a defensible class: each desire formula and literal (tuned), the score (general logic), the teammate test (server option), the chaining test (general logic), `.prediction_error` (skill), respawn timing (general logic over id's rules, with the `deathmatch` variants as a server option), and the `goal_client`/`goal_client6` switch (server option).

One row is misclassified at default settings. The quad's and ring's desire, 200 + own `.total_damage`, prices items that exist only when the server's powerup option is on; project.md counts a branch gated by an optional item mode as a server option, and the ledger already records the removal itself that way (Chapter 2). The row moves to the server-option note beside `goal_client6`'s 300, and a server-option row for the powerup option joins Table 4.5 (F1). Two rows act only when a player holds a powerup, which at default settings never happens: the quad's ×4 on the rating (derived) and `goal_client`'s zero for an invisible or invulnerable enemy (general logic). They are rules about player state, like Chapter 3's invisibility row, and stay in their classes with a note; whether such rows should leave the count is a book-wide question for code_check_09. The pentagram and biosuit row stays tuned, because the biosuit is present at default settings. New counts: map data 2, tuned 23, derived 5, skill 2, general logic 15; server options 7. Chapter 9's Table 9.1 row for Chapter 4 and its prose ("24 of the 92 tuned rows", "the powerup and enemy desires") then need code_check_09's reconciliation.

## 7. Stopping rule

Everything in the chapter lies on a bot's per-frame path on dm4, dm6 or ztndm3 in a shipped build, or classifies that path. Server-option behaviour (`goal_client6`, the form-2 weapons, the `deathmatch 4` backpack, teamplay) gets a sentence or a table row each, as the rule allows. `goal_rune`, the rune lines, `MatchStartItem` and `HURT_SELF` are named once (§4.11). The §4.1 text sketch is the reader round's to redraw; its rows match the prose. Nothing outside the rule was added.

## 8. Findings

Priority 1 is a false or unsupported statement; 2 an omission that leads a reader to a wrong conclusion; 3 a copy or record fix.

**F1 (priority 1). Powerups are absent at the example's and the default settings.** §4.9 lists "quad and ring 300 each" among the bot's prices at spawn and says the bot turns to the opponent "only where no armor or powerup outscores it, which is the example's assumption E6"; the practical section says "A fresh bot wants armor and powerups more than the rocket launcher"; §4.4 says "the quad and the ring are worth 200 plus the bot's own durability" with no condition; Table 4.4 counts that 200 as a tuned constant at default settings. E2 sets `samelevel 0`, so the three powerups are removed at load and never priced (§4 trace; C125, C132). Consequence: the example's central comparison is made against items that are not on the map, and a reader running a default server expects the bot to chase the quad. Repair F1a-F1h. Acceptance: no sentence prices a powerup at default settings without the condition; E6 and C63 omit powerups; the powerup desire row is a server option; the counts read 2, 23, 5, 2, 15 and 7.

**F2 (priority 1). A claim about today's bots that nothing read supports.** §4.12: "Today's bots descend from 0.13 …, so they fetch items by this table but do not hunt by desire." C23-C24 show descent; the usage record says KTX's C translation was not diffed (status: "KTX logic not diffed line by line against FBCA 1.01kt"). Consequence: the book states as fact the behaviour of code it has not read. Repair F2. Acceptance: the sentence speaks of the code they descend from and says the translation was not checked.

**F3 (priority 2). Desire functions read more than two fields.** §4.4: "Every item desire function reads at most two things". `goal_armor2` and `goal_armorInv` read `items_`, `.ammo_rockets`, `.health`, `.super_damage_finished` and (yellow) `.total_armor` (`items.qc` 394-398, 433-436); the ammunition functions read the carrying count (934, 974, 1014, 1054); the form-2 weapons read `items_` (616 and the like); the powerups read `.total_damage` (1389, 1450); `goal_health_backpack` reads `.invincible_time` (1582). C58 repeats the overstatement. Repair F3. Acceptance: the sentence names the exceptions; C58 matches.

**F4 (priority 2). The smaller weapons.** §4.4: "the grenade launcher at 50 minus the rating, the super shotgun at 20 minus the rating, … and shells and nails at most 2.5 each, … so each desire is continuous". The grenade launcher's desire is raised to at least the rocket desire (745-746) and the super shotgun's to at least the shell desire (776-777); a player who holds a super shotgun or a nailgun gives shells or nails that weapon's desire, up to 20 (779-783), as the rocket and cell cases already say; and the shell and nail desires drop from up to 2.5 to 0 when the rating reaches 20 (755-764), a jump. Table 4.4's grenade-launcher and super-shotgun rows omit the floors. Repair F4a-F4c. Acceptance: the sentence and the two rows state the floors and the held-weapon rule, and "continuous" is limited to the floors.

**F5 (priority 2). Respawn timing.** §4.5: "… 60 for the quad and 300 for the ring, and none at all in `deathmatch 2`." `powerup_touch` sets its respawn in every mode (1222); weapons in `deathmatch` 2 and 3 are never taken (`leave`, 544-552, 588-597); only health, armor and ammunition stay gone (237-240, 338-341, 910-918). The megahealth's 20 seconds start after its rot (`item_megahealth_rot` 280-287); while it rots its think is not `SUB_regen`, so `AssignVirtualGoal` gives it a linked member of its goal number or `dropper` (marker.qc 274-277) and it is not priced at all (C134). Table 4.5's two respawn rows carry the same compression. Repair F5a-F5c.

**F6 (priority 2). `.firepower`'s range.** Table 4.2 says "a 0–100 rating"; it is multiplied by 4 under quad damage (789-790), set to 100 or 800 in `deathmatch 4` (795-803) and doubled by the Strength rune (792, 801-802). §4.4 gives the ×4 but not the `deathmatch 4` branch, and Chapter 3 §3.7 (open issue routed here) gives neither the branch nor a pointer to it. Repair F6a-F6c.

**F7 (priority 3). Three refresh events stated loosely.** §4.8: "SetEnemy picks a new enemy that is not the goal (1883–1884)" happens only when the goal is the enemy, the enemy fails `Visible_360` past `.enemy_time`, and `BestEnemy` picks someone else or no one (1873-1884); "an enemy hits the bot while it is hunting its enemy" also needs the attacker's `.firepower` to exceed the look target's, and the attacker becomes the enemy (`combat.qc` 144-152); `ResetItems` refreshes only players whose goal was the player who died or left (118-127). "every pickup calls `UpdateGoalEntity`" has two exceptions: a weapon left in place in `deathmatch` 2 and 3 (588-597, harmless, the item stays) and a `deathmatch 4` backpack, removed without the call (1605-1619), so bots heading for it keep a removed goal until their timed refresh. Repair F7.

**F8 (priority 3). A bot whose waypoint is the world entity.** §4 trace, C133. Repair F8 (one sentence in §4.3).

**F9 (priority 3). Tabs in two excerpts.** Chapter lines 110, 224 and 226 hold raw tabs; `check_excerpts.py` fails both blocks. Repair F9.

**F10 (priority 3). Table entries.** Table 4.1's `lose_artifact_*` row omits `ForceGib` at a match start (`client.qc` 417, invulnerability only). Table 4.2's `.goal_respawn_time` row omits `item_megahealth_rot` (282), and its `.goalentity` row omits the resets in `FrameAI` (2197, 2206). Repair F10a-F10c.

**F11 (priority 3). What a new item needs.** The practical section lists four things; a new item also needs a spawn function that ends in `StartItem`, so that `PlaceItem` makes it a marker, and a touch function that sets a positive `.nextthink` with `SUB_regen` as think, because that is the test by which `AssignVirtualGoal` lets a respawning item stand in for itself (`marker.qc` 274-275). Repair F11.

Not defects: §4.3's statement that numbers 19-24 come from six item kinds (the G calls precede the `FL_REMOVE` test, so removed items keep them too, which F1c states); the "about every twelfth think" (2.5 s over 0.2 s); "the rotten box gives only 15" (`healamount` 15 at 173); Table 4.4's line ranges (each checked); `random()` written as [0, 1), the book's convention elsewhere.

## 9. Correction F (the one repair task)

Apply to `content/docs/04-choosing-a-goal.md` in this order, then to the records. Reread each anchor against the stored source before editing, and change a replacement if the reread shows it wrong. Each REPLACE quotes the exact current text.

**F1a (F1; opening paragraph).** REPLACE

```text
Skill sets how far ahead the bot looks and how well it predicts a respawn.
```

with

```text
Skill sets how far ahead the bot looks and how well it predicts a respawn. Unless the server turns on its powerup option, the quad damage, the ring of shadows and the pentagram are removed from the map at load, and none of them is ever priced.
```

**F1b (F1; §4.4, after Table 4.3).** REPLACE

```text
And the quad and the ring are worth 200 plus the bot's own durability whatever it carries, with no term for the enemy.
```

with

```text
And the quad and the ring are worth 200 plus the bot's own durability whatever it carries, with no term for the enemy. Both statements about powerups apply only when the server turns on its powerup option, the bit of value 1 in `samelevel`. Without it, which is the default and the running example's setting, the spawn functions of the quad, the ring and the pentagram mark them for removal, `PlaceItem` clears their model and sets `.nextthink` to −1 (`items.qc` 76–80, 1318, 1395, 1456), and they can never be picked up. Each still holds its goal number, so `AssignVirtualGoal` gives it a stand-in as it would an item that is waiting ([§2.8](02-the-waypoint-graph.md#sec-2-8)): a linked member of the same number that is present, or `dropper`, whose `goal_NULL` stops `EvalGoal` at once. The biosuit has no such test.
```

**F1c (F1; §4.3, end of the goal-numbers paragraph).** REPLACE

```text
The rocket launcher and every other item without a built-in number depend on the map file.
```

with

```text
The rocket launcher and every other item without a built-in number depend on the map file. A member that will never return still counts as the nearest: an item that a server setting removed at load ([§2.3](02-the-waypoint-graph.md#sec-2-3)) keeps its number, so from the waypoints where it is the nearest member `UpdateGoal` prices only its stand-in, a linked member of the same number that is present, or else nothing, and the number's other members are not priced from there.
```

**F1d (F1; §4.9, first paragraph).** REPLACE

```text
red armor 400, yellow armor 300, quad and ring 300 each, rocket launcher 180,
```

with

```text
red armor 400, yellow armor 300, rocket launcher 180,
```

and REPLACE

```text
The opponent is worth 0, since the two are equal.
```

with

```text
The opponent is worth 0, since the two are equal. The quad and the ring would add 300 each, but the example's server leaves the powerup option off (assumption E2), so any powerup on dm6 was removed at load ([§4.4](#sec-4-4)).
```

**F1e (F1; §4.9, second paragraph).** REPLACE

```text
The bot turns to the opponent only where no armor or powerup outscores it, which is the example's assumption E6.
```

with

```text
The bot turns to the opponent only where no armor outscores it, which is the example's assumption E6.
```

**F1f (F1; practical section).** REPLACE

```text
A fresh bot wants armor and powerups more than the rocket launcher,
```

with

```text
A fresh bot wants armor more than the rocket launcher (the quad and the ring too, when the server enables them),
```

**F1g (F1 classification; Table 4.4).** DELETE the row

```text
| `goal_artifact_invisibility` 1389, `goal_artifact_super_damage` 1450 | powerup desire | 200 + own `.total_damage` | hit points | none recoverable |
```

REPLACE the row

```text
| `item_artifact_invulnerability` 1331, `item_artifact_envirosuit` 1372 | pentagram and biosuit desire | 0 (`goal_NULL`) | desire | none recoverable |
```

with

```text
| `item_artifact_envirosuit` 1372, `item_artifact_invulnerability` 1331 | biosuit desire, and the pentagram's under the powerup option | 0 (`goal_NULL`) | desire | none recoverable |
```

and REPLACE the note

```text
*Two more tuned constants act only under server options: `goal_client6`'s 300 (`deathmatch` 4–6) and `goal_health_backpack`'s 20 (`deathmatch 4`); `check_marker`'s 0.25 and 2.5 s act only through the teamplay test.*
```

with

```text
*Three more tuned constants act only under server options: the quad's and the ring's desire, 200 + own `.total_damage` (`goal_artifact_super_damage` 1450, `goal_artifact_invisibility` 1389; the powerup option), `goal_client6`'s 300 (`deathmatch` 4–6) and `goal_health_backpack`'s 20 (`deathmatch 4`); `check_marker`'s 0.25 and 2.5 s act only through the teamplay test.*
```

**F1h (F1 classification; Table 4.5, totals and prose).** REPLACE `the 24 rows of [Table 4.4](#table-4-4)` with `the 23 rows of [Table 4.4](#table-4-4)`. REPLACE the row

```text
| `UpdateWeapons` | quad multiplies the rating | derived constant | 4 | id's quad damage |
```

with

```text
| `UpdateWeapons` | quad multiplies the rating | derived constant | 4 | id's quad damage; acts only while a player has quad damage |
```

REPLACE the row

```text
| `goal_client` | invisible or invulnerable enemy | general logic | 0 | comment "can't see so how chase?" |
```

with

```text
| `goal_client` | invisible or invulnerable enemy | general logic | 0 | comment "can't see so how chase?"; acts only while the enemy has a powerup |
```

ADD after the row that begins `` | `EvalGoal` | teammate waiting at a respawning item | ``

```text
| powerup spawn functions | quad, ring and pentagram on the map, and the quad's and ring's desire | server option | powerup option, value 1 of `samelevel`; off by default | removed at load otherwise (`items.qc` 1318, 1395, 1456) |
```

REPLACE

```text
*At default settings the table has 2 rows of map data, 24 tuned constants, 5 derived constants, 2 skill settings and 15 of general logic, and 6 server-option rows.*
```

with

```text
*At default settings the table has 2 rows of map data, 23 tuned constants, 5 derived constants, 2 skill settings and 15 of general logic, and 7 server-option rows.*
```

and REPLACE

```text
Most of what a Frogbot wants is a table typed in by hand: 24 tuned constants,
```

with

```text
Most of what a Frogbot wants is a table typed in by hand: 23 tuned constants,
```

**F2 (§4.12, last sentence).** REPLACE

```text
Today's bots descend from 0.13 ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)), so they fetch items by this table but do not hunt by desire.
```

with

```text
Today's bots descend from 0.13 ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)), so the code they descend from fetches items by this table but does not hunt by desire; whether today's C translation still does was not checked.
```

**F3 (§4.4, first paragraph).** REPLACE

```text
Every item desire function reads at most two things: the bot's own `.desire_*` field for that kind of item, and the same field of `virtual_enemy`.
```

with

```text
Most item desire functions read two things: the bot's own `.desire_*` field for that kind of item, and the same field of `virtual_enemy`. The exceptions show in [Table 4.3](#table-4-3): the yellow and red armor also test the bot's weapons, rockets, health, quad and armor, the ammunition functions the bot's carrying limit, the second form of each weapon whether the bot already holds it, the two powerups the bot's `.total_damage`, and the `deathmatch 4` backpack whether the bot is invulnerable.
```

**F4a (F4; §4.4, the paragraph after the `UpdateWeapons` excerpt).** REPLACE

```text
The lines that follow (738–783) do the same for the smaller weapons: the grenade launcher at 50 minus the rating, the super shotgun at 20 minus the rating, the nailguns at the larger of that and the nail desire, and shells and nails at most 2.5 each, and only while the rating is under 20. Every threshold sits where its formula meets its floor (20 − 15 = 5, (50 − 37.5) × 0.2 = 2.5, 0.4 × 25 = 10, 0.4 × 50 = 20), so each desire is continuous; that is the only part of the table the code explains.
```

with

```text
The lines that follow (738–783) do the same for the smaller weapons: the grenade launcher at 50 minus the rating but at least the rocket desire, the super shotgun at 20 minus the rating but at least the shell desire, the nailguns at the larger of 20 minus the rating and the nail desire, and shells and nails at most 2.5 each, and only while the rating is under 20. As with rockets and cells, a player who holds the matching weapon wants its ammunition as much as the weapon: shells take the super shotgun's desire, nails the nailguns', and rockets the grenade launcher's when the player has no rocket launcher (748–749, 779–783). Every threshold sits where its formula meets its floor (20 − 15 = 5, (50 − 37.5) × 0.2 = 2.5, 0.4 × 25 = 10, 0.4 × 50 = 20), so these desires reach their floors without a jump; only the shell and nail desires fall to 0 at once when the rating reaches 20. That is the only part of the table the code explains.
```

**F4b (Table 4.4).** REPLACE

```text
| `UpdateWeapons` 740–746 | grenade launcher desire | 50 − rating, 0 from 50 | desire | none recoverable |
```

with

```text
| `UpdateWeapons` 740–746 | grenade launcher desire | 50 − rating, 0 from 50; at least the rocket desire | desire | none recoverable |
```

**F4c (Table 4.4).** REPLACE

```text
| `UpdateWeapons` 766–774 | super shotgun and nailgun desire | 20 − rating, 0 from 20 | desire | none recoverable |
```

with

```text
| `UpdateWeapons` 766–777 | super shotgun and nailgun desire | 20 − rating, 0 from 20; at least the shell desire (super shotgun) or the nail desire (nailguns) | desire | none recoverable |
```

**F5a (F5; §4.5, last paragraph).** REPLACE

```text
20 seconds for health and armor, 30 for weapons and ammunition (15 for ammunition in `deathmatch` 3 and 5), 60 for the quad and 300 for the ring, and none at all in `deathmatch 2`.
```

with

```text
20 seconds for health and armor, 30 for weapons and ammunition (15 for ammunition in `deathmatch` 3 and 5), and, when the powerup option is on, 60 for the quad and 300 for the ring. In `deathmatch 2` health, armor and ammunition do not come back, and weapons are never taken away. The megahealth's 20 seconds start only when the extra health it gave has rotted away (`item_megahealth_rot`, `items.qc` 280–287). Until then its think is not `SUB_regen`, so `AssignVirtualGoal` does not let it stand in for itself, and only a linked member of its goal number, if there is one, is priced in its place.
```

**F5b (Table 4.5).** REPLACE

```text
| `EvalGoal` | wait for the respawn | general logic | id's 20, 30, 15, 60, 300 s | id's respawn rules |
```

with

```text
| `EvalGoal` | wait for the respawn | general logic | id's 20 s (health, armor; the megahealth after its rot), 30 s (weapons, ammunition) | id's respawn rules |
```

**F5c (Table 4.5).** REPLACE

```text
| item touch functions | respawn time | server option | none in `deathmatch 2`; ammunition 15 s in 3 and 5 | |
```

with

```text
| item touch functions | respawn time | server option | health, armor and ammunition none in `deathmatch 2`; ammunition 15 s in 3 and 5; quad 60 s, ring 300 s under the powerup option | weapons stay in 2 and 3 |
```

**F6a (F6; Table 4.2).** REPLACE

```text
| `.firepower` | field of every player | a 0–100 rating of the player's weapons and ammunition | `UpdateWeapons` |
```

with

```text
| `.firepower` | field of every player | a 0–100 rating of the player's weapons and ammunition, ×4 under quad damage; 100, or 800 with quad, in `deathmatch 4` | `UpdateWeapons` |
```

**F6b (F6; §4.4, paragraph on the attack bonus).** REPLACE

```text
So `.firepower` (what Chapter 3's `T_Damage` block and `goal_client` compare) includes the bonus, but the weapon desires do not.
```

with

```text
So `.firepower` (what Chapter 3's `T_Damage` block and `goal_client` compare) includes the bonus, but the weapon desires do not. In `deathmatch 4` the function skips all of this: the rating is 100, or 800 with quad, and no weapon or ammunition desire is set (795–803). A Strength rune doubles the rating in both branches (792, 801–802), a case of the rune game outside this book ([§4.11](#sec-4-11)).
```

**F6c (F6; `content/docs/03-noticing-an-enemy.md`, §3.7).** REPLACE

```text
`.firepower` is a 0–100 rating of a player's weapons and ammunition, multiplied by 4 under quad damage, that `UpdateWeapons` keeps ([§4.4](04-choosing-a-goal.md#sec-4-4)).
```

with

```text
`.firepower` is a rating of a player's weapons and ammunition that `UpdateWeapons` keeps ([§4.4](04-choosing-a-goal.md#sec-4-4)): 0 to 100, multiplied by 4 under quad damage, and a flat 100, or 800 with quad, in `deathmatch 4`.
```

**F7 (§4.8, the list).** REPLACE

```text
- any player takes the bot's goal: every pickup calls `UpdateGoalEntity`, which walks Field's client list and resets every player whose `.goalentity` is the item (`botai.qc` 548–557);
```

with

```text
- any player takes the bot's goal: every pickup that removes the item calls `UpdateGoalEntity`, which walks Field's client list and resets every player whose `.goalentity` is the item (`botai.qc` 548–557); a backpack in `deathmatch 4` is removed without the call (`items.qc` 1605–1619), so a bot heading for it notices only at its timed refresh;
```

REPLACE

```text
- SetEnemy picks a new enemy that is not the goal (`botai.qc` 1883–1884);
- an enemy hits the bot while it is hunting its enemy (`combat.qc` 149–150);
- the bot's enemy dies, becomes an observer or disconnects (`ResetItems`, `client.qc` 125–126);
```

with

```text
- the bot's goal is its enemy, the enemy stays out of sight past `.enemy_time`, and `BestEnemy` then picks another enemy or none (`botai.qc` 1873–1884);
- while the bot's goal is its enemy, a player of another team whose `.firepower` is above that of the bot's look target hits the bot and becomes its enemy (`combat.qc` 144–152);
- the bot's enemy dies, becomes an observer or disconnects while it is also the bot's goal (`ResetItems`, `client.qc` 118–127);
```

**F8 (§4.3, end of the paragraph on `virtual_enemy`).** REPLACE

```text
so with no enemy the bot prices denial against a freshly spawned player who does not exist.
```

with

```text
so with no enemy the bot prices denial against a freshly spawned player who does not exist. The bot's own waypoint is not tested. After the rare spawn that leaves `.touch_marker` as the world entity for five seconds ([§1.5](01-one-server-frame.md#sec-1-5)), every `touch_marker_.Gk_.virtual_goal` reads the world entity, whose `.desire` holds no function, and calling it is the "NULL function" program error of [§3.3](03-noticing-an-enemy.md#sec-3-3); unless a marker touch has given the bot a waypoint first, its first `UpdateGoal`, at the next think, stops the game. This is a code reading, not a run.
```

**F9 (excerpts).** In the `goal_armor2` block REPLACE the line `        goal_desire = (self.desire_armor2 + virtual_enemy.desire_armor2);` followed by a tab with the same line followed by four spaces. In the `goal_client` block REPLACE the tab between `enemy_desire = 0;` and `// can't see so how chase?` with four spaces, and the tab between `enemy_desire = 0;` and `// invincible` with four spaces. No other character of either block changes.

**F10a (Table 4.1).** REPLACE

```text
| `ResetItems`; `PlayerPostThink_apply` when a powerup runs out | at a death; post-think | Field's code |
```

with

```text
| `ResetItems`; `PlayerPostThink_apply` when a powerup runs out; for invulnerability also `ForceGib` at a match start | at a death; post-think | Field's code |
```

**F10b (Table 4.2).** REPLACE

```text
| item touch functions; `DropBackpack`; `UpdateGoal` 536 |
```

with

```text
| item touch functions and `item_megahealth_rot`; `DropBackpack`; `UpdateGoal` 536 |
```

**F10c (Table 4.2).** REPLACE

```text
| `UpdateGoal` 535, 539 |
```

with

```text
| `UpdateGoal` 535, 539; cleared by `FrameAI` 2197, 2206 after a spawn |
```

**F11 (practical section).** REPLACE

```text
A new item needs four things: a desire function assigned to `.desire` in its spawn function; a goal number, either a built-in one in the spawn code or a `G` call in each map file, within the 24 that `UpdateGoal` reads; a touch function that calls `check_marker`, sets `.goal_respawn_time`, calls `AssignVirtualGoal` and `UpdateGoalEntity`;
```

with

```text
A new item needs five things: a spawn function that assigns a desire function to `.desire` and ends in `StartItem`, so that `PlaceItem` makes the item a marker; a goal number, either a built-in one in the spawn code or a `G` call in each map file, within the 24 that `UpdateGoal` reads; a touch function that calls `check_marker`, sets `.goal_respawn_time` and a positive `.nextthink` with `SUB_regen` as the think, which is how `AssignVirtualGoal` recognizes a respawning item, and calls `AssignVirtualGoal` and `UpdateGoalEntity`;
```

**Records.**

- `workflow/research/example.md`: add a dated correction note under beat 4 (after the note that begins "*Correction, 19 December 2026 (Chapter 4 technical core):* the launcher does not drop out"): at E2 the powerup option is off, so the quad and ring are removed at load and never priced (C132); the desires at spawn and E6's comparison exclude them; E6 should read "beats every item present at E2's settings". Leave the earlier notes unchanged.
- claims.json: C63 drops "quad and ring 300"; C57's powerup clause gains "when the powerup option is on"; C58 is reworded as F3; C62 takes F7's conditions; C59's or C134's megahealth sentence is checked against F5a; C125's limit points to C132; then set C57, C58, C62 and C63 back to `supported` or `inferred` as before. C132-C134 were added by this review; confirm each against the applied text and set its home.
- classification.md, Chapter 4: delete the `goal_artifact_*` 200 row from the tuned rows and add it, with the removal, as a server-option row (`items.qc` 1318, 1395, 1456, 1389, 1450; `botimp.qc` 72; value 1 of `samelevel`); change the pentagram and biosuit row as F1g; add the floors of F4b and F4c to the grenade-launcher and super-shotgun rows; add "acts only while a player has quad damage" and "acts only while the enemy has a powerup" to the ×4 and invisible/invulnerable rows; restate the respawn rows as F5b and F5c; set the counts line to "map data 2, tuned constant 23, derived constant 5, skill setting 2, general logic 15; server option 7".
- Run `python3 -I workflow/tools/check_excerpts.py content/docs/04-choosing-a-goal.md` (expect 8 blocks, 10 segments, 0 failing), `python3 -I workflow/tools/check_excerpts.py content/docs/03-noticing-an-enemy.md` (unchanged: 10 blocks, 11 segments, 0 failing), `python3 -I workflow/tools/partition.py` (Chapter 4: 2, 23, 5, 2, 15, with 7 server options) and `make check`. Leave Chapter 9's Table 9.1 and prose to code_check_09, and record the new totals for it.

**Acceptance for the whole correction.** Every replacement above is applied after a reread of its anchor; the only code-block change is F9's whitespace; the opening still answers the chapter's question, now with the powerup condition; Table 4.4 has 23 rows; the three checks pass and partition.py gives the counts above.

## 10. Checks run

- `make begin` once; `workflow/status.json` names `code_check_04` as next, matching the head of plan.json and the title of workflow/next.md (whose heading carries no task id; the prompt's own instruction is the only place the id appears).
- `check_excerpts.py` on Chapter 4: 8 blocks, 8 segments match, 2 fail (tabs); on a copy with tabs as spaces, 10 match, 0 fail.
- Every function, caller and `.goal_refresh_time` writer found by `grep -n` over the 32 `.qc` files; lineage and callers read from `code_inventory.json` for both builds.
- Every line range in Tables 4.1, 4.2, 4.4 and 4.5 placed against the source.
- Arithmetic of §4.4, §4.5 and §4.9 recomputed by hand from the source formulas.
- C125 traced through `PlaceItem`, `powerup_touch`, `AssignVirtualGoal`, `UpdateGoal` and `EvalGoal` (§4).
- 0.13 `botgoals.qc` read for every statement of §4.12.
- dm6 goal numbers counted from `map_dm6.qc` (20 G calls, 16 numbers).

## 11. Open after this review

- C132: whether dm4, dm6 or ztndm3 numbers a powerup, and whether one shares its number with an unlinked item that it hides at default settings, needs the BSP entity lists.
- C133 (UpdateGoal on the world waypoint) is a derivation; the QuakeWorld server's interpreter is unread, as for C131. The SetPath half of the C121 question stays with code_check_05.
- Book-wide: rows that act only while a player holds a powerup (Chapter 3's invisibility row, Chapter 4's quad ×4 and invisible or invulnerable enemy, Chapter 6's `quad_factor` rows) are counted in their classes although no player can hold a powerup at default settings. code_check_09 should decide one rule and apply it with partition.py.
- Chapter 9: after Correction F, Chapter 4 counts 2, 23, 5, 2, 15 with 7 server options; Table 9.1 and the prose ("24 of the 92 tuned rows", "the powerup and enemy desires") need code_check_09.
