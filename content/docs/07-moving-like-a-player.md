---
title: "Chapter 7: Moving like a player"
weight: 70
---

*How does the Frogbot's QuakeC turn a chosen direction key and jump button into the motion the engine would give a player?*

It keeps its own copy of the player's movement rules. On every frame the bot's code applies friction, adds the push from the pressed key and starts any jump, using the numbers a player would get. Then it hands the resulting speed to the engine, which adds gravity, moves the bot through the level and stops it at walls.

There is a trick to that last part. The engine treats a Frogbot as a walking monster, and it moves such a monster by its speed only while it is falling. So the code tells the engine, on every frame, that the bot is in the air. Afterwards it sets the record straight and, if a wall seems to have stopped the bot, tries to lift it up a step.

The copy is close but not exact. It follows the original Quake even on a QuakeWorld server, it ignores some server settings, and in a few cases the bot can do what a player could not.

## 7.1 Where movement happens {#sec-7-1}

Movement is spread over four stages of the frame ([§1.4](01-one-server-frame.md#sec-1-4)). In outline, for each living bot:

```text
pre-physics pass:
    slow down by friction
    speed up along the pressed key                     (7.4 to 7.6)
    check for edges; maybe change the key or press jump   (Chapter 8)
think pass, when due:
    choose the key for the next frame                  (Chapter 5)
pre-think pass:
    measure the water, then jump, swim or burn         (7.7)
    tell the engine that the bot is in the air         (7.3)
engine:
    add gravity, slide the bot along its velocity, stop it at walls and floors
post-physics:
    set the ground record straight                     (7.3)
    if a wall stopped the bot, try to step up          (7.8)
    play the landing sound, fire, turn the view
```

[Figure 7.1](#f36) follows the movement stages in order. Teal rounded boxes are code written or replaced by Field, and the square gray box is the engine (see the [diagram key](00-diagram-key.md)). Arrows show order, not unconditional calls. The intervening think pass chooses the next frame's key.

###### Figure 7.1 — Movement across the engine boundary {#f36}

![Seven stages from friction and key acceleration through hazard avoidance, jump preparation, engine slide and landing touch, ground and water restoration, wall retry and post-think](/figures/f36_movement_frame.svg)

*Frame-order schematic for a living bot; the ground flag swap and water gravity offset are conditional.*

### Which code runs in each stage {#table-7-1}

The first two passes are parts of `FrameAI`. The pre-physics pass calls `DoFriction`, turns the bot's `.arrow` into acceleration with `VelocityForArrow`, and calls [Chapter 8](08-avoiding-hazards.md)'s `AvoidHazards`. At the end of `FrameAI`, the pre-think pass measures the water around the bot, runs `PlayerPreThink_apply` (water damage, swimming, jumping), clears the ground flag and adds back gravity in water.

The engine then runs entity physics, which excludes human clients in QuakeWorld. A living bot has `MOVETYPE_STEP`. Its touch function `thud_touch` and its animation think `player_run_` run inside that move.

Last comes the think of the `postphysics` entity, `FrogbotPostPhysics`. It restores the ground flag and the water level, finds wall contact with `obstruction`, retries a blocked step with the `walkmove` builtin, and calls `PlayerPostThink_apply`.

[§C.12](appendix-c-function-index.md#sec-c-12) lists every function of this chapter with its lines and its callers. The engine functions named here are from id Software's GPL release of the Quake source (id Software, 1999), the `WinQuake` tree for NetQuake and the `QW` tree for QuakeWorld, read for the contract only.

## 7.2 What movement reads and writes {#sec-7-2}

The tables here are for looking things up. A trailing underscore marks a global copy that lasts for one bot's turn, as in earlier chapters. [Table 7.1](#table-7-2) holds the controls and the route.

###### Table 7.1 — Controls and route state {#table-7-2}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.arrow` | float field, key bits | the pressed movement key: `FORWARD`, `BACK`, `LEFT`, `RIGHT` and the four diagonals, or 0 | SetArrows ([§5.8](05-following-a-route.md#sec-5-8)); `NewVelocityForArrow` ([§8.4](08-avoiding-hazards.md#sec-8-4)); the turning block on a fast turn | `VelocityForArrow` |
| `.button2` | float field | the jump button | released every frame in the pre-physics pass; pressed by `AvoidHazards`; cleared by a jump | `PlayerPreThink_apply` |
| `.v_angle` | vector field, degrees | the view; the keys are relative to its yaw | the turning block ([§6.5](06-looking-and-firing.md#sec-6-5)) | `VelocityForArrow`; the water jump |
| `.path_state` | float field, bits | the chosen link's description | `frogbot_marker_touch` ([§5.7](05-following-a-route.md#sec-5-7)); SetArrows can add `DIFFICULT` | `VelocityForArrow`, `AvoidHazards` |
| `.linked_marker` | entity field | the marker the bot walks to | `frogbot_marker_touch` | `VelocityForArrow`, `AvoidHazards` |
| `.arrow_time2` | float field, time | a time before which air turning is suspended | `AvoidEdge`, `RunAlongEdge` ([Chapter 8](08-avoiding-hazards.md)) | `VelocityForArrow` and those of [Table 8.3](08-avoiding-hazards.md#table-8-2b) |
| `.swim_arrow` | float field | a vertical swimming key | never written | `VelocityForArrow` |

*A dead bot's think also presses and releases `.button2` at random, to respawn (`botai.qc` 2217–2221).*

[Table 7.2](#table-7-2b) holds what crosses the engine boundary: velocity, position, contact and water.

###### Table 7.2 — Movement and contact state {#table-7-2b}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.velocity` | vector field, units/s | the velocity | the engine; every stage of the movement code | the engine; every stage |
| `.oldvelocity` | vector field, units/s | the velocity just before the engine move | `PlayerPreThink_apply`; the pre-think pass | `obstruction` |
| `oldvelocity_` | global vector, units/s | the velocity before `VelocityForArrow` | the pre-physics pass; `AvoidEdge` under `lavacheat` | [Chapter 8](08-avoiding-hazards.md)'s checks ([Table 8.1](08-avoiding-hazards.md#table-8-velocities)) |
| `.origin`, `.oldorigin` | vector fields | the position, and its value before the engine move | the engine and `walkmove`; the pre-think pass | the step retry |
| `FL_ONGROUND` | bit of `.flags` | standing on a solid floor | the engine; the pre-think pass; a jump; `thud_touch`; `FrogbotPostPhysics` | the engine; friction, acceleration, jump and hazard code |
| `FL_WASONGROUND` | bit of `.flags` | standing on it before this move | the pre-think pass | `thud_touch`; the step retry |
| `FL_THUD` | bit of `.flags` | a landing hidden from the engine | `thud_touch`; cleared by `FrogbotPostPhysics` | `FrogbotPostPhysics` |
| `FL_ONTRAIN` | bit of `.flags` | standing on a moving train | `train_touch`; cleared by the pre-think pass | the pre-think pass |
| `FL_JUMPRELEASED`, `FL_INWATER` | bits of `.flags` | id's jump debounce and splash state | `PlayerPreThink_apply` | `PlayerPreThink_apply` |
| `FL_WATERJUMP` | bit of `.flags` | id's water jump is under way | `PlayerPreThink_apply`; cleared by the pre-physics pass | both; `AvoidHazards`, `obstruction` |
| `.waterlevel`, `.watertype` | float fields | how deep the bot is (0 to 3) and in what | zeroed by the pre-think pass; restored by `FrogbotPostPhysics` | the movement code |
| `.oldwaterlevel`, `.oldwatertype` | float fields | the bot's own measurement of the same | the pre-think pass | `FrogbotPostPhysics`; the pre-think pass (level) |
| `.obstruction_normal` | vector field | the horizontal direction into a wall the bot ran into | `obstruction`; cleared by a successful step | the step retry; SetArrows; `AvoidHazards` |
| `.velocity_normal` | vector field, units/s | the velocity the wall took away | `obstruction` | the step retry |
| `.jump_flag` | float field, units/s | the last falling speed beyond 300 | the pre-think pass; cleared on landing | `PlayerPostThink_apply` |
| `.teleport_time`, `.movedir` | float field, time; vector field | the end of a water jump; its horizontal velocity | `PlayerPreThink_apply` | the pre-physics pass |

*`teleport_touch` also sets `.teleport_time`, which the NetQuake build reads for the back key ([§7.5](#sec-7-5)).*

[Table 7.3](#table-7-2c) holds the products of a server setting and the frame's length that the rules below share.

###### Table 7.3 — Frame timing and limits {#table-7-2c}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `real_frametime` | global, s | the frame's length ([§1.3](01-one-server-frame.md#sec-1-3)) | `StartFrame` | the movement code |
| `sv_accelerate_frametime` | global | `sv_accelerate` × frame time | `StartFrame` 268 | `VelocityForArrow` |
| `sv_friction_frametime_100` | global, units/s | `sv_friction` × frame time × 100 | `StartFrame` 272 | `DoFriction` |
| `inv_sv_friction_framtime` | global | 1 − `sv_friction` × frame time | `StartFrame` 271 | `DoFriction`; the pre-physics pass in water |
| `sv_maxspeed`, `sv_maxstrafespeed` | globals, units/s | the forward and sideways speed limits | `CheckParameters` (`botimp.qc` 532–551) | `VelocityForArrow` |

## 7.3 The engine moves a falling monster {#sec-7-3}

### The rule for a walking monster {#step-rule}

A Frogbot is not an engine client, so the engine never runs player physics for it ([§1.2](01-one-server-frame.md#sec-1-2)). It is an ordinary entity with `MOVETYPE_STEP`, the movement type of id's walking monsters. The engine's rule for such an entity is short:

```text
if the entity is not on the ground, not flying and not swimming:
    note whether it is falling faster than a tenth of sv_gravity
    add gravity to its velocity
    slide it through the map by its velocity for the frame
    let it touch the triggers it now overlaps
    if the slide put it on the ground and it was falling fast:
        play the monster landing sound
run its think
check whether it has entered or left water
```

An entity that stands on the ground is not moved at all. Monsters walk by calling `walkmove`.

In both id engines (id Software, 1999) the function is `SV_Physics_Step`, the three conditions are the flags `FL_ONGROUND`, `FL_FLY` and `FL_SWIM`, and the sound is `demon/dland2.wav` (QW `sv_phys.c` 790–818; the NetQuake copy in WinQuake `sv_phys.c` 1468–1496 is the same).

The slide is `SV_FlyMove`. It sets `FL_ONGROUND` when it hits a floor whose normal points more than 0.7 upward on a world or brush entity, and calls the touch functions of both entities at every hit (QW `sv_phys.c` 287–306, `SV_Impact` 162–186).

### Taking the ground flag away {#table-7-1a}

The bot needs the opposite: to be moved by its velocity whether it walks or flies. So at the end of `FrameAI`, after `PlayerPreThink_apply`, the pre-think pass takes the ground flag away and keeps its own note of it.

*From `botai.qc`, `FrameAI()` (Field's code), the end of the pre-think pass.*

```c
if (self.takedamage)
{
    PlayerPreThink_apply();

    if (self.flags & FL_ONGROUND)
    {
        if (self.velocity_z < 0)
            self.oldvelocity_z = self.velocity_z = 0;

        if (self.flags & FL_ONTRAIN)
            self.flags = (self.flags | FL_WASONGROUND) - FL_ONTRAIN;
        else
            self.flags = (self.flags | FL_WASONGROUND) - FL_ONGROUND;
    }
    else
    {
        if (self.velocity_z < -300)
            self.jump_flag = self.velocity_z;

        self.flags = self.flags & FL_NOT_WASONGROUND_ONTRAIN;
    }

    if ((self.oldwaterlevel >= 2) || (self.flags & FL_WATERJUMP))
        self.velocity_z = self.velocity_z + (800 * real_frametime);    // 800 = sv_gravity

    self.oldorigin = self.origin;
    self.waterlevel = self.watertype = 0;
}
```

If the bot is on the ground, a downward velocity is cleared and `FL_ONGROUND` is swapped for `FL_WASONGROUND`, the bot's record that it stood on the ground before this move. In the air, `FL_WASONGROUND` and `FL_ONTRAIN` are cleared. Either way, except [on a train](#on-train), the engine finds no `FL_ONGROUND` and takes its falling branch every frame.

On level ground that branch adds gravity, so the slide starts downward, meets the floor at once, sets `FL_ONGROUND` again and removes the downward part of the velocity. The engine re-detects the floor every frame; the bot never stands still in the engine's sense.

### Hiding the landing sound {#hide-thud}

That would make every fast landing play the monster's thud. Field's comment on `thud_touch` says it "Stops thud landing sound". The trick is to hide the flag from the engine at the moment of landing, and to put it back after the engine has looked.

*From `botphys.qc`, `thud_touch()` and the start of `FrogbotPostPhysics()` (both Field's code).*

```c
void() thud_touch =
{
    if (self.flags & FL_WASONGROUND)
        return;
    if (self.flags & FL_ONGROUND)
        self.flags = (self.flags | FL_THUD) - FL_ONGROUND;
};
// [lines omitted]
        if (self.movetype == MOVETYPE_STEP)
        {
            if (self.flags & FL_THUD)
                self.flags = (self.flags | FL_ONGROUND) - FL_THUD;

            self.waterlevel = self.oldwaterlevel;
            self.watertype = self.oldwatertype;
            obstruction();
```

`thud_touch` is the bot's touch function, so the engine calls it inside the slide each time the bot hits something, just after it may have set `FL_ONGROUND`. If the bot was already on the ground before the move it does nothing. Otherwise, if this hit has just put the bot on the ground, it swaps `FL_ONGROUND` for `FL_THUD`.

When the slide ends, the engine's "just hit ground" test finds no `FL_ONGROUND` and plays no sound. After the move, `FrogbotPostPhysics` swaps `FL_THUD` back to `FL_ONGROUND`, so the rest of the bot sees an ordinary landing. The player's own landing sound comes later, from `PlayerPostThink_apply` ([§7.8](#sec-7-8)).

### The three flags through one frame {#flag-trace}

[Table 7.4](#table-7-flags) follows the flags at five moments, for a bot that walks on level ground and for one that comes down from a jump.

###### Table 7.4 — The ground flags of a walking and a landing bot {#table-7-flags}

| Moment | Walking | Landing |
|---|---|---|
| before the pre-think pass swaps the flags | `FL_ONGROUND`, `FL_WASONGROUND` | none |
| before physics: what the engine is given | `FL_WASONGROUND` | none |
| at the collision: the slide has met the floor | `FL_ONGROUND`, `FL_WASONGROUND` | `FL_ONGROUND` |
| after the callback `thud_touch` | `FL_ONGROUND`, `FL_WASONGROUND` | `FL_THUD` |
| after post-physics | `FL_ONGROUND`, `FL_WASONGROUND` | `FL_ONGROUND` |

*Traced from the code: `botai.qc` 2310–2326, `botphys.qc` 333–339 and 354–355, and the engine's `SV_FlyMove`. Each cell lists which of the three flags are set. The walking bot was also on the ground in the frame before, which is why `FL_WASONGROUND` is still set at the start; the landing bot has been in the air for at least one whole frame.*

The two columns differ in the fourth row. A walking bot never needs the swap, because its vertical speed was cleared before the move and the engine's sound needs a falling speed below −80 units per second. The `FL_WASONGROUND` test just leaves it alone.

### Hiding the splash {#hide-splash}

The last line of the pre-think excerpt does the same for water. With `.watertype` zero, the engine's `SV_CheckWaterTransition` takes its "just spawned here" branch, which sets a water type and level of 1 and plays no splash (QW `sv_phys.c` 673–683); the monster splash `misc/h2ohit1.wav` is never heard.

`FrogbotPostPhysics` then overwrites the engine's values with the bot's own measurement, `.oldwaterlevel`. Three `pointcontents` probes took it before the move, at 24 units below the origin, 4 above and 22 above (`botai.qc` 2265–2304). The engine's player test uses 23 below, the middle of the box and the eye height (WinQuake `sv_phys.c` `SV_CheckWater` 808–859), so the copy differs only in its lowest probe, by one unit.

The level therefore describes where the bot was before it moved. That is also what NetQuake's player code reads in `PlayerPreThink`, because the engine measures water before each player's move.

### The exception: on a train {#on-train}

One exception is in the pre-think excerpt. On a frame after a `func_train` has marked the bot `FL_ONTRAIN` (`train_touch`, `plats.qc` 227–237), the pre-think pass removes that mark but leaves `FL_ONGROUND`. The engine then does not move the bot at all, and the train carries it. We do not know whether any of the three supported maps has a `func_train`.

### What is inferred {#handshake-inference}

What remains inference is purpose, not mechanism. The code and the engine source show each step; that Field took the ground flag away *in order to* make the engine move the bot is our reading, though no other reading explains removing the flag every frame and restoring it afterward. We have not run the code.

## 7.4 Friction {#sec-7-4}

Before acceleration comes friction, as in the engine. A bot on the ground loses speed every frame:

```text
if the bot is on the ground:
    above 100 units per second, lose a fixed share of the speed
    at or below 100, lose a fixed amount, and stop if that is all there is
```

*From `botphys.qc`, `DoFriction()` (Field's code).*

```c
void() DoFriction =
{
    if (self.flags & FL_ONGROUND)
    {
        hor_velocity = self.velocity;
        hor_velocity_z = 0;
        hor_speed = vlen(hor_velocity);

        // sv_stopspeed = 100

// [lines omitted]
    #ifdef QUAKEWORLD
        if (hor_speed <= 100)
        {
            if (hor_speed > sv_friction_frametime_100)
                self.velocity = self.velocity - self.velocity * (sv_friction_frametime_100 / hor_speed);
            else
                self.velocity = '0 0 0';
        }
        else
            self.velocity = self.velocity * inv_sv_friction_framtime;
    #endif // QUAKEWORLD
    }
};
```

Above 100 units per second the velocity loses the fraction $\texttt{sv\_friction} \times \Delta t$ of itself. At or below 100 it loses a fixed $\texttt{sv\_friction} \times \Delta t \times 100$ units per second of speed, and stops if that is more than it has.

With `sv_friction` 4 and a frame of 0.03 seconds, a bot running at 320 loses 12% of its speed, 38.4 units per second, each frame.

That is the engine's ground friction with `sv_stopspeed` at its default of 100 (WinQuake `sv_user.c` `SV_UserFriction` 122–160; QW `pmove.c` `PM_Friction` 324–382). The 100 is written as a literal, and Field's comment says so; a server that changes `sv_stopspeed` changes its players and not its bots.

### In water

The pre-physics pass calls `DoFriction` when the bot is less than waist-deep (`.waterlevel` at most 1). Otherwise it scales the whole velocity by $1 - \texttt{sv\_friction} \times \Delta t$ (`botai.qc` 1698–1701), which is NetQuake's water friction (WinQuake `sv_user.c` `SV_WaterMove`).

### At an edge: NetQuake and QuakeWorld {#edge-friction}

Friction near a drop is where the two engines and the two builds differ. The QuakeWorld build of the Frogbot has no such rule.

**NetQuake's players** slow down more when the ground ahead falls away. The engine multiplies friction by the `edgefriction` setting, default 2, if a line traced down from 16 units ahead of the feet finds nothing within 34 units (WinQuake `sv_user.c` 136–147).

**The NetQuake build** approximates this with `DoubleFriction` (`botphys.qc` 252–266). When `checkbottom` fails, it looks at a single point 25 units below the origin and 16 units along `.postvelocity`, and if that point is not solid it doubles the friction. For a bot, `.postvelocity` is written only by `T_Damage`'s NetQuake block (`combat.qc` 162), so the direction it uses is the velocity the bot had when it was last hit.

**QuakeWorld's players** are asked the same question, but the trace uses the player's whole box from a point 24 units below its origin (QW `pmove.c` 348–358, `pmovetst.c` `PM_PlayerMove` 393–398). Standing on a floor, that box starts inside the floor, the trace reports no free space, and the doubling does not happen.

The Frogbot's NetQuake option `qwphysics`, which `defs.qc` describes as "Quakeworld wall and edge slide", switches the doubling off. We infer that Field copied QuakeWorld's behavior rather than its source text; we have not run either engine.

## 7.5 Acceleration from the key {#sec-7-5}

`VelocityForArrow` is the heart of the emulation. It reads `.arrow`, a set of key bits, and adds to `.velocity` what the engine would add for a player holding those keys. It works in two steps: turn the key into a wish direction, then push the velocity that way without passing a limit.

### From a key to a direction {#wish-direction}

*From `botphys.qc`, `VelocityForArrow()` (Field's code), the keys.*

```c
makevectors(self.v_angle);

if (arrow_ & FORWARD)
{
    if (arrow_ == FORWARD)
        dir_forward = v_forward;
    else if (arrow_ == FORWARD_LEFT)
        dir_forward = (v_forward * 0.7525767) - (v_right * 0.6585046);
    else    // (arrow_ == FORWARD_RIGHT)
        dir_forward = (v_forward * 0.7525767) + (v_right * 0.6585046);

    current_maxspeed = sv_maxspeed;
}
// [lines omitted]
if (self.waterlevel <= 1)
{
    dir_forward_z = 0;
    dir_forward = normalize(dir_forward);
}
```

The direction is relative to the bot's view, from `makevectors(self.v_angle)`. Forward and back use the sign of `v_forward`. Out of deep water the direction is made horizontal and normalized, as the engine does with a player's wish direction.

A diagonal mixes forward and right in the fixed ratio 0.6585046/0.7525767 = 0.875, which puts it 41.2 degrees off the view; the same ratio is what `BestArrowForDirection` assumes ([§5.8](05-following-a-route.md#sec-5-8)). A player's diagonal depends on the client's settings: with id's defaults, `cl_forwardspeed` 200 and `cl_sidespeed` 350, the side component is the larger. The ratio 350/400 would come from a player who sets `cl_forwardspeed` to 400 and leaves the side speed at 350. That is an inference, so we record the diagonal as tuned.

Forward keys and diagonals may reach `sv_maxspeed`; a pure side key `sv_maxstrafespeed`, which `CheckParameters` sets to `sv_maxspeed` up to 346.666666 and to 346.666666 above that (`botimp.qc` 534–551). At the default 320 both are 320.

### From a direction to a push {#key-push}

The second step looks only at the speed the bot already has in the wished direction:

```text
step = sv_accelerate × frame time × the key's speed limit
limit = the key's speed limit on the ground, at most 30 in the air
room = limit − the present speed along the wish direction
add the smaller of step and room, along the wish direction (never less than 0)
```

In QuakeC, multiplying two vectors gives their dot product, a scalar. With a unit wish direction, `velocity_forward` below is the signed speed along that direction, not the length of the whole velocity vector.

*From `botphys.qc`, `VelocityForArrow()` (Field's code), the acceleration.*

```c
accel_forward = sv_accelerate_frametime * current_maxspeed;

velocity_forward = self.velocity * dir_forward;

if (!(self.flags & FL_ONGROUND))
    if (self.waterlevel <= 1)
        if (current_maxspeed > 30)
            current_maxspeed = 30;

if ((velocity_forward + accel_forward) > (current_maxspeed))
{
    accel_forward = current_maxspeed - velocity_forward;
    if (accel_forward < 0)
        accel_forward = 0;
}

self.velocity = self.velocity + (accel_forward * dir_forward);
```

This is the engine's acceleration rule. The bot may add at most $\texttt{sv\_accelerate} \times \Delta t \times v_{\max}$ to its velocity along the wish direction, and adds nothing if the existing component already reaches the cap; otherwise it limits the addition to the remaining room below the cap (WinQuake `sv_user.c` `SV_Accelerate` 190–205; QW `pmove.c` `PM_Accelerate` 390–410). On the ground $v_{\max}$ is the key's speed limit.

### In the air {#air-rule}

In the air the limit on the component drops to 30 units per second, while the step is still computed from the full limit, exactly as in the engine's air rule (`SV_AirAccelerate` 207–226, `PM_AirAccelerate` 412–434). So a key cannot push the bot faster along the direction it already moves, but can add up to 30 units per second across it each frame.

For example, an airborne bot moving at 320 units/s straight forward can add 30 units/s sideways if the acceleration budget permits it. Its new speed is about 321.4 units/s, not 30; the existing forward component survives. That one rule, copied as the literal 30, is all the air control a Quake player has.

### Reaching full speed {#full-speed}

On flat ground the numbers settle quickly. With `sv_accelerate` 10, a limit of 320 and a frame of 0.03 seconds, each frame may add 96 units per second. From rest the speed after each frame is 96, 180, 254.4, 319.9 and then 320: friction takes 12% and the key gives back up to 96.

Full speed comes in five frames, 0.15 seconds, and the bot has then covered 12.9 units less than it would have at full speed from the start. For frame times from 0.0125 to 0.05 seconds the shortfall is between 10 and 17 units, 0.03 to 0.05 seconds of running.

[Figure 7.2](#f37) plots the calculated speed at the end of each frame. The first frame reaches 96 from rest; the second loses 12 to friction (the fixed stop-speed rule), then adds 96 to reach 180.

###### Figure 7.2 — Ground acceleration from rest {#f37}

![Calculated speed rises from zero to 96, 180, 254.4, 319.9 and 320 units per second over five 0.03-second frames](/figures/f37_ground_speed.svg)

*Calculated end-of-frame speed from `DoFriction` and `VelocityForArrow` (`botphys.qc` 275–324, 226–242), not a recorded run.*

### In deep water, or with no key {#deep-water}

The omitted lines handle deep water and no key. In water at least waist-deep (`.waterlevel` at least 2) the wish direction keeps the view's pitch, so the bot swims where it looks, and the limit is 0.7 times the key's limit, 224 units per second, the engine's water factor (`SV_WaterMove`, `PM_WaterMove`).

With no key out of deep water nothing is added. With no key in deep water the bot sinks: the direction is straight down and the limit 42, which is the engine's downward drift of 60 for a player who presses nothing, times 0.7.

The branches for `.swim_arrow` (`UP` or down) are dead, because no line of the source writes that field. There is no independently selected vertical swim key; the view pitch can still steer it upward or downward, and the jump button or water jump can raise it ([§7.7](#sec-7-7)).

### In the NetQuake build {#netquake-keys}

In the NetQuake build two lines more follow the engine. Until `.teleport_time` a back key loses its back component (lines 137–145), which is NetQuake's "hack to not let you back into teleporter" (WinQuake `sv_user.c` `SV_AirMove` 326–337), and during a water jump no key acts. The QuakeWorld build does neither; its water jump still sets the horizontal velocity every frame in the pre-physics pass (`botai.qc` 1703–1713).

## 7.6 Turning in the air on a difficult link {#sec-7-6}

One branch of `VelocityForArrow` (lines 85–134) does not emulate a key. On some links the bot steers its flight toward the next marker, whatever key is pressed.

### The circle through the marker {#steering-circle}

Suppose the bot is in the air and the marker lies off to one side. There is exactly one circle that touches the bot's present direction of motion and passes through the marker. If the bot keeps turning at the rate that follows that circle, it arrives. [Figure 7.3](#f45) draws it for one invented position.

###### Figure 7.3 — The steering circle {#f45}

![Seen from above, a bot moves up the page at 320 units per second. A marker lies 160 units ahead and 80 to the left. A dashed arrow r runs from the bot to the marker and a short arrow n points left from the bot. A dashed circle of radius 200, centered 200 units to the left, touches the velocity at the bot and passes through the marker.](/figures/f45_steering_circle.svg)

*Direction diagram, an exact calculation for an invented position. Positions share one scale; the lengths of the arrows v and n have no meaning. Formula from `botphys.qc` 91–105.*

In the figure, $v$ is the horizontal speed, $\mathbf{r}$ the horizontal offset to the marker and $\mathbf{n}$ the unit vector a quarter turn left of the velocity. The turning rate is

$$
\omega = \frac{2v\,(\mathbf{r}\cdot\mathbf{n})}{\mathbf{r}\cdot\mathbf{r}}
$$

radians per second. The part of $\mathbf{r}$ along $\mathbf{n}$ says how far to the side the marker lies: straight ahead it is 0 and the bot does not turn, and to the right it is negative and the turn goes right. Line 105 converts the rate to degrees with $57.29578 = 180/\pi$, as its comment says.

### From the circle to a push {#steering-push}

The rate becomes a change of velocity in the same way as a key does:

```text
if the link is DIFFICULT, the bot is out of water and no edge holds the key:
    find the turning rate of the circle
    if the bot is in the air:
        rotate the velocity by rate × frame time
        wanted change = rotated velocity − present velocity
        push along the wanted change, within the air rule
        ignore .arrow and stop here
```

The push is limited first by the ground step $\texttt{sv\_accelerate} \times \Delta t \times \texttt{sv\_maxspeed}$ and then by the air rule's 30.

In the figure's case the rate is 91.7 degrees per second, 2.75 degrees in a frame of 0.03 seconds. That asks for a change of 15.4 units per second. Both limits allow it, so the bot makes the whole turn.

### What the bot can do that a player cannot {#beyond-keys}

The turn obeys the engine's air rule, but its wish direction is any horizontal direction, not one of eight keys relative to the view. A player would have to turn the view to press that direction; the bot does not.

For a small turn the requested velocity change is nearly perpendicular to the motion. The 30-unit component cap then gives a rough angular scale of $30/v$ radians (5.4 degrees at 320 units per second), not a strict bound on the change of velocity or angle. The acceleration budget also shrinks with frame time, so the effect of changing frame time depends on which cap binds.

### When it runs {#steering-gate}

The geometry of the circle is general logic; whether it runs is mostly map data. The branch needs the link's `DIFFICULT` bit ([§5.9](05-following-a-route.md#sec-5-9)), set on 15, 10 and 4 links of dm4, dm6 and ztndm3, which SetArrows also sets on a link after an edge has held the key ([§5.8](05-following-a-route.md#sec-5-8)). `.arrow_time2`, set while [Chapter 8](08-avoiding-hazards.md)'s edge avoidance holds a key, suspends it until that time has passed.

## 7.7 Jumping, swimming and burning: `PlayerPreThink_apply` {#sec-7-7}

`PlayerPreThink_apply` is Field's copy of id's `PlayerPreThink`. Its water, water-jump and jump blocks are the text of id's NetQuake functions `WaterMove`, `CheckWaterJump` and `PlayerJump`, written inline and made to work on a bot; comments keep the three names. It keeps 15% of id's tokens.

### The jump {#jump-button}

The jump block reads `.button2`:

```text
if jump is down and no water jump is under way:
    in deep water:                           swim up
    on the ground, if jump was let go since: jump, and leave the ground
if jump is up:
    note that it was let go
```

On the ground with `FL_JUMPRELEASED`, it clears that flag and `FL_ONGROUND` ("don't stairwalk", id's comment), plays the jump sound and adds `JUMPSPEED`, 270 units per second (955–1017). In deep water it sets the vertical speed to 100, 80 in slime and 50 in lava, which is NetQuake's swim stroke.

Because the pre-physics pass releases `.button2` at the start of every frame, the button stays down only on frames on which `AvoidHazards` presses it, and id's debounce lets a held button jump only once.

### Water, slime and lava {#water-block}

The water block (`client.qc` 821–953) has five jobs.

- *Air.* It plays the gasps, refreshes the air supply, and drowns a bot whose head has been under for 12 seconds.
- *Lava.* It burns the bot for 10 × `.waterlevel` every 0.2 seconds, every second with the biosuit.
- *Slime.* It burns the bot for 4 × `.waterlevel` every second without the suit.
- *Sound.* It plays the splash on entering.
- *Drag.* It takes $0.8 \times \texttt{waterlevel} \times \Delta t$ of the velocity.

A waist-deep bot that faces a ledge with open space at eye height gets id's *water jump*: `FL_WATERJUMP`, 225 units per second upward, a horizontal velocity of 50 toward the wall, and a 2-second "safety net" (839–866).

### Giving gravity back in water {#water-gravity}

The gravity correction in the pre-think excerpt of [§7.3](#sec-7-3) completes the copy. The engine adds gravity to every falling `MOVETYPE_STEP` entity, but NetQuake gives a player none while waist-deep or in a water jump (WinQuake `sv_phys.c` `SV_Physics_Client` 1089–1090). So in exactly those cases the code adds back `800 * real_frametime`, the comment `800 = sv_gravity` naming the value.

It cancels the engine's gravity only if the server's gravity is 800 and the engine's frame time equals `real_frametime`. The first is enforced: `CheckParameters` sets `sv_gravity` back to 800 every second (`botimp.qc` 556–557), so the Frogbot does not support another gravity at all.

The second holds in NetQuake, where `real_frametime` is the engine's `frametime`. In QuakeWorld it holds except when the engine clamps a long frame to `sv_maxtic`, 0.1 seconds (QW `sv_phys.c` 900–905), or has set its frame time to 0.05 seconds for the rest of the frame after a think spawned a missile (`SV_RunNewmis`, 874–885).

### NetQuake's water in a QuakeWorld game {#water-models}

These rules are NetQuake's in both builds. In the QuakeWorld build five statements of `PlayerPreThink_apply` run only for bots (the `#ifdef QUAKEWORLD` tests on `FL_PLAYER`), because id's QuakeWorld QuakeC leaves them to the engine's player code. That code, which a human on the same server gets, uses another water model (QW `pmove.c` `PM_Friction` 324–382, `CheckWaterJump` 691–723).

[Table 7.5](#table-7-water) sets the two side by side.

###### Table 7.5 — Water rules of a bot and of a QuakeWorld player {#table-7-water}

| Rule | A bot, in either build | A QuakeWorld player |
|---|---|---|
| slowing in water | two scalings in turn: by (1 − `sv_friction` × frame time) and (1 − 0.8 × `waterlevel` × frame time) | a drag of `sv_waterfriction` × `waterlevel` |
| at waist depth, one 0.03-second frame | about 16.2% of the speed | 24% of the speed |
| water jump | 225 units per second, without gravity | 310 units per second, with gravity |

*The percentages assume that both friction settings are 4.*

In a QuakeWorld game a Frogbot in water moves as a NetQuake player would. Whether the QuakeWorld server Field used in 1998 already behaved like the 1999 source we read, we cannot say.

## 7.8 After the move: walls, steps and the post-think {#sec-7-8}

After the slide the bot's code asks what a player's engine code would have asked during it: did something stop me, and was it only a step?

```text
if the horizontal velocity changed in a way gravity does not explain:
    treat it as a wall; note its direction and the velocity it took
    if the bot was on the ground, or is not deep in water:
        try to move the lost distance again, 18 units higher, then set down
        if that works: the bot is on the step and gets its speed back
        otherwise:     leave everything as the wall left it
then run the rest of the player's frame
```

### Noticing a wall: `obstruction` {#table-7-1b}

`obstruction` compares the velocity with `.oldvelocity`, the velocity just before the move (`client.qc` 1058). The code treats a change as an obstruction if two things hold: the horizontal velocity changed by 0.1 units per second or more, and the vertical velocity changed only as gravity explains (not at all on the ground or in water, by $-800 \Delta t$ in the air). This is a velocity heuristic, not a collision-normal measurement.

The horizontal velocity lost to the wall becomes `.velocity_normal`, and its direction, which points into the wall, `.obstruction_normal` (`botphys.qc` 11–52). [Chapter 5](05-following-a-route.md)'s SetArrows reads that normal to side-step ([§5.8](05-following-a-route.md#sec-5-8)).

If horizontal motion stops entirely, the code instead subtracts the projection of the old velocity onto the previous `.obstruction_normal` before normalizing the remainder (`botphys.qc` 53–65).

### Climbing a step {#table-7-1c}

A player in NetQuake who runs into a step up to 18 units high climbs it, because the engine retries the blocked move from 18 units higher and then drops the player back down (WinQuake `sv_phys.c` `SV_WalkMove` 958–1049); QuakeWorld's player code does the same on the ground and in water. The engine does not do that for a `MOVETYPE_STEP` slide. The Frogbot does it with the monster's own step.

*From `botphys.qc`, `FrogbotPostPhysics()` (Field's code), the step retry.*

```c
if (self.obstruction_normal != '0 0 0')
{
    if ((self.flags & FL_WASONGROUND) || (self.waterlevel <= 1))
    {
        new_velocity = self.velocity + self.velocity_normal;
        yaw = vectoyaw(self.obstruction_normal);
        dist = ((new_velocity * real_frametime) - (self.origin - self.oldorigin)) * self.obstruction_normal;
        oldflags = self.flags;
        self.flags = self.flags | FL_ONGROUND_PARTIALGROUND;
        if (walkmove(yaw, dist))
        {
            self.velocity = new_velocity;
            self.velocity_z = 0;
            self.obstruction_normal = '0 0 0';
        }
        else
            self.flags = oldflags;
    }
}

PlayerPostThink_apply();
```

`new_velocity` is the velocity before the wall took its share, and `dist` is how much farther into the wall the bot would have gone this frame than it did.

With `FL_ONGROUND` and `FL_PARTIALGROUND` set, the `walkmove` builtin moves the bot `dist` units toward the wall from 18 units up, drops it back onto the floor within 36 units, and accepts a spot where the floor is only partly under the bot or missing (QW `pr_cmds.c` `PF_walkmove` 970–1004, `sv_move.c` `SV_movestep` 110–218; the 18 is the engine's `STEPSIZE`).

If it succeeds the bot is on the step, gets back its lost velocity with no vertical part, and the wall is forgotten; if not, the flags are put back. A staircase is climbed one riser at a time this way.

[Figure 7.4](#f38) separates the eligibility test from the success test. The first is a QuakeC decision; the second is the engine's answer to a requested move. A failed retry does not restore the lost velocity.

###### Figure 7.4 — When a blocked move is retried {#f38}

![Step retry eligibility requires a nonzero obstruction normal and prior ground contact or water level at most one; walkmove success restores velocity and clears the normal, failure restores flags; all paths continue to post-think](/figures/f38_step_retry.svg)

*Conditional flow in `FrogbotPostPhysics`, `botphys.qc` 365–385, after `obstruction` has run.*

### Steps in the air: not the engine's rule {#air-step}

The test on line 367 is not the engine's. The step is tried if the bot stood on the ground before the move or is less than waist-deep.

So a bot in the air out of water, after a jump or a fall, may be lifted onto a lip within 18 units of its feet if the retry succeeds and loses its vertical speed, which NetQuake forbids ("don't stair up while jumping", `SV_WalkMove` 981–982) and QuakeWorld does not do in the air. A bot in the air in deep water is not, which both engines allow. We have not measured how often either case arises on the three maps.

### The rest of the player's frame {#post-think}

`PlayerPostThink_apply` comes last. It replaces id's `PlayerPostThink` and keeps 17% of id's tokens. Besides the weapon and impulse block ([§6.7](06-looking-and-firing.md#sec-6-7)) and the turning block ([§6.5](06-looking-and-firing.md#sec-6-5)), it plays the landing sound when `.jump_flag` is set and the bot is on the ground, with id's 5 points of falling damage below −650 units per second (`client.qc` 1152–1176), and runs out powerups as id's `CheckPowerups` does (1179–1308).

The pre-think pass records `.jump_flag` only while falling faster than 300 units per second and, unlike id's `PlayerPreThink`, never resets it in the air (`botai.qc` 2322–2323), so a fall that is slowed in mid-air still lands as a hard one.

Animation is id's contract. The bot's think is `player_run_`, which the engine runs inside the move every 0.1 seconds: it advances `.walkframe` and shows the standing frames when the horizontal velocity is zero and the running frames otherwise. Field's `player_run` restarts that cycle at the end of each attack and pain animation.

## 7.9 Engine rules copied into QuakeC {#sec-7-9}

What happens to the bots when a server changes its physics? [Table 7.6](#table-7-3) answers for each setting.

###### Table 7.6 — Server settings and their QuakeC copies {#table-7-3}

| Rule | Engine | QuakeC copy | If the server changes it |
|---|---|---|---|
| ground and air acceleration | `sv_accelerate` (10) | `sv_accelerate` × `real_frametime` (`world.qc` 268), read in `CheckParameters` (`botimp.qc` 436–444) | followed, but the copy is never below 10 (lines 440–441), so below 10 bots accelerate faster than players |
| speed limit | `sv_maxspeed` (320) | `sv_maxspeed` (`botimp.qc` 532–551) | followed, but `CheckParameters` forces the cvar into 320–400 for everyone |
| side speed | wish speed clamped to `sv_maxspeed`; 350 from `cl_sidespeed` | `sv_maxstrafespeed`: up to 346.666666 | tuned; differs from a player above 346.67 |
| ground friction | `sv_friction` (4) | `sv_friction` × `real_frametime` (`world.qc` 270–271) | followed; `CheckParameters` caps the cvar at `sv_accelerate` (QuakeWorld) and at 10 |
| stop speed | `sv_stopspeed` (100) | literal 100 (`world.qc` 272, `botphys.qc` 283) | **not followed** |
| gravity | `sv_gravity` (800) | literal 800 (`botai.qc` 2329, `botphys.qc` 29) | **forbidden**: reset to 800 every second |
| edge friction | NetQuake `edgefriction` (2); QuakeWorld ×2 on a test that does not fire on a floor | literal 2 via `sv_friction_frametime_200` (NetQuake only); none in QuakeWorld | **not followed** in NetQuake; not a setting in QuakeWorld |

Other rules are fixed in the engine, or differ between the two engines. [Table 7.7](#table-7-3b) lists them.

###### Table 7.7 — Fixed movement rules and water friction {#table-7-3b}

| Rule | Engine | QuakeC copy | If the server changes it |
|---|---|---|---|
| air limit | 30, hard-coded | literal 30 (`botphys.qc` 123–125, 232–233) | not a setting |
| water speed, drift | 0.7, 60, hard-coded | literals 0.7 and 42 = 0.7 × 60 (`botphys.qc` 167, 222) | not a setting |
| water friction | NetQuake `sv_friction`; QuakeWorld `sv_waterfriction` × `waterlevel` | `sv_friction` (`botai.qc` 1701) plus id's 0.8 × `waterlevel` | NetQuake's rule in both builds |
| jump, swim stroke, water jump | 270; 100, 80, 50; 225 (NetQuake QuakeC), 310 (QuakeWorld engine) | id's NetQuake literals (`client.qc` 862, 969–973; `JUMPSPEED`, `defs.qc` 1457) | not settings |
| step height | `STEPSIZE` 18 | the engine's own, through `walkmove` | not a setting |

*Engine values are those of id's released source (WinQuake `sv_user.c`, `sv_phys.c`, `sv_move.c`; QW `sv_phys.c`, `pmove.c`). Bold marks a copy that a server can make wrong.*

## 7.10 The dm6 duel: one link at running speed {#sec-7-10}

In the order of the game, this section steps back. [Chapter 6](06-looking-and-firing.md#sec-6-10) ended with the bot firing its rocket on the way from m57 to m122. Here we return to the start of that link, and to the jump before it, to see how the bot's body moved while all that was decided. Nothing below happens after the shot.

[Chapter 2](02-the-waypoint-graph.md) gives the link from m57 to m122 a travel time of 0.5190 seconds, its length of 166.09 units divided by 320 ([Table 2.7](02-the-waypoint-graph.md#table-2-7)). That figure assumes the bot runs the whole link at full speed.

Suppose the bot arrives at m57 at full speed. Then the assumption holds on the flat: on every frame friction takes 12% of 320 and the forward key gives it back, so the bot runs at exactly 320 units per second and crosses the link in the time [Chapter 2](02-the-waypoint-graph.md) computed. If instead it starts the link from rest, it reaches 320 after five frames of 0.03 seconds and arrives about 0.04 seconds late. The link rises 57 units, and how the floor rises is not known without the map; on stairs each riser of at most 18 units is a wall that `obstruction` detects and the step retry climbs, keeping the horizontal speed.

The arrival at m57 is the jump of [Chapter 8](08-avoiding-hazards.md). On the link from m121, whose description includes `DIFFICULT` and `JUMP_LEDGE`, `AvoidHazards` presses `.button2` on the frame when the jump's apex would reach m57; the same frame's `PlayerPreThink_apply` adds 270 units per second and clears `FL_ONGROUND`, the pre-think pass records the bot as airborne, and the engine moves it. In the air the `DIFFICULT` branch of `VelocityForArrow`, if enabled, requests a turn toward m57 subject to the acceleration budget and the 30-unit component cap, instead of applying the movement key. On the landing frame `thud_touch` hides the landing from the engine and `FrogbotPostPhysics` restores it, so on the next think `WAIT_GROUND` lets the touch of m57 count ([§5.7](05-following-a-route.md#sec-5-7)).

## 7.11 What movement depends on {#sec-7-11}

What would you have to change to change this behavior? [Table 7.8](#table-7-4) gives the numbers that were tuned by hand. The three tables after it sort every decisive input by where it comes from: [Table 7.9](#table-7-5) for speed and direction, [Table 7.10](#table-7-5b) for jumping and water, and [Table 7.11](#table-7-5c) for the move itself and what follows it.

###### Table 7.8 — Tuned constants of the movement {#table-7-4}

| Where | Constant | Value | Unit |
|---|---|---|---|
| `VelocityForArrow` 180–193 | diagonal mix | 0.7525767, 0.6585046 (ratio 0.875) | |
| `CheckParameters` (`botimp.qc` 541) | side speed limit above 346.67 | 346.666666 | units/s |
| `CheckParameters` (`botimp.qc` 440–441) | floor of the bot's acceleration | 10 | 1/s |
| `obstruction` 11, 13, 21, 29 | velocity tolerances | 0.1 | units/s |
| `FrogbotPostPhysics` 367 | step retry when on the ground before the move or less than waist-deep | `.waterlevel` ≤ 1 | |
| `FrameAI` 2274 | stuck allowance | `numberofclients` | s, summed over stuck bots |

*For the diagonal we infer a player with forward speed 400 and side speed 350. The acceleration floor equals the engine default. The step condition differs from both engines.*

###### Table 7.9 — Decisive inputs of friction and acceleration {#table-7-5}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `VelocityForArrow` 86 | `DIFFICULT` selects air turning | map data | 15, 10, 4 links | the link's description |
| `VelocityForArrow` 96 | the linked marker's point | map data | marker coordinates | the waypoint file |
| `VelocityForArrow` 184, 195, 116 | `sv_maxspeed` | derived constant | 320 units/s | engine limit (counted in [Chapter 2](02-the-waypoint-graph.md)) |
| `VelocityForArrow` 123–125, 232–233 | air limit | derived constant | 30 units/s | `SV_AirAccelerate`, `PM_AirAccelerate` |
| `VelocityForArrow` 222, 167 | water factor; drift | derived constant | 0.7; 42 = 0.7 × 60 units/s | `SV_WaterMove`, `PM_WaterMove` |
| `VelocityForArrow` 105 | radians to degrees | derived constant | 57.29578 | comment `180 / PI` |
| `FrameAI` 1701 | water friction | derived constant | `sv_friction` per s | `SV_WaterMove` |
| first 3 rows of [Table 7.8](#table-7-4) | diagonal, side speed, acceleration floor | tuned constant | | |
| `DoFriction` 277–321 | friction only on the ground; proportional above 100, fixed below | general logic | | the engine's rule (products counted in [Chapter 1](01-one-server-frame.md)) |
| `VelocityForArrow` 147–224 | key to wish direction relative to the view | general logic | | |
| `VelocityForArrow` 226–242 | acceleration capped along the wish direction | general logic | | the engine's rule |
| `VelocityForArrow` 89–131 | the circle through the marker | general logic | | |
| `FrameAI` 1692–1695, 1716–1766 | `game_qwphysics` (NetQuake only) | server option | off | |

*2 rows of map data, 3 tuned constants, 4 derived constants and 4 of general logic; the server option is counted separately.*

###### Table 7.10 — Decisive inputs of jumping, water and landing {#table-7-5b}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `PlayerPreThink_apply` 941 | water drag | derived constant | 0.8 × `waterlevel` per s | id's NetQuake `WaterMove` |
| `PlayerPreThink_apply` 1010; 968–973 | jump; swim stroke | derived constant | 270; 100, 80, 50 units/s | id's `PlayerJump`; QuakeWorld engine 270 |
| `PlayerPreThink_apply` 846–864 | water jump | derived constant | 225 units/s, 50 units/s, 2 s; traces 8 and 32 up, 24 ahead | id's NetQuake `CheckWaterJump` |
| `PlayerPreThink_apply` 887–919; 821–885 | lava, slime and drowning damage | derived constant | 10, 4 × `waterlevel`; 0.2, 1 s; 2 to 15; 12 s of air | id's `WaterMove` |
| pre-think pass 2322; `PlayerPostThink_apply` 1160–1166 | hard landing | derived constant | −300, −650 units/s; 5 damage | id's `PlayerPreThink`, `PlayerPostThink` |
| pre-think pass 2265–2304 | water probes | derived constant | 24 below, 4 and 22 above the origin | the hull's bottom, middle and eye height; the engine's lowest probe is 23 below |
| `PlayerPreThink_apply` 955–1017 | jump on `.button2` with debounce | general logic | | id's rule |

*6 derived constants and 1 row of general logic.*

###### Table 7.11 — Decisive inputs of the engine move and of walls {#table-7-5c}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| pre-think pass 2315–2316 | `FL_ONTRAIN` keeps the engine from moving the bot | map data | maps with a `func_train`, unknown | `train_touch` |
| `obstruction` 29 | gravity in the air test | derived constant | 800 units/s² | comment `800 = sv_gravity` (the water correction is counted in [Chapter 1](01-one-server-frame.md)) |
| last 3 rows of [Table 7.8](#table-7-4) | tolerance, step condition, stuck allowance | tuned constant | | |
| pre-think pass 2310–2319, `thud_touch`, `FrogbotPostPhysics` 354–355 | the ground-flag handshake | general logic | | |
| pre-think pass 2332, `FrogbotPostPhysics` 357–358 | water state hidden from the engine and restored | general logic | | |
| `obstruction`; `FrogbotPostPhysics` 365–383 | wall contact and the step retry | general logic | | |
| pre-think pass 2271–2281 | stuck in a solid: push up, then suicide by impulse 11 | general logic | | |

*1 row of map data, 3 tuned constants, 1 derived constant and 4 of general logic. At default settings the three tables together have 3 rows of map data, 6 tuned constants, 11 derived constants, no skill settings and 9 of general logic; 1 row is a server option, counted separately. Rows already counted elsewhere are marked and not counted again: the speed limit ([Chapter 2](02-the-waypoint-graph.md)), the acceleration and friction products, the stop speed and the water gravity correction ([Chapter 1](01-one-server-frame.md)).*

No skill field is read on this path. For identical movement inputs and state, the friction and acceleration formulas do not depend on skill; skill changes where it goes and how it turns its view, not how its feet obey a key.

The waypoint file enters through one bit and the marker positions. Everything else is a copy of the engine's or id's rules, with a few tuned choices where the copy had to fill a gap.

## What this means in practice {#practical-meaning}

Because the bot moves mostly through a direction key and a jump button, it can fail as a player does. It can overshoot a turn, lose speed against a wall or run off an edge it was heading for. The exceptions are the places where its code goes beyond the keys. On connections marked as difficult, for example, it can steer through the air without turning its view.

The price is that the rules exist twice. Some server settings reach both copies. Others, such as the stopping-speed setting, change how people move and leave the bots as they were. After any change to the movement settings, run a person and a bot across the same flat floor and compare how they start and stop.

If your engine can run a bot as a real player, use that and leave this code out, as KTX did. The bot's decisions can still drive it, because they end in a key, a button and a view. Climbing steps then comes from the server's own player code. What you lose is the freedom to break the rules, such as that steering in the air. If the engine cannot move the bot as a player, a copy like this one is the price of player-like movement.

If you write QuakeC and want to change how a Frogbot moves, the places are few. The ground and air rule is `VelocityForArrow`'s last seventeen lines and `DoFriction`. The jump and water rules are id's code inside `PlayerPreThink_apply`. Walls and steps are `obstruction` and the step retry in `FrogbotPostPhysics`. The handshake that makes the engine move the bot is the pre-think pass with `thud_touch`.

A mod that changes the engine's physics must change these copies too. `sv_stopspeed` and NetQuake's edge friction are literals, gravity is reset to 800 for everyone, and the acceleration copy has a floor of 10. The speed limits cap what a key can add along its own direction, not the bot's total speed.

## 7.12 Other implementation details {#sec-7-12}

None of this is needed to follow a bot across a map.

### A bot stuck in a solid {#stuck}

The pre-think pass tests every bot for solid ground at its feet, and this test (`botai.qc` 2265–2281) is outside the `.takedamage` guard. It assigns `JUMPSPEED` to vertical velocity until the shared allowance runs out, then sets impulse 11, suicide.

A head that has been blown off can trip it. A gibbed bot has its origin lowered by 24 and its box floor at its origin (`player.qc` 573–575), so a probe 24 below it can find solid even when the head is resting normally.

A dead bouncing head does not run the post-think apply block; respawn does not clear the impulse (`client.qc` 562–670). If still pending when the weapon/impulse gates permit it, `ClientKill` can kill the newly respawned bot (1120–1136; [Chapter 1](01-one-server-frame.md)). This is a source-derived failure case, not an observed game.

### Shadows: showing a bot in NetQuake {#shadows}

In the NetQuake build each bot is paired with one of the engine's client slots, its *shadow*, and it is the shadow that carries the visible player model. A bot's `.aiment` points to the client-slot entity selected by its colormap (`botimp.qc` 817); a human's points the other way, to the pool entity at the human's scoreboard position (`client.qc` 1582).

At spawn the bot is hidden and its shadow gets the player model, while the human gets the model and the shadow is hidden (`client.qc` 601–626). Gibbing reverses those model assignments (`player.qc` 546–575).

`FrogbotPostPhysics` copies origin, angles and frame to a shadow whose model index is nonzero (388–396), and updates body-queue shadow origins when their model index exceeds 1 (409–417).

### Proxies and cameras {#proxy-cameras}

In the QuakeWorld build, when the server reports a proxy, `FrogbotPostPhysics` broadcasts a player-information message for each bot with `SetPlayerInfo` (`lists.qc` 373–411). In the NetQuake build the same function runs the KasCam cameras (third-party code).

### The NetQuake options `qwphysics` and `qwaim` {#netquake-options}

The option `game_qwphysics` switches off the bots' edge friction ([§7.4](#sec-7-4)) and corrects human edge friction when `DoubleFriction` succeeds: it subtracts the predicted double-friction velocity from the current velocity and adds the remainder to the predicted ordinary-friction velocity (`botai.qc` 1743–1766).

The NetQuake human post-think also calls `obstruction` under the `FL_FROGBOT_QWPHYSICS` bit mask (`client.qc` 1443–1444); its `FL_PLAYER` branch projects the old velocity onto the surviving horizontal direction (`botphys.qc` 41–48). `game_qwaim` shifts the view ([§6.12](06-looking-and-firing.md#sec-6-12)).

### Outside this book

The CTF rune regeneration and the grappling hook in `PlayerPreThink_apply` (1019–1056) are not covered.

### The oldest part of the bot {#oldest}

The movement code is the oldest part of the bot. Field released it alone in January 1998 as Frogbot Physics, whose readme describes a bot "controlled by arrow keys and jump and fire buttons just like a player uses" ([Appendix A](appendix-a-release-history.md#sec-a-3)); that release already had a `botphys.qc`. We have not compared its text with this one.

## 7.13 What changed in Frogbot 0.13 {#sec-7-13}

In 0.13, Field's later test version, `VelocityForArrow` is 90% similar to this one by the project's comparison of the two sources.

**Air turning** is no longer tied to `DIFFICULT`: it runs out of water whenever the horizontal speed exceeds 100 or the link has the new `AIR_ACCELERATION` bit, with the factor written once as 114.59156 = 360/π. A turn faster than 270 degrees per second is capped at 270 under `AIR_ACCELERATION` and dropped otherwise, and the rotation uses `frametime` rather than `real_frametime` (0.13 `botphys.qc`).

**Smaller steps.** In the QuakeWorld build a global `double_botphysics`, set to 1 in the stored source, gives each bot a second entity and a second post-physics think and halves the frame time used for its movement (0.13 `defs.qc` 2388, `lists.qc` 280–318, `world.qc` 332–335); we have not traced what each half-step computes. We infer that both changes answer the frame-time dependence of [§7.6](#sec-7-6), but Field's readme does not say so.

**Today's bots.** The Frogbots in today's QuakeWorld packages are not driven by this code. KTX, the maintained server mod that carries them, is written in C, makes its bots engine clients, and moves them by the server's own player physics through the command a client would send; nothing in it corresponds to `VelocityForArrow`, `DoFriction` or the ground-flag handshake ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)). This chapter's code is exactly what they dropped.
