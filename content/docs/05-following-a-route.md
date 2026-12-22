---
title: "Chapter 5: Following a route through the waypoints"
weight: 50
---

*Once it has a goal, how does the bot choose its next waypoint and the direction key to press?*

It chooses one step at a time and never plans the whole route. At each waypoint it looks at up to six marked connections, estimates the time to the goal through each, and usually takes the quickest. Its direction of travel and a little chance settle the close calls. A connection near an expected explosion is almost always passed over if there is a safe way forward.

The bot then presses whichever of eight direction keys, measured from where it is looking, points closest to the next waypoint. An enemy who faces it can add a sideways dodge. On hard connections, notes in the waypoint file tell it to do something different, such as jump, wait until it lands or keep its eyes on the ledge. If it has not arrived after five seconds, it gives up and starts again from the nearest waypoint it can see.

## 5.1 Where the step is taken {#sec-5-1}

A *marker*, as in [Chapter 2](02-the-waypoint-graph.md), is an entity with the flag `FL_MARKER`: a waypoint from the waypoint file, a spawn spot, an item, a door or a teleporter. A *link* is one of a marker's fields `.P0` to `.P5`, and its *description* the matching `.D0` to `.D5` ([§2.2](02-the-waypoint-graph.md#sec-2-2)).

Following a route is a loop over those links.

```text
when the bot reaches a new waypoint:
    score each link that leaves it, and the option to stay
    remember the best one as the link to follow
at every think in between:
    press the key that points closest to the link's end
if the link takes too long:
    find the nearest waypoint in sight and start again from there
```

We call one pass through the first three lines a *path step*.

### Notes on the hard links {#link-flags}

Most links need nothing more than running. A hard one carries a description, a set of flags typed into the waypoint file for that link. [Table 5.1](#table-5-flags) says what each flag asks of the bot. All of them appear in this chapter, and [§5.9](#sec-5-9) returns to them with the code that reads each one.

###### Table 5.1 — The flags of a link, in plain words {#table-5-flags}

| Flag | What it tells the bot | Explained in |
|---|---|---|
| `DIFFICULT` | Keep your eyes on the next waypoint, ignore enemies and do not dodge. | [§5.7](#sec-5-7) |
| `JUMP_LEDGE` | The next waypoint is up on a ledge. Jump when it is within reach. | [§8.3](08-avoiding-hazards.md#sec-8-3) |
| `WAIT_GROUND` | Do not count a waypoint as reached until you have landed. | [§5.4](#sec-5-4) |
| `HIGH_ENOUGH` | Take this link only once you are up at this waypoint's level. | [unusable links, §5.5](#link-reject) |
| `LOOKAHEAD` | Judge this link from one waypoint further on. | [the marker to score, §5.5](#link-score-from) |
| `DM6_DOOR` | Take this link only once the dm6 door has opened. | [unusable links, §5.5](#link-reject) |
| `NO_LOOK` | Do not pick this link's end as a place to look. | [§6.3](06-looking-and-firing.md#sec-6-3) |
| `SHORT_HAZARD` | Nothing. No code reads it during play. | [§5.9](#sec-5-9) |

*The flags are bits of one number. Their values, and three unnamed bits that also occur, are in [Table B.2](appendix-b-waypoint-format.md#table-b-2).*

`LOOKAHEAD` is the least obvious, so take the example's link m121 → m57, whose next link leads on to m122. The bot walks toward m57, but the link is scored as if the bot would be at m122 when it gets there. The 0.5190 seconds from m57 to m122 are missing from the sum, so the link looks quicker than it is. [Figure 5.2](#f31) draws the three waypoints and the sum.

### Three waypoints to keep apart {#three-markers}

The bot keeps three references to waypoints. `.touch_marker` is the waypoint it touched most recently. `.old_linked_marker` is the one at which it last chose a link. `.linked_marker` is the one it is walking toward.

A step is due whenever the first two differ: the bot has reached a place where it has not chosen yet. [Table 5.2](#table-5-markers) follows the three through the jump in the dm6 duel, from m121 up to m57 and on to m122. The first link carries `WAIT_GROUND`.

###### Table 5.2 — The three references around the jump to m57 {#table-5-markers}

| Moment | `.touch_marker` | `.old_linked_marker` | `.linked_marker` | At the next think |
|---|---|---|---|---|
| on the way, before m57's box | m121 | m121 | m57 | The first two agree. No step. |
| touching m57's box in the air | m57 | m121 | m57 | They differ, but `WAIT_GROUND` holds the step back. Nothing changes. |
| after landing | m57 | m121 | m57 | They still differ. The bot is on the ground, so it scores m57's links. |
| after choosing m122 | m57 | m57 | m122 | The first two agree again. No step until the next waypoint. |

*A hand trace under the example's assumptions ([§5.11](#sec-5-11)), read from `check_marker` and `frogbot_marker_touch`.*

The second and third rows hold the same three values. Only the ground under the bot has changed. Because the held step leaves `.old_linked_marker` alone, the mismatch survives until the landing and the touch is not lost. The last row is the normal end of every step: the bot's old target becomes the place where it last chose, and a new target takes its place.

The second row rests on an assumption, that the bot is in the air when it first thinks with m57 as its touched waypoint. m57's box starts 25 units below its point ([§2.3](02-the-waypoint-graph.md#sec-2-3)), so a bot climbing toward it can overlap the box over about the last 12 units of height before a jump from rest. A think at that moment, with m57 the nearest waypoint, finds the bot on the ground, and `WAIT_GROUND` holds nothing back. The step then runs too early, and `HIGH_ENOUGH` refuses the link to m122 because the bot is still too low.

### Where the step runs {#table-5-1}

The path step runs inside a bot's think, in two blocks of `FrameAI` that Field labels `// SetPath` and `// SetArrows`. They come after the enemy ([§3.4](03-noticing-an-enemy.md#sec-3-4)) and the goal ([§4.1](04-choosing-a-goal.md#sec-4-1)) are settled and before `FrameAI` → SetMouse aims. SetPath is the test of [Table 5.2](#table-5-markers), written as code.

*From `botai.qc`, `FrameAI()` (Field's code), the SetPath block.*

```c
//
// SetPath
//

    if (self.old_linked_marker != touch_marker_)
        frogbot_marker_touch();
```

`touch_marker_` is a global copy of the bot's `.touch_marker`. So the bot takes a path step at the first think after it reaches a new waypoint, at most once per think, that is about every 0.2 seconds. Between steps the SetArrows block runs on every think and turns the chosen link into a key.

[Figure 5.1](#f30) shows the four states. White rounded boxes are states and solid arrows are transitions (see [state diagrams](00-diagram-key.md#state-diagrams) in the diagram key).

###### Figure 5.1 — One path step {#f30}

![State diagram with four states. From Following a link, touching a new waypoint leads to At a new waypoint, which leads back if the bot is in the air on a WAIT_GROUND link or is only passing by, and otherwise to Link chosen, where EvalPath has scored the links. Link chosen leads back to Following a link once .linked_marker, .path_state and a timer are set. If the timer expires, Following a link leads to Lost, and LocateMarker leads back.](/figures/f30_path_step.svg)

*State diagram read from `FrameAI` and `frogbot_marker_touch`. While the bot is following a link, each think turns the link into a direction key. The early returns are detailed in [§5.4](#sec-5-4).*

[§C.10](appendix-c-function-index.md#sec-c-10) lists every function of this chapter with its lines and its callers.

## 5.2 What the step reads {#sec-5-2}

The think copies a bot's fields into globals with a trailing underscore at the start of each think (`botai.qc` 1837–1844), so `touch_marker_` is `self.touch_marker` and so on. The three references of [Table 5.2](#table-5-markers) are joined in [Table 5.3](#table-5-2) by two timers, a distance and the flags of the link being followed.

###### Table 5.3 — Fields and globals of the path step {#table-5-2}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.touch_marker`, `touch_marker_` | entity field of a player; global copy | the waypoint the player is at | `check_marker`; `FrameAI` 1825 after 5 s without a touch; `teleport_touch`; `PutClientInServer` (the spawn spot); cleared at a death | SetPath, `frogbot_marker_touch`, `BestEnemy`, `UpdateGoal` |
| `.touch_distance` | float field of a player, units | the nearest touch this frame | `check_marker`; reset each frame by `PlayerPreThink_apply` (`client.qc` 1061) | `check_marker` |
| `.touch_marker_time` | float field of a player, time | when to give up waiting for a touch and locate | `check_marker`; `PutClientInServer` | `FrameAI` 1823 |
| `.linked_marker`, `linked_marker_` | entity field of a bot; global copy | the waypoint the bot walks toward | `frogbot_marker_touch`, SetArrows, `teleport_touch`, `BackpackTouch`, `armor_touch`; cleared after a spawn | SetArrows, `BestLook`, `AvoidHazards`, `VelocityForArrow` |
| `.old_linked_marker` | entity field of a bot | the waypoint at which the bot last chose | `frogbot_marker_touch`, SetArrows; cleared when the bot is lost, by `teleport_touch` and `BackpackTouch`, and after a spawn | SetPath, `frogbot_marker_touch` |
| `.linked_marker_time` | float field of a bot, time | when to give up on the linked waypoint | `frogbot_marker_touch` (5 s or 0.3 s); SetArrows; the touch functions above | SetArrows |
| `.path_state` | float field of a bot, bits | the chosen link's description, plus `DIFFICULT` or `DM6_DOOR` set at run time | `frogbot_marker_touch`, SetArrows, SetMouse; cleared after a spawn and by `armor_touch` | SetArrows, `AvoidHazards`, `VelocityForArrow`, SetMouse, `SetFireButton`, `SelectWeapon` |

## 5.3 Knowing where it is {#sec-5-3}

Two functions have nearly the same name and different jobs. `marker_touch` is a collision callback: the engine calls it when a player runs into a waypoint, and it only records the contact. `frogbot_marker_touch` is not a callback. The bot's think calls it later, to decide what to do about that contact ([§5.4](#sec-5-4)).

### How a touch is recorded

A bot knows where it is only by touching markers. A placed waypoint is a trigger 160 units square and 56 high ([§2.3](02-the-waypoint-graph.md#sec-2-3)), so the bot touches it well before it stands on the point. A player can overlap several of these boxes at once. The rule is that the nearest one wins.

When the engine moves a player and the player's box overlaps a marker, the engine calls the marker's touch function. For a placed waypoint, a spawn spot, a teleport destination and a door with health or a name, such as the dm6 door, that is `marker_touch`. It calls `check_marker` only on frames when `marker_time` is true, every 0.1 seconds ([§1.3](01-one-server-frame.md#sec-1-3)). Items, buttons, secret doors, lifts, trains and teleporters call `check_marker` from their own touch functions under the same test.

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

The first block records, on a quarter of the touches, who last touched the marker, for the teamplay test of [Chapter 4](04-choosing-a-goal.md). The rest keeps, for the touching player `other`, the nearest of the markers it overlaps on this frame. `PlayerPreThink_apply` resets `.touch_distance` to 1,000,000 on every frame (`client.qc` 1061), so each `marker_time` frame compares afresh. The bot's zone follows its touch marker, and `.touch_marker_time` is pushed 5 seconds ahead.

### When there is no touch {#table-5-6}

If 5 seconds pass with no touch, the nearest-waypoint block of `FrameAI` (1821–1827) asks `LocateMarker` where the bot is. The same function serves the "lost way" branch of SetArrows ([the lost way, §5.8](#lost-way)), `teleport_touch`, and the code that handles dropped items: `InitDynamicItem`, `LocateDynamicItem`, `BackpackTouch` and, in the rune mode, `RuneTouch`. It searches a sphere around the bot and prefers a waypoint in sight.

```text
for each marker within 1000 units, except teleporter triggers:
    cost = its distance
    if a wall blocks the line to it: cost = cost + 1000
return the marker with the lowest cost
```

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

Teleporter triggers are skipped because their one link leads away through the teleporter. The trace ignores monsters and players (`TRUE`). A bot farther than 1000 units from every marker gets `world` back; Field's comment after the call says only `assertion: self.touch_marker != world`.

## 5.4 When a touch starts a new step {#sec-5-4}

Usually a new touch means that the bot has arrived. It reaches the waypoint it was walking to, and it needs a new link. `frogbot_marker_touch` first rules out four cases in which the bot should carry on with what it was doing.

```text
if the link says WAIT_GROUND and the bot is in the air, not swimming:
    do nothing yet
if this is the waypoint it was heading for:
    if the goal item is here and present: keep walking into it
    if the goal is a backpack that belongs to this waypoint:
        walk to the backpack itself
else if this waypoint lies between the last one and the target:
    keep going
otherwise choose a new link
```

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
// [lines omitted]
};
```

A new touch that meets none of the four falls through to scoring. If it was not at the linked marker, it also clears `HURT_SELF`, which [Chapter 6](06-looking-and-firing.md) reads.

### Still in the air {#wait-ground}

If the link the bot is following carries `WAIT_GROUND` and the bot is in the air and not swimming (`.waterlevel` at most 1, feet only), the touch is ignored. `.old_linked_marker` is not updated, so the next think tries again, and the touch counts when the bot lands. Field's comment on the constant is "when to register touch".

Without it, a bot jumping toward a ledge would choose its next link from mid-air, at the waypoint it brushed on the way up.

### The goal item is here and not yet taken

If the touched marker is the one the bot was heading for, or chose to stay at, and it is the goal item itself, and the item has no pending respawn think (`.nextthink` is 0, so it is present), the bot keeps walking into it. `.old_linked_marker` is not updated, so the test repeats at each think until the item is taken.

### A dropped backpack is here {#table-5-7}

If the touched marker is the one the bot was heading for, or chose to stay at, and the goal is a `dynamic_item` whose waypoint is this marker, the bot's linked marker becomes the backpack itself for 5 seconds. It then walks to the backpack's position rather than the waypoint's.

### Only passing by

If the bot has touched a marker other than the one it was heading for, and that marker is linked from the last decision point and links on to the target, it is on the way, and the bot keeps going. `ExistsPath` makes both checks: it returns `TRUE` when one of a marker's six links leads to the other ([§2.7](02-the-waypoint-graph.md#sec-2-7)).

## 5.5 Scoring the links: `EvalPath` {#sec-5-5}

The bot now has up to six links and has to pick one. Each gets a score, and the highest wins. The main part of the score is the time to the goal by that link. Direction and chance add up to a few points, and danger replaces the time altogether.

```text
stay = no link, no travel time
for stay, then for each link from .P0 to .P5:
    skip it if it cannot be used now
    score = agreement with the bot's direction (-1 to 1)
            + a random number (0 to 1)
    if its end is in danger: score = score - 2.5
    else: score = score + a term for the time to the goal
    keep it if it has the highest score so far
```

`frogbot_marker_touch` prepares the comparison and lists the candidates. It calls `EvalPath` for each one, up to seven times per step, and `EvalPath` does the rest. [Table 5.4](#table-5-12) names what the two read besides the references of [Table 5.3](#table-5-2).

###### Table 5.4 — State that link scoring reads {#table-5-12}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.goalentity`, `goalentity_` | entity field of a bot; global copy | the goal ([Chapter 4](04-choosing-a-goal.md)) | `UpdateGoal` | `frogbot_marker_touch` |
| `goalentity_marker` | entity global | the goal's waypoint | `frogbot_marker_touch` 908 | `frogbot_marker_touch`, `EvalPath` |
| `.goal_respawn_time` | float field of a bot, time | when the goal will be there | `UpdateGoal` 536 | `frogbot_marker_touch` 984–986 |
| `.lookahead_time`, `lookahead_time_` | float field of a bot, seconds; global copy | skill setting, 5 to 30 s ([Table 1.7](01-one-server-frame.md#table-1-6)) | `SetAttribs` | `EvalPath` 880 |
| `.arrow_time` on a marker | float field, time | the marker is dangerous until then | `ExplodeAlert`; `teleport_touch` | `EvalPath` 848 |
| `rocket_alert`, `rocket_endpos` | float and vector globals | whether and where the enemy's next rocket would land | `frogbot_marker_touch` 952–973 | `EvalPath` 855–863 |
| `dm6_door` | entity global | the shootable door on dm6, marker m41; `world` elsewhere | the waypoint file ([§B.6](appendix-b-waypoint-format.md#sec-b-6)) | `EvalPath`, `frogbot_marker_touch` |

### Generate the candidates {#table-5-8}

The first candidate is to stay at the current marker. The others are its links, in order. Before scoring any of them, the step looks up one time that every candidate is compared with: how long the route to the goal takes from here.

It also works out how late the bot may be. An item that is not back yet is no use to a bot that arrives early, so there is a time before which hurrying gains nothing.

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

`current_goal_time` is the route time from here to the goal's waypoint in seconds, read from [Chapter 2](02-the-waypoint-graph.md)'s tables through `.zone_marker` and `.sub_arrival_time` ([§2.7](02-the-waypoint-graph.md#sec-2-7)). The "stay" candidate has description 0 and link time 0. The other candidates carry their link's description and the link time `TravelTime` computed at load. The remaining five links are evaluated the same way (lines 1006–1044).

#### How late the bot may be

`goal_late_time` is how many seconds the bot may take and still not be early. It is the time until the goal is there, less a random margin of up to 5 seconds when the goal is within 2.5 seconds, or up to 10 seconds otherwise.

For a player goal the bot's `.goal_respawn_time` is the time of the choice, so `goal_late_time` is negative and being early never matters. For an item that is present it can lie ahead of the choice by up to the route time times the bot's prediction error ([§4.5](04-choosing-a-goal.md#sec-4-5)). At low skill `goal_late_time` can therefore be positive, but it stays below the route time at the choice.

#### No goal, or no known route

With no goal, only the six links are scored, and staying is not a candidate.

For some pairs of markers in one zone the tables read 1000 although a route exists ([§2.7](02-the-waypoint-graph.md#sec-2-7)). A candidate scored from such a marker is then way off track.

### Reject unusable links {#link-reject}

Most links are always usable. `EvalPath` refuses one in three cases, by returning before it computes a score:

- the candidate is the dm6 door's own marker, and the door is open;
- the link is marked `DM6_DOOR`, and the door has not opened far enough;
- the link is marked `HIGH_ENOUGH`, and the bot is still below this waypoint's level.

*From `botai.qc`, `EvalPath()` (Field's code), the tests that refuse a link.*

```c
void() EvalPath =
{
    if (from_marker == dm6_door)
    {
        if (!dm6_door.takedamage)
            return;    // door open
    }
// [lines omitted]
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
// [lines omitted]
    }
// [lines omitted]
};
```

**The bot is too low.** A link with `HIGH_ENOUGH` is refused while the bot's origin is more than 18 units below the point of the marker it is touching. We infer the purpose: a bot that reaches a marker's box from below, on a stair or in mid-jump, is not yet on that marker's level, and a link that starts from that level would mislead it. We also infer that 18 is the engine's step height, the largest rise a player climbs without jumping.

**The door is open.** The door marker m41 on dm6 is refused while the door is open. The door is an entity that moves, and its marker point moves with it (`.absmin` follows the door). We infer that an open door's marker no longer stands where a bot could walk; the code says only "door open".

**The door has not opened far enough.** A link with `DM6_DOOR` is refused until the door's `origin_x` has fallen to −64 or below, "door not open enough". A door's origin starts at 0, so we infer that the dm6 door opens toward −x and the test asks for 64 units of travel. The value belongs to dm6's geometry, which makes it map data written into general code.

On dm4 and ztndm3 `dm6_door` is `world`, which `EvalPath` is never asked to score, and no link carries `DM6_DOOR`, so neither door test fires.

### Choose the marker to score {#link-score-from}

A link is normally scored from its own end. The time to the goal is the link's time plus the route time from the waypoint it leads to.

`LOOKAHEAD` moves the second part one waypoint on. The bot still walks to the end of the link, but the route time is read from that waypoint's own `.P0`, "look ahead to .P0". [Figure 5.2](#f31) works it on the example's link m121 → m57. Notice what falls between the two parts of the sum.

###### Figure 5.2 — What LOOKAHEAD changes {#f31}

![Side view of three waypoints. m121 is lowest, on the right; m57 is above and to its left; m122 is higher and further left. The bot walks the heavy link m121 to m57, 0.3643 seconds. The thin link m57 to m122, 0.5190 seconds with HIGH_ENOUGH, is left out of the score. The route on from m122, 0.8033 seconds, is counted. Below, the full route is 1.6866 seconds, the scored total 1.1676 seconds and the missing part 0.5190 seconds.](/figures/f31_path_detail.svg)

*Map view of the link m121 → m57 at the stored coordinates of `map_dm6.qc`, with link times from [Table 2.7](02-the-waypoint-graph.md#table-2-7). The route on from m122 is the example's, by m120 to m58. The sums add the rounded times.*

The full route from m121 through m57 takes 0.3643 + 0.5190 + 0.8033 = 1.6866 seconds. The score uses 0.3643 + 0.8033 = 1.1676. The 0.5190 seconds of m57 → m122 are never added, so the link gets a discount of that size against ordinary links.

*Also from `EvalPath()`, the target and the marker it is scored from.*

```c
test_marker = from_marker;

marker_pos = from_marker.absmin + from_marker.view_ofs;

if (description)
{
// [lines omitted]
    if (description & LOOKAHEAD)
    {    // look ahead unless testing goalentity_marker
        if (from_marker != goalentity_marker)
            from_marker = from_marker.P0;
    }
}
```

`from_marker` is a global entity reference, not a copy of the waypoint entity. Assigning its `.P0` to it changes which entity the later lines read. It changes neither the map nor `test_marker` and `marker_pos`, which were saved before the swap. [Table 5.5](#table-5-lookahead) shows which part of the score reads which waypoint.

###### Table 5.5 — Which waypoint each part reads on m121 → m57 {#table-5-lookahead}

| Part | Read through | Ordinary link | With `LOOKAHEAD` |
|---|---|---|---|
| where the bot walks | `test_marker` | m57 | m57 |
| direction | `marker_pos` | m57 | m57 |
| distance to a predicted rocket | `marker_pos` | m57 | m57 |
| explosion alert | `from_marker.arrow_time` | m57 | m122 |
| remaining route time | `from_marker` | m57 | m122 |

*The swap is skipped when the link's end is the goal's own waypoint; then every row reads the link's end.*

### Calculate the score {#link-score}

What remains is arithmetic. In words:

1. **Direction and noise.** Add `same_dir`, the cosine between the bot's current velocity and the direction to the link's target, from −1 to 1, and `random()`, from 0 to 1. Both weights are 1. A bot standing still has a zero velocity, and the first term is 0.
2. **Danger.** If the scored marker is under an explosion alert (`.arrow_time` in the future, [§5.6](#sec-5-6)), or the target lies within 200 units of the predicted landing point of the enemy's next rocket and in line of sight of it, the link loses 2.5 points and is not given the route-time terms at all.
3. **Route time.** Otherwise, add a term that depends on the time to the goal.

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

The route-time term uses four times, all in seconds.

- $t_{\text{link}}$ is the link's own travel time.
- $t_{\text{remaining}}$ is the route time from the scored marker to the goal's waypoint.
- $t_{\text{current}}$ is the route time from where the bot is now (`current_goal_time`).
- $H$ is the horizon, `lookahead_time_`.

The total is $t_{\text{link}} + t_{\text{remaining}}$. A link that brings the bot closer to the goal in time earns $H$ minus the total, which is a large number for a near goal. A link that leads far away loses its total. [Table 5.6](#table-route-cases) has all four cases.

###### Table 5.6 — The route-time term of a link's score {#table-route-cases}

| Case | Condition | Term added |
|---|---|---|
| improves position | $t_{\text{remaining}} < t_{\text{current}}$ | $H$ − total |
| way off track | $t_{\text{remaining}} \ge t_{\text{current}}$ and total > $t_{\text{current}} + 1.25$ | − total |
| neither | $t_{\text{remaining}} \ge t_{\text{current}}$ and total ≤ $t_{\text{current}} + 1.25$ | none |
| early | total ≤ `goal_late_time`, whatever the other conditions | none |

*"Improves position" and "way off track" are Field's comments. The code tests for early first.*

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

The route lookup functions are entity fields holding function references. They return nothing; their result is left in the global `traveltime`. The last six lines keep the best candidate so far. Its description becomes the new path state, and its `test_marker`, not the marker it was scored from, becomes the place to walk to.

At m121 the goal is the opponent at m58 and $H$ is 30 seconds at skill 100. The link to m57 improves position, because 0.8033 is below 1.6866. Its term is 30 − 1.1676 = 28.83. Staying put has the same remaining time as the current one, so it gets no term and scores between −1 and 2.

### Consequences {#link-consequences}

Several consequences follow from the arithmetic, and none is stated in a comment.

#### The bot takes the quickest step, roughly

Among links that improve its position, $H$ is common to all, so the difference in score is the difference in total time plus the difference in direction and noise. Direction and noise together span up to 3 points. A link up to 3 seconds slower can therefore win if it continues the bot's motion and draws well, and noise alone can reverse the order of links less than 1 second apart.

Of two improving links in equally good directions, the one that is *d* seconds quicker wins with probability $1 - (1-d)^2/2$: 72% at a quarter of a second, 87.5% at half a second, and always from 1 second up. Going straight on is worth 1 second against a right-angle turn, so a straight link that is 1 second slower wins half the time. These figures follow from the two uniform draws; how often such near ties arise in play is not measured.

#### Skill matters only against links that do not improve

$H$, which skill sets between 5 and 30 seconds, matters only against links that do not improve. An improving link with total *t* beats a sideways one when $H - t$ exceeds their difference in direction and noise, and so always when $H - t$ is 3 or more.

[Chapter 4](04-choosing-a-goal.md)'s score keeps the goal's route time below $H$ when the goal is chosen ([§4.5](04-choosing-a-goal.md#sec-4-5)), so the bonus is positive at the first step. A skill-0 bot with $H$ = 5 and a goal 4 seconds away has a bonus of about 1 and wanders more.

#### Danger is strong

A dangerous link scores between −3.5 and −0.5: −2.5 plus direction and noise, which run from −1 to 2. An improving safe link scores $H$ minus its total time, plus the same −1 to 2, which is far higher whenever the goal is more than a few seconds inside the horizon. So in practice a bot avoids a dangerous link whenever any safe link improves its position.

A safe candidate with no route term, staying put included, scores −1 to 2 and loses to a dangerous one only on a poor draw, since the two ranges overlap only between −1 and −0.5. A link way off track with a total above 5.5 seconds always scores lower than a dangerous one. A bot takes a dangerous link mainly when every alternative is also dangerous or far off track.

#### A bot that would be early dawdles

When the goal is an item that is not yet there and every total is within `goal_late_time`, no route-time term applies, and the choice is direction and noise alone, among the links and staying put. The bot drifts near its goal and starts to hurry when the remaining wait, less the random margin, falls below its route time. We infer that the margin keeps a bot from arriving exactly at the respawn every time.

#### What the `LOOKAHEAD` discount is worth {#lookahead-use}

The discount of 0.5190 seconds on m121 → m57 is large on this scale. Against another improving link in an equally good direction, it turns even odds into 88%.

The waypoint files suggest what the flag is for. Of the 28 `LOOKAHEAD` links on the three maps, 26 lead to a marker whose `.P0` goes to one of the map's own entities that has a single link, the pattern [§2.7](02-the-waypoint-graph.md#sec-2-7) reads as a teleporter trigger. Only dm6's m41 → m121 and m121 → m57 lead toward a ledge.

We infer that `LOOKAHEAD` mostly marks the approach to a teleporter, so that the bot judges the approach by the teleporter itself. It then sees the teleporter's route time through the destination, and its `.arrow_time`, which `ExplodeAlert` sets when the destination is under a blast and `teleport_touch` sets for 0.5 seconds after each use ([§5.6](#sec-5-6)). Without the flag those dangers would count only once the bot stood in front of the teleporter. The time left out is then only the short step into the trigger.

The stored files do not name the entities, so the teleporters are not confirmed, and the code gives no reason for either use.

## 5.6 Danger from explosions and teleporters {#sec-5-6}

A player who hears a grenade bounce does not run past it. The Frogbot gets the same caution from a mark on the waypoint: a time until which the place is dangerous. Projectiles in flight set the mark, `teleport_touch` sets it on a teleporter that was just used, and `EvalPath` reads it when it scores a link. A second mechanism, inside the path step, guesses at a rocket that has not been fired yet.

The mark counts only at the moment of a path step. A bot that chose a link before the alert keeps walking it.

One field name is used here for something new. On a *marker*, `.arrow_time` is the time until which the place is dangerous. On a *bot*, the same field holds a movement key for a while ([§5.8](#sec-5-8)). The two uses never meet, because no entity is both.

### Marking the waypoints near a blast {#table-5-9}

```text
for each marker within 200 units of the blast point, in line of sight of it:
    mark it dangerous until the projectile thinks again
    mark every teleporter that leads to it in the same way
```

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

The line of sight ignores players. The inner loop walks the list of teleporters and compares each one's destination (`.enemy`) with the marker, so a bot will not step into a teleporter that leads into the blast. `nextthink_` is the projectile's next think, set by the caller. The radius of 200 units is larger than the 160 units (120 + 40) within which `T_RadiusDamage` looks for victims of a rocket or grenade (`combat.qc` 251).

### When grenades and rockets raise the alert

A grenade warns about where it is. A rocket warns about where it will hit. Each calls `ExplodeAlert` from its own think, and each call covers the time to the next one.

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

**A grenade.** Its first think comes 1 second after launch (`W_Attack`, `weapons.qc` 1120), when `GrenadeAlert1` marks the markers around the grenade's position for 0.75 seconds. `GrenadeAlert2` then marks them again until the explosion, which `W_Attack` schedules 2.5 seconds after launch, id's fuse. So a grenade is dangerous to the route only during its last 1.5 seconds, and only around where it was at 1 and 1.75 seconds.

A grenade that hits a player explodes at once (`GrenadeTouch`, `weapons.qc` 612–619). In its first second that is before any alert, and later the alert already set outlasts the blast.

**A rocket.** It thinks on the next frame (its `nextthink` of 0.001 is a time already past) and then every 0.5 seconds. Each time it traces along its velocity scaled by 600, which at id's rocket speed of 1000 units per second reaches any wall on the map, and marks the markers around the point of impact for the next 0.5 seconds. After 5 seconds, id's rocket lifetime, it removes itself.

### A teleporter that was just used

`teleport_touch`, Field's replacement of id's teleporter, uses the same field for a different danger. When a player teleports, the teleporter's own `.arrow_time` is pushed 0.5 seconds ahead, "avoid telefrag", so other bots do not choose it while the destination may still be occupied.

`teleport_touch` also sends every bot whose linked marker was this teleporter back to `LocateMarker`, sets the teleported player's touch marker to the destination, and keeps id's fog and telefrag box (`spawn_tfog`, `spawn_tdeath`).

### A rocket that has not been fired {#predicted-rocket}

The path step also asks where the enemy's next rocket would land. It looks only when the enemy is ready to fire and cannot see the bot.

```text
if the enemy has a rocket launcher, a rocket and is ready within 0.2 s,
and a coin toss succeeds,
and something blocks the line from the enemy to the bot:
    follow the enemy's view for up to 500 units
    treat waypoints near the end of that line as dangerous
```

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

The line to the bot starts 16 units above the enemy's origin, and so does the trace along the enemy's view. Its end is `rocket_endpos`, and `EvalPath` avoids markers within 200 units of that point and in its line of sight. The coin toss makes the test run on half of the steps. `self_dir`, the bot's direction of travel used by the direction term, is also set here.

The condition that the enemy cannot see the bot is the decisive one. We infer that it models an enemy firing at a corner or a doorway the bot is about to pass, rather than at the bot; the code says nothing.

## 5.7 Committing to a link {#sec-5-7}

After the seven candidates, the step writes down its choice: where to go, what the link's flags say, and how long to try.

*From `botai.qc`, `frogbot_marker_touch()` (Field's code), the result.*

```c
self.linked_marker = linked_marker_;
self.path_state = new_path_state;

if (touch_marker_ == linked_marker_)
    self.linked_marker_time = time + 0.3;
else
    self.linked_marker_time = time + 5;
```

The whole description of the chosen link becomes `.path_state`, not only the bits that something reads. The bot then has 5 seconds to reach the linked marker, or 0.3 seconds if it chose to stay where it is, after which SetArrows calls it lost and starts again ([the lost way, §5.8](#lost-way)).

### Where to look on the way {#look-on-the-way}

A plain link leaves the eyes free, and a hard one does not. Before the step ends, it settles the look target in this order.

```text
if the goal is behind the dm6 door and a shot can open it:
    add DM6_DOOR to the path state
if the path state has DIFFICULT: look at the next waypoint, ignore enemies
else if it has DM6_DOOR:         look at the door, ignore enemies
else if it has any other flag:   keep looking where it was looking
else, unless it is looking at a player: pick a new place to look
this waypoint is now the one at which the bot last chose
```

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

With `DIFFICULT` the bot looks at the linked marker and sets `NOTARGET_ENEMY`, which switches off SetEnemy and hearing until the next step ([§3.4](03-noticing-an-enemy.md#sec-3-4)). With `DM6_DOOR` it looks at the door, also with `NOTARGET_ENEMY`. With a path state of 0 it calls `BestLook` ([Chapter 6](06-looking-and-firing.md)), unless it is already looking at a player. With any other non-zero path state it does neither, and keeps the look target it had.

### What a stray flag costs

Even an unnamed bit makes the path state non-zero, so it stops the bot picking a new place to look. On dm6 that matters more than elsewhere: 168 of dm6's 446 links carry a description, 88 of them only the unnamed bits 1, 2 and 8, against 26 of 331 links on dm4 and 10 of 467 on ztndm3 ([Table B.3](appendix-b-waypoint-format.md#table-b-3)).

So 62% of dm6's links let the bot pick a new place to look when it takes them, against 92% on dm4 and 98% on ztndm3. We have not measured how often a bot takes each link, nor whether a player would notice.

### The dm6 door task {#door-task}

CheckTasks is the block that has the bot shoot the door open. It prepares a shot when three things hold.

- The goal's waypoint is in zone 1, behind the door.
- The fastest route from here into zone 1 passes a `DM6_DOOR` link. The flag is then in this marker's `.Z1_task`, which the loader ORs together along that route ([§B.4](appendix-b-waypoint-format.md#sec-b-4)).
- The door can be shot: `.takedamage` is set while it is shut and again as soon as it starts to close.

The step then traces up to 2048 units from 16 units above the bot, parallel to the line from the bot's origin to a point 40 units below the door's marker point, so the trace passes 24 units below the marker point. If the trace hits the door, `DM6_DOOR` goes into `.path_state`, and [Chapter 6](06-looking-and-firing.md)'s SetMouse, `SelectWeapon` and `SetFireButton` shoot the door open. When the door is open the flag is removed.

On dm4 and ztndm3 no goal is ever in a zone 1 with a `DM6_DOOR` task, because no link on those maps carries the flag ([Table B.2](appendix-b-waypoint-format.md#table-b-2)).

### A door link with the goal elsewhere

A `DM6_DOOR` link from the file taken while the goal is outside zone 1 keeps its flag, because the door task runs only for a goal in zone 1. The bot then looks at the open door with `NOTARGET_ENEMY` until SetMouse, later in the same think, drops both ([§6.4](06-looking-and-firing.md#sec-6-4)). The door stays the look target until something replaces it. If the door has already started to close, SetMouse keeps the flag instead and aims at the door to shoot it, as in the door task.

### When no candidate scores {#no-candidate}

If no candidate scores, `linked_marker_` keeps the linked marker the bot already had and `.path_state` takes `new_path_state`, a global that still holds the description chosen by the last step of any bot. That needs a bot with no goal, because staying is a candidate only with a goal, at a marker without links or with every link refused.

Each map has one map entity without links (dm4 m50, dm6 m50, ztndm3 m2). A bot whose touch marker is the world entity after the spawn fallback ([§1.5](01-one-server-frame.md#sec-1-5)) would reach the same case, but `UpdateGoal` fails on the world's missing desire function first ([§4.3](04-choosing-a-goal.md#sec-4-3)).

## 5.8 Choosing the key {#sec-5-8}

A link says where to go. A player goes there with keys, and so does the bot. SetArrows runs on every think and turns the direction to the linked waypoint into one of eight keys.

```text
if a hazard or a fast turn has taken the key: leave it alone
else if there is time left for the link:
    direction = straight toward the linked waypoint
    if the player it is looking at faces this way: add a random sideways push
    press the key nearest that direction
else:
    the bot is lost: head for the nearest waypoint in sight
```

[Table 5.7](#table-5-13) adds the values that this choice reads to those of [Table 5.3](#table-5-2).

###### Table 5.7 — State read when choosing a key {#table-5-13}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.arrow_time`, `.arrow_time2` on the bot | float fields, time | a hazard or turning rule has taken the key | `NewVelocityForArrow`, `AvoidEdge`, `RunAlongEdge` ([Chapter 8](08-avoiding-hazards.md)); `PlayerPostThink_apply` 1365 | SetArrows 1924–1926 |
| `.dodge_amount` | float field of a bot, factor | skill setting, skill × 0.01 | `SetAttribs` (`botimp.qc` 56) | SetArrows 1976–1978 |
| `.firepower` of the look target | float field of a player, rating | the enemy's weapon rating ([§4.4](04-choosing-a-goal.md#sec-4-4)) | `UpdateWeapons` | SetArrows 1976–1978 |
| `.obstruction_normal` | vector field of a bot | the horizontal normal of a wall the bot is pressing against | `obstruction` ([Chapter 7](07-moving-like-a-player.md)) | SetArrows 1973–1981 |
| `.arrow` | float field of a bot | the key: one of eight arrows, or 0 | SetArrows; [Chapter 7](07-moving-like-a-player.md) and [Chapter 8](08-avoiding-hazards.md) | `VelocityForArrow` |

### Following the link {#follow-link}

Until the link's time runs out, the desired direction `dir_move` is the unit vector from the bot to the linked marker's point.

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
// [lines omitted]
}
```

If the bot chose to stay, the direction is zero unless the marker is the goal item and the item is present. So a bot waiting for an item to respawn, or standing at its enemy's waypoint, presses no key except a dodge.

### Dodging {#dodging}

A bot that is being aimed at adds a sideways step to its run. It does so only on the ground, only when its look target is a player, and not on a `DIFFICULT` link. Then it asks two questions. Is that player facing me, within 90 degrees? And to which side of me are they aiming? It pushes away from that side, by a random amount.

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

`desired_yaw` is the direction from the look target to the bot and `yawerror` its angle from the look target's own view, so the test `fabs(yawerror) < 90` asks whether the player is facing within 90 degrees of the bot. If so, the push is added along the bot's right-hand axis `v_right`, with size up to `dodge_amount` × firepower × 0.01. Dodging is skill setting times general logic over the enemy's weapons.

At skill 100 `dodge_amount` is 1, and an enemy with the maximal ordinary rating of 100 ([§4.4](04-choosing-a-goal.md#sec-4-4)) makes the push up to as long as the direction to the link. That turns the bot up to 45 degrees off the link when the link lies straight ahead of its view. It turns it up to nearly 90 degrees when the link lies to one side, where a full push against that side cancels the direction and no key is pressed. At skill 0 there is no dodge at all.

The sign moves the bot away from the side the player aims at, provided the bot is facing its look target. We infer this from the geometry, since the bot's `v_right` points to the player's left only while the two face each other.

#### Pressed against a wall

If the bot is pressing against a wall (`.obstruction_normal` non-zero, set by [Chapter 7](07-moving-like-a-player.md)'s `obstruction`), the dodge is replaced by a random push of up to one unit away from the wall. This side-step happens only inside the dodge test, so a bot pressing against a wall with nobody aiming at it does not side-step here; [Chapter 8](08-avoiding-hazards.md)'s `AvoidHazards` handles that case.

### The nearest of eight keys {#table-5-10}

A player's movement keys point in eight directions relative to the view. `BestArrowForDirection` compares `dir_move` with each and takes the one at the smallest angle. It measures the angle by a dot product: the larger the product with a unit vector, the closer the direction. Out of water the vertical part of `dir_move` is dropped first.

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

The directions come from where the bot is looking, `v_forward` and `v_right` from `makevectors(self.v_angle)`. The omitted lines test forward-right and right in the same way. Left reuses the right dot product with its sign changed, and back, back-left and back-right reuse the forward ones in the same way. If no direction has a positive dot product, as when `dir_move` is zero, `best_arrow` stays 0 and no key is pressed.

[Figure 5.3](#f32) illustrates the comparison for a horizontal desired vector 30 degrees to the right of the view.

###### Figure 5.3 — Choosing the nearest direction key {#f32}

![Eight view-relative arrows with a desired direction between forward and forward-right, closer to forward-right](/figures/f32_arrow_choice.svg)

*Exact illustrative horizontal comparison for a unit desired vector, using the 0.875 diagonal factor in botutil.qc; not a recorded move.*

The forward dot product is cos(30°) ≈ 0.866, the forward-right dot product is cos(41.2° − 30°) ≈ 0.981, and the right dot product is 0.500. Forward-right wins. This is a key choice, not a request to rotate the player by 30 degrees. The key is relative to the view, so a bot that looks one way and runs another is simply strafing.

#### How far off the key can be

The diagonals are `normalize(v_forward ± 0.875 v_right)`, 41.2 degrees off the forward axis. That is the same diagonal `VelocityForArrow` applies when the key is pressed (`botphys.qc` 180–193: 0.6585046 / 0.7525767 = 0.875), so the choice and the motion agree; the 0.875 itself is [Chapter 7](07-moving-like-a-player.md)'s to explain.

The boundaries between arrows lie at 20.6, 65.6, 114.4 and 159.4 degrees, so the key's direction can be up to 24.4 degrees off the desired one. The next think, about 0.2 seconds later, chooses again.

#### Back keys in NetQuake

In the NetQuake build the three back arrows are offered only once `.teleport_time` has passed (lines 47–50 and 71–73). This mirrors the NetQuake engine, which ignores a backward move until `teleport_time`, a "hack to not let you back into teleporter" in its comment (id Software, 1999, WinQuake `sv_user.c` `SV_AirMove`). `VelocityForArrow` drops the back key in the same case ([§7.5](07-moving-like-a-player.md#sec-7-5)).

### When a hazard or a turn has the key {#hazard-has-key}

While `.arrow_time` is in the future, something else chose `.arrow` within the last moment, and SetArrows leaves the key alone. `NewVelocityForArrow` holds a hazard's arrow for 0.15 seconds. `PlayerPostThink_apply` releases the key whenever the bot turns faster than its `stop_turn_speed`, renewing `.arrow_time` one frame at a time ([Chapter 6](06-looking-and-firing.md) to [Chapter 8](08-avoiding-hazards.md)).

If `.arrow_time2` is also in the future, which `AvoidEdge` and `RunAlongEdge` set when they turn the bot back from an edge ([Chapter 8](08-avoiding-hazards.md)), the link is treated as hard. The first such think adds `DIFFICULT` to the path state, which stops the dodge and, once `.arrow_time2` has passed, allows the air turning of [§7.6](07-moving-like-a-player.md#sec-7-6). It does not move the look target or set `NOTARGET_ENEMY`, because only `frogbot_marker_touch` does that, from the chosen link.

Each later such think, with probability 0.5, abandons the link, makes the current marker its target with path state 0 and replans 0.3 seconds later. If the edge keeps turning the bot back, it gives up on the link at the third such think on average, about 0.4 seconds after the first, or at the second if the link already carries `DIFFICULT` from the file.

### The lost way {#lost-way}

When `.linked_marker_time` runs out, the bot gives up the link: `.old_linked_marker` is cleared, the nearest marker in sight becomes the linked marker for 5 seconds, and the path state is cleared. The cleared `.old_linked_marker` makes the next think run a fresh step at whatever marker the bot is touching. The same branch ends a deliberate pause, after 0.3 seconds.

## 5.9 What each description bit changes {#sec-5-9}

[Table 5.1](#table-5-flags) gave the flags in plain words. They are map data: Field typed each one into the waypoint file for a particular link. [Table 5.8](#table-5-3) says where the code acts on each, and how often each map uses it.

###### Table 5.8 — Description bits on the route, their effects and their counts {#table-5-3}

| Name | Effect while the bot follows such a link | Where | dm4 | dm6 | ztndm3 |
|---|---|---|---:|---:|---:|
| `DIFFICULT` | look at the next marker; ignore enemies; no dodge; air turning ([Chapter 7](07-moving-like-a-player.md)) | `frogbot_marker_touch` 1082–1087; SetArrows 1928, 1961; `VelocityForArrow` (`botphys.qc` 86) | 15 | 10 | 4 |
| `NO_LOOK` | none here; the link's target is never a place to look | `EvalLook` ([Chapter 6](06-looking-and-firing.md)) | 0 | 47 | 0 |
| `WAIT_GROUND` | the next touch counts only on the ground or swimming | `frogbot_marker_touch` 903–906 | 7 | 1 | 1 |
| `DM6_DOOR` | refused until the door has moved 64 units; at run time, the door task | `EvalPath` 826–830; `frogbot_marker_touch` 1061–1093; [Chapter 6](06-looking-and-firing.md) | 0 | 5 | 0 |
| `SHORT_HAZARD` | none by value | none | 2 | 0 | 0 |
| `JUMP_LEDGE` | press jump when the next marker is a reachable ledge | `AvoidHazards` ([Chapter 8](08-avoiding-hazards.md)) | 4 | 6 | 3 |
| `LOOKAHEAD` | scored by route time and danger from the target's `.P0`; omits the second link's time | `EvalPath` 838–842 | 9 | 15 | 4 |
| `HIGH_ENOUGH` | refused while the bot is more than 18 units below the current marker | `EvalPath` 832–836 | 0 | 1 | 0 |
| bits 1, 2 and 8, unnamed | none by value | none | 0 | 125, 19, 1 | 0 |
| any | non-zero: keep the current look target instead of `BestLook` | `frogbot_marker_touch` 1080–1096 | 26 | 168 | 10 |

*Counts are links whose description has the bit; a link with several bits counts once in each row. The last row counts links with any description. The counts and the value of each bit are in [Table B.2](appendix-b-waypoint-format.md#table-b-2), recounted by the project's waypoint parser.*

A missing or wrong bit shows up as a failure of the matching behavior, and the code cannot notice it.

- **A ledge link without `JUMP_LEDGE`** never jumps. The bot runs into the wall below the ledge until SetArrows' 5-second timer sends it back to `LocateMarker`, which will usually choose the same link again.
- **A link without `WAIT_GROUND`** whose path brushes the next marker's box in mid-air lets the bot choose from the air and turn before it lands, which on a ledge can drop it back.
- **A hard link without `DIFFICULT`** lets the bot turn toward an enemy and dodge during a jump.
- **A link onto a level that the bot reaches from below, without `HIGH_ENOUGH`,** can send it on along the upper level before it is there.

## 5.10 Doors, teleporters and other movers on the route {#sec-5-10}

A route on the three supported maps passes id's movers where the map has them, and the bot's step treats them as markers. Two kinds matter here, the dm6 door and teleporters.

### The dm6 door {#table-5-11}

The dm6 door, m41, is a shootable `func_door`: `map_dm6.qc` names it `dm6_door`. Everything the path step needs from it is in two fields: `.takedamage`, true while shut and again from the moment it starts to close, and `.origin_x`, how far it has moved. The door is also a marker that a bot touches: as a door with health it gets `marker_touch` ([§5.3](#sec-5-3)).

When a shot takes the last of the door's health, four of id's functions run, each modified by Field.

1. `door_killed`, called by id's damage code, restores the door's health, sets `.takedamage` to 0 and calls `door_use`.
2. `door_use` runs `door_go_up` on the door and every door linked to it.
3. `door_go_up` starts the move with `SUB_CalcMove` and fires the door's targets with `SUB_UseTargets`.
4. After its wait at the top, `door_go_down` closes it and, because the door has a `max_health`, sets `.takedamage` again.

`door_use` matches id's `door_use` at only 24% because Field moved the body of id's `door_fire` into it; the other three keep 84% to 89% of id's text. None of Field's changes alters this contract.

### Teleporters and other movers {#table-5-14}

Teleporters exist as a marker type, and `LocateMarker`, `ExplodeAlert` and `TravelTime` handle them, but the stored files do not say which of the three maps has one.

A bot can in principle set off more of id's machinery: `button_fire` and `button_killed` in `buttons.qc`, `multi_trigger`, `multi_killed` and `multi_use` in `triggers.qc`, `fd_secret_use` in `doors.qc`, and the traps `LaunchLaser` and `spikeshooter_use` in `misc.qc`. The touch functions of buttons and secret doors call `check_marker`; the triggers and traps have no touch function that does. Without the maps' entity lists we cannot confirm that a bot on dm4, dm6 or ztndm3 reaches any of them.

The same holds for lifts and trains, whose touch functions `plat_center_touch` and `train_touch` (`plats.qc`) also call `check_marker`. All of these are id's code as modified by Field, except `multi_use`, which is id's unchanged, and `train_touch`, which is Field's; this chapter does not walk them.

## 5.11 The dm6 duel: from m121 to the opponent {#sec-5-11}

The bot holds the rocket launcher, its goal is the opponent ([§4.9](04-choosing-a-goal.md#sec-4-9)), and the opponent's touch marker is m58. The positions of map entities such as m23 and m41 are unknown without dm6's entity list, so their route times cannot be computed. That the bot takes m57 is therefore an assumption of the example.

### Choosing at m121

At marker m121, `frogbot_marker_touch` runs. The goal is a player, so `.goal_respawn_time` is the time of the choice and `goal_late_time` is negative: no candidate is early. $t_{\text{current}}$ is the route time from m121 to m58, 1.6866 seconds along the route if that is the fastest (the four link times of [Table 2.7](02-the-waypoint-graph.md#table-2-7)). Four links are scored after "stay":

- **P0 → m57, with `DIFFICULT`, `WAIT_GROUND`, `JUMP_LEDGE` and `LOOKAHEAD`.** `LOOKAHEAD` scores it from m57's `.P0`, m122: $t_{\text{remaining}}$ = 0.4991 + 0.3042 = 0.8033 s, which is below $t_{\text{current}}$, so the term is 30 − (0.3643 + 0.8033) = 28.83 at skill 100, plus direction and noise.
- **P1 → m41, no description.** The door is shut, so m41 is scored like any marker.
- **P2 → m23, no description.** m23 is an item, goal 11, in m121's own zone 9, away from the opponent.
- **P3 → m112, with `DM6_DOOR`.** The door's `origin_x` is 0, so the link is refused.

Under that assumption m57 wins and `.path_state` takes its four flags. `DIFFICULT` makes the bot look at m57 and ignore the opponent until the next step; it also stops the dodge. SetArrows aims at m57, and since the bot is looking at m57, `BestArrowForDirection` returns `FORWARD`. [Chapter 8](08-avoiding-hazards.md)'s `AvoidHazards` presses jump on `JUMP_LEDGE`.

### Landing at m57

On the way up, a touch of m57's box in mid-air is ignored, because of `WAIT_GROUND`. When the bot lands on m57, the step runs ([Table 5.2](#table-5-markers)). P0 → m122 carries `HIGH_ENOUGH`; the bot is on m57's floor, so the link stands, and we assume that it improves position and wins.

`NOTARGET_ENEMY` is cleared, and because `HIGH_ENOUGH` makes the path state non-zero the bot keeps looking at m57 rather than calling `BestLook`. On this leg it hears the opponent's shot and turns to it ([§3.8](03-noticing-an-enemy.md#sec-3-8)).

### On to the opponent

At m122 the link to m120 has no description, so the path state becomes 0, but the bot is looking at a player and does not call `BestLook`. Now the dodge applies. On the ground, looking at the opponent, and with the opponent facing within 90 degrees, the bot adds a random sideways push of up to `dodge_amount` × firepower × 0.01 = 1 × 10 × 0.01 = 0.1 against the opponent's shotgun rating of 10, a small one. The key is whichever arrow is nearest that direction relative to the bot's view of the opponent; which arrow that is depends on geometry the stored files do not give.

At m120 the link to m58 improves the route time and wins. At m58, the opponent's own waypoint, no link can improve on a route time of 0, so staying competes with links short enough not to be "way off track". If it stays, SetArrows sets no direction, and the bot presses only the dodge until 0.3 seconds pass and it steps again. What the bot does at its enemy is [Chapter 6](06-looking-and-firing.md)'s.

## 5.12 What following a route depends on {#sec-5-12}

[Table 5.9](#table-5-4) lists every tuned constant on this path, and [Table 5.10](#table-5-5) classifies every decisive input.

###### Table 5.9 — Tuned constants of route following {#table-5-4}

| Where | Constant | Value | Unit |
|---|---|---|---|
| `check_marker` 58; `PutClientInServer` (`client.qc` 656) | time without a touch before locating | 5 | s |
| `LocateMarker` 87, 98 | search radius; penalty for a blocked line | 1000; 1000 | units |
| `frogbot_marker_touch` 1050–1052, 923; SetArrows 1934, 1995 | time to reach the linked marker; pause after staying | 5; 0.3 | s |
| `frogbot_marker_touch` 983–986 | random margin on lateness; its threshold | up to 5 or 10; 2.5 | s |
| `frogbot_marker_touch` 982 | "way off track" margin | 1.25 | s |
| `frogbot_marker_touch` 955–967 | rocket prediction: enemy ready within; probability; height; reach of the aim | 0.2 s; 0.5; 16; 500 | s; per step; units; units |
| `EvalPath` 845–846 | weights of direction and noise | 1; 1 | points |
| `EvalPath` 857; `ExplodeAlert` 1602 | danger radius | 200 | units |
| `EvalPath` 868 | danger penalty | 2.5 | points, as seconds |
| `GrenadeAlert1` 1640; `W_Attack` 1120 | grenade alert start; first alert period | 1; 0.75 | s |
| `RocketAlert` 1647, 1652 | alert period; trace scale | 0.5 s; 600 | s; seconds of flight |
| `teleport_touch` 349–350 | telefrag avoidance | 0.5 | s |
| `frogbot_marker_touch` 1065–1068 | door trace: start height, aim below the point, length | 16; 40; 2048 | units |
| SetArrows 1930 | abandoning a link held at an edge | 0.5 | per think |
| SetArrows 1971, 1976–1978 | dodge cone; scale on firepower | 90; 0.01 | degrees; per rating point |

*The danger radius is larger than the 160 units of `T_RadiusDamage`. The rocket's trace scale only needs to reach a wall. The telefrag time has the comment "avoid telefrag".*

###### Table 5.10 — Decisive inputs of route following {#table-5-5}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `frogbot_marker_touch`, `EvalPath` | links `.P0`–`.P5` from the current marker | map data | dm6: 446 links | the waypoint file |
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
| all of [Table 5.9](#table-5-4) | the 15 rows | tuned constant | | |
| `EvalPath` 880 | the horizon $H$ | skill setting | `.lookahead_time` 5–30 s | [Table 1.7](01-one-server-frame.md#table-1-6) |
| SetArrows 1976–1978 | dodge size | skill setting | `.dodge_amount` 0–1 | [Table 1.7](01-one-server-frame.md#table-1-6) |
| `check_marker`, `FrameAI` 1823 | nearest touched marker; locate after silence | general logic | | |
| `LocateMarker` | nearest marker in sight, teleporters excluded | general logic | | |
| `frogbot_marker_touch` 910–942 | goal item here, backpack here, intermediate marker | general logic | | |
| `EvalPath` 845–846 | direction agreement with the bot's velocity | general logic | | |
| `EvalPath` 872–883, `frogbot_marker_touch` 976–986 | route-time comparison: early, improves, way off, neither | general logic over map data | s | [Chapter 2](02-the-waypoint-graph.md)'s tables |
| `EvalPath` 848–869; `ExplodeAlert`, `RocketAlert`, `GrenadeAlert1/2` | the danger window | general logic | | |
| `frogbot_marker_touch` 952–973 | rocket prediction when the enemy cannot see the bot | general logic | | |
| `teleport_touch` | teleporter danger and re-location of bots heading for it | general logic | | |
| `EvalPath` 887–892, `frogbot_marker_touch` 1046–1047 | best score; the description becomes `.path_state` | general logic | | |
| SetArrows 1924–1940 | a hazard holds the key; give up a link held at an edge | general logic | | with [Chapter 8](08-avoiding-hazards.md)'s timers |
| SetArrows 1945–1957 | direction to the linked marker; none while staying | general logic | | |
| SetArrows 1959–1972 | dodge when on the ground, looking at a player who faces the bot | general logic | | |
| SetArrows 1973–1981 | side-step from a wall inside the dodge | general logic | | `.obstruction_normal` from [Chapter 7](07-moving-like-a-player.md) |
| `BestArrowForDirection` | largest dot product of eight arrows | general logic | | |
| SetArrows 1990–1997 | lost way: `LocateMarker`, clear the path | general logic | | |

*At default settings the table has 8 rows of map data, 15 tuned constants, 4 derived constants, 2 skill settings and 15 of general logic. No row here is gated by a server option; the NetQuake build's back-arrow rule is a build variant, not a setting.*

Route following is the part of the Frogbot where the waypoint file does the most visible work. Which steps exist, which are hard and how a hard step is taken are all typed by hand, eight rows of the table. The choice among the steps is a short general rule over [Chapter 2](02-the-waypoint-graph.md)'s computed times, made noisy on purpose. The tuned constants are timers and margins rather than preferences: how long to try a link, how wide a blast is, how far off track is too far.

## What this means in practice {#practical-meaning}

You can predict the bot's next step in the same way. From its waypoint, take the connection with the shortest total time to the goal. Allow a second or two for momentum and chance, and all but rule out any connection near a coming explosion.

The result is only as good as the waypoint file. The bot cannot choose a connection that nobody marked. If the note for a jump up to a ledge is missing, it runs at the ledge until it gives up, and then it will usually try the same step again. Gaps are different, because the bot can test those for itself ([Chapter 8](08-avoiding-hazards.md#practical-meaning)).

Skill matters less here than in a fight. It sets how strongly the bot dodges and how far away a goal can be and still pull it along. It also affects how well the bot judges when to stop waiting for an item.

If you write QuakeC and want to add or fix a link, edit the waypoint file ([Appendix B](appendix-b-waypoint-format.md#sec-b-4)): add the target to a free slot `.P0`–`.P5` of the source marker and, if the step is hard, its description. A link up a ledge needs `JUMP_LEDGE` to jump, usually `WAIT_GROUND` so that the next choice waits for the landing, and `DIFFICULT` so that the bot keeps its eyes on the ledge. Field's dm6 link m121 → m57 also has `LOOKAHEAD`. Give a plain link no description, because any bit, even an unnamed one, stops the bot choosing a new place to look.

If a bot stalls at a spot, look for a link it keeps choosing and cannot complete. If it falls, look for a missing `JUMP_LEDGE` or `WAIT_GROUND`, or a link that crosses a gap [Chapter 8](08-avoiding-hazards.md)'s checks cannot see. A port to another mod keeps `EvalPath` and `BestArrowForDirection` almost unchanged but must carry the waypoint files and, for any map with a door like dm6's, new code.

## 5.13 Other implementation details {#sec-5-13}

`EvalLook` and `BestLook`, which choose where to look along the route, are explained in [§6.3](06-looking-and-firing.md#sec-6-3). The jump on `JUMP_LEDGE`, the edge checks that set `.arrow_time2` and `NewVelocityForArrow` are [Chapter 8](08-avoiding-hazards.md)'s. `VelocityForArrow`, which turns the key into acceleration, and `obstruction`, which sets `.obstruction_normal`, are [Chapter 7](07-moving-like-a-player.md)'s. The `MANUAL` editor's commands that cycle a link's description (`marker.qc` 1469–1483, 2561–2606) are outside this book ([Appendix B](appendix-b-waypoint-format.md#sec-b-4)).

## 5.14 What changed in Frogbot 0.13 {#sec-5-14}

In 0.13, Field's later test version, `EvalPath` and `frogbot_marker_touch` move to `botpath.qc` and keep 76% and 53% of their text, and the explosion alerts move to `bothazd.qc`. `EvalPath` loses the `LOOKAHEAD` and `HIGH_ENOUGH` tests, whose bits are no longer defined, and reads danger and route time from the link's own target, so the discount of [§5.5](#sec-5-5) is gone.

`EvalPath` gains a test that refuses a link without a `REVERSIBLE` bit when a flag `path_normal` is off, though every run-time assignment we found sets it on ("FIXME: AI set this") and only the load-time route calculation in `route_calc.qc` switches it off, and, under a `beQuiet` flag, a 2.5-point penalty for a link to an item that is present, is not the goal and would be picked up ("try not to make noise").

While the bot runs away, `frogbot_marker_touch` scores the links toward a run-away waypoint chosen from the marker's new `.RA0`–`.RA7` links instead of toward the goal.

Dodging moves to `botthink.qc`, also dodges rockets in flight, is switched off by a `NO_DODGE` bit that the loader adds to `JUMP_LEDGE` links and the hazard code adds when it jumps a gap, and its size no longer varies with the enemy's firepower or with skill, because `SetAttribs` fixes `smartness` at 10 and so `dodge_amount` at 1.

`route_lookup.qc` holds the route-time lookups and adds tables of the next marker on each route, but the run-time comparison in `EvalPath` is the same arithmetic as here; we found those tables read only by the load-time code in `route_calc.qc`.

Today's bots descend from 0.13 ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)) and still read hand-made waypoint files.
