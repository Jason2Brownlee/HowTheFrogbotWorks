---
title: "Chapter 5: Following a route through the waypoints"
weight: 50
---

*Once it has a goal, how does the bot choose its next waypoint and the direction key to press?*

A Frogbot does not plan a route. Each time it reaches a waypoint it looks at the at most six links Field drew from that waypoint, scores each one, and walks toward the best until it reaches another waypoint, gives up after 5 seconds, or is turned aside. The score is mostly route time from Chapter 2's tables: a link that brings the bot closer to its goal earns a bonus that falls one point per second of total time, so the bot takes the quickest step, with its current direction of travel and a random number breaking near-ties. A link near a grenade or rocket about to explode, or near where the enemy's next rocket is predicted to land, loses its bonus. The hard links, jumps, ledges and the one door on dm6, are labeled by hand in the map file, and the label, copied into the bot's `.path_state`, changes how the bot looks, moves and jumps until the next waypoint. The direction key is whichever of eight arrows, taken relative to where the bot is looking, points nearest the next waypoint, after a sideways dodge when the enemy is aiming its way.

## 5.1 Where the step is taken {#sec-5-1}

The path step runs inside a bot's think, in two blocks of `FrameAI` that Field labels `// SetPath` and `// SetArrows`, after the enemy ([§3.4](03-noticing-an-enemy.md#sec-3-4)) and the goal ([§4.1](04-choosing-a-goal.md#sec-4-1)) are settled and before SetMouse aims.

*From `botai.qc`, `FrameAI()` (Field's code), the SetPath block.*

```c
                    //
                    // SetPath
                    //

                        if (self.old_linked_marker != touch_marker_)
                            frogbot_marker_touch();
```

`touch_marker_` is the waypoint the bot touched most recently and `.old_linked_marker` the waypoint at which the bot last chose a link. So the bot takes a path step at the first think after it reaches a new waypoint, at most once per think, that is about every 0.2 seconds. Between steps the SetArrows block runs on every think and turns the chosen link into a key.

A *marker*, as in Chapter 2, is an entity with the flag `FL_MARKER`: a waypoint from the map file, a spawn spot, an item, a door or a teleporter. A *link* is one of a marker's fields `.P0` to `.P5`, and its *description* the matching `.D0` to `.D5` ([§2.2](02-the-waypoint-graph.md#sec-2-2)).

[Figure 5.1](#f30) shows the four states. White rounded boxes are states and solid arrows are transitions (see the [diagram key](00-introduction.md#reading-the-code)).

###### Figure 5.1 — One path step {#f30}

![Following a link, new marker, link chosen and lost, with transitions for deferred touches, selection, key updates and timeout](/figures/f30_path_step.svg)

*Conceptual state diagram from FrameAI and frogbot_marker_touch; the detailed early returns are in §5.4.*

[Table 5.1](#table-5-1) locates the functions used at this stage.

###### Table 5.1 — Functions at this stage {#table-5-1}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `FrameAI`, the nearest-waypoint block | `botai.qc` 1821–1827 | every think of a listed player, bot or human, while it can take damage | think pass | Field's code | [§5.3](#sec-5-3) |
| `FrameAI`, the SetPath block | `botai.qc` 1913–1918 | `StartFrame` ([§1.4](01-one-server-frame.md#sec-1-4)); a bot's think with `AWARE_SURROUNDINGS` | think pass | Field's code | [§5.1](#sec-5-1) |
| `FrameAI`, the SetArrows block, with dodging | `botai.qc` 1920–1997 | as SetPath | think pass | Field's code | [§5.8](#sec-5-8) |

*`EvalLook` and `BestLook`, which the step calls when the chosen link has no description, are Chapter 6's. `NewVelocityForArrow`, which turns a hazard's arrow into velocity, is Chapter 8's.*

## 5.2 What the step reads {#sec-5-2}

[Table 5.2](#table-5-2) lists the fields and globals of the step. The think copies a bot's fields into globals with a trailing underscore at the start of each think (`botai.qc` 1837–1844), so `touch_marker_` is `self.touch_marker` and so on.

###### Table 5.2 — Fields and globals of this chapter {#table-5-2}

| Name | Kind | Meaning | Set by | Read by |
|---|---|---|---|---|
| `.touch_marker`, `touch_marker_` | entity | the waypoint the bot is at | `check_marker`; `LocateMarker` after 5 s without a touch; `teleport_touch`; `PutClientInServer` (the spawn spot) | SetPath, `frogbot_marker_touch`, `BestEnemy`, `UpdateGoal` |
| `.touch_distance`, `.touch_marker_time` | number | nearest touch this frame; when to give up and locate | `check_marker`; reset each frame by `PlayerPreThink_apply` (`client.qc` 1061) | `check_marker`, `FrameAI` 1823 |
| `.linked_marker`, `linked_marker_` | entity | the waypoint the bot walks toward | `frogbot_marker_touch`, SetArrows, `teleport_touch`, backpack touches | SetArrows, `BestLook`, `AvoidHazards` |
| `.old_linked_marker` | entity | the waypoint at which the bot last chose | `frogbot_marker_touch`; cleared when lost | SetPath, `frogbot_marker_touch` |
| `.linked_marker_time` | time | when to give up on the linked waypoint | `frogbot_marker_touch` (5 s or 0.3 s); SetArrows | SetArrows |
| `.path_state` | bits | the chosen link's description, plus `DIFFICULT` or `DM6_DOOR` set at run time | `frogbot_marker_touch`, SetArrows, SetMouse; cleared at a spawn and by `armor_touch` | SetArrows, `AvoidHazards`, `VelocityForArrow`, SetMouse, `SetFireButton`, `SelectWeapon` |

## 5.3 Knowing where it is {#sec-5-3}

[Table 5.3](#table-5-6) locates the functions used at this stage.

###### Table 5.3 — Functions at this stage {#table-5-6}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `LocateMarker` | `marker.qc` 82–110 | `FrameAI` 1825 and 1994; `teleport_touch`; the dropped-item functions in `items.qc` (`InitDynamicItem`, `LocateDynamicItem`, `BackpackTouch`; `RuneTouch` in the rune mode) | think pass; at a touch | Field's code | [§5.3](#sec-5-3) |
| `marker_touch` | `marker.qc` 68–73 | the engine, when a player's box overlaps a placed waypoint, a spawn spot or a teleport destination, or touches a door with health or a name, such as the dm6 door (`doors.qc` 440–448) | engine physics, on frames with `marker_time` | Field's code | [§5.3](#sec-5-3) |
| `check_marker` | `marker.qc` 44–60 | `marker_touch`; the touch functions of items, buttons, secret doors, lifts, trains and teleporters | engine physics, on frames with `marker_time` | Field's code | [§5.3](#sec-5-3) |

A bot knows where it is only by touching markers. A placed waypoint is a trigger 160 units square and 56 high ([§2.3](02-the-waypoint-graph.md#sec-2-3)), so the bot touches it well before it stands on the point. When the engine moves a player and the player's box overlaps a marker, the engine calls the marker's touch function. For a placed waypoint, a spawn spot, a teleport destination and a door with health or a name, such as the dm6 door, that is `marker_touch`, which calls `check_marker` only on frames when `marker_time` is true, every 0.1 seconds ([§1.3](01-one-server-frame.md#sec-1-3)). Items, buttons, secret doors, lifts, trains and teleporters call `check_marker` from their own touch functions under the same test.

*From `marker.qc`, `check_marker()` (Field's code).*

```c
void() check_marker =
{
    if (random() < 0.25)
    {
        self.touchPlayer = other;
        self.touchPlayerTime = time + 2.5;
    }

    distance = vlen(self.absmin + self.view_ofs - other.origin);
    if (distance < other.touch_distance)
    {
        other.touch_distance = distance;
        other.touch_marker = self;
        other.Z_ = self.Z_;
        other.touch_marker_time = time + 5;
    }
};
```

The first four lines record who last touched the marker, for the teamplay test of Chapter 4. The rest keeps, for the touching player `other`, the nearest of the markers it overlaps on this frame. `PlayerPreThink_apply` resets `.touch_distance` to 1,000,000 on every frame (`client.qc` 1061), so on a `marker_time` frame the nearest overlapping marker wins. The bot's zone follows its touch marker, and `.touch_marker_time` is pushed 5 seconds ahead.

If 5 seconds pass with no touch, the nearest-waypoint block of `FrameAI` (1821–1827) asks `LocateMarker` where the bot is. The same function serves the "lost way" branch of SetArrows ([§5.8](#sec-5-8)).

*From `marker.qc`, `LocateMarker()` (Field's code).*

```c
entity(vector org) LocateMarker =
{
    shortest_distance = 1000000;
    closest_marker = world;

    marker_ = findradius(org, 1000);
    while (marker_)
    {
        if (marker_.flags & FL_MARKER)
        {
            if (marker_.classname != "trigger_teleport")
            {
                marker_pos = marker_.absmin + marker_.view_ofs;
                distance = vlen(marker_pos - org);
                traceline(org, marker_pos, TRUE, world);
                if (trace_fraction != 1)
                    distance = distance + 1000;
                if (distance < shortest_distance)
                {
                    shortest_distance = distance;
                    closest_marker = marker_;
                }
            }
        }
        marker_ = marker_.chain;
    }

    return closest_marker;
};
```

The search covers markers within 1000 units, skips teleporter triggers, whose one link leads away through the teleporter, and prefers a marker in line of sight by charging 1000 units for a blocked one. The trace ignores monsters and players (`TRUE`). Both 1000s are tuned constants and the code gives no reason for them. A bot farther than 1000 units from every marker gets `world` back; Field's comment after the call says only `assertion: self.touch_marker != world`.

## 5.4 When a touch starts a new step {#sec-5-4}

[Table 5.4](#table-5-7) locates the functions used at this stage.

###### Table 5.4 — Functions at this stage {#table-5-7}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `frogbot_marker_touch` | `botai.qc` 901–1099 | the SetPath block | think pass | Field's code | [§5.4](#sec-5-4) |
| `ExistsPath` | `marker.qc` 222–237 | `frogbot_marker_touch` | think pass | Field's code ([§2.1](02-the-waypoint-graph.md#sec-2-1)) | [§5.4](#sec-5-4) |

`frogbot_marker_touch` first decides whether the waypoint it has reached calls for a new choice at all.

*From `botai.qc`, `frogbot_marker_touch()` (Field's code), the opening.*

```c
void() frogbot_marker_touch =
{
    if (self.path_state & WAIT_GROUND)
    if (self.waterlevel <= 1)
    if (!(self.flags & FL_ONGROUND))
        return;

    goalentity_marker = goalentity_.touch_marker;

    if (linked_marker_ == touch_marker_)
    {
        if (goalentity_ == touch_marker_)
        {
            if (!touch_marker_.nextthink)
            // item hasn't been touched yet
                return;
        }
        else if (goalentity_marker == touch_marker_)
        {
            if (goalentity_.classname == "dynamic_item")
            {
                linked_marker_ = self.linked_marker = goalentity_;
                self.linked_marker_time = time + 5;
                self.old_linked_marker = touch_marker_;
                return;
            }
        }
    }
    else
    {
        from_marker = self.old_linked_marker;
        to_marker = touch_marker_;
        if (ExistsPath())
        {
            from_marker = touch_marker_;
            to_marker = linked_marker_;
            if (ExistsPath())
                return;    // intermediate marker
        }

        self.state = self.state & NOT_HURT_SELF;
    }
```

Four cases end the step early.

- **`WAIT_GROUND`.** If the link the bot is following carries `WAIT_GROUND` and the bot is in the air and not swimming (`.waterlevel` at most 1, feet only), the touch is ignored. `.old_linked_marker` is not updated, so the next think tries again, and the touch counts when the bot lands. Field's comment on the constant is "when to register touch". Without it, a bot jumping toward a ledge would choose its next link from mid-air, at the waypoint it brushed on the way up.
- **The goal item is here and not yet taken.** If the touched marker is the one the bot was heading for, or chose to stay at, and it is the goal item itself, and the item has no pending respawn think (`.nextthink` is 0, so it is present), the bot keeps walking into it. `.old_linked_marker` is not updated, so the test repeats at each think until the item is taken.
- **A dropped backpack is here.** If the touched marker is the one the bot was heading for, or chose to stay at, and the goal is a `dynamic_item` whose waypoint is this marker, the bot's linked marker becomes the backpack itself for 5 seconds, so it walks to the backpack's position rather than the waypoint's.
- **An intermediate marker.** If the bot has touched a marker other than the one it was heading for, and that marker is linked from the last decision point and links on to the target, it is on the way, and the bot keeps going.

Any other new touch, including the normal case of arriving at the linked marker, falls through to scoring. A touch that is not on the way also clears `HURT_SELF`, which Chapter 6 reads.

## 5.5 Scoring the links: `EvalPath` {#sec-5-5}

[Table 5.5](#table-5-12) lists the related state.

###### Table 5.5 — State read at this stage {#table-5-12}

| Name | Kind | Meaning | Set by | Read by |
|---|---|---|---|---|
| `.goalentity`, `goalentity_`; `goalentity_marker` | entity | the goal (Chapter 4) and its waypoint | `UpdateGoal`; `frogbot_marker_touch` 908 | `frogbot_marker_touch`, `EvalPath` |
| `.goal_respawn_time` | time | when the goal will be there | `UpdateGoal` 536 | `frogbot_marker_touch` 984–986 |
| `.lookahead_time`, `lookahead_time_` | seconds | skill setting, 5 to 30 s ([Table 1.6](01-one-server-frame.md#table-1-6)) | `SetAttribs` | `EvalPath` 880 |
| `.arrow_time` on a marker | time | the marker is dangerous until then | `ExplodeAlert`; `teleport_touch` | `EvalPath` 848 |
| `rocket_alert`, `rocket_endpos` | flag, point | where the enemy's next rocket would land | `frogbot_marker_touch` 952–973 | `EvalPath` 855–863 |

[Table 5.6](#table-5-8) locates the functions used at this stage.

###### Table 5.6 — Functions at this stage {#table-5-8}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `EvalPath` | `botai.qc` 812–893 | `frogbot_marker_touch`, up to seven times per step | think pass | Field's code | [§5.5](#sec-5-5) |
| `.zone_marker`, `.sub_arrival_time` | `marker.qc` | `frogbot_marker_touch`, `EvalPath` | think pass | Field's code ([§2.7](02-the-waypoint-graph.md#sec-2-7)) | [§5.5](#sec-5-5) |

`frogbot_marker_touch` prepares the comparison once and then calls `EvalPath` for each candidate: the current marker itself (the option to stay), then `.P0` to `.P5` in order.

*From `botai.qc`, `frogbot_marker_touch()` (Field's code), the route-time set-up and the first two candidates.*

```c
    if (goalentity_marker)
    {
        from_marker = touch_marker_;
        goalentity_marker.zone_marker();
        goalentity_marker.sub_arrival_time();
        current_goal_time = traveltime;
        current_goal_time_125 = current_goal_time + 1.25;
        if (current_goal_time < 2.5)
            goal_late_time = (self.goal_respawn_time - (random() * 5)) - time;
        else
            goal_late_time = (self.goal_respawn_time - (random() * 10))- time;


        from_marker = touch_marker_;
        if (from_marker)
        {
            description = 0;
            path_time = 0;
            EvalPath();
        }
    }

    from_marker = touch_marker_.P0;
    if (from_marker)
    {
        description = touch_marker_.D0;
        path_time = touch_marker_.P0_time;
        EvalPath();
    }
```

`current_goal_time` is the route time from here to the goal's waypoint, read from Chapter 2's tables through `.zone_marker` and `.sub_arrival_time` ([§2.7](02-the-waypoint-graph.md#sec-2-7)), in seconds. For some pairs of markers in one zone the tables read 1000 although a route exists (§2.7), and a candidate scored from such a marker is then way off track. `goal_late_time` is how many seconds the bot may take and still not be early: the time until the goal is there, less a random margin of up to 5 seconds when the goal is within 2.5 seconds, or up to 10 seconds otherwise. For a player goal the bot's `.goal_respawn_time` is the time of the choice, so `goal_late_time` is negative. For an item that is present it can lie ahead of the choice by up to the route time times the bot's prediction error ([§4.5](04-choosing-a-goal.md#sec-4-5)), so at low skill `goal_late_time` can be positive, but it stays below the route time at the choice. The "stay" candidate has description 0 and link time 0. The other candidates carry their link's description and the link time `TravelTime` computed at load. The remaining five links are evaluated the same way (lines 1006–1044). With no goal, only the six links are scored.

`EvalPath` first applies the tests that refuse a link or change what it is scored from.

*From `botai.qc`, `EvalPath()` (Field's code), the tests.*

```c
void() EvalPath =
{
    if (from_marker == dm6_door)
    {
        if (!dm6_door.takedamage)
            return;    // door open
    }

    test_marker = from_marker;

    marker_pos = from_marker.absmin + from_marker.view_ofs;

    if (description)
    {
        if (description & DM6_DOOR)
        {
            if (dm6_door.origin_x > -64)
                return;    // door not open enough
        }

        if (description & HIGH_ENOUGH)
        {
            if ((self.origin_z + 18) < (touch_marker_.absmin_z + touch_marker_.view_ofs_z))
                return;
        }

        if (description & LOOKAHEAD)
        {    // look ahead unless testing goalentity_marker
            if (from_marker != goalentity_marker)
                from_marker = from_marker.P0;
        }
    }
```

The door marker m41 on dm6 is refused while the door is open. The door is an entity that moves, and its marker point moves with it (`.absmin` follows the door), so we infer that an open door's marker no longer stands where a bot could walk; the code says only "door open". A link with `DM6_DOOR` is refused until the door's `origin_x` has fallen to −64 or below, "door not open enough". A door's origin starts at 0, so we infer that the dm6 door opens toward −x and the test asks for 64 units of travel. The value belongs to dm6's geometry, which makes it map data written into general code. On dm4 and ztndm3 `dm6_door` is `world`, which `EvalPath` is never asked to score, and no link carries `DM6_DOOR`, so neither test fires.

A link with `HIGH_ENOUGH` is refused while the bot's origin is more than 18 units below the point of the marker it is touching. We infer the purpose: a bot that reaches a marker's box from below, on a stair or in mid-jump, is not yet on that marker's level, and a link that starts from that level would mislead it. We also infer that 18 is the engine's step height, the largest rise a player climbs without jumping. The code gives no reason for either.

A link with `LOOKAHEAD` is scored from its target's own `.P0`, "look ahead to .P0", unless the target is the goal's waypoint. Note that `test_marker` and `marker_pos` were set before the swap, so the bot still walks to the link's target, and the direction term below still uses that target. Only the explosion-alert test, which reads `.arrow_time`, and the route time move one marker ahead; the test against a predicted rocket uses `marker_pos`, the target's point.

*From `botai.qc`, `EvalPath()` (Field's code), direction, noise and danger.*

```c
    same_dir = self_dir * normalize(marker_pos - origin_);
    path_score = same_dir + random();

    if (time < from_marker.arrow_time)
    {
        avoid = TRUE;
    }
    else
    {
        avoid = FALSE;
        if (rocket_alert)
        {
            if (vlen(marker_pos - rocket_endpos) < 200)
            {
                traceline(rocket_endpos, marker_pos, TRUE, self);
                if (trace_fraction == 1)
                    avoid = TRUE;
            }
        }
    }

    if (avoid)
    {
        path_score = path_score - 2.5;
    }
```

*From `botai.qc`, `EvalPath()` (Field's code), route time and the choice.*

```c
    else
    {
        if (goalentity_marker)
        {
            goalentity_marker.zone_marker();
            goalentity_marker.sub_arrival_time();
            total_goal_time = path_time + traveltime;
            if (total_goal_time > goal_late_time)
            {
                if (traveltime < current_goal_time)    // improve position
                    path_score = path_score + lookahead_time_ - total_goal_time;
                else if (total_goal_time > current_goal_time_125) // don't go way off track
                    path_score = path_score - total_goal_time;
            }
        }
    }

    if (path_score > best_score)
    {
        best_score = path_score;
        linked_marker_ = test_marker;
        new_path_state = description;
    }
```

[Figure 5.2](#f31) separates the two marker references. Teal rounded boxes are Field's code, square boxes are data and dashed arrows show data passing to its reader (see the [key](00-introduction.md#reading-the-code)).

###### Figure 5.2 — What LOOKAHEAD changes {#f31}

![The original target supplies direction and rocket distance; its P0 supplies the alert and route lookup when LOOKAHEAD applies](/figures/f31_path_detail.svg)

*Conceptual data flow from EvalPath; the winning target is committed only if its score beats the previous best.*

`from_marker` is a global entity reference, not a copy of the waypoint entity. Assigning its `.P0` to it changes which entity the subsequent reads address, without changing the map or the saved `test_marker`. The route lookup functions are entity fields holding function references; their result is communicated through the global `traveltime`, not a return value.

The score has three parts. In words:

1. **Direction and noise.** `same_dir` is the cosine between the bot's current velocity and the direction to the link's target, from −1 to 1; a bot standing still has a zero velocity, and the term is 0. To it is added `random()`, from 0 to 1. Both weights are 1, and the code gives no reason for either.
2. **Danger.** If the scored marker is under an explosion alert (`.arrow_time` in the future, [§5.6](#sec-5-6)), or lies within 200 units of the predicted landing point of the enemy's next rocket and in line of sight of it, the link loses 2.5 points and is not given the route-time terms at all.
3. **Route time.** Otherwise, with *l* the link's time, *T* the route time from the scored marker to the goal's waypoint, *C* = `current_goal_time` and *L* = `lookahead_time_`, the total is *l* + *T*, and:

| Case | Condition | Term added |
|---|---|---|
| early | total ≤ `goal_late_time` | none |
| improves position | *T* < *C* | *L* − total |
| way off track | *T* ≥ *C* and total > *C* + 1.25 | − total |
| neither | *T* ≥ *C* and total ≤ *C* + 1.25 | none |

*All times in seconds. "Improves position" and "way off track" are Field's comments.*

The highest score wins, and the description of the winning link becomes the new path state.

Three consequences follow from the arithmetic, and none is stated in a comment.

**The bot takes the quickest step, roughly.** Among links that improve its position, *L* is common to all, so the difference in score is the difference in total time plus the difference in direction and noise. Direction and noise together span up to 3 points, so a link up to 3 seconds slower can win if it continues the bot's motion and draws well, and noise alone can reverse the order of links less than 1 second apart. Of two improving links in equally good directions, the one that is *d* seconds quicker wins with probability $1 - (1-d)^2/2$: 72% at a quarter of a second, 87.5% at half a second, and always from 1 second up. Going straight on is worth 1 second against a right-angle turn, so a straight link that is 1 second slower wins half the time. These figures follow from the two uniform draws; how often such near ties arise in play is not measured. *L*, which skill sets between 5 and 30 seconds, matters only against links that do not improve: an improving link with total *t* beats a sideways one when *L* − *t* exceeds their difference in direction and noise, and so always when *L* − *t* is 3 or more. Chapter 4's score keeps the goal's route time below *L* when the goal is chosen ([§4.5](04-choosing-a-goal.md#sec-4-5)), so the bonus is positive at the first step. A skill-0 bot with *L* = 5 and a goal 4 seconds away has a bonus of about 1 and wanders more.

**Danger is strong.** A dangerous link scores between −3.5 and −0.5: −2.5 plus direction and noise, which run from −1 to 2. An improving safe link scores *L* − *t* plus the same −1 to 2, which is far higher whenever the goal is more than a few seconds inside the horizon. So in practice a bot avoids a dangerous link whenever any safe link improves its position. A safe candidate with no route term, staying put included, scores −1 to 2 and loses to a dangerous one only on a poor draw, since the two ranges overlap only between −1 and −0.5; a link way off track with a total above 5.5 seconds always scores lower. A bot takes a dangerous link mainly when every alternative is also dangerous or far off track.

**A bot that would be early dawdles.** When the goal is an item that is not yet there and every total is within `goal_late_time`, no route-time term applies, and the choice is direction and noise alone, among the links and staying put. The bot drifts near its goal and starts to hurry when the remaining wait, less the random margin, falls below its route time. We infer that the margin keeps a bot from arriving exactly at the respawn every time; the figures 5, 10 and 2.5 have no recorded rationale.

`LOOKAHEAD` has a side effect. The total of a `LOOKAHEAD` link is the time of the first link plus the route time from the marker after the target, so the time of the second link is left out. On the running example's route the link m121 → m57 is scored as 0.3643 s plus m122's route time, 0.5190 s less than the true route through m57 ([Table 2.7](02-the-waypoint-graph.md#table-2-7)). Against another improving link in an equally good direction, that discount turns even odds into 88%. The map files suggest what the bit is for. Of the 28 `LOOKAHEAD` links on the three maps, 26 lead to a marker whose `.P0` goes to one of the map's own entities that has a single link, the pattern [§2.7](02-the-waypoint-graph.md#sec-2-7) reads as a teleporter trigger; only dm6's m41 → m121 and m121 → m57 lead toward a ledge. We infer that `LOOKAHEAD` mostly marks the approach to a teleporter, so that the bot judges the approach by the teleporter itself: by its route time through the destination, and by its `.arrow_time`, which `ExplodeAlert` sets when the destination is under a blast and `teleport_touch` sets for 0.5 seconds after each use ([§5.6](#sec-5-6)). Without the bit those dangers would count only once the bot stood in front of the teleporter, and the time left out is then only the short step into the trigger. The stored files do not name the entities, so the teleporters are not confirmed, and the code gives no reason for either use.

## 5.6 Danger from explosions and teleporters {#sec-5-6}

[Table 5.7](#table-5-9) locates the functions used at this stage.

###### Table 5.7 — Functions at this stage {#table-5-9}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `ExplodeAlert` | `botai.qc` 1600–1629 | `GrenadeAlert1`, `GrenadeAlert2`, `RocketAlert` | a projectile's think | Field's code | [§5.6](#sec-5-6) |
| `GrenadeAlert1`, `GrenadeAlert2` | `botai.qc` 1638–1643, 1631–1636 | a grenade's think 1 s after launch (`W_Attack`, `weapons.qc` 1120–1122), then 0.75 s later | a projectile's think | Field's code | [§5.6](#sec-5-6) |
| `RocketAlert` | `botai.qc` 1645–1654 | a rocket's think from launch, every 0.5 s (`W_Attack`, `weapons.qc` 1181–1183) | a projectile's think | Field's code | [§5.6](#sec-5-6) |
| `teleport_touch` | `triggers.qc` 322–391 | the engine, when a player touches a teleporter | engine physics | Field's code; it replaces id's function and keeps 45% of id's tokens | [§5.6](#sec-5-6) |

Two mechanisms put the danger into the score, one in the projectiles and one in the step itself.

*From `botai.qc`, `ExplodeAlert()` (Field's code).*

```c
void(vector org) ExplodeAlert =
{
    grenade_marker = findradius(org, 200);

    while (grenade_marker)
    {
        if (grenade_marker.flags & FL_MARKER)
        {
            traceline(org, grenade_marker.absmin + grenade_marker.view_ofs, TRUE, grenade_marker);
            if (trace_fraction == 1)
            {
                if (grenade_marker.arrow_time < nextthink_)
                    grenade_marker.arrow_time = nextthink_;

                test_enemy = first_teleport;
                while (test_enemy)
                {
                    if (test_enemy.enemy == grenade_marker)
                    {
                        if (test_enemy.arrow_time < nextthink_)
                            test_enemy.arrow_time = nextthink_;
                    }
                    test_enemy = test_enemy.next;
                }
            }
        }

        grenade_marker = grenade_marker.chain;
    }
};
```

*From `botai.qc`, `GrenadeAlert2()`, `GrenadeAlert1()` and `RocketAlert()` (Field's code).*

```c
void() GrenadeAlert2 =
{
    nextthink_ = self.nextthink = self.frogbot_nextthink;
    self.think = GrenadeExplode;
    ExplodeAlert(self.origin);
};

void() GrenadeAlert1 =
{
    nextthink_ = self.nextthink = time + 0.75;
    self.think = GrenadeAlert2;
    ExplodeAlert(self.origin);
};

void() RocketAlert =
{
    nextthink_ = self.nextthink = time + 0.5;
    if (nextthink_ >= self.frogbot_nextthink)
        self.think = Missile_Remove;

    src = self.origin;
    traceline(src, src + (self.velocity * 600), TRUE, self.owner);
    ExplodeAlert(trace_endpos);
};
```

`ExplodeAlert` marks every marker within 200 units of a point and in line of sight of it, ignoring players, as dangerous until the projectile's next think, `nextthink_`. It also marks every teleporter whose destination (`.enemy`) is such a marker, so a bot will not step into a teleporter that leads into the blast. A grenade's first think comes 1 second after launch (`W_Attack`, `weapons.qc` 1120), when `GrenadeAlert1` marks the markers around the grenade's position for 0.75 seconds; `GrenadeAlert2` then marks them again until the explosion, which `W_Attack` schedules 2.5 seconds after launch, id's fuse. So a grenade is dangerous to the route only during its last 1.5 seconds, and only around where it was at 1 and 1.75 seconds. A grenade that hits a player explodes at once (`GrenadeTouch`, `weapons.qc` 612–619): in its first second that is before any alert, and later the alert already set outlasts the blast. A rocket thinks on the next frame (its `nextthink` of 0.001 is a time already past) and then every 0.5 seconds. Each time it traces along its velocity scaled by 600, which at id's rocket speed of 1000 units per second reaches any wall on the map, and marks the markers around the point of impact for the next 0.5 seconds. After 5 seconds, id's rocket lifetime, it removes itself.

The radius of 200 units is larger than the 160 units (120 + 40) within which `T_RadiusDamage` looks for victims of a rocket or grenade (`combat.qc` 251), but the code gives no reason for it, nor for the 1 and 0.75 seconds. The penalty is applied only at the moment of a path step. A bot that chose a link before the alert keeps walking it.

`teleport_touch`, Field's replacement of id's teleporter, uses the same field for a different danger. When a player teleports, the teleporter's own `.arrow_time` is pushed 0.5 seconds ahead, "avoid telefrag", so other bots do not choose it while the destination may still be occupied. It also sends every bot whose linked marker was this teleporter back to `LocateMarker`, sets the teleported player's touch marker to the destination, and keeps id's fog and telefrag box (`spawn_tfog`, `spawn_tdeath`).

The second mechanism predicts a rocket that has not been fired.

*From `botai.qc`, `frogbot_marker_touch()` (Field's code), the rocket prediction.*

```c
    self_dir = normalize(self.velocity);

    rocket_alert = FALSE;
    if (enemy_.items & IT_ROCKET_LAUNCHER)
    {
        if (enemy_.attack_finished <= time + 0.2)
        {
            if (enemy_.ammo_rockets)
            {
                if (random() < 0.5)
                {
                    src = enemy_.origin + '0 0 16';
                    traceline(src, origin_, TRUE, self);
                    if (trace_fraction != 1)
                    {
                        rocket_alert = TRUE;
                        makevectors(enemy_.v_angle);
                        traceline(src, src + (v_forward * 500), TRUE, self);
                        rocket_endpos = trace_endpos;
                    }
                }
            }
        }
    }
```

If the bot's enemy holds a loaded rocket launcher and can fire within 0.2 seconds, then on half of the steps, and only if the line from 16 units above the enemy's origin to the bot is blocked, the step traces 500 units along the enemy's view and takes the end as `rocket_endpos`. `EvalPath` then avoids markers within 200 units of that point and in its line of sight. The condition that the enemy cannot see the bot is the decisive one. We infer that it models an enemy firing at a corner or a doorway the bot is about to pass, rather than at the bot; the code says nothing. `self_dir`, the bot's direction of travel used by the direction term, is also set here. The probability 0.5, the 0.2 seconds, the 16 units and the 500 units are tuned constants without a recorded rationale.

## 5.7 Committing to a link {#sec-5-7}

After the seven candidates, the step writes its result.

*From `botai.qc`, `frogbot_marker_touch()` (Field's code), the result.*

```c
    self.linked_marker = linked_marker_;
    self.path_state = new_path_state;

    if (touch_marker_ == linked_marker_)
        self.linked_marker_time = time + 0.3;
    else
        self.linked_marker_time = time + 5;

```

The whole description of the chosen link becomes `.path_state`, not only the bits that something reads. The bot then has 5 seconds to reach the linked marker, or 0.3 seconds if it chose to stay where it is, after which SetArrows calls it lost and starts again ([§5.8](#sec-5-8)). Both times are tuned constants without a recorded rationale. If no candidate scores, `linked_marker_` keeps the linked marker the bot already had and `.path_state` takes `new_path_state`, a global that still holds the description chosen by the last step of any bot. That needs a bot with no goal, because staying is a candidate only with a goal, at a marker without links or with every link refused. Each map has one map entity without links (dm4 m50, dm6 m50, ztndm3 m2). A bot whose touch marker is the world entity after the spawn fallback ([§1.5](01-one-server-frame.md#sec-1-5)) would reach the same case, but `UpdateGoal` fails on the world's missing desire function first ([§4.3](04-choosing-a-goal.md#sec-4-3)).

*From `botai.qc`, `frogbot_marker_touch()` (Field's code), CheckTasks and the look target.*

```c
    if (goalentity_marker.Z_ == 1)    // task zone
    {
        if (touch_marker_.Z1_task & DM6_DOOR)
        {
            if (dm6_door.takedamage)
            {
                direction = normalize(dm6_door.absmin + dm6_door.view_ofs - origin_ - '0 0 40');
                src = origin_ + '0 0 16';

                traceline (src, src + direction*2048, FALSE, self);
                if (trace_ent == dm6_door)
                    self.path_state = self.path_state | DM6_DOOR;
            }
            else
                self.path_state = self.path_state - (self.path_state & DM6_DOOR);
        }
    }


    self.state = self.state & NOT_NOTARGET_ENEMY;

    if (self.path_state)
    {
        if (self.path_state & DIFFICULT)
        {
            self.state = self.state | NOTARGET_ENEMY;
            look_object_ = linked_marker_;
            self.look_object = look_object_;
        }
        else if (self.path_state & DM6_DOOR)
        {
            self.state = self.state | NOTARGET_ENEMY;
            look_object_ = dm6_door;
            self.look_object = look_object_;
        }
    }
    else if (!look_object_.client_)
        BestLook();

    self.old_linked_marker = touch_marker_;
```

CheckTasks is the dm6 door task. When the goal's waypoint is in zone 1, behind the door, and the fastest route from here into zone 1 passes a `DM6_DOOR` link (the bit is in this marker's `.Z1_task`, which the loader ORs together along that route, [§B.4](appendix-b-waypoint-format.md#sec-b-4)), and the door can be shot (`.takedamage`, set while it is shut and again as soon as it starts to close), the step traces up to 2048 units from 16 units above the bot, parallel to the line from the bot's origin to a point 40 units below the door's marker point, so the trace passes 24 units below the marker point. If the trace hits the door, `DM6_DOOR` goes into `.path_state`, and Chapter 6's SetMouse, `SelectWeapon` and `SetFireButton` shoot the door open. When the door is open the bit is removed. The offsets 16 and 40 and the length 2048 are tuned. On dm4 and ztndm3 no goal is ever in a zone 1 with a `DM6_DOOR` task, because no link on those maps carries the bit ([Table B.2](appendix-b-waypoint-format.md#table-b-2)).

The last lines decide where the bot looks. With `DIFFICULT` the bot looks at the linked marker and sets `NOTARGET_ENEMY`, which switches off SetEnemy and hearing until the next step ([§3.4](03-noticing-an-enemy.md#sec-3-4)); with `DM6_DOOR` it looks at the door, also with `NOTARGET_ENEMY`. With a path state of 0 it calls `BestLook` (Chapter 6), unless it is already looking at a player. With any other non-zero path state it does neither, and keeps the look target it had. On dm6 that matters more than elsewhere: 168 of dm6's 446 links carry a description, 88 of them only the unnamed bits 1, 2 and 8, against 26 of 331 links on dm4 and 10 of 467 on ztndm3 ([Table B.3](appendix-b-waypoint-format.md#table-b-3)). So 62% of dm6's links let the bot pick a new place to look when it takes them, against 92% on dm4 and 98% on ztndm3. We have not measured how often a bot takes each link, nor whether a player would notice. A `DM6_DOOR` link from the file taken while the goal is outside zone 1 keeps its bit, because the door task runs only for a goal in zone 1, so the bot looks at the open door with `NOTARGET_ENEMY` until SetMouse, later in the same think, drops both ([§6.4](06-looking-and-firing.md#sec-6-4)); the door stays the look target until something replaces it. If the door has already started to close, SetMouse keeps the bit instead and aims at the door to shoot it, as in the door task.

## 5.8 Choosing the key {#sec-5-8}

[Table 5.8](#table-5-13) lists the related state.

###### Table 5.8 — State read at this stage {#table-5-13}

| Name | Kind | Meaning | Set by | Read by |
|---|---|---|---|---|
| `.arrow_time`, `.arrow_time2` on the bot | time | a hazard or turning rule has taken the key | `NewVelocityForArrow`, `AvoidEdge`, `RunAlongEdge` (Chapter 8); `PlayerPostThink_apply` 1365 | SetArrows 1924–1926 |
| `.dodge_amount` | factor | skill setting, skill × 0.01 | `SetAttribs` (`botimp.qc` 56) | SetArrows 1976–1978 |
| `.firepower` of the look target | rating | the enemy's weapon rating ([§4.4](04-choosing-a-goal.md#sec-4-4)) | `UpdateWeapons` | SetArrows 1976–1978 |
| `.obstruction_normal` | vector | the horizontal normal of a wall the bot is pressing against | `obstruction` (Chapter 7) | SetArrows 1973–1981 |
| `.arrow` | number | the key: one of eight arrows, or 0 | SetArrows; Chapters 7 and 8 | `VelocityForArrow` |

[Table 5.9](#table-5-10) locates the functions used at this stage.

###### Table 5.9 — Functions at this stage {#table-5-10}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `BestArrowForDirection` | `botutil.qc` 8–74 | the SetArrows block; also `AvoidHazards`, `RunAlongEdge` and `AvoidEdge` (Chapter 8) | think pass; pre-physics pass | Field's code | [§5.8](#sec-5-8) |

SetArrows runs on every think. It has three branches.

*From `botai.qc`, `FrameAI()` (Field's code), the SetArrows block: a hazard has the key, or the bot follows its link.*

```c
                        if (time < self.arrow_time)
                        {
                            if (time < self.arrow_time2)
                            {
                                if (self.path_state & DIFFICULT)
                                {
                                    if (random() < 0.5)
                                    {
                                        self.old_linked_marker = self.linked_marker = touch_marker_;
                                        self.path_state = 0;
                                        self.linked_marker_time = time + 0.3;
                                    }
                                }
                                else
                                    self.path_state = self.path_state | DIFFICULT;
                            }
                        }
                        else if (time < self.linked_marker_time)
                        {
                            makevectors(self.v_angle);

                            dir_move = normalize(linked_marker_.absmin + linked_marker_.view_ofs - origin_);

                            if (linked_marker_ == touch_marker_)
                            {
                                if (goalentity_ == touch_marker_)
                                {
                                    if (touch_marker_.nextthink)
                                    // item not spawned
                                        dir_move = '0 0 0';
                                }
                                else
                                    dir_move = '0 0 0';
                            }

```

**A hazard or a turn has the key.** While `.arrow_time` is in the future, something else chose `.arrow` within the last moment: `NewVelocityForArrow` holds a hazard's arrow for 0.15 seconds, and `PlayerPostThink_apply` releases the key whenever the bot turns faster than its `stop_turn_speed`, renewing `.arrow_time` one frame at a time (Chapters 6–8). SetArrows then leaves the key alone. If `.arrow_time2` is also in the future, which `AvoidEdge` and `RunAlongEdge` set when they turn the bot back from an edge (Chapter 8), the link is treated as hard: the first such think adds `DIFFICULT` to the path state, which stops the dodge and, once `.arrow_time2` has passed, allows the air turning of [§7.6](07-moving-like-a-player.md#sec-7-6). It does not move the look target or set `NOTARGET_ENEMY`, because only `frogbot_marker_touch` does that, from the chosen link. Each later such think, with probability 0.5, abandons the link, makes the current marker its target with path state 0 and replans 0.3 seconds later. If the edge keeps turning the bot back, it gives up on the link at the third such think on average, about 0.4 seconds after the first, or at the second if the link already carries `DIFFICULT` from the file. The probability is tuned and has no recorded rationale.

**Following a link.** Otherwise, until the link's time runs out, the desired direction `dir_move` is the unit vector from the bot to the linked marker's point. If the bot chose to stay, the direction is zero unless the marker is the goal item and the item is present, so a bot waiting for an item to respawn, or standing at its enemy's waypoint, presses no key except a dodge.

*From `botai.qc`, `FrameAI()` (Field's code), the SetArrows block: dodging, the key, and the lost way.*

```c
                            if (self.flags & FL_ONGROUND)
                            if (look_object_.client_)
                            if (!(self.path_state & DIFFICULT))
                            {
                                desired_yaw = vectoyaw(origin_ - look_object_.origin);
                                yawerror = desired_yaw - look_object_.v_angle_y;

                                if (yawerror >= 180)
                                    yawerror = yawerror - 360;
                                else if (yawerror < -180)
                                    yawerror = yawerror + 360;

                                if (fabs(yawerror) < 90)
                                {
                                    if (self.obstruction_normal == '0 0 0')
                                    {
                                        if (yawerror < 0)
                                            dir_move = dir_move - (random() * v_right * self.dodge_amount * look_object_.firepower * 0.01);
                                        else
                                            dir_move = dir_move + (random() * v_right * self.dodge_amount * look_object_.firepower * 0.01);
                                    }
                                    else
                                        dir_move = dir_move - (random() * self.obstruction_normal);
                                }
                            }

                            if (self.waterlevel <= 1)
                                dir_move_z = 0;
                            BestArrowForDirection();
                            self.arrow = best_arrow;
                        }
                        else
                        {
                        // lost way or pause finished
                            self.old_linked_marker = world;
                            linked_marker_ = self.linked_marker = LocateMarker(origin_);
                            self.linked_marker_time = time + 5;
                            self.path_state = 0;
                        }
```

**Dodging.** The bot dodges only on the ground, only when its look target is a player, and not on a `DIFFICULT` link. `desired_yaw` is the direction from the look target to the bot and `yawerror` its angle from the look target's own view, so the test `fabs(yawerror) < 90` asks whether the player is facing within 90 degrees of the bot. If so, a random sideways push is added along the bot's right-hand axis `v_right`, with size up to `dodge_amount` × firepower × 0.01. At skill 100 `dodge_amount` is 1 and an enemy with the maximal ordinary rating of 100 ([§4.4](04-choosing-a-goal.md#sec-4-4)) makes the push up to as long as the direction to the link. That turns the bot up to 45 degrees off the link when the link lies straight ahead of its view, and up to nearly 90 degrees when the link lies to one side, where a full push against that side cancels the direction and no key is pressed; at skill 0 there is no dodge at all. The sign moves the bot away from the side the player aims at, provided the bot is facing its look target; we infer this from the geometry, since the bot's `v_right` points to the player's left only while the two face each other. The scale 0.01 and the 90-degree cone are tuned constants without a recorded rationale. Dodging is skill setting times general logic over the enemy's weapons.

If the bot is pressing against a wall (`.obstruction_normal` non-zero, set by Chapter 7's `obstruction`), the dodge is replaced by a random push of up to one unit away from the wall. This side-step happens only inside the dodge test, so a bot pressing against a wall with nobody aiming at it does not side-step here; Chapter 8's `AvoidHazards` handles that case.

Out of water the vertical part is dropped, and `BestArrowForDirection` turns the direction into a key.

*From `botutil.qc`, `BestArrowForDirection()` (Field's code), the selection.*

```c
void() BestArrowForDirection =
{
    best_dotproduct = best_arrow = 0;

    test_forward = v_forward * dir_move;
    if (test_forward > best_dotproduct)
    {
        best_dotproduct = test_forward;
        best_arrow = FORWARD;
    }

    test_forward_left = normalize(v_forward - (v_right * 0.875)) * dir_move;
    if (test_forward_left > best_dotproduct)
    {
        best_dotproduct = test_forward_left;
        best_arrow = FORWARD_LEFT;
    }
// [lines omitted]
#ifdef QUAKE
    if (time >= self.teleport_time)
    {
#endif // QUAKE
        test_back = 0 - test_forward;
        if (test_back > best_dotproduct)
        {
            best_dotproduct = test_back;
            best_arrow = BACK;
        }
// [lines omitted]
#ifdef QUAKE
    }
#endif // QUAKE
};
```

The function compares `dir_move` with eight directions relative to where the bot is looking, `v_forward` and `v_right` from `makevectors(self.v_angle)`, and takes the arrow with the largest dot product, that is the smallest angle. The omitted lines test forward-right and right in the same way. Left reuses the right dot product with its sign changed, and back, back-left and back-right reuse the forward ones in the same way. If no direction has a positive dot product, as when `dir_move` is zero, `best_arrow` stays 0 and no key is pressed. The diagonals are `normalize(v_forward ± 0.875 v_right)`, 41.2 degrees off the forward axis. That is the same diagonal `VelocityForArrow` applies when the key is pressed (`botphys.qc` 180–193: 0.6585046 / 0.7525767 = 0.875), so the choice and the motion agree; the 0.875 itself is Chapter 7's to explain. The boundaries between arrows lie at 20.6, 65.6, 114.4 and 159.4 degrees, so the key's direction can be up to 24.4 degrees off the desired one. The next think, about 0.2 seconds later, chooses again. The key is relative to the view, so a bot that looks one way and runs another is simply strafing.

[Figure 5.3](#f32) illustrates the comparison for a horizontal desired vector 30 degrees to the right of the view.

###### Figure 5.3 — Choosing the nearest direction key {#f32}

![Eight view-relative arrows with a desired direction between forward and forward-right, closer to forward-right](/figures/f32_arrow_choice.svg)

*Exact illustrative horizontal comparison for a unit desired vector, using the 0.875 diagonal factor in botutil.qc; not a recorded move.*

The forward dot product is cos(30°) ≈ 0.866, the forward-right dot product is cos(41.2° − 30°) ≈ 0.981, and the right dot product is 0.500. Forward-right wins. This is a key choice, not a request to rotate the player by 30 degrees.

In the NetQuake build the three back arrows are offered only once `.teleport_time` has passed (lines 47–50 and 71–73); this mirrors the NetQuake engine, which ignores a backward move until `teleport_time`, a "hack to not let you back into teleporter" in its comment (id Software, 1999, WinQuake `sv_user.c` `SV_AirMove`), and `VelocityForArrow` drops the back key in the same case ([§7.5](07-moving-like-a-player.md#sec-7-5)).

**The lost way.** When `.linked_marker_time` runs out, the bot gives up the link: `.old_linked_marker` is cleared, the nearest marker in sight becomes the linked marker for 5 seconds, and the path state is cleared. The cleared `.old_linked_marker` makes the next think run a fresh step at whatever marker the bot is touching. The same branch ends a deliberate pause, after 0.3 seconds.

## 5.9 What each description bit changes {#sec-5-9}

The description bits are map data: Field typed each one into the map file for a particular link. [Table 5.10](#table-5-3) says what each changes, where, and how often each map uses it.

###### Table 5.10 — Description bits on the route, their effects and their counts {#table-5-3}

| Bit | Name | Effect while the bot follows such a link | Where | dm4 | dm6 | ztndm3 |
|---:|---|---|---|---:|---:|---:|
| 4 | `DIFFICULT` | look at the next marker; ignore enemies; no dodge; air turning (Chapter 7) | `frogbot_marker_touch` 1082–1087; SetArrows 1928, 1961; `VelocityForArrow` (`botphys.qc` 86) | 15 | 10 | 4 |
| 32 | `NO_LOOK` | none here; the link's target is never a place to look | `EvalLook` (Chapter 6) | 0 | 47 | 0 |
| 128 | `WAIT_GROUND` | the next touch counts only on the ground or swimming | `frogbot_marker_touch` 903–906 | 7 | 1 | 1 |
| 256 | `DM6_DOOR` | refused until the door has moved 64 units; at run time, the door task | `EvalPath` 826–830; `frogbot_marker_touch` 1061–1093; Chapter 6 | 0 | 5 | 0 |
| 512 | `SHORT_HAZARD` | none by value | none | 2 | 0 | 0 |
| 1024 | `JUMP_LEDGE` | press jump when the next marker is a reachable ledge | `AvoidHazards` (Chapter 8) | 4 | 6 | 3 |
| 2048 | `LOOKAHEAD` | scored by route time and danger from the target's `.P0`; omits the second link's time | `EvalPath` 838–842 | 9 | 15 | 4 |
| 8192 | `HIGH_ENOUGH` | refused while the bot is more than 18 units below the current marker | `EvalPath` 832–836 | 0 | 1 | 0 |
| 1, 2, 8 | none | none by value | none | 0 | 125, 19, 1 | 0 |
| any | | non-zero: keep the current look target instead of `BestLook` | `frogbot_marker_touch` 1080–1096 | 26 | 168 | 10 |

*Counts are links whose description has the bit; a link with several bits counts once in each row. The last row counts links with any description. From [Table B.2](appendix-b-waypoint-format.md#table-b-2), recounted by the project's waypoint parser.*

A missing or wrong bit shows up as a failure of the matching behavior, and the code cannot notice it. A ledge link without `JUMP_LEDGE` never jumps, so the bot runs into the wall below the ledge until SetArrows' 5-second timer sends it back to `LocateMarker`, which will usually choose the same link again. A link without `WAIT_GROUND` whose path brushes the next marker's box in mid-air lets the bot choose from the air and turn before it lands, which on a ledge can drop it back. A `DIFFICULT` link without the bit lets the bot turn toward an enemy and dodge during a jump. And a link onto a level that the bot reaches from below, without `HIGH_ENOUGH`, can send it on along the upper level before it is there.

## 5.10 Doors, teleporters and other movers on the route {#sec-5-10}

[Table 5.11](#table-5-14) lists the related state.

###### Table 5.11 — State read at this stage {#table-5-14}

| Name | Kind | Meaning | Set by | Read by |
|---|---|---|---|---|
| `dm6_door` | entity | the shootable door on dm6, marker m41; `world` elsewhere | the map file ([§B.6](appendix-b-waypoint-format.md#sec-b-6)) | `EvalPath`, `frogbot_marker_touch` |

[Table 5.12](#table-5-11) locates the functions used at this stage.

###### Table 5.12 — Functions at this stage {#table-5-11}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `door_killed`, `door_use`, `door_go_up`, `door_go_down` | `doors.qc` 174–180, 127–152, 81–99, 66–79 | `T_Damage` when the door's health runs out; the door's own thinks | at a hit; engine think | id's code as modified by Field | [§5.10](#sec-5-10) |
| `SUB_CalcMove`, `SUB_UseTargets` | `subs.qc` 46, 118 | `door_go_up`, `door_go_down` | engine think | id's code as modified by Field | [§5.10](#sec-5-10) |
| `spawn_tfog`, `spawn_tdeath` | `triggers.qc` | `teleport_touch`; `PutClientInServer` at every spawn | at a touch; at a spawn | id's code as modified by Field | [§5.6](#sec-5-6); the fog's sound in [§3.6](03-noticing-an-enemy.md#sec-3-6) |

A route on the three supported maps passes id's movers where the map has them, and the bot's step treats them as markers. Two kinds matter here, the dm6 door and teleporters.

The dm6 door, m41, is a shootable `func_door`: `map_dm6.qc` names it `dm6_door`, and its `.takedamage` is what `EvalPath` tests. When the bot shoots it, id's damage code calls `door_killed`, which restores the door's health, sets `.takedamage` to 0 and calls `door_use`. `door_use` runs `door_go_up` on the door and every door linked to it, and `door_go_up` starts the move with `SUB_CalcMove` and fires the door's targets with `SUB_UseTargets`. After its wait at the top, `door_go_down` closes it and, because the door has a `max_health`, sets `.takedamage` again. `door_use` matches id's `door_use` at only 24% because Field moved the body of id's `door_fire` into it; the other three keep 84% to 89% of id's text. None of Field's changes alters this contract. Everything the path step needs from the door is in two fields: `.takedamage`, true while shut and again from the moment it starts to close, and `.origin_x`, how far it has moved. The door is also a marker that a bot touches: as a door with health it gets `marker_touch` ([§5.3](#sec-5-3)).

Teleporters exist as a marker type, and `LocateMarker`, `ExplodeAlert` and `TravelTime` handle them, but the stored files do not say which of the three maps has one. id's `buttons.qc` (`button_fire`, `button_killed`), `triggers.qc` (`multi_trigger`, `multi_killed`, `multi_use`), `fd_secret_use` in `doors.qc` and the traps in `misc.qc` (`LaunchLaser`, `spikeshooter_use`) are reachable from a bot in principle, and the touch functions of buttons and secret doors call `check_marker` (the triggers and traps have no touch function that does), but without the maps' entity lists we cannot confirm that a bot on dm4, dm6 or ztndm3 reaches any of them. The same holds for lifts and trains, whose touch functions `plat_center_touch` and `train_touch` (`plats.qc`) also call `check_marker`. They are id's code as modified by Field, except `multi_use`, which is id's unchanged, and `train_touch`, which is Field's; this chapter does not walk them.

## 5.11 The dm6 duel: from m121 to the opponent {#sec-5-11}

The running example is a hand trace under stated assumptions, not a recorded game. The bot holds the rocket launcher, its goal is the opponent ([§4.9](04-choosing-a-goal.md#sec-4-9)), and the opponent's touch marker is m58. The positions of map entities such as m23 and m41 are unknown without dm6's entity list, so their route times cannot be computed, so that the bot takes m57 is an assumption of the example.

At marker m121, `frogbot_marker_touch` runs. The goal is a player, so `.goal_respawn_time` is the time of the choice and `goal_late_time` is negative: every candidate gets a route-time term. *C* is the route time from m121 to m58, 1.6866 seconds along the route if that is the fastest (the four link times of [Table 2.7](02-the-waypoint-graph.md#table-2-7)). Four links are scored after "stay":

- **P0 → m57, 3204 = `DIFFICULT` + `WAIT_GROUND` + `JUMP_LEDGE` + `LOOKAHEAD`.** `LOOKAHEAD` scores it from m57's `.P0`, m122: *T* = 0.4991 + 0.3042 = 0.8033 s, which is below *C*, so the term is 30 − (0.3643 + 0.8033) = 28.83 at skill 100, plus direction and noise.
- **P1 → m41, no description.** The door is shut, so m41 is scored like any marker.
- **P2 → m23, no description.** m23 is an item, goal 11, in m121's own zone 9, away from the opponent.
- **P3 → m112, 256 = `DM6_DOOR`.** The door's `origin_x` is 0, so the link is refused.

Under that assumption m57 wins and `.path_state` becomes 3204. `DIFFICULT` makes the bot look at m57 and ignore the opponent until the next step; it also stops the dodge. SetArrows aims at m57, and since the bot is looking at m57, `BestArrowForDirection` returns `FORWARD`. Chapter 8's `AvoidHazards` presses jump on `JUMP_LEDGE`.

On the way up, a touch of m57's box in mid-air is ignored, because of `WAIT_GROUND`. When the bot lands on m57, the step runs. P0 → m122 carries `HIGH_ENOUGH`; the bot is on m57's floor, so the link stands, and we assume that it improves position and wins. `NOTARGET_ENEMY` is cleared, and because the path state 8192 is non-zero the bot keeps looking at m57 rather than calling `BestLook`. On this leg it hears the opponent's shot and turns to it ([§3.8](03-noticing-an-enemy.md#sec-3-8)).

At m122 the link to m120 has no description, so the path state becomes 0, but the bot is looking at a player and does not call `BestLook`. Now the dodge applies: on the ground, looking at the opponent, and with the opponent facing within 90 degrees, the bot adds a random sideways push of up to `dodge_amount` × firepower × 0.01 = 1 × 10 × 0.01 = 0.1 against the opponent's shotgun rating of 10, a small one. The key is whichever arrow is nearest that direction relative to the bot's view of the opponent; which arrow that is depends on geometry the stored files do not give.

At m120 the link to m58 improves the route time and wins. At m58, the opponent's own waypoint, no link can improve on a route time of 0, so staying competes with links short enough not to be "way off track". If it stays, SetArrows sets no direction, and the bot presses only the dodge until 0.3 seconds pass and it steps again. What the bot does at its enemy is Chapter 6's.

## 5.12 What following a route depends on {#sec-5-12}

[Table 5.13](#table-5-4) lists every tuned constant on this path, and [Table 5.14](#table-5-5) classifies every decisive input.

###### Table 5.13 — Tuned constants of route following {#table-5-4}

| Where | Constant | Value | Unit | Rationale |
|---|---|---|---|---|
| `check_marker` 58; `PutClientInServer` (`client.qc` 656) | time without a touch before locating | 5 | s | none recoverable |
| `LocateMarker` 87, 98 | search radius; penalty for a blocked line | 1000; 1000 | units | none recoverable |
| `frogbot_marker_touch` 1050–1052, 923; SetArrows 1934, 1995 | time to reach the linked marker; pause after staying | 5; 0.3 | s | none recoverable |
| `frogbot_marker_touch` 983–986 | random margin on lateness; its threshold | up to 5 or 10; 2.5 | s | none recoverable |
| `frogbot_marker_touch` 982 | "way off track" margin | 1.25 | s | none recoverable |
| `frogbot_marker_touch` 955–967 | rocket prediction: enemy ready within; probability; height; reach of the aim | 0.2 s; 0.5; 16; 500 | s; per step; units; units | none recoverable |
| `EvalPath` 845–846 | weights of direction and noise | 1; 1 | points | none recoverable |
| `EvalPath` 857; `ExplodeAlert` 1602 | danger radius | 200 | units | none recoverable; larger than the 160 of `T_RadiusDamage` |
| `EvalPath` 868 | danger penalty | 2.5 | points, as seconds | none recoverable |
| `GrenadeAlert1` 1640; `W_Attack` 1120 | grenade alert start; first alert period | 1; 0.75 | s | none recoverable |
| `RocketAlert` 1647, 1652 | alert period; trace scale | 0.5 s; 600 | s; seconds of flight | none; the scale only needs to reach a wall |
| `teleport_touch` 349–350 | telefrag avoidance | 0.5 | s | comment "avoid telefrag"; figure none |
| `frogbot_marker_touch` 1065–1068 | door trace: start height, aim below the point, length | 16; 40; 2048 | units | none recoverable |
| SetArrows 1930 | abandoning a link held at an edge | 0.5 | per think | none recoverable |
| SetArrows 1971, 1976–1978 | dodge cone; scale on firepower | 90; 0.01 | degrees; per rating point | none recoverable |

###### Table 5.14 — Decisive inputs of route following {#table-5-5}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `frogbot_marker_touch`, `EvalPath` | links `.P0`–`.P5` from the current marker | map data | dm6: 446 links | the map file |
| `frogbot_marker_touch` 903 | `WAIT_GROUND` | map data | 7, 1, 1 links | comment "when to register touch" |
| `EvalPath` 832–836 | `HIGH_ENOUGH`, with the marker's `.view_ofs_z` | map data | 1 link on dm6 | |
| `EvalPath` 838–842 | `LOOKAHEAD` | map data | 9, 15, 4 links | comment "look ahead to .P0" |
| `frogbot_marker_touch` 1082; SetArrows 1961 | `DIFFICULT` from the file | map data | 15, 10, 4 links | |
| `EvalPath` 814–830 | the dm6 door: m41, `DM6_DOOR` links, `origin_x` > −64 | map data | 64 units of travel | −64 is dm6's geometry in general code |
| `frogbot_marker_touch` 1059–1061 | task zone 1 and `.Z1_task` | map data | dm6 only | built at load from the descriptions |
| `frogbot_marker_touch` 1047, 1080–1096 | any non-zero description keeps the look target | map data | 26, 168, 10 links | |
| `EvalPath` 834 | 18 units below the marker's point | derived constant | 18 units | inferred: the engine's step height |
| `BestArrowForDirection` 19, 26 | diagonal 0.875 | derived constant | 41.2° | equals `VelocityForArrow`'s diagonal |
| `GrenadeAlert2`; `W_Attack` 1122 | grenade alert end | derived constant | 2.5 s | id's fuse |
| `RocketAlert` 1648; `W_Attack` 1182 | rocket alert end | derived constant | 5 s | id's rocket lifetime |
| all of [Table 5.13](#table-5-4) | the 15 rows | tuned constant | | |
| `EvalPath` 880 | the horizon *L* | skill setting | `.lookahead_time` 5–30 s | Table 1.6 |
| SetArrows 1976–1978 | dodge size | skill setting | `.dodge_amount` 0–1 | Table 1.6 |
| `check_marker`, `FrameAI` 1823 | nearest touched marker; locate after silence | general logic | | |
| `LocateMarker` | nearest marker in sight, teleporters excluded | general logic | | |
| `frogbot_marker_touch` 910–942 | goal item here, backpack here, intermediate marker | general logic | | |
| `EvalPath` 845–846 | direction agreement with the bot's velocity | general logic | | |
| `EvalPath` 872–883, `frogbot_marker_touch` 976–986 | route-time comparison: early, improves, way off, neither | general logic over map data | s | Chapter 2's tables |
| `EvalPath` 848–869; `ExplodeAlert`, `RocketAlert`, `GrenadeAlert1/2` | the danger window | general logic | | |
| `frogbot_marker_touch` 952–973 | rocket prediction when the enemy cannot see the bot | general logic | | |
| `teleport_touch` | teleporter danger and re-location of bots heading for it | general logic | | |
| `EvalPath` 887–892, `frogbot_marker_touch` 1046–1047 | best score; the description becomes `.path_state` | general logic | | |
| SetArrows 1924–1940 | a hazard holds the key; give up a link held at an edge | general logic | | with Chapter 8's timers |
| SetArrows 1945–1957 | direction to the linked marker; none while staying | general logic | | |
| SetArrows 1959–1972 | dodge when on the ground, looking at a player who faces the bot | general logic | | |
| SetArrows 1973–1981 | side-step from a wall inside the dodge | general logic | | `.obstruction_normal` from Chapter 7 |
| `BestArrowForDirection` | largest dot product of eight arrows | general logic | | |
| SetArrows 1990–1997 | lost way: `LocateMarker`, clear the path | general logic | | |

*At default settings the table has 8 rows of map data, 15 tuned constants, 4 derived constants, 2 skill settings and 15 of general logic. No row here is gated by a server option; the NetQuake build's back-arrow rule is a build variant, not a setting.*

Route following is the part of the Frogbot where the map file does the most visible work. Which steps exist, which are hard and how a hard step is taken are all typed by hand, eight rows of the table. The choice among the steps is a short general rule over Chapter 2's computed times, made noisy on purpose. The tuned constants are timers and margins rather than preferences: how long to try a link, how wide a blast is, how far off track is too far.

## 5.13 Code named once {#sec-5-13}

`EvalLook` and `BestLook`, which choose where to look along the route, are explained in [§6.3](06-looking-and-firing.md#sec-6-3). The jump on `JUMP_LEDGE`, the edge checks that set `.arrow_time2` and `NewVelocityForArrow` are Chapter 8's. `VelocityForArrow`, which turns the key into acceleration, and `obstruction`, which sets `.obstruction_normal`, are Chapter 7's. The `MANUAL` editor's commands that cycle a link's description (`marker.qc` 1469–1483, 2561–2606) are outside this book ([Appendix B](appendix-b-waypoint-format.md#sec-b-4)).

## 5.14 In 0.13 {#sec-5-14}

In 0.13, Field's later test version, `EvalPath` and `frogbot_marker_touch` move to `botpath.qc` and keep 76% and 53% of their text, and the explosion alerts move to `bothazd.qc`. `EvalPath` loses the `LOOKAHEAD` and `HIGH_ENOUGH` tests, whose bits are no longer defined, and reads danger and route time from the link's own target, so the discount of [§5.5](#sec-5-5) is gone. It gains a test that refuses a link without a `REVERSIBLE` bit when a flag `path_normal` is off, though every run-time assignment we found sets it on ("FIXME: AI set this") and only the load-time route calculation in `route_calc.qc` switches it off, and, under a `beQuiet` flag, a 2.5-point penalty for a link to an item that is present, is not the goal and would be picked up ("try not to make noise"). While the bot runs away, `frogbot_marker_touch` scores the links toward a run-away waypoint chosen from the marker's new `.RA0`–`.RA7` links instead of toward the goal. Dodging moves to `botthink.qc`, also dodges rockets in flight, is switched off by a `NO_DODGE` bit that the loader adds to `JUMP_LEDGE` links and the hazard code adds when it jumps a gap, and its size no longer varies with the enemy's firepower or with skill, because `SetAttribs` fixes `smartness` at 10 and so `dodge_amount` at 1. `route_lookup.qc` holds the route-time lookups and adds tables of the next marker on each route, but the run-time comparison in `EvalPath` is the same arithmetic as here; we found those tables read only by the load-time code in `route_calc.qc`. Today's bots descend from 0.13 ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)) and still read hand-made waypoint files.

## What this means in practice {#practical-meaning}

You can now predict a Frogbot's next step. At each waypoint, take the links Field drew, drop the refused ones, and pick the one with the shortest total time to the goal, as Chapter 2's tables give it, among those that bring the bot closer, allowing a second or two of slack for momentum and chance, and treating any link near a coming explosion as nearly forbidden. The key is the arrow nearest that direction relative to where the bot looks, with a sideways shove when an armed enemy faces it. The choice is good exactly to the extent that the hand-drawn links and their labels are good. Where they are missing, the bot does not know a jump, a ledge or a door exists.

That is the partition for this stage: the graph and its hard spots are map data, the choice is a small general rule over computed times, and skill enters only as the horizon, the size of the dodge and, through Chapter 4's prediction error, the moment a bot that would be early stops dawdling.

If you write QuakeC and want to add or fix a link, edit the map file ([Appendix B](appendix-b-waypoint-format.md#sec-b-4)): add the target to a free slot `.P0`–`.P5` of the source marker and, if the step is hard, its description. A link up a ledge needs `JUMP_LEDGE` to jump, usually `WAIT_GROUND` so the next choice waits for the landing and `DIFFICULT` so the bot keeps its eyes on the ledge; Field's dm6 link m121 → m57 also has `LOOKAHEAD`. Give a plain link no description, because any bit, even an unnamed one, stops the bot choosing a new place to look. If a bot stalls at a spot, look for a link it keeps choosing and cannot complete: it will try for 5 seconds, relocate and usually choose it again. If it falls, look for a missing `JUMP_LEDGE` or `WAIT_GROUND`, or a link that crosses a gap Chapter 8's checks cannot see. A port to another mod keeps `EvalPath` and `BestArrowForDirection` almost unchanged but must carry the waypoint files and, for any map with a door like dm6's, new code.
