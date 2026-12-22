---
title: "Chapter 3: Noticing and choosing an enemy"
weight: 30
---

*How does a Frogbot notice another player, and how does it pick whom to fight?*

It picks mostly by travel time. The bot always knows the last waypoint each player touched, even behind walls, and it prefers the enemy it could reach soonest. An enemy out of its line of sight counts as farther away. Among enemies more than five seconds away, chance plays a large part. A better-armed player who hits the bot, or an enemy who steps into its aim, can also take over as its target.

Seeing and hearing do a smaller job. They turn the bot toward an enemy it has already picked, so that it can aim. Seeing needs a clear line from eye to eye and usually an enemy somewhere in front. Hearing works in every direction within a fixed range, but not through walls. The skill setting changes none of this, and only a server option, off by default, lets the bot see through walls.

## 3.1 Three ways in, one way to choose {#sec-3-1}

Every function this chapter excerpts is Field's code, and none of it branches on `QUAKE` or `QUAKEWORLD`, so it holds for both builds. It is reached in three ways.

- **At a think.** In `FrameAI`'s second pass ([§1.4](01-one-server-frame.md#sec-1-4)), a bot whose `AWARE_SURROUNDINGS` flag is set runs the block Field labels `// SetEnemy` (`botai.qc` 1846–1904), about five times a second. It tests the current look target or enemy with `Visible_360` or `Visible_infront`, and calls `BestEnemy` when there is no enemy, or when the enemy has been out of sight past its `.enemy_time`.
- **At a sound.** Every sound in the mod goes through the QuakeC function `sound` (`botai.qc` 94), which plays it and calls `check_sound` (65). That runs whenever the code that makes the sound runs, outside the bot's think.
- **At a hit.** `T_Damage` (`combat.qc`), whose home is Chapter 6, contains a block (144–158) that turns the victim toward its attacker and, for an attacker on another team, makes it the victim's enemy.

Two more places write `.enemy`. SetMouse, the aiming block of `FrameAI` explained in [§6.4](06-looking-and-firing.md#sec-6-4), switches to any enemy player that blocks its aim trace (`botai.qc` 2071–2081). `ResetItems` ([Chapter 1](01-one-server-frame.md#table-1-7)) clears every other player's `.enemy`, and a look target that is a player, when they point at a player who dies, disconnects or becomes an observer (`client.qc` 115–128). Only `BestEnemy` compares candidates.

[Figure 3.1](#f14-enemy-paths) draws the three ways in as one flow. In it, as in every code figure of the book, a teal rounded box is Field's code, an orange square box a field, a solid arrow a call and a dashed orange arrow a write; the key is in the [Introduction](00-introduction.md#reading-the-code). Notice that hearing and seeing write only the look target; the enemy comes from `BestEnemy` or from a hit.

###### Figure 3.1 — How a player's look target and enemy are set {#f14-enemy-paths}

![Flow with six nodes. check_sound, which sound runs for every sound a player makes, writes .look_object when the source is already the listener's enemy, under 1000 units away, and passes Visible_360. FrameAI's SetEnemy block, at an aware think, writes .look_object when the enemy passes Visible_360 if it is the goal and Visible_infront otherwise, and calls BestEnemy when there is no enemy or the enemy has been unseen past .enemy_time. BestEnemy writes .enemy with the lowest-scoring player on another team. T_Damage, at a hit, writes .look_object when the attacker's .firepower is higher, and .enemy as well when the attacker is on another team.](/figures/f14_enemy_paths.svg)

*Code figure, an abstraction of `botai.qc` 65–164 and 1846–1904 and `combat.qc` 144–158; each edge label is the condition in the code. The fields belong to the player being updated: the listener, the thinking bot or the player hit. Left out: SetMouse's switch to an enemy that blocks its aim, and `ResetItems`, which clears both fields.*

[Table 3.1](#table-3-1) names the functions of the think pass, where the bot chooses and looks, and links each to its explanation. The functions that run at a sound or a hit are in [Table 3.7](#table-3-7), beside the prose on hearing.

###### Table 3.1 — Functions of the think pass {#table-3-1}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `FrameAI`, the SetEnemy block | `botai.qc` 1846–1904 | `StartFrame` ([§1.4](01-one-server-frame.md#sec-1-4)); a bot's think with `AWARE_SURROUNDINGS` | Field's code | [§3.4](#sec-3-4) |
| `BestEnemy` | `botai.qc` 107–164 | SetEnemy (1882, 1897, 1903); `FrameAI`'s think for a human (2189) | Field's code | [§3.3](#sec-3-3) |
| `Visible_360` | `botutil.qc` 102–126 | SetEnemy (1855, 1875); `check_sound` at a sound | Field's code | [§3.5](#sec-3-5) |
| `Visible_infront` | `botutil.qc` 135–168 | SetEnemy (1890) | Field's code | [§3.5](#sec-3-5) |
| `NonTeleport` | `botutil.qc` 82–94 | `Visible_360`, `Visible_infront`, only with `game_look_cheat` | Field's code | [the look cheat, §3.5](#the-look-cheat-and-nonteleport) |
| `FrameAI`, SetMouse's aim trace | `botai.qc` 2064–2081 | the bot's think | Field's code | [§6.4](06-looking-and-firing.md#sec-6-4); its switch of enemy in [§3.4](#sec-3-4) |

*None of these functions has a counterpart in id's QuakeC.*

## 3.2 What a bot knows about other players {#sec-3-2}

QuakeC has no local structures worth the name, so the think copies a bot's fields into globals at its top (`botai.qc` 1837–1844) and the functions below read the globals. A trailing underscore marks such a copy: `enemy_` is `self.enemy`, `touch_marker_` is `self.touch_marker`. [Table 3.2](#table-3-2) lists the fields of a player that this chapter reads and writes, and [Table 3.3](#table-3-3) the globals that carry values between its functions.

###### Table 3.2 — Fields of a player that this chapter reads and writes {#table-3-2}

| Field | Meaning here | Written by |
|---|---|---|
| `.enemy` | the player the bot means to fight | `BestEnemy`, `T_Damage`, SetMouse; cleared by `ResetItems` |
| `.look_object` | what the bot aims at: a player, a waypoint, or nothing | SetEnemy, `check_sound`, `T_Damage`, `frogbot_marker_touch` (Chapter 5), `BestLook` and SetMouse (Chapter 6); cleared by `ResetItems` |
| `.enemy_time` | earliest time the bot may drop an unseen enemy or stop looking at a friend | `BestEnemy` (+1 s), `T_Damage` (+1 s or +2.5 s) |
| `.enemy_dist` | distance used for weapon choice and splash safety (Chapter 6) | `BestEnemy`; SetEnemy when the enemy is in view |
| `.visible_object_time` | end of the 3-second memory of having seen something | `Visible_360`, `Visible_infront`; `BestEnemy` sets 0 |
| `.touch_marker` | the waypoint a player last touched or was placed at | marker touches and `teleport_touch` (Chapter 5), `LocateMarker` every 5 s ([§1.4](01-one-server-frame.md#sec-1-4)), the spawn spot in `PutClientInServer`; cleared by `PlayerDie` |
| `.realteam` | team number used for every friend-or-foe test | `Add_client` (`lists.qc` 76–82); with `teamplay`, `PlayerPostThink` follows a change of team (`client.qc` 1432–1434) |
| `.state & NOTARGET_ENEMY`, a bit | while set, the bot skips SetEnemy and hearing | `frogbot_marker_touch` (Chapter 5); cleared there, by `PlayerPain` and by SetMouse |

###### Table 3.3 — Globals that carry values between these functions {#table-3-3}

| Global | Meaning here | Written by |
|---|---|---|
| `enemy_` | the bot's enemy during a think; the sound's source inside `check_sound` | `FrameAI`, `BestEnemy`, `sound` |
| `visible_object` | the argument of `Visible_360`, `Visible_infront`, `NonTeleport` | their callers |
| `msg_entity` | the entity a sound belongs to | every caller of `sound` |
| `game_look_cheat` | the server's `lookcheat` option | `botimp.qc` 81, from bit 512 of the `samelevel` setting |

`.realteam` decides who counts as an enemy. With `teamplay` on it is the player's team. Otherwise `Add_client` gives each player who joins the next number of a counter, `current_team`, so every other player is an enemy.

## 3.3 Choosing: `BestEnemy` scores route times {#sec-3-3}

`BestEnemy` walks the Frogbot's client list and scores each player on another team. A lower score is better, and the unit is seconds.

*From `botai.qc`, `BestEnemy()` (Field's code), the first term.*

```c
        if (realteam_ != test_enemy.realteam)
        {
            to_marker = test_enemy.touch_marker;
            if (to_marker)
            {
                from_marker = touch_marker_;
                to_marker.zone_marker();
                to_marker.sub_arrival_time();
                if (traveltime > 5)
                    enemy_score = 5 + random();
                else
                    enemy_score = traveltime;
                if (enemy_score < predict_time)
                    predict_time = enemy_score;
```

The first term is the route time from the bot's waypoint (`from_marker = touch_marker_`) to the candidate's (`to_marker`), looked up as [§2.7](02-the-waypoint-graph.md#sec-2-7) explains. The lookup is never less than the shortest route time, and §2.7 shows that it reads 1000 or more, although the map has a route, when the zone's own links do not lead from the member it starts at to the candidate's waypoint; the cap below turns such a reading into 5 to 6 seconds, so a near candidate across such a gap scores like a distant one. A candidate with no waypoint is skipped. The bot's own waypoint is not tested: after the rare spawn that leaves `.touch_marker` as the world entity for five seconds ([§1.5](01-one-server-frame.md#sec-1-5)), the first term reads the world's empty fields as 0 for every candidate, and a blocked trace makes the second term call the world's `.zone_marker`, which holds no function; id's NetQuake interpreter ends the game on such a call with a "NULL function" program error (`pr_exec.c` 621–622). This is a code reading, not a run. A time over 5 seconds is replaced by 5 plus a random number in [0, 1), so every distant candidate scores between 5 and 6 and the choice among them is random. `predict_time` keeps the smallest term seen over all candidates.

*From `botai.qc`, `BestEnemy()` (Field's code), the line-of-sight term and the choice.*

```c
                if (test_enemy != enemy_)
                {
                    traceline(origin_ + '0 0 22', test_enemy.origin + '0 0 22', TRUE, self);
                    if (trace_fraction != 1)
                    {
                        from_marker = test_enemy.touch_marker;
                        touch_marker_.zone_marker();
                        touch_marker_.sub_arrival_time();
                        if (traveltime > 5)
                            traveltime = 5 + random();
                        if (traveltime < predict_time)
                            predict_time = traveltime;
                        enemy_score = enemy_score + traveltime;
                    }
                }

                if (enemy_score < best_score)
                {
                    best_score = enemy_score;
                    enemy_ = test_enemy;
                }
```

If a line traced from 22 units above the bot's origin to 22 units above the candidate's is blocked, the score adds the route time back, from the candidate's waypoint to the bot's, with the same cap. A candidate in the line of sight therefore scores its distance once, and one behind a wall scores it about twice. The two terms are simply added; no literal weights them. We infer from the names that the second term is a predicted threat, how soon that player could reach the bot, but neither a comment nor the readme says so.

The test `test_enemy != enemy_` looks as if it spares the current enemy the second term. It never does in this release. Every caller sets `enemy_` to `world` before the call (`botai.qc` 1881, 1896, 2185) or calls only when it is already `world` (1903), and inside the loop `enemy_` holds a candidate already passed. So the test is always true, and the bot gives its current enemy no preference.

*From `botai.qc`, `BestEnemy()` (Field's code), the results.*

```c
    self.visible_object_time = 0;
    self.enemy_time = time + 1;
    self.enemy = enemy_;
    if (enemy_)
        self.enemy_dist = predict_time * half_sv_maxspeed;
    else
        self.enemy_dist = 600;
```

The choice holds for at least one second (`.enemy_time`). `.enemy_dist` is the smallest term over all candidates, not the chosen one's, multiplied by `half_sv_maxspeed`, which `botimp.qc` 553 sets to `sv_maxspeed * 0.5`. Since route times are distances divided by `sv_maxspeed` ([§2.5](02-the-waypoint-graph.md#sec-2-5)), the product is half the route length in units to the nearest enemy while that route takes under 5 seconds; above the cap it is 800 to 960 units at the default `sv_maxspeed` of 320. No comment explains the half. With no candidate the distance is 600 units, the same 600 that `DesiredWeapon` compares `.enemy_dist` with (`botai.qc` 1456, 1500; Chapter 6).

What `BestEnemy` does not check matters as much. It reads every candidate's `.touch_marker` without a visibility test, so it knows each enemy's last waypoint through any number of walls. It does not test whether the candidate is invisible or in front of the bot, and it reads no skill field. It has no test of life either, but a dead player is skipped all the same: `PlayerDie` clears its `.touch_marker` (`player.qc` 602), `FrameAI` relocates only a player that can take damage (`botai.qc` 1821–1826), and only `PutClientInServer` gives it a waypoint again (`client.qc` 654). The line of sight it traces is the same one `Visible_360` traces, without that function's invisibility test or look cheat.

[Figure 3.2](#f15-best-enemy) puts the three excerpts together as one pass over the list of players. Follow the branch on a blocked line: it is all that separates a player behind a wall from one in view, and it only adds time.

###### Figure 3.2 — `BestEnemy`: scoring every player on another team {#f15-best-enemy}

![Flow chart over the list of players, from first_client along .next. A player on the same team, or with no waypoint, is passed over. Otherwise its score is the route time from the bot's waypoint to the player's, any time over 5 seconds replaced by 5 plus a random number below 1. If the line from eye to eye is blocked, the route time back, capped the same way, is added. A score below the best so far makes the player the choice. After the last player, .enemy is the choice, .enemy_time is one second ahead, the sighting memory is cleared, and .enemy_dist is the smallest route time seen times half sv_maxspeed, or 600 units with no enemy.](/figures/f15_best_enemy.svg)

*Code figure, an abstraction of `botai.qc` 107–164. The test `test_enemy != enemy_` is left out because it is always true. The smallest route time is kept over both terms of every candidate. `BestEnemy` is Field's code.*

[Table 3.4](#table-3-4) classifies what the choice depends on.

###### Table 3.4 — Inputs of the choice in `BestEnemy` {#table-3-4}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `BestEnemy` | teammate test, `.realteam` | general logic | | |
| `Add_client` | `.realteam` from `teamplay` or a counter | server option | | |
| `BestEnemy` | route time to the candidate | general logic over map data | s | Chapter 2's tables |
| `BestEnemy` | route time back when out of sight, added with weight 1 | general logic over map data | s | no literal weights the terms |
| `BestEnemy` | cap and tie-break | tuned constant | 5 s, plus [0, 1) s random | none recoverable |
| `BestEnemy` | spare the current enemy (`test_enemy != enemy_`) | general logic | never false in this release | dead at every call site |
| `BestEnemy` | hold the choice | tuned constant | 1 s (`.enemy_time`) | none recoverable |
| `BestEnemy` | route time to distance | derived constant | `sv_maxspeed`, 320 to 400 units/s | the engine's run speed |
| `BestEnemy` | factor on that speed | tuned constant | 0.5 | none recoverable |
| `BestEnemy` | distance with no enemy | tuned constant | 600 units | none recoverable; equals `DesiredWeapon`'s threshold |

## 3.4 Keeping or dropping an enemy: the SetEnemy block {#sec-3-4}

At each aware think, unless `NOTARGET_ENEMY` is set, the block takes one of three branches.

*From `botai.qc`, `FrameAI()` (Field's code), SetEnemy, when the look target is a player.*

```c
                        if (!(self.state & NOTARGET_ENEMY))
                        {
                            if (look_object_.client_)
                            {
                                visible_object = look_object_;
                                if (Visible_360())
                                {
                                    if (look_object_ == enemy_)
                                    {
                                        self.enemy_dist = vlen(look_object_.origin - origin_);
                                    }
                                    else
                                    {
                                        if (time >= self.enemy_time)
                                            look_object_ = world;    // stop looking at friend
                                    }
                                }
                                else
                                    look_object_ = world;
                            }
```

If the bot is already looking at a player, it checks that player with `Visible_360`. If the player is the enemy and in sight, the bot replaces `.enemy_dist` with the true straight-line distance. A player in sight who is not the enemy is, for a bot, a teammate who has just hurt it, or the bot itself after its own splash ([§3.7](#sec-3-7)), and the bot keeps looking until `.enemy_time` passes. A player out of sight is dropped as look target. This branch never calls `BestEnemy`. The comment "stop looking at friend" is Field's.

*From `botai.qc`, `FrameAI()` (Field's code), SetEnemy, otherwise.*

```c
                            else if (enemy_)
                            {
                                visible_object = enemy_;
                                if (goalentity_ == enemy_)
                                {
                                    if (Visible_360())
                                        look_object_ = self.look_object = enemy_;
                                    else
                                    {
                                        if (time >= self.enemy_time)
                                        {
                                            enemy_ = world;
                                            BestEnemy();
                                            if (enemy_ != goalentity_)
                                                self.goal_refresh_time = 0;
                                        }
                                    }
                                }
                                else
                                {
                                    if (Visible_infront())
                                        look_object_ = self.look_object = enemy_;
                                    else
                                    {
                                        if (time >= self.enemy_time)
                                        {
                                            enemy_ = world;
                                            BestEnemy();
                                        }
                                    }
                                }
                            }
                            else
                                BestEnemy();
                        }
```

If the bot has an enemy but is not looking at it, the test depends on the goal. When the enemy is also the bot's goal ([Chapter 4](04-choosing-a-goal.md) decides that), `Visible_360` suffices: a bot hunting someone notices them in any direction. Otherwise the enemy must pass `Visible_infront`, which adds the field of view. Either way, an enemy found becomes the look target. An enemy not found is kept until `.enemy_time` passes, then `BestEnemy` chooses again; when the new choice is not the goal, `.goal_refresh_time = 0` makes Chapter 4's `UpdateGoal` run at the next think. With no enemy at all, `BestEnemy` runs.

[Figure 3.3](#f16-set-enemy) draws the block's branches in the order the code tests them. Notice that a bot with an enemy reaches `BestEnemy` only through an unseen enemy and an expired `.enemy_time`.

###### Figure 3.3 — The SetEnemy block at an aware think {#f16-set-enemy}

![Flow chart. If NOTARGET_ENEMY is set the block is skipped. If the bot is looking at a player, it keeps that look target while Visible_360 succeeds: the enemy gets its true distance, a friend is dropped once .enemy_time has passed, and a player out of sight is dropped. Otherwise, with no enemy, the bot calls BestEnemy. With an enemy it tests Visible_360 if the enemy is its goal and Visible_infront if not, and a success makes the enemy the look target. A failure keeps the enemy until .enemy_time has passed and then calls BestEnemy; in the goal branch a new choice also refreshes the goal.](/figures/f16_set_enemy.svg)

*Code figure, an abstraction of `botai.qc` 1850–1904. The first branch, a player as look target, is drawn as one box. The block is Field's code inside `FrameAI`.*

The consequence is a strong bias toward the current enemy, even though `BestEnemy` itself has none. While the bot can see its enemy, nothing in this block chooses again, so a nearer player cannot take its attention except by hurting it ([§3.7](#sec-3-7)) or by stepping into its aim ([§3.1](#sec-3-1)).

`NOTARGET_ENEMY` switches all of this off. `frogbot_marker_touch` sets it when the bot's `.path_state`, copied from the chosen link's description or set by the dm6 door task, has `DIFFICULT` or `DM6_DOOR`, and points the bot at the next waypoint or the door instead (`botai.qc` 1078–1093, [§5.7](05-following-a-route.md#sec-5-7)). The bit is cleared at the next waypoint, by `PlayerPain` when the bot is hurt (`player.qc` 354), and by SetMouse once the dm6 door is open (2043). While it is set, the bot runs no SetEnemy and hears nothing. Two writers of `.enemy` ignore the bit: SetMouse's aim trace still makes a player of another team who blocks the line to the waypoint or the door the enemy and the look target (`botai.qc` 2075–2081), and a hit still turns the bot through `T_Damage` ([§3.7](#sec-3-7)), whose call to `PlayerPain` also clears the bit unless the hit kills, the bot is invulnerable or team protection absorbs the damage. So a hand-placed bit in the map file makes the bot single-minded on hard jumps and at the door, except toward a player who gets in its way or hurts it.

[Table 3.5](#table-3-5) classifies the inputs of the block and of SetMouse's switch.

###### Table 3.5 — Inputs of SetEnemy and of SetMouse's switch {#table-3-5}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| SetEnemy | `Visible_360` when the enemy is the goal, else `Visible_infront` | general logic | | over Chapter 4's goal |
| SetEnemy, `check_sound` | `NOTARGET_ENEMY` from the chosen link | map data | `DIFFICULT`, `DM6_DOOR` | none in the code; we infer that the bot concentrates on a hard move |
| SetEnemy | true distance when the enemy is in view | general logic | units | |
| SetMouse | an enemy player blocking the aim becomes the enemy | general logic | | Chapter 6 owns the block |

**Human players.** `FrameAI` also thinks for each human on the list. When a human's `.enemy_time` has passed, it copies the human's team, waypoint and origin into the globals and calls `BestEnemy` for the human (`botai.qc` 2181–2191). This answers the question Chapter 1 left open: what reads a human's `.enemy`? Three things do. `check_sound` reads it when the human is the listener, so a human's `.look_object` can be set too; outside the bots' own blocks a look target is read only by `T_Damage` (`combat.qc` 144), `ResetItems` (`client.qc` 123) and, for a player heading for that armor, `armor_touch` (`items.qc` 321). `UpdateGoal` reads `enemy_.enemy == self` (`botai.qc` 349) to tell whether the bot's enemy is hunting the bot, which Chapter 4 explains. And `ResetItems` clears it. A human's `.touch_marker` is read by `BestEnemy` and `UpdateGoal` (313) when the human is a candidate or an enemy, and by `NonTeleport`.

## 3.5 Seeing: `Visible_360` and `Visible_infront` {#sec-3-5}

The two visibility tests differ only in the field of view, so one excerpt shows both.

*From `botutil.qc`, `Visible_infront()` (Field's code), whole.*

```c
float() Visible_infront =
{
    if (visible_object.takedamage)
    {
        if (time < visible_object.invisible_finished)
        {
            if (time >= visible_object.attack_finished)
                return FALSE;    // invisible and not shooting
        }

        if (game_look_cheat)
        {
            if (NonTeleport())
                return TRUE;
        }

        traceline(self.origin + '0 0 22', visible_object.origin + '0 0 22', TRUE, self);
        if (trace_fraction == 1)
        {
            makevectors(self.v_angle);
            if ((v_forward * normalize(visible_object.origin - self.origin)) > 0.5)
            {
                self.visible_object_time = time + 3;
                return TRUE;
            }
            if (time < self.visible_object_time)
            {
                self.visible_object_time = time + 3;
                return TRUE;
            }
        }
    }
    return FALSE;
};
```

**Invisibility.** A target that cannot take damage, such as a dead player, is never seen. A target wearing the Ring of Shadows (`.invisible_finished` in the future) is unseen unless `time` is still before its `.attack_finished`, the end of the refire delay of its last shot. So a player with the ring is visible for a fraction of a second after each shot.

**The look cheat.** With the server's `lookcheat` option, `NonTeleport` can return true before any trace, and the target is seen through walls ([below](#the-look-cheat-and-nonteleport)). This is a server option and is counted outside the five classes.

**Line of sight.** The trace runs from 22 units above the bot's origin to 22 units above the target's. 22 is a player's eye height: `PutClientInServer` sets `.view_ofs_z = 22` (`client.qc` 658). The third argument `TRUE` asks the engine to ignore monsters, which by the engine's contract means that only the world and brush entities such as doors block the line, not players or items. The trace is from eye to eye only. A target whose eyes are hidden but whose body shows is unseen.

**Field of view.** `makevectors(self.v_angle)` turns the bot's view angles into a unit vector `v_forward`, and the dot product with the unit vector toward the target is the cosine of the angle between them. Above 0.5, the angle is under 60 degrees, so the cone is 120 degrees wide, as Field's header comment says. The cone includes pitch, because `v_angle` does. Neither the comment nor the readme gives a reason for 120 degrees.

**Memory.** Each success through the trace sets `.visible_object_time` to 3 seconds ahead; a success through the look cheat does not. Within that time `Visible_infront` accepts a target in the line of sight in any direction and extends the memory again. So a bot that has once seen its enemy keeps tracking it behind its back while the line stays clear. The memory belongs to the bot, not to a target: a success on any target opens it, including `Visible_360` on a teammate the bot is watching after a hit, and `BestEnemy` closes it. Field gives no reason for 3 seconds. `Visible_360` (`botutil.qc` 102–126) is the same function without the cone and the memory test. It still sets the memory, which is why hearing ([§3.6](#sec-3-6)) also starts it.

Neither function reads a skill field. A skill-0 bot notices exactly what a skill-100 bot notices; skill acts later, on turning and aim ([§1.5](01-one-server-frame.md#sec-1-5)).

[Figure 3.4](#f17-visibility) draws both functions as one flow, with `NonTeleport`, explained below, as one test. Notice where they part: only after a clear trace does `Visible_infront` ask about the cone and the memory.

###### Figure 3.4 — `Visible_360` and `Visible_infront`: when a bot sees a target {#f17-visibility}

![Flow chart for both functions. A target that cannot take damage is unseen. A target with the Ring of Shadows is unseen unless it is within the refire delay of its last shot. With lookcheat on, a true NonTeleport makes the target seen through walls without starting the memory. Otherwise the line from eye to eye must be clear. Visible_360 then sees the target; Visible_infront also needs it within 60 degrees of the view or a memory still running. Each sighting through the trace sets the memory to 3 seconds ahead.](/figures/f17_visibility.svg)

*Code figure, an abstraction of `botutil.qc` 82–168; the memory is `.visible_object_time`. All three functions are Field's code.*

[Table 3.6](#table-3-6) classifies the inputs of seeing.

###### Table 3.6 — Inputs of seeing {#table-3-6}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `Visible_360`, `Visible_infront`, `BestEnemy` | eye height of the trace | derived constant | 22 units | `PutClientInServer` sets `.view_ofs_z = 22` |
| `Visible_360`, `Visible_infront`, `BestEnemy` | trace that ignores players and items | general logic | | |
| `Visible_360`, `Visible_infront` | damageable target | general logic | | |
| `Visible_360`, `Visible_infront` | invisible unless within the refire delay | server option | powerups enabled | general logic when enabled |
| `Visible_infront` | field of view | tuned constant | cosine 0.5, a 120° cone | comment "120 degree fov" restates it; why 120, none recoverable |
| `Visible_360`, `Visible_infront` | memory of a sighting | tuned constant | 3 s | none recoverable |
| `Visible_360`, `Visible_infront`, `NonTeleport` | `lookcheat` | server option | bit 512 of `samelevel`, off by default | readme: "experimental" |

### The look cheat and `NonTeleport` {#the-look-cheat-and-nonteleport}

*From `botutil.qc`, `NonTeleport()` (Field's code), whole.*

```c
void() NonTeleport =
{
    from_marker = visible_object.touch_marker;
    if (from_marker)
    {
        if (self.touch_marker)
        {
            self.touch_marker.zone_marker();
            return(middle_marker.touch != teleport_touch);
        }
    }
    return FALSE;
};
```

`NonTeleport` uses the zone lookup of [§2.7](02-the-waypoint-graph.md#sec-2-7) without the time. Starting from the target's waypoint, `self.touch_marker.zone_marker()` sets `middle_marker` to the member of the bot's zone that the target reaches first. The cheat succeeds unless that member is a teleporter entrance (a marker whose touch function is id's `teleport_touch`), or either player has no waypoint. So with the cheat on, the bot sees a target anywhere on the map, through walls, unless the target's way into the bot's zone begins at a teleporter. We infer that the test is meant to stop the bot from seeing through a teleporter, but the code tests one marker of the zone, and no comment says what it is for. The function is declared `void()` yet returns values, which its callers test. Field's readme says the mod was compiled with Mr Elusive's `meqcc` ("Compiler Credit"), and id's own `qcc` accepts the same text, because it does not compare a returned value with the function's type. Field's readme lists "Added experimental lookcheat command" among the changes of 0.12, and describes it as making the Frogbots "cheat in their ability to see you". The option is off by default and in the dm6 duel.

## 3.6 Hearing: the `sound` wrapper and `check_sound` {#sec-3-6}

In id's QuakeC, `sound` is engine builtin number 8, with the entity that makes the sound as its first argument. Field renames that builtin and declares a QuakeC function with the old name and without the entity. [Table 3.7](#table-3-7) names the functions that run when a sound is played or a player is hit, outside any think.

###### Table 3.7 — Functions that run at a sound or a hit {#table-3-7}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `sound` | `botai.qc` 94–99 | 106 calls in 11 files | Field's code, declared in place of id's builtin | [§3.6](#sec-3-6) |
| `sound_apply` | `defs.qc` 1160 | `sound` | engine builtin #8, id's `sound` under another name | [§3.6](#sec-3-6) |
| `check_sound` | `botai.qc` 65–86 | `sound`; `button_fire` (`buttons.qc`), `multi_trigger` and `play_teleport` (`triggers.qc`) | Field's code | [§3.6](#sec-3-6) |
| `spawn_tfog` | `triggers.qc` 239–263 | `teleport_touch` (`triggers.qc` 337, 344); `PutClientInServer` (`client.qc` 667) | id's code as modified by Field | [§3.6](#sec-3-6) |
| `T_Damage`, one block | `combat.qc` 144–158 | damage code | Field's code; it replaces id's `T_Damage` and keeps about 45% of id's tokens, but this block is not in id's version | [§3.7](#sec-3-7); the rest in [Chapter 6](06-looking-and-firing.md) |

*`button_fire`, `multi_trigger` and `play_teleport` are id's code as modified by Field. The modification that matters here is two added lines in each that credit the sound to a player, and for the teleport flash also the change to `spawn_tfog` that records the player.*

*From `defs.qc`, the builtin and Field's replacement.*

```c
void(entity e, float chan, string samp, float vol, float atten) sound_apply = #8;
void(float chan, string samp, float vol, float atten) sound;
```

*From `botai.qc`, `check_sound()` and `sound()` (Field's code), whole.*

```c
void() check_sound =
{
    if (enemy_.client_)
    {
        self_sound = self;
        self = first_client;
        while (self)
        {
            if (!(self.state & NOTARGET_ENEMY))
                if (enemy_ == self.enemy)
                    if (enemy_ != self.look_object)
                        if (vlen(enemy_.origin - self.origin) < 1000)    // ear shot
                        {
                            visible_object = enemy_;
                            if (Visible_360())
                                self.look_object = enemy_;
                        }
            self = self.next;
        }
        self = self_sound;
    }
};
// [lines omitted]
void(float chan, string samp, float vol, float atten) sound =
{
    sound_apply(msg_entity, chan, samp, vol, atten);
    enemy_ = msg_entity;
    check_sound();
};
```

Every caller first puts the sound's source in `msg_entity`, a global that id's code uses for messages to one client, and then calls `sound` with four arguments. The wrapper plays the sound through the builtin, so players hear exactly what id's code would play, and then treats `msg_entity` as a possible enemy. In the stored source there are 106 calls to `sound`, outside comments, in 11 files, and each sits in a function that assigns `msg_entity` before it. Five more calls, in id's five-argument form, sit inside comments in Zoid's capture-the-flag code in `teamplay.qc`.

`check_sound` acts only if the source is a player (`.client_`). It then visits every player on the list, bot or human, as `self`, and sets that player's `.look_object` to the source if four conditions hold: the listener is not ignoring enemies, the source is already its enemy, it is not already looking at the source, and the two origins are less than 1000 units apart; then the source must pass `Visible_360`. Field's comment calls the 1000 "ear shot". The distance is straight-line and three-dimensional, and the volume, attenuation and sample of the sound are ignored, so a jump, a pain grunt and a rocket launch carry equally far. Nothing in the code explains the figure.

[Figure 3.5](#f18-hearing) shows both halves: how every sound reaches `check_sound`, and the tests it applies to each listener. Notice that the source must already be the listener's enemy before distance or sight is considered.

###### Figure 3.5 — Hearing: the `sound` wrapper and `check_sound` {#f18-hearing}

![Code figure in two parts. Above: each of the 106 sound calls first sets msg_entity to the source; sound plays the sound through the renamed builtin sound_apply, number 8, sets enemy_ to msg_entity and calls check_sound, and button_fire, multi_trigger and play_teleport set enemy_ to the player who caused the sound and call check_sound again. Below: check_sound does nothing unless the source is a player; otherwise, for each player on the list as listener, if the listener is not ignoring enemies, the source is already its enemy and not its look target, the two are under 1000 units apart and Visible_360 succeeds, the listener's look target becomes the source.](/figures/f18_hearing.svg)

*Code figure, an abstraction of `botai.qc` 65–99, `defs.qc` 1160, `buttons.qc` 43–46 and `triggers.qc` 26–29 and 232–235. `sound` and `check_sound` are Field's code; the functions in the dashed box are id's code as modified by Field.*

So hearing does less than one might expect. It never chooses an enemy, because the source must already be the listener's enemy, and it never works through a wall, because `Visible_360` must succeed (unless the look cheat is on). What it adds is direction. A bot whose enemy is not its goal sees only within its 120-degree cone at a think; a sound from that enemy within 1000 units turns the bot toward it from any direction at once. The new look target is read at the bot's next think by SetEnemy and SetMouse and by the fire think, which runs every `.firing_reflex` seconds (0.1 s at skill 100, [Table 1.6](01-one-server-frame.md#table-1-6)); Chapter 6 says what they do with it.

[Figure 3.6](#f19-perception) puts seeing and hearing side by side for one bot and four players, each of them the bot's enemy. Notice player B: outside the cone, yet a sound from it turns the bot at once. And player C, whom nothing perceives, can still be the one `BestEnemy` chooses.

###### Figure 3.6 — What a bot can see and hear, seen from above {#f19-perception}

![Top-down schematic to one scale. The bot faces right, with a 120-degree field of view and a dashed hearing circle of 1000 units. Player A, in the cone with a clear line and within 1000 units, is seen by both tests and heard. Player B, behind the bot with a clear line and within 1000 units, is seen by Visible_360, by Visible_infront only within 3 seconds of a sighting, and heard. Player C, in the cone behind a wall, is neither seen nor heard, but BestEnemy still knows its waypoint. Player D, with a clear line but outside the cone and beyond 1000 units, is seen like B but is too far to hear.](/figures/f19_perception.svg)

*Conceptual schematic drawn to one scale; the players' places are invented. `lookcheat` is off and no one carries the Ring of Shadows. The view shows the cone in yaw only; the code's cone limits pitch too. "Heard" means that a sound from that player turns the bot toward it.*

Three of id's functions make a sound on behalf of a player and call `check_sound` again with that player. `button_fire` and `multi_trigger` set `enemy_ = self.enemy`, the player who pressed the button or crossed the trigger, and `play_teleport` does the same for the teleport flash, whose `.enemy` is the player who teleported or respawned (`buttons.qc` 43–46, `triggers.qc` 26–29 and 232–235). The flash knows its player because Field gave id's `spawn_tfog` a second argument and the line `tfog.enemy = e` (`triggers.qc` 239–242); `teleport_touch` passes the teleporting player (337, 344) and `PutClientInServer` the respawning one (`client.qc` 667). The first `check_sound`, inside `sound`, finds a button or trigger as the source and does nothing.

`sound` overwrites the global `enemy_`. A sound played in the middle of another think's use of `enemy_` would change it; we did not check every caller for that.

[Table 3.8](#table-3-8) classifies the inputs of hearing.

###### Table 3.8 — Inputs of hearing {#table-3-8}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `check_sound` | hearing radius | tuned constant | 1000 units, straight line | comment "ear shot"; the figure none recoverable |
| `check_sound` | the source is a player and already the listener's enemy | general logic | | |
| `sound` and its 106 callers | `msg_entity` names the source | general logic | | |

## 3.7 Being hit {#sec-3-7}

*From `combat.qc`, `T_Damage()` (Field's code), the block that turns the victim.*

```c
        if (targ.look_object.firepower < attacker.firepower)
        {    // attacker must be FL_CLIENT
            targ.look_object = attacker;
            if (attacker.realteam != targ.realteam)
            {
                if (targ.goalentity == targ.enemy)
                    targ.goal_refresh_time = 0;
                targ.enemy_time = time + 1;
                targ.enemy = attacker;
            }
            else if (attacker != targ)
            {
                targ.enemy_time = time + 2.5;
                targ.friend = attacker;    // being shot by this friend
            }
```

This runs for every player that takes damage. `.firepower` is a rating of a player's weapons and ammunition that `UpdateWeapons` keeps ([§4.4](04-choosing-a-goal.md#sec-4-4)): 0 to 100, multiplied by 4 under quad damage, and a flat 100, or 800 with quad, in `deathmatch 4`. If the attacker's rating is higher than that of whatever the victim is looking at (a waypoint rates 0), the victim looks at the attacker. The test does not exclude the victim itself, so a bot caught by its own rocket's splash can make itself its look target; [§6.8](06-looking-and-firing.md#sec-6-8) follows what that does to its aim. An attacker on another team also becomes the enemy at once, held for one second, without any visibility test, and if the victim was hunting its old enemy, its goal is refreshed. A teammate who hurts the bot gets 2.5 seconds of attention as `.friend`. Field gives no reason for 1 or 2.5 seconds. Chapter 6 explains the rest of `T_Damage`.

[Figure 3.7](#f20-hit-turn) draws the block. Notice that the look target changes before any team test, which is why a teammate's shot, or the bot's own splash, still turns it.

###### Figure 3.7 — `T_Damage` turns a victim toward its attacker {#f20-hit-turn}

![Flow chart. If the attacker's .firepower is not above that of the victim's look target, nothing changes. Otherwise the attacker becomes the look target. An attacker on another team also becomes the enemy, held for 1 second, and the goal is refreshed if the goal was the old enemy. A teammate who is not the victim itself becomes .friend and holds the look for 2.5 seconds. If the attacker is the victim, as with its own splash, only the look target changes.](/figures/f20_hit_turn.svg)

*Code figure, an abstraction of `combat.qc` 144–158, a block that runs for every player that takes damage. `T_Damage` is Field's code.*

[Table 3.9](#table-3-9) classifies the inputs of a hit.

###### Table 3.9 — Inputs of a hit {#table-3-9}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `T_Damage` | attacker's `.firepower` above the look target's | general logic | | over Chapter 4's `UpdateWeapons` |
| `T_Damage` | hold after a hit by an enemy | tuned constant | 1 s | none recoverable |
| `T_Damage` | attention to a teammate who hit the bot | tuned constant | 2.5 s | none recoverable |

## 3.8 The dm6 duel: the bot notices its opponent {#sec-3-8}

The running example is a hand trace under stated assumptions, not a recorded game. About 0.2 seconds after its first think, the bot thinks with `AWARE_SURROUNDINGS` set for the first time ([§1.7](01-one-server-frame.md#sec-1-7)). Its first think cleared `.look_object`, and it has no enemy, so SetEnemy calls `BestEnemy`. The opponent is the only player with another `.realteam`. Its score is the route time from the bot's spawn waypoint to the opponent's last waypoint, at most 5 + `random()` seconds, plus the time back if the line between them is blocked. With one candidate the score does not matter: the opponent becomes `.enemy`, `.enemy_time` is one second ahead, and `.enemy_dist` is the smaller term times 160 (`sv_maxspeed` 320 × 0.5). This is the moment the bot first notices its opponent, and it has neither seen nor heard anything.

Later the opponent is the bot's goal, and the bot runs along marker m57 → m122 toward the opponent near marker m58. The opponent fires, about 415 units away. `W_Attack` sets `msg_entity` to the opponent and calls `sound`. `check_sound` finds that the bot is not ignoring enemies (the m57 → m122 link carries `HIGH_ENOUGH`, not `DIFFICULT`), that the opponent is its enemy and not its look target, and that 415 is under 1000. Under the example's assumption of a clear line, `Visible_360` succeeds and the bot's `.look_object` becomes the opponent. Because the opponent is also the goal, the next think's SetEnemy would have found it with `Visible_360` anyway; in the duel, hearing moves the bot's attention earlier by at most one think, about 0.2 seconds.

## 3.9 What noticing depends on {#sec-3-9}

The decisive inputs of this chapter are classified beside the code they belong to: the choice in [Table 3.4](#table-3-4), SetEnemy and SetMouse's switch in [Table 3.5](#table-3-5), seeing in [Table 3.6](#table-3-6), hearing in [Table 3.8](#table-3-8) and a hit in [Table 3.9](#table-3-9), each tuned constant with its value, unit and recoverable rationale. Together, at default settings, they hold 1 row of map data, 9 tuned constants, 2 derived constants, 0 skill settings and 12 rows of general logic, and 3 server-option rows.

The partition is the clearest of the book so far. Whom to fight is general logic over Chapter 2's tables, with one tuned cap. What the bot can perceive is general logic about lines and cones, shaped by a handful of tuned numbers (1000 units, 120 degrees, 3 seconds, 1 second), none explained. Map data enters only through two description bits that switch perception off. Skill enters nowhere.

## 3.10 Code named once {#sec-3-10}

`ResetItems` ([Chapter 1](01-one-server-frame.md#table-1-7)) releases other players' hold on a player who dies, kills itself or leaves. `RocketAlert` and `ExplodeAlert`, which make bots steer away from a rocket's path, are not perception of players and belong to Chapter 5. Field wraps `remove`, `sprint`, `bprint` and `stuffcmd` the same way as `sound`; none of those wrappers alerts a bot. The sixteen `sound` calls in Zoid's grappling hook (`hook.qc`) go through the wrapper like the rest, but the hook is outside this book.

## 3.11 In 0.13 {#sec-3-11}

In 0.13, Field's later test version, the text of `sound` and `check_sound` is unchanged but moved to `botenemy.qc`, with the same 1000-unit radius, and `BestEnemy` moves there too, keeping about 40% of its text. It now scores each candidate once in each direction, through a helper `BestEnemy_apply` that uses `sight_from_marker` and `SightMarker`, functions we did not read, and keeps the lower score instead of adding them; it adds `random()` to every score with no 5-second cap, and sets `.enemy_dist` to a distance between waypoints, 600 by default. `NonTeleport` is removed, and with it the look cheat: no 0.13 source file mentions `lookcheat`. `Visible_360` and `Visible_infront` (`botutil.qc` in 0.13) return their answer in a global, `enemy_visible`, trace from 32 units above the origin instead of 22, drop the 3-second memory, and test the cosine against 0.7071067, a 90-degree cone, under the same comment "120 degree fov". `check_sound` was not converted: it still tests the return value of `Visible_360`, which now returns nothing. With id's own compiler a function that returns nothing yields 0, so a sound would never turn a listener in 0.13; Field compiled 0.13 with Mr Elusive's `meqcc`, whose output we have not checked, so this is an inference. 0.13's copy of the hit block, `CheckCombatEnemy`, moves the test `attacker != targ` so that it also guards the look target, which the block in [§3.7](#sec-3-7) does not. Today's bots descend from 0.13 ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)), so their perception follows these rules, not the ones in this chapter.

## What this means in practice {#practical-meaning}

Hiding does not make the bot forget you, but it helps in two ways. The bot cannot turn its aim on you without a clear line, and a rival it could see becomes the likelier target.

Coming up behind it works only some of the time. The bot normally notices an enemy within a 120-degree view in front. It can turn on one in any direction, as long as the line is clear, if it is hunting that enemy, saw a player in the last three seconds or hears the enemy within 1000 units.

Once the bot can see its enemy, it stops looking for another. Standing closer will not draw it away from a friend. Hurting it can, if your weapons rate higher than those of the player it is looking at, and so can walking into its aim. On connections marked as difficult it goes further and ignores its enemies until the next waypoint, unless one hurts it or blocks its way.

If you write QuakeC, the place to change whom a bot fights is `BestEnemy`, with the switches in `T_Damage` and SetMouse beside it. The place to change what it perceives is `Visible_360`, `Visible_infront` and `check_sound`. None of these reads skill, so perception that depends on skill would be new code.

Porting the bot means porting the `sound` wrapper with it. In the Frogbot every sound call sets `msg_entity` and omits the entity argument, so a port either converts every sound call in the target mod the same way or loses hearing. The three places that credit a button, trigger or teleport sound to a player need the same two lines. A port that keeps `BestEnemy` also keeps its quiet advantage, the knowledge of every enemy's last waypoint, which a human player does not have.
