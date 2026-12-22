---
title: "Chapter 6: Looking, aiming and firing"
weight: 60
---

*Where does the bot look, which weapon does it hold, and when does it press fire?*

A Frogbot looks at its enemy when it has one in view, and otherwise at a waypoint a step or two ahead on its route, picked toward the enemy or along its own motion. Ordinary aiming does not set its view directly; the high-skill shot correction is an exception. Each think it turns the difference between where it looks and where it wants to look into an angular acceleration, and on every frame Field's QuakeC integrates that acceleration, a mouse friction and a tracking term into the bot's view angles, the way a player's hand moves a mouse. The weapon is the first of a fixed order that suits the enemy's estimated distance and will not kill the bot with its own splash. Fire is a separate, faster decision: every 0.1 to 0.5 seconds the bot presses fire if its view is within a random tolerance of the target, or of the target's predicted position for rockets, grenades and nails. There is no random error added to the aim. The trigger can fire before the view has settled; projectile prediction, weapon spread and target motion can also cause misses. So the skill number buys a view that tracks a moving target and accelerates harder into a turn, which is not the same as settling sooner ([§6.5](#sec-6-5)), and a trigger that is checked more often and is more patient; above skill 100 it also bends the shot toward the target.

## 6.1 Where looking, aiming and firing happen {#sec-6-1}

Three blocks of `FrameAI` and one block of `PlayerPostThink_apply` do this chapter's work ([Table 1.4](01-one-server-frame.md#table-1-4)). In the think pass, after the enemy ([§3.4](03-noticing-an-enemy.md#sec-3-4)), the goal ([§4.1](04-choosing-a-goal.md#sec-4-1)) and the path step ([§5.1](05-following-a-route.md#sec-5-1)), the block Field labels `// SetMouse` chooses a look target if there is none and sets the turning accelerations, and the `// SelectWeapon` block may ask for another weapon. After the think, on every frame, the fire think decides the fire button. In the post-physics stage `FrogbotPostPhysics` calls `PlayerPostThink_apply`, which changes weapon on a pending impulse, calls `W_Attack` if the fire button is down, and then turns the view.

[Figure 6.1](#f33) follows the eight stages in frame order. Teal rounded boxes represent code written or replaced by Field, square boxes represent inputs, solid arrows show execution order, and dashed arrows show data passing to its reader (see the [diagram key](00-introduction.md#reading-the-code)). The arrows do not mean that each stage runs unconditionally.

###### Figure 6.1 — Look, aim and fire in one frame {#f33}

![Eight stages from choosing a look target to applying the view, with skill inputs, intermediate fields, weapon impulse, fire button and fast-turn movement cancellation](/figures/f33_aim_pipeline.svg)

*Frame-order schematic; the weapon change is applied before the attack, and the view turns afterward. The fire clock is separate from the ordinary think. Weapon selection and the attack have no direct skill input; SetFireButton writes `.button0_`, which the fire think copies to `.button0`.*

[Table 6.1](#table-6-1) gives the reference for this stage.

###### Table 6.1 — Think-pass entry points {#table-6-1}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `FrameAI`, the SetMouse block | `botai.qc` 1999–2172 | `StartFrame`; a bot's think with `AWARE_SURROUNDINGS` | think pass | Field's code | [§6.4](#sec-6-4) |
| `FrameAI`, the SelectWeapon block | `botai.qc` 2174–2179 | as SetMouse, on 40% of thinks | think pass | Field's code | [§6.6](#sec-6-6) |
| `FrameAI`, the fire think | `botai.qc` 2234–2253 | every frame, for each listed bot that can take damage | think pass, after the think | Field's code | [§6.7](#sec-6-7) |

## 6.2 What the pipeline reads and writes {#sec-6-2}

[Table 6.2](#table-6-2) and [Table 6.3](#table-6-2a), [Table 6.4](#table-6-2b) and [Table 6.5](#table-6-2c) group the fields and globals by role. A trailing underscore marks the frame-local copies, as in earlier chapters.

###### Table 6.2 — Target and route state {#table-6-2}

| Name | Kind | Meaning | Written by |
|---|---|---|---|
| `.look_object`, `look_object_` | field, global copy | what the bot aims at: a player, a marker, or nothing | SetEnemy, `check_sound`, `T_Damage` (Chapter 3); `frogbot_marker_touch` (Chapter 5); `BestLook`; SetMouse's aim trace |
| `.enemy`, `enemy_`, `.enemy_dist` | field, global copy | the enemy and a distance to it, true when seen, half the route length when chosen unseen | `BestEnemy`, SetEnemy ([§3.3](03-noticing-an-enemy.md#sec-3-3)) |
| `.linked_marker`, `linked_marker_` | field, global copy | the marker the bot is walking to | `frogbot_marker_touch` ([§5.7](05-following-a-route.md#sec-5-7)) |
| `.path_state` | field | the chosen link's description; `DM6_DOOR` matters here | `frogbot_marker_touch` |
| `.state` bits `SHOOT_GROUND`, `CLEAR_SHOT`, `HURT_SELF`, `NOTARGET_ENEMY` | field | aim at the floor below the target; the aim trace is clear; hurt yourself to take armor; ignore enemies until the next step | SetMouse; SetMouse; `armor_touch`; `frogbot_marker_touch` |

###### Table 6.3 — View and movement state {#table-6-2a}

| Name | Kind | Meaning | Written by |
|---|---|---|---|
| `.pitch_tangent`, `.yaw_tangent` | field | direction of a unit of angular motion, scaled by `.mouse_vel` over distance | SetMouse |
| `.track_pitchspeed`, `.track_yawspeed` | field | the look target's angular velocity as the bot's view should follow it, degrees per second at skill 100 | SetMouse |
| `.pitchaccel`, `.yawaccel` | field | turning acceleration, degrees per second squared | SetMouse |
| `.pitchspeed`, `.yawspeed` | field | the emulated mouse's own turning speed, degrees per second | turning block |
| `.real_pitch`, `.real_yaw`, `.v_angle` | field | the unrounded view and the view rounded to 360/256 degrees | turning block |
| `.arrow`, `.arrow_time` | field | the movement key and a time before which SetArrows keeps it ([§5.8](05-following-a-route.md#sec-5-8)) | SetArrows; turning block on a fast turn |

###### Table 6.4 — Weapon and trigger state {#table-6-2b}

| Name | Kind | Meaning | Written by |
|---|---|---|---|
| `desired_weapon` | global | the weapon `DesiredWeapon` or the door rule wants | `DesiredWeapon`, `SetFireButton` |
| `.impulse` | field | a weapon-change request, 1 to 8 | `CheckNewWeapon`, `SelectWeapon` |
| `.button0_`, `.button0` | field | the bot's fire button and the copy `PlayerPostThink_apply` reads | `SetFireButton`; the fire think |
| `.fire_nextthink` | field | time of the next fire think | the fire think |
| `.attack_finished` | field | id's refire time | `W_Attack` and the weapon functions |

###### Table 6.5 — Shared damage and friction state {#table-6-2c}

| Name | Kind | Meaning | Written by |
|---|---|---|---|
| `.total_damage`, `.firepower` | field | damage the bot can take; rating of its weapons ([§4.4](04-choosing-a-goal.md#sec-4-4)) | `UpdateTotalDamage`, `UpdateWeapons` |
| `mouse_friction` | global | 5400 degrees per second squared times the frame time ([§1.3](01-one-server-frame.md#sec-1-3)) | `StartFrame` |

## 6.3 Where to look: `BestLook` and `EvalLook` {#sec-6-3}

[Table 6.6](#table-6-1a) gives the reference for this stage.

###### Table 6.6 — Choosing a look target {#table-6-1a}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `BestLook` | `botai.qc` 1107–1188 | SetMouse when there is no look target; `frogbot_marker_touch` 1096 ([§5.7](05-following-a-route.md#sec-5-7)) | think pass | Field's code | [§6.3](#sec-6-3) |
| `EvalLook` | `botai.qc` 30–57 | `BestLook`, once per link of the linked marker | think pass | Field's code | [§6.3](#sec-6-3) |

The bot needs a look target whenever it has none. SetEnemy clears the look target when a player it was looking at goes out of sight ([§3.4](03-noticing-an-enemy.md#sec-3-4)), and the path step calls `BestLook` at a new waypoint when the chosen link has no description and the bot is not looking at a player ([§5.7](05-following-a-route.md#sec-5-7)). SetMouse opens with the first case.

*From `botai.qc`, `FrameAI()` (Field's code), the opening of the SetMouse block.*

```c
                        self.state = self.state & NOT_SHOOT_GROUND_CLEAR_SHOT;

                        if (!look_object_)
                            BestLook();
```

`BestLook` is the only place `.look_anywhere` is read.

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
};
```

With probability `.look_anywhere`, 0 at skill 0 and 1 at skill 100, the bot scores the markers one step beyond the marker it is walking to; otherwise it looks at the marker it is walking to. The first omission holds the second trace, from the linked marker, when the bot itself cannot see the enemy; the second repeats the last five lines for links `.P1` to `.P5`.

The scoring direction `dir_look` is toward the enemy, measured from the linked marker, if the enemy can be seen from the bot's eye or from the linked marker; both traces start and end 22 units above the origins, a player's eye height (`.view_ofs_z` = 22, `client.qc` 658). With no enemy in sight, `dir_look` is the bot's velocity as a fraction of `sv_maxspeed` plus its facing direction, two vectors added with equal weight and then normalized; the velocity term can exceed unit length. `EvalLook` then scores each neighbor.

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

The score is the cosine between `dir_look` and the direction from the linked marker to the neighbor, plus a random number from 0 to 1, so direction and noise have equal weight, as in `EvalPath` ([§5.5](05-following-a-route.md#sec-5-5)). The winner becomes `.look_object`. If every candidate is absent or rejected, this branch leaves the previous global `look_object_` unchanged; it has no explicit fallback. Three kinds of neighbor are skipped, all map data: a link whose description has `NO_LOOK` (47 links, all on dm6), a `DM6_DOOR` link while the dm6 door can take damage (including while closing), and the door's own marker m41 while the door is open. The comments say which state each test means. For a `DM6_DOOR` link `EvalLook` asks whether the door can take damage, where `EvalPath` asks how far it has moved ([§5.5](05-following-a-route.md#sec-5-5)).

So at skill 100 a Frogbot walking toward a waypoint scores the waypoints beyond it by direction toward its enemy, or along its motion and facing when no enemy is in sight, plus noise. That is how a player looks around a corner before taking it. At skill 0 it always looks at the waypoint it is walking to. A look target chosen here is a marker, so SetMouse aims at it; ordinary clear traces to markers do not authorize fire ([§6.7](#sec-6-7)). `BestLook` never explicitly selects the enemy itself; the enemy becomes the look target through SetEnemy, hearing, a hit or SetMouse’s aim trace (Chapter 3). Because any link description suppresses the call at a path step, many links leave the old look target in place ([§5.7](05-following-a-route.md#sec-5-7)). Whatever sets the look target also sets dodging: SetArrows dodges only while the look target is a player who faces the bot ([§5.8](05-following-a-route.md#sec-5-8)), so a look target set by hearing or by a hit starts the dodge too.

## 6.4 Turning the view: SetMouse {#sec-6-4}

SetMouse first picks the point to aim at and runs the aim trace.

*From `botai.qc`, `FrameAI()` (Field's code), SetMouse: the aim point and the aim trace.*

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
// [lines omitted]
                        }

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

At the enemy, the bot aims one unit below its origin, roughly the middle of its body. With the rocket launcher and the enemy more than 96 units away, the bot traces from 16 units above its own origin, where `W_Attack` launches a rocket (`weapons.qc` 1187), to a point 23 units below the enemy's origin, just above its feet; if that is clear it sets `SHOOT_GROUND` and aims 38 units lower still, 15 units under the floor the enemy stands on. This aims for a floor impact near the enemy, but the actual impact and splash depend on geometry and motion. 24 of the 39 units are the depth of a player's box below its origin (`VEC_HULL_MIN`, `defs.qc` 771); the code does not say why the rest is 15, nor why 96 units. The omitted lines handle other look targets: a marker is aimed at its point, and when it is closer than 320 units the horizontal part of the aim is stretched to 320 units so that the view stays near level; with the launcher the aim is always 38 units low; on a `DM6_DOOR` step the bot aims 39 units below the damageable door's point and sets `try_shoot`, and once the door is open it drops the bit and its `NOTARGET_ENEMY` state. The aim trace runs from the bot's launch height. When the bot means to shoot, at the enemy or the door, a clear trace sets `CLEAR_SHOT`; a trace that hits the look target itself sets it in any case. If it hits an enemy player instead, that player becomes the enemy and the look target (lines 2075–2082, classified in [Table 3.5](03-noticing-an-enemy.md#table-3-5)).

The next lines compute how fast the target moves across the bot's view.

*From `botai.qc`, `FrameAI()` (Field's code), SetMouse: tracking and lead.*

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
```

`rel_hor_dir` is the horizontal unit vector toward the aim point, and `yaw_tangent_` is that vector turned 90 degrees to the left, the direction in which a point at the target moves when the bot's yaw grows. The dot product gives the sideways speed. True yaw angular velocity divides that speed by the horizontal distance, but SetMouse divides by the full 3D aim-point distance. At skill 100 `.mouse_vel` converts this estimate to degrees per second (180/π); at skill *s* it scales it by *s*/100. If the horizontal distance is 100 units and the vertical offset is 100, the estimate is only 100/√20000 ≈ 0.707 of the true yaw rate. It is exact instantaneously for a level aim point, not for an elevated one. The pitch lines, omitted, do the same in the vertical plane. Field's comment calls `.mouse_vel` "a skill factor from 0 to 1"; `SetAttribs` makes it 0 to 57.29578, so the comment is older than the code ([Table 1.6](01-one-server-frame.md#table-1-6)).

[Figure 6.2](#f34) isolates the yaw calculation. The dot product in QuakeC returns a scalar, not another vector: motion directly toward the bot contributes nothing to yaw tracking; motion along the perpendicular contributes its full signed speed.

###### Figure 6.2 — Sideways motion changes yaw {#f34}

![Plan view showing the horizontal direction from bot to target, its perpendicular yaw tangent and the projection of target velocity onto that tangent](/figures/f34_yaw_geometry.svg)

*Conceptual vector diagram, not a map view. The perpendicular is a unit vector; the drawn lengths are illustrative.*

For a projectile weapon and a clear shot at the enemy, the aim point moves ahead by the tracking speed times the projectile's flight time, distance over speed: 600 units per second for grenades and 1000 for rockets and nails, the launch speeds `W_Attack` gives them (`weapons.qc` 1106–1110, 1175) and that `W_FireSpikes` gives nails (684, 729). With the haste rune, a rune game option, the aim assumes nails fly twice as fast. At skill 100 the lead angle is the target's crossing speed over the projectile speed in radians, the first-order intercept: an opponent crossing at 320 units per second is led by 0.32 radians, 18.3 degrees, for a rocket. The grenade lead ignores the grenade's 200 units per second of lift and its fall. At skill 50 the bot leads half as much and tracks half the target's motion.

The last lines turn the error into acceleration.

*From `botai.qc`, `FrameAI()` (Field's code), SetMouse: the lines that turn the view, and the SelectWeapon block.*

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

                    //
                    // SelectWeapon
                    //

                        if (random() < 0.4)
                            SelectWeapon();
```

The error is the remaining angle to the aim point minus a tenth of a second of the current turning speed, so the bot starts to slow a turn before it arrives. `.mouse_accel`, 2 at skill 0 and 10 at skill 100, turns each degree of that error into 2 to 10 degrees per second squared of acceleration. The constant 5400 equals the mouse friction `StartFrame` sets, 5400 degrees per second squared ([§1.3](01-one-server-frame.md#sec-1-3)): adding it in the direction of the error cancels the friction while the bot speeds up a turn, and doubles the braking when the error and the current turn have opposite signs. Neither 0.1 nor 5400 has a stated reason. These accelerations are set once per think, about every 0.2 seconds, and act on every frame until the next think.

## 6.5 The emulated mouse: the turning block {#sec-6-5}

[Table 6.7](#table-6-1b) gives the reference for this stage.

###### Table 6.7 — Applying the controls {#table-6-1b}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `PlayerPostThink_apply`, weapon and turning blocks | `client.qc` 1107–1149, 1311–1390 | `FrogbotPostPhysics` (home of both: Chapter 7) | post-physics | Field's code; it replaces id's `PlayerPostThink` and keeps 17% of id's tokens | [§6.5](#sec-6-5) |

In ordinary aiming the view itself changes only in `PlayerPostThink_apply`, after the engine has moved the bot. The high-skill shot correction in [§6.7](#sec-6-7) is an exception. That function's home is [Chapter 7](07-moving-like-a-player.md#sec-7-8); its turning block is explained here.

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

Each frame the mouse's own speed gains the acceleration and loses `mouse_friction`, stopping at zero rather than reversing. The view turns at that speed plus the target's tracking speed minus the part of the bot's own velocity that sweeps the target across its view, with the same scale `.mouse_vel` gives. At skill 100 the tracking terms compensate for relative motion using tangents sampled at the last think. The yaw estimate is exact only for a level aim point; changing geometry and the speed caps can leave additional error. At skill 0 there is no tracking, and the slow mouse does everything.

If the total turning speed exceeds `.stop_turn_speed`, 135 degrees per second at skill 0 and 540 at skill 100, the bot releases its movement key and the turn is capped at 540 degrees per second. `.arrow` stays 0 until a later think's SetArrows chooses a key again, and `.arrow_time`, set one frame ahead, keeps SetArrows and Chapter 8's obstruction branch from overriding it meanwhile ([§5.8](05-following-a-route.md#sec-5-8)). Because the total includes tracking, a close target crossing fast also stops the bot's feet. We infer that Field wanted a bot to stop running while it whips its view round, as a player does, but the code gives no reason.

**A higher skill does not settle a turn sooner in every case.** We retyped the yaw half of the two blocks above as a small model and turned a still bot toward a still target, with 100 random think phases for each of five skills, three turns and four frame times from 1/72 to 0.05 seconds. The times below run from the think that first aims at the target to the moment after which the view stays within 5 degrees of it.

| Turn | Skill 0 | Skill 25 | Skill 50 | Skill 75 | Skill 100 |
|---|---|---|---|---|---|
| 30 degrees | 0.98–1.00 | 0.69–0.70 | 0.55–0.57 | 0.69–0.80 | 0.85–0.88 |
| 90 degrees | 1.83–2.00 | 0.75–1.05 | 1.00–1.14 | 0.90–0.95 | 1.05–1.40 |
| 170 degrees | 2.03–2.20 | 1.14–1.23 | 1.21–1.25 | 1.00–1.50 | 1.45–1.54 |

*Seconds. Each entry gives the lowest and highest of four medians, one per frame time. Model output, not a measurement of the game: yaw only, no tracking, constant frame time, double-precision arithmetic. The model, its tests and all 6,000 trials are in `workflow/models` in the book's repository.*

Skill 0 is the slowest throughout, but skill 100 settles later than skill 50 on every turn and at every frame time we tried. The arithmetic shows why. A fast turn makes the damping term large, so the error changes sign while the view is still short of the target. The braking order and the friction then remove about 10,800 degrees per second in each second, which stops even a 540-degree turn within about 0.05 seconds. The rest of the 0.2 seconds until the next think is lost, and the view starts again from rest. When a think lands just before the change of sign, the acceleration runs on for another 0.2 seconds and carries the view past the target instead: the largest overshoot in the model was 68 degrees, at skill 100 on a 170-degree turn. What skill 100 adds against a moving opponent is the tracking term, which this model leaves out, and the trigger does not wait for the view to settle ([§6.7](#sec-6-7)).

The view is rounded to multiples of 1.40625 = 360/256 degrees, the step Field's comment in `FixedAngle` names (`mathutil.qc`). We infer that it reproduces the one-byte angles a client sends; the code does not say. The pitch half (lines 1313–1344) is the same, with the speed capped at 450 degrees per second and the pitch held between 78.75 degrees down and 71.72 up, both multiples of 360/256, and the rounded upward pitch is shifted toward zero by up to 2.8125 degrees, which Field's comment calls "crosshair" (1381–1390). These limits are tuned; we infer they keep the view inside the engine's pitch range, which we did not check.

So a Frogbot aims through an emulated mouse. Its view has a speed and an acceleration, the acceleration is set every 0.2 seconds from the error, friction brakes it, and the target's motion is followed by a separate feed-forward term. No line adds random error to the aim. The remaining error includes mouse lag, tracking approximations and rounding.

## 6.6 Which weapon: `SelectWeapon`, `DesiredWeapon` and `RocketSafe` {#sec-6-6}

[Table 6.8](#table-6-1c) gives the reference for this stage.

###### Table 6.8 — Weapon selection {#table-6-1c}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `SelectWeapon` | `botai.qc` 1571–1592 | the SelectWeapon block | think pass | Field's code | [§6.6](#sec-6-6) |
| `DesiredWeapon` | `botai.qc` 1429–1534 | `SelectWeapon` | think pass | Field's code | [§6.6](#sec-6-6) |
| `RocketSafe` | `botai.qc` 1397–1421 | `DesiredWeapon` | think pass | Field's code | [§6.6](#sec-6-6) |
| `CheckNewWeapon` | `botai.qc` 1542–1563 | `SelectWeapon`; `SetFireButton` 1231 | think pass; fire think | Field's code | [§6.6](#sec-6-6) |

On 40% of thinks SetMouse ends by calling `SelectWeapon`.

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

Two special cases come first. On a `DM6_DOOR` step weapon selection is left to the door rule in `SetFireButton` ([§6.7](#sec-6-7)), and `SelectWeapon` leaves it alone. `HURT_SELF` is the other. `armor_touch` sets it when the bot touches the armor that is its goal but cannot take it, because its own `.total_armor` is at least the item's ([§4.4](04-choosing-a-goal.md#sec-4-4)), and only when `marker_time` is nonzero, the bot is not looking at a player, has no rocket in flight (`.movetarget.owner`) and is not firing; it also makes the armor the linked marker for 0.5 seconds (`items.qc` 317–330). With the launcher, rockets, at least 50 health and no quad damage, the bot switches to the launcher; otherwise it drops the plan. SetMouse then aims the pitch at 180 degrees, which the turning block clamps to 78.75, steeply down toward the floor (`botai.qc` 2089–2090). When the pitch reaches 78.75, `SetFireButton` fires and clears the bit (1234–1243). The rocket is intended to strike the floor near the bot's feet, and the armor rule in `T_Damage` takes part of the damage from the armor ([§6.8](#sec-6-8)). We infer the purpose: to wear the armor down until the item on the floor is worth taking, so the opponent cannot take it. It is not a rocket jump; nothing presses jump. The 50 is tuned. A later touch of a marker that is not on the way also clears the bit ([§5.4](05-following-a-route.md#sec-5-4)).

Otherwise `DesiredWeapon` chooses. Its first block applies only under the server option `rl_pref`, which makes a safe launcher the first choice; it is off by default.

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

The lightning gun wins if the bot has cells and the enemy is within 600 units, the reach of id's lightning trace (`W_FireLightning`, `weapons.qc` 547), and, when the bot is looking at the enemy, the raw `vectoangles` pitch passes the strict −15 to +15 test. The code does not convert this pitch to a signed angle as SetMouse does; with the 0–360 builtin convention documented in `defs.qc` 1213 the window accepts only raw pitch below 15, not elevations represented near 360. Out of that pitch window the gun stays available behind a safe launcher. The next lines, omitted here, take the rocket launcher when the bot has it with rockets and `RocketSafe` agrees, and set `avoid_rockets` when it does not; then a lightning gun held back by the pitch test wins.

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

Within 600 units of the enemy the order is grenade launcher (if rockets are safe), super nailgun, super shotgun, nailgun; beyond 600, or with none of these, the shotgun. The 600 here is the lightning gun's reach reused for weapons with no such limit, so we class it as tuned. `.enemy_dist` is the true distance only while the enemy is seen; for an enemy chosen unseen it is half the route length to it ([§3.3](03-noticing-an-enemy.md#sec-3-3)). If the bot has no shells and nothing earlier qualifies, the function returns without setting `desired_weapon`, a global, so `CheckNewWeapon` may act on the value the last bot left there; `W_ChangeWeapon` refuses a weapon the bot does not hold or lacks sufficient ammunition for (two nails for the super nailgun, two shells for the super shotgun). A stale choice that passes these tests can actually change the weapon. `DesiredWeapon` never tests whether the bot is under water, though `W_FireLightning` discharges the cells there; we did not check whether a bot on the three maps can be in water with an enemy within 600 units.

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

The omitted lines multiply the estimate by `quad_factor` under quad damage, 4 at `deathmatch` 1, the factor `T_Damage` applies, and by the Black and Earth Magic runes in the rune game. The splash estimate is a straight line in the enemy's distance. Its slope is derived: `T_RadiusDamage` deals 120 minus half the distance to a rocket's or grenade's blast, and halves the result for the attacker (`combat.qc` 264, 282; `weapons.qc` 383, 588), so a blast at the enemy's distance *d* costs the bot $60 - 0.25d$. Field's intercept is 80, not 60, as if the blast were 80 units nearer than the enemy; the code gives no reason, so the intercept is tuned. Rockets count as unsafe only when the estimate reaches `.total_damage`, the damage that would kill the bot. With 100 health and no armor that never happens without quad: the estimate is at most 80. So `RocketSafe` is a guard against suicide, mostly under quad, and not a preference for range. Beyond 320 units it always passes.

`CheckNewWeapon` turns the choice into an impulse, 1 to 8 as a player's number keys, but only if the bot is not already holding it. `PlayerPostThink_apply` passes impulses 1 to 9 to `W_ChangeWeapon` (`client.qc` 1121–1142) at the next post-physics stage once `.attack_finished` has passed.

## 6.7 When to press fire: the fire think and `SetFireButton` {#sec-6-7}

[Table 6.9](#table-6-1d) gives the reference for this stage.

###### Table 6.9 — Trigger and self-damage setup {#table-6-1d}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `SetFireButton` | `botai.qc` 1196–1389 | the fire think | fire think | Field's code | [§6.7](#sec-6-7) |
| `armor_touch`, the `HURT_SELF` lines | `items.qc` 317–330 | the engine, when a player touches armor | engine physics | Field's code; it replaces id's function and keeps 47% of id's tokens ([Table 4.15](04-choosing-a-goal.md#table-4-15)) | [§6.7](#sec-6-7) |

Fire is decided on its own clock, in `FrameAI`'s think pass after the think, on every frame.

*From `botai.qc`, `FrameAI()` (Field's code), the fire think.*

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
```

Every `.firing_reflex` seconds, 0.5 at skill 0 and 0.1 at skill 100, the bot runs `SetFireButton`; on other frames it releases fire unless it holds a continuous weapon (the nailguns and the lightning gun). A shotgun or launcher is therefore fired by a press one frame long, as a click; a continuous weapon is held. The schedule keeps its phase, as the think's does ([§1.4](01-one-server-frame.md#sec-1-4)). `.firing_reflex` is exactly the reciprocal of `.mouse_accel` ([§1.5](01-one-server-frame.md#sec-1-5)).

*From `botai.qc`, `SetFireButton()` (Field's code), the gates and the `HURT_SELF` shot.*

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

    look_object_ = self.look_object;

    if (look_object_)
// [lines omitted]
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

            if (self.state & CLEAR_SHOT)
```

While a continuous weapon fires, each fire think keeps the button down with probability 0.666667 and otherwise looks at the shot again, so the aim is rechecked every third fire think on average. A weapon that is not continuous waits for id's refire time, `.attack_finished`, which `W_Attack` sets 0.5 seconds ahead for the shotgun, 0.7 for the super shotgun, 0.6 for grenades and 0.8 for rockets. An already pending weapon change blocks a fresh fire test, except when continuous fire was retained by the earlier random gate. The bot fires only at a look target of another team; a marker has team 0 and a bot never does, so the test passes for markers, but an ordinary marker does not get `CLEAR_SHOT` merely from an unobstructed trace; a trace hitting the look object itself does set it. The door rule omitted between the two segments prefers shotgun with shells, then nailgun, super nailgun or lightning gun with the corresponding weapon and ammunition. It calls `CheckNewWeapon` even if none qualifies, leaving the global `desired_weapon` stale in that case. It has no return after the call. On the [closing-door link from Chapter 5](05-following-a-route.md#sec-5-7), even with a goal outside zone 1, `door_go_down` has restored `.takedamage`, SetMouse retains `DM6_DOOR` and aims at the door, and `SelectWeapon` returns early. After the initial refire, impulse and team gates, the door rule can request a new weapon and still fall through to `HURT_SELF` or the `CLEAR_SHOT` test. That test uses the current weapon and view; the rocket blast check is skipped for the non-client door. If fire is accepted, `PlayerPostThink_apply` processes the impulse before attacking, so the shot can use the new weapon, or the old one if the switch fails. An explosive shot is not categorically excluded when no preferred weapon qualifies. Opening the door is conditional on a successful shot, not guaranteed. Splash avoidance is an inferred rationale.

With a clear shot, the function measures the pitch and yaw errors from the current view to the target's point, 39 units lower with `SHOOT_GROUND`, as SetMouse aimed. The point is the target's `absmin + view_ofs`. For a marker that is its origin ([§2.3](02-the-waypoint-graph.md#sec-2-3)), but for a player it is 16 to 17 units off the origin toward −*x* and −*y* and 2 to 3 units below it, because a player's box is centered on its origin and its `.view_ofs` has no horizontal part; SetMouse aimed at the origin. We infer the offset is unintended. It is about 24 units sideways at most, an angle under about $1380/d$ degrees at distance *d*, which is smaller than the distance term of the tolerance below before the random factor.

For a projectile weapon and a player target the bot also tests the lead: if the yaw to where the target will be after the projectile's flight, with the same speeds as SetMouse, is nearer the current view than the yaw to the target, that error is used. Here the full lead is used at every skill; only the pitch is never led. For the launcher, the omitted lines 1286–1324 first trace 600 units along the view from the launch height. If the trace hits something, there will be a blast at that point: the bot gives up if the blast point cannot see the target, and for each player within 160 units of it that the blast can see, the radius of a rocket's splash in `T_RadiusDamage` (120 + 40, `combat.qc` 251), it widens the tolerance by the inverse of the trace fraction for an enemy, narrows it by the trace fraction for itself, and refuses to fire if a teammate would be caught. A near blast that catches the enemy makes the bot fire more readily; one that would catch itself, less.

*From `botai.qc`, `SetFireButton()` (Field's code), the accuracy and `cheat_aim` lines.*

```c
                risk = random();
                risk = risk * risk * (self.accuracy + (1440 / rel_dist));    // 1440 = 90 * 16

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

`rel_dist` is the distance to the target's point minus 16. The tolerance in degrees is

$$
\text{risk} = u^2 \left(\texttt{accuracy} + \frac{1440}{d - 16}\right) \times \text{risk\_factor},
$$

where $u$ is a fresh `random()` and *d* the distance. The bot fires when both errors are within it. There is no guard here for zero or negative `rel_dist` (d ≤ 16); the expression is not a valid positive tolerance throughout that range. `.accuracy` falls from 45 degrees at skill 0 to 22.5 at skill 100, so a skilled bot waits for a smaller error. The second term makes the tolerance wider close up; Field's comment gives 1440 = 90 × 16, so at 16 units beyond the 16 subtracted it is 90 degrees. 16 units is half a player's width (`VEC_HULL_MAX`, `defs.qc` 772); the factor 90 has no stated reason, and for a far target the term is π/2 times the half-angle a player's box subtends. Squaring the random number makes small tolerances common: the median of $u^2$ is 0.25 and its mean 1/3. At 400 units and skill 100 the ceiling is 22.5 + 1440/384 = 26.25 degrees, the median tolerance 6.6 degrees.

Above skill 100, `.cheat_aim` = (*s* − 100)/100 blends the tolerance toward a fixed $22.5 + 360/(d - 16)$ degrees, 360 = 22.5 × 16 in Field's comment, without the random factor, and then pulls the view that fraction of the way to the desired angles. The pull moves `.v_angle` only. `W_Attack` in the same frame's post-physics stage reads it, and the turning block that follows rewrites `.v_angle` from `.real_pitch` and `.real_yaw`, which the pull did not touch. So `.cheat_aim` bends the shot, not the bot's view. At skill 200 an accepted shot uses the selected desired angles (including predicted yaw if chosen); weapon spread and projectile motion still apply.

The blend starts from `.accuracy`, and above skill 100 `SetAttribs` does not set it ([§1.5](01-one-server-frame.md#sec-1-5)). On a pool entity that never held a bot it is 0, so the random part of the tolerance is $u^2 \cdot 1440/(d-16)$ alone: at 400 units its mean is 1.25 degrees, against 8.75 at skill 100. Mixing in the fixed 23.4 degrees with weight *c*, the mean tolerance at 400 units is $1.25 + 22.2c$ degrees, which reaches skill 100's 8.75 only at *c* ≈ 0.34, skill 134. Between 101 and 133 such a bot has a smaller mean tolerance than at 100, while each shot it fires is pulled a fraction *c* of the way onto the target. On an entity that last held a bot at skill *s* ≤ 100 the blend starts from that bot's `.accuracy`. This is a derivation from the code, not a measurement.

`.button0_` becomes `.button0` at the end of the fire think, and in the post-physics stage `PlayerPostThink_apply` calls id's `SuperDamageSound` and `W_Attack` (`client.qc` 1144–1149).

[Figure 6.3](#f35) isolates the final ordinary trigger test, after the earlier guards have passed. For example, if the sampled tolerance is 8 degrees, a pitch error of 5 and yaw error of 9 fails; a yaw error of 7 passes. These are illustrative values, not a recorded shot. The errors are compared separately, not combined into a circular cone.

###### Figure 6.3 — Two errors, one tolerance {#f35}

![Measure absolute pitch and yaw errors, optionally keep the smaller projectile yaw error, calculate risk and return unless both errors fit the tolerance](/figures/f35_fire_gate.svg)

*Ordinary trigger test after the guards; the projectile prediction and blast-risk branches are conditional, and the cheat-aim branch is omitted.*

## 6.8 id's weapon and damage code {#sec-6-8}

[Table 6.10](#table-6-1e) gives the reference for this stage.

###### Table 6.10 — Shared weapon and damage entry points {#table-6-1e}

| Function | File, lines | Called by | Stage | Lineage | Explained in |
|---|---|---|---|---|---|
| `W_Attack` | `weapons.qc` 961–1215 | `PlayerPostThink_apply` 1148 | post-physics | Field's code; it replaces id's function, keeps about 38% of id's tokens and carries CTF-marked rune lines | [§6.8](#sec-6-8) |
| `W_ChangeWeapon` | `weapons.qc` 1239–1322 | `PlayerPostThink_apply` 1130 | post-physics | Field's code; it replaces id's function and keeps 36% of id's tokens | [§6.8](#sec-6-8) |
| `T_Damage`, `T_RadiusDamage` | `combat.qc` 61–239, 247–300 | the weapon functions and projectile touches | at a hit | Field's code; they replace id's functions and keep 48% and 41% of id's tokens | [§6.8](#sec-6-8) |

From `.button0` and `.impulse` on, a Frogbot uses the shared player weapon machinery, through the weapon and damage functions of `weapons.qc`, `combat.qc` and `player.qc`. This chapter stops at their contracts. [Table 6.11](#table-6-3), [Table 6.12](#table-6-3a) and [Table 6.13](#table-6-3b) give the contracts with their lineage.

###### Table 6.11 — id's weapon and damage machinery on the path, by contract {#table-6-3}

| Function | File | Contract | Lineage |
|---|---|---|---|
| `W_Attack` | `weapons.qc` | fires the current weapon, sets `.attack_finished`; launches rockets (1000 units/s, `RocketAlert` as think) and grenades (600 forward, 200 up) itself | Field's code (replaces id's; about 38% of id's tokens; CTF rune lines) |
| `W_ChangeWeapon` | `weapons.qc` | maps impulses 1–9 to weapons, refuses a weapon the player lacks or cannot feed | Field's code (replaces id's; 36%); calls `SetWeapon`, CTF-marked third-party code that only sets `.weapon` at default settings |
| `W_SetCurrentAmmo` | `weapons.qc` | sets `.currentammo`, the view model and the ammo icon | id's code as modified by Field |
| `W_BestWeapon` | `weapons.qc` | best weapon with ammo when the current one runs dry; never a launcher | id's code as modified by Field |
| `CycleWeaponCommand`, `CycleWeaponReverseCommand` | `weapons.qc` | impulses 10 and 12; a bot never sends them | id's code as modified by Field |

###### Table 6.12 — Firing and animation contracts {#table-6-3a}

| Function | File | Contract | Lineage |
|---|---|---|---|
| `W_FireShotgun`, `FireBullets` | `weapons.qc` | 6 pellets of 4 damage with spread (0.04, 0.04); the super shotgun 14 with (0.14, 0.08) | id's code as modified by Field; `FireBullets` Field's code in the QuakeWorld build (replaces id's; 47%) |
| `W_FireSpikes`, `launch_spike` | `weapons.qc` | nails at 1000 units/s from 16 units above the origin, 9 or 18 damage | Field's code (replaces id's; 49%; CTF lines); id's code as modified by Field |
| `W_FireLightning`, `LightningDamage`, `LightningHit` | `weapons.qc` | 600-unit trace, 30 damage per cell; discharges all cells under water | id's code as modified by Field |
| `SpawnBlood`, `crandom` | `weapons.qc` | blood effect; a random number from −1 to 1 | id's code as modified by Field; id's code |
| `SuperDamageSound` | `weapons.qc` | quad sound, at most once a second | id's code as modified by Field (with CTF rune lines) |
| `player_shot1`, `player_axe1`–`player_axed1`, `player_rocket1`, `player_nail1`, `player_light1`, `muzzleflash` (QuakeWorld) | `player.qc` | attack animations; the nail and lightning frames refire while `.button0` is down | id's code; `player_nail1` and `player_light1` id's code as modified by Field |

###### Table 6.13 — Damage and display contracts {#table-6-3b}

| Function | File | Contract | Lineage |
|---|---|---|---|
| `T_Damage` | `combat.qc` | applies quad, armor (`TeamArmorDam`), knockback, health, pain or death | Field's code (replaces id's; 48%) |
| `T_RadiusDamage`, `CanDamage` | `combat.qc` | 120 − half the distance within 160 units, to targets `CanDamage` can see; half to the attacker, applied last | Field's code (replaces id's; 41%); id's code as modified by Field |
| `TeamArmorDam` | `combat.qc` | protects a teammate's armor under the `armorplay` option | Field's code |
| `PlayerPain` | `player.qc` | pain animation and sound | id's code as modified by Field |
| `FixedAngle` | `mathutil.qc` | NetQuake only: rounds a displayed angle | Field's code |

*Lineage is given for the QuakeWorld build, or for NetQuake where a function exists only there. Percentages are the share of id's tokens a replaced function keeps.*

A port to another mod depends on these contracts unchanged: impulses 1 to 8 mean the eight weapons, `.button0` fires, `.attack_finished` holds the refire time, rockets fly at 1000 units per second and grenades at 600, a rocket's splash reaches 160 units from the impact to the target box centre and costs 120 minus half the distance, the attacker takes half, and the lightning gun reaches 600 units. The replaced functions include rune, CTF and bookkeeping changes (`DELAY_UPDATE_WEAPONS`, the alerts of [§5.6](05-following-a-route.md#sec-5-6)), not these numbers. In both builds `W_FireAxe` and `W_FireLightning` carry QuakeWorld's `deathmatch 4` rules, a 75-point axe and a 50% chance that discharging under water kills only the shooter (`weapons.qc` 101–105, 493–504), which are off at `deathmatch` 1.

One line of `T_Damage` matters for looking. It turns a victim toward an attacker with more `.firepower` than its current look target ([§3.7](03-noticing-an-enemy.md#sec-3-7)), and the test does not exclude `attacker == targ`. A bot hurt by its own rocket's splash, whose firepower exceeds its look target's, therefore makes itself its look target. At its next think SetEnemy finds itself visible and not its enemy, and drops the look target unless `.enemy_time` is still running; SetMouse then calls `BestLook`, and only the think after does SetEnemy look at the enemy again. Until then `SetFireButton` will not fire, because the bot shares its own team. In the dm6 duel, a bot with the launcher (firepower 100) that catches its own splash while fighting a shotgun opponent (10) loses its aim for at least one think, about 0.2 seconds; while `.enemy_time` runs, up to a second after a hit by the opponent, SetMouse aims at the bot's own box, toward a fixed compass direction. This is a code reading, not a recorded game.

## 6.9 What skill buys {#sec-6-9}

[Table 6.14](#table-6-4) gathers every skill setting this chapter reads.

###### Table 6.14 — Skill settings on the look-aim-fire path {#table-6-4}

| Field | Formula, skill 0 → 100 | Read in | Effect |
|---|---|---|---|
| `.look_anywhere` | $0.01s$: 0 → 1 | `BestLook` | probability of looking ahead, toward the enemy or the motion, instead of at the next waypoint |
| `.mouse_vel` | $0.5729578s$: 0 → 57.29578 | SetMouse; turning block | share *s*/100 of the tracking estimate and projectile lead; yaw uses 3D rather than horizontal distance |
| `.mouse_accel` | $2 + 0.08s$: 2 → 10 s⁻² | SetMouse | turning acceleration per degree of error |
| `.stop_turn_speed` | $135 + 4.05s$: 135 → 540 degrees/s | turning block | turning faster than this releases the movement key |
| `.firing_reflex` | $1/(2 + 0.08s)$: 0.5 → 0.1 s | fire think | time between fire decisions |
| `.accuracy` | $45 - 0.225s$: 45 → 22.5 degrees | `SetFireButton` | ceiling of the random fire tolerance, plus 1440/(*d* − 16) |
| `.cheat_aim` | 0; above 100, $0.01(s - 100)$: 0 → 1 | `SetFireButton` | blends the tolerance toward 22.5 + 360/(*d* − 16) and pulls each shot that share onto the target |

*`.prediction_error` is not read on this path. `UpdateGoal` copies it into `prediction_error_` (307); `EvalGoal` uses that global (217) to blur predicted item respawn times ([§4.5](04-choosing-a-goal.md#sec-4-5)). SetMouse uses current velocity for its approximate angular lead, scaled by `.mouse_vel`; the fire test uses a separate, unscaled position prediction for yaw.*

Each of the seven acts by a different route. Four act on the view: what it looks at, how well it follows a moving target, how hard it accelerates against an error and how freely it turns while running. Two act on the trigger: how often it is checked and how small an error it waits for. None adds or removes noise from the aim point. The bot's precision is the emulated mouse's precision at the moment it fires, and the skill number moves both the mouse and the moment. More is not always better: in the model of [§6.5](#sec-6-5) the view of a skill-100 bot comes to rest on a still target later than that of a skill-50 bot.

## 6.10 The dm6 duel: one rocket {#sec-6-10}

The running example is a hand trace under stated assumptions, not a recorded game. On the leg from m57 to m122 the bot, at skill 100 and holding the rocket launcher with 5 rockets, hears the opponent's shot near m58 and makes the opponent its look target ([§3.8](03-noticing-an-enemy.md#sec-3-8)). The example assumes that the opponent stands 414.8 units away with nothing blocking the line between them.

At the next think SetMouse aims at the opponent. The distance exceeds 96 units; if the trace to just above the opponent's feet is clear, the bot sets `SHOOT_GROUND` and aims 38 units lower, at the floor beside it. With a clear aim trace it sets `CLEAR_SHOT`, computes the opponent's tracking estimate with the full factor 180/π, and leads the aim point by the rocket's flight time, 0.41 seconds: nothing if the opponent stands, 18.3 degrees if it crosses at 320 units per second. The turning acceleration is 10 degrees per second squared per degree of adjusted error, with a signed 5400 offset for nonzero acceleration against friction. How far the bot must turn depends on where it was looking, which the stored files do not give.

On 40% of thinks `SelectWeapon` runs. The step from m57 has no `DM6_DOOR` and `HURT_SELF` is clear, so `DesiredWeapon` chooses: `rl_pref` is off, the bot has no lightning gun, and it has the launcher with rockets. `RocketSafe` estimates 80 − 0.25 × 414.8 = −23.7, no splash, so `desired_weapon` is the launcher. If the bot already holds it, `CheckNewWeapon` does nothing; otherwise it sets impulse 7, fire waits, and `W_ChangeWeapon` switches at the next post-physics stage.

Every 0.1 seconds the fire think calls `SetFireButton`. Once the last shot's 0.8 seconds have passed, the bot measures its errors to a point 39 units below the opponent's `absmin + view_ofs`. Suppose the 600-unit trace along its view meets the floor beside the opponent about 415 units out: the trace fraction is about 0.69, the blast point sees the opponent, the opponent is within 160 units of it and the bot is not, so the tolerance is widened by 1/0.69 ≈ 1.45. With *d* − 16 ≈ 399 units the ceiling is (22.5 + 3.61) × 1.45 ≈ 37.9 degrees, and the tolerance is that times a fresh $u^2$. The yaw error used is the smaller of the error to the opponent and to its led position. When both errors fit, `.button0_` is set, copied to `.button0`, and in the post-physics stage `W_Attack` spends a rocket, plays the launch sound through Field's `sound` wrapper, launches the rocket from 8 units ahead and 16 up along the bot's rounded view at 1000 units per second with `RocketAlert` as its think ([§5.6](05-following-a-route.md#sec-5-6)), and sets `.attack_finished` 0.8 seconds ahead. On the next frame, if the fire clock is not due, the fire think releases the button.

Two things in this beat are general. The bot aims at the floor, not the body, with the launcher. And the moment it fires is random within a window the distance and skill set, so two runs of the same trace would fire at different times with different errors.

## 6.11 What looking and firing depend on {#sec-6-11}

[Table 6.15](#table-6-5) lists every tuned constant on this path, and [Table 6.16](#table-6-6) classifies every decisive input.

###### Table 6.15 — Tuned constants of looking, aiming and firing {#table-6-5}

| Where | Constant | Value | Unit | Rationale |
|---|---|---|---|---|
| `BestLook` 1139; `EvalLook` 49–50 | weights of motion and facing; of direction and noise | 1, 1; 1, 1 | | none recoverable |
| SetMouse 2017–2023, 2038, 2060; `SetFireButton` 1250 | launcher ground shot: minimum distance; trace end below the origin; aim lowered | 96; 23; 38 (39 in the fire test) | units | 24 of the 39 is a player's depth below its origin; the rest none recoverable |
| SetMouse 2048–2055 | horizontal stretch of a near marker | 320 | units | none recoverable |
| SetMouse 2153–2154 | anticipation of the current turn | 0.1 | s | none recoverable |
| SetMouse 2164–2172 | offset against friction | 5400 | degrees/s² | equals `StartFrame`'s tuned mouse friction ([§1.3](01-one-server-frame.md#sec-1-3)) |
| turning block (`client.qc` 1331–1334, 1366–1369) | caps on turning speed, pitch and yaw | 450; 540 | degrees/s | none recoverable; 540 is also skill 100's `.stop_turn_speed` |
| turning block (`client.qc` 1338–1341, 1384–1387) | pitch limits; crosshair shift | 78.75, −71.71875; 2.8125 | degrees | multiples of 360/256; comment "crosshair"; we infer the engine's pitch range, unchecked |
| SelectWeapon block 2178 | share of thinks that reconsider the weapon | 0.4 | per think | none recoverable |
| `SelectWeapon` 1580; `armor_touch` (`items.qc` 328) | `HURT_SELF`: least health; time to reach the armor | 50; 0.5 | health; s | none recoverable |
| `DesiredWeapon` 1461–1462, 1500 | lightning gun pitch window; band for the other close weapons | ±15; 600 | degrees; units | none recoverable; 600 reuses the lightning gun's reach |
| `RocketSafe` 1399 | intercept of the splash estimate | 80 | health | none recoverable; the derived intercept would be 60 |
| `SetFireButton` 1200 | keep a continuous weapon firing | 0.666667 | per fire think | none recoverable |
| `SetFireButton` 1290, 1311, 1318 | launcher blast check: trace length; scaling by the trace fraction | 600; 1/*f* and *f* | units | none recoverable |
| `SetFireButton` 1353–1354, 1358 | tolerance: random shape; factor in 1440 = 90 × 16; cheat tolerance in 22.5 + 360/(*d* − 16) | $u^2$; 90; 22.5 | degrees | comments give the products; none recoverable for 90 and 22.5 |

###### Table 6.16 — Decisive inputs of looking, aiming and firing {#table-6-6}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `BestLook` 1142–1182 | candidates are the linked marker's links | map data | dm6: 446 links | the map file |
| `EvalLook` 34 | `NO_LOOK` | map data | 0, 47, 0 links | comment none; the bit's name |
| `EvalLook` 36–47 | `DM6_DOOR` links while shut; m41 while open | map data | dm6 only | comments "door closed", "door open" |
| SetMouse 2032–2045 | shoot the dm6 door on a `DM6_DOOR` step | map data | dm6 only | |
| `SetFireButton` 1220–1232; `SelectWeapon` 1573 | the door's weapon | map data | dm6 only | |
| `BestLook` 1117, 1122 | eye height 22 | derived constant | 22 units | `.view_ofs_z`, `client.qc` 658 |
| `BestLook` 1139 | velocity over `sv_maxspeed` | derived constant | 1/320 s/unit | engine speed limit |
| SetMouse 2015–2019, 2065; `SetFireButton` 1288 | launch height 16 | derived constant | 16 units | `W_Attack` 1187 |
| SetMouse 2134–2142; `SetFireButton` 1280–1330 | projectile speeds | derived constant | 600, 1000 units/s | `W_Attack` 1106–1110, 1175; `W_FireSpikes` 684, 729 |
| `SetFireButton` 1304 | blast radius | derived constant | 160 units | `T_RadiusDamage`: 120 + 40 |
| `SetFireButton` 1252, 1354, 1358 | half a player's width, 16 | derived constant | 16 units | `VEC_HULL_MAX`; inferred |
| `RocketSafe` 1399 | slope 0.25 | derived constant | health per unit | half of half the distance, `T_RadiusDamage` |
| `RocketSafe` 1405–1407 | quad multiplies the splash | server option | `quad_factor` 4 when powerups enabled | derived constant; as `T_Damage` |
| `DesiredWeapon` 1456 | lightning gun band | derived constant | 600 units | `W_FireLightning` 547 |
| turning block (`client.qc` 1343, 1378) | view rounding | derived constant | 360/256 degrees | comment in `FixedAngle` |
| all of [Table 6.15](#table-6-5) | the 14 rows | tuned constant | | |
| `BestLook` 1109 | `.look_anywhere` | skill setting | 0–1 | [Table 1.6](01-one-server-frame.md#table-1-6) |
| SetMouse 2098; turning block | `.mouse_vel` | skill setting | 0–57.3 | |
| SetMouse 2161–2162 | `.mouse_accel` | skill setting | 2–10 s⁻² | |
| turning block (`client.qc` 1362) | `.stop_turn_speed` | skill setting | 135–540 degrees/s | |
| fire think 2242–2244 | `.firing_reflex` | skill setting | 0.5–0.1 s | |
| `SetFireButton` 1354 | `.accuracy` | skill setting | 45–22.5 degrees | unset above skill 100 |
| `SetFireButton` 1356–1374 | `.cheat_aim` | skill setting | 0–1 | |
| `BestLook` 1115–1140 | look toward a visible enemy, else along motion and facing | general logic | | |
| SetMouse 2005, `frogbot_marker_touch` 1095 | `BestLook` only with no look target, or at a plain step without a player in view | general logic | | |
| SetMouse 2010–2063 | aim at the enemy's body or the floor; at a marker's point | general logic | | |
| SetMouse 2065–2074 | `CLEAR_SHOT` from the aim trace | general logic | | the enemy switch is counted in Chapter 3 |
| SetMouse 2098–2148; turning block | tracking and lead by flight time | general logic | | |
| SetMouse 2152–2172; turning block | the emulated mouse: error, acceleration, friction, rounding | general logic | | |
| turning block (`client.qc` 1362–1365) | a fast turn releases the movement key | general logic | | |
| `DesiredWeapon` | the weapon order with ammunition and distance | general logic | | |
| `RocketSafe` 1418 | splash against `.total_damage` | general logic | | |
| `CheckNewWeapon` | weapon to impulse | general logic | | id's impulse numbers |
| `SetFireButton` 1198–1245 | refire time, pending change, team, `CLEAR_SHOT` | general logic | | |
| `SetFireButton` 1245–1350 | errors and the smaller of plain and led yaw | general logic | | |
| `SetFireButton` 1288–1324 | blast check: enemy widens, self narrows, teammate refuses | general logic | | |
| `armor_touch`, `SelectWeapon`, SetMouse 2089, `SetFireButton` 1234 | `HURT_SELF`: shoot the floor to wear down armor | general logic | | purpose inferred |
| fire think 2238–2251 | fire clock; one-frame press for non-continuous weapons | general logic | | |
| `SetFireButton` 1365–1373 | `.cheat_aim` pulls the shot, not the view | general logic | | |
| `DesiredWeapon` 1434 | `rl_pref` | server option | off | |
| `RocketSafe` 1402, 1409–1415 | team health protection; Black and Earth Magic runes | server option | off | |
| SetMouse 2139–2143; `SetFireButton` 1328–1329 | haste rune doubles nail speed | server option | off | |
| `W_FireAxe`, `W_FireLightning`; `quad_factor` | `deathmatch 4` rules; quad ×8 | server option | off | |

*At default settings the table has 5 rows of map data, 14 tuned constants, 9 derived constants, 7 skill settings and 16 of general logic; 5 rows are server options and are counted separately. `.prediction_error` is not read here. id's weapon and damage functions are named by contract and add no row.*

The partition for this stage is the reverse of route following's. The map file enters only through the look candidates and the dm6 door. Skill enters everywhere: seven of the ten skill settings are read here, more than in any other chapter. The tuned constants are the shape of the emulated mouse and of the trigger, a few distances and the weapon bands; the derived constants tie the aim to id's projectile speeds and blast rule.

## 6.12 Code named once {#sec-6-12}

The NetQuake build adds two things to the view: `FixedAngle` rounds the angles shown for a bot that a human has taken over (`mathutil.qc`), and a `qwaim` option shifts the view by half a step (`botai.qc` 1768–1774). These alter view angles rather than the choice of look target; the `qwaim` shift can affect the firing direction. `SetWeapon`, which `W_ChangeWeapon` calls, sits inside Field's CTF markers and only sets `.weapon` at default settings. The grappling hook, impulse 9 and the axe-to-hook toggle are CTF code outside this book. SetMouse's switch to an enemy that blocks the aim belongs to [§3.4](03-noticing-an-enemy.md#sec-3-4), and `T_Damage`'s turn toward an attacker to [§3.7](03-noticing-an-enemy.md#sec-3-7). `PlayerPostThink_apply`'s other blocks are Chapter 7's.

## 6.13 In 0.13 {#sec-6-13}

In 0.13, Field's later test version, `BestLook` is gone as a function, but its test on `.look_anywhere` survives inline in the path code of `botpath.qc`, where the bot now looks at a marker in sight of the enemy's waypoint when the enemy’s marker (or the goal marker if absent) is nearer by route through it. `SetFireButton` moves to `botweap.qc` and keeps 45% of its text; its tolerance becomes $(1 + u^2) \times \text{risk\_factor} \times (\texttt{accuracy} + 1440/d)$ with a different blast check (its risk factor starts at 0.5), and `RocketSafe`, `DesiredWeapon` and `SelectWeapon` move there unchanged. `SetAttribs` takes skill from 0 to 20 and fixes `smartness` at 10, so `.look_anywhere`, `.stop_turn_speed`, `.dodge_amount`, `.lookahead_time` and `.prediction_error` are always at their skill-100 values; skill 0 to 10 sets only `.firing_reflex` (0.5 to 0.1 s) and `.accuracy` (45 to 22.5 degrees), and skill 10 to 20 sets `.fast_aim`, which replaces `.cheat_aim`. `.mouse_vel` and `.mouse_accel` disappear: the turning code in `botthink.qc` always tracks with 180/π and sets acceleration from the error divided by `.firing_reflex`, with `.fast_aim` moving that share into direct tracking. So in 0.13 skill is a trigger and an aim dial and nothing else. Today's bots descend from 0.13 ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)).

## What this means in practice {#practical-meaning}

You can now say what the skill number does in a fight. A Frogbot at skill 100 looks ahead toward its enemy, follows a moving target with its view, accelerates hard into a turn, reconsiders the trigger ten times a second and waits for a small error before firing a rocket at the floor by the opponent's feet. At skill 0 it stares at the next waypoint, does not follow motion, turns slowly, reconsiders the trigger twice a second and fires with a sloppier view. It is the same code with seven numbers changed. Apart from the look candidates and their link descriptions, the dm6 door is the only map-specific aiming case, so a better aimer needs no new waypoints.

The bot aims through an emulated mouse. Its view has momentum and friction, and its view error includes the lag of that mouse when the trigger is pulled. That is a choice with consequences: the emulated mouse can produce player-like misses, overshoots and late corrections, rather than the random scatter of a bot that adds noise to a perfect aim. Above skill 100 that stops being true for the shot, not the view.

If you write QuakeC and want to change aim, the dials are in `SetAttribs` and the shape is in three places: `SetFireButton`'s tolerance line for how patient the trigger is, SetMouse's last lines for how the view accelerates, and the turning block of `PlayerPostThink_apply` for friction, caps and rounding. Reaction time is `.firing_reflex` for the trigger and the 0.2-second think for everything else. Weapon choice is `DesiredWeapon`'s order and its 600-unit bands, and `RocketSafe` only prevents suicide. A port to another mod depends on id's weapon contracts in [Table 6.11](#table-6-3) unchanged, especially the projectile speeds 600 and 1000 and the 160-unit splash, which the aiming code copies as literals; a mod that changes a weapon must change those literals too.
