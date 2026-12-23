---
title: "Chapter 6: Looking, aiming and firing"
weight: 60
---

*Where does the bot look, which weapon does it hold, and when does it press fire?*

It usually looks at its enemy when it can see one, and otherwise at a waypoint a step or two ahead. Its view turns as if a hand were moving a mouse, so it can lag, overshoot and need time to settle. It picks its weapon from a fixed order, limited by ammunition, by the enemy's estimated distance and by the risk of killing itself with its own blast.

Firing is a separate decision. When the weapon is ready, the bot checks its aim two to ten times a second, depending on skill. It fires if the error is within a limit that is partly random. No random error is added to the aim itself. Shots miss because the trigger can go before the view has settled, because the target moves and because some weapons spread.

Up to 100, a higher skill makes the bot follow a moving target more closely, turn harder, check the trigger more often and accept less error. It does not always make the view settle sooner. Above 100, the bot also bends its shots toward the target.

## Part 1: Looking and aiming {#part-aim}

This part covers [§6.1](#sec-6-1) to [§6.5](#sec-6-5). It follows the view, from the choice of something to look at to the frame-by-frame turn toward it. [Part 2](#part-fire) covers the weapon and the trigger.

## 6.1 Where looking, aiming and firing happen {#sec-6-1}

The work is spread over one server frame. Two names recur. The *fire clock* is the time kept in `.fire_nextthink`, when the trigger is next due to be checked. The *turning block* is the part of `PlayerPostThink_apply` that turns the view. In outline:

```text
about every 0.2 seconds, in the bot's think:
    if there is nothing to look at, choose something            (6.3)
    work out where to aim and how hard to push the mouse        (6.4)
    on 4 thinks in 10, consider another weapon                  (6.6)
on every frame:
    if the fire clock is due, press or release fire             (6.7)
    let the engine move the bot
    change weapon if asked, and shoot if fire is down           (6.8)
    turn the view a little                                      (6.5)
```

### Three things to keep apart {#three-aims}

It is easy to say that a bot aims and mean three different things. [Table 6.1](#table-6-1) separates them, and the rest of the chapter keeps to these names.

###### Table 6.1 — Desired aim, actual view and firing test {#table-6-1}

| Name | What it is | Where it is kept | When it changes |
|---|---|---|---|
| desired aim | the angles that would put the view on the target, moved ahead for a rocket, grenade or nail | the global `desired_angle`, which SetMouse fills and uses at once | at every think |
| actual view | the angles the bot is facing, which its shots follow | `.real_pitch` and `.real_yaw`, and rounded in `.v_angle` | on every frame |
| firing test | is the actual view close enough to the target now? | worked out afresh in `SetFireButton` | when the fire clock is due, every 0.1 to 0.5 seconds |

*The one exception is the high-skill shot correction ([above skill 100, §6.7](#above-100)), which changes `.v_angle` for one shot.*

The desired aim can be exact while the actual view is still on its way there. The trigger judges the view, not the desired aim, and it does not wait for the two to meet.

### Where the blocks run {#where-the-blocks-run}

Three blocks of `FrameAI` and one block of `PlayerPostThink_apply` do this work ([Table 1.4](01-one-server-frame.md#table-1-4)). In the think pass, `FrameAI` → SetMouse comes after the enemy ([§3.4](03-noticing-an-enemy.md#sec-3-4)), the goal ([§4.1](04-choosing-a-goal.md#sec-4-1)) and the path step ([§5.1](05-following-a-route.md#sec-5-1)). It chooses a look target if there is none, finds the desired aim and sets the turning accelerations. `FrameAI` → SelectWeapon follows and may ask for another weapon.

After the think comes the *fire check*, on every frame. It asks only whether the fire clock is due. If it is, `SetFireButton` makes a *fire decision* ([§1.4](01-one-server-frame.md#sec-1-4)). Later in the frame, after the engine has moved the bot, `FrogbotPostPhysics` calls `PlayerPostThink_apply`. That changes weapon on a pending impulse, calls `W_Attack` if the fire button is down, and then turns the view.

[Figure 6.1](#f33) follows the eight stages in frame order. The [diagram key](00-diagram-key.md) explains the shapes. The solid arrows show execution order. They do not mean that each stage runs unconditionally.

###### Figure 6.1 — Look, aim and fire in one frame {#f33}

![Eight stages from choosing a look target to applying the view, with skill inputs, intermediate fields, weapon impulse, fire button and fast-turn movement cancellation](/figures/f33_aim_pipeline.svg)

*Frame-order schematic; the weapon change is applied before the attack, and the view turns afterward. The fire clock is separate from the ordinary think. Weapon selection and the attack have no direct skill input; `SetFireButton` writes `.button0_`, which the fire think copies to `.button0`.*

[§C.11](appendix-c-function-index.md#sec-c-11) lists every function of this chapter with its lines and its callers.

## 6.2 What the pipeline reads and writes {#sec-6-2}

The tables here are for looking things up. A trailing underscore marks a global copy that lasts for one think, as in earlier chapters. [Table 6.2](#table-6-2) holds what the bot looks at and why.

###### Table 6.2 — Target and route state {#table-6-2}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.look_object`, `look_object_` | entity field; global copy | what the bot aims at: a player, a marker, or nothing | SetEnemy, `check_sound`, `T_Damage` ([Chapter 3](03-noticing-an-enemy.md)); `frogbot_marker_touch` ([Chapter 5](05-following-a-route.md)); `BestLook`; SetMouse's aim trace | SetMouse, `SetFireButton`, `DesiredWeapon`, `armor_touch` |
| `.enemy`, `enemy_` | entity field; global copy | the player the bot means to fight | `BestEnemy`, `T_Damage` ([Chapter 3](03-noticing-an-enemy.md)); SetMouse's aim trace | `BestLook`, SetMouse, `DesiredWeapon` |
| `.enemy_dist` | float field, units | the distance to it, true when seen, half the route length when chosen unseen | `BestEnemy`, SetEnemy ([§3.3](03-noticing-an-enemy.md#sec-3-3)) | `DesiredWeapon`, `RocketSafe` |
| `.linked_marker`, `linked_marker_` | entity field; global copy | the marker the bot is walking to | `armor_touch` and those of [Table 5.3](05-following-a-route.md#table-5-3) | `BestLook` |
| `.path_state` | float field, bits | the chosen link's description; `DM6_DOOR` matters here | `frogbot_marker_touch`, SetMouse and those of [Table 5.3](05-following-a-route.md#table-5-3) | SetMouse, `SelectWeapon`, `SetFireButton` |
| `.state & SHOOT_GROUND` | one bit of a field | aim at the floor below the target | SetMouse | `SetFireButton` |
| `.state & CLEAR_SHOT` | one bit of a field | the last aim trace was clear | SetMouse | SetMouse, `SetFireButton` |
| `.state & HURT_SELF` | one bit of a field | hurt yourself to wear down armor | set by `armor_touch`; cleared by `SelectWeapon`, `SetFireButton` and `frogbot_marker_touch` | SetMouse, `SelectWeapon`, `SetFireButton` |
| `.state & NOTARGET_ENEMY` | one bit of a field | ignore enemies until the next step | `frogbot_marker_touch`; cleared by SetMouse once the dm6 door is open, and by `PlayerPain` | SetEnemy, `check_sound` |

[Table 6.3](#table-6-3) holds the view. Its first four rows are what one think leaves for the frames that follow, and the rest is what each frame changes.

###### Table 6.3 — View and movement state {#table-6-3}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.pitch_tangent`, `.yaw_tangent` | vector fields | direction of a unit of angular motion, scaled by `.mouse_vel` over distance | SetMouse | SetMouse, turning block |
| `.track_pitchspeed`, `.track_yawspeed` | float fields, degrees/s at skill 100 | the look target's angular velocity as the bot's view should follow it | SetMouse | SetMouse, turning block |
| `.pitchaccel`, `.yawaccel` | float fields, degrees/s² | turning acceleration, the push on the mouse | SetMouse | turning block |
| `mouse_friction` | global, degrees/s | 5400 degrees per second squared times the frame time ([§1.3](01-one-server-frame.md#sec-1-3)) | `StartFrame` | turning block |
| `.pitchspeed`, `.yawspeed` | float fields, degrees/s | the emulated mouse's own turning speed | turning block | SetMouse, turning block |
| `.real_pitch`, `.real_yaw` | float fields, degrees | the actual view, unrounded | turning block; spawns and teleporters | turning block; `SetFireButton` (pitch) |
| `.v_angle` | vector field, degrees | the actual view rounded to 360/256 degrees | turning block; `SetFireButton` above skill 100 | SetMouse, `BestLook`, `SetFireButton`, `W_Attack` |
| `.arrow`, `.arrow_time` | float fields | the movement key and a time before which SetArrows keeps it ([§5.8](05-following-a-route.md#sec-5-8)) | SetArrows; turning block on a fast turn | SetArrows; the movement code |

[Table 6.4](#table-6-4) holds the weapon and the trigger, which belong to Part 2.

###### Table 6.4 — Weapon and trigger state {#table-6-4}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `desired_weapon` | global | the weapon wanted | `DesiredWeapon`; `SetFireButton` for the dm6 door | `CheckNewWeapon` |
| `.impulse` | float field | a weapon-change request, 1 to 8 | `CheckNewWeapon`, `SelectWeapon`; cleared by `PlayerPostThink_apply` | `SetFireButton`, `PlayerPostThink_apply` |
| `.button0_`, `.button0` | float fields | the bot's fire button, and the copy that id's code reads | `SetFireButton`, the fire check; the copy by the fire check | the fire check, `armor_touch`; the copy by `PlayerPostThink_apply` |
| `.fire_nextthink` | float field, time | when the next fire decision is due | the fire check | the fire check |
| `.attack_finished` | float field, time | id's refire time | `W_Attack` and the weapon functions; 0 at a spawn | `SetFireButton`, `PlayerPostThink_apply` |

### Two values from Chapter 4 {#two-values-from-chapter-4}

`.total_damage` is the damage the bot can take before it dies, written by `UpdateTotalDamage` and read here by `RocketSafe`. `.firepower` is the rating of a player's weapons, written by `UpdateWeapons` and read here by `T_Damage`. [§4.4](04-choosing-a-goal.md#sec-4-4) explains both.

## 6.3 Where to look: `BestLook` and `EvalLook` {#sec-6-3}

Choosing a look target is not turning the view. This section settles only *what* the bot looks at. The view starts to move in [§6.4](#sec-6-4).

### When the bot needs a look target {#when-the-bot-needs-a-look-target}

SetEnemy clears the look target when a player it was looking at goes out of sight ([§3.4](03-noticing-an-enemy.md#sec-3-4)). SetMouse then finds none, and opens by asking for one.

*From `botai.qc`, `FrameAI()` (Field's code), the opening of the SetMouse block.*

```c
self.state = self.state & NOT_SHOOT_GROUND_CLEAR_SHOT;

if (!look_object_)
    BestLook();
```

The path step is the other caller. It calls `BestLook` at a new waypoint when the chosen link has no description and the bot is not looking at a player ([§5.7](05-following-a-route.md#sec-5-7)). Because any link description suppresses that call, many links leave the old look target in place.

### Looking one waypoint ahead

A skilled player glances around the next corner before reaching it. `BestLook` does the same.

```text
with probability .look_anywhere:
    choose a direction to favor:
        toward the enemy, if it can be seen from the bot or from the next waypoint
        otherwise a blend of the way the bot is moving and the way it is facing
    for each waypoint linked from the one the bot is walking to:
        score = agreement with that direction + a random number from 0 to 1
    look at the waypoint with the best score
otherwise:
    look at the waypoint the bot is walking to
```

`.look_anywhere` is 0 at skill 0 and 1 at skill 100, and `BestLook` is the only place that reads it.

*From `botai.qc`, `BestLook()` (Field's code).*

```c
if (random() < self.look_anywhere)
{
    best_score = -1000000;

    linked_marker_origin = linked_marker_.absmin + linked_marker_.view_ofs;

    if (enemy_)
    {
        traceline(origin_ + '0 0 22', enemy_.origin + '0 0 22', TRUE, self);
        if (trace_fraction == 1)
            look_for_enemy = TRUE;
// [lines omitted]
    if (look_for_enemy)
    {
        dir_look = normalize((enemy_.origin - linked_marker_origin));
    }
    else
    {
        makevectors(self.v_angle);
        dir_look = normalize((self.velocity * inv_sv_maxspeed) + v_forward);
    }

    from_marker = linked_marker_.P0;
    if (from_marker)
    {
        description = linked_marker_.D0;
        EvalLook();
// [lines omitted]
}
else
    look_object_ = linked_marker_;

self.look_object = look_object_;
```

The first omission holds the second trace, from the linked marker, when the bot itself cannot see the enemy. The second repeats the last five lines for links `.P1` to `.P5`.

If the enemy can be seen from the bot's eye or from the linked marker, `dir_look` points from the linked marker to the enemy. Both traces start and end 22 units above the origins, a player's eye height (`.view_ofs_z` = 22, `client.qc` 658). With no enemy in sight, `dir_look` is the bot's velocity as a fraction of `sv_maxspeed` plus its facing direction. The two vectors are added with equal weight and then normalized; the velocity term can exceed unit length.

### Scoring one candidate

`EvalLook` first turns away the neighbors that must not be looked at, then scores the rest.

*From `botai.qc`, `EvalLook()` (Field's code).*

```c
if (description)
{
    if (description & NO_LOOK)
        return;
    if (description & DM6_DOOR)
    {
        if (dm6_door.takedamage)
            return;    // door closed
    }
}

if (from_marker == dm6_door)
{
    if (!dm6_door.takedamage)
        return;    // door open
}

look_score = (dir_look * normalize((from_marker.absmin + from_marker.view_ofs) - linked_marker_origin));
look_score = look_score + random();

if (look_score > best_score)
{
    best_score = look_score;
    look_object_ = from_marker;
}
```

The score is the cosine between `dir_look` and the direction from the linked marker to the neighbor, plus a random number from 0 to 1. Direction and noise have equal weight, as in `EvalPath` ([§5.5](05-following-a-route.md#sec-5-5)). The winner becomes `.look_object`.

Three kinds of neighbor are skipped, all because of map data:

- a link whose description has `NO_LOOK` (47 links, all on dm6);
- a `DM6_DOOR` link while the dm6 door can take damage, which includes while it is closing;
- the door's own marker, m41, while the door is open.

The comments say which state each door test means. For a `DM6_DOOR` link `EvalLook` asks whether the door can take damage, where `EvalPath` asks how far it has moved ([§5.5](05-following-a-route.md#sec-5-5)).

### What the choice does

At skill 100 a Frogbot walking toward a waypoint scores the waypoints beyond it by direction toward its enemy, or along its motion and facing when no enemy is in sight, plus noise. At skill 0 it always looks at the waypoint it is walking to.

A look target chosen here is a marker, so SetMouse aims at it, and an ordinary clear trace to a marker does not authorize fire ([waypoints, §6.7](#marker-shot)). `BestLook` never explicitly selects the enemy itself. The enemy becomes the look target through SetEnemy, hearing, a hit or SetMouse's aim trace ([Chapter 3](03-noticing-an-enemy.md)).

Whatever sets the look target also sets dodging. SetArrows dodges only while the look target is a player who faces the bot ([§5.8](05-following-a-route.md#sec-5-8)), so a look target set by hearing or by a hit starts the dodge too.

### When every candidate is refused

If every candidate is absent or rejected, this branch leaves the previous global `look_object_` unchanged. It has no explicit fallback.

## 6.4 From a target to a push on the mouse: SetMouse {#sec-6-4}

### A hand on a mouse {#mouse-loop}

A player cannot put the crosshair on an enemy in an instant. They see how far off it is, push the mouse that way, ease off as it comes close, and correct what is left. Engineers call this a feedback controller: measure the error, act on it, let the world change, and measure again.

The Frogbot has no mouse, but it aims through one that its code imitates. The imitation has a speed, a push that changes the speed, and friction that always slows it down.

```text
at each think, about 5 times a second:
    find the point to aim at, and from it the desired aim
    error = desired aim − actual view − what the present turn will cover in 0.1 s
    push  = error × a gain set by skill, plus enough to overcome friction
    note how fast the target is moving across the view
on every frame until the next think:
    mouse speed grows by the push and shrinks by friction
    turn the view by the mouse speed + the target's motion − the bot's own motion
```

Two ideas in this loop carry the rest of Part 1.

- **The push is stale between thinks.** The error is measured once per think, and the same push then acts on every frame for about 0.2 seconds. That is why the view can stop short or run past its target.
- **A moving target is followed separately.** The last line does not wait for an error to build up. It turns the view with the target. Engineers call this feed-forward.

The rest of this section is the first half of the loop, in the code's order. [§6.5](#sec-6-5) is the second half.

### The point to aim at {#aim-point}

At the enemy, the bot aims one unit below its origin, roughly the middle of its body. The rocket launcher is different. A rocket that hits the floor beside a player still hurts them, so with that weapon the bot prefers the floor.

*From `botai.qc`, `FrameAI()` (Field's code), SetMouse: the aim point for an enemy.*

```c
if (look_object_ == enemy_)
{
    try_shoot = TRUE;
    rel_pos = look_object_.origin - '0 0 1' - origin_;

    if (self.weapon == IT_ROCKET_LAUNCHER)
    {
        if (vlen(rel_pos) > 96)
        {
            traceline(origin_ + '0 0 16', origin_ + rel_pos - '0 0 22', TRUE, self);
            if (trace_fraction == 1)
            {
                self.state = self.state | SHOOT_GROUND;
                rel_pos_z = rel_pos_z - 38;
            }
        }
    }
}
```

`rel_pos` is the vector from the bot to the aim point. With the launcher and the enemy more than 96 units away, the bot traces from 16 units above its own origin, where `W_Attack` launches a rocket (`weapons.qc` 1187), to a point 23 units below the enemy's origin, just above its feet. If that is clear it sets `SHOOT_GROUND` and aims 38 units lower still.

The aim point is then 39 units below the enemy's origin. A player's box reaches 24 units below its origin (`VEC_HULL_MIN`, `defs.qc` 771), so the point is 15 units under the floor the enemy stands on. This aims for a floor impact near the enemy, but the actual impact and splash depend on geometry and motion.

### Is the line clear? {#aim-trace}

A second trace runs from the bot's launch height along the aim.

*From `botai.qc`, `FrameAI()` (Field's code), SetMouse: the aim trace.*

```c
traceline(origin_ + '0 0 16', origin_ + '0 0 16' + rel_pos, FALSE, self);
if (trace_fraction == 1)
{
    if (try_shoot)
        self.state = self.state | CLEAR_SHOT;
}
else if (trace_ent == look_object_)
{
    self.state = self.state | CLEAR_SHOT;
}
```

`try_shoot` is true when the bot means to shoot, at the enemy or at the dm6 door. Then a clear trace sets `CLEAR_SHOT`, the permission that the firing test asks for. A trace that hits the look target itself sets it in any case.

### Aiming at a waypoint

A marker is aimed at its point. When it is closer than 320 units, the horizontal part of the aim is stretched to 320 units so that the view stays near level. With the launcher in hand the aim is always 38 units low.

### Aiming at the dm6 door {#aim-door}

On a `DM6_DOOR` step the bot aims 39 units below the damageable door's point and sets `try_shoot`. Once the door is open, SetMouse drops the bit and the bot's `NOTARGET_ENEMY` state (`botai.qc` 2032–2045).

### Someone else is in the way

If the aim trace hits another player on an enemy team, that player becomes the enemy and the look target, with `CLEAR_SHOT` set (lines 2075–2082, classified in [Table 3.5](03-noticing-an-enemy.md#table-3-5)).

### How fast the target crosses the view {#tracking}

Next SetMouse works out how fast the view would have to turn just to stay with the target. Only sideways motion counts: a player running straight at the bot stays in the middle of the view. The nearer the target, the faster a given sideways speed sweeps across. So the code takes the sideways part of the target's velocity and divides it by the distance.

[Figure 6.2](#f34) isolates the yaw calculation. The dot product in QuakeC returns a scalar, not another vector: motion directly toward the bot contributes nothing to yaw tracking; motion along the perpendicular contributes its full signed speed.

###### Figure 6.2 — Sideways motion changes yaw {#f34}

![Plan view showing the horizontal direction from bot to target, its perpendicular yaw tangent and the projection of target velocity onto that tangent](/figures/f34_yaw_geometry.svg)

*Conceptual vector diagram, not a map view. The perpendicular is a unit vector; the drawn lengths are illustrative.*

*From `botai.qc`, `FrameAI()` (Field's code), SetMouse: tracking.*

```c
mouse_vel_ = self.mouse_vel / rel_dist;
// [lines omitted]
yaw_tangent__x = 0 - rel_hor_dir_y;
yaw_tangent__y = rel_hor_dir_x;
// ( yaw_tangent__z = 0 )

// self.yaw_tangent is the tangent normal vector to yaw angular velocity

self.yaw_tangent = yaw_tangent_ * mouse_vel_;

// self.yaw_tangent has been scaled according to view object distance
// self.mouse_vel is a skill factor from 0 to 1 (from skill 0 to skill 100)

self.track_pitchspeed = look_object_.velocity * self.pitch_tangent;
self.track_yawspeed = look_object_.velocity * self.yaw_tangent;
```

`rel_hor_dir` is the horizontal unit vector toward the aim point, and `yaw_tangent_` is that vector turned 90 degrees to the left, the direction in which a point at the target moves when the bot's yaw grows. The dot product gives the sideways speed. The pitch lines, omitted, do the same in the vertical plane.

`.mouse_vel` does two jobs. At skill 100 it is 180/π, which converts the estimate to degrees per second. At skill *s* it scales it by *s*/100, so a bot at skill 50 tracks half the target's motion and one at skill 0 tracks none. Field's comment calls it "a skill factor from 0 to 1"; `SetAttribs` makes it 0 to 57.29578, so the comment is older than the code ([Table 1.7](01-one-server-frame.md#table-1-7)).

### An error when the target is above or below

True yaw angular velocity divides the sideways speed by the *horizontal* distance. SetMouse divides by the full 3D aim-point distance. If the horizontal distance is 100 units and the vertical offset is 100, the estimate is only 100/√20000 ≈ 0.707 of the true yaw rate. It is exact instantaneously for a level aim point, not for an elevated one.

### Leading with a projectile {#lead}

A rocket takes time to arrive. For a projectile weapon and a clear shot at the enemy, the desired aim moves ahead by the tracking speed times the flight time, which is distance over projectile speed.

*From `botai.qc`, `FrameAI()` (Field's code), SetMouse: the lead.*

```c
if (look_object_ == enemy_)
{
    if (self.state & CLEAR_SHOT)
    {
        if (self.weapon & IT_VELOCITY)
        {
            if (self.weapon & IT_GRENADE_LAUNCHER)
                rel_dist = rel_dist / 600;
            else
            {
                rel_dist = rel_dist / 1000;
                if (self.player_flag & ITEM_RUNE3_FLAG)
                {
                    if (self.weapon & IT_EITHER_NAILGUN)
                        rel_dist = rel_dist / 2;
                }
            }

            desired_angle_x = desired_angle_x + (self.track_pitchspeed * rel_dist);
            desired_angle_y = desired_angle_y + (self.track_yawspeed * rel_dist);
        }
    }
}
```

The speeds are 600 units per second for grenades and 1000 for rockets and nails. They are the launch speeds `W_Attack` gives them (`weapons.qc` 1106–1110, 1175) and that `W_FireSpikes` gives nails (684, 729).

At skill 100 the lead angle is the target's crossing speed over the projectile speed in radians, the first-order intercept. An opponent crossing at 320 units per second is led by 0.32 radians, 18.3 degrees, for a rocket. At skill 50 the bot leads half as much. The grenade lead ignores the grenade's 200 units per second of lift and its fall. With the haste rune, a rune game option, the aim assumes nails fly twice as fast.

### From error to push {#mouse-push}

The last lines turn the error into an acceleration, the push of the loop above.

*From `botai.qc`, `FrameAI()` (Field's code), SetMouse: the lines that turn the view.*

```c
angle_error = desired_angle - self.v_angle;
angle_error_x = angle_error_x - (self.pitchspeed * 0.1);
angle_error_y = angle_error_y - (self.yawspeed * 0.1);

if (angle_error_y >= 180)
    angle_error_y = angle_error_y - 360;
else if (angle_error_y < -180)
    angle_error_y = angle_error_y + 360;

self.pitchaccel = angle_error_x * self.mouse_accel;
self.yawaccel = angle_error_y * self.mouse_accel;

if (self.pitchaccel > 0)
    self.pitchaccel = self.pitchaccel + 5400;
else if (self.pitchaccel < 0)
    self.pitchaccel = self.pitchaccel - 5400;

if (self.yawaccel > 0)
    self.yawaccel = self.yawaccel + 5400;
else if (self.yawaccel < 0)
    self.yawaccel = self.yawaccel - 5400;
```

In yaw, away from the wrap at 180 degrees, that is

$$
\begin{gathered}
\text{error} = \text{desired} - \text{view} - 0.1 \times \text{speed}, \\
\text{push} = \texttt{mouse\_accel} \times \text{error} \pm 5400,
\end{gathered}
$$

with the sign of the error on the 5400, and no push at all when the error is 0.

- **The error looks ahead.** It is the angle left to the desired aim minus a tenth of a second of the current turning speed, so the bot starts to slow a turn before it arrives.
- **The gain is skill.** `.mouse_accel` is 2 at skill 0 and 10 at skill 100. It turns each degree of error into 2 to 10 degrees per second squared.
- **The 5400 answers friction.** It equals the mouse friction `StartFrame` sets, 5400 degrees per second squared ([§1.3](01-one-server-frame.md#sec-1-3)). In the direction of the turn it cancels the friction. When the error and the current turn have opposite signs it doubles the braking.

These accelerations are set once per think, about every 0.2 seconds, and act on every frame until the next think.

## 6.5 The emulated mouse: the turning block {#sec-6-5}

In ordinary aiming the actual view changes only in `PlayerPostThink_apply`, after the engine has moved the bot. The high-skill shot correction ([above skill 100, §6.7](#above-100)) is an exception. The rest of `PlayerPostThink_apply` is explained in [§7.8](07-moving-like-a-player.md#sec-7-8) and its turning block here.

### One turn, think by think {#turn-trace}

Take a still bot at skill 100 whose still target is 30 degrees to its left. [Table 6.5](#table-6-5) follows the loop for a second. Watch the third row.

###### Table 6.5 — A 30-degree turn at skill 100 {#table-6-5}

| Time, s | Angle left | Mouse speed | Error after look-ahead | Push | Until the next think |
|---:|---:|---:|---:|---:|---|
| 0.0 | 30.0 | 0.0 | 30.0 | 5700 | speeds up |
| 0.2 | 23.0 | 60.0 | 17.0 | 5570 | speeds up more slowly |
| 0.4 | 7.5 | 93.9 | −1.9 | −5419 | brakes to a stop on the first frame, then almost still |
| 0.6 | 7.5 | −3.4 | 7.8 | 5478 | starts again |
| 0.8 | 6.1 | 14.1 | 4.7 | 5447 | comes within 5 degrees |
| 1.0 | 3.3 | 23.5 | 0.9 | 5409 | drifts on, 2.3 degrees past |

*Degrees, degrees per second, and degrees per second squared. Output of the model described [below](#settling), with frames of 0.02 seconds and thinks exactly 0.2 seconds apart; not a measurement of the game. The angle left is measured from the rounded view, as SetMouse does.*

At 0.4 seconds the view is still 7.5 degrees short. But at 93.9 degrees per second it would cover 9.4 degrees in the next tenth of a second, so the adjusted error has changed sign and the bot brakes. Push and friction now work together, and the mouse stops within one frame. Nothing moves it forward again until the next think, 0.2 seconds later.

### The code of the turn {#the-code-of-the-turn}

Each frame the turning block changes the mouse speed, adds the target's motion, takes away the bot's own, and moves the view.

*From `client.qc`, `PlayerPostThink_apply()` (Field's code), the yaw half of the turning block.*

```c
yawspeed_ = self.yawspeed + self.yawaccel * real_frametime;

if (yawspeed_ > 0)
{
    yawspeed_ = yawspeed_ - mouse_friction;
    if (yawspeed_ < 0)
        yawspeed_ = 0;
}
else
{
    yawspeed_ = yawspeed_ + mouse_friction;
    if (yawspeed_ > 0)
        yawspeed_ = 0;
}
total_yawspeed = yawspeed_ + self.track_yawspeed - self.velocity * self.yaw_tangent;
if (fabs(total_yawspeed) > self.stop_turn_speed)
{
    self.arrow = 0;
    self.arrow_time = time + real_frametime;
    if (total_yawspeed > 540)
        total_yawspeed = 540;
    else if (total_yawspeed < -540)
        total_yawspeed = -540;
}
self.yawspeed = yawspeed_;

real_yaw_ = self.real_yaw + total_yawspeed * real_frametime;
if (real_yaw_ >= 180)
    real_yaw_ = real_yaw_ - 360;
else if (real_yaw_ < -180)
    real_yaw_ = real_yaw_ + 360;
self.v_angle_y = self.angles_y = (rint(real_yaw_ / 1.40625)) * 1.40625;
self.real_yaw = real_yaw_;
```

The mouse's own speed gains the acceleration and loses `mouse_friction`, which stops it at zero rather than reversing it. The view turns at that speed plus the target's tracking speed minus the part of the bot's own velocity that sweeps the target across its view, with the same scale `.mouse_vel` gives.

At skill 100 the tracking terms compensate for relative motion using tangents sampled at the last think. The yaw estimate is exact only for a level aim point; changing geometry and the speed caps can leave additional error. At skill 0 there is no tracking, and the slow mouse does everything.

### Too fast to run {#fast-turn}

If the total turning speed exceeds `.stop_turn_speed`, 135 degrees per second at skill 0 and 540 at skill 100, the bot releases its movement key and the turn is capped at 540 degrees per second.

`.arrow` stays 0 until a later think's SetArrows chooses a key again. `.arrow_time`, set one frame ahead, keeps SetArrows and [Chapter 8](08-avoiding-hazards.md)'s obstruction branch from overriding it meanwhile ([§5.8](05-following-a-route.md#sec-5-8)). Because the total includes tracking, a close target crossing fast also stops the bot's feet. We infer that the bot was meant to stop running while it whips its view round, as a player does.

### Does more skill settle a turn sooner? {#settling}

**A higher skill does not settle a turn sooner in every case.** We retyped the yaw half of the two blocks above as a small model and turned a still bot toward a still target, with 100 random think phases for each of five skills, three turns and four frame times from 1/72 to 0.05 seconds. The times in [Table 6.6](#table-6-6) run from the think that first aims at the target to the moment after which the view stays within 5 degrees of it.

###### Table 6.6 — Time to settle on a still target, by skill and turn {#table-6-6}

| Turn | Skill 0 | Skill 25 | Skill 50 | Skill 75 | Skill 100 |
|---|---|---|---|---|---|
| 30 degrees | 0.98–1.00 | 0.69–0.70 | 0.55–0.57 | 0.69–0.80 | 0.85–0.88 |
| 90 degrees | 1.83–2.00 | 0.75–1.05 | 1.00–1.14 | 0.90–0.95 | 1.05–1.40 |
| 170 degrees | 2.03–2.20 | 1.14–1.23 | 1.21–1.25 | 1.00–1.50 | 1.45–1.54 |

*Seconds. Each entry gives the lowest and highest of four medians, one per frame time. Model output, not a measurement of the game: yaw only, no tracking, constant frame time, double-precision arithmetic. The model, its tests and all 6,000 trials are in `workflow/models` in the book's repository.*

Skill 0 is the slowest throughout, but skill 100 settles later than skill 50 on every turn and at every frame time we tried. [Table 6.5](#table-6-5) shows why. A fast turn makes the look-ahead term large, so the error changes sign while the view is still short of the target. The braking order and the friction then remove about 10,800 degrees per second in each second, which stops even a 540-degree turn within about 0.05 seconds. The rest of the 0.2 seconds until the next think is lost, and the view starts again almost from rest.

When a think lands just before the change of sign, the opposite happens. The acceleration runs on for another 0.2 seconds and carries the view past the target. The largest overshoot in the model was 68 degrees, at skill 100 on a 170-degree turn.

What skill 100 adds against a moving opponent is the tracking term, which this model leaves out. And the trigger does not wait for the view to settle ([§6.7](#sec-6-7)).

### Rounding and limits

The view is rounded to multiples of 1.40625 = 360/256 degrees, the step Field's comment in `FixedAngle` names (`mathutil.qc`). We infer that it reproduces the one-byte angles a client sends.

The pitch half (lines 1313–1344) is the same as the yaw half, with three differences. The speed is capped at 450 degrees per second. The pitch is held between 78.75 degrees down and 71.72 up, both multiples of 360/256. And the rounded upward pitch is shifted toward zero by up to 2.8125 degrees, which Field's comment calls "crosshair" (1381–1390). We infer that the limits keep the view inside the engine's pitch range, which we did not check.

### What the mouse leaves out

No line adds random error to the desired aim. The error that remains in the actual view includes mouse lag, tracking approximations and rounding.

## Part 2: Choosing a weapon and firing {#part-fire}

This part covers [§6.6](#sec-6-6) to [§6.10](#sec-6-10). The view is now turning by itself, as [Part 1](#part-aim) described. Two questions are left: which weapon to hold, and whether to press fire at this moment. The sections after that look back over both parts.

## 6.6 Which weapon: `SelectWeapon`, `DesiredWeapon` and `RocketSafe` {#sec-6-6}

### One ordered list {#one-ordered-list}

The bot does not weigh its weapons against each other. It goes down a fixed list and takes the first one that qualifies. [Table 6.7](#table-6-7) is that list at default settings.

###### Table 6.7 — The weapon choice, first match wins {#table-6-7}

| Order | Weapon | Taken if the bot has it, has ammunition for it, and |
|---:|---|---|
| 1 | lightning gun | the enemy is within 600 units, and either the bot is not looking at the enemy or the enemy passes the pitch test |
| 2 | rocket launcher | `RocketSafe` agrees |
| 3 | lightning gun | the enemy is within 600 units (it failed only the pitch test) |
| 4 | grenade launcher | the enemy is within 600 units, `RocketSafe` agrees, and the rocket launcher was not just refused |
| 5 | super nailgun | the enemy is within 600 units |
| 6 | super shotgun | the enemy is within 600 units |
| 7 | nailgun | the enemy is within 600 units |
| 8 | shotgun | nothing more |
| 9 | no new choice | none of the above: `desired_weapon` keeps its old value |

*Read from `DesiredWeapon` (`botai.qc` 1429–1534). The distance is `.enemy_dist`, which is the true distance only while the enemy is seen. For an enemy chosen unseen it is half the route length to it ([§3.3](03-noticing-an-enemy.md#sec-3-3)). "Has ammunition" here means at least one unit.*

So beyond 600 units there are only two choices, the rocket launcher and the shotgun. The 600 is the reach of id's lightning trace (`W_FireLightning`, `weapons.qc` 547). For the weapons in rows 4 to 7, which have no such limit, the same number is reused, so we class it there as tuned.

The bot reconsiders on 40% of thinks, in the block that follows SetMouse.

*From `botai.qc`, `FrameAI()` (Field's code), the SelectWeapon block.*

```c
if (random() < 0.4)
    SelectWeapon();
```

`SelectWeapon` normally does two things. It calls `DesiredWeapon`, which goes down the list, and then `CheckNewWeapon`, which asks for the change. Two errands can come first, [wearing down armor](#hurt-self) and [the dm6 door](#door-weapon).

### The lightning gun and its pitch test {#lightning-pitch}

Rows 1 and 3 are one piece of code. It takes the gun at once if the test passes, and otherwise remembers that the gun is available behind a safe launcher.

*From `botai.qc`, `DesiredWeapon()` (Field's code), the lightning gun.*

```c
shaft_available = FALSE;

if (items_ & IT_LIGHTNING)
{
    if (self.ammo_cells)
    {
        if (self.enemy_dist <= 600)
        {
            if (look_object_ == enemy_)
            {
                enemy_angles = vectoangles(look_object_.origin - origin_);
                if (enemy_angles_x < 15)
                if (enemy_angles_x > -15)
                {
                    desired_weapon = IT_LIGHTNING;
                    return FALSE;
                }
            }
            else
            {
                desired_weapon = IT_LIGHTNING;
                return FALSE;
            }
            shaft_available = TRUE;
        }
    }
}
```

The raw `vectoangles` pitch must pass the strict −15 to +15 test. The code does not convert this pitch to a signed angle as SetMouse does. With the 0–360 builtin convention documented in `defs.qc` 1213, the window accepts only raw pitch below 15, not directions represented near 360. An enemy level with the bot or up to 15 degrees above it passes. One even slightly below it does not, and the gun then waits behind a safe rocket launcher.

The next lines, omitted here, are rows 2 and 3. They take the rocket launcher when the bot has it with rockets and `RocketSafe` agrees, and set `avoid_rockets` when it does not.

### The close weapons

*From `botai.qc`, `DesiredWeapon()` (Field's code), the distance bands.*

```c
if (self.enemy_dist <= 600)
{
    if (!avoid_rockets)
    if (items_ & IT_GRENADE_LAUNCHER)
    if (self.ammo_rockets)
    if (RocketSafe())
    {
        desired_weapon = IT_GRENADE_LAUNCHER;
        return FALSE;
    }
    if (items_ & IT_SUPER_NAILGUN)
    if (self.ammo_nails)
    {
        desired_weapon = IT_SUPER_NAILGUN;
        return FALSE;
    }
// [lines omitted]
}
if (self.ammo_shells)
{
    desired_weapon = IT_SHOTGUN;
    return FALSE;
}
```

The omitted lines are rows 6 and 7, in the same form. The nested `if` lines without braces mean *and*: each guards the one below it.

### Would the blast kill me? {#rocket-safe}

`RocketSafe` asks one question. If a rocket went off where the enemy is, would the bot's own share of the blast kill it?

*From `botai.qc`, `RocketSafe()` (Field's code).*

```c
splash_damage = 80 - (0.25 * self.enemy_dist);
if (splash_damage <= 0)
    return TRUE;
if (healthplay == TEAM_TOTAL_HEALTH_PROTECT)
    return TRUE;
// [lines omitted]
if (self.total_damage > splash_damage)
    return TRUE;
return FALSE;
```

The splash estimate is a straight line in the enemy's distance, and its slope is derived. `T_RadiusDamage` deals 120 minus half the distance to a rocket's or grenade's blast, and halves the result for the attacker (`combat.qc` 264, 282; `weapons.qc` 383, 588). So a blast at the enemy's distance *d* costs the bot $60 - 0.25d$. The estimate starts from 80 instead of 60, as if the blast were 80 units nearer than the enemy.

Rockets count as unsafe only when the estimate reaches `.total_damage`, the damage that would kill the bot. With 100 health and no armor that never happens without quad: the estimate is at most 80. Beyond 320 units it always passes. So `RocketSafe` is a guard against suicide, mostly under quad, and not a preference for range.

The omitted lines multiply the estimate by `quad_factor` under quad damage, 4 at `deathmatch` 1, the factor `T_Damage` applies.

### From choice to key press {#weapon-impulse}

`CheckNewWeapon` turns the choice into an impulse, 1 to 8 as a player's number keys, but only if the bot is not already holding that weapon. `PlayerPostThink_apply` passes impulses 1 to 9 to `W_ChangeWeapon` (`client.qc` 1121–1142) at the next post-physics stage once `.attack_finished` has passed.

### When nothing qualifies

With no shells and nothing earlier in the list, `DesiredWeapon` returns without setting `desired_weapon`. That is a global shared by all bots, so `CheckNewWeapon` may act on the value the last bot left there.

`W_ChangeWeapon` refuses a weapon the bot does not hold or lacks sufficient ammunition for (two nails for the super nailgun, two shells for the super shotgun). A stale choice that passes these tests can actually change the weapon.

### Under water

`DesiredWeapon` never tests whether the bot is under water, though `W_FireLightning` discharges the cells there. We did not check whether a bot on the three maps can be in water with an enemy within 600 units.

### Server options

The server option `rl_pref` puts a safe rocket launcher ahead of the whole list; it is off by default. `RocketSafe` always agrees when the server protects a team's total health, and it allows for the Black and Earth Magic runes in the rune game.

### Holding the weapon for the dm6 door {#door-weapon}

On a `DM6_DOOR` step `SelectWeapon` returns at once. The choice is left to the door rule in `SetFireButton` ([the dm6 door, §6.7](#door-shot)).

### Wearing down its own armor {#hurt-self}

A bot sometimes shoots the floor at its own feet on purpose. It happens at an armor that the bot came for but cannot take, because its own is as good ([§4.4](04-choosing-a-goal.md#sec-4-4)). Four functions share the job:

1. `armor_touch` sets `HURT_SELF`.
2. `SelectWeapon` asks for the rocket launcher.
3. SetMouse makes the desired aim point at the floor.
4. `SetFireButton` fires once the actual view has got there.

**Setting the flag.** `armor_touch` sets it when the bot touches the armor that is its goal and its own `.total_armor` is at least the item's. It does so only when `marker_time` is nonzero, the bot is not looking at a player, has no rocket in flight (`.movetarget.owner`) and is not firing. It also makes the armor the linked marker for 0.5 seconds (`items.qc` 317–330).

**Switching weapon.** With the launcher, rockets, at least 50 health and no quad damage, `SelectWeapon` switches to the launcher. Otherwise it drops the plan and goes down the ordinary list.

*From `botai.qc`, `SelectWeapon()` (Field's code).*

```c
if (self.path_state & DM6_DOOR)
    return;

if (self.state & HURT_SELF)
{
    if (self.items & IT_ROCKET_LAUNCHER)
    if (self.ammo_rockets)
    if (self.health >= 50)
    if (self.super_damage_finished <= time)
    {
        if (self.weapon != IT_ROCKET_LAUNCHER)
            self.impulse = 7;
        return;
    }
    self.state = self.state & NOT_HURT_SELF;
}

DesiredWeapon();
CheckNewWeapon();
```

**Aiming.** SetMouse sets the desired pitch to 180 degrees (`botai.qc` 2089–2090), and the turning block clamps the view to 78.75, steeply down toward the floor.

**Firing.** When the pitch reaches 78.75, `SetFireButton` fires and clears the bit.

*From `botai.qc`, `SetFireButton()` (Field's code), the `HURT_SELF` shot.*

```c
if (self.state & HURT_SELF)
{
    if (self.weapon == IT_ROCKET_LAUNCHER)
    if (self.real_pitch == 78.75)
    {
        self.button0_ = TRUE;
        self.state = self.state & NOT_HURT_SELF;
    }
    return;
}
```

The rocket is intended to strike the floor near the bot's feet, and the armor rule in `T_Damage` takes part of the damage from the armor ([§6.8](#sec-6-8)). We infer the purpose: to wear the armor down until the item on the floor is worth taking, so the opponent cannot take it. It is not a rocket jump; nothing presses jump. A later touch of a marker that is not on the way also clears the bit ([§5.4](05-following-a-route.md#sec-5-4)).

## 6.7 When to press fire: `SetFireButton` {#sec-6-7}

The bot now asks whether its actual view is good enough to shoot. This is the firing test. It is separate from aiming: it starts from the view as it is, and the only way it can change the shot is the [correction above skill 100](#above-100).

### A check on every frame, a decision when it is due {#a-check-on-every-frame-a-decision-when-it-is-due}

The trigger has its own clock. `FrameAI` runs the fire check after the think, on every frame, for each listed bot that can take damage.

*From `botai.qc`, `FrameAI()` (Field's code), the fire check.*

```c
if (self.flags & FL_FROGBOT)
{
    if (self.takedamage)
    {
        if (time >= self.fire_nextthink)
        {
        // fire think every self.firing_reflex seconds

            self.fire_nextthink = self.fire_nextthink + self.firing_reflex;
            if (self.fire_nextthink <= time)
                self.fire_nextthink = time + self.firing_reflex;
            SetFireButton();
        }
        else
        {
            if (!(self.weapon & IT_CONTINUOUS))
                self.button0_ = FALSE;
        }
    }
    self.button0 = self.button0_;
}
```

Every `.firing_reflex` seconds, 0.5 at skill 0 and 0.1 at skill 100, the bot makes a fire decision in `SetFireButton`. On other frames it releases fire unless it holds a continuous weapon (the nailguns and the lightning gun). A shotgun or launcher is therefore fired by a press one frame long, as a click; a continuous weapon is held.

The schedule keeps its phase, as the think's does ([§1.4](01-one-server-frame.md#sec-1-4)). `.firing_reflex` is exactly the reciprocal of `.mouse_accel` ([§1.5](01-one-server-frame.md#sec-1-5)).

### What one fire decision does {#fire-decision}

```text
if a continuous weapon is already firing:
    two times in three, keep firing and stop here
otherwise:
    stop here if the weapon is still reloading
release fire
stop if a weapon change is pending
stop unless the look target is on another team and the aim trace was clear
measure how far the view is from the target, in pitch and in yaw
draw a tolerance at random; the ceiling depends on skill and distance
press fire if both errors fit within the tolerance
```

The first half is a set of gates.

*From `botai.qc`, `SetFireButton()` (Field's code), the gates.*

```c
if ((self.weapon & IT_CONTINUOUS) && (self.button0_))
{
    if (random() < 0.666667)
        return;
}
else
{
    if (time < self.attack_finished)
        return;
}

self.button0_ = FALSE;

if (self.impulse)
    return;    // trying to change weapon
```

A weapon that is not already firing continuously waits for id's refire time, `.attack_finished`. `W_Attack` sets it 0.5 seconds ahead for the shotgun, 0.7 for the super shotgun, 0.6 for grenades and 0.8 for rockets. The continuous weapons have [their own rule](#continuous-fire).

The next gates ask for a look target of another team and for `CLEAR_SHOT`, which SetMouse set from its [aim trace, §6.4](#aim-trace). Then the function measures the pitch and yaw errors from the actual view to the target's point, 39 units lower with `SHOOT_GROUND`, as SetMouse aimed.

### The random tolerance, worked {#worked-trigger}

Take the plainest case. A bot at skill 100 holds a shotgun, 400 units from an enemy who stands still. The aim trace is clear, the gun is loaded, and the tolerance needs no blast adjustment. The view is 2 degrees off in pitch and 5 degrees off in yaw.

The tolerance has a ceiling and a random share of it. At this skill and distance the ceiling is

$$
22.5 + \frac{1440}{400 - 16} = 22.5 + 3.75 = 26.25 \text{ degrees}.
$$

The bot draws a random number *u* from 0 to 1, squares it, and takes that share of the ceiling. [Table 6.8](#table-6-8) follows two decisions, 0.1 seconds apart, with the view held still between them.

###### Table 6.8 — One shot refused and one fired {#table-6-8}

| Step | First decision | Second decision |
|---|---:|---:|
| draw *u* | 0.3 | 0.6 |
| share $u^2$ | 0.09 | 0.36 |
| tolerance, $u^2 \times 26.25$ | 2.36 degrees | 9.45 degrees |
| pitch error, 2 degrees | fits | fits |
| yaw error, 5 degrees | too large | fits |
| result | no shot | fire |

*Worked from the formula below. The two draws and the two errors are chosen for illustration.*

The aim did not improve between the two decisions. The luck of the draw did. With a 5-degree error the bot fires when *u* is at least $\sqrt{5/26.25} \approx 0.44$, a little more than half the time. With an error above 26.25 degrees it cannot fire at all.

The two errors are compared separately, not combined into a circular cone. With a tolerance of 8 degrees, a pitch error of 5 and a yaw error of 9 fail; a pitch error of 5 and a yaw error of 7 pass. [Figure 6.3](#f35) isolates this last test, after the earlier gates have passed.

###### Figure 6.3 — Two errors, one tolerance {#f35}

![Measure absolute pitch and yaw errors, optionally keep the smaller projectile yaw error, calculate risk and return unless both errors fit the tolerance](/figures/f35_fire_gate.svg)

*Ordinary trigger test after the guards; the projectile prediction and blast-risk branches are conditional, and the cheat-aim branch is omitted.*

### The formula and the code {#tolerance}

The code calls the tolerance `risk`. In degrees it is

$$
\text{risk} = u^2 \left(\texttt{accuracy} + \frac{1440}{d - 16}\right) \times \text{risk\_factor},
$$

where $u$ is a fresh `random()`, *d* is the distance to the target's point, and `risk_factor` is 1 unless [a rocket's blast](#blast-check) changes it.

*From `botai.qc`, `SetFireButton()` (Field's code), the accuracy test up to skill 100.*

```c
risk = random();
risk = risk * risk * (self.accuracy + (1440 / rel_dist));    // 1440 = 90 * 16
// [lines omitted]
else
{
    risk = risk * risk_factor;

    if (angle_error_x > risk)
        return;
    if (angle_error_y > risk)
        return;
}

self.button0_ = TRUE;
```

`rel_dist` is that distance minus 16. The parts do three things.

- **Skill sets the ceiling.** `.accuracy` falls from 45 degrees at skill 0 to 22.5 at skill 100, so a skilled bot waits for a smaller error.
- **Nearness raises it.** Field's comment gives 1440 = 90 × 16, so at 16 units beyond the 16 subtracted the second term is 90 degrees. 16 units is half a player's width (`VEC_HULL_MAX`, `defs.qc` 772). For a far target the term is π/2 times the half-angle a player's box subtends.
- **Squaring makes small tolerances common.** The median of $u^2$ is 0.25 and its mean 1/3. At 400 units and skill 100 the median tolerance is 6.6 degrees.

`.button0_` becomes `.button0` at the end of the second pass. In the post-physics stage `PlayerPostThink_apply` calls id's `SuperDamageSound` and `W_Attack` (`client.qc` 1144–1149).

The rest of this section adds what the plain case left out.

### A moving target and a slow projectile {#fire-lead}

For a projectile weapon and a player target the bot also tests the lead. It works out the yaw to where the target will be after the projectile's flight, with the same speeds as SetMouse. If that yaw is nearer the current view than the yaw to the target, that error is used. Here the full lead is used at every skill; only the pitch is never led.

### A rocket's blast {#blast-check}

A rocket that will burst near someone changes the bot's patience. In plain words (lines 1286–1324):

```text
trace 600 units along the actual view, from the launch height
if the trace hits something, at a fraction f of its length:
    there will be a blast at that point
    give up if the target cannot be seen from it
    for each player within 160 units of it whom it can see:
        an enemy:       tolerance is divided by f, so it grows
        the bot itself: tolerance is multiplied by f, so it shrinks
        a teammate:     give up
```

160 units is the radius of a rocket's splash in `T_RadiusDamage` (120 + 40, `combat.qc` 251). A near blast that catches the enemy makes the bot fire more readily; one that would catch itself, less.

### Weapons that keep firing {#continuous-fire}

While a continuous weapon fires, each fire decision keeps the button down with probability 0.666667 and does nothing else. Otherwise it looks at the shot again. So the aim is rechecked every third fire decision on average.

A pending weapon change blocks a fresh firing test, except when the random draw has already kept the continuous fire going.

### Why a waypoint is not shot at {#marker-shot}

A marker has team 0 and a bot never does, so the team gate passes for markers. What stops the shot is `CLEAR_SHOT`: an ordinary marker does not get it merely from an unobstructed trace. A trace hitting the look object itself does set it.

### A small offset in the target point

The firing test and SetMouse do not measure to quite the same point. SetMouse aims at the player's origin. `SetFireButton` measures to the target's `absmin + view_ofs`. For a marker that is its origin ([§2.3](02-the-waypoint-graph.md#sec-2-3)). For a player it is 16 to 17 units off the origin toward −*x* and −*y* and 2 to 3 units below it, because a player's box is centered on its origin and its `.view_ofs` has no horizontal part.

We infer the offset is unintended. It is about 24 units sideways at most, an angle under about $1380/d$ degrees at distance *d*, which is smaller than the distance term of the tolerance before the random factor.

### Closer than 16 units

There is no guard here for zero or negative `rel_dist` (*d* ≤ 16). The expression is not a valid positive tolerance throughout that range.

### Shooting the dm6 door {#door-shot}

On a `DM6_DOOR` step `SetFireButton` chooses the weapon itself, between the team gate and the `CLEAR_SHOT` gate. The door rule prefers the shotgun with shells, then the nailgun, super nailgun or lightning gun with the corresponding weapon and ammunition. Splash avoidance is an inferred rationale.

The rule then calls `CheckNewWeapon` and carries on. This has consequences:

- **It calls even if none qualifies.** The global `desired_weapon` is then stale.
- **The test uses the weapon in hand.** The rule can request a new weapon and still fall through to `HURT_SELF` or the `CLEAR_SHOT` test. That test uses the current weapon and view. The rocket blast check is skipped for the non-client door.
- **The shot may use another.** If fire is accepted, `PlayerPostThink_apply` processes the impulse before attacking, so the shot can use the new weapon, or the old one if the switch fails.

An explosive shot is not categorically excluded when no preferred weapon qualifies. Opening the door is conditional on a successful shot, not guaranteed.

The same thing happens on the [closing-door link from Chapter 5](05-following-a-route.md#sec-5-7), even with a goal outside zone 1. There `door_go_down` has restored `.takedamage`, SetMouse retains `DM6_DOOR` and aims at the door, and `SelectWeapon` returns early. The initial refire, impulse and team gates come first, as always.

### Above skill 100 {#above-100}

Above 100 the bot is allowed to cheat. Its `.cheat_aim` is (*s* − 100)/100, and it acts twice: on the tolerance, and on the shot.

*From `botai.qc`, `SetFireButton()` (Field's code), the `cheat_aim` lines.*

```c
if (self.cheat_aim)
{
    risk = (risk + ((22.5 + (360 / rel_dist)) - risk) * self.cheat_aim) * risk_factor;    // 360 = 22.5 * 16

    if (angle_error_x > risk)
        return;
    if (angle_error_y > risk)
        return;

    self.v_angle_x = self.v_angle_x + (desired_angle_x - self.v_angle_x) * self.cheat_aim;
    desired_angle_y =  desired_angle_y - self.v_angle_y;

    if (desired_angle_y >= 180)
        desired_angle_y = desired_angle_y - 360;
    else if (desired_angle_y < -180)
        desired_angle_y = desired_angle_y + 360;

    self.v_angle_y = self.v_angle_y + desired_angle_y * self.cheat_aim;
}
```

**The tolerance** is blended toward a fixed $22.5 + 360/(d - 16)$ degrees, 360 = 22.5 × 16 in Field's comment, without the random factor.

**The shot** is pulled that fraction of the way to the desired angles. The pull moves `.v_angle` only. `W_Attack` in the same frame's post-physics stage reads it, and the turning block that follows rewrites `.v_angle` from `.real_pitch` and `.real_yaw`, which the pull did not touch. So `.cheat_aim` bends the shot, not the bot's view. At skill 200 an accepted shot uses the selected desired angles (including predicted yaw if chosen); weapon spread and projectile motion still apply.

### Why 101 can be more reluctant than 100 {#above-100-tolerance}

The blend starts from `.accuracy`, and above skill 100 `SetAttribs` does not set it ([§1.5](01-one-server-frame.md#sec-1-5)). On a pool entity that never held a bot it is 0, so the random part of the tolerance is $u^2 \cdot 1440/(d-16)$ alone. At 400 units its mean is 1.25 degrees, against 8.75 at skill 100.

Mixing in the fixed 23.4 degrees with weight *c*, the mean tolerance at 400 units is $1.25 + 22.2c$ degrees. That reaches skill 100's 8.75 only at *c* ≈ 0.34, skill 134. Between 101 and 133 such a bot has a smaller mean tolerance than at 100, while each shot it fires is pulled a fraction *c* of the way onto the target.

On an entity that last held a bot at skill *s* ≤ 100 the blend starts from that bot's `.accuracy`. This is a derivation from the code, not a measurement.

## 6.8 id's weapon and damage code {#sec-6-8}

From `.button0` and `.impulse` on, a Frogbot uses the shared player weapon machinery, through the weapon and damage functions of `weapons.qc`, `combat.qc` and `player.qc`. This chapter stops at what those functions promise.

### The promises the aim depends on {#the-promises-the-aim-depends-on}

The aiming code holds copies of id's numbers. [Table 6.9](#table-6-9) sets each promise beside the place where the bot relies on it. A port to another mod needs every row unchanged, or both columns changed together.

###### Table 6.9 — What the bot relies on in id's weapon code {#table-6-9}

| Promise | Kept by | Relied on in |
|---|---|---|
| impulses 1 to 8 mean the eight weapons | `W_ChangeWeapon` | `CheckNewWeapon`, `SelectWeapon` |
| `.button0` fires the current weapon | `PlayerPostThink_apply`, `W_Attack` | the fire check |
| `.attack_finished` holds the refire time | `W_Attack` and the weapon functions | `SetFireButton` |
| rockets and nails fly at 1000 units per second | `W_Attack`, `W_FireSpikes` | SetMouse and `SetFireButton`: the lead |
| grenades leave at 600 forward, and 200 up, which the bot ignores | `W_Attack` | SetMouse and `SetFireButton`: the lead |
| a rocket's splash reaches 160 units from the impact to the center of the target's box | `T_RadiusDamage` | `SetFireButton`: the blast check |
| it costs 120 minus half the distance, and the attacker takes half | `T_RadiusDamage` | `RocketSafe`: the slope |
| quad damage multiplies every hit by `quad_factor` | `T_Damage` | `RocketSafe`: the estimate under quad |
| the lightning gun reaches 600 units | `W_FireLightning` | `DesiredWeapon` |

*Much of this code Field has replaced or modified. The replaced functions include rune, CTF and bookkeeping changes (`DELAY_UPDATE_WEAPONS`, the alerts of [§5.6](05-following-a-route.md#sec-5-6)), not these numbers.*

[Tables C.43 to C.45](appendix-c-function-index.md#table-c-43) give the contract and the lineage of each function.

### What a shot does {#what-a-shot-does}

`W_Attack` fires the current weapon and launches rockets and grenades itself. The others have a function each. `W_FireShotgun`, through `FireBullets`, fires 6 pellets of 4 damage with a small spread, or 14 with a wider one for the super shotgun. `W_FireSpikes`, through `launch_spike`, fires nails of 9 or 18 damage from 16 units above the origin. `W_FireLightning` traces its 600 units and deals 30 damage per cell through `LightningDamage` and `LightningHit`. `W_FireAxe` swings the axe.

Around the shot, `W_SetCurrentAmmo` updates the ammunition display. `W_BestWeapon` picks a weapon when the current one runs dry, and never picks a launcher. `crandom` supplies the random spread, `SpawnBlood` the blood and `SuperDamageSound` the quad's sound. The attack animations of `player.qc` start at `player_shot1`, `player_axe1`, `player_axeb1`, `player_axec1`, `player_axed1`, `player_rocket1`, `player_nail1` and `player_light1`, with `muzzleflash` in the QuakeWorld build. The nail and lightning frames refire while `.button0` is down. `CycleWeaponCommand` and `CycleWeaponReverseCommand` answer impulses 10 and 12, which a bot never sends.

### What a hit does {#what-a-hit-does}

`T_Damage` applies quad, armor, knockback, health, and pain or death. `T_RadiusDamage` deals a blast to the targets that `CanDamage` can see, and to the attacker last. `TeamArmorDam` protects a teammate's armor under the `armorplay` option, and `PlayerPain` plays the pain animation and sound.

### Rules under `deathmatch 4`

In both builds `W_FireAxe` and `W_FireLightning` carry QuakeWorld's `deathmatch 4` rules, a 75-point axe and a 50% chance that discharging under water kills only the shooter (`weapons.qc` 101–105, 493–504). They are off at `deathmatch` 1.

### A bot that looks at itself {#self-look}

One line of `T_Damage` matters for looking. It turns a victim toward an attacker with more `.firepower` than its current look target ([§3.7](03-noticing-an-enemy.md#sec-3-7)), and the test does not exclude `attacker == targ`. So a bot hurt by its own rocket's splash, whose firepower exceeds its look target's, makes itself its look target.

The mistake takes a think or two to undo. At its next think SetEnemy finds itself visible and not its enemy, and drops the look target unless `.enemy_time` is still running. SetMouse then calls `BestLook`, and only the think after does SetEnemy look at the enemy again. Until then `SetFireButton` will not fire, because the bot shares its own team.

In the dm6 duel, a bot with the launcher (firepower 100) that catches its own splash while fighting a shotgun opponent (10) loses its aim for at least one think, about 0.2 seconds. While `.enemy_time` runs, up to a second after a hit by the opponent, SetMouse aims at the bot's own box, toward a fixed compass direction. This is a code reading, not a recorded game.

## 6.9 What skill buys {#sec-6-9}

Seven skill settings are read on this path. [Table 6.10](#table-6-10) gathers them. The first four act on the view and the last three on the trigger and the shot.

###### Table 6.10 — Skill settings on the look-aim-fire path {#table-6-10}

| Field | Formula, skill 0 → 100 | Read in | Effect |
|---|---|---|---|
| `.look_anywhere` | $0.01s$: 0 → 1 | `BestLook` | probability of looking ahead, toward the enemy or the motion, instead of at the next waypoint |
| `.mouse_vel` | $0.5729578s$: 0 → 57.29578 | SetMouse; turning block | share *s*/100 of the tracking estimate and projectile lead; yaw uses 3D rather than horizontal distance |
| `.mouse_accel` | $2 + 0.08s$: 2 → 10 s⁻² | SetMouse | turning acceleration per degree of error |
| `.stop_turn_speed` | $135 + 4.05s$: 135 → 540 degrees/s | turning block | turning faster than this releases the movement key |
| `.firing_reflex` | $1/(2 + 0.08s)$: 0.5 → 0.1 s | fire check | time between fire decisions |
| `.accuracy` | $45 - 0.225s$: 45 → 22.5 degrees | `SetFireButton` | ceiling of the random fire tolerance, plus 1440/(*d* − 16) |
| `.cheat_aim` | 0; above 100, $0.01(s - 100)$: 0 → 1 | `SetFireButton` | blends the tolerance toward 22.5 + 360/(*d* − 16) and pulls each shot that share onto the target |

*`.prediction_error` is not read on this path. `UpdateGoal` copies it into `prediction_error_` (307); `EvalGoal` uses that global (217) to blur predicted item respawn times ([§4.5](04-choosing-a-goal.md#sec-4-5)). SetMouse uses current velocity for its approximate angular lead, scaled by `.mouse_vel`; the firing test uses a separate, unscaled position prediction for yaw.*

Each of the seven acts by a different route. Four act on the view: what it looks at, how well it follows a moving target, how hard it accelerates against an error and how freely it turns while running. Two act on the trigger: how often a fire decision is made and how small an error it waits for. The seventh, `.cheat_aim`, matters only above skill 100, where it alters the tolerance and pulls each accepted shot toward the target.

### The factor 0.5729578 {#mouse-vel-factor}

The factor in `.mouse_vel` is the skill fraction 0.01 times $180/\pi = 57.29578$, the number of degrees in a radian, which Field's comment names. SetMouse divides `.mouse_vel` by the distance to the target and multiplies by the target's velocity. That gives the target's angular velocity, converted at skill 100 into degrees per second, so the bot's tracking matches the target's motion: exactly in pitch, and in yaw for a target level with the bot.

Because the yaw rate is also divided by the full distance, it falls short by the cosine of the target's elevation above or below the bot. The plain factors of 0.01 only rescale skill to a fraction. These are derived constants.

### Skill is not precision

None of the seven adds or removes noise from the desired aim. The bot's precision is the emulated mouse's precision at the moment it fires, and the skill number moves both the mouse and the moment. More is not always better: in our model ([the settling times, §6.5](#settling)) the view of a skill-100 bot comes to rest on a still target later than that of a skill-50 bot.

## 6.10 The dm6 duel: one rocket {#sec-6-10}

On the leg from m57 to m122 the bot, at skill 100 and holding the rocket launcher with 5 rockets, hears the opponent's shot near m58 and makes the opponent its look target ([§3.8](03-noticing-an-enemy.md#sec-3-8)). The example assumes that the opponent stands 414.8 units away with nothing blocking the line between them.

### The desired aim

At the next think SetMouse aims at the opponent. The distance exceeds 96 units; if the trace to just above the opponent's feet is clear, the bot sets `SHOOT_GROUND` and aims 38 units lower, at the floor beside it. With a clear aim trace it sets `CLEAR_SHOT` and computes the opponent's tracking estimate with the full factor 180/π. It leads the aim point by the rocket's flight time, 0.41 seconds: nothing if the opponent stands, 18.3 degrees if it crosses at 320 units per second.

### The actual view

The turning acceleration is 10 degrees per second squared per degree of adjusted error, with a signed 5400 offset for nonzero acceleration against friction. How far the bot must turn depends on where it was looking, which the stored files do not give.

### The weapon

On 40% of thinks `SelectWeapon` runs. The step from m57 has no `DM6_DOOR` and `HURT_SELF` is clear, so `DesiredWeapon` goes down [Table 6.7](#table-6-7). The bot has no lightning gun, so row 1 fails. It has the launcher with rockets, and `RocketSafe` estimates 80 − 0.25 × 414.8 = −23.7, no splash. Row 2 holds, and `desired_weapon` is the launcher.

If the bot already holds it, `CheckNewWeapon` does nothing. Otherwise it sets impulse 7, fire waits, and `W_ChangeWeapon` switches at the next post-physics stage.

### The firing test

Every 0.1 seconds a fire decision is due. Once the last shot's 0.8 seconds have passed, the bot measures its errors to a point 39 units below the opponent's `absmin + view_ofs`.

Suppose the 600-unit trace along its view meets the floor beside the opponent about 415 units out. The trace fraction is about 0.69, the blast point sees the opponent, the opponent is within 160 units of it and the bot is not, so the tolerance is widened by 1/0.69 ≈ 1.45. With *d* − 16 ≈ 399 units the ceiling is (22.5 + 3.61) × 1.45 ≈ 37.9 degrees, and the tolerance is that times a fresh $u^2$. The yaw error used is the smaller of the error to the opponent and to its led position.

### The shot

When both errors fit, `.button0_` is set and copied to `.button0`. In the post-physics stage `W_Attack` spends a rocket, plays the launch sound through the Frogbot's `sound` wrapper, and launches the rocket from 8 units ahead and 16 up along the bot's rounded view at 1000 units per second. The rocket's think is `RocketAlert` ([§5.6](05-following-a-route.md#sec-5-6)), and `.attack_finished` is set 0.8 seconds ahead. On the next frame, if the fire clock is not due, the fire check releases the button.

Two things in this step are general. The bot aims at the floor, not the body, with the launcher. And the moment it fires is random within a window the distance and skill set, so two runs of the same trace would fire at different times with different errors.

## 6.11 What looking and firing depend on {#sec-6-11}

What would you have to change to change this behavior? The tables answer for each part of the chapter in turn. [Table 6.11](#table-6-11) and [Table 6.12](#table-6-12) give the numbers that were tuned by hand. [Table 6.13](#table-6-13), [Table 6.14](#table-6-14) and [Table 6.15](#table-6-15) sort every decisive input by where it comes from.

###### Table 6.11 — Tuned constants of looking and aiming {#table-6-11}

| Where | Constant | Value | Unit |
|---|---|---|---|
| `BestLook` 1139; `EvalLook` 49–50 | weights of motion and facing; of direction and noise | 1, 1; 1, 1 | |
| SetMouse 2017–2023, 2038, 2060; `SetFireButton` 1250 | launcher ground shot: minimum distance; trace end below the origin; aim lowered | 96; 23; 38 (39 in the firing test) | units |
| SetMouse 2048–2055 | horizontal stretch of a near marker | 320 | units |
| SetMouse 2153–2154 | anticipation of the current turn | 0.1 | s |
| SetMouse 2164–2172 | offset against friction | 5400 | degrees/s² |
| turning block (`client.qc` 1331–1334, 1366–1369) | caps on turning speed, pitch and yaw | 450; 540 | degrees/s |
| turning block (`client.qc` 1338–1341, 1384–1387) | pitch limits; crosshair shift | 78.75, −71.71875; 2.8125 | degrees |

*24 of the 39 units is a player's depth below its origin. The 5400 equals `StartFrame`'s tuned mouse friction ([§1.3](01-one-server-frame.md#sec-1-3)). The 540 is also skill 100's `.stop_turn_speed`. The pitch limits and the shift are multiples of 360/256; the comment says "crosshair", and we infer the engine's pitch range, unchecked.*

###### Table 6.12 — Tuned constants of weapon choice and firing {#table-6-12}

| Where | Constant | Value | Unit |
|---|---|---|---|
| SelectWeapon block 2178 | share of thinks that reconsider the weapon | 0.4 | per think |
| `SelectWeapon` 1580; `armor_touch` (`items.qc` 328) | `HURT_SELF`: least health; time to reach the armor | 50; 0.5 | health; s |
| `DesiredWeapon` 1461–1462, 1500 | lightning gun pitch window; band for the other close weapons | ±15; 600 | degrees; units |
| `RocketSafe` 1399 | intercept of the splash estimate | 80 | health |
| `SetFireButton` 1200 | keep a continuous weapon firing | 0.666667 | per fire decision |
| `SetFireButton` 1290, 1311, 1318 | launcher blast check: trace length; scaling by the trace fraction | 600; 1/*f* and *f* | units |
| `SetFireButton` 1353–1354, 1358 | tolerance: random shape; factor in 1440 = 90 × 16; cheat tolerance in 22.5 + 360/(*d* − 16) | $u^2$; 90; 22.5 | degrees |

*The band of 600 reuses the lightning gun's reach. The derived intercept would be 60. The comments give the products 90 × 16 and 22.5 × 16, not the origin of 90 and 22.5.*

###### Table 6.13 — Decisive inputs of looking and aiming {#table-6-13}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `BestLook` 1142–1182 | candidates are the linked marker's links | map data | dm6: 446 links | the waypoint file |
| `EvalLook` 34 | `NO_LOOK` | map data | 0, 47, 0 links | comment none; the bit's name |
| `EvalLook` 36–47 | `DM6_DOOR` links while shut; m41 while open | map data | dm6 only | comments "door closed", "door open" |
| SetMouse 2032–2045 | shoot the dm6 door on a `DM6_DOOR` step | map data | dm6 only | |
| `BestLook` 1117, 1122 | eye height 22 | derived constant | 22 units | `.view_ofs_z`, `client.qc` 658 |
| `BestLook` 1139 | velocity over `sv_maxspeed` | derived constant | 1/320 s/unit | engine speed limit |
| SetMouse 2015–2019, 2065; `SetFireButton` 1288 | launch height 16 | derived constant | 16 units | `W_Attack` 1187 |
| SetMouse 2134–2142; `SetFireButton` 1280–1330 | projectile speeds | derived constant | 600, 1000 units/s | `W_Attack` 1106–1110, 1175; `W_FireSpikes` 684, 729 |
| turning block (`client.qc` 1343, 1378) | view rounding | derived constant | 360/256 degrees | comment in `FixedAngle` |
| all of [Table 6.11](#table-6-11) | the 7 rows | tuned constant | | |
| `BestLook` 1109 | `.look_anywhere` | skill setting | 0–1 | [Table 1.7](01-one-server-frame.md#table-1-7) |
| SetMouse 2098; turning block | `.mouse_vel` | skill setting | 0–57.3 | |
| SetMouse 2161–2162 | `.mouse_accel` | skill setting | 2–10 s⁻² | |
| turning block (`client.qc` 1362) | `.stop_turn_speed` | skill setting | 135–540 degrees/s | |
| `BestLook` 1115–1140 | look toward a visible enemy, else along motion and facing | general logic | | |
| SetMouse 2005, `frogbot_marker_touch` 1095 | `BestLook` only with no look target, or at a plain step without a player in view | general logic | | |
| SetMouse 2010–2063 | aim at the enemy's body or the floor; at a marker's point | general logic | | |
| SetMouse 2065–2074 | `CLEAR_SHOT` from the aim trace | general logic | | the enemy switch is counted in [Chapter 3](03-noticing-an-enemy.md) |
| SetMouse 2098–2148; turning block | tracking and lead by flight time | general logic | | |
| SetMouse 2152–2172; turning block | the emulated mouse: error, acceleration, friction, rounding | general logic | | |
| turning block (`client.qc` 1362–1365) | a fast turn releases the movement key | general logic | | |

*4 rows of map data, 5 derived constants, 7 tuned constants, 4 skill settings and 7 of general logic. The launch height and the projectile speeds also serve the firing test and are counted here only.*

###### Table 6.14 — Decisive inputs of weapon choice and firing {#table-6-14}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `SetFireButton` 1220–1232; `SelectWeapon` 1573 | the door's weapon | map data | dm6 only | |
| `SetFireButton` 1304 | blast radius | derived constant | 160 units | `T_RadiusDamage`: 120 + 40 |
| `SetFireButton` 1252, 1354, 1358 | half a player's width, 16 | derived constant | 16 units | `VEC_HULL_MAX`; inferred |
| `RocketSafe` 1399 | slope 0.25 | derived constant | health per unit | half of half the distance, `T_RadiusDamage` |
| `DesiredWeapon` 1456 | lightning gun band | derived constant | 600 units | `W_FireLightning` 547 |
| all of [Table 6.12](#table-6-12) | the 7 rows | tuned constant | | |
| fire check 2242–2244 | `.firing_reflex` | skill setting | 0.5–0.1 s | |
| `SetFireButton` 1354 | `.accuracy` | skill setting | 45–22.5 degrees | unset above skill 100 |
| `SetFireButton` 1356–1374 | `.cheat_aim` | skill setting | 0–1 | |
| `DesiredWeapon` | the weapon order with ammunition and distance | general logic | | |
| `RocketSafe` 1418 | splash against `.total_damage` | general logic | | |
| `CheckNewWeapon` | weapon to impulse | general logic | | id's impulse numbers |
| `SetFireButton` 1198–1245 | refire time, pending change, team, `CLEAR_SHOT` | general logic | | |
| `SetFireButton` 1245–1350 | errors and the smaller of plain and led yaw | general logic | | |
| `SetFireButton` 1288–1324 | blast check: enemy widens, self narrows, teammate refuses | general logic | | |
| `armor_touch`, `SelectWeapon`, SetMouse 2089, `SetFireButton` 1234 | `HURT_SELF`: shoot the floor to wear down armor | general logic | | purpose inferred |
| fire check 2238–2251 | fire clock; one-frame press for non-continuous weapons | general logic | | |
| `SetFireButton` 1365–1373 | `.cheat_aim` pulls the shot, not the view | general logic | | |

*1 row of map data, 4 derived constants, 7 tuned constants, 3 skill settings and 9 of general logic.*

###### Table 6.15 — Server options that touch aiming and firing {#table-6-15}

| Where | Option | Default |
|---|---|---|
| `RocketSafe` 1405–1407 | quad multiplies the splash by `quad_factor`, 4 when powerups are enabled; a derived constant, as in `T_Damage` | off |
| `DesiredWeapon` 1434 | `rl_pref` | off |
| `RocketSafe` 1402, 1409–1415 | team health protection; Black and Earth Magic runes | off |
| SetMouse 2139–2143; `SetFireButton` 1328–1329 | haste rune doubles nail speed | off |
| `W_FireAxe`, `W_FireLightning`; `quad_factor` | `deathmatch 4` rules; quad ×8 | off |

*At default settings [Table 6.13](#table-6-13) and [Table 6.14](#table-6-14) together have 5 rows of map data, 14 tuned constants, 9 derived constants, 7 skill settings and 16 of general logic. The 5 server options here are counted separately. `.prediction_error` is not read on this path. id's weapon and damage functions are named by contract and add no row.*

The partition for this stage is the reverse of route following's. The waypoint file enters only through the look candidates and the dm6 door. Skill enters everywhere: seven of the ten skill settings are read here, more than in any other chapter.

The tuned constants are the shape of the emulated mouse and of the trigger, a few distances and the weapon bands. The derived constants tie the aim to id's projectile speeds and blast rule.

## What this means in practice {#practical-meaning}

The skill number changes a fight without changing the method. Between 0 and 100, six settings for looking, aiming and firing move together. At 100 the bot follows a moving target with its view and checks the trigger ten times a second. At 0 it does not follow motion, turns slowly, checks twice a second and fires with a larger error. With no enemy in view, it stares at the next waypoint.

To make the bot a harder shot, raising the skill toward 100 is the simple change, but do not expect every part of its aim to improve. In our model of a still bot turning toward a still target, skill 50 settled sooner than skill 100 ([§6.5](#sec-6-5)). Just above 100, a bot can become more reluctant to fire even as its shots are bent toward the target ([§6.7](#sec-6-7)). We did not measure which skill hits most often.

The emulated mouse gives the bot a particular way to miss: late, or past the target, instead of scattered at random around a perfect aim. None of this needs new waypoints. The waypoint file can steer where the bot looks as it travels, but the door on dm6 is the only aiming case written for one map.

If you write QuakeC and want to change aim, the dials are in `SetAttribs` and the shape is in three places: `SetFireButton`'s tolerance line for how patient the trigger is, SetMouse's last lines for how the view accelerates, and the turning block of `PlayerPostThink_apply` for friction, caps and rounding. Reaction time is `.firing_reflex` for the trigger and the 0.2-second think for everything else. Weapon choice is `DesiredWeapon`'s order and its 600-unit bands. `RocketSafe` only screens out rockets and grenades whose estimated splash would kill the bot.

A port to another mod depends on id's weapon contracts in [Table 6.9](#table-6-9) unchanged, especially the projectile speeds 600 and 1000 and the 160-unit splash, which the aiming code copies as literals. A mod that changes a weapon must change those literals too.

## 6.12 Other implementation details {#sec-6-12}

The NetQuake build adds two things to the view: `FixedAngle` rounds the angles shown for a bot that a human has taken over (`mathutil.qc`), and a `qwaim` option shifts the view by half a step (`botai.qc` 1768–1774). These alter view angles rather than the choice of look target; the `qwaim` shift can affect the firing direction. `SetWeapon`, which `W_ChangeWeapon` calls, sits inside Field's CTF markers and only sets `.weapon` at default settings. The grappling hook, impulse 9 and the axe-to-hook toggle are CTF code outside this book. SetMouse's switch to an enemy that blocks the aim belongs to [§3.4](03-noticing-an-enemy.md#sec-3-4), and `T_Damage`'s turn toward an attacker to [§3.7](03-noticing-an-enemy.md#sec-3-7). `PlayerPostThink_apply`'s other blocks are [Chapter 7](07-moving-like-a-player.md)'s.

## 6.13 What changed in Frogbot 0.13 {#sec-6-13}

In 0.13 skill is a trigger and an aim dial and nothing else. Today's bots descend from 0.13 ([§A.4](appendix-a-release-history.md#sec-a-4)).

**Looking.** `BestLook` is gone as a function, but its test on `.look_anywhere` survives inline in the path code of `botpath.qc`. There the bot now looks at a marker in sight of the enemy's waypoint when the enemy's marker (or the goal marker if absent) is nearer by route through it.

**Turning.** `.mouse_vel` and `.mouse_accel` disappear. The turning code in `botthink.qc` always tracks with 180/π and sets acceleration from the error divided by `.firing_reflex`, with `.fast_aim` moving that share into direct tracking.

**Firing.** `SetFireButton` moves to `botweap.qc` and keeps 45% of its text. Its tolerance becomes $(1 + u^2) \times \text{risk\_factor} \times (\texttt{accuracy} + 1440/d)$ with a different blast check (its risk factor starts at 0.5). `RocketSafe`, `DesiredWeapon` and `SelectWeapon` move there unchanged.

**Skill.** `SetAttribs` takes skill from 0 to 20 and fixes `smartness` at 10, so `.look_anywhere`, `.stop_turn_speed`, `.dodge_amount`, `.lookahead_time` and `.prediction_error` are always at their skill-100 values. Skill 0 to 10 sets only `.firing_reflex` (0.5 to 0.1 s) and `.accuracy` (45 to 22.5 degrees), and skill 10 to 20 sets `.fast_aim`, which replaces `.cheat_aim`.
