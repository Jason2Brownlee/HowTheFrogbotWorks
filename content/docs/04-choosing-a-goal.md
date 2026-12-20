---
title: "Chapter 4: Choosing what to go for"
weight: 40
---

*How does the bot decide which item or player to go for next?*

Every two to three seconds a Frogbot prices each thing it could fetch and takes the best. The price of a thing is its *desire*, a number that a small function attached to the item computes from the bot's own inventory and its enemy's, multiplied by a factor that falls with the route time to it: desire × (30 − t) / (t + 5) at the default skill, for a route time of *t* seconds. Before it commits, the bot checks whether a goal within 5 seconds is worth fetching on the way. For armor and health the desire is exact arithmetic: it is how much more damage the bot could absorb under id's armor rule, so it is general logic. For weapons, ammunition, powerups and the enemy it is a hand-tuned table of literals that no comment explains, and most entries add what the item is worth to the enemy, so the bot also fetches things to deny them. The candidates are not every item on the map but the nearest member of each of at most 24 goal numbers, most of them written by hand into the map's waypoint file. Skill sets how far ahead the bot looks and how well it predicts a respawn.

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

The functions that price items are Field's, but most of them sit in id's files. The 25 `goal_*` functions that compute an item's desire (26 with the rune's), the `lose_artifact_*` timers and the backpack helpers are in `items.qc`, and `goal_client` and `goal_client6`, the desire to chase a player, are in `client.qc`. None has a counterpart in id's QuakeC. File names are therefore a poor guide here: the goal logic is split between `botai.qc` and two files that keep id's names.

```text
UpdateTotalDamage(), UpdateWeapons()   at a pickup, a hit, a shot     --> .desire_*, .total_damage, .firepower
goal_*(), goal_client()                one call per candidate          --> desire (own + enemy's)
EvalGoal()                             desire x (L - t) / (t + 5)      --> best goal
EvalGoal2()                            a goal within 5 s first?        --> .goalentity
```

*A text sketch of one flow with eight nodes: four groups of functions on the left, four results on the right. The finished figure belongs to the visual pass.*

[Table 4.1](#table-4-1) names every function on this path with its file, caller, stage and lineage.

###### Table 4.1 — Functions on the path of this chapter {#table-4-1}

| Function | File, lines | Called by | Stage | Lineage |
|---|---|---|---|---|
| `FrameAI`, the SetGoalentity block | `botai.qc` 1906–1911 | `StartFrame` ([§1.4](01-one-server-frame.md#sec-1-4)); a bot's think with `AWARE_SURROUNDINGS` | think pass | Field's code |
| `FrameAI`, the weapon-update block | `botai.qc` 1812–1819 | every think of a listed player, bot or human | think pass | Field's code |
| `UpdateGoal` | `botai.qc` 303–540 | SetGoalentity | think pass | Field's code |
| `EvalGoal` | `botai.qc` 172–235 | `UpdateGoal`, once per candidate item | think pass | Field's code |
| `EvalGoal2` | `botai.qc` 243–295 | `UpdateGoal`, once per candidate item | think pass | Field's code |
| `goal_client`, `goal_client6` | `client.qc` 1513–1533 | `UpdateGoal`, through the enemy's `.desire` | think pass | Field's code, in id's file |
| `goal_NULL` and the 24 other item desires ([Table 4.3](#table-4-3)) | `items.qc` 50–1586 | `EvalGoal`, through the item's `.desire` | think pass | Field's code, in id's file |
| `UpdateTotalDamage` | `botai.qc` 565–657 | `NewItems` at spawn; `health_touch`, `armor_touch`, `item_megahealth_rot`; `T_Damage` (`combat.qc` 188–234); the regeneration rune | at an event | Field's code |
| `UpdateWeapons` | `botai.qc` 665–804 | the weapon-update block; `NewItems` | think pass; at spawn | Field's code |
| `UpdateGoalEntity` | `botai.qc` 548–557 | the item touch functions and `BackpackTouch`, with `self` the item | at a pickup | Field's code |
| `ClientConnect_apply` | `client.qc` 1535–1562 | `AddBot`, `ClientConnect` ([§1.2](01-one-server-frame.md#sec-1-2)) | connect | Field's code, replacing id's `ClientConnect` |
| Item spawn functions (`item_health`, `item_armor1`, `weapon_rocketlauncher`, `item_shells` and the rest) | `items.qc` 148–1478 | the engine, at map load | load | id's code as modified by Field |
| `weapon_touch`, `ammo_touch`, `BackpackTouch` | `items.qc` 523, 838, 1588 | the engine, when a player touches the item | at a pickup | id's code as modified by Field |
| `health_touch`, `armor_touch`, `powerup_touch` | `items.qc` 191, 298, 1203 | the engine, when a player touches the item | at a pickup | Field's code; each replaces id's function and keeps 41–49% of id's tokens |
| `DropBackpack` | `items.qc` 1726–1820 | `PlayerDie` (`player.qc` 595) | at a death | Field's code; it replaces id's `DropBackpack` and keeps id's toss, ammunition copy and two-minute removal (47% of id's tokens) |
| `InitDynamicItem`, `LocateDynamicItem` | `items.qc` 1568–1578, 1517–1549 | `DropBackpack`; then the backpack's own think | at a death; every 1 s while it moves | Field's code |
| `lose_artifact_invulnerability`, `_envirosuit`, `_invisibility`, `_super_damage` | `items.qc` 1335–1499 | `ResetItems`; `PlayerPostThink_apply` when a powerup runs out | at a death; post-think | Field's code |

The lineage labels come from `workflow/research/lineage.json`. Chapter 2 explains the goal tables that `UpdateGoal` reads ([§2.8](02-the-waypoint-graph.md#sec-2-8)), Chapter 1 explains `NewItems`, `ResetItems` and `SetAttribs` ([Table 1.2](01-one-server-frame.md#table-1-2) and [Table 1.7](01-one-server-frame.md#table-1-7)), and `check_marker`, which every touch function calls first, belongs to Chapter 5.

## 4.2 What the choice reads {#sec-4-2}

As in Chapter 3, Field copies the bot's fields into globals with a trailing underscore at the top of the think, and passes arguments in globals. [Table 4.2](#table-4-2) lists the names this chapter uses.

###### Table 4.2 — Fields and globals of this chapter {#table-4-2}

| Name | Kind | Meaning here | Written by |
|---|---|---|---|
| `.desire` | field of an item or player | the function that prices it | item spawn functions, `DropBackpack`, `ClientConnect_apply`; `dropper` gets `goal_NULL` (`botimp.qc` 127) |
| `goal_desire`, `enemy_desire` | global | the result of an item's or a player's `.desire` | the desire functions |
| `virtual_enemy` | global | whose desire the denial term reads: the enemy, or `dropper` | `UpdateGoal` 319, 354 |
| `.desire_health0` … `.desire_armorInv`, `.desire_shells` … `.desire_lightning` | field of every player | what each kind of item is worth to that player now | `UpdateTotalDamage`, `UpdateWeapons` |
| `.total_damage` | field of every player | damage the player can take before dying | `UpdateTotalDamage` |
| `.total_armor` | field of a player or an armor item | `armortype` × `armorvalue` | `UpdateTotalDamage`; armor spawn functions |
| `.firepower` | field of every player | a 0–100 rating of the player's weapons and ammunition | `UpdateWeapons` |
| `.goal_respawn_time` | field of an item; of a bot | when the item reappears; for a bot, when its goal will be there | item touch functions; `DropBackpack`; `UpdateGoal` 536 |
| `.saved_goal_desire`, `.saved_goal_time`, `.saved_respawn_time` | field of a candidate | `EvalGoal`'s results, reused by `EvalGoal2` | `EvalGoal`, `UpdateGoal` |
| `.goalentity` | field of a bot | the chosen goal: an item, a backpack, a player or `world` | `UpdateGoal` 535, 539 |
| `.goal_refresh_time` | field of a bot | when to choose again | `UpdateGoal` 305; set 0 by the events in [§4.8](#sec-4-8) |
| `.Gk_`, `.virtual_goal` | fields of a marker | nearest member of goal *k*; a stand-in while it respawns | Chapter 2 ([§2.8](02-the-waypoint-graph.md#sec-2-8)) |
| `.touchPlayer`, `.touchPlayerTime` | fields of an item | a player who touched it, sampled, and until when it counts | `check_marker` (`marker.qc` 46–50) |
| `lookahead_time_`, `prediction_error_` | globals | the bot's horizon and respawn error, from skill | `FrameAI` 1841; `UpdateGoal` 307 |
| `enemy_repel` | global | the enemy's (negative) desire to chase the bot | `UpdateGoal` 350 |

## 4.3 The candidates {#sec-4-3}

`UpdateGoal` does not look at every item on the map. It looks at three kinds of candidate.

*Goal numbers.* For each *k* from 1 to 24 it evaluates `touch_marker_.Gk_.virtual_goal`, the member of goal *k* that Chapter 2's tables name as nearest in route time to the bot's waypoint, or its stand-in while that member respawns ([§2.8](02-the-waypoint-graph.md#sec-2-8)). It does this in 24 written-out pairs of lines, 356–403, and again for chaining at 478–525. Items that share a goal number therefore compete only by distance: of several shell boxes numbered alike, only the nearest is priced. Goal numbers 1 to 18 come from the map file (`G1(m51)` and so on); dm6's file gives 16 numbers to 20 entity markers, so four numbers have two members. Numbers 19 to 24 are given out by the spawn code of six item kinds: `item_cells` 19, `weapon_supernailgun` 20, `weapon_supershotgun` 21, `weapon_nailgun` 22, `item_spikes` 23 and `item_shells` 24 (`items.qc` 1062, 700, 624, 662, 982, 942; `item_weapon` 1108, 1130) ([§B.5](appendix-b-waypoint-format.md#sec-b-5)). An item that its map file does not number, and whose kind has no built-in number, is never a goal. The rocket launcher and every other item without a built-in number depend on the map file.

*Dropped backpacks.* It then walks every entity whose classname is `dynamic_item` and has a waypoint (405–411). `DropBackpack`, which id's death code calls, makes the backpack such an item in every deathmatch mode except 4, if it is worth anything to the code: a backpack holding a weapon other than the axe or shotgun takes that weapon's desire function, in its form for `deathmatch 1`; otherwise it is priced as cells if it holds more than five times as many cells as rockets, as rockets if it holds any, as nails if it holds at least 50, and else it is not a goal (`items.qc` 1746–1790). Its `.goal_respawn_time` is the moment of the drop, so it is available at once. `InitDynamicItem` gives it the waypoint that `LocateMarker` finds from the dying player's position, or none if that waypoint is marked unreachable. `LocateDynamicItem` looks again every second while the backpack is still moving and once more when it comes to rest; a backpack that then has no waypoint loses its classname, which takes it off the list. id's two-minute removal stays. In `deathmatch 4` every backpack is a goal priced by `goal_health_backpack`: 20, or 0 for a player with the pentagram, because there a backpack gives 10 health.

*The enemy.* If the bot's enemy has a waypoint, `UpdateGoal` prices it first (317–352), through the enemy's own `.desire`, which `ClientConnect_apply` set to `goal_client` when `deathmatch` is 3 or less and to `goal_client6` otherwise. No other player is a candidate, so a bot never chases a player who is not its enemy.

The same block sets `virtual_enemy`, whose desires the item prices add ([§4.4](#sec-4-4)): the enemy if it has a waypoint, else `dropper`. `dropper` is a helper entity that `InitParameters` gives a player's starting inventory by calling `NewItems` on it (`botimp.qc` 124–131), so with no enemy the bot prices denial against a freshly spawned player who does not exist.

## 4.4 Desire: what a thing is worth now {#sec-4-4}

`EvalGoal` starts with `goal_entity.desire()`. QuakeC calls a function stored in a field without changing `self`, so inside the desire function `self` is the bot, and `virtual_enemy` is the enemy. The result goes in the global `goal_desire`. Every item desire function reads at most two things: the bot's own `.desire_*` field for that kind of item, and the same field of `virtual_enemy`.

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

If the bot itself gains from the yellow armor, the desire is its own gain plus the enemy's, so the armor is worth fetching for what it would give the enemy too. If the bot gains nothing, it still goes for the armor, for the enemy's gain alone, when it holds the rocket launcher with rockets, has at least 50 health, has no quad damage running and its own armor is 100 or less on the `.total_armor` scale. The code gives no reason for these conditions. We infer that a well-armed bot denies an armor it cannot use. The touch function closes the loop: when a bot touches armor that it cannot take and that armor is its goal, `armor_touch` sets the bot's `HURT_SELF` flag (`items.qc` 317–329), which the firing code of Chapter 6 reads.

[Table 4.3](#table-4-3) gives every desire function in the same form.

###### Table 4.3 — The desire functions {#table-4-3}

| Function | Item | Desire | Weight on the enemy's desire |
|---|---|---|---|
| `goal_health0` | health box (15 or 25) | own `.desire_health0` | 0 |
| `goal_health2` | megahealth | own `.desire_health2` | 0 |
| `goal_armor1` | green armor | own `.desire_armor1` | 0 |
| `goal_armor2` | yellow armor | own + enemy's `.desire_armor2`; enemy's alone under the conditions above | 1 |
| `goal_armorInv` | red armor | as yellow, without the test on the bot's own armor | 1 |
| `goal_supershotgun1`, `goal_nailgun1`, `goal_supernailgun1`, `goal_lightning1` | weapon | own + 0.5 × enemy's | 0.5 |
| `goal_grenadelauncher1`, `goal_rocketlauncher1` | weapon | own + enemy's | 1 |
| `goal_supershotgun2` … `goal_rocketlauncher2` | weapon, when `deathmatch` is not 1 | as the form *1*, but 0 if the bot already has the weapon | as *1* |
| `goal_shells`, `goal_spikes` | ammunition | own, 0 at the carrying limit (100 shells, 200 nails) | 0 |
| `goal_rockets` | rockets | own + enemy's, 0 at 100 rockets | 1 |
| `goal_cells` | cells | own + 0.5 × enemy's, 0 at 100 cells | 0.5 |
| `goal_artifact_invisibility`, `goal_artifact_super_damage` | ring of shadows, quad damage | 200 + own `.total_damage` | 0 |
| `goal_NULL` | pentagram of protection, biosuit, `dropper` | 0 | 0 |
| `goal_health_backpack` | backpack in `deathmatch 4` | 20, or 0 while the bot is invulnerable | 0 |
| `goal_client` | the enemy, `deathmatch` 1–3 | ((own `.total_damage` + 100 if looking at it) × own `.firepower` − enemy's `.total_damage` × enemy's `.firepower`) × 0.01 | |
| `goal_client6` | the enemy, `deathmatch` 4–6 | 300 − enemy's `.total_damage` | |

Two things stand out. The pentagram and the biosuit are never goals: their spawn functions give them `goal_NULL` (`items.qc` 1331, 1372). And the quad and the ring are worth 200 plus the bot's own durability whatever it carries, with no term for the enemy. The `lose_artifact_*` functions end each powerup's effect; `ResetItems` calls them at death and `PlayerPostThink_apply` when the time runs out. They matter here only because they clear the `invisible_finished`, `invincible_finished` and `super_damage_finished` times that `goal_client` and `goal_armor2` read.

### Health and armor are priced by id's damage rule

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

So the bot's appetite for health and armor is general logic: an exact count of hit points under id's rules, in units of damage, with two tuned doublings.

### Weapons and ammunition are a tuned table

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

The launcher is wanted by 100 minus the rating, so a player with only the shotgun and 25 shells (rating 10) wants it at 90. Rockets are wanted at 20 minus the rockets carried, never below 5, and once the player has the launcher, rockets and the grenade launcher take the launcher's desire. Cells follow the same pattern with 50 and a factor 0.2. The lines that follow (738–783) do the same for the smaller weapons: the grenade launcher at 50 minus the rating, the super shotgun at 20 minus the rating, the nailguns at the larger of that and the nail desire, and shells and nails at most 2.5 each, and only while the rating is under 20. Every threshold sits where its formula meets its floor (20 − 15 = 5, (50 − 37.5) × 0.2 = 2.5, 0.4 × 25 = 10, 0.4 × 50 = 20), so each desire is continuous; that is the only part of the table the code explains. Why a rocket is worth 8, a cell 1 and a nail 0.1, or why the launcher's ceiling is 100, the code does not say.

Only after the desires does the function add the attack bonus, 50 for the rocket launcher with rockets and 50 more for the lightning gun with at least 10 cells (677, 692), cap the rating at 100 again, and multiply it by 4 while quad damage runs. So `.firepower` (what Chapter 3's `T_Damage` block and `goal_client` compare) includes the bonus, but the weapon desires do not.

The table mixes units. Armor and health desires count hit points; weapon desires count points of a rating that has no unit; `goal_client` multiplies hit points by rating and divides by 100. They are added and compared as if they were one currency, and only the tuned literals make the exchange rate.

### The enemy

*From `client.qc`, `goal_client()` (Field's code).*

```c
float() goal_client =
{
    if (time < virtual_enemy.invisible_finished)
        enemy_desire = 0;	// can't see so how chase?
    else if (time < virtual_enemy.invincible_finished)
        enemy_desire = 0;	// invincible
    else if (enemy_ == look_object_)
        enemy_desire = ((self.total_damage + 100) * self.firepower - virtual_enemy.total_damage * virtual_enemy.firepower) * 0.01;
    else
        enemy_desire = (self.total_damage * self.firepower - virtual_enemy.total_damage * virtual_enemy.firepower) * 0.01;
};
```

The bot wants its enemy in proportion to how much stronger it is, measured as durability times firepower, and a little more (100 extra hit points of its own) when it is already looking at the enemy. An enemy that is invisible or invulnerable is worth nothing, and the comment "can't see so how chase?" gives the reason for the first. An enemy that is stronger gives a negative desire, which `UpdateGoal` turns into repulsion ([§4.6](#sec-4-6)) if that enemy is hunting the bot. In `deathmatch` 4 to 6, where everyone starts fully armed, `goal_client6` wants an enemy by 300 minus its durability.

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

for *t* below *L*, and the item is skipped otherwise. The highest score wins; a player is scored the same way at 335–345, with no wait.

The factor (*L* − *t*)/(*t* + 5) is 6 for an item beside the bot at *L* = 30, 2.5 at 5 seconds, 4/3 at 10 seconds and 0.4 at 20. An item 10 seconds away must therefore be wanted 4.5 times as much as one at hand. The 5 seconds in the denominator is tuned, and the code gives no reason. We infer that it stops the score of a very near item from growing without bound.

Skill enters twice ([Table 1.6](01-one-server-frame.md#table-1-6)). `.lookahead_time` runs from 5 seconds at skill 0 to 30 at skill 100, so a weak bot ignores everything more than 5 seconds away and its factor is at most 1. `.prediction_error` runs from 1 to 0, so at skill 100 the bot knows each respawn exactly, and at skill 0 it believes an item will reappear up to one route time later than it will. The respawn times themselves are id's rules, which Field's touch functions keep: 20 seconds for health and armor, 30 for weapons and ammunition (15 for ammunition in `deathmatch` 3 and 5), 60 for the quad and 300 for the ring, and none at all in `deathmatch 2`.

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

*The dm6 door is shut and the enemy is armed.* An item in zone 1 is dropped when the route to zone 1 from the bot's waypoint passes the dm6 door (`Z1_task & DM6_DOOR`, [§2.7](02-the-waypoint-graph.md#sec-2-7)), the door is still shut (`dm6_door.takedamage`), the bot is looking at its enemy, and the enemy's firepower is at least 50. On dm4 and ztndm3 the first two conditions never hold. We infer that the bot does not turn its back to shoot the door open while an armed enemy is in view; Chapter 5 explains the door.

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

Only a goal whose time, wait included, is at most 5 seconds can come first. The first order prices going to that goal and then on to the best goal, with the best goal's time measured from the near goal's waypoint and raised to the best goal's wait. The second order (274–292) prices the best goal first and the near goal after it. The bot switches to the near goal only when its order beats both the best goal's own score and every best-goal-first pair, which can only raise the bar. The result becomes `.goalentity`, and the chosen goal's wait becomes the bot's `.goal_respawn_time` (535–536), which Chapter 5's `frogbot_marker_touch` reads to decide whether to wait at the item.

The inline test for the enemy has no "don't pick twice" guard. When the enemy is itself the best goal and within 5 seconds, it pairs the enemy with itself: the lookup from a waypoint to itself gives 0 seconds ([§2.7](02-the-waypoint-graph.md#sec-2-7)), so the pair scores twice the enemy's own score. An item's own score is at most the enemy's, so a pair that takes the item first can beat this only if the lookup times the way through the item as quicker than the way straight to the enemy, which happens only where the lookup overstates the direct route. In practice, while the bot hunts an enemy less than 5 seconds away, it does not stop for an item first. Whether Field intended this is not recorded.

## 4.8 When the choice is refreshed {#sec-4-8}

Apart from the 2-to-3-second timer, these events set `.goal_refresh_time` to 0, so that the next think chooses again:

- any player takes the bot's goal: every pickup calls `UpdateGoalEntity`, which walks Field's client list and resets every player whose `.goalentity` is the item (`botai.qc` 548–557);
- the bot touches its goal item while it is there, even if it cannot take it (each touch function, for example `items.qc` 207–208);
- SetEnemy picks a new enemy that is not the goal (`botai.qc` 1883–1884);
- an enemy hits the bot while it is hunting its enemy (`combat.qc` 149–150);
- the bot's enemy dies, becomes an observer or disconnects (`ResetItems`, `client.qc` 125–126);
- the bot respawns (`FrameAI` 2198).

An item that respawns does not refresh anyone. The bot already predicted the respawn when it scored the item.

Desires change at the events that change inventories. A pickup sets the `UPDATE_WEAPONS` flag, and the next think of that player, bot or human, runs `UpdateWeapons`. Firing sets `DELAY_UPDATE_WEAPONS` instead, which each think turns into an update with probability 0.2 (`FrameAI` 1812–1819), so ammunition spent shows in the desires about a second later on average. Humans run these updates too, so the bot's denial terms read a human opponent's real inventory.

## 4.9 The dm6 duel: from the launcher to the opponent {#sec-4-9}

The running example is a hand trace under stated assumptions, not a recorded game, and dm6's item positions are unknown without the map's entity list.

The bot and the opponent have just spawned with 100 health, no armor and the shotgun with 25 shells. Both rate 10, and `UpdateWeapons` gives each the same desires. The bot's prices, its own desire plus the opponent's, are: red armor 400, yellow armor 300, quad and ring 300 each, rocket launcher 180, lightning gun 135, megahealth 100, green armor 85.7, grenade launcher 80, rockets 40. The opponent is worth 0, since the two are equal. So the launcher is not the strongest desire. The example's assumption that the bot first goes for the launcher holds only where the launcher's score wins: against a yellow armor 10 seconds away (score 300 × 4/3 = 400), the launcher must be less than 5.9 seconds away (180 × (30 − *t*)/(*t* + 5) above 400). Because the opponent, a human, also runs `BestEnemy` in `FrameAI` ([§3.1](03-noticing-an-enemy.md#sec-3-1)), its `.enemy` is the bot, but its desire is 0, so there is no repulsion.

When the bot takes the launcher, `weapon_touch` adds 5 rockets, sets `UPDATE_WEAPONS`, refreshes the bot's goal and schedules the respawn 30 seconds ahead. At the next think the bot rates 8 × 5 + 10 = 50 before the bonus and 100 after it. The opponent is now worth (100 × 100 − 100 × 10) × 0.01 = 90, or 190 once the bot looks at it, at a factor (30 − *t*)/(*t* + 5) for a route time *t* to the opponent. The launcher is still a candidate, through its own marker while it respawns, at 50 + 90 = 140, but with a wait just under 30 seconds its score is below 1. Rockets are worth 50 + 20 = 70, the yellow armor still 300 and the red 400. The bot turns to the opponent only where no armor or powerup outscores it, which is the example's assumption E6. Once the opponent is the best goal, chaining cannot put an item first while the opponent is within 5 seconds ([§4.7](#sec-4-7)). `.goalentity` becomes the opponent and `.goal_respawn_time` is the current time.

## 4.10 What choosing a goal depends on {#sec-4-10}

[Table 4.4](#table-4-4) lists every tuned constant on this path, and [Table 4.5](#table-4-5) classifies every decisive input.

###### Table 4.4 — Tuned constants of goal choice {#table-4-4}

| Where | Constant | Value | Unit | Rationale |
|---|---|---|---|---|
| `UpdateGoal` 305 | refresh period | 2 + [0, 1) | s | none recoverable |
| `EvalGoal` 226; `UpdateGoal` 337, 446–467; `EvalGoal2` 265–285 | time offset in the score | 5 | s | none recoverable; we infer it bounds the score of a near item |
| `EvalGoal2` 250; `UpdateGoal` 431 | window for a goal on the way | 5 | s | none recoverable |
| `EvalGoal` 198 | enemy's lead for repulsion | 1.25 | s | none recoverable |
| `EvalGoal` 211 | enemy firepower that keeps the bot from the dm6 door | 50 | rating | none recoverable; equals one attack bonus |
| `goal_client` 1520–1522 | scale of the enemy desire | 0.01 | per rating point | none recoverable |
| `goal_client` 1520 | extra durability when looking at the enemy | 100 | hit points | none recoverable |
| `UpdateTotalDamage` 611–613 | weight of the green armor's gain | 2 | factor | none recoverable |
| `UpdateTotalDamage` 645–647 | weight of a health box's gain | 2 | factor | none recoverable |
| `UpdateWeapons` 673–711 | rating per rocket, per rocket with the grenade launcher only, per cell, per nail, per shell; super shotgun and shotgun ceilings | 8; 6, cap 50; 1; 0.1; 0.4; 20 at 50 shells, 10 at 25 | rating per round | none recoverable; the shell ceilings meet 0.4 per shell |
| `UpdateWeapons` 677, 692, 713, 786 | attack bonus; cap | 50 per weapon (launcher with rockets, lightning gun with 10 cells); 100 | rating | none recoverable |
| `UpdateWeapons` 716–719 | rocket desire | 20 − rockets, at least 5 (from 15 rockets) | desire | floor meets the line; figures none |
| `UpdateWeapons` 721–724 | cell desire | (50 − cells) × 0.2, at least 2.5 (from 37.5 cells) | desire | floor meets the line; figures none |
| `UpdateWeapons` 726–729 | launcher desire | 100 − rating, at least the rocket desire | desire | none recoverable |
| `UpdateWeapons` 740–746 | grenade launcher desire | 50 − rating, 0 from 50 | desire | none recoverable |
| `UpdateWeapons` 755–764 | small ammunition, only below rating 20 | nails 2.5 − 0.0125 × nails; shells 2.5 − 0.05 × shells, 0 from 50 | desire | nails reach 0 at the 200-nail limit; figures none |
| `UpdateWeapons` 766–774 | super shotgun and nailgun desire | 20 − rating, 0 from 20 | desire | none recoverable |
| `FrameAI` 1814 | delayed update after firing | 0.2 per think | probability | none recoverable |
| item desire functions ([Table 4.3](#table-4-3)) | weight on the enemy's desire | 1, 0.5 or 0 by item | factor | none recoverable |
| `goal_armor2` 394–398, `goal_armorInv` 433–436 | denial without own gain | health ≥ 50; yellow armor only if own `.total_armor` ≤ 100 | hit points | none recoverable |
| `goal_artifact_invisibility` 1389, `goal_artifact_super_damage` 1450 | powerup desire | 200 + own `.total_damage` | hit points | none recoverable |
| `item_artifact_invulnerability` 1331, `item_artifact_envirosuit` 1372 | pentagram and biosuit desire | 0 (`goal_NULL`) | desire | none recoverable |
| `DropBackpack` 1782–1789 | which ammunition backpack is a goal | cells above 5 × rockets; any rockets; nails from 50 | rounds | none recoverable |
| `LocateDynamicItem` 1536 | relocation of a moving backpack | 1 | s | none recoverable |

*Two more tuned constants act only under server options: `goal_client6`'s 300 (`deathmatch` 4–6) and `goal_health_backpack`'s 20 (`deathmatch 4`); `check_marker`'s 0.25 and 2.5 s act only through the teamplay test.*

###### Table 4.5 — Decisive inputs of goal choice {#table-4-5}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `UpdateGoal` | candidates: goal numbers 1–18 and which items share one | map data | dm6: 16 numbers on 20 markers | the map file's `G` calls |
| `EvalGoal` | dm6 door: zone 1, `Z1_task & DM6_DOOR`, `dm6_door` shut | map data | | |
| `UpdateGoal`, `EvalGoal`, `EvalGoal2`, `goal_client`, desires, `UpdateWeapons`, `UpdateTotalDamage`, `FrameAI`, `DropBackpack`, `LocateDynamicItem` | the 24 rows of [Table 4.4](#table-4-4) | tuned constant | | |
| `UpdateTotalDamage` | damage absorbed, min(health/(1 − armortype), health + armorvalue) | derived constant | | id's armor rule in `T_Damage` |
| `UpdateTotalDamage` | armor gains and cut-offs | derived constant | 0.2, 0.4, 0.7; 200, 150, 100; 160, 90, 30 | the armor items and `armor_touch` |
| `UpdateTotalDamage` | health gains | derived constant | +100 to 250 below 150; +25 to 100 below 75 | id's megahealth and health box (the 15-point box is priced as 25) |
| `goal_shells`, `goal_spikes`, `goal_rockets`, `goal_cells` | carrying limits | derived constant | 100, 200, 100, 100 | `ammo_touch` |
| `UpdateWeapons` | quad multiplies the rating | derived constant | 4 | id's quad damage |
| `EvalGoal` | horizon and numerator | skill setting | `.lookahead_time` 5–30 s | Table 1.6 |
| `EvalGoal` | respawn error | skill setting | `.prediction_error` 1–0 | Table 1.6 |
| `UpdateGoal` | goal numbers 19–24 by item kind | general logic | six kinds | same on every map |
| `UpdateGoal` | dropped backpacks with a waypoint | general logic | | |
| `UpdateGoal` | the enemy as candidate; `virtual_enemy` is the enemy or `dropper` | general logic | | over Chapter 3's `.enemy` |
| `EvalGoal` | desire above 0 | general logic | | |
| `EvalGoal`, `UpdateGoal` | route time from the bot's waypoint | general logic over map data | s | Chapter 2's tables |
| `EvalGoal` | wait for the respawn | general logic | id's 20, 30, 15, 60, 300 s | id's respawn rules |
| `EvalGoal` | desire × (*L* − *t*)/(*t* + 5) | general logic | | |
| `EvalGoal2`, `UpdateGoal` | both orders of a pair | general logic | | |
| `UpdateGoal` | "don't pick twice" for items, not for the enemy | general logic | | |
| `goal_client` | invisible or invulnerable enemy | general logic | 0 | comment "can't see so how chase?" |
| `goal_client` | durability × firepower against the enemy's | general logic | | |
| `UpdateGoal` | repulsion only from a stronger enemy hunting the bot | general logic | | |
| `UpdateWeapons` | a held weapon gives its ammunition the weapon's desire | general logic | | |
| refresh events | `.goal_refresh_time = 0` | general logic | | [§4.8](#sec-4-8) |
| `UpdateGoal` | hand-on: `.goalentity`, `.goal_respawn_time` | general logic | | read by Chapters 3 and 5 |
| `ClientConnect_apply` | `goal_client` or `goal_client6` | server option | `deathmatch` ≤ 3 or not | |
| weapon spawn functions | form *1* or *2* of a weapon's desire | server option | `deathmatch` 1 or not | |
| `EvalGoal` | teammate waiting at a respawning item | server option | `teamplay` | |
| `UpdateWeapons` | rating 100, or 800 with quad, and no desires | server option | `deathmatch 4` | |
| `DropBackpack` | backpack priced by `goal_health_backpack` | server option | `deathmatch 4` | |
| item touch functions | respawn time | server option | none in `deathmatch 2`; ammunition 15 s in 3 and 5 | |

*At default settings the table has 2 rows of map data, 24 tuned constants, 5 derived constants, 2 skill settings and 15 of general logic, and 6 server-option rows.*

Most of what a Frogbot wants is a table typed in by hand: 24 tuned constants, against 2 skill settings and 2 inputs from the map. But the table is not the whole of it. Armor and health are priced by exact arithmetic over id's damage rule, the combination of desire and distance is one general formula, and which items exist to be wanted at all is map data, because the map file gives most goals their numbers.

## 4.11 Code named once {#sec-4-11}

`goal_rune`, Field's desire for a rune in the rune game built on Zoid's CTF runes, is outside this book. So are the lines of `UpdateTotalDamage` and `UpdateWeapons` that double durability or rating for a rune. `MatchStartItem` holds every item until a match starts in match mode. The `HURT_SELF` flag that `armor_touch` sets belongs to Chapter 6.

## 4.12 In 0.13 {#sec-4-12}

In 0.13, Field's later test version, `UpdateGoal`, `EvalGoal` and `EvalGoal2` move to `botgoals.qc` (77%, 64% and 90% of their text kept), `UpdateWeapons` to `botweap.qc` (99%) and `UpdateTotalDamage` to `botstat.qc` unchanged; the desire functions and `goal_client` are identical. The largest change is that the enemy is no longer a goal: the blocks that score and chain the enemy are commented out, and `goal_client`'s result is used only to decide whether to run away. When the bot is the weaker and its enemy is hunting it, a new test under `#define _runaway_` drops any goal whose squared route time from the enemy is not more than the squared time from the enemy to the bot plus the squared time from the bot to the goal; it replaces the 1.25-second rule, which is commented out with the teammate test and the dm6 door test. `UpdateGoal` also writes a team bit, `.teamflag`, on the chosen goal, which we found read only by a debug print. Today's bots descend from 0.13 ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)), so they fetch items by this table but do not hunt by desire.

## What this means in practice {#practical-meaning}

You can now predict what a Frogbot will fetch. Price each candidate from Table 4.3 with both players' inventories, multiply by (30 − *t*)/(*t* + 5) for its route time *t*, counting the wait for an item that is not there, and take the highest. A fresh bot wants armor and powerups more than the rocket launcher, and the launcher leads the weapons only because the bot counts its enemy's want for it in full. It hunts its enemy only when it is the stronger, and passes up items that a stronger enemy hunting it would reach first. If a goal within 5 seconds can be fetched first at little cost to the best one, it fetches it first, unless the best one is an enemy that close.

The partition is plain. Health and armor are arithmetic over id's rules. Weapons, ammunition, powerups and the enemy are a table of about two dozen hand-tuned numbers that no comment explains, combined by one general formula, with skill setting only the horizon and the respawn guesswork. Which items can be wanted at all is map data.

If you write QuakeC, the item priorities live in `UpdateWeapons` and `UpdateTotalDamage` in `botai.qc` and in the `goal_*` functions in `items.qc` and `client.qc`, not where the file names suggest. A new item needs four things: a desire function assigned to `.desire` in its spawn function; a goal number, either a built-in one in the spawn code or a `G` call in each map file, within the 24 that `UpdateGoal` reads; a touch function that calls `check_marker`, sets `.goal_respawn_time`, calls `AssignVirtualGoal` and `UpdateGoalEntity`; and, if its value depends on inventory, a `.desire_*` field kept by `UpdateWeapons` or `UpdateTotalDamage`. A port that keeps the table keeps its blind spots too: the pentagram is never fetched, and the bot hunts the enemy it already has, never another.
