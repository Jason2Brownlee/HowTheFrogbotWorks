---
title: "Chapter 8: Avoiding ledges, gaps and lava"
weight: 80
---

*How does the bot avoid falling, and when does it decide to jump?*

It decides in two different ways. A jump up onto a ledge is written into the map: a link whose description carries `JUMP_LEDGE` makes the bot press jump on the first frame on which a standing jump would lift it to the next waypoint's height, and without that bit there is no dedicated ledge-jump test. A jump across a gap or over lava is worked out every frame by general logic. The bot drops a player-sized box onto the floor 16 and 32 units ahead of it; if the floor there lies below its fall threshold, or is lava, it simulates its own flight in 32-unit steps, first running off and then jumping, and presses jump only if the simulated arc comes over ground as safe as the ground it stands on. If neither works, it reverses its key or turns along the edge, and holds a changed key for 0.15 seconds. All of this runs just before the engine moves the bot, so it has the last word on the key and the jump button each frame. No skill setting is read directly. Some thresholds are tuned, others derived from physics; the normal clear-floor path uses two box drops, and an edge can require many more.

## 8.1 Where the hazard check runs {#sec-8-1}

`AvoidHazards` is the last step of the pre-physics pass of `FrameAI` ([§1.4](01-one-server-frame.md#sec-1-4)). For each living Frogbot the pass releases `.button2`, applies friction, keeps the result in the global `oldvelocity_`, lets `VelocityForArrow` turn the current `.arrow` into a new `.velocity` ([§7.5](07-moving-like-a-player.md#sec-7-5)), and then calls `AvoidHazards` (`botai.qc` 1734–1739). What `AvoidHazards` leaves in `.velocity`, `.arrow`, `.button2`, `.arrow_time` and `.arrow_time2` is what the rest of the frame uses. The think pass does not recompute the velocity, and while `.arrow_time` lies in the future it leaves the key alone ([§5.8](05-following-a-route.md#sec-5-8)); the pre-think pass hands `.button2` to the jump in `PlayerPreThink_apply` ([§7.7](07-moving-like-a-player.md#sec-7-7)); and the engine moves the bot by `.velocity` ([§7.3](07-moving-like-a-player.md#sec-7-3)).

Around the whole pass `FrameAI` takes the players out of the world. Before the loop, the block Field's comment calls `Remove_Obstacles for AvoidHazards` saves every client's `.solid` in `.oldsolid` and makes it `SOLID_NOT` (lines 1673–1680); after the loop `Restore_Obstacles` puts it back (1780–1787). The box drops and traces of this chapter therefore meet the map, doors and other solid entities but no player: a bot neither stands on another player in its predictions nor takes one for a wall. The engine's `findradius` skips non-solid entities (QW `pr_cmds.c` `PF_findradius` 781–782), so `CanJumpOver` makes the clients solid again for each landing-clearance `findradius` call and then removes them again ([§8.6](#sec-8-6)).

[Figure 8.1](#f39) follows the grounded branch. Rounded teal boxes are Field's code, diamonds are decisions and square orange boxes are state changes (see the [Introduction legend](00-introduction.md#reading-the-code)).

###### Figure 8.1 — Hazard decisions on the ground {#f39}

![Ledge jump, wall handling, water and speed checks, near and far floor probes, then crossing prediction or edge avoidance](/figures/f39_hazard_flow.svg)

*Conceptual flow from `botthink.qc` 36–180. The near probe may be retried after a wall collision; a fall no worse than the current spot returns without action. In air, probes run 32 then 16 units ahead, and the current arc is tested without adding a jump.*

## 8.2 What the check reads and writes {#sec-8-2}

[Table 8.1](#table-8-1) lists the relevant functions and their callers.

###### Table 8.1 — Frame and velocity setup {#table-8-1}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `FrameAI`, the `Remove_Obstacles` and `Restore_Obstacles` blocks | `botai.qc` 1673–1680, 1780–1787 | `StartFrame` | Field's code | [§8.1](#sec-8-1) |
| `AvoidHazards` | `botthink.qc` 36–207 | pre-physics pass, `botai.qc` 1738 | Field's code | [§8.1](#sec-8-1) |
| `NewVelocityForArrow` | `botthink.qc` 19–28 | `AvoidHazards` 91; `AvoidEdge` 227; `RunAlongEdge` 273 | Field's code | [§8.4](#sec-8-4) |
| `BestArrowForDirection` ([§5.8](05-following-a-route.md#sec-5-8)) | `botutil.qc` 8–74 | `AvoidHazards` 90; `AvoidEdge` 226; `RunAlongEdge` 272 | Field's code | [§8.4](#sec-8-4) |
| `VelocityForArrow` ([§7.5](07-moving-like-a-player.md#sec-7-5)) | `botphys.qc` 76–243 | `NewVelocityForArrow` 26 | Field's code | [§8.4](#sec-8-4) |

*All listed QuakeC functions or blocks are Field’s code; both builds compile the same function text. Builtins belong to the engine.*


[Table 8.2](#table-8-2) lists the state the hazard check uses. Most of it is global scratch that lives only for one bot's turn in the pass. In QuakeC, `self` is the entity currently being processed; a field such as `self.velocity` belongs to that entity, whereas `new_velocity` is a shared temporary. The prediction may alter that temporary without altering the actual movement.

###### Table 8.2 — Fields and globals of this chapter {#table-8-2}

| Name | Kind | Meaning | Written by | Read here |
|---|---|---|---|---|
| `.velocity` | field | the velocity the engine will move the bot by | `VelocityForArrow`; `NewVelocityForArrow` 25 | `AvoidHazards` 38 |
| `oldvelocity_` | global | the velocity after friction, before this frame's key | `FrameAI` 1736; `AvoidEdge` 223 (lava cheat) | `AvoidHazards` 70, 76; `NewVelocityForArrow` 25; `AvoidEdge` 217 |
| `new_velocity` | global | the velocity the prediction assumes | `AvoidHazards` 38, 95, 120, 134, 157; `RunAlongEdge` 245 | the probes and `CanJumpOver` |
| `.path_state` | field | the description of the link being followed | `frogbot_marker_touch` ([§5.7](05-following-a-route.md#sec-5-7)) | `AvoidHazards` 40 |
| `.linked_marker` | field | the marker the bot is heading for | [Chapter 5](05-following-a-route.md) | `AvoidHazards` 45, 110–115 |
| `.flags` | field | `FL_ONGROUND`, `FL_WATERJUMP` | [Chapter 7](07-moving-like-a-player.md) | `AvoidHazards` 43, 67, 117; `CanJumpOver` 404 |
| `.waterlevel` | field | water depth, 0 to 3 | pre-think pass ([§7.3](07-moving-like-a-player.md#sec-7-3)) | `AvoidHazards` 98 |

**Controls and timing**

| Name | Kind | Meaning | Written by | Read here |
|---|---|---|---|---|
| `.obstruction_normal` | field | horizontal direction into a wall that stopped the bot | `obstruction` ([§7.8](07-moving-like-a-player.md#sec-7-8)) | `AvoidHazards` 63–95 |
| `.arrow`, `best_arrow` | field, global | the key, and the key `BestArrowForDirection` proposes | SetArrows; `BestArrowForDirection` | `NewVelocityForArrow` 21 |
| `.arrow_time` | field | until when a hazard's key is held | `NewVelocityForArrow` 23 | `AvoidHazards` 65; SetArrows 1924 |
| `.arrow_time2` | field | until when an edge suspends jumps and air turning | `AvoidEdge` 228; `RunAlongEdge` 275 | `AvoidHazards` 42, 151; `RunAlongEdge` 240; `VelocityForArrow` 89; SetArrows 1926 |
| `.button2` | field | the jump button | released by `FrameAI` 1687; pressed at `AvoidHazards` 57, 160 | `PlayerPreThink_apply` |
| `turning_speed` | global | this frame's air-turning rate on a `DIFFICULT` link, degrees per second | `VelocityForArrow` 78, 105 | `CanJumpOver` 439–446 |

**Probe helpers and options**

| Name | Kind | Meaning | Written by | Read here |
|---|---|---|---|---|
| `fall`, `fallheight`, `current_fallspot`, `testplace`, `new_origin`, `last_clear_point` | globals | the probe's answer and its parameters | `FallSpot`; `AvoidHazards`; `CanJumpOver` | `FallSpot`; `CanJumpOver` |
| `dropper`, `platform` | entities | a helper with a player's box, and a 32 × 32 slab one unit thick | `InitParameters` (`botimp.qc` 124–134) | `FallSpot` |
| `.T` | field | `UNREACHABLE` on every client and on some markers | `ClientConnect_apply` (`client.qc` 1553); the map file | `CanJumpOver` 418 |
| `.solid`, `.oldsolid` | fields | the clients' solidity, saved and restored | `FrameAI` 1677–1678, 1785; `CanJumpOver` 411, 430 | the engine's traces |
| `game_lava_cheat` | global | the server's `lavacheat` option | `botimp.qc` 80 | `AvoidEdge` 222 |

## 8.3 Jumps written into the map: `JUMP_LEDGE` {#sec-8-3}

The first thing `AvoidHazards` does is read the map's description of the link the bot is following.

*From `botthink.qc`, `AvoidHazards()` (Field's code), the ledge jump.*

```c
void() AvoidHazards =
{
    new_velocity = self.velocity;

    if (self.path_state & JUMP_LEDGE)
    {
        if (time > self.arrow_time2)
        if (self.flags & FL_ONGROUND)
        {
            rel_pos = (self.linked_marker.absmin + self.linked_marker.view_ofs) - self.origin;

            if (rel_pos_z > 18)
            {
                hor_normal_vec_x = 0 - rel_pos_y;
                hor_normal_vec_y = rel_pos_x;
                hor_normal_vec = normalize(hor_normal_vec);

                jumpspeed = new_velocity_z + JUMPSPEED;

                if ((jumpspeed * jumpspeed * 0.000625) >= rel_pos_z)    // 0.000625 = 0.5 / sv_gravity
                {
                    self.button2 = TRUE;
                    return;
                }
            }
        }
    }
// [lines omitted]
```

`new_velocity` starts as the velocity `VelocityForArrow` has just set; it is the velocity the rest of the function reasons about. `.path_state` holds the description of the chosen link, copied there when the bot touched the link's start ([§5.7](05-following-a-route.md#sec-5-7)). If it has `JUMP_LEDGE`, the bot is on the ground and no edge is holding the key (`.arrow_time2` has passed), the code measures how far the linked marker's point lies above the bot's origin. A rise of 18 units or less fails this jump test: the step retry may climb it ([§7.8](07-moving-like-a-player.md#sec-7-8)). We infer that 18 is the engine's step height, `STEPSIZE`, which is 18 in id's source; the code does not say so, and `HIGH_ENOUGH` uses the same number ([§5.5](05-following-a-route.md#sec-5-5)).

Above 18 units the code compares the rise $\Delta z$ with $(v_z + 270)^2 \times 0.000625$. 270 is `JUMPSPEED`, the vertical speed a jump adds (`defs.qc` 1457), and Field's comment gives $0.000625 = 0.5 / \texttt{sv\_gravity}$. So the test is

$$
\frac{(v_z + 270)^2}{2g} \ge \Delta z ,
$$

with $g = 800$ units per second squared: the ideal ballistic apex would reach the marker's height, assuming the summed vertical speed is upward. From rest the limit is $270^2 / 1600 = 45.5625$ units. An upward $v_z$, on a rising plat or slope, raises it. The test is exact only at gravity 800, which `CheckParameters` enforces every second ([§7.7](07-moving-like-a-player.md#sec-7-7)).

If the test passes the bot presses `.button2` and `AvoidHazards` returns, so nothing else is predicted this frame. Nothing tests horizontal distance, so the jump starts on the first frame on which the apex would just reach the marker's height, wherever the bot is. Lines 49–51 compute a horizontal normal to the offset that nothing in the function reads.

The jump window is therefore a remaining rise between 18 and 45.5625 units at rest. A `JUMP_LEDGE` link that rises more than that must be climbed partly by other means, steps, a slope or a plat, until what remains falls into the window. A link up a ledge without the bit has no dedicated upward-jump trigger; the fall branch can still request a jump if a hazard is predicted ([§8.5](#sec-8-5)). The bit is on 4, 6 and 3 links of dm4, dm6 and ztndm3 ([Table B.2](appendix-b-waypoint-format.md#table-b-2)). The decisive branch reads a flag that Field placed by hand on individual links: map data.

One detail of control flow matters on these links. The ledge test is an `if` followed by an `else if`. While the link has `JUMP_LEDGE`, the wall branch of [§8.4](#sec-8-4) is skipped even on frames that press nothing, so a bot pressed against the face of the ledge keeps its key and leaves the climbing to the step retry. When no jump is pressed, the function continues to the fall prediction.

## 8.4 Against a wall: a new key and a 0.15-second hold {#sec-8-4}

When the link has no `JUMP_LEDGE` and Chapter 7's `obstruction` found a wall after the last move (`.obstruction_normal` non-zero), lines 63–96 run. While `.arrow_time` is in the future the key is left alone. Once it has passed, a bot in a water jump returns at once, and any other bot chooses a new direction if its speed before this frame's key, `oldvelocity_`, is at most 32 units per second, that is if the wall has nearly stopped it. The new direction is the velocity with its component into the wall removed, so that the bot slides along the wall. If nothing is left, it is straight away from the wall. If the bot was not moving horizontally at all ("maybe stuck in a corner", Field's comment), the slide is reversed with probability 0.5. Otherwise the slide direction and the current direction, each of unit length, are added. `BestArrowForDirection` turns the result into the nearest of the eight keys relative to the view ([§5.8](05-following-a-route.md#sec-5-8)), and `NewVelocityForArrow` applies it. The key change can also overwrite shared prediction scratch (including `turning_speed` and `dir_forward`). Line 95 removes the component into the wall from `new_velocity`, so the prediction that follows assumes the bot slides along the wall.

*From `botthink.qc`, `NewVelocityForArrow()` (Field's code), complete.*

```c
void() NewVelocityForArrow =
{
    if (self.arrow != best_arrow)
    {
        self.arrow_time = time + 0.15;
        self.arrow = best_arrow;
        self.velocity = oldvelocity_;
        VelocityForArrow();
    }
};
```

If the proposed key differs from the current one, `NewVelocityForArrow` takes it, undoes this frame's acceleration by restoring `oldvelocity_`, and runs `VelocityForArrow` again, so the new key acts in this frame. It also sets `.arrow_time` 0.15 seconds ahead. Until then SetArrows in the think pass does not change `.arrow` ([§5.8](05-following-a-route.md#sec-5-8)), and this wall branch does not choose again. If the proposed key is the current key, nothing changes, not even the hold. Neither the 0.15 seconds nor the 32 units per second has a stated reason.

## 8.5 Probing the floor ahead: `FallSpot` {#sec-8-5}

[Table 8.3](#table-8-functions-5) lists the relevant functions and their callers.

###### Table 8.3 — Floor and collision probes {#table-8-functions-5}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `FallSpot` | `botutil.qc` 176–215 | `AvoidHazards`, eight calls from 124 to 195; `CanJumpOver` 365, 383 | Field's code | [§8.5](#sec-8-5) |
| `TestTopBlock` | `botutil.qc` 223–276 | `AvoidHazards` 129; `CanJumpOver` 370 | Field's code | [§8.6](#sec-8-6) |
| `TestBottomBlock` | `botutil.qc` 284–337 | `CanJumpOver` 371 | Field's code | [§8.6](#sec-8-6) |
| `droptofloor`, `traceline`, `pointcontents`, `findradius` | engine builtins | `FallSpot`; `TestTopBlock`, `TestBottomBlock`, `RunAlongEdge`; `FallSpot`; `CanJumpOver` | the engine's | [§8.5](#sec-8-5) |

*All listed QuakeC functions or blocks are Field’s code; both builds compile the same function text. Builtins belong to the engine.*


Out of water and in motion, the rest of `AvoidHazards` asks whether the bot is about to fall.

*From `botthink.qc`, `AvoidHazards()` (Field's code), the start of the prediction.*

```c
    if (self.waterlevel)
        return;

    hor_velocity = new_velocity;
    hor_velocity_z = 0;
    hor_speed = vlen(hor_velocity);
    if (!hor_speed)
        return;
    dir_forward = normalize(hor_velocity);

    fallheight = self.origin_z - 36;

    if (self.linked_marker)
    {
        min_second = self.linked_marker.absmin_z + self.linked_marker.view_ofs_z - 36;
        if (fallheight > min_second)
            fallheight = min_second;
    }

    if (self.flags & FL_ONGROUND)
    {
        if (new_velocity_z < 0)
            new_velocity_z = 0;

        last_clear_point = self.origin + '0 0 18';
        testplace = last_clear_point + new_velocity * (16 / hor_speed);
        FallSpot();
// [lines omitted]
```

Nothing is predicted in water (`.waterlevel` non-zero) or when the bot has no horizontal velocity. `fallheight` is the level below which a floor counts as a fall: 36 units below the bot's origin, or 36 units below the linked marker's point if that is lower, so a route that leads down permits the drop to its next marker. The 36 has no stated reason. It equals twice the step height, the depth to which the engine's monster step lets a walker step down ([§7.8](07-moving-like-a-player.md#sec-7-8)); we cannot tell whether that is why Field chose it.

On the ground the probe starts 18 units above the origin, so that a stair riser of up to 18 units ahead lies below it, and 16 units ahead along `new_velocity`, after any downward speed has been cleared. `FallSpot` reports what lies below a point. It moves the helper entity `dropper`, which has a player's box (32 × 32 units, from 24 below the origin to 32 above; `botimp.qc` 124–125), to `testplace` and calls the builtin `droptofloor`, which sweeps that box down at most 256 units and sets it on the first solid surface (QW `pr_cmds.c` `PF_droptofloor` 1013–1036). If the drop fails, either nothing solid lies within 256 units or the box started inside a wall. To tell the two apart, `FallSpot` makes `platform`, a 32 × 32 slab one unit thick, solid one unit below the box's feet and drops again. If the box lands on the slab, it was free and the floor is far below: the probe starts again 256 units lower, and if that drop also fails the answer is `FALL_DEATH`, "too far to fall". If the box cannot even reach the slab, it is stuck in something solid and the answer is `FALL_BLOCKED`. After a successful drop, `pointcontents` 24 units below the landed origin, at the bottom of the box, decides between lava and a floor ([Table 8.4](#table-8-3)).

###### Table 8.4 — What `FallSpot` reports {#table-8-3}

| Value | Name | When |
|---:|---|---|
| 0 | `FALL_FALSE` | the box lands no lower than `fallheight`, and not in lava |
| 1 | `FALL_BLOCKED` | the box does not fit at the point: a wall, or a step higher than the probe's lift |
| 2 | `FALL_LAND` | the box lands lower than `fallheight`, not in lava |
| 3 | `FALL_DEATH` | the box lands in lava, or finds no floor within 512 units below the point |

*Values from `defs.qc` 1505–1508. The code compares them by size, so a larger value is a worse place to be.*

Three consequences follow from the probe's design. Lava is the only liquid it tests; slime and water count only by their depth. A drop of more than 512 units counts as death whatever lies at its bottom. And because the probe is a player's box, an ideal straight, level, axis-aligned gap narrower than 32 units can retain box support throughout; this is a geometric derivation, not a measured crossing limit.

If the probe ahead is blocked, `TestTopBlock` sweeps four lines, one from each corner of the box at 32 units above the probe's start, toward the same corner over the probe, keeps the nearest wall it meets (a surface whose normal does not point up), and lets the probe slide along that wall for the rest of its 16 units before calling `FallSpot` again (lines 126–142). Then comes the decision.

*From `botthink.qc`, `AvoidHazards()` (Field's code), a fall 16 units ahead on the ground.*

```c
        if (fall >= FALL_LAND)
        {
            new_fall = fall;
            testplace = self.origin;
            FallSpot();
            if (new_fall > fall)
            {
                if (time > self.arrow_time2)
                {
                    current_fallspot = fall;
                    new_origin = self.origin;
                    if (CanJumpOver())
                        return;
                    new_velocity_z = new_velocity_z + JUMPSPEED;
                    if (CanJumpOver())
                    {
                        self.button2 = TRUE;
                        return;
                    }
                }

                AvoidEdge();
            }
            return;
        }
// [lines omitted]
```

If the spot 16 units ahead is a fall or worse, `FallSpot` is run at the bot's own position, and the code acts only if the spot ahead is worse than this one. A bot that already stands where the probe reports a fall therefore reacts only to something worse, such as lava. Then, unless an edge holds the key, it tries `CanJumpOver` twice from its origin. The first try uses the current velocity, as if running off the edge; if that arc comes over safe ground, the function returns and the bot simply runs on. The second adds `JUMPSPEED` to the vertical velocity; if that arc comes over safe ground, the bot presses jump. If neither works, or while `.arrow_time2` holds, `AvoidEdge` turns the bot back ([§8.7](#sec-8-7)).

If the spot 16 units ahead is safe, a second probe goes 16 units farther (lines 170–180). If that spot is a fall worse than here, `RunAlongEdge` runs with `new_origin` at the second probe's point minus its 18-unit lift (not necessarily at the bot's height if vertical velocity or a wall slide changes the probe).

In the air (lines 182–206) the probes have no lift and run in another order: 32 units ahead, then the bot's own position, then 16 units ahead. If the 32-unit spot is worse than both the spot below the bot and the 16-unit spot, `CanJumpOver` continues the bot's present arc, and if that arc does not come over safe ground, `AvoidEdge` reverses the key, which in the air changes the velocity only within the air rule ([§7.5](07-moving-like-a-player.md#sec-7-5)).

Because the probe is a box, the bot notices an edge late. Walking straight at an edge along one of the map's axes, the box 16 units ahead loses all support only when its rear face has passed the edge, that is when the bot's origin has reached it. The 32-unit probe sees the edge 16 units earlier. At 320 units per second, 16 units is 0.05 seconds, one or two frames. Approached at an angle, the square box keeps its support a little longer.

## 8.6 Jumps the bot works out: `CanJumpOver` {#sec-8-6}

[Table 8.5](#table-8-functions-6) lists the relevant functions and their callers.

###### Table 8.5 — Crossing prediction {#table-8-functions-6}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `CanJumpOver` | `botutil.qc` 345–452 | `AvoidHazards` 155, 158, 199; `RunAlongEdge` 243, 246 | Field's code | [§8.6](#sec-8-6) |

*All listed QuakeC functions or blocks are Field’s code; both builds compile the same function text. Builtins belong to the engine.*


`CanJumpOver` answers one question: if the bot moves from `new_origin` with `new_velocity` under gravity alone, does it come over ground as safe as the ground under it now?

*From `botutil.qc`, `CanJumpOver()` (Field's code), the step loop. The function's first two lines are left out.*

```c
    tries = 0;
    dist_inc = 32;
    last_clear_point = new_origin;
    last_clear_velocity = new_velocity;
    last_clear_hor_speed = hor_speed;
    last_clear_velocity_z = new_velocity_z - (12800 / last_clear_hor_speed);    // 12800 = sv_gravity * 16

    while ((tries < 20) && (last_clear_point_z >= fallheight))
    {
        testplace = last_clear_point + (last_clear_velocity * (dist_inc / last_clear_hor_speed));
// [lines omitted] a commented-out debugging marker
        FallSpot();
// [lines omitted] if blocked, slide along the wall found by TestTopBlock and TestBottomBlock and call FallSpot again
        if (fall == FALL_BLOCKED)
        {
            if ((dist_inc == 8) || (!tries))
                return FALSE;
            dist_inc = 8;
            last_clear_velocity_z = last_clear_velocity_z + (9600 / last_clear_hor_speed);    // 9600 = sv_gravity * 12
        }
        else
        {
            if (fall > current_fallspot)
            {
                last_clear_velocity_z = last_clear_velocity_z - (800 * dist_inc / last_clear_hor_speed);    // 800 = sv_gravity
                last_clear_point = testplace;
            }
            else
            {
                do_jump = TRUE;
// [lines omitted] on the ground, refuse if an UNREACHABLE entity is within 84 units of testplace
                return do_jump;
            }
        }
// [lines omitted] bend the arc by turning_speed
        tries = tries + 1;
    }

    return FALSE;
};
```

The flight is simulated in steps of 32 horizontal units, at most 20 of them, while the last accepted point is still at or above `fallheight`. At horizontal speed $v_h$ one step lasts $\Delta t = 32 / v_h$ seconds. To move each point exactly under gravity, the vertical velocity used for a step is the one at its middle, $v_z - g\,\Delta t / 2$. For the first step that is $v_z - 12800 / v_h$, because $800 \times 16 = 12800$, as the comment says; after each step it drops by $g\,\Delta t = 800 \times 32 / v_h$. With constant horizontal speed and no collision correction, the midpoint velocity gives exact vertical samples of the ideal constant-gravity parabola. A wall slide changes the speed and velocity, so this exactness does not extend to that case. When the step is refined to 8 units, adding $9600 / v_h$, with $9600 = 800 \times 12$, moves the velocity from the middle of a 32-unit step to the middle of an 8-unit one. All three literals follow from gravity 800.

At each point `FallSpot` classifies the ground below. If the box does not fit there, the omitted lines slide the step along the wall found by `TestTopBlock` and `TestBottomBlock`, four corner lines at the top of the box and four at its bottom (the bottom ones also accept floors and slopes), and probe again. If the point is still blocked, the step is refined once to 8 units from the last clear point; a second block, or a block on the very first step, ends the simulation with *no*. A point over ground worse than the bot's present spot, `current_fallspot`, is accepted as part of the flight, and the simulation goes on. The first point over ground no worse than the present spot is the landing, and the answer is *yes*, subject to one more test. If `VelocityForArrow` is turning the bot in the air on a `DIFFICULT` link this frame, each iteration also rotates the predicted velocity by `turning_speed` × Δt degrees. `VelocityForArrow` can set that rate even on the ground; this is a prediction, not an exact replay of future air acceleration ([§7.6](07-moving-like-a-player.md#sec-7-6)).

The extra test applies on the ground (lines 404–433). A landing is refused if an entity whose `.T` is `UNREACHABLE` has its centre within 84 units of the landing point. Every client gets that type when it connects ("don't jump onto/at other clients", `client.qc` 1553), and the map files give it to 20 markers on dm4 and 3 on dm6 ([§B.6](appendix-b-waypoint-format.md#sec-b-6)). Because the engine's `findradius` skips non-solid entities, the code makes the clients solid again for the call and non-solid afterwards. Field's comment says the test "includes clients and self", and it does: the bot is a client, so a landing within 84 units of its own centre is refused. The first two points of a simulation from the bot's origin lie within 84 units of it (about 37 and 72 units for a jump at 320 units per second, 33 and 67 for running off (distances to the box centre, 4 units above the origin)). Thus, in a straight, level, unobstructed near-probe simulation, if both attempts first find acceptable ground at one of those two points, both reject it and the bot turns back. A far edge within about 80 units of the origin can supply support at the second sample (64 + 16); this is not a universal gap-width limit or a measured player crossing result. Why the bot's own position counts cannot be recovered, and we have not looked for such gaps on the routes of the three maps.

[Figure 8.2](#f40) separates the continuous ideal arc from the discrete places at which the code actually asks about the floor. A dot is a candidate box origin, not a landing: the floor below it must still pass the classification and clearance tests.

###### Figure 8.2 — Two ideal flights sampled every 32 units {#f40}

![Run-off samples descend immediately, while jump samples rise and then descend; both terminate after crossing the minus 36 height threshold](/figures/f40_flight_samples.svg)

*Analytical prediction from `CanJumpOver`, `botutil.qc` 348–356, 394–398, with initial horizontal speed 320 units/s, vertical speed zero before the optional 270-unit/s jump, gravity 800 units/s², and no collision, turning or accepted landing. The loop can test one sample below the threshold because it checks the previous point.*

How far does the simulation look? From an edge at 320 units per second on flat ground, running off drops 36 units in 0.3 seconds, 96 units ahead, so the points can reach 128 units. A jump rises 45.6 units and comes back to 36 below the start after 0.79 seconds, about 252 units ahead, so the points can reach 256 units. The limit of 20 steps, 640 units, does not bind at running speed. These are maximum sample distances for the ideal near-probe example, not maximum crossable gaps; marker height and UNREACHABLE markers also influence acceptance.

## 8.7 Turning back and running along the edge {#sec-8-7}

[Table 8.6](#table-8-functions-7) lists the relevant functions and their callers.

###### Table 8.6 — Edge response {#table-8-functions-7}

| Function | File, lines | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `AvoidEdge` | `botthink.qc` 215–230 | `AvoidHazards` 165, 202; `RunAlongEdge` 255, 265 | Field's code | [§8.7](#sec-8-7) |
| `RunAlongEdge` | `botthink.qc` 238–276 | `AvoidHazards` 179 | Field's code | [§8.7](#sec-8-7) |

*All listed QuakeC functions or blocks are Field’s code; both builds compile the same function text. Builtins belong to the engine.*


When a fall cannot be crossed, `AvoidEdge` sends the bot back.

*From `botthink.qc`, `AvoidEdge()` (Field's code), complete.*

```c
void() AvoidEdge =
{
    dir_forward = oldvelocity_;
    dir_forward_z = 0;

    if (dir_forward != '0 0 0')
    {
        if (game_lava_cheat)
            oldvelocity__x = oldvelocity__y = 0;
        dir_move = (-1) * dir_forward;
        makevectors(self.v_angle);
        BestArrowForDirection();
        NewVelocityForArrow();
        self.arrow_time2 = self.arrow_time;
    }
};
```

The direction is the horizontal part of `oldvelocity_`, the velocity before this frame's key, and the new key is the one nearest to its reverse. `NewVelocityForArrow` applies the key in this frame and holds it for 0.15 seconds, and `.arrow_time2` copies the hold. While `.arrow_time2` holds, `JUMP_LEDGE` jumps, ground jump simulations and the air turning of [§7.6](07-moving-like-a-player.md#sec-7-6) are suspended, and SetArrows marks the link `DIFFICULT` and may give it up ([§5.8](05-following-a-route.md#sec-5-8)). If the reverse key was already pressed, `.arrow_time` is not renewed and `.arrow_time2` copies a time that may already have passed.

By the friction and acceleration rules of [Chapter 7](07-moving-like-a-player.md#sec-7-4), a bot running at 320 units per second on flat ground that reverses its key at the default settings stops within about 8 units at a frame time of 0.03 seconds, and within 5 to 11 units for frame times from 0.05 to 0.0125 seconds. That is less than the 16 units by which a player's box can overhang an edge, but the 16-unit probe fires only once the origin has reached the edge, perhaps a frame's movement beyond it; the 32-unit probe and `RunAlongEdge` give the bot 16 units more. We have not run either case.

With the server option `lavacheat`, `AvoidEdge` first zeroes the horizontal part of `oldvelocity_`. When the key changes, `NewVelocityForArrow` then starts from a standstill: the bot discards its previous horizontal speed and accelerates the other way, which no player can do. Field's readme describes the option as "Toggles whether the Frogbots will cheat in their avoidance of lava and cliffs". It is off by default, and the book records it as a server option, outside the five classes.

`RunAlongEdge` (lines 238–276) handles a fall 32 units ahead. Unless an edge holds the key, it first tries `CanJumpOver` from the second probe's point minus the 18-unit lift, running and then jumping, and returns if either arc comes over safe ground. Unlike `AvoidHazards` it presses nothing in either case, so a crossable gap 32 units ahead leaves the bot running, and a later near-probe check may decide whether to jump; whether that deferral is meant, the code does not say. Otherwise it traces a line 24.1 units below the origin, a tenth of a unit below the feet, from 32 units ahead back to 16 units behind. The line starts over the drop and meets the side of the floor the bot stands on; the horizontal part of that surface's normal, $\mathbf{n}$, points out over the drop. If the line meets nothing, or $\mathbf{n}$ points against the motion $\mathbf{d}$, the bot turns back with `AvoidEdge`. Otherwise its direction is mirrored in the edge, $\mathbf{d}' = \mathbf{d} - 2(\mathbf{n}\cdot\mathbf{d})\,\mathbf{n}$: the part along the edge is kept and the part toward the drop reversed. Head-on that is a reversal; at a glancing angle the bot turns to run along the edge. If $\mathbf{n}\cdot\mathbf{d} > 0.5$, a heading within 60 degrees of head-on, the hold is copied into `.arrow_time2` as in `AvoidEdge`.

## 8.8 What the checks cost {#sec-8-8}

Each probe uses engine builtins; the counts below are conditional on the branch taken by a damageable bot. [Table 8.7](#table-8-4) counts them from the code.

###### Table 8.7 — Engine calls in one bot's hazard check {#table-8-4}

| Situation | `droptofloor` box drops | `traceline` | `pointcontents` | `findradius` |
|---|---:|---:|---:|---:|
| in water, not moving, or on the frame of a `JUMP_LEDGE` jump | 0 | 0 | 0 | 0 |
| in the air, no edge ahead | 1 | 0 | 1 | 0 |
| on open floor | 2 | 0 | 2 | 0 |
| blocked near probe, then no hazard | 4 to 8 | 4 | 0 to 2 | 0 |
| near edge, both ideal simulations exhaust 4 and 8 samples | 14 to 42 | 0 | 0 to 14 | 0 |
| conservative per-check upper bounds (independent) | 212 | 325 | 44 | 2 |

*Counted from `AvoidHazards`, `FallSpot`, `TestTopBlock`, `TestBottomBlock`, `CanJumpOver` and `RunAlongEdge`. A drop costs one, two or three `droptofloor` calls, two when the box is stuck and three when the floor is more than 256 units down. The edge row assumes two initial probes and the unobstructed run-off and jump simulations of [§8.6](#sec-8-6), 4 and 8 points, neither finding acceptable ground. For loose upper bounds, allow four preliminary `FallSpot` calls, then 40 iterations with a blocked first drop (two calls) and a retry (up to three calls), plus four initial and 320 simulation corner traces and one edge trace. Each preliminary probe or simulation iteration can use at most one contents test; each simulation can call `findradius` once before returning, including on rejection. These independent bounds need not be attainable together. Counts, not measurements.*

On open floor the price is two box drops and two contents tests per bot per frame. Only an edge makes it climb, and then for the frames on which the bot is at the edge. We infer that Field drops a helper entity because `droptofloor` and `walkmove` were the only builtins in the QuakeC of his time that sweep a player-sized box; `traceline` sweeps a point.

## 8.9 The dm6 duel: the jump onto m57 {#sec-8-9}

The running example is a hand trace under stated assumptions, not a recorded game. On the link from marker m121 to m57 the description is 3204, `DIFFICULT` + `WAIT_GROUND` + `JUMP_LEDGE` + `LOOKAHEAD`, and m57's point lies 96 units above m121's ([Table 2.7](02-the-waypoint-graph.md#table-2-7)). On every frame of this link, `AvoidHazards` tests the ledge jump first. At m121, assuming zero vertical speed, the rise is 96 units, more than twice what a standing jump reaches, so nothing is pressed, the wall branch is skipped, and the fall prediction runs; under the example's assumption that the way up has no drop, it finds none. With zero vertical speed at the trigger, the bot must gain at least 50.4375 units before the ledge jump: by the step retry if the way up is stairs ([§7.8](07-moving-like-a-player.md#sec-7-8)), by its own motion if it is a slope. On the first frame on which the remaining rise is at most 45.5625 units, more if the floor is carrying the bot upward, the bot presses jump. [§7.10](07-moving-like-a-player.md#sec-7-10) follows the jump through the engine and the landing.

Does the jump need Chapter 7's step retry, which lifts a bot in the air onto any lip within 18 units of its feet? The test does not count on it: it checks only the ideal apex height, not actual clearance or landing, and a bot that meets the lip near its apex lands without help. But the jump starts on the first frame on which the apex suffices, with no test of horizontal distance, so at the apex the feet clear the lip by only $45.5625 - \Delta z$ units, little when the remaining rise is near the limit, and the bot may meet the face of the ledge before or after its apex. Then the step retry may lift it if its feet are within 18 units of the lip and the retry succeeds, which widens the window from 45.5625 to about 63.5 units of rise at the moment of contact. We infer that the retry is the margin that makes early and late ledge jumps land. Whether this jump meets the face at all depends on geometry the example does not know, so the code cannot settle whether m121 → m57 relies on it.

## 8.10 What hazard avoidance depends on {#sec-8-10}

[Table 8.8](#table-8-5) lists every tuned constant on this path, and [Table 8.9](#table-8-6) classifies every decisive input.

###### Table 8.8 — Tuned constants of hazard avoidance {#table-8-5}

| Where | Constant | Value | Unit | Rationale |
|---|---|---|---|---|
| `AvoidHazards` 123, 133, 138, 170, 185, 194 | probe distances ahead | 16 and 32 | units | none recoverable |
| `AvoidHazards` 108, 112 | fall depth | 36 | units | none recoverable; equals twice the engine's step height |
| `NewVelocityForArrow` 23; `AvoidEdge` 228; `RunAlongEdge` 275 | hold of a hazard's key, copied into the edge hold | 0.15 | s | none recoverable |
| `AvoidHazards` 70 | speed below which a wall has stopped the bot | 32 | units/s | none recoverable |
| `AvoidHazards` 79 | chance of reversing in a corner | 0.5 | | none recoverable |
| `CanJumpOver` 348, 390 | simulation step, refined step | 32, 8 | units | none recoverable |
| `CanJumpOver` 354 | most steps | 20 | | none recoverable |
| `CanJumpOver` 415 | landing clearance from any `UNREACHABLE` entity, the bot included | 84 | units | none recoverable; comment "don't jump onto/at other clients" |
| `RunAlongEdge` 274 | heading that also holds the edge | `n·d` > 0.5 | 60° | none recoverable |

###### Table 8.9 — Decisive inputs of hazard avoidance {#table-8-6}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `AvoidHazards` 40 | `JUMP_LEDGE` on the link | map data | 4, 6, 3 links | the link's description |
| `AvoidHazards` 45, 112 | the linked marker's point: the rise to jump; the lowered fall depth | map data | marker coordinates and `.view_ofs_z` | the map file |
| `CanJumpOver` 418 | `UNREACHABLE` markers near a landing | map data | 20, 3, 0 markers | the map file; clients carry the type too |
| `AvoidHazards` 55 | apex test | derived constant | 0.000625 = 0.5 / 800 | comment; gravity forced to 800 |
| `AvoidHazards` 47, 122, 175 | rise needing a jump; the probe's lift | derived constant | 18 units | inferred: the engine's `STEPSIZE` |
| `CanJumpOver` 352, 391, 397 | gravity per simulation step | derived constant | 12800 = 800 × 16, 9600 = 800 × 12, 800 | comments |
| `FallSpot`; `TestTopBlock`; `TestBottomBlock`; `RunAlongEdge` 250 | box and offsets: corners ±16, top 32, feet 24, 24.1 | derived constant | units | the player's box `VEC_HULL_MIN`, `VEC_HULL_MAX` |
| `FallSpot` 189 | second drop from 256 units lower | derived constant | 256 units | the reach of the engine's `droptofloor` |
| all of [Table 8.8](#table-8-5) | the 9 rows | tuned constant | | |
| `AvoidHazards` 53, 157; `RunAlongEdge` 245 | jump speed | derived constant | 270 units/s | *counted in Chapter 7* |
| `FallSpot` 176–215 | floor, wall or lava below a point | general logic | | the map's geometry through the engine |
| `AvoidHazards` 144–180, 187–205 | act only if the spot ahead is worse than here | general logic | | |
| `AvoidHazards` 63–96 | slide along a wall or back away | general logic | | |
| `CanJumpOver` 354–449 | the simulated flight, bent by `turning_speed` | general logic | | |
| `AvoidEdge`; `RunAlongEdge` 250–275 | reverse the key, or mirror it in the edge | general logic | | |
| `FrameAI` 1673–1680, 1780–1787 | players removed from the probes | general logic | | |
| `AvoidHazards` 67, 98, 104 | floor prediction skips water or zero horizontal speed; wall branch can return on a water jump | general logic | | |
| `AvoidEdge` 222–223 | `lavacheat` | server option | off | Field's readme |

*At default settings the table has 3 rows of map data, 9 tuned constants, 5 derived constants, no skill settings and 7 of general logic; 1 row is a server option, counted separately. The jump speed is counted in Chapter 7.*

No skill field is read directly here. Given identical inputs to the hazard check, the same branches apply at skill 0 and skill 200; earlier skill-dependent decisions may change those inputs. The map enters through one link bit, the marker positions and the unreachable markers; the jumps the bot works out rest on its general simulation and on nine numbers Field chose.

## 8.11 Code named once {#sec-8-11}

`SHORT_HAZARD` (512) is read by no code outside the editor, here or anywhere else, although its name suggests this chapter ([§B.4](appendix-b-waypoint-format.md#sec-b-4)). `HIGH_ENOUGH` is read only by `EvalPath` ([§5.5](05-following-a-route.md#sec-5-5)). `NOT_JUMP_LEDGE` (`defs.qc` 1589), every bit except `JUMP_LEDGE`, is defined and never used. The commented-out lines in `CanJumpOver` (358–363) would show each simulated point as a player model; they are a debugging aid. `BestArrowForDirection` belongs to [Chapter 5](05-following-a-route.md#sec-5-8), and `VelocityForArrow` and `obstruction` to [Chapter 7](07-moving-like-a-player.md).

## 8.12 In 0.13 {#sec-8-12}

In 0.13, Field's later test version, hazard avoidance moves into a new file, `bothazd.qc`, together with the explosion alerts, and `AvoidHazards` more than doubles, from 172 lines to 368 (0.13 `bothazd.qc` 137–504; 54% similar by the project's comparison). The ledge jump gains conditions: a bot moving at or below 100 units per second before the key jumps only within 80 horizontal units of the marker, a bot blocked by the ledge's face backs off after 0.15 seconds, and a jump adds `WAIT_GROUND` (142–199). `FallSpot` gives way in hazard prediction to `FallSpotGround` and `FallSpotAir`; `PredictSpot` instead serves enemy prediction (0.13 `botutil.qc` 141, 181, 224), and `RunAlongEdge` is gone as a function: its edge trace survives inline in `AvoidHazards` under a comment with its old name (415–441). `JUMP_LEDGE` now implies `NO_DODGE`: `TravelTime` adds it to every such link (0.13 `route_calc.qc` 186–187), a simulated crossing that succeeds sets it in `.path_state` (`bothazd.qc` 427, 436), and the dodge skips any link that has it (0.13 `botthink.qc` 169). `TestTopBlock` and `TestBottomBlock` are unchanged. Today's bots descend from 0.13 ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)); we have not traced how much of this they keep.

## What this means in practice {#practical-meaning}

Two kinds of jump look alike in play and come from different places. The dedicated ledge-height jump is triggered where Field marked the link `JUMP_LEDGE` in the map file, and, at zero vertical speed, only when the remaining rise is greater than 18 and at most about 45.6 units. A jump across a gap or over lava is found by the bot itself, every frame, by simulating its own flight with the engine's gravity and asking whether it would come over ground as safe as where it stands. So a bot on a new map, given waypoints but no `JUMP_LEDGE` bits, can still predict crossings and avoid lava, but has no map-directed ledge jump.

If you write QuakeC and a Frogbot falls off a ledge, look in four places. The probe is a player's box 16 and 32 units ahead, so the bot notices a straight edge only when its origin is at it or 16 units before; the fall depth is 36 units below the bot or 36 units below its next marker if lower, so a marker placed low makes a deep drop acceptable; only lava is a hazard by contents, so slime is crossed if it is shallow; and the turn-back is a key, limited by friction and, in the air, by the air rule, unless `lavacheat` resets horizontal speed when the key changes. If a bot refuses a crossing a player would make, look first at `CanJumpOver`'s 84-unit test, which counts the bot itself. If it will not climb a ledge, look at the link's description and the ledge's height.

The cost is small on open floor, two box drops and two contents tests per bot per frame, and can grow to dozens of drops or more at an edge. A port that moves bots as engine clients can keep the idea of this chapter, a simulation of the next moment with the player's own box, but must recompute it with its own velocity and frame order.
