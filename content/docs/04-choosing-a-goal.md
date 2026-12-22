---
title: "Chapter 4: Choosing what to go for"
weight: 40
---

*How does the bot decide which item or player to go for next?*

It looks for the best bargain. Every two to three seconds, or sooner if its goal is taken, the bot works out how much it wants each thing it could go for and weighs that desire against the time to get there. A pickup within five seconds can come first if the two trips together are the better bargain.

Its desire for health and armor follows mostly from the game's own rules: how much more damage could the bot survive? Its desire for weapons, ammunition and the enemy comes from hand-picked numbers that the code almost never explains. For weapons and the better armor, the desire also counts what the enemy would gain, so the bot takes some things partly to deny them.

The choice is limited to its current enemy, dropped backpacks and items that have been given a goal number, usually in the waypoint file. A higher skill lets the bot consider goals farther away and predict better when a missing item will return. At the default settings the quad damage and the other main powerups are removed from the map, so they are never wanted.

## 4.1 The whole algorithm {#sec-4-1}

A bot has one goal at a time: one item, one backpack or one player. The function `UpdateGoal` chooses it in six steps.

1. **List the candidates.** They are the bot's current enemy, one item for each of 24 goal numbers, normally the nearest, and every dropped backpack that has a waypoint ([§4.3](#sec-4-3)).
2. **Find the desire for each.** *Desire* is how much the bot wants a thing before travel time counts. For some items it includes what the enemy would gain ([§4.4](#sec-4-4)). Other pages of this book informally call it a *price*.
3. **Test it.** A candidate with no desire above 0 is dropped. Three more tests can lower the desire for an item or drop it, for example because a stronger enemy would get there first ([§4.6](#sec-4-6)).
4. **Score it.** The *score* is the desire adjusted for *travel time*. A candidate too far away gets none. The highest score makes the best goal ([§4.5](#sec-4-5)).
5. **Chain.** Pair the best goal with each other candidate within five seconds, in both orders. If the best pair starts with the nearby candidate, go there first ([§4.7](#sec-4-7)).
6. **Commit.** Store the goal and keep it for 2 to 3 seconds, unless an event asks for a new choice sooner ([§4.8](#sec-4-8)).

If no candidate scores, the bot has no goal. Keep two terms apart: a *goal number* names a group of items, and a *goal* is the one entity the bot has chosen.

### The score: desire against travel time {#the-score}

Desire alone would send the bot across the map for the best armor. Travel time alone would have it collect whatever lies nearest. The score joins the two:

$$
S = D \cdot \frac{L - t}{t + 5}
$$

*D* is the desire. *t* is the travel time in seconds: the route time from the bot's waypoint to the candidate's ([§2.7](02-the-waypoint-graph.md#sec-2-7)), or the wait until the item is back if that is longer. *L* is how far ahead the bot looks, 30 seconds at skill 100. The formula holds for *t* below *L*, and a candidate at or beyond *L* is skipped.

Take a rocket launcher with a desire of 180, ten seconds away, and a yellow armor with a desire of 300, twenty seconds away. At *L* = 30 the launcher scores 180 × 20/15 = 240 and the armor 300 × 10/25 = 120. The bot goes for the launcher, although it wants the armor more.

The factor (*L* − *t*)/(*t* + 5) is 6 for an item beside the bot at *L* = 30, 2.5 at 5 seconds, 4/3 at 10 seconds and 0.4 at 20. An item 10 seconds away must therefore be wanted 4.5 times as much as one at hand. We infer that the 5 seconds in the denominator stops the score of a very near item from growing without bound.

[Figure 4.1](#f27-score-factor) plots the factor at three skills. Notice how much of the weight sits in the first few seconds: at skill 100 an item at hand counts 2.4 times as much as one 5 seconds away.

###### Figure 4.1 — The score factor (*L* − *t*)/(*t* + 5) at three skills {#f27-score-factor}

![Plot of the factor against the travel time t from 0 to 30 seconds. At skill 100, L = 30 s, the curve starts at 6 and falls to 2.5 at 5 seconds, 1.33 at 10, 0.4 at 20 and 0 at 30. At skill 50, L = 17.5 s, it starts at 3.5 and reaches 0 at 17.5 seconds. At skill 0, L = 5 s, it starts at 1 and reaches 0 at 5 seconds.](/figures/f27_score_factor.svg)

*Plot of the exact formula of `botai.qc` 226 with L = 5 + 0.25 × skill (`SetAttribs`, `botimp.qc` 64). A candidate at or beyond L is not scored. The dots are the values given in the text.*

### Where the choice runs

The choice runs inside a bot's think, in the block `FrameAI` → SetGoalentity. It comes right after `FrameAI` → SetEnemy ([§3.4](03-noticing-an-enemy.md#sec-3-4)) and before `FrameAI` → SetPath, which [Chapter 5](05-following-a-route.md) explains. The block asks one question: is a new choice due?

*From `botai.qc`, `FrameAI()` (Field's code), the SetGoalentity block.*

```c
//
// SetGoalentity
//

    if (time >= self.goal_refresh_time)
        UpdateGoal();
```

`UpdateGoal` sets the next refresh 2 seconds plus a random fraction of a second ahead (`botai.qc` 305), so a bot that nothing disturbs reconsiders its goal every 2 to 3 seconds, about every twelfth think. Several events set `.goal_refresh_time` to 0 so that the next think, at most about 0.2 seconds later, chooses again ([§4.8](#sec-4-8)).

[Figure 4.2](#f21-goal-flow) draws the whole path as one flow. In it, as in every code figure of the book, a teal rounded box is Field's code, an orange square box data and a dashed orange arrow a value written or read; the [diagram key](00-diagram-key.md) has them all. Notice the split in time: what each player would gain from each kind of item is kept up to date at events, and the choice every 2 to 3 seconds only reads it.

###### Figure 4.2 — How a bot chooses its goal {#f21-goal-flow}

![Flow in four rows. UpdateTotalDamage and UpdateWeapons, run at a pickup, a hit or a shot, write every player's .desire_* fields, .total_damage and .firepower. The desire functions goal_* and goal_client, one call per candidate, read them for the bot and its enemy and give a desire, the bot's own plus the enemy's. EvalGoal scores that desire as desire times (L − t) / (t + 5) and keeps the best goal. EvalGoal2 asks whether a goal within 5 seconds should come first and writes .goalentity. The last three rows run inside UpdateGoal every 2 to 3 seconds.](/figures/f21_goal_flow.svg)

*Code figure, an abstraction of `botai.qc` 172–540, 565–657 and 665–804, the `goal_*` functions in `items.qc` and `goal_client` in `client.qc`; every function drawn is Field's code. Each result is read by the group below it. Left out: how the candidates are listed ([Figure 4.3](#f22-update-goal)) and the tests that rule a candidate out ([Figure 4.8](#f28-eval-goal-tests)).*

### Where the functions are {#table-4-1}

The functions that compute a desire are Field's, but most of them sit in id's files. The 25 `goal_*` functions for items (26 with the rune's), the `lose_artifact_*` timers and the backpack helpers are in `items.qc`. `goal_client` and `goal_client6`, the desire to chase a player, are in `client.qc`. None has a counterpart in id's QuakeC.

File names are therefore a poor guide here: the goal logic is split between `botai.qc` and two files that keep id's names. [Table C.35](appendix-c-function-index.md#table-c-35) lists the functions of the think pass with their callers, and the tables after it do the same for those that make a candidate or run at a pickup, a hit or a death. The rest of [Appendix C](appendix-c-function-index.md) goes the other way, from a file to the place that explains each of its functions.

## 4.2 What the choice reads {#sec-4-2}

As in [Chapter 3](03-noticing-an-enemy.md), the think copies the bot's fields into globals with a trailing underscore at its top, and the functions pass arguments and results in globals. [Table 4.1](#table-4-2) lists the fields this chapter uses and [Table 4.2](#table-4-3) the globals.

###### Table 4.1 — Fields that the choice reads and writes {#table-4-2}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.desire` | function field of an item or a player | the function that computes the desire for it | item spawn functions, `DropBackpack`, `ClientConnect_apply`; `dropper` gets `goal_NULL` (`botimp.qc` 127) | `EvalGoal`; `UpdateGoal` for the enemy |
| `.desire_health0` … `.desire_armorInv`, `.desire_shells` … `.desire_lightning` | float fields of every player | what each kind of item is worth to that player now | `UpdateTotalDamage`, `UpdateWeapons` | the `goal_*` functions |
| `.total_damage` | float field of every player, hit points | damage the player can take before dying | `UpdateTotalDamage` | `goal_client`, `goal_client6`, the quad's and ring's desire; `RocketSafe` ([Chapter 6](06-looking-and-firing.md)) |
| `.total_armor` | float field of a player or an armor item | `armortype` × `armorvalue` | `UpdateTotalDamage`; armor spawn functions | `UpdateTotalDamage`, `goal_armor2`, `armor_touch` |
| `.firepower` | float field of every player | a 0–100 rating of the player's weapons and ammunition, ×4 under quad damage; 100, or 800 with quad, in `deathmatch 4` | `UpdateWeapons` | `goal_client`, `EvalGoal`; `T_Damage` ([Chapter 3](03-noticing-an-enemy.md)); `FrameAI` → SetArrows ([Chapter 5](05-following-a-route.md)) |
| `.goal_respawn_time` | float field, time, of an item or a bot | when the item reappears; for a bot, when its goal will be there | item touch functions and `item_megahealth_rot`; `DropBackpack`; `UpdateGoal` 536 | `EvalGoal`; the bot's by `frogbot_marker_touch` ([Chapter 5](05-following-a-route.md)) |
| `.saved_goal_desire`, `.saved_goal_time`, `.saved_respawn_time` | float fields of a candidate | the desire, travel time and wait that `EvalGoal` found | `EvalGoal`, `UpdateGoal` | `EvalGoal2`, `UpdateGoal` |
| `.goalentity` | entity field of a bot | the chosen goal: an item, a backpack, a player or `world` | `UpdateGoal` 535, 539; cleared by `FrameAI` 2197, 2206 after a spawn | `FrameAI` → SetEnemy and `T_Damage` ([Chapter 3](03-noticing-an-enemy.md)), `frogbot_marker_touch` ([Chapter 5](05-following-a-route.md)), `UpdateGoalEntity`, `ResetItems`, item touch functions |
| `.goal_refresh_time` | float field of a bot, time | when to choose again | `UpdateGoal` 305; set 0 by the events in [§4.8](#sec-4-8) | `FrameAI` → SetGoalentity |
| `.Gk_`, `.virtual_goal` | entity fields of a marker | nearest member of goal *k*; a stand-in while it respawns | [Chapter 2](02-the-waypoint-graph.md)'s code ([§2.8](02-the-waypoint-graph.md#sec-2-8)) | `UpdateGoal` |
| `.touchPlayer`, `.touchPlayerTime` | entity and float field of an item | a player who touched it, sampled, and until when it counts | `check_marker` (`marker.qc` 46–50) | `EvalGoal` |

###### Table 4.2 — Globals that carry values between these functions {#table-4-3}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `goal_desire`, `enemy_desire` | float globals | the result of an item's or a player's `.desire` | the desire functions | `EvalGoal`; `UpdateGoal` |
| `virtual_enemy` | entity global | whose gain is added to the bot's own: the enemy, or `dropper` | `UpdateGoal` 319, 354 | the `goal_*` functions, `goal_client`, `goal_client6` |
| `lookahead_time_`, `prediction_error_` | float globals | the bot's horizon *L* and its respawn error, from skill | `FrameAI` 1841; `UpdateGoal` 307 | `EvalGoal`, `EvalGoal2` and `UpdateGoal` for the first; `EvalGoal` for the second |
| `enemy_repel` | float global | the enemy's (negative) desire to be chased | `UpdateGoal` 350 | `EvalGoal` |

## 4.3 The candidates {#sec-4-3}

`UpdateGoal` does not look at every item on the map. It looks at three kinds of candidate, the enemy first.

**The enemy.** If the bot's enemy has a waypoint, `UpdateGoal` finds the desire for it first (317–352), through the enemy's own `.desire`. `ClientConnect_apply` set that to `goal_client` when `deathmatch` is 3 or less and to `goal_client6` otherwise. No other player is a candidate, so a bot never chases a player who is not its enemy.

**Goal numbers.** For each *k* from 1 to 24 it evaluates `touch_marker_.Gk_.virtual_goal`. That is the member of goal *k* that [Chapter 2](02-the-waypoint-graph.md)'s tables name as nearest in route time to the bot's waypoint, or its stand-in while that member respawns ([§2.8](02-the-waypoint-graph.md#sec-2-8)). Items that share a goal number therefore compete only by distance: of several shell boxes numbered alike, only the nearest is considered. The code does this in 24 written-out pairs of lines, 356–403, and again for chaining at 478–525.

**Dropped backpacks.** It then walks every entity whose classname is `dynamic_item` and has a waypoint (405–411).

### Whose gain counts as the enemy's

The block that handles the enemy also sets `virtual_enemy`, whose gain the item desires add ([§4.4](#sec-4-4)). It is the enemy if it has a waypoint, else `dropper`. `dropper` is a helper entity that `InitParameters` gives a player's starting inventory by calling `NewItems` on it (`botimp.qc` 124–131). So with no enemy the bot counts the gain of a freshly spawned player who does not exist.

[Figure 4.3](#f22-update-goal) draws `UpdateGoal` from start to end. Notice that the enemy comes before any item, so that `virtual_enemy` is set when the item desires read it, and that the chaining pass runs only once some goal has scored.

###### Figure 4.3 — `UpdateGoal`: the candidates and the two passes over them {#f22-update-goal}

![Flow chart of UpdateGoal. It sets the next refresh 2 seconds plus a random fraction ahead. If the enemy has a waypoint, the desire for the enemy is found first and the enemy becomes virtual_enemy: a desire above 0 is scored with no wait, and otherwise, if the enemy is hunting the bot, it becomes the repulsion. Without such an enemy, virtual_enemy is dropper. EvalGoal then scores the stand-in of each goal number 1 to 24 and each dropped backpack with a waypoint. If no goal scored, .goalentity becomes world. Otherwise the chaining pass sets the best goal's saved desire to 0, tests the enemy inline and calls EvalGoal2 on every candidate again, and writes .goalentity and .goal_respawn_time.](/figures/f22_update_goal.svg)

*Code figure, an abstraction of `botai.qc` 303–540. Each of the two passes over the goal numbers is 24 written-out pairs of lines in the code. The enemy's inline chaining test is drawn as part of the chaining box; [§4.7](#sec-4-7) explains it. `UpdateGoal` is Field's code.*

### Where goal numbers come from

Goal numbers 1 to 18 come from the waypoint file (`G1(m51)` and so on). dm6's file gives 16 numbers to 20 entity markers, so four numbers have two members.

Numbers 19 to 24 are given out by the spawn code of six item kinds: `item_cells` 19, `weapon_supernailgun` 20, `weapon_supershotgun` 21, `weapon_nailgun` 22, `item_spikes` 23 and `item_shells` 24 (`items.qc` 1062, 700, 624, 662, 982, 942; `item_weapon` 1108, 1130) ([§B.5](appendix-b-waypoint-format.md#sec-b-5)).

### Which backpacks become goals

`DropBackpack`, which id's death code calls, makes the backpack a `dynamic_item` in every deathmatch mode except 4, if it is worth anything to the code (`items.qc` 1746–1790).

- A backpack holding a weapon other than the axe or shotgun takes that weapon's desire function, in its form for `deathmatch 1`.
- Otherwise it counts as cells if it holds more than five times as many cells as rockets, as rockets if it holds any, and as nails if it holds at least 50.
- Any other backpack is not a goal.

Its `.goal_respawn_time` is the moment of the drop, so it is available at once. id's two-minute removal stays.

A backpack needs a waypoint before the bot can plan a route to it. `InitDynamicItem` gives it the one that `LocateMarker` finds from the dying player's position, or none if that waypoint is marked unreachable. `LocateDynamicItem` looks again every second while the backpack is still moving and once more when it comes to rest. A backpack that then has no waypoint loses its classname, which takes it off the list.

### Where the candidate functions are {#table-4-4}

[Table C.36](appendix-c-function-index.md#table-c-36) lists the functions that make an item or a player a candidate. The item spawn functions (`item_health`, `item_armor1`, `weapon_rocketlauncher`, `item_shells` and the rest) run at map load, `ClientConnect_apply` when a player joins, and `DropBackpack` at a death.

[Table 4.3](#table-4-5) classifies what decides the list of candidates. Here and in the tables that follow, each tuned constant has its value and unit, and a rationale where there is one to give.

###### Table 4.3 — Inputs of the candidates {#table-4-5}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `UpdateGoal` | goal numbers 1–18 and which items share one | map data | dm6: 16 numbers on 20 markers | the waypoint file's `G` calls |
| `UpdateGoal` | goal numbers 19–24 by item kind | general logic | six kinds | same on every map |
| `UpdateGoal` | dropped backpacks with a waypoint | general logic | | |
| `UpdateGoal` | the enemy as candidate; `virtual_enemy` is the enemy or `dropper` | general logic | | over [Chapter 3](03-noticing-an-enemy.md)'s `.enemy` |
| `DropBackpack` 1782–1789 | which ammunition backpack is a goal | tuned constant | cells above 5 × rockets; any rockets; nails from 50 rounds | |
| `LocateDynamicItem` 1536 | relocation of a moving backpack | tuned constant | 1 s | |
| `DropBackpack` | backpack's desire from `goal_health_backpack` | server option | `deathmatch 4`: 20, or 0 while invulnerable | a backpack gives 10 health there |

### Items that are never considered {#never-considered}

An item that its waypoint file does not number, and whose kind has no built-in number, is never a goal. The rocket launcher and every other item without a built-in number depend on the waypoint file.

A member that will never return still counts as the nearest. An item that a server setting removed at load ([§2.3](02-the-waypoint-graph.md#sec-2-3)) keeps its number. From the waypoints where it is the nearest member, `UpdateGoal` considers only its stand-in: a linked member of the same number that is present, or else nothing. The number's other members are not considered from there.

### Backpacks in `deathmatch 4`

In `deathmatch 4` every backpack is a goal, with `goal_health_backpack` as its desire function: 20, or 0 for a player with the pentagram, because there a backpack gives 10 health.

### A spawn that leaves no waypoint {#spawn-without-waypoint}

Neither `BestEnemy` nor `UpdateGoal` tests the bot's own waypoint. That matters after the rare spawn that leaves `.touch_marker` as the world entity for five seconds ([§1.5](01-one-server-frame.md#sec-1-5)). The two functions run in the same think, `BestEnemy` first.

In `BestEnemy` ([§3.3](03-noticing-an-enemy.md#sec-3-3)), the first term reads the world's empty fields as 0 for every candidate. A blocked trace then makes the second term call the world's `.zone_marker`, which holds no function. id's NetQuake interpreter ends the game on such a call with a "NULL function" program error (`pr_exec.c` 621–622).

If `BestEnemy` gets through, `UpdateGoal` meets the same fault. Every `touch_marker_.Gk_.virtual_goal` reads the world entity, whose `.desire` holds no function, and calling it is the same error. Unless a marker touch has given the bot a waypoint first, its first `UpdateGoal`, at the next think, stops the game. This is a code reading, not a run.

## 4.4 Desire: what a thing is worth now {#sec-4-4}

How much does the bot want an item, leaving distance aside? In general the answer is a sum:

```text
desire = what I would gain + weight × what my enemy would gain
```

The weight is 1, 0.5 or 0, depending on the item. The gains are worked out in advance. Every player, bot or human, carries a set of `.desire_*` fields, one for each kind of item, and [§4.8](#sec-4-8) explains when they are updated.

`EvalGoal` starts with `goal_entity.desire()`. QuakeC calls a function stored in a field without changing `self`, so inside the desire function `self` is the bot, and `virtual_enemy` is the enemy. The result goes in the global `goal_desire`.

Most item desire functions read at most two things: the bot's own `.desire_*` field for that kind of item, and the same field of `virtual_enemy`. The exceptions, detailed in [Table 4.5](#table-4-6) and [Table 4.9](#table-4-8), are these.

- The yellow and red armor also test the bot's weapons, rockets, health and quad, and the yellow its armor.
- The ammunition functions test how much the bot carries.
- The second form of each weapon tests whether the bot already holds it.
- The two powerups read the bot's `.total_damage`.
- The `deathmatch 4` backpack tests whether the bot is invulnerable.

### Health and armor follow id's damage rule {#health-and-armor}

The unit here is a hit point. `UpdateTotalDamage` runs whenever a player's health or armor changes, and asks how much damage the player can take now and how much it could take with each item.

A player can die in two ways, and the smaller total counts. id's `T_Damage` lets armor absorb the fraction `armortype` of each hit until `armorvalue` runs out (`combat.qc` 99–106). If health runs out first, the player has taken `health / (1 - armortype)`. If armor runs out first, the player has taken `health + armorvalue`.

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

So `.total_damage` is the damage the player can take, apart from the rounding of id's `ceil`. Each armor's gain is the increase in that number the armor would give. The code repeats the same two-term minimum with the item's own values, and sets the gain to zero when the player's `.total_armor` already reaches the item's, which is the test `armor_touch` uses to refuse a pickup. Health works in the same way with id's pickup rules. [Table 4.4](#table-4-gains) sets out the arithmetic for a fresh player with 100 health and no armor.

###### Table 4.4 — What a fresh player gains from health and armor {#table-4-gains}

| Item | What the code assumes it gives | No gain once | Damage the player could take | Gain |
|---|---|---|---:|---:|
| red armor | 1 − `armortype` = 0.2, `armorvalue` 200 | own `.total_armor` 160 | 300 | 200 |
| yellow armor | 0.4, 150 | own `.total_armor` 90 | 250 | 150 |
| green armor | 0.7, 100 | own `.total_armor` 30 | 142.9 | 42.9, doubled to 85.7 |
| megahealth | 100 health, up to 250 | health 250 | 200 | 100 |
| health box | 25 health, up to 100 | health 100 | 100 | 0 |

*Hit points, exact arithmetic from `botai.qc` 565–657. Without any of them the player can take 100. The rotten health box gives only 15, but the code treats every box as 25.*

Two weights are tuned: the green armor's gain and the health box's gain are doubled (`botai.qc` 611–613, 645–647).

[Table 4.5](#table-4-6) shows how the desire functions use these gains. Only the two better armors add the enemy's.

###### Table 4.5 — The desire functions of health and armor {#table-4-6}

| Function | Item | Desire | Weight on the enemy's gain |
|---|---|---|---|
| `goal_health0` | health box (15 or 25) | own `.desire_health0` | 0 |
| `goal_health2` | megahealth | own `.desire_health2` | 0 |
| `goal_armor1` | green armor | own `.desire_armor1` | 0 |
| `goal_armor2` | yellow armor | own + enemy's `.desire_armor2`; enemy's alone under the conditions of [Figure 4.4](#f23-armor-desire) | 1 |
| `goal_armorInv` | red armor | as yellow, without the test on the bot's own armor | 1 |

So the bot's appetite for health and armor is general logic: an exact count of hit points under id's rules, in units of damage, with two tuned doublings. [Table 4.6](#table-4-7) classifies it.

###### Table 4.6 — Inputs of the health and armor desires {#table-4-7}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `UpdateTotalDamage` | damage absorbed, min(health/(1 − armortype), health + armorvalue) | derived constant | hit points | id's armor rule in `T_Damage` |
| `UpdateTotalDamage` | armor gains and cut-offs | derived constant | 0.2, 0.4, 0.7; 200, 150, 100; 160, 90, 30 | the armor items and `armor_touch` |
| `UpdateTotalDamage` | health gains | derived constant | +100 to 250 below 150; +25 to 100 below 75 | id's megahealth and health box (the 15-point box is counted as 25) |
| `UpdateTotalDamage` 611–613 | weight of the green armor's gain | tuned constant | factor 2 | |
| `UpdateTotalDamage` 645–647 | weight of a health box's gain | tuned constant | factor 2 | |
| `goal_armor2` 394–398, `goal_armorInv` 433–436 | denial without own gain | tuned constant | health ≥ 50 hit points; yellow armor only if own `.total_armor` ≤ 100 | |

### Taking an armor only to deny it {#denying-armor}

Usually the bot gains something from the yellow armor, and the desire is its own gain plus the enemy's. The armor is then worth fetching for what it would give the enemy too. The function also covers a bot that gains nothing:

```text
if I gain from the armor:          desire = my gain + my enemy's gain
else if I am armed and healthy:    desire = my enemy's gain alone
else:                              desire = 0
```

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

"Armed and healthy" means five things here. The bot holds the rocket launcher, has rockets, has at least 50 health, has no quad damage running, and its own armor is 100 or less on the `.total_armor` scale. We infer that a well-armed bot denies an armor it cannot use.

[Figure 4.4](#f23-armor-desire) draws the function. Notice that denial is reached only by a bot that gains nothing itself, and only when all five tests pass.

###### Figure 4.4 — `goal_armor2`: the yellow armor's desire {#f23-armor-desire}

![Flow chart. If the bot's own .desire_armor2 is above 0, goal_desire is the bot's own plus the enemy's .desire_armor2. Otherwise five tests follow: own .total_armor at most 100, holds the rocket launcher, has rockets, health at least 50, no quad damage running. If all pass, goal_desire is the enemy's .desire_armor2 alone; if any fails, it is 0.](/figures/f23_armor_desire.svg)

*Code figure, an abstraction of `items.qc` 388–405. `.desire_armor2` is never negative (`botai.qc` 590, 601–602), so "above 0" is the code's `if (self.desire_armor2)`. The red armor's `goal_armorInv` (427–443) is the same without the test on the bot's own armor. Both are Field's code.*

The touch function closes the loop. A bot that arrives at such an armor cannot take it, because its own is as good. `armor_touch` then sets the bot's `HURT_SELF` flag if the armor is its goal and it is neither looking at a player nor firing nor has a rocket in flight (`items.qc` 317–329). The firing code of [Chapter 6](06-looking-and-firing.md) reads that flag ([§6.7](06-looking-and-firing.md#sec-6-7)).

### Weapons and ammunition are a tuned table {#weapons-and-ammunition}

`UpdateWeapons` works from one idea: the better armed a player is, the less it needs another weapon. It rates the player's arsenal from 0 to 100, and most weapon desires are a fixed number minus that rating.

It makes the rating twice, and the two results must be kept apart.

- The **base rating** adds up what the weapons and their ammunition are worth. The desires are computed from it.
- The **stored rating** is the base rating plus an *attack bonus* for a strong weapon that is loaded. It goes into `.firepower`, which other functions compare between players.

Both pass through the same global, `firepower_`, so the code has to be read in order.

[Table 4.7](#table-4-rating) gives every contribution. The base rating is the sum of the rows that match what the player holds, capped at 100.

###### Table 4.7 — What each weapon adds to the rating {#table-4-rating}

| Weapon held | Ammunition | Base rating | Most it can add | Attack bonus, added later |
|---|---|---:|---|---|
| rocket launcher | rockets | 8 each | only the total cap | 50 with any rocket |
| grenade launcher, without the rocket launcher | rockets | 6 each | 50 | none |
| lightning gun | cells | 1 each | only the total cap | 50 with at least 10 cells |
| nailgun, super nailgun or both | nails | 0.1 each | only the total cap | none |
| super shotgun | shells | 0.4 each | 20, from 50 shells | none |
| no super shotgun | shells | 0.4 each | 10, from 25 shells | none |
| all together | | the sum | 100 | cap of 100 again after the bonus |

*Exact values from `botai.qc` 671–714 and 785–787.*

### The two ratings in order {#two-ratings}

[Table 4.8](#table-4-firepower) follows one bot through the function. It has just taken a rocket launcher with 5 rockets and still has its first 25 shells. Notice where the desires are set: after the base rating, before the bonus.

###### Table 4.8 — From base rating to `.firepower` {#table-4-firepower}

| Step | What `UpdateWeapons` does | Lines | The example bot |
|---:|---|---|---|
| 1 | adds up the base rating | 673–711 | 5 × 8 + 25 × 0.4 = 50 |
| 2 | caps it at 100 | 713–714 | 50 |
| 3 | sets every weapon and ammunition desire from it | 716–783 | launcher 100 − 50 = 50 |
| 4 | adds the attack bonus | 785 | 50 + 50 = 100 |
| 5 | caps at 100 again | 786–787 | 100 |
| 6 | multiplies by 4 while quad damage runs | 789–790 | no quad, still 100 |
| 7 | stores the result in `.firepower` | 793 | 100 |

*The bonus itself is decided during step 1 (677, 692). The function's rune line (791–792) is left out here.*

The same bot at the same moment is thus a 50 for deciding what it still wants and a 100 for deciding whom it can beat. `goal_client` and [Chapter 3](03-noticing-an-enemy.md)'s `T_Damage` block compare the 100. No weapon desire ever sees the bonus.

### How the rating becomes desires {#rating-to-desires}

The launcher is wanted by 100 minus the base rating, so a player with only the shotgun and 25 shells (rating 10) wants it at 90. Rockets are wanted at 20 minus the rockets carried, never below 5. Cells follow the same pattern with 50 and a factor 0.2.

Two links join these numbers. The launcher is never wanted less than its rockets. And once the player has the launcher, rockets and the grenade launcher take the launcher's desire.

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

[Figure 4.5](#f24-weapon-desires) shows how these four desires feed one another. Notice that the lightning gun has no formula of its own: it takes whichever of the launcher and cell desires is larger.

###### Figure 4.5 — `UpdateWeapons`: the rocket, cell, launcher and lightning gun desires {#f24-weapon-desires}

![Data flow. The rockets carried set .desire_rockets to 20 minus the rockets, at least 5. The base rating, before the attack bonus, sets .desire_rocketlauncher to 100 minus that rating, and the launcher desire is at least the rocket desire. The cells carried set .desire_cells to (50 minus the cells) times 0.2, at least 2.5. .desire_lightning is the larger of the launcher and cell desires. If the player holds the launcher, .desire_rockets and .desire_grenadelauncher both take the launcher desire.](/figures/f24_weapon_desires.svg)

*Code figure, an abstraction of `botai.qc` 716–737, the excerpt above; every box is a field or value of the player being updated, and each arrow carries a value. The smaller weapons follow in 738–783 the same way, and a held lightning gun gives cells its desire (752–753). `UpdateWeapons` is Field's code.*

The lines that follow (738–783) do the same for the smaller weapons.

- The grenade launcher is wanted at 50 minus the base rating, but at least as much as rockets.
- The super shotgun is wanted at 20 minus the base rating, but at least as much as shells.
- The nailguns take the larger of 20 minus the base rating and the desire for nails.
- Shells and nails are wanted at 2.5 at most, and only while the base rating is under 20.

As with rockets and cells, a player who holds the matching weapon wants its ammunition as much as the weapon. Shells take the super shotgun's desire, nails the nailguns', and rockets the grenade launcher's when the player has no rocket launcher (748–749, 779–783).

The thresholds have a visible logic, the only part of the table that the code explains. Every one sits where its formula meets its floor (20 − 15 = 5, (50 − 37.5) × 0.2 = 2.5, 0.4 × 25 = 10, 0.4 × 50 = 20), so these desires reach their floors without a jump. Only the shell and nail desires fall to 0 at once when the rating reaches 20.

[Table 4.9](#table-4-8) shows what the desire functions add for the enemy. The rocket launcher, the grenade launcher and rockets count its gain in full, the other weapons and cells by half, shells and nails not at all.

###### Table 4.9 — The desire functions of weapons and ammunition {#table-4-8}

| Function | Item | Desire | Weight on the enemy's gain |
|---|---|---|---|
| `goal_supershotgun1`, `goal_nailgun1`, `goal_supernailgun1`, `goal_lightning1` | weapon | own + 0.5 × enemy's | 0.5 |
| `goal_grenadelauncher1`, `goal_rocketlauncher1` | weapon | own + enemy's | 1 |
| `goal_supershotgun2` … `goal_rocketlauncher2` | weapon, when `deathmatch` is not 1 | as the form *1*, but 0 if the bot already has the weapon | as *1* |
| `goal_shells`, `goal_spikes` | ammunition | own, 0 at the carrying limit (100 shells, 200 nails) | 0 |
| `goal_rockets` | rockets | own + enemy's, 0 at 100 rockets | 1 |
| `goal_cells` | cells | own + 0.5 × enemy's, 0 at 100 cells | 0.5 |

The desires mix units. Those for armor and health count hit points. Those for weapons count points of a rating that has no unit. `goal_client` multiplies hit points by rating and divides by 100. All are added and compared as if they were one currency, and only the tuned literals make the exchange rate. [Table 4.10](#table-4-9) lists those literals.

###### Table 4.10 — Inputs of the weapon and ammunition desires {#table-4-9}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `UpdateWeapons` 673–711 | rating per rocket, per rocket with the grenade launcher only, per cell, per nail, per shell; super shotgun and shotgun ceilings | tuned constant | 8; 6, cap 50; 1; 0.1; 0.4; 20 at 50 shells, 10 at 25 (rating per round) | the shell ceilings meet 0.4 per shell |
| `UpdateWeapons` 677, 692, 713, 786 | attack bonus; cap | tuned constant | 50 per weapon (launcher with rockets, lightning gun with 10 cells); 100 (rating) | |
| `UpdateWeapons` 716–719 | rocket desire | tuned constant | 20 − rockets, at least 5 (from 15 rockets) | the floor meets the line |
| `UpdateWeapons` 721–724 | cell desire | tuned constant | (50 − cells) × 0.2, at least 2.5 (from 37.5 cells) | the floor meets the line |
| `UpdateWeapons` 726–729 | launcher desire | tuned constant | 100 − base rating, at least the rocket desire | |
| `UpdateWeapons` 740–746 | grenade launcher desire | tuned constant | 50 − base rating, 0 from 50; at least the rocket desire | |
| `UpdateWeapons` 755–764 | small ammunition, only below base rating 20 | tuned constant | nails 2.5 − 0.0125 × nails; shells 2.5 − 0.05 × shells, 0 from 50 | nails reach 0 at the 200-nail limit |
| `UpdateWeapons` 766–777 | super shotgun and nailgun desire | tuned constant | 20 − base rating, 0 from 20; at least the shell desire (super shotgun) or the nail desire (nailguns) | |
| item desire functions ([Table 4.5](#table-4-6), [Table 4.9](#table-4-8)) | weight on the enemy's gain | tuned constant | factor 1, 0.5 or 0 by item | |
| `goal_shells`, `goal_spikes`, `goal_rockets`, `goal_cells` | carrying limits | derived constant | 100, 200, 100, 100 | `ammo_touch` |
| `UpdateWeapons` | quad multiplies the rating | server option | 4 when powerups enabled | derived constant; id's quad damage; acts only while a player has quad damage |
| `UpdateWeapons` | a held weapon gives its ammunition the weapon's desire | general logic | | |
| weapon spawn functions | form *1* or *2* of a weapon's desire | server option | `deathmatch` 1 or not | weapons stay in 2 and 3 |
| `UpdateWeapons` | rating 100, or 800 with quad, and no desires | server option | `deathmatch 4` | |

### The rating in `deathmatch 4`, and with a rune

In `deathmatch 4` the function skips all of this. The rating is 100, or 800 with quad, and no weapon or ammunition desire is set (795–803).

A Strength rune doubles the rating in both branches (792, 801–802), a case of the rune game outside this book ([§4.11](#sec-4-11)).

### Powerups are not wanted at default settings {#powerups}

The quad, the ring and the pentagram stay on the map only when the server turns on its powerup option, the bit of value 1 in `samelevel`. It is off by default and in the running example.

Without it, their spawn functions mark the three for removal, and `PlaceItem` clears their model and sets `.nextthink` to −1 (`items.qc` 76–80, 1318, 1395, 1456). They can never be picked up. Each keeps any goal number the waypoint file gives it, so `AssignVirtualGoal` gives it a stand-in as it would an item that is waiting ([§2.8](02-the-waypoint-graph.md#sec-2-8)): a linked member of the same number that is present, or `dropper`, whose `goal_NULL` stops `EvalGoal` at once.

The biosuit has no such test, but it is never a goal either: its spawn function gives it `goal_NULL` (`items.qc` 1372), which returns 0.

### With the powerup option on

With the option on, the quad and the ring are worth 200 plus the bot's own durability whatever it carries, with no term for the enemy (`goal_artifact_super_damage` 1450, `goal_artifact_invisibility` 1389). The pentagram still is never a goal, because it too has `goal_NULL` (1331). [Table 4.11](#table-4-10) classifies both settings.

The `lose_artifact_*` functions end each powerup's effect. `ResetItems` calls them at death, `PlayerPostThink_apply` when the time runs out, and `ForceGib` calls `lose_artifact_invulnerability` at a match start. They matter here only because they clear the `invisible_finished`, `invincible_finished` and `super_damage_finished` times that `goal_client` and `goal_armor2` read.

###### Table 4.11 — Inputs of the powerup desires {#table-4-10}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `item_artifact_envirosuit` 1372, `item_artifact_invulnerability` 1331 | biosuit desire, and the pentagram's under the powerup option | tuned constant | 0 (`goal_NULL`) | |
| powerup spawn functions | quad, ring and pentagram on the map, and the quad's and ring's desire | server option | powerup option, value 1 of `samelevel`, off by default; then 200 + own `.total_damage` | removed at load otherwise (`items.qc` 1318, 1395, 1456) |

### The enemy {#the-enemy}

The desire to chase the enemy asks who would win. Each side's strength is its durability (`.total_damage`) times its `.firepower`, and the desire is the bot's strength minus the enemy's, times 0.01. A bot that is already looking at its enemy counts 100 extra hit points of its own. An enemy that is invisible or invulnerable is worth nothing.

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

The comment "can't see so how chase?" gives the reason for the first test. An enemy that is stronger gives a negative desire, which `UpdateGoal` turns into repulsion ([§4.6](#sec-4-6)) if that enemy is hunting the bot.

[Figure 4.6](#f25-enemy-desire) draws the function. Notice that the two powerup tests come first, so neither formula is reached while the enemy holds one.

###### Figure 4.6 — `goal_client`: the desire to chase the enemy {#f25-enemy-desire}

![Flow chart. If the enemy is invisible, or else invulnerable, enemy_desire is 0. Otherwise, if the bot is looking at its enemy, enemy_desire is the bot's .total_damage plus 100, times its .firepower, minus the enemy's .total_damage times the enemy's .firepower, all times 0.01; if it is not looking, the same without the 100.](/figures/f25_enemy_desire.svg)

*Code figure, an abstraction of `client.qc` 1513–1523. `goal_client6` (1525–1533) has the same two tests and then 300 minus the enemy's `.total_damage`. What `UpdateGoal` does with the result is in [Figure 4.3](#f22-update-goal). Both are Field's code.*

In `deathmatch` 4 to 6, where everyone starts fully armed, `goal_client6` wants an enemy by 300 minus its durability. [Table 4.12](#table-4-11) classifies the inputs of both forms.

###### Table 4.12 — Inputs of the enemy's desire {#table-4-11}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `goal_client` 1520–1522 | scale of the enemy desire | tuned constant | 0.01 per rating point | |
| `goal_client` 1520 | extra durability when looking at the enemy | tuned constant | 100 hit points | |
| `goal_client` | invisible or invulnerable enemy | server option | 0 when powerups enabled | general logic; comment "can't see so how chase?"; acts only while the enemy has a powerup |
| `goal_client` | durability × firepower against the enemy's | general logic | | |
| `ClientConnect_apply` | `goal_client` or `goal_client6` | server option | `deathmatch` ≤ 3 or not; `goal_client6`'s 300 hit points | |

## 4.5 Scoring: travel time, waiting and skill {#sec-4-5}

[§4.1](#sec-4-1) gave the formula. What remains is how `EvalGoal` finds the travel time, above all for an item that is not there yet.

```text
t    = route time from my waypoint to the item's
wait = time until the item is back, plus an error that shrinks with skill
if the wait is longer than t:  t = wait
if t is below my horizon L:    score = desire × (L − t) / (t + 5)
keep the candidate with the highest score
```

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

The route time is looked up from the bot's waypoint to the item's, as [§2.7](02-the-waypoint-graph.md#sec-2-7) explains. The wait is `.goal_respawn_time` minus now, plus an error: the route time times the bot's `.prediction_error` times a random number in [0, 1). The enemy is scored by the same formula at 335–345, with no wait.

[Figure 4.7](#f26-eval-goal-score) draws these lines as a flow. Notice that for an item that is there the wait never raises *t*: its respawn time is past, and the error term is less than *t*.

###### Figure 4.7 — `EvalGoal`: from desire to score {#f26-eval-goal-score}

![Flow chart. The route time t is looked up from the bot's waypoint to the candidate's. The wait is .goal_respawn_time minus now, plus t times the prediction error times a random number, and stays below t for an item that is there. If t is below the wait, t becomes the wait. If t is not below L, the candidate is not scored. Otherwise the score is desire times (L − t) / (t + 5), and a score above the best so far makes the candidate the best goal.](/figures/f26_eval_goal_score.svg)

*Code figure, an abstraction of `botai.qc` 187–191 and 217–233. The tests between them, which can rule the candidate out, are [Figure 4.8](#f28-eval-goal-tests). `EvalGoal` is Field's code.*

### Skill enters twice

[Table 1.7](01-one-server-frame.md#table-1-6) gives both skill settings.

The horizon *L* is `.lookahead_time`. It runs from 5 seconds at skill 0 to 30 at skill 100, so a weak bot ignores everything more than 5 seconds away and its factor is at most 1.

The error is `.prediction_error`, from 1 to 0. At skill 100 the bot knows each respawn exactly, and at skill 0 it believes an item will reappear up to one route time later than it will.

### How long an item is away

The respawn times are id's rules, which Field's touch functions keep: 20 seconds for health and armor, 30 for weapons and ammunition.

The megahealth takes longer. Its 20 seconds start only when the extra health it gave has rotted away (`item_megahealth_rot`, `items.qc` 280–287). Until then its think is not `SUB_regen`, so `AssignVirtualGoal` does not let it stand in for itself, and only a linked member of its goal number, if there is one, is considered in its place.

[Table 4.13](#table-4-12) classifies the inputs of the score.

###### Table 4.13 — Inputs of the score {#table-4-12}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `EvalGoal` 226; `UpdateGoal` 337, 446–467; `EvalGoal2` 265–285 | time offset in the score | tuned constant | 5 s | we infer it bounds the score of a near item |
| `EvalGoal` | horizon and numerator | skill setting | `.lookahead_time` 5–30 s | [Table 1.7](01-one-server-frame.md#table-1-6) |
| `EvalGoal` | respawn error | skill setting | `.prediction_error` 1–0 | [Table 1.7](01-one-server-frame.md#table-1-6) |
| `EvalGoal`, `UpdateGoal` | route time from the bot's waypoint | general logic over map data | s | [Chapter 2](02-the-waypoint-graph.md)'s tables |
| `EvalGoal` | wait for the respawn | general logic | id's 20 s (health, armor; the megahealth after its rot), 30 s (weapons, ammunition) | id's respawn rules |
| `EvalGoal` | desire × (*L* − *t*)/(*t* + 5) | general logic | | |
| item touch functions | respawn time | server option | health, armor and ammunition none in `deathmatch 2`; ammunition 15 s in 3 and 5; quad 60 s, ring 300 s under the powerup option | weapons stay in 2 and 3 |

### Respawn times under other server settings

Ammunition returns after 15 seconds in `deathmatch` 3 and 5. When the powerup option is on, the quad returns after 60 seconds and the ring after 300.

In `deathmatch 2` health, armor and ammunition do not come back, and weapons are never taken away. In `deathmatch 4` the megahealth does not come back.

## 4.6 Tests that lower or drop a desire {#sec-4-6}

In the ordinary case nothing happens here: the desire is above 0, no test fires, and the item goes on to its score. The tests exist for three situations in which an item is worth less than its desire says. In the order the code runs them:

```text
find the desire; drop the item if it is 0 or less
drop it if a teammate is waiting for it to come back
look up the route time
if a stronger enemy is hunting me and gets there at least 1.25 s sooner:
    lower the desire; drop the item if nothing is left
drop it if the shut dm6 door is in the way while I watch an armed enemy
go on to the score
```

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

[Figure 4.8](#f28-eval-goal-tests) puts the tests in the order the code runs them, from the desire call to the scoring of [Figure 4.7](#f26-eval-goal-score). Notice that the route time is looked up between the first and second tests, because the repulsion test needs it.

###### Figure 4.8 — `EvalGoal`: the tests that rule a candidate out {#f28-eval-goal-tests}

![Flow chart. EvalGoal calls the candidate's desire function; a desire of 0 or less is not scored. A respawning item that a teammate touched recently is not scored. Otherwise the route time t from the bot's waypoint is looked up. If a stronger enemy hunting the bot gets there at least 1.25 seconds sooner, its negative desire is added, and the candidate is not scored unless the desire stays above 0. A candidate behind the shut dm6 door, while the bot looks at an armed enemy, is not scored. Every other candidate goes on to the wait and the score.](/figures/f28_eval_goal_tests.svg)

*Code figure, an abstraction of `botai.qc` 174–215. The teammate test is four nested tests in the code and the door test five; each is drawn as one. "Not scored" means the candidate's saved desire is 0 or less, so the chaining pass of [§4.7](#sec-4-7) skips it too. `EvalGoal` is Field's code.*

### A stronger enemy is closer

When `goal_client` gave a desire of zero or less and the enemy's own `.enemy` is the bot, `enemy_repel` holds that desire. An item the enemy can reach at least 1.25 seconds sooner than the bot has the repulsion added to its desire, and is dropped if the result is not positive. With two equal players the repulsion is 0 and nothing changes.

### The dm6 door is shut and the enemy is armed

This test can fire only on dm6. An item in zone 1 is dropped when four more things hold:

- the route to zone 1 from the bot's waypoint passes the dm6 door (`Z1_task & DM6_DOOR`, [§2.7](02-the-waypoint-graph.md#sec-2-7));
- the door is still shut (`dm6_door.takedamage`);
- the bot is looking at its enemy;
- the enemy's firepower is at least 50.

On dm4 and ztndm3 the first two conditions never hold. We infer that the bot does not turn its back to shoot the door open while an armed enemy is in view; [Chapter 5](05-following-a-route.md) explains the door.

### A teammate is waiting there

This test belongs to the `teamplay` server option. It drops an item that is respawning (`nextthink > 0`) while another player of the bot's `.realteam` has touched it in the last 2.5 seconds. `check_marker` records the toucher only on a quarter of the touches (`random() < 0.25`, `marker.qc` 46–50).

Without `teamplay` every player has a team number of its own ([§3.2](03-noticing-an-enemy.md#sec-3-2)), so the test never fires.

[Table 4.14](#table-4-13) classifies the inputs of all the tests.

###### Table 4.14 — Inputs of the tests {#table-4-13}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `EvalGoal` | dm6 door: zone 1, `Z1_task & DM6_DOOR`, `dm6_door` shut | map data | | |
| `EvalGoal` 198 | enemy's lead for repulsion | tuned constant | 1.25 s | |
| `EvalGoal` 211 | enemy firepower that keeps the bot from the dm6 door | tuned constant | 50 (rating) | equals one attack bonus |
| `EvalGoal` | desire above 0 | general logic | | |
| `UpdateGoal` | repulsion only from a stronger enemy hunting the bot | general logic | | |
| `EvalGoal` | teammate waiting at a respawning item | server option | `teamplay` | `check_marker`'s 0.25 and 2.5 s act only through this test |

## 4.7 Fetching one goal on the way to another {#sec-4-7}

The best goal may be some way off, with something useful close by. Should the bot stop for it? `UpdateGoal` answers by adding up the scores of the two trips, in each order, and comparing the totals.

### A worked pair: a health box and a rocket launcher {#chaining-example}

This is an illustration, not a step of the traced duel. A skill-100 bot has 75 health, no armor, and only the shotgun with 25 shells. A health box is 2 seconds away and a rocket launcher 8 seconds away. The way between the two takes 7 seconds in either direction, and both items are there.

The opponent has just spawned, and the bot is not looking at it. The desires follow from [§4.4](#sec-4-4).

- The health box would bring the bot from 75 to 100. That is a gain of 25, doubled to 50.
- The launcher is worth 90 to the bot and 90 to the opponent, together 180.
- The opponent is slightly stronger, (75 × 10 − 100 × 10) × 0.01 = −2.5, so it is not a candidate. We assume that it would not reach either item 1.25 seconds sooner, so no desire is lowered.

Alone, the launcher scores 304.6 and the health box 50 × 28/7 = 200. The launcher is the best goal. [Table 4.15](#table-4-chain) then compares three plans.

###### Table 4.15 — One goal or two, and in which order {#table-4-chain}

| Plan | First trip | Second trip | Total |
|---|---|---|---:|
| launcher alone | launcher at 8 s: 180 × 22/13 = 304.6 | none | 304.6 |
| health box, then launcher | health box at 2 s: 50 × 28/7 = 200 | launcher at 2 + 7 = 9 s: 180 × 21/14 = 270 | 470 |
| launcher, then health box | launcher at 8 s: 304.6 | health box at 8 + 7 = 15 s: 50 × 15/20 = 37.5 | 342.1 |

*Exact arithmetic with the formula of §4.1 at L = 30, for assumed route times. Totals are rounded to one decimal.*

The comparison that decides is 470 against 342.1. The plan that starts with the health box beats the launcher alone and also the plan that starts with the launcher, so the health box becomes the goal. The detour delays the launcher by one second and costs 34.6 points of its score. The health box brings 200.

Now put the health box 4 seconds away on the far side of the bot, 12 seconds from the launcher. Health box first gives 50 × 26/9 + 180 × 14/21 = 264.4, less than the launcher alone. Launcher first gives 304.6 + 50 × 10/25 = 324.6. The bot goes for the launcher.

Only the first destination is stored. When the bot reaches it, it chooses afresh ([§4.8](#sec-4-8)).

### How the code compares the pairs

The code does the same for every other candidate at most 5 seconds away, wait included.

```text
best plan = the best goal alone
for each other candidate with a desire above 0 and t of at most 5 s:
    candidate first: its score + the best goal's score at its later arrival
    best goal first: the best goal's score + the candidate's at its later arrival
    a second arrival is never earlier than that item's wait
    a pair whose second arrival is not below L does not count
    if the total beats the best plan so far, it becomes the best plan
the goal = the first stop of the best plan
```

To keep the best goal from being paired with itself, `UpdateGoal` first sets its saved desire to 0 ("don't pick twice", 416). It then calls `EvalGoal2` for every item and backpack.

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

This first order goes to the candidate and then on to the best goal. The best goal's time is measured from the candidate's waypoint and raised to the best goal's wait. The second order (274–292) takes the best goal first and the candidate after it.

A plan that starts with the best goal cannot change the first destination. It can only raise the bar. The bot switches to the nearby candidate only when its plan beats both the best goal's own score and every plan that starts with the best goal.

[Figure 4.9](#f29-eval-goal2) draws both orders. Notice that the second order can only set `best_goal2` back to the best goal, which is how it raises the bar for every later candidate.

###### Figure 4.9 — `EvalGoal2`: a goal on the way, in both orders {#f29-eval-goal2}

![Flow chart. UpdateGoal starts with best_goal2 the best goal and best_score2 its score. A candidate with a saved desire above 0 and a time t of at most 5 seconds is tried in two orders. Candidate first: T is t plus the route time to the best goal, at least the best goal's wait, and the score is D times f(t) plus the best goal's desire times f(T). If T is below L and the score beats best_score2, best_goal2 becomes the candidate. Best goal first: T is the best goal's time plus the route time to the candidate, at least the candidate's wait, and the score is the best goal's score plus D times f(T); if T is below L and the score beats best_score2, best_goal2 becomes the best goal. Then the next candidate.](/figures/f29_eval_goal2.svg)

*Code figure, an abstraction of `botai.qc` 243–295 with the starting values of 413–422. D is the candidate's saved desire, D_best the best goal's, and f(x) is (L − x)/(x + 5). The enemy's inline test (424–476) is the same with the enemy as the candidate. `EvalGoal2` is Field's code.*

The first stop of the best plan becomes `.goalentity`, and its wait becomes the bot's `.goal_respawn_time` (535–536). [Chapter 5](05-following-a-route.md)'s `frogbot_marker_touch` reads that time to decide whether to wait at the item.

[Table 4.16](#table-4-14) classifies the inputs of chaining.

###### Table 4.16 — Inputs of chaining {#table-4-14}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `EvalGoal2` 250; `UpdateGoal` 431 | window for a goal on the way | tuned constant | 5 s | |
| `EvalGoal2`, `UpdateGoal` | both orders of a pair | general logic | | |
| `UpdateGoal` | "don't pick twice" for items, not for the enemy | general logic | | |

### An enemy paired with itself {#enemy-with-itself}

The enemy can also be the nearby candidate. `UpdateGoal` runs the same test for it inline, before the items (424–476, Field's comment calls it `EvalClient2`). That copy has no "don't pick twice" guard.

So when the enemy is itself the best goal and within 5 seconds, it is paired with itself. The lookup from a waypoint to itself gives 0 seconds ([§2.7](02-the-waypoint-graph.md#sec-2-7)), so the pair scores twice the enemy's own score. An enemy with a desire of 90 at 3 seconds scores 90 × 27/8 = 303.75 alone and 607.5 with itself.

That bar is almost impossible to beat. An item's own score is at most the enemy's, so a plan that takes the item first can win only if the lookup times the way through the item as quicker than the way straight to the enemy. This happens only where the lookup overstates the direct route.

In practice, while the bot hunts an enemy less than 5 seconds away, it does not stop for an item first. Whether Field intended this is not recorded.

## 4.8 When the choice is refreshed {#sec-4-8}

A goal lasts 2 to 3 seconds. These events set `.goal_refresh_time` to 0 before that, so that the next think chooses again.

- **The goal is taken**, by any player. Every pickup that removes the item calls `UpdateGoalEntity`, which walks the Frogbot's client list and resets every player whose `.goalentity` is the item (`botai.qc` 548–557).
- **The bot touches its goal item** while it is there, even if it cannot take it (each touch function, for example `items.qc` 207–208).
- **The bot loses the enemy it was going for.** The bot's goal is its enemy, the enemy stays out of sight past `.enemy_time`, and `BestEnemy` then picks another enemy or none (`botai.qc` 1873–1884).
- **A better-armed player hits the bot.** While the bot's goal is its enemy (or it has neither), a player of another team whose `.firepower` is above that of the bot's look target hits the bot and becomes its enemy (`combat.qc` 144–152).
- **The enemy leaves the game or dies.** The bot's enemy dies, becomes an observer or disconnects while it is also the bot's goal (`ResetItems`, `client.qc` 118–127).
- **The bot respawns** (`FrameAI` 2198).

An item that respawns does not refresh anyone. The bot already predicted the respawn when it scored the item.

### When the desires change {#when-desires-change}

Desires change at the events that change inventories. A pickup sets the `UPDATE_WEAPONS` flag, and the next think of that player, bot or human, runs `UpdateWeapons`.

Firing sets `DELAY_UPDATE_WEAPONS` instead, which each think turns into an update with probability 0.2 (`FrameAI` 1812–1819). Ammunition spent therefore shows in the desires about a second later on average.

Humans run these updates too, so what the bot counts as the enemy's gain comes from a human opponent's real inventory.

### Where the event functions are {#table-4-15}

[Table C.37](appendix-c-function-index.md#table-c-37) lists the functions that run at these events: `UpdateTotalDamage`, `UpdateGoalEntity`, the `lose_artifact_*` functions and the touch functions `weapon_touch`, `ammo_touch`, `BackpackTouch`, `health_touch`, `armor_touch` and `powerup_touch`. [Table 4.17](#table-4-16) classifies the timing.

###### Table 4.17 — Inputs of the refresh {#table-4-16}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `UpdateGoal` 305 | refresh period | tuned constant | 2 + [0, 1) s | |
| `FrameAI` 1814 | delayed update after firing | tuned constant | 0.2 per think (probability) | |
| refresh events | `.goal_refresh_time = 0` | general logic | | the list above |
| `UpdateGoal` | hand-on: `.goalentity`, `.goal_respawn_time` | general logic | | read by [Chapter 3](03-noticing-an-enemy.md) and [Chapter 5](05-following-a-route.md) |

### A taken backpack in `deathmatch 4`

A backpack in `deathmatch 4` is removed without the call to `UpdateGoalEntity` (`items.qc` 1605–1619), so a bot heading for it notices only at its timed refresh.

## 4.9 The dm6 duel: from the launcher to the opponent {#sec-4-9}

One assumption matters more here than in other chapters: dm6's item positions are unknown without the level's entity list.

The bot and the opponent have just spawned with 100 health, no armor and the shotgun with 25 shells. Both rate 10, and `UpdateWeapons` gives each the same gains. The bot's desires, its own gain plus the opponent's as [Table 4.5](#table-4-6) and [Table 4.9](#table-4-8) weight it, are in the first column of [Table 4.18](#table-4-17).

The opponent is worth 0, since the two are equal. Because the opponent, a human, also runs `BestEnemy` in `FrameAI` ([§3.1](03-noticing-an-enemy.md#sec-3-1)), its `.enemy` is the bot, but its desire is 0, so there is no repulsion. The quad and the ring would be worth 300 each, but the example's server leaves the powerup option off, so any powerup on dm6 was removed at load ([powerups, §4.4](#powerups)).

So the launcher is not the strongest desire. The example's assumption that the bot first goes for the launcher holds only where the launcher's score wins: against a yellow armor 10 seconds away (score 300 × 4/3 = 400), the launcher must be less than 5.9 seconds away (180 × (30 − *t*)/(*t* + 5) above 400).

When the bot takes the launcher, `weapon_touch` adds 5 rockets, sets `UPDATE_WEAPONS`, refreshes the bot's goal and schedules the respawn 30 seconds ahead. At the next think the bot rates 8 × 5 + 10 = 50 before the bonus and 100 after it ([Table 4.8](#table-4-firepower)). Its desires become the second column of [Table 4.18](#table-4-17).

###### Table 4.18 — The bot's desires before and after it takes the launcher {#table-4-17}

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

*Desire points: the bot's own gain plus the opponent's, weighted as in the tables of §4.4; the opponent's inventory is unchanged. Only items whose kind dm6 has, and that are present, are candidates; which they are needs the map's entity list.*

The opponent is now worth (100 × 100 − 100 × 10) × 0.01 = 90, or 190 once the bot looks at it, at a factor (30 − *t*)/(*t* + 5) for a travel time *t* to the opponent. The launcher is still a candidate, through its own marker while it respawns, at 50 + 90 = 140, but with a wait just under 30 seconds its score is below 1. Rockets are worth 50 + 20 = 70, the yellow armor still 300 and the red 400.

The bot turns to the opponent only where no armor outscores it, which the example assumes. Once the opponent is the best goal, chaining cannot put an item first while the opponent is within 5 seconds ([§4.7](#sec-4-7)). `.goalentity` becomes the opponent and `.goal_respawn_time` is the current time.

## 4.10 What choosing a goal depends on {#sec-4-10}

The decisive inputs of this chapter are classified beside the code they belong to: the candidates in [Table 4.3](#table-4-5), the health and armor desires in [Table 4.6](#table-4-7), the weapon and ammunition desires in [Table 4.10](#table-4-9), the powerups in [Table 4.11](#table-4-10), the enemy in [Table 4.12](#table-4-11), the score in [Table 4.13](#table-4-12), the tests in [Table 4.14](#table-4-13), chaining in [Table 4.16](#table-4-14) and the refresh in [Table 4.17](#table-4-16). Together, at default settings, they hold 2 rows of map data, 23 tuned constants, 4 derived constants, 2 skill settings and 14 rows of general logic, and 9 server-option rows.

Most of what a Frogbot wants is a table typed in by hand: 23 tuned constants, against 2 skill settings and 2 inputs from the map. But the table is not the whole of it. The desire for armor and health is exact arithmetic over id's damage rule, the combination of desire and travel time is one general formula, and which items exist to be wanted at all is map data, because the waypoint file gives most goals their numbers.

## What this means in practice {#practical-meaning}

You can now make a fair guess at what a Frogbot will fetch. Ask what it lacks, what its enemy would gain and what is close. A bot that has just spawned wants the red armor most, then the yellow armor, then the rocket launcher. Distance can overturn that order. At skill 100 an item at hand counts 2.4 times as much as the same item five seconds away. A launcher less than about six seconds away beats a yellow armor ten seconds away.

The enemy is judged in the same way. The bot hunts when it rates its own health, armor and weapons above the enemy's, and it is keener once it is looking at that enemy. When a stronger enemy is hunting it, it marks down items that enemy would reach first. If the enemy it is hunting is within five seconds, it will not normally stop for an item on the way.

The guess is only as good as the numbers. The values of health and armor follow the game's rules, apart from two that are doubled without explanation. The code gives no basis for the values of weapons, so a mod with different weapons needs new ones. An item placed on the map without a goal number is never fetched, however useful it would be.

If you write QuakeC, compute a desire from [Table 4.5](#table-4-6), [Table 4.9](#table-4-8) and [Table 4.12](#table-4-11) with both players' inventories, and score it by [the formula in §4.1](#the-score), counting the wait for an item that is not there. The priorities live in `UpdateWeapons` and `UpdateTotalDamage` in `botai.qc` and in the `goal_*` functions in `items.qc` and `client.qc`, not where the file names suggest. A new item needs five things:

1. a spawn function that assigns a desire function to `.desire` and ends in `StartItem`, so that `PlaceItem` makes the item a marker;
2. a goal number, either a built-in one in the spawn code or a `G` call in each waypoint file, within the 24 that `UpdateGoal` reads;
3. a touch function that calls `check_marker`, and that calls `AssignVirtualGoal` and `UpdateGoalEntity` when the item is taken;
4. a respawn that `AssignVirtualGoal` can recognize: the touch function sets `.goal_respawn_time` and a positive `.nextthink` and leaves `SUB_regen`, which `PlaceItem` set, as the think;
5. if its value depends on inventory, a `.desire_*` field kept by `UpdateWeapons` or `UpdateTotalDamage`.

A port that keeps the table keeps its blind spots too. The pentagram is never a goal, even with powerups on, and the only player the bot hunts is the enemy it already has.

## 4.11 Other implementation details {#sec-4-11}

`goal_rune`, the desire for a rune in the rune game built on Zoid's CTF runes, is outside this book. So are the lines of `UpdateTotalDamage` and `UpdateWeapons` that double durability or rating for a rune. `MatchStartItem` holds every item until a match starts in match mode. The `HURT_SELF` flag that `armor_touch` sets belongs to [Chapter 6](06-looking-and-firing.md).

## 4.12 What changed in Frogbot 0.13 {#sec-4-12}

In 0.13, Field's later test version, the functions move but most of their text stays. `UpdateGoal`, `EvalGoal` and `EvalGoal2` go to `botgoals.qc` (77%, 64% and 90% of their text kept), `UpdateWeapons` to `botweap.qc` (99%) and `UpdateTotalDamage` to `botstat.qc` unchanged. The desire functions and `goal_client` are identical.

The largest change is that the enemy is no longer a goal. The blocks that score and chain the enemy are commented out, and `goal_client`'s result is used only to decide whether to run away.

Running away has a new test, under `#define _runaway_`, for a bot that is the weaker and is hunted by its enemy. It drops any goal whose squared route time from the enemy is not more than the squared time from the enemy to the bot plus the squared time from the bot to the goal. It replaces the 1.25-second rule, which is commented out with the teammate test and the dm6 door test.

`UpdateGoal` also writes a team bit, `.teamflag`, on the chosen goal, which we found read only by a debug print.

Today's bots descend from 0.13 ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)), so the code they descend from fetches items by this table but does not hunt by desire; whether today's C translation still does was not checked.
