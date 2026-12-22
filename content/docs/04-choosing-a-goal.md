---
title: "Chapter 4: Choosing what to go for"
weight: 40
---

*How does the bot decide which item or player to go for next?*

It looks for the best bargain. Every two to three seconds, or sooner if its goal is taken, the bot puts a price on each thing it could go for and weighs that price against the time to get there. A pickup within five seconds can come first if the two trips together are the better bargain.

Health and armor are priced mostly by the game's own rules: how much more damage could the bot survive? Weapons, ammunition and the enemy are priced with hand-picked numbers that the code almost never explains. For weapons and the better armor, the price also counts what the enemy would gain, so the bot takes some things partly to deny them.

The choice is limited to its current enemy, dropped backpacks and items that have been given a goal number, usually in the waypoint file. A higher skill lets the bot consider goals farther away and predict better when a missing item will return. At the default settings the quad damage and the other main powerups are removed from the map, so they are never wanted.

## 4.1 Where the choice is made {#sec-4-1}

The choice runs inside a bot's think, in the block of `FrameAI` that Field labels `// SetGoalentity`, right after SetEnemy ([§3.4](03-noticing-an-enemy.md#sec-3-4)) and before SetPath, which [Chapter 5](05-following-a-route.md) explains.

*From `botai.qc`, `FrameAI()` (Field's code), the SetGoalentity block.*

```c
//
// SetGoalentity
//

    if (time >= self.goal_refresh_time)
        UpdateGoal();
```

`UpdateGoal` sets the next refresh 2 seconds plus a random fraction of a second ahead (`botai.qc` 305), so a bot that nothing disturbs reconsiders its goal every 2 to 3 seconds, about every twelfth think. Several events set `.goal_refresh_time` to 0 so that the next think, at most about 0.2 seconds later, chooses again ([§4.8](#sec-4-8)).

The functions that price items are Field's, but most of them sit in id's files. The 25 `goal_*` functions that compute an item's desire (26 with the rune's), the `lose_artifact_*` timers and the backpack helpers are in `items.qc`, and `goal_client` and `goal_client6`, the desire to chase a player, are in `client.qc`. None has a counterpart in id's QuakeC. File names are therefore a poor guide here: the goal logic is split between `botai.qc` and two files that keep id's names. [Appendix C](appendix-c-function-index.md) goes the other way, from a file to the chapter that covers each of its functions.

[Figure 4.1](#f21-goal-flow) draws the whole path as one flow. In it, as in every code figure of the book, a teal rounded box is Field's code, an orange square box data and a dashed orange arrow a value written or read; the [diagram key](00-diagram-key.md) has them all. Notice the split in time: the desires are kept up to date at events, and the choice every 2 to 3 seconds only reads them.

###### Figure 4.1 — How a bot prices and chooses its goal {#f21-goal-flow}

![Flow in four rows. UpdateTotalDamage and UpdateWeapons, run at a pickup, a hit or a shot, write every player's .desire_* fields, .total_damage and .firepower. The desire functions goal_* and goal_client, one call per candidate, read them for the bot and its enemy and give a desire, the bot's own plus the enemy's. EvalGoal scores that desire as desire times (L − t) / (t + 5) and keeps the best goal. EvalGoal2 asks whether a goal within 5 seconds should come first and writes .goalentity. The last three rows run inside UpdateGoal every 2 to 3 seconds.](/figures/f21_goal_flow.svg)

*Code figure, an abstraction of `botai.qc` 172–540, 565–657 and 665–804, the `goal_*` functions in `items.qc` and `goal_client` in `client.qc`; every function drawn is Field's code. Each result is read by the group below it. Left out: which candidates are priced ([Figure 4.2](#f22-update-goal)) and the tests that rule a candidate out ([Figure 4.8](#f28-eval-goal-tests)).*

[Table 4.1](#table-4-1) names the functions of the think pass and links each to its explanation. The functions that make an item or a player a candidate are in [Table 4.4](#table-4-4), and those that run at a pickup, a hit or a death in [Table 4.15](#table-4-15).

###### Table 4.1 — Functions of the think pass {#table-4-1}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `FrameAI`, the SetGoalentity block | `botai.qc` 1906–1911 | `StartFrame` ([§1.4](01-one-server-frame.md#sec-1-4)); a bot's think with `AWARE_SURROUNDINGS` | Field's code | [§4.1](#sec-4-1); refreshes in [§4.8](#sec-4-8) |
| `FrameAI`, the weapon-update block | `botai.qc` 1812–1819 | every think of a listed player, bot or human | Field's code | [§4.8](#sec-4-8) |
| `UpdateGoal` | `botai.qc` 303–540 | SetGoalentity | Field's code | [§4.3](#sec-4-3), [§4.7](#sec-4-7) |
| `EvalGoal` | `botai.qc` 172–235 | `UpdateGoal`, once per candidate item | Field's code | [§4.5](#sec-4-5), [§4.6](#sec-4-6) |
| `EvalGoal2` | `botai.qc` 243–295 | `UpdateGoal`, once per candidate item | Field's code | [§4.7](#sec-4-7) |
| `goal_client`, `goal_client6` | `client.qc` 1513–1533 | `UpdateGoal`, through the enemy's `.desire` | Field's code, in id's file | [the enemy, §4.4](#the-enemy) |
| `goal_NULL` and the 24 other item desires | `items.qc` 50–1586 | `EvalGoal`, through the item's `.desire` | Field's code, in id's file | [§4.4](#sec-4-4), [Table 4.6](#table-4-6), [Table 4.8](#table-4-8) |
| `UpdateWeapons` | `botai.qc` 665–804 | the weapon-update block; `NewItems` at spawn | Field's code | [weapons and ammunition, §4.4](#weapons-and-ammunition) |

*[Chapter 2](02-the-waypoint-graph.md) explains the goal tables that `UpdateGoal` reads ([§2.8](02-the-waypoint-graph.md#sec-2-8)), [Chapter 1](01-one-server-frame.md) explains `NewItems`, `ResetItems` and `SetAttribs` ([Table 1.2](01-one-server-frame.md#table-1-2) and [Table 1.8](01-one-server-frame.md#table-1-7)), and `check_marker`, which every touch function calls first, belongs to [Chapter 5](05-following-a-route.md).*

## 4.2 What the choice reads {#sec-4-2}

As in [Chapter 3](03-noticing-an-enemy.md), the think copies the bot's fields into globals with a trailing underscore at its top, and the functions pass arguments in globals. [Table 4.2](#table-4-2) lists the fields this chapter uses and [Table 4.3](#table-4-3) the globals.

###### Table 4.2 — Fields that the choice reads and writes {#table-4-2}

| Field | Of | Meaning here | Written by |
|---|---|---|---|
| `.desire` | an item or a player | the function that prices it | item spawn functions, `DropBackpack`, `ClientConnect_apply`; `dropper` gets `goal_NULL` (`botimp.qc` 127) |
| `.desire_health0` … `.desire_armorInv`, `.desire_shells` … `.desire_lightning` | every player | what each kind of item is worth to that player now | `UpdateTotalDamage`, `UpdateWeapons` |
| `.total_damage` | every player | damage the player can take before dying | `UpdateTotalDamage` |
| `.total_armor` | a player or an armor item | `armortype` × `armorvalue` | `UpdateTotalDamage`; armor spawn functions |
| `.firepower` | every player | a 0–100 rating of the player's weapons and ammunition, ×4 under quad damage; 100, or 800 with quad, in `deathmatch 4` | `UpdateWeapons` |
| `.goal_respawn_time` | an item; a bot | when the item reappears; for a bot, when its goal will be there | item touch functions and `item_megahealth_rot`; `DropBackpack`; `UpdateGoal` 536 |
| `.saved_goal_desire`, `.saved_goal_time`, `.saved_respawn_time` | a candidate | `EvalGoal`'s results, reused by `EvalGoal2` | `EvalGoal`, `UpdateGoal` |
| `.goalentity` | a bot | the chosen goal: an item, a backpack, a player or `world` | `UpdateGoal` 535, 539; cleared by `FrameAI` 2197, 2206 after a spawn |
| `.goal_refresh_time` | a bot | when to choose again | `UpdateGoal` 305; set 0 by the events in [§4.8](#sec-4-8) |
| `.Gk_`, `.virtual_goal` | a marker | nearest member of goal *k*; a stand-in while it respawns | [Chapter 2](02-the-waypoint-graph.md) ([§2.8](02-the-waypoint-graph.md#sec-2-8)) |
| `.touchPlayer`, `.touchPlayerTime` | an item | a player who touched it, sampled, and until when it counts | `check_marker` (`marker.qc` 46–50) |

###### Table 4.3 — Globals that carry values between these functions {#table-4-3}

| Global | Meaning here | Written by |
|---|---|---|
| `goal_desire`, `enemy_desire` | the result of an item's or a player's `.desire` | the desire functions |
| `virtual_enemy` | whose desire the denial term reads: the enemy, or `dropper` | `UpdateGoal` 319, 354 |
| `lookahead_time_`, `prediction_error_` | the bot's horizon and respawn error, from skill | `FrameAI` 1841; `UpdateGoal` 307 |
| `enemy_repel` | the enemy's (negative) desire to chase the bot | `UpdateGoal` 350 |

## 4.3 The candidates {#sec-4-3}

`UpdateGoal` does not look at every item on the map. It looks at three kinds of candidate.

*Goal numbers.* For each *k* from 1 to 24 it evaluates `touch_marker_.Gk_.virtual_goal`, the member of goal *k* that [Chapter 2](02-the-waypoint-graph.md)'s tables name as nearest in route time to the bot's waypoint, or its stand-in while that member respawns ([§2.8](02-the-waypoint-graph.md#sec-2-8)). It does this in 24 written-out pairs of lines, 356–403, and again for chaining at 478–525. Items that share a goal number therefore compete only by distance: of several shell boxes numbered alike, only the nearest is priced. Goal numbers 1 to 18 come from the waypoint file (`G1(m51)` and so on); dm6's file gives 16 numbers to 20 entity markers, so four numbers have two members. Numbers 19 to 24 are given out by the spawn code of six item kinds: `item_cells` 19, `weapon_supernailgun` 20, `weapon_supershotgun` 21, `weapon_nailgun` 22, `item_spikes` 23 and `item_shells` 24 (`items.qc` 1062, 700, 624, 662, 982, 942; `item_weapon` 1108, 1130) ([§B.5](appendix-b-waypoint-format.md#sec-b-5)). An item that its waypoint file does not number, and whose kind has no built-in number, is never a goal. The rocket launcher and every other item without a built-in number depend on the waypoint file. A member that will never return still counts as the nearest: an item that a server setting removed at load ([§2.3](02-the-waypoint-graph.md#sec-2-3)) keeps its number, so from the waypoints where it is the nearest member `UpdateGoal` prices only its stand-in, a linked member of the same number that is present, or else nothing, and the number's other members are not priced from there.

*Dropped backpacks.* It then walks every entity whose classname is `dynamic_item` and has a waypoint (405–411). `DropBackpack`, which id's death code calls, makes the backpack such an item in every deathmatch mode except 4, if it is worth anything to the code: a backpack holding a weapon other than the axe or shotgun takes that weapon's desire function, in its form for `deathmatch 1`; otherwise it is priced as cells if it holds more than five times as many cells as rockets, as rockets if it holds any, as nails if it holds at least 50, and else it is not a goal (`items.qc` 1746–1790). Its `.goal_respawn_time` is the moment of the drop, so it is available at once. `InitDynamicItem` gives it the waypoint that `LocateMarker` finds from the dying player's position, or none if that waypoint is marked unreachable. `LocateDynamicItem` looks again every second while the backpack is still moving and once more when it comes to rest; a backpack that then has no waypoint loses its classname, which takes it off the list. id's two-minute removal stays. In `deathmatch 4` every backpack is a goal priced by `goal_health_backpack`: 20, or 0 for a player with the pentagram, because there a backpack gives 10 health.

*The enemy.* If the bot's enemy has a waypoint, `UpdateGoal` prices it first (317–352), through the enemy's own `.desire`, which `ClientConnect_apply` set to `goal_client` when `deathmatch` is 3 or less and to `goal_client6` otherwise. No other player is a candidate, so a bot never chases a player who is not its enemy.

The same block sets `virtual_enemy`, whose desires the item prices add ([§4.4](#sec-4-4)): the enemy if it has a waypoint, else `dropper`. `dropper` is a helper entity that `InitParameters` gives a player's starting inventory by calling `NewItems` on it (`botimp.qc` 124–131), so with no enemy the bot prices denial against a freshly spawned player who does not exist.

### A spawn that leaves no waypoint {#spawn-without-waypoint}

Neither `BestEnemy` nor `UpdateGoal` tests the bot's own waypoint. That matters after the rare spawn that leaves `.touch_marker` as the world entity for five seconds ([§1.5](01-one-server-frame.md#sec-1-5)). The two functions run in the same think, `BestEnemy` first.

In `BestEnemy` ([§3.3](03-noticing-an-enemy.md#sec-3-3)), the first term reads the world's empty fields as 0 for every candidate. A blocked trace then makes the second term call the world's `.zone_marker`, which holds no function. id's NetQuake interpreter ends the game on such a call with a "NULL function" program error (`pr_exec.c` 621–622).

If `BestEnemy` gets through, `UpdateGoal` meets the same fault. Every `touch_marker_.Gk_.virtual_goal` reads the world entity, whose `.desire` holds no function, and calling it is the same error. Unless a marker touch has given the bot a waypoint first, its first `UpdateGoal`, at the next think, stops the game. This is a code reading, not a run.

[Figure 4.2](#f22-update-goal) draws `UpdateGoal` from start to end. Notice that the enemy is priced before any item, so that `virtual_enemy` is set when the item desires read it, and that the chaining pass runs only once some goal has scored.

###### Figure 4.2 — `UpdateGoal`: the candidates and the two passes over them {#f22-update-goal}

![Flow chart of UpdateGoal. It sets the next refresh 2 seconds plus a random fraction ahead. If the enemy has a waypoint, the enemy is priced and becomes virtual_enemy: a desire above 0 is scored with no wait, and otherwise, if the enemy is hunting the bot, it becomes the repulsion. Without such an enemy, virtual_enemy is dropper. EvalGoal then scores the stand-in of each goal number 1 to 24 and each dropped backpack with a waypoint. If no goal scored, .goalentity becomes world. Otherwise the chaining pass sets the best goal's saved desire to 0, tests the enemy inline and calls EvalGoal2 on every candidate again, and writes .goalentity and .goal_respawn_time.](/figures/f22_update_goal.svg)

*Code figure, an abstraction of `botai.qc` 303–540. Each of the two passes over the goal numbers is 24 written-out pairs of lines in the code. The enemy's inline chaining test is drawn as part of the chaining box; [§4.7](#sec-4-7) explains it. `UpdateGoal` is Field's code.*

[Table 4.4](#table-4-4) names the functions that make an item or a player a candidate.

###### Table 4.4 — Functions that make an item or a player a candidate {#table-4-4}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| Item spawn functions (`item_health`, `item_armor1`, `weapon_rocketlauncher`, `item_shells` and the rest) | `items.qc` 148–1478 | the engine, at map load | id's code as modified by Field | goal numbers above; desires in [§4.4](#sec-4-4) |
| `ClientConnect_apply` | `client.qc` 1535–1562 | `AddBot`, `ClientConnect` ([§1.2](01-one-server-frame.md#sec-1-2)) | Field's code, replacing id's `ClientConnect` | the enemy above; [the enemy, §4.4](#the-enemy) |
| `DropBackpack` | `items.qc` 1726–1820 | `PlayerDie` (`player.qc` 595), at a death | Field's code; it replaces id's `DropBackpack` and keeps id's toss, ammunition copy and two-minute removal (47% of id's tokens) | dropped backpacks above |
| `InitDynamicItem`, `LocateDynamicItem` | `items.qc` 1568–1578, 1517–1549 | `DropBackpack`; then the backpack's own think, every 1 s while it moves | Field's code | dropped backpacks above |

[Table 4.5](#table-4-5) classifies what decides the list of candidates. Here and in the tables that follow, each tuned constant has its value, unit and any recoverable rationale.

###### Table 4.5 — Inputs of the candidates {#table-4-5}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `UpdateGoal` | goal numbers 1–18 and which items share one | map data | dm6: 16 numbers on 20 markers | the waypoint file's `G` calls |
| `UpdateGoal` | goal numbers 19–24 by item kind | general logic | six kinds | same on every map |
| `UpdateGoal` | dropped backpacks with a waypoint | general logic | | |
| `UpdateGoal` | the enemy as candidate; `virtual_enemy` is the enemy or `dropper` | general logic | | over [Chapter 3](03-noticing-an-enemy.md)'s `.enemy` |
| `DropBackpack` 1782–1789 | which ammunition backpack is a goal | tuned constant | cells above 5 × rockets; any rockets; nails from 50 rounds | none recoverable |
| `LocateDynamicItem` 1536 | relocation of a moving backpack | tuned constant | 1 s | none recoverable |
| `DropBackpack` | backpack priced by `goal_health_backpack` | server option | `deathmatch 4`: 20, or 0 while invulnerable | a backpack gives 10 health there |

## 4.4 Desire: what a thing is worth now {#sec-4-4}

`EvalGoal` starts with `goal_entity.desire()`. QuakeC calls a function stored in a field without changing `self`, so inside the desire function `self` is the bot, and `virtual_enemy` is the enemy. The result goes in the global `goal_desire`. Most item desire functions read at most two things: the bot's own `.desire_*` field for that kind of item, and the same field of `virtual_enemy`. The exceptions are in [Table 4.6](#table-4-6) and [Table 4.8](#table-4-8): the yellow and red armor also test the bot's weapons, rockets, health and quad, and the yellow its armor; the ammunition functions how much the bot carries; the second form of each weapon whether the bot already holds it; the two powerups the bot's `.total_damage`; and the `deathmatch 4` backpack whether the bot is invulnerable.

*From `items.qc`, `goal_armor2()` (Field's code), the yellow armor's desire.*

```c
void() goal_armor2 =
{
    if (self.desire_armor2)
        goal_desire = (self.desire_armor2 + virtual_enemy.desire_armor2);    
    else
    {
        if (self.total_armor <= 100)
        if (items_ & IT_ROCKET_LAUNCHER)
        if (self.ammo_rockets)
        if (self.health >= 50)
        if (self.super_damage_finished <= time)
        {
            goal_desire = virtual_enemy.desire_armor2;
            return;
        }
        goal_desire = 0;
    }
};
```

If the bot itself gains from the yellow armor, the desire is its own gain plus the enemy's, so the armor is worth fetching for what it would give the enemy too. If the bot gains nothing, it still goes for the armor, for the enemy's gain alone, when it holds the rocket launcher with rockets, has at least 50 health, has no quad damage running and its own armor is 100 or less on the `.total_armor` scale. The code gives no reason for these conditions. We infer that a well-armed bot denies an armor it cannot use. The touch function closes the loop: when a bot touches armor that it cannot take and that armor is its goal, `armor_touch` sets the bot's `HURT_SELF` flag (`items.qc` 317–329), which the firing code of [Chapter 6](06-looking-and-firing.md) reads.

[Figure 4.3](#f23-armor-desire) draws the function. Notice that denial is reached only by a bot that gains nothing itself, and only when all five tests pass.

###### Figure 4.3 — `goal_armor2`: the yellow armor's desire {#f23-armor-desire}

![Flow chart. If the bot's own .desire_armor2 is above 0, goal_desire is the bot's own plus the enemy's .desire_armor2. Otherwise five tests follow: own .total_armor at most 100, holds the rocket launcher, has rockets, health at least 50, no quad damage running. If all pass, goal_desire is the enemy's .desire_armor2 alone; if any fails, it is 0.](/figures/f23_armor_desire.svg)

*Code figure, an abstraction of `items.qc` 388–405. `.desire_armor2` is never negative (`botai.qc` 590, 601–602), so "above 0" is the code's `if (self.desire_armor2)`. The red armor's `goal_armorInv` (427–443) is the same without the test on the bot's own armor. Both are Field's code.*

### Health and armor are priced by id's damage rule {#health-and-armor}

`UpdateTotalDamage` runs whenever a player's health or armor changes. It first computes how much damage the player can take.

*From `botai.qc`, `UpdateTotalDamage()` (Field's code), the opening lines.*

```c
void(entity client) UpdateTotalDamage =
{
    client.total_armor = client.armortype * client.armorvalue;
    min_first = client.health / (1 - client.armortype);
    min_second = client.health + client.armorvalue;
    if (min_first <= min_second)
        client.total_damage = min_first;
    else
        client.total_damage = min_second;
```

id's `T_Damage` lets armor absorb the fraction `armortype` of each hit until `armorvalue` runs out (`combat.qc` 99–106). A player dies when health runs out first, after taking `health / (1 - armortype)`, or when armor runs out first, after `health + armorvalue`, whichever is smaller. `.total_damage` is that number, apart from the rounding of id's `ceil`. Each armor desire is then the increase in `.total_damage` that the armor would give: the code repeats the same two-term minimum with the item's `1 - armortype` (0.2, 0.4 and 0.7 for red, yellow and green) and `armorvalue` (200, 150, 100), and sets it to zero when the player's `.total_armor` already reaches the item's (160, 90, 30), which is the test `armor_touch` uses to refuse a pickup. Health desires do the same with id's pickup rules: the megahealth adds 100 up to 250 and a health box brings the player up by 25 to at most 100 (the rotten box gives only 15, but the code prices every box as 25). Two weights are tuned: the green armor's gain and the health box's gain are doubled (`botai.qc` 611–613, 645–647), and the code gives no reason. A fresh player with 100 health and no armor therefore wants the red armor at 200, the yellow at 150, the megahealth at 100, the green at 85.7 and a health box at 0.

[Table 4.6](#table-4-6) gives the desire functions of health and armor.

###### Table 4.6 — The desire functions of health and armor {#table-4-6}

| Function | Item | Desire | Weight on the enemy's desire |
|---|---|---|---|
| `goal_health0` | health box (15 or 25) | own `.desire_health0` | 0 |
| `goal_health2` | megahealth | own `.desire_health2` | 0 |
| `goal_armor1` | green armor | own `.desire_armor1` | 0 |
| `goal_armor2` | yellow armor | own + enemy's `.desire_armor2`; enemy's alone under the conditions of [Figure 4.3](#f23-armor-desire) | 1 |
| `goal_armorInv` | red armor | as yellow, without the test on the bot's own armor | 1 |

So the bot's appetite for health and armor is general logic: an exact count of hit points under id's rules, in units of damage, with two tuned doublings. [Table 4.7](#table-4-7) classifies it.

###### Table 4.7 — Inputs of the health and armor desires {#table-4-7}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `UpdateTotalDamage` | damage absorbed, min(health/(1 − armortype), health + armorvalue) | derived constant | hit points | id's armor rule in `T_Damage` |
| `UpdateTotalDamage` | armor gains and cut-offs | derived constant | 0.2, 0.4, 0.7; 200, 150, 100; 160, 90, 30 | the armor items and `armor_touch` |
| `UpdateTotalDamage` | health gains | derived constant | +100 to 250 below 150; +25 to 100 below 75 | id's megahealth and health box (the 15-point box is priced as 25) |
| `UpdateTotalDamage` 611–613 | weight of the green armor's gain | tuned constant | factor 2 | none recoverable |
| `UpdateTotalDamage` 645–647 | weight of a health box's gain | tuned constant | factor 2 | none recoverable |
| `goal_armor2` 394–398, `goal_armorInv` 433–436 | denial without own gain | tuned constant | health ≥ 50 hit points; yellow armor only if own `.total_armor` ≤ 100 | none recoverable |

### Weapons and ammunition are a tuned table {#weapons-and-ammunition}

`UpdateWeapons` first rates the player's arsenal as `.firepower`, a number from 0 to 100: 8 per rocket with the rocket launcher, or 6 per rocket up to 50 with only the grenade launcher; plus 1 per cell with the lightning gun; plus 0.1 per nail with either nailgun; plus 20 with the super shotgun and 50 shells or more, else 0.4 per shell; or, without the super shotgun, 10 for 25 shells or more, else 0.4 per shell (`botai.qc` 673–711). The rating is capped at 100. Then it sets the desires.

*From `botai.qc`, `UpdateWeapons()` (Field's code), the first desire lines.*

```c
if (firepower_ > 100)
    firepower_ = 100;

if (self.ammo_rockets >= 15)
    self.desire_rockets = 5;
else
    self.desire_rockets = 20 - self.ammo_rockets;

if (self.ammo_cells >= 37.5)
    self.desire_cells = 2.5;
else
    self.desire_cells = (50 - self.ammo_cells) * 0.2;

self.desire_rocketlauncher = 100 - firepower_;

if (self.desire_rocketlauncher < self.desire_rockets)
    self.desire_rocketlauncher = self.desire_rockets;

if (self.desire_rocketlauncher >= self.desire_cells)
    self.desire_lightning = self.desire_rocketlauncher;
else
    self.desire_lightning = self.desire_cells;

if (items_ & IT_ROCKET_LAUNCHER)
    self.desire_rockets = self.desire_grenadelauncher = self.desire_rocketlauncher;
```

The launcher is wanted by 100 minus the rating, so a player with only the shotgun and 25 shells (rating 10) wants it at 90. Rockets are wanted at 20 minus the rockets carried, never below 5, and once the player has the launcher, rockets and the grenade launcher take the launcher's desire. Cells follow the same pattern with 50 and a factor 0.2. [Figure 4.4](#f24-weapon-desires) shows how these four desires feed one another. Notice that the lightning gun has no formula of its own: it takes whichever of the launcher and cell desires is larger.

###### Figure 4.4 — `UpdateWeapons`: the rocket, cell, launcher and lightning gun desires {#f24-weapon-desires}

![Data flow. The rockets carried set .desire_rockets to 20 minus the rockets, at least 5. The rating before the attack bonus sets .desire_rocketlauncher to 100 minus the rating, and the launcher desire is at least the rocket desire. The cells carried set .desire_cells to (50 minus the cells) times 0.2, at least 2.5. .desire_lightning is the larger of the launcher and cell desires. If the player holds the launcher, .desire_rockets and .desire_grenadelauncher both take the launcher desire.](/figures/f24_weapon_desires.svg)

*Code figure, an abstraction of `botai.qc` 716–737, the excerpt above; every box is a field or value of the player being updated, and each arrow carries a value. The smaller weapons follow in 738–783 the same way, and a held lightning gun gives cells its desire (752–753). `UpdateWeapons` is Field's code.*

The lines that follow (738–783) do the same for the smaller weapons: the grenade launcher at 50 minus the rating but at least the rocket desire, the super shotgun at 20 minus the rating but at least the shell desire, the nailguns at the larger of 20 minus the rating and the nail desire, and shells and nails at most 2.5 each, and only while the rating is under 20. As with rockets and cells, a player who holds the matching weapon wants its ammunition as much as the weapon: shells take the super shotgun's desire, nails the nailguns', and rockets the grenade launcher's when the player has no rocket launcher (748–749, 779–783). Every threshold sits where its formula meets its floor (20 − 15 = 5, (50 − 37.5) × 0.2 = 2.5, 0.4 × 25 = 10, 0.4 × 50 = 20), so these desires reach their floors without a jump; only the shell and nail desires fall to 0 at once when the rating reaches 20. That is the only part of the table the code explains. Why a rocket is worth 8, a cell 1 and a nail 0.1, or why the launcher's ceiling is 100, the code does not say.

[Table 4.8](#table-4-8) gives the desire functions that read these fields.

###### Table 4.8 — The desire functions of weapons and ammunition {#table-4-8}

| Function | Item | Desire | Weight on the enemy's desire |
|---|---|---|---|
| `goal_supershotgun1`, `goal_nailgun1`, `goal_supernailgun1`, `goal_lightning1` | weapon | own + 0.5 × enemy's | 0.5 |
| `goal_grenadelauncher1`, `goal_rocketlauncher1` | weapon | own + enemy's | 1 |
| `goal_supershotgun2` … `goal_rocketlauncher2` | weapon, when `deathmatch` is not 1 | as the form *1*, but 0 if the bot already has the weapon | as *1* |
| `goal_shells`, `goal_spikes` | ammunition | own, 0 at the carrying limit (100 shells, 200 nails) | 0 |
| `goal_rockets` | rockets | own + enemy's, 0 at 100 rockets | 1 |
| `goal_cells` | cells | own + 0.5 × enemy's, 0 at 100 cells | 0.5 |

Only after the desires does the function add the attack bonus, 50 for the rocket launcher with rockets and 50 more for the lightning gun with at least 10 cells (677, 692), cap the rating at 100 again, and multiply it by 4 while quad damage runs. So `.firepower` (what [Chapter 3](03-noticing-an-enemy.md)'s `T_Damage` block and `goal_client` compare) includes the bonus, but the weapon desires do not. In `deathmatch 4` the function skips all of this: the rating is 100, or 800 with quad, and no weapon or ammunition desire is set (795–803). A Strength rune doubles the rating in both branches (792, 801–802), a case of the rune game outside this book ([§4.11](#sec-4-11)).

The table mixes units. Armor and health desires count hit points; weapon desires count points of a rating that has no unit; `goal_client` multiplies hit points by rating and divides by 100. They are added and compared as if they were one currency, and only the tuned literals make the exchange rate. [Table 4.9](#table-4-9) lists those literals.

###### Table 4.9 — Inputs of the weapon and ammunition desires {#table-4-9}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `UpdateWeapons` 673–711 | rating per rocket, per rocket with the grenade launcher only, per cell, per nail, per shell; super shotgun and shotgun ceilings | tuned constant | 8; 6, cap 50; 1; 0.1; 0.4; 20 at 50 shells, 10 at 25 (rating per round) | none recoverable; the shell ceilings meet 0.4 per shell |
| `UpdateWeapons` 677, 692, 713, 786 | attack bonus; cap | tuned constant | 50 per weapon (launcher with rockets, lightning gun with 10 cells); 100 (rating) | none recoverable |
| `UpdateWeapons` 716–719 | rocket desire | tuned constant | 20 − rockets, at least 5 (from 15 rockets) | floor meets the line; figures none |
| `UpdateWeapons` 721–724 | cell desire | tuned constant | (50 − cells) × 0.2, at least 2.5 (from 37.5 cells) | floor meets the line; figures none |
| `UpdateWeapons` 726–729 | launcher desire | tuned constant | 100 − rating, at least the rocket desire | none recoverable |
| `UpdateWeapons` 740–746 | grenade launcher desire | tuned constant | 50 − rating, 0 from 50; at least the rocket desire | none recoverable |
| `UpdateWeapons` 755–764 | small ammunition, only below rating 20 | tuned constant | nails 2.5 − 0.0125 × nails; shells 2.5 − 0.05 × shells, 0 from 50 | nails reach 0 at the 200-nail limit; figures none |
| `UpdateWeapons` 766–777 | super shotgun and nailgun desire | tuned constant | 20 − rating, 0 from 20; at least the shell desire (super shotgun) or the nail desire (nailguns) | none recoverable |
| item desire functions ([Table 4.6](#table-4-6), [Table 4.8](#table-4-8)) | weight on the enemy's desire | tuned constant | factor 1, 0.5 or 0 by item | none recoverable |
| `goal_shells`, `goal_spikes`, `goal_rockets`, `goal_cells` | carrying limits | derived constant | 100, 200, 100, 100 | `ammo_touch` |
| `UpdateWeapons` | quad multiplies the rating | server option | 4 when powerups enabled | derived constant; id's quad damage; acts only while a player has quad damage |
| `UpdateWeapons` | a held weapon gives its ammunition the weapon's desire | general logic | | |
| weapon spawn functions | form *1* or *2* of a weapon's desire | server option | `deathmatch` 1 or not | weapons stay in 2 and 3 |
| `UpdateWeapons` | rating 100, or 800 with quad, and no desires | server option | `deathmatch 4` | |

### Powerups are not wanted at default settings {#powerups}

The pentagram and the biosuit are never goals: their spawn functions give them `goal_NULL` (`items.qc` 1331, 1372), which returns 0. The quad and the ring would be worth 200 plus the bot's own durability whatever it carries, with no term for the enemy (`goal_artifact_super_damage` 1450, `goal_artifact_invisibility` 1389). Both statements about powerups apply only when the server turns on its powerup option, the bit of value 1 in `samelevel`. Without it, which is the default and the running example's setting, the spawn functions of the quad, the ring and the pentagram mark them for removal, `PlaceItem` clears their model and sets `.nextthink` to −1 (`items.qc` 76–80, 1318, 1395, 1456), and they can never be picked up. Each keeps any goal number the waypoint file gives it, so `AssignVirtualGoal` gives it a stand-in as it would an item that is waiting ([§2.8](02-the-waypoint-graph.md#sec-2-8)): a linked member of the same number that is present, or `dropper`, whose `goal_NULL` stops `EvalGoal` at once. The biosuit has no such test. The `lose_artifact_*` functions end each powerup's effect; `ResetItems` calls them at death and `PlayerPostThink_apply` when the time runs out. They matter here only because they clear the `invisible_finished`, `invincible_finished` and `super_damage_finished` times that `goal_client` and `goal_armor2` read.

###### Table 4.10 — Inputs of the powerup desires {#table-4-10}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `item_artifact_envirosuit` 1372, `item_artifact_invulnerability` 1331 | biosuit desire, and the pentagram's under the powerup option | tuned constant | 0 (`goal_NULL`) | none recoverable |
| powerup spawn functions | quad, ring and pentagram on the map, and the quad's and ring's desire | server option | powerup option, value 1 of `samelevel`, off by default; then 200 + own `.total_damage` | removed at load otherwise (`items.qc` 1318, 1395, 1456) |

### The enemy {#the-enemy}

*From `client.qc`, `goal_client()` (Field's code).*

```c
float() goal_client =
{
    if (time < virtual_enemy.invisible_finished)
        enemy_desire = 0;    // can't see so how chase?
    else if (time < virtual_enemy.invincible_finished)
        enemy_desire = 0;    // invincible
    else if (enemy_ == look_object_)
        enemy_desire = ((self.total_damage + 100) * self.firepower - virtual_enemy.total_damage * virtual_enemy.firepower) * 0.01;
    else
        enemy_desire = (self.total_damage * self.firepower - virtual_enemy.total_damage * virtual_enemy.firepower) * 0.01;
};
```

The bot wants its enemy in proportion to how much stronger it is, measured as durability times firepower, and a little more (100 extra hit points of its own) when it is already looking at the enemy. An enemy that is invisible or invulnerable is worth nothing, and the comment "can't see so how chase?" gives the reason for the first. An enemy that is stronger gives a negative desire, which `UpdateGoal` turns into repulsion ([§4.6](#sec-4-6)) if that enemy is hunting the bot. In `deathmatch` 4 to 6, where everyone starts fully armed, `goal_client6` wants an enemy by 300 minus its durability.

[Figure 4.5](#f25-enemy-desire) draws the function. Notice that the two powerup tests come first, so neither formula is reached while the enemy holds one.

###### Figure 4.5 — `goal_client`: the desire to chase the enemy {#f25-enemy-desire}

![Flow chart. If the enemy is invisible, or else invulnerable, enemy_desire is 0. Otherwise, if the bot is looking at its enemy, enemy_desire is the bot's .total_damage plus 100, times its .firepower, minus the enemy's .total_damage times the enemy's .firepower, all times 0.01; if it is not looking, the same without the 100.](/figures/f25_enemy_desire.svg)

*Code figure, an abstraction of `client.qc` 1513–1523. `goal_client6` (1525–1533) has the same two tests and then 300 minus the enemy's `.total_damage`. What `UpdateGoal` does with the result is in [Figure 4.2](#f22-update-goal). Both are Field's code.*

###### Table 4.11 — Inputs of the enemy's desire {#table-4-11}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `goal_client` 1520–1522 | scale of the enemy desire | tuned constant | 0.01 per rating point | none recoverable |
| `goal_client` 1520 | extra durability when looking at the enemy | tuned constant | 100 hit points | none recoverable |
| `goal_client` | invisible or invulnerable enemy | server option | 0 when powerups enabled | general logic; comment "can't see so how chase?"; acts only while the enemy has a powerup |
| `goal_client` | durability × firepower against the enemy's | general logic | | |
| `ClientConnect_apply` | `goal_client` or `goal_client6` | server option | `deathmatch` ≤ 3 or not; `goal_client6`'s 300 hit points | |

## 4.5 Scoring: desire over time {#sec-4-5}

`EvalGoal` turns a desire into a score with the route time to the item.

*From `botai.qc`, `EvalGoal()` (Field's code), the scoring lines.*

```c
from_marker = touch_marker_;
to_marker = goal_entity.touch_marker;
to_marker.zone_marker();
to_marker.sub_arrival_time();
goal_time = traveltime;
// [lines omitted]
goal_entity.saved_respawn_time = goal_entity.goal_respawn_time + (goal_time * prediction_error_ * random()) - time;

if (goal_time < goal_entity.saved_respawn_time)
    goal_time = goal_entity.saved_respawn_time;

goal_entity.saved_goal_time = goal_time;

if (goal_time < lookahead_time_)
{
    goal_score = goal_desire * (lookahead_time_ - goal_time) / (goal_time + 5);

    if (goal_score > best_score)
    {
        best_score = goal_score;
        best_goal = goal_entity;
    }
}
```

The route time *t* is looked up from the bot's waypoint to the item's, as [§2.7](02-the-waypoint-graph.md#sec-2-7) explains. If the item is not there yet, *t* is raised to the wait until it respawns, `.goal_respawn_time` minus now, plus an error: the route time times the bot's `.prediction_error` times a random number in [0, 1). With *D* the desire and *L* the bot's `.lookahead_time`, the score is

$$
S = D \cdot \frac{L - t}{t + 5}
$$

for *t* below *L*, and the item is skipped otherwise. The highest score wins; a player is scored the same way at 335–345, with no wait. [Figure 4.6](#f26-eval-goal-score) draws these lines as a flow. Notice that for an item that is there the wait never raises *t*: its respawn time is past, and the error term is less than *t*.

###### Figure 4.6 — `EvalGoal`: from desire to score {#f26-eval-goal-score}

![Flow chart. The route time t is looked up from the bot's waypoint to the candidate's. The wait is .goal_respawn_time minus now, plus t times the prediction error times a random number, and stays below t for an item that is there. If t is below the wait, t becomes the wait. If t is not below L, the candidate is not scored. Otherwise the score is desire times (L − t) / (t + 5), and a score above the best so far makes the candidate the best goal.](/figures/f26_eval_goal_score.svg)

*Code figure, an abstraction of `botai.qc` 187–191 and 217–233. The tests between them, which can rule the candidate out, are [Figure 4.8](#f28-eval-goal-tests). `EvalGoal` is Field's code.*

The factor (*L* − *t*)/(*t* + 5) is 6 for an item beside the bot at *L* = 30, 2.5 at 5 seconds, 4/3 at 10 seconds and 0.4 at 20. An item 10 seconds away must therefore be wanted 4.5 times as much as one at hand. The 5 seconds in the denominator is tuned, and the code gives no reason. We infer that it stops the score of a very near item from growing without bound.

Skill enters twice ([Table 1.7](01-one-server-frame.md#table-1-6)). `.lookahead_time` runs from 5 seconds at skill 0 to 30 at skill 100, so a weak bot ignores everything more than 5 seconds away and its factor is at most 1. `.prediction_error` runs from 1 to 0, so at skill 100 the bot knows each respawn exactly, and at skill 0 it believes an item will reappear up to one route time later than it will. [Figure 4.7](#f27-score-factor) plots the factor at three skills. Notice how much of the weight sits in the first few seconds: at skill 100 an item at hand counts 2.4 times as much as one 5 seconds away.

###### Figure 4.7 — The score factor (*L* − *t*)/(*t* + 5) at three skills {#f27-score-factor}

![Plot of the factor against the route time t from 0 to 30 seconds. At skill 100, L = 30 s, the curve starts at 6 and falls to 2.5 at 5 seconds, 1.33 at 10, 0.4 at 20 and 0 at 30. At skill 50, L = 17.5 s, it starts at 3.5 and reaches 0 at 17.5 seconds. At skill 0, L = 5 s, it starts at 1 and reaches 0 at 5 seconds.](/figures/f27_score_factor.svg)

*Plot of the exact formula of `botai.qc` 226 with L = 5 + 0.25 × skill (`SetAttribs`, `botimp.qc` 64). A candidate at or beyond L is not scored. The dots are the values given in the text.*

The respawn times themselves are id's rules, which Field's touch functions keep: 20 seconds for health and armor, 30 for weapons and ammunition (15 for ammunition in `deathmatch` 3 and 5), and, when the powerup option is on, 60 for the quad and 300 for the ring. In `deathmatch 2` health, armor and ammunition do not come back, and weapons are never taken away. The megahealth's 20 seconds start only when the extra health it gave has rotted away (`item_megahealth_rot`, `items.qc` 280–287), and in `deathmatch 4` it does not come back. Until then its think is not `SUB_regen`, so `AssignVirtualGoal` does not let it stand in for itself, and only a linked member of its goal number, if there is one, is priced in its place.

###### Table 4.12 — Inputs of the score {#table-4-12}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `EvalGoal` 226; `UpdateGoal` 337, 446–467; `EvalGoal2` 265–285 | time offset in the score | tuned constant | 5 s | none recoverable; we infer it bounds the score of a near item |
| `EvalGoal` | horizon and numerator | skill setting | `.lookahead_time` 5–30 s | [Table 1.7](01-one-server-frame.md#table-1-6) |
| `EvalGoal` | respawn error | skill setting | `.prediction_error` 1–0 | [Table 1.7](01-one-server-frame.md#table-1-6) |
| `EvalGoal`, `UpdateGoal` | route time from the bot's waypoint | general logic over map data | s | [Chapter 2](02-the-waypoint-graph.md)'s tables |
| `EvalGoal` | wait for the respawn | general logic | id's 20 s (health, armor; the megahealth after its rot), 30 s (weapons, ammunition) | id's respawn rules |
| `EvalGoal` | desire × (*L* − *t*)/(*t* + 5) | general logic | | |
| item touch functions | respawn time | server option | health, armor and ammunition none in `deathmatch 2`; ammunition 15 s in 3 and 5; quad 60 s, ring 300 s under the powerup option | weapons stay in 2 and 3 |

## 4.6 Tests that zero a goal {#sec-4-6}

Before scoring, `EvalGoal` can rule an item out.

*From `botai.qc`, `EvalGoal()` (Field's code), the tests before the score.*

```c
if (goal_desire > 0)
{
    if (time < goal_entity.touchPlayerTime)
    if (goal_entity.nextthink > 0)
    if (goal_entity.touchPlayer.realteam == realteam_)
    if (goal_entity.touchPlayer != self)
    {
        goal_entity.saved_goal_desire = 0;
        return;
    }
// [lines omitted]
    if (enemy_repel)
    {
        from_marker = enemy_touch_marker;
        to_marker.zone_marker();
        to_marker.sub_arrival_time();
        if (traveltime <= (goal_time - 1.25))
        {
            goal_desire = goal_desire + enemy_repel;
            goal_entity.saved_goal_desire = goal_desire;
            if (goal_desire <= 0)
                return;
        }
    }

    if (goal_entity.Z_ == 1)
    if (touch_marker_.Z1_task & DM6_DOOR)
    if (dm6_door.takedamage)
    if (enemy_ == look_object_)
    if (enemy_.firepower >= 50)
    {
        goal_entity.saved_goal_desire = 0;
        return;
    }
```

*A teammate is waiting there.* The first test drops an item that is respawning (`nextthink > 0`) while another player of the bot's `.realteam` has touched it in the last 2.5 seconds. `check_marker` records the toucher only on a quarter of the touches (`random() < 0.25`, `marker.qc` 46–50). Without `teamplay` every player has a team number of its own ([§3.2](03-noticing-an-enemy.md#sec-3-2)), so the test never fires; it belongs to the teamplay server option.

*A stronger enemy is closer.* When `goal_client` gave a desire of zero or less and the enemy's own `.enemy` is the bot, `enemy_repel` holds that desire. An item the enemy can reach at least 1.25 seconds sooner than the bot has the repulsion added to its desire, and is dropped if the result is not positive. With two equal players the repulsion is 0 and nothing changes.

*The dm6 door is shut and the enemy is armed.* An item in zone 1 is dropped when the route to zone 1 from the bot's waypoint passes the dm6 door (`Z1_task & DM6_DOOR`, [§2.7](02-the-waypoint-graph.md#sec-2-7)), the door is still shut (`dm6_door.takedamage`), the bot is looking at its enemy, and the enemy's firepower is at least 50. On dm4 and ztndm3 the first two conditions never hold. We infer that the bot does not turn its back to shoot the door open while an armed enemy is in view; [Chapter 5](05-following-a-route.md) explains the door.

[Figure 4.8](#f28-eval-goal-tests) puts the tests in the order the code runs them, from the desire call to the scoring of [Figure 4.6](#f26-eval-goal-score). Notice that the route time is looked up between the first and second tests, because the repulsion test needs it.

###### Figure 4.8 — `EvalGoal`: the tests that rule a candidate out {#f28-eval-goal-tests}

![Flow chart. EvalGoal calls the candidate's desire function; a desire of 0 or less is not scored. A respawning item that a teammate touched recently is not scored. Otherwise the route time t from the bot's waypoint is looked up. If a stronger enemy hunting the bot gets there at least 1.25 seconds sooner, its negative desire is added, and the candidate is not scored unless the desire stays above 0. A candidate behind the shut dm6 door, while the bot looks at an armed enemy, is not scored. Every other candidate goes on to the wait and the score.](/figures/f28_eval_goal_tests.svg)

*Code figure, an abstraction of `botai.qc` 174–215. The teammate test is four nested tests in the code and the door test five; each is drawn as one. "Not scored" means the candidate's saved desire is 0 or less, so the chaining pass of [§4.7](#sec-4-7) skips it too. `EvalGoal` is Field's code.*

###### Table 4.13 — Inputs of the tests {#table-4-13}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `EvalGoal` | dm6 door: zone 1, `Z1_task & DM6_DOOR`, `dm6_door` shut | map data | | |
| `EvalGoal` 198 | enemy's lead for repulsion | tuned constant | 1.25 s | none recoverable |
| `EvalGoal` 211 | enemy firepower that keeps the bot from the dm6 door | tuned constant | 50 (rating) | none recoverable; equals one attack bonus |
| `EvalGoal` | desire above 0 | general logic | | |
| `UpdateGoal` | repulsion only from a stronger enemy hunting the bot | general logic | | |
| `EvalGoal` | teammate waiting at a respawning item | server option | `teamplay` | `check_marker`'s 0.25 and 2.5 s act only through this test |

## 4.7 Fetching one goal on the way to another {#sec-4-7}

After `EvalGoal` has found the best goal, `UpdateGoal` asks whether some other goal near the bot should come first. It zeroes the best goal's saved desire ("don't pick twice", 416) and calls `EvalGoal2` for every candidate, and runs the same test for the enemy inline (424–476, Field's comment calls it `EvalClient2`).

*From `botai.qc`, `EvalGoal2()` (Field's code), the first order.*

```c
goal_desire = goal_entity.saved_goal_desire;
if (goal_desire > 0)
{
    goal_time2 = goal_entity.saved_goal_time;

    if (goal_time2 <= 5)
    {
        goal_marker2 = goal_entity.touch_marker;

    // first goal_entity, then best_goal

        from_marker = goal_marker2;
        best_goal_marker.zone_marker();
        best_goal_marker.sub_arrival_time();
        traveltime2 = goal_time2 + traveltime;
        if (traveltime2 < best_respawn_time)
            traveltime2 = best_respawn_time;

        if (traveltime2 < lookahead_time_)
        {
            goal_score2 = (goal_desire * (lookahead_time_ - goal_time2) / (goal_time2 + 5))
            + (best_goal_desire * (lookahead_time_ - traveltime2) / (traveltime2 + 5));
                if (goal_score2 > best_score2)
            {
                best_score2 = goal_score2;
                best_goal2 = goal_entity;
            }
        }
```

Only a goal whose time, wait included, is at most 5 seconds can come first. The first order prices going to that goal and then on to the best goal, with the best goal's time measured from the near goal's waypoint and raised to the best goal's wait. The second order (274–292) prices the best goal first and the near goal after it. The bot switches to the near goal only when its order beats both the best goal's own score and every best-goal-first pair, which can only raise the bar. The result becomes `.goalentity`, and the chosen goal's wait becomes the bot's `.goal_respawn_time` (535–536), which [Chapter 5](05-following-a-route.md)'s `frogbot_marker_touch` reads to decide whether to wait at the item.

[Figure 4.9](#f29-eval-goal2) draws both orders. Notice that the second order can only set `best_goal2` back to the best goal, which is how a best-goal-first pair raises the bar for every later candidate.

###### Figure 4.9 — `EvalGoal2`: a goal on the way, in both orders {#f29-eval-goal2}

![Flow chart. UpdateGoal starts with best_goal2 the best goal and best_score2 its score. A candidate with a saved desire above 0 and a time t of at most 5 seconds is tried in two orders. Candidate first: T is t plus the route time to the best goal, at least the best goal's wait, and the score is D times f(t) plus the best goal's desire times f(T). If T is below L and the score beats best_score2, best_goal2 becomes the candidate. Best goal first: T is the best goal's time plus the route time to the candidate, at least the candidate's wait, and the score is the best goal's score plus D times f(T); if T is below L and the score beats best_score2, best_goal2 becomes the best goal. Then the next candidate.](/figures/f29_eval_goal2.svg)

*Code figure, an abstraction of `botai.qc` 243–295 with the starting values of 413–422. D is the candidate's saved desire, D_best the best goal's, and f(x) is (L − x)/(x + 5). The enemy's inline test (424–476) is the same with the enemy as the candidate. `EvalGoal2` is Field's code.*

The inline test for the enemy has no "don't pick twice" guard. When the enemy is itself the best goal and within 5 seconds, it pairs the enemy with itself: the lookup from a waypoint to itself gives 0 seconds ([§2.7](02-the-waypoint-graph.md#sec-2-7)), so the pair scores twice the enemy's own score. An item's own score is at most the enemy's, so a pair that takes the item first can beat this only if the lookup times the way through the item as quicker than the way straight to the enemy, which happens only where the lookup overstates the direct route. In practice, while the bot hunts an enemy less than 5 seconds away, it does not stop for an item first. Whether Field intended this is not recorded.

###### Table 4.14 — Inputs of chaining {#table-4-14}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `EvalGoal2` 250; `UpdateGoal` 431 | window for a goal on the way | tuned constant | 5 s | none recoverable |
| `EvalGoal2`, `UpdateGoal` | both orders of a pair | general logic | | |
| `UpdateGoal` | "don't pick twice" for items, not for the enemy | general logic | | |

## 4.8 When the choice is refreshed {#sec-4-8}

Apart from the 2-to-3-second timer, these events set `.goal_refresh_time` to 0, so that the next think chooses again:

- any player takes the bot's goal: every pickup that removes the item calls `UpdateGoalEntity`, which walks the Frogbot's client list and resets every player whose `.goalentity` is the item (`botai.qc` 548–557); a backpack in `deathmatch 4` is removed without the call (`items.qc` 1605–1619), so a bot heading for it notices only at its timed refresh;
- the bot touches its goal item while it is there, even if it cannot take it (each touch function, for example `items.qc` 207–208);
- the bot's goal is its enemy, the enemy stays out of sight past `.enemy_time`, and `BestEnemy` then picks another enemy or none (`botai.qc` 1873–1884);
- while the bot's goal is its enemy (or it has neither), a player of another team whose `.firepower` is above that of the bot's look target hits the bot and becomes its enemy (`combat.qc` 144–152);
- the bot's enemy dies, becomes an observer or disconnects while it is also the bot's goal (`ResetItems`, `client.qc` 118–127);
- the bot respawns (`FrameAI` 2198).

An item that respawns does not refresh anyone. The bot already predicted the respawn when it scored the item.

Desires change at the events that change inventories. A pickup sets the `UPDATE_WEAPONS` flag, and the next think of that player, bot or human, runs `UpdateWeapons`. Firing sets `DELAY_UPDATE_WEAPONS` instead, which each think turns into an update with probability 0.2 (`FrameAI` 1812–1819), so ammunition spent shows in the desires about a second later on average. Humans run these updates too, so the bot's denial terms read a human opponent's real inventory. [Table 4.15](#table-4-15) names the functions that run at these events, and [Table 4.16](#table-4-16) classifies the timing.

###### Table 4.15 — Functions that run at a pickup, a hit or a death {#table-4-15}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `UpdateTotalDamage` | `botai.qc` 565–657 | `NewItems` at spawn; `health_touch`, `armor_touch`, `item_megahealth_rot`; `T_Damage` (`combat.qc` 188–234); the regeneration rune | Field's code | [health and armor, §4.4](#health-and-armor) |
| `UpdateGoalEntity` | `botai.qc` 548–557 | the item touch functions and `BackpackTouch`, with `self` the item | Field's code | the list above |
| `weapon_touch`, `ammo_touch`, `BackpackTouch` | `items.qc` 523, 838, 1588 | the engine, when a player touches the item | id's code as modified by Field | the list above; respawn times in [§4.5](#sec-4-5) |
| `health_touch`, `armor_touch`, `powerup_touch` | `items.qc` 191, 298, 1203 | the engine, when a player touches the item | Field's code; each replaces id's function and keeps 41–49% of id's tokens | the list above; `armor_touch`'s `HURT_SELF` in [§4.4](#sec-4-4) |
| `lose_artifact_invulnerability`, `_envirosuit`, `_invisibility`, `_super_damage` | `items.qc` 1335–1499 | `ResetItems` at a death; `PlayerPostThink_apply` when a powerup runs out; for invulnerability also `ForceGib` at a match start | Field's code | [powerups, §4.4](#powerups) |

###### Table 4.16 — Inputs of the refresh {#table-4-16}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `UpdateGoal` 305 | refresh period | tuned constant | 2 + [0, 1) s | none recoverable |
| `FrameAI` 1814 | delayed update after firing | tuned constant | 0.2 per think (probability) | none recoverable |
| refresh events | `.goal_refresh_time = 0` | general logic | | the list above |
| `UpdateGoal` | hand-on: `.goalentity`, `.goal_respawn_time` | general logic | | read by [Chapter 3](03-noticing-an-enemy.md) and [Chapter 5](05-following-a-route.md) |

## 4.9 The dm6 duel: from the launcher to the opponent {#sec-4-9}

One assumption matters more here than in other chapters: dm6's item positions are unknown without the level's entity list.

The bot and the opponent have just spawned with 100 health, no armor and the shotgun with 25 shells. Both rate 10, and `UpdateWeapons` gives each the same desires. The bot's prices, its own desire plus the opponent's as [Table 4.6](#table-4-6) and [Table 4.8](#table-4-8) weight it, are in the first column of [Table 4.17](#table-4-17). The opponent is worth 0, since the two are equal. The quad and the ring would be worth 300 each, but the example's server leaves the powerup option off, so any powerup on dm6 was removed at load ([powerups, §4.4](#powerups)). So the launcher is not the strongest desire. The example's assumption that the bot first goes for the launcher holds only where the launcher's score wins: against a yellow armor 10 seconds away (score 300 × 4/3 = 400), the launcher must be less than 5.9 seconds away (180 × (30 − *t*)/(*t* + 5) above 400). Because the opponent, a human, also runs `BestEnemy` in `FrameAI` ([§3.1](03-noticing-an-enemy.md#sec-3-1)), its `.enemy` is the bot, but its desire is 0, so there is no repulsion.

When the bot takes the launcher, `weapon_touch` adds 5 rockets, sets `UPDATE_WEAPONS`, refreshes the bot's goal and schedules the respawn 30 seconds ahead. At the next think the bot rates 8 × 5 + 10 = 50 before the bonus and 100 after it, and its prices become the second column of [Table 4.17](#table-4-17).

###### Table 4.17 — The bot's prices before and after it takes the launcher {#table-4-17}

| Candidate | Just spawned | Holding the launcher, 5 rockets |
|---|---:|---:|
| red armor | 400 | 400 |
| yellow armor | 300 | 300 |
| rocket launcher | 180 | 140, waiting about 30 s |
| lightning gun | 135 | 95 |
| megahealth | 100 | 100 |
| green armor | 85.7 | 85.7 |
| grenade launcher | 80 | 90 |
| rockets | 40 | 70 |
| health box | 0 | 0 |
| the opponent | 0 | 90, or 190 while the bot looks at it |

*Desire points: the bot's own desire plus the opponent's, weighted as in Tables 4.6 and 4.8; the opponent's inventory is unchanged. Only items whose kind dm6 has, and that are present, are candidates; which they are needs the map's entity list.*

The opponent is now worth (100 × 100 − 100 × 10) × 0.01 = 90, or 190 once the bot looks at it, at a factor (30 − *t*)/(*t* + 5) for a route time *t* to the opponent. The launcher is still a candidate, through its own marker while it respawns, at 50 + 90 = 140, but with a wait just under 30 seconds its score is below 1. Rockets are worth 50 + 20 = 70, the yellow armor still 300 and the red 400. The bot turns to the opponent only where no armor outscores it, which the example assumes. Once the opponent is the best goal, chaining cannot put an item first while the opponent is within 5 seconds ([§4.7](#sec-4-7)). `.goalentity` becomes the opponent and `.goal_respawn_time` is the current time.

## 4.10 What choosing a goal depends on {#sec-4-10}

The decisive inputs of this chapter are classified beside the code they belong to: the candidates in [Table 4.5](#table-4-5), the health and armor desires in [Table 4.7](#table-4-7), the weapon and ammunition desires in [Table 4.9](#table-4-9), the powerups in [Table 4.10](#table-4-10), the enemy in [Table 4.11](#table-4-11), the score in [Table 4.12](#table-4-12), the tests in [Table 4.13](#table-4-13), chaining in [Table 4.14](#table-4-14) and the refresh in [Table 4.16](#table-4-16), each tuned constant with its value, unit and recoverable rationale. Together, at default settings, they hold 2 rows of map data, 23 tuned constants, 4 derived constants, 2 skill settings and 14 rows of general logic, and 9 server-option rows.

Most of what a Frogbot wants is a table typed in by hand: 23 tuned constants, against 2 skill settings and 2 inputs from the map. But the table is not the whole of it. Armor and health are priced by exact arithmetic over id's damage rule, the combination of desire and distance is one general formula, and which items exist to be wanted at all is map data, because the waypoint file gives most goals their numbers.

## What this means in practice {#practical-meaning}

You can now make a fair guess at what a Frogbot will fetch. Ask what it lacks, what its enemy would gain and what is close. A bot that has just spawned prices the red armor highest, then the yellow armor, then the rocket launcher. Distance can overturn that order. At skill 100 an item at hand counts 2.4 times as much as the same item five seconds away. A launcher less than about six seconds away beats a yellow armor ten seconds away.

The enemy is judged in the same way. The bot hunts when it rates its own health, armor and weapons above the enemy's, and it is keener once it is looking at that enemy. When a stronger enemy is hunting it, it marks down items that enemy would reach first. If the enemy it is hunting is within five seconds, it will not normally stop for an item on the way.

The guess is only as good as the numbers. The health and armor prices follow the game's rules, apart from two that are doubled without explanation. The code gives no basis for the weapon prices, so a mod with different weapons needs new ones. An item placed on the map without a goal number is never fetched, however useful it would be.

If you write QuakeC, compute a price from [Table 4.6](#table-4-6), [Table 4.8](#table-4-8) and [Table 4.11](#table-4-11) with both players' inventories, and score it by the formula in [§4.5](#sec-4-5), counting the wait for an item that is not there. The priorities live in `UpdateWeapons` and `UpdateTotalDamage` in `botai.qc` and in the `goal_*` functions in `items.qc` and `client.qc`, not where the file names suggest. A new item needs five things:

1. a spawn function that assigns a desire function to `.desire` and ends in `StartItem`, so that `PlaceItem` makes the item a marker;
2. a goal number, either a built-in one in the spawn code or a `G` call in each waypoint file, within the 24 that `UpdateGoal` reads;
3. a touch function that calls `check_marker`, and that calls `AssignVirtualGoal` and `UpdateGoalEntity` when the item is taken;
4. a respawn that `AssignVirtualGoal` can recognize: the touch function sets `.goal_respawn_time` and a positive `.nextthink` and leaves `SUB_regen`, which `PlaceItem` set, as the think;
5. if its value depends on inventory, a `.desire_*` field kept by `UpdateWeapons` or `UpdateTotalDamage`.

A port that keeps the table keeps its blind spots too. The pentagram is never a goal, even with powerups on, and the only player the bot hunts is the enemy it already has.

## 4.11 Other implementation details {#sec-4-11}

`goal_rune`, the desire for a rune in the rune game built on Zoid's CTF runes, is outside this book. So are the lines of `UpdateTotalDamage` and `UpdateWeapons` that double durability or rating for a rune. `MatchStartItem` holds every item until a match starts in match mode. The `HURT_SELF` flag that `armor_touch` sets belongs to [Chapter 6](06-looking-and-firing.md).

## 4.12 What changed in Frogbot 0.13 {#sec-4-12}

In 0.13, Field's later test version, `UpdateGoal`, `EvalGoal` and `EvalGoal2` move to `botgoals.qc` (77%, 64% and 90% of their text kept), `UpdateWeapons` to `botweap.qc` (99%) and `UpdateTotalDamage` to `botstat.qc` unchanged; the desire functions and `goal_client` are identical. The largest change is that the enemy is no longer a goal: the blocks that score and chain the enemy are commented out, and `goal_client`'s result is used only to decide whether to run away. When the bot is the weaker and its enemy is hunting it, a new test under `#define _runaway_` drops any goal whose squared route time from the enemy is not more than the squared time from the enemy to the bot plus the squared time from the bot to the goal; it replaces the 1.25-second rule, which is commented out with the teammate test and the dm6 door test. `UpdateGoal` also writes a team bit, `.teamflag`, on the chosen goal, which we found read only by a debug print. Today's bots descend from 0.13 ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)), so the code they descend from fetches items by this table but does not hunt by desire; whether today's C translation still does was not checked.
