---
title: "Chapter 8: Avoiding ledges, gaps and lava"
weight: 80
---

*How does the bot avoid falling, and when does it decide to jump?*

It has two kinds of jump. To climb a ledge too high to step onto, it relies on a mark in the waypoint file. With the mark, it jumps as soon as the ledge is within the height of a standing jump. Without it, the bot has no test of its own for climbing.

To cross a gap or lava it needs no mark. The bot keeps checking the floor just ahead. When it finds too deep a drop, or lava, it simulates its own flight, first running off the edge and then jumping. If either flight comes over ground as safe as where it stands, it goes. If neither does, it turns back or runs along the edge.

These checks can overrule the key the route asked for. They are the same at every skill.

## 8.1 Where the hazard check runs {#sec-8-1}

`AvoidHazards` is the last step of the pre-physics pass of `FrameAI` ([§1.4](01-one-server-frame.md#sec-1-4)). It looks a short way ahead with the velocity the bot has just been given, and it may change what the bot does about it.

```text
for each living bot, in the pre-physics pass:
    release the jump button
    apply friction, and remember the result as oldvelocity_
    add the push of the current key                      (sets self.velocity)
    AvoidHazards:
        copy self.velocity into a guess                  (new_velocity)
        on a marked ledge: jump when the ledge is in reach      (8.3)
        against a wall: perhaps take a new key                  (8.4)
        test the floor ahead along the guess                    (8.5)
        if it falls away: fly the guess forward, up to twice    (8.6)
            running off lands safely: carry on
            jumping lands safely:     press jump
            neither:                  turn back                 (8.7)
        if it falls away only farther on: run along the edge    (8.7)
```

### Three velocities, one of them real {#three-velocities}

The pass keeps three velocities at once, with names that are easy to confuse. Only one of them moves the bot. [Table 8.1](#table-8-velocities) separates them.

###### Table 8.1 — Actual and simulated velocity {#table-8-velocities}

| Name | What it is | When it is set | Does it move the bot? |
|---|---|---|---|
| `oldvelocity_` | the velocity the bot had after friction, before this frame's key: a point to go back to | once per bot, before `VelocityForArrow` | no, unless it is copied back into `self.velocity` |
| `self.velocity` | the actual velocity | by friction and by `VelocityForArrow` | yes: the engine moves the bot by it later in the frame |
| `new_velocity` | the velocity of the simulation | copied from `self.velocity` at the start of `AvoidHazards`, then changed freely | no |

*`oldvelocity_` and `new_velocity` are globals that serve one bot after another; `self.velocity` is a field of the bot being processed. `.oldvelocity`, without the final underscore, is another thing: the velocity just before the engine's move ([Table 7.2](07-moving-like-a-player.md#table-7-2b)).*

`AvoidHazards` can bend `new_velocity` along a wall, clear its downward part or add a jump to it, and the bot itself has not moved or sped up at all. A simulated jump that ends badly has cost the bot nothing.

### How a prediction becomes real {#commit}

The simulation's result reaches the bot in only two ways.

- **A button.** `AvoidHazards` presses `.button2`. The jump speed that it added to `new_velocity` is not copied. The pre-think pass sees the button and adds its own 270 units per second to `self.velocity` ([§7.7](07-moving-like-a-player.md#sec-7-7)).
- **A key.** `NewVelocityForArrow` takes a new key, puts `oldvelocity_` back into `self.velocity`, and lets `VelocityForArrow` apply the new key in place of the old one ([§8.4](#sec-8-4)).

If neither happens, `self.velocity` stays as the route's key left it, whatever the simulation found.

### What the rest of the frame uses {#after-check}

What `AvoidHazards` leaves in `.velocity`, `.arrow`, `.button2`, `.arrow_time` and `.arrow_time2` is what the rest of the frame uses (`botai.qc` 1734–1739). The think pass does not recompute the velocity, and while `.arrow_time` lies in the future it leaves the key alone ([§5.8](05-following-a-route.md#sec-5-8)). The pre-think pass hands `.button2` to the jump in `PlayerPreThink_apply`, and the engine moves the bot by `.velocity` ([§7.3](07-moving-like-a-player.md#sec-7-3)).

### Players are taken out of the world {#remove-obstacles}

Around the whole pass `FrameAI` makes the players non-solid. Before the loop, the block Field's comment calls `Remove_Obstacles for AvoidHazards` saves every client's `.solid` in `.oldsolid` and makes it `SOLID_NOT` (lines 1673–1680); after the loop `Restore_Obstacles` puts it back (1780–1787).

The box drops and traces of this chapter therefore meet the map, doors and other solid entities but no player: a bot neither stands on another player in its predictions nor takes one for a wall.

The engine's `findradius` skips non-solid entities (QW `pr_cmds.c` `PF_findradius` 781–782), so `CanJumpOver` makes the clients solid again for each landing-clearance `findradius` call and then removes them again ([§8.6](#sec-8-6)).

### The order of the decisions {#table-8-1}

[Figure 8.1](#f39) follows the grounded branch. Rounded teal boxes are Field's code, diamonds are decisions and square orange boxes are state changes (see the [diagram key](00-diagram-key.md)).

###### Figure 8.1 — Hazard decisions on the ground {#f39}

![Ledge jump, wall handling, water and speed checks, near and far floor probes, then crossing prediction or edge avoidance](/figures/f39_hazard_flow.svg)

*Conceptual flow from `botthink.qc` 36–180. The near probe may be retried after a wall collision; a fall no worse than the current spot returns without action. In air, probes run 32 then 16 units ahead, and the current arc is tested without adding a jump.*

## 8.2 What the check reads and writes {#sec-8-2}

The tables here are for looking things up. Most of this state is global scratch that lives only for one bot's turn in the pass. In QuakeC, `self` is the entity currently being processed; a field such as `self.velocity` belongs to that entity, whereas `new_velocity` is a shared temporary. The hazard code is the same text in both builds, and [§C.13](appendix-c-function-index.md#sec-c-13) lists its functions with their lines and callers.

[Table 8.2](#table-8-2) holds the velocities and the route.

###### Table 8.2 — Velocities, route and contact {#table-8-2}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.velocity` | vector field, units/s | the velocity the engine will move the bot by | `VelocityForArrow`; `NewVelocityForArrow` 25 | `AvoidHazards` 38; the engine |
| `oldvelocity_` | global vector, units/s | the velocity after friction, before this frame's key | `FrameAI` 1736; `AvoidEdge` 223 (lava cheat) | `AvoidHazards` 70, 76; `NewVelocityForArrow` 25; `AvoidEdge` 217 |
| `new_velocity` | global vector, units/s | the velocity the prediction assumes | `AvoidHazards` 38, 95, 120, 134, 157; `RunAlongEdge` 245 | the probes and `CanJumpOver` |
| `.path_state` | float field, bits | the description of the link being followed | `frogbot_marker_touch` ([§5.7](05-following-a-route.md#sec-5-7)) | `AvoidHazards` 40 |
| `.linked_marker` | entity field | the marker the bot is heading for | [Chapter 5](05-following-a-route.md) | `AvoidHazards` 45, 110–115 |
| `.flags` | float field, bits | `FL_ONGROUND`, `FL_WATERJUMP` | [Chapter 7](07-moving-like-a-player.md) | `AvoidHazards` 43, 67, 117; `CanJumpOver` 404 |
| `.waterlevel` | float field | water depth, 0 to 3 | pre-think pass; `FrogbotPostPhysics` ([§7.3](07-moving-like-a-player.md#sec-7-3)) | `AvoidHazards` 98 |
| `.obstruction_normal` | vector field | horizontal direction into a wall that stopped the bot | `obstruction` ([§7.8](07-moving-like-a-player.md#sec-7-8)) | `AvoidHazards` 63–95 |

*The step retry of [§7.8](07-moving-like-a-player.md#sec-7-8) uses the global `new_velocity` too, later in the frame and for another purpose.*

[Table 8.3](#table-8-2b) holds the keys, and the times until which they are held.

###### Table 8.3 — Controls and timing {#table-8-2b}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.arrow` | float field, key bits | the key | SetArrows; `NewVelocityForArrow` 24 | `NewVelocityForArrow` 21; `VelocityForArrow` |
| `best_arrow` | global, key bits | the key `BestArrowForDirection` proposes | `BestArrowForDirection` | `NewVelocityForArrow` 21; SetArrows |
| `.arrow_time` | float field, time | until when a hazard's key is held | `NewVelocityForArrow` 23 | `AvoidHazards` 65; SetArrows 1924 |
| `.arrow_time2` | float field, time | until when an edge suspends jumps and air turning | `AvoidEdge` 228; `RunAlongEdge` 275 | `AvoidHazards` 42, 151; `RunAlongEdge` 240; `VelocityForArrow` 89; SetArrows 1926 |
| `.button2` | float field | the jump button | released by `FrameAI` 1687; pressed at `AvoidHazards` 57, 160 | `PlayerPreThink_apply` |
| `turning_speed` | global, degrees/s | this frame's air-turning rate on a `DIFFICULT` link | `VelocityForArrow` 78, 105 | `CanJumpOver` 439–446 |

[Table 8.4](#table-8-2c) holds the probe's parameters and its helpers.

###### Table 8.4 — Probe helpers and options {#table-8-2c}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `testplace` | global vector | the point to test | `AvoidHazards`; `CanJumpOver` | `FallSpot`; `TestTopBlock`, `TestBottomBlock` |
| `fall` | global | the probe's answer | `FallSpot` | `AvoidHazards`; `CanJumpOver`; `RunAlongEdge` 242 |
| `fallheight` | global, height | the level below which a floor counts as a fall | `AvoidHazards` 108, 114 | `FallSpot`; `CanJumpOver` 354 |
| `current_fallspot` | global | the probe's answer for the place where the bot is, the standard a landing must meet | `AvoidHazards` 153, 198; `RunAlongEdge` 242 | `CanJumpOver` 395 |
| `new_origin` | global vector | where the simulated flight starts | `AvoidHazards` 154, 175, 184 | `CanJumpOver` 349 |
| `last_clear_point` | global vector | the last point at which the box was free | `AvoidHazards` 122; `CanJumpOver` 349, 398 | `CanJumpOver`; `TestTopBlock`, `TestBottomBlock` |
| `dropper`, `platform` | global entities | a helper with a player's box, and a 32 × 32 slab one unit thick | `InitParameters` (`botimp.qc` 124–134) | `FallSpot` |
| `.T` | float field, bits | `UNREACHABLE` on every client and on some markers | `ClientConnect_apply` (`client.qc` 1553); the waypoint file | `CanJumpOver` 418 |
| `.solid`, `.oldsolid` | float fields | the clients' solidity, saved and restored | `FrameAI` 1677–1678, 1785; `CanJumpOver` 411, 430 | the engine's traces; `CanJumpOver` and `FrameAI` when they restore it |
| `game_lava_cheat` | global | the server's `lavacheat` option | `botimp.qc` 80 | `AvoidEdge` 222 |

## 8.3 Jumps written into the map: `JUMP_LEDGE` {#sec-8-3}

The first thing `AvoidHazards` does is read the map's description of the link the bot is following. If the link is marked as a ledge jump, one question is left: is the ledge low enough yet?

```text
if the link has JUMP_LEDGE, no edge holds the key and the bot is on the ground:
    rise = height of the next marker above the bot
    if the rise is more than a step (18) and a jump would reach that high:
        press jump; nothing else to check this frame
```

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

`.path_state` holds the description of the chosen link, copied there when the bot touched the link's start ([§5.7](05-following-a-route.md#sec-5-7)). If it has `JUMP_LEDGE`, the bot is on the ground and `.arrow_time2` has passed, the code measures how far the linked marker's point lies above the bot's origin.

A rise of 18 units or less fails this jump test: the step retry may climb it ([§7.8](07-moving-like-a-player.md#sec-7-8)). We infer that 18 is the engine's step height, `STEPSIZE`, which is 18 in id's source; `HIGH_ENOUGH` uses the same number ([§5.5](05-following-a-route.md#sec-5-5)).

### How high a jump reaches {#apex-test}

Above 18 units the code compares the rise $\Delta z$ with $(v_z + 270)^2 \times 0.000625$. 270 is `JUMPSPEED`, the vertical speed a jump adds (`defs.qc` 1457), and Field's comment gives $0.000625 = 0.5 / \texttt{sv\_gravity}$. So the test is

$$
\frac{(v_z + 270)^2}{2g} \ge \Delta z ,
$$

with $g = 800$ units per second squared: the ideal ballistic apex would reach the marker's height, assuming the summed vertical speed is upward. From rest the limit is $270^2 / 1600 = 45.5625$ units. An upward $v_z$, on a rising plat or slope, raises it. The test is exact only at gravity 800, which `CheckParameters` enforces every second ([§7.7](07-moving-like-a-player.md#sec-7-7)).

If the test passes the bot presses `.button2` and `AvoidHazards` returns, so nothing else is predicted this frame. Nothing tests horizontal distance, so the jump starts on the first frame on which the apex would just reach the marker's height, wherever the bot is. Lines 49–51 compute a horizontal normal to the offset that nothing in the function reads.

### What the mark can and cannot do {#ledge-window}

The jump window is therefore a remaining rise between 18 and 45.5625 units at rest. A `JUMP_LEDGE` link that rises more than that must be climbed partly by other means, steps, a slope or a plat, until what remains falls into the window.

A link up a ledge without the bit has no dedicated upward-jump trigger; the fall branch can still request a jump if a hazard is predicted ([§8.5](#sec-8-5)). The bit is on 4, 6 and 3 links of dm4, dm6 and ztndm3 ([Table B.2](appendix-b-waypoint-format.md#table-b-2)). The decisive branch reads a flag that Field placed by hand on individual links: map data.

### On a marked link, no wall handling {#ledge-no-wall}

One detail of control flow matters on these links. The ledge test is an `if` followed by an `else if`. While the link has `JUMP_LEDGE`, the wall branch of [§8.4](#sec-8-4) is skipped even on frames that press nothing, so a bot pressed against the face of the ledge keeps its key and leaves the climbing to the step retry. When no jump is pressed, the function continues to the fall prediction.

## 8.4 Against a wall: a new key and a 0.15-second hold {#sec-8-4}

When the link has no `JUMP_LEDGE` and [Chapter 7](07-moving-like-a-player.md)'s `obstruction` found a wall after the last move (`.obstruction_normal` non-zero), lines 63–96 run. The idea is to slide along the wall if there is a way to slide, and to back off if there is not:

```text
if a wall stopped the bot and no hazard's key is being held:
    in a water jump: leave everything alone and return
    if the bot was moving at 32 units per second or less:
        wanted = velocity without its part into the wall
        nothing left:         wanted = straight away from the wall
        no horizontal speed:  reverse wanted, half of the time
        otherwise:            wanted = its direction + the present direction
        take the key nearest to wanted
in the simulation, remove the part into the wall
```

"The bot was moving" means `oldvelocity_`, its speed before this frame's key: at most 32 units per second says that the wall has nearly stopped it. The random reversal is for a bot that is "maybe stuck in a corner", Field's comment.

`BestArrowForDirection` turns the wanted direction into the nearest of the eight keys relative to the view ([§5.8](05-following-a-route.md#sec-5-8)), and `NewVelocityForArrow` applies it. The last line of the outline is line 95. It runs even while a key is held, so the prediction that follows assumes the bot slides along the wall.

### Taking the new key at once {#new-key}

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

If the proposed key differs from the current one, `NewVelocityForArrow` takes it, undoes this frame's acceleration by restoring `oldvelocity_`, and runs `VelocityForArrow` again, so the new key acts in this frame. The key change can also overwrite shared prediction scratch (including `turning_speed` and `dir_forward`).

It also sets `.arrow_time` 0.15 seconds ahead. Until then SetArrows in the think pass does not change `.arrow` ([§5.8](05-following-a-route.md#sec-5-8)), and this wall branch does not choose again. If the proposed key is the current key, nothing changes, not even the hold.

## 8.5 Probing the floor ahead: `FallSpot` {#sec-8-5}

Out of water and in motion, the rest of `AvoidHazards` asks whether the bot is about to fall. It answers by dropping a box the size of a player at a point ahead and seeing where it lands.

### Where the probes go {#probe-places}

On the ground there are two probes. Both start 18 units above the bot's origin, so that a stair riser of up to 18 units ahead lies below them. The near one is 16 units ahead along `new_velocity`. If that spot is safe, the far one goes 16 units farther.

[Figure 8.2](#f46) shows them from the side, each at the moment when it first finds nothing beneath it.

###### Figure 8.2 — Two probes at an edge {#f46}

![Two side views of a bot on a floor that ends at an edge. On the left the bot's origin is 16 units before the edge; a dashed box 32 units ahead and 18 units up has its rear face over the edge and drops past a line 36 units below the floor. On the right the bot's origin is exactly at the edge, half its box overhangs, and the dashed box 16 units ahead has just cleared the edge.](/figures/f46_probe_side_view.svg)

*Side view, an exact construction from `botthink.qc` 108–170 and the player's box, for a straight approach along a map axis to a straight edge. A box that comes to rest below the gray line reports a fall, unless the next marker is lower still.*

The bot notices an edge late, because the probe is a box and not a point. Walking straight at an edge along one of the map's axes, the box 16 units ahead loses all support only when its rear face has passed the edge, that is when the bot's origin has reached it. The 32-unit probe sees the edge 16 units earlier. At 320 units per second, 16 units is 0.05 seconds, one or two frames. Approached at an angle, the square box keeps its support a little longer.

### How deep is a fall? {#fall-depth}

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

Nothing is predicted in water (`.waterlevel` non-zero) or when the bot has no horizontal velocity. On the ground, any downward speed is cleared from the simulation before the probe is placed.

`fallheight` is the level below which a floor counts as a fall: 36 units below the bot's origin, or 36 units below the linked marker's point if that is lower, so a route that leads down permits the drop to its next marker. The 36 equals twice the step height, the depth to which the engine's monster step lets a walker step down ([§7.8](07-moving-like-a-player.md#sec-7-8)); we cannot tell whether that is why Field chose it.

### One drop: `FallSpot` {#table-8-functions-5}

`FallSpot` reports what lies below a point. It moves the helper entity `dropper`, which has a player's box (32 × 32 units, from 24 below the origin to 32 above; `botimp.qc` 124–125), to `testplace` and calls the builtin `droptofloor`. That sweeps the box down at most 256 units and sets it on the first solid surface (QW `pr_cmds.c` `PF_droptofloor` 1013–1036).

After a successful drop, `pointcontents` 24 units below the landed origin, at the bottom of the box, decides between lava and a floor. [Table 8.5](#table-8-3) gives the four possible answers.

###### Table 8.5 — What `FallSpot` reports {#table-8-3}

| Value | Name | When |
|---:|---|---|
| 0 | `FALL_FALSE` | the box lands no lower than `fallheight`, and not in lava |
| 1 | `FALL_BLOCKED` | the box does not fit at the point: a wall, or a step higher than the probe's lift |
| 2 | `FALL_LAND` | the box lands lower than `fallheight`, not in lava |
| 3 | `FALL_DEATH` | the box lands in lava, or finds no floor within 512 units below the point |

*Values from `defs.qc` 1505–1508. The code compares them by size, so a larger value is a worse place to be.*

### The temporary platform {#platform-trick}

A failed drop has two very different causes, and the builtin does not say which. Either nothing solid lies within 256 units, a deep pit, or the box started inside a wall and could not move at all. One is the worst hazard there is; the other is only a wall.

The Frogbot tells them apart with a trick. It puts a floor under the box itself and drops again:

```text
drop the box from the point
if it failed:
    put a thin solid slab just under the box's feet
    drop the box again
    take the slab away
    if the box landed on the slab:  it was free, so the floor is far below
        start again 256 units lower and drop once more
        if that fails too: FALL_DEATH
    if it still failed:             it is stuck in something solid
        FALL_BLOCKED
```

The slab is the entity `platform`, 32 × 32 units and one unit thick, made solid one unit below the box's feet and non-solid again right after the test. The third drop covers the next 256 units, and if it also fails the answer is `FALL_DEATH`, "too far to fall".

### What the probe cannot see {#probe-limits}

Three consequences follow from the probe's design.

- Lava is the only liquid it tests; slime and water count only by their depth.
- A drop of more than 512 units counts as death whatever lies at its bottom.
- Because the probe is a player's box, an ideal straight, level, axis-aligned gap narrower than 32 units can retain box support throughout; this is a geometric derivation, not a measured crossing limit.

### If a wall is in the way {#blocked-probe}

If the probe ahead is blocked, `TestTopBlock` sweeps four lines, one from each corner of the box at 32 units above the probe's start, toward the same corner over the probe. It keeps the nearest wall it meets (a surface whose normal does not point up). The probe then slides along that wall for the rest of its 16 units before `FallSpot` runs again (lines 126–142).

### Deciding on the near probe {#near-decision}

A fall ahead is not yet a reason to act. The bot may already be standing somewhere as bad, and it may be able to cross.

```text
if the near spot is a fall, or worse:
    if it is no worse than where the bot is now: do nothing
    unless an edge holds the key:
        if running off lands somewhere safe: carry on
        if jumping lands somewhere safe:     press jump
    otherwise turn back
```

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

If the spot 16 units ahead is a fall or worse, `FallSpot` is run at the bot's own position, and the code acts only if the spot ahead is worse than this one. A bot that already stands where the probe reports a fall therefore reacts only to something worse, such as lava.

Then, unless an edge holds the key, it tries `CanJumpOver` twice from its origin. The first try uses the current velocity, as if running off the edge; if that arc comes over safe ground, the function returns and the bot simply runs on. The second adds `JUMPSPEED` to the vertical velocity; if that arc comes over safe ground, the bot presses jump. If neither works, or while `.arrow_time2` holds, `AvoidEdge` turns the bot back ([§8.7](#sec-8-7)).

### Deciding on the far probe {#far-decision}

If the spot 16 units ahead is safe, the second probe goes 16 units farther (lines 170–180). If that spot is a fall worse than here, `RunAlongEdge` runs with `new_origin` at the second probe's point minus its 18-unit lift (not necessarily at the bot's height if vertical velocity or a wall slide changes the probe).

### In the air {#air-probes}

In the air (lines 182–206) the probes have no lift and run in another order: 32 units ahead, then the bot's own position, then 16 units ahead. If the 32-unit spot is worse than both the spot below the bot and the 16-unit spot, `CanJumpOver` continues the bot's present arc. If that arc does not come over safe ground, `AvoidEdge` reverses the key, which in the air changes the velocity only within the air rule ([§7.5](07-moving-like-a-player.md#sec-7-5)).

## 8.6 Jumps the bot works out: `CanJumpOver` {#sec-8-6}

`CanJumpOver` answers one question: if the bot moves from `new_origin` with `new_velocity` under gravity alone, does it come over ground as safe as the ground under it now?

### Flying the arc in steps {#table-8-functions-6}

It answers by flying. The code moves an imaginary bot forward a short step at a time, drops the probe at each point, and stops at the first point over good ground.

```text
start at new_origin with new_velocity
repeat, at most 20 times, while the last free point is not below fallheight:
    advance one step along the arc
    ask FallSpot what lies below
    if the box is blocked:
        slide the step along the wall and ask again
    if it is still blocked:
        on the first step, or if the step is already short:  answer no
        otherwise try again from the last free point with a shorter step
    else if the ground below is worse than under the bot now:
        still over the gap: accept the point, let gravity act, go on
    else:
        a landing: answer yes, if nobody stands too close    (below)
    if the bot is turning in the air, turn the arc as well
ran out of steps, or fell too low:  answer no
```

The simulation finds *ground*; whether it may *land* there is a separate test, which has [its own section](#landing-clearance).

*From `botutil.qc`, `CanJumpOver()` (Field's code), the step loop.*

```c
float() CanJumpOver =
{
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

A point over ground worse than the bot's present spot, `current_fallspot`, is accepted as part of the flight, and the simulation goes on. The first point over ground no worse than the present spot is the landing, and the answer is *yes*, subject to the clearance test.

### Why 12800, 9600 and 800 {#midpoint}

All three literals follow from gravity 800. The flight is simulated in steps of 32 horizontal units. At horizontal speed $v_h$ one step lasts $\Delta t = 32 / v_h$ seconds.

To move each point exactly under gravity, the vertical velocity used for a step is the one at its middle, $v_z - g\,\Delta t / 2$. For the first step that is $v_z - 12800 / v_h$, because $800 \times 16 = 12800$, as the comment says; after each step it drops by $g\,\Delta t = 800 \times 32 / v_h$. When the step is refined to 8 units, adding $9600 / v_h$, with $9600 = 800 \times 12$, moves the velocity from the middle of a 32-unit step to the middle of an 8-unit one.

With constant horizontal speed and no collision correction, the midpoint velocity gives exact vertical samples of the ideal constant-gravity parabola. A wall slide changes the speed and velocity, so this exactness does not extend to that case.

### How far it looks {#flight-reach}

[Figure 8.3](#f40) separates the continuous ideal arc from the discrete places at which the code actually asks about the floor. A dot is a candidate box origin, not a landing: the floor below it must still pass the classification and clearance tests.

###### Figure 8.3 — Two ideal flights sampled every 32 units {#f40}

![Run-off samples descend immediately, while jump samples rise and then descend; both terminate after crossing the minus 36 height threshold](/figures/f40_flight_samples.svg)

*Analytical prediction from `CanJumpOver`, `botutil.qc` 348–356, 394–398, with initial horizontal speed 320 units/s, vertical speed zero before the optional 270-unit/s jump, gravity 800 units/s², and no collision, turning or accepted landing. The loop can test one sample below the threshold because it checks the previous point.*

From an edge at 320 units per second on flat ground, running off drops 36 units in 0.3 seconds, 96 units ahead, so the points can reach 128 units. A jump rises 45.6 units and comes back to 36 below the start after 0.79 seconds, about 252 units ahead, so the points can reach 256 units. The limit of 20 steps, 640 units, does not bind at running speed.

These are maximum sample distances for the ideal near-probe example, not maximum crossable gaps; marker height and UNREACHABLE markers also influence acceptance.

### If the arc hits a wall {#blocked-arc}

If the box does not fit at a point, the omitted lines slide the step along the wall found by `TestTopBlock` and `TestBottomBlock`, four corner lines at the top of the box and four at its bottom (the bottom ones also accept floors and slopes), and probe again. If the point is still blocked, the step is refined once to 8 units from the last clear point. A second block, or a block on the very first step, ends the simulation with *no*.

### If the bot is turning in the air {#turning-arc}

If `VelocityForArrow` is turning the bot in the air on a `DIFFICULT` link this frame, each iteration also rotates the predicted velocity by `turning_speed` × Δt degrees. `VelocityForArrow` can set that rate even on the ground; this is a prediction, not an exact replay of future air acceleration ([§7.6](07-moving-like-a-player.md#sec-7-6)).

### Is the landing clear? The 84-unit test {#landing-clearance}

Safe ground is not enough. A bot on the ground also refuses a landing where it might come down on somebody (lines 404–433):

```text
make the clients solid again, so that they can be found
if anything marked UNREACHABLE has its center within 84 units of the point:
    refuse the landing: answer no
make the clients non-solid
```

Two kinds of entity carry the mark. Every client gets it when it connects ("don't jump onto/at other clients", `client.qc` 1553), and the waypoint files give it to 20 markers on dm4 and 3 on dm6 ([§B.6](appendix-b-waypoint-format.md#sec-b-6)). The clients must be solid for the call because the engine's `findradius` skips non-solid entities.

A refusal ends the simulation. The code does not go on to look for a second landing farther along the arc.

### The bot stands in its own way {#self-rejection}

The bot is a client too. Field's comment says the test "includes clients and self", and it does: a landing within 84 units of the bot's own center is refused.

[Table 8.6](#table-8-self) shows what that means for a bot at an edge. It gives the distance from the bot's center to the first three points of each simulated flight.

###### Table 8.6 — The first points of a flight and the bot's own 84 units {#table-8-self}

| Point | Units ahead | Distance, running off | Distance, jumping | A landing here is |
|---:|---:|---:|---:|---|
| 1 | 32 | 33 | 37 | refused |
| 2 | 64 | 67 | 72 | refused |
| 3 | 96 | 104 | 104 | not refused on the bot's account |

*Calculated for 320 units per second from the bot's origin, with no vertical speed at the start and no wall. Distances run to the box center, 4 units above the origin, and are rounded.*

Thus, in a straight, level, unobstructed near-probe simulation, if both attempts first find acceptable ground at one of the first two points, both reject it and the bot turns back. A far edge within about 80 units of the origin can supply support at the second sample (64 + 16); this is not a universal gap-width limit or a measured player crossing result.

So a bot can refuse a short gap for no better reason than that it is standing next to it. Why its own position counts cannot be recovered, and we have not looked for such gaps on the routes of the three maps.

## 8.7 Turning back and running along the edge {#sec-8-7}

### Turning back: `AvoidEdge` {#table-8-functions-7}

When a fall cannot be crossed, `AvoidEdge` sends the bot back. It takes the key nearest to the reverse of the way the bot was going, and holds it.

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

The direction is the horizontal part of `oldvelocity_`, the velocity before this frame's key, and the new key is the one nearest to its reverse. `NewVelocityForArrow` applies the key in this frame and holds it for 0.15 seconds, and `.arrow_time2` copies the hold.

While `.arrow_time2` holds, `JUMP_LEDGE` jumps, ground jump simulations and the air turning of [§7.6](07-moving-like-a-player.md#sec-7-6) are suspended, and SetArrows marks the link `DIFFICULT` and may give it up ([§5.8](05-following-a-route.md#sec-5-8)). If the reverse key was already pressed, `.arrow_time` is not renewed and `.arrow_time2` copies a time that may already have passed.

### Can it stop in time? {#stopping}

By the friction and acceleration rules of [Chapter 7](07-moving-like-a-player.md#sec-7-4), a bot running at 320 units per second on flat ground that reverses its key at the default settings stops within about 8 units at a frame time of 0.03 seconds, and within 5 to 11 units for frame times from 0.05 to 0.0125 seconds.

That is less than the 16 units by which a player's box can overhang an edge, but the 16-unit probe fires only once the origin has reached the edge, perhaps a frame's movement beyond it; the 32-unit probe and `RunAlongEdge` give the bot 16 units more. We have not run either case.

### With `lavacheat` {#lavacheat}

With the server option `lavacheat`, `AvoidEdge` first zeroes the horizontal part of `oldvelocity_`. When the key changes, `NewVelocityForArrow` then starts from a standstill: the bot discards its previous horizontal speed and accelerates the other way, which no player can do.

Field's readme describes the option as "Toggles whether the Frogbots will cheat in their avoidance of lava and cliffs". It is off by default, and the book records it as a server option, outside the five classes.

### Running along the edge: `RunAlongEdge` {#run-along}

`RunAlongEdge` (lines 238–276) handles a fall 32 units ahead. There is still room to do better than turn back:

```text
unless an edge holds the key:
    if running or jumping from the far point lands safely: change nothing
find the edge: trace a line back toward the bot, just below its feet
if no edge is found, or it does not face the way the bot is going:
    turn back (AvoidEdge)
otherwise:
    mirror the direction in the edge, and take the nearest key
    if heading nearly straight at the edge: hold the key against jumps too
```

*Crossing.* The two flights start from the second probe's point minus the 18-unit lift, running and then jumping. Unlike `AvoidHazards` it presses nothing in either case, so a crossable gap 32 units ahead leaves the bot running, and a later near-probe check may decide whether to jump. Whether that deferral is meant, the code does not say.

*Finding the edge.* The trace runs 24.1 units below the origin, a tenth of a unit below the feet, from 32 units ahead back to 16 units behind. The line starts over the drop and meets the side of the floor the bot stands on; the horizontal part of that surface's normal, $\mathbf{n}$, points out over the drop. If the line meets nothing, or $\mathbf{n}$ points against the motion $\mathbf{d}$, the bot turns back with `AvoidEdge`.

*Mirroring.* Otherwise the direction becomes $\mathbf{d}' = \mathbf{d} - 2(\mathbf{n}\cdot\mathbf{d})\,\mathbf{n}$: the part along the edge is kept and the part toward the drop reversed. Head-on that is a reversal; at a glancing angle the bot turns to run along the edge. If $\mathbf{n}\cdot\mathbf{d} > 0.5$, a heading within 60 degrees of head-on, the hold is copied into `.arrow_time2` as in `AvoidEdge`.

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

*Counted from `AvoidHazards`, `FallSpot`, `TestTopBlock`, `TestBottomBlock`, `CanJumpOver` and `RunAlongEdge`. Counts, not measurements.*

### How the edge row and the bounds are counted {#cost-counting}

A drop costs one, two or three `droptofloor` calls, two when the box is stuck and three when the floor is more than 256 units down. The edge row assumes two initial probes and the unobstructed run-off and jump simulations of [§8.6](#sec-8-6), 4 and 8 points, neither finding acceptable ground.

For loose upper bounds, allow four preliminary `FallSpot` calls, then 40 iterations with a blocked first drop (two calls) and a retry (up to three calls), plus four initial and 320 simulation corner traces and one edge trace. Each preliminary probe or simulation iteration can use at most one contents test; each simulation can call `findradius` once before returning, including on rejection. These independent bounds need not be attainable together.

### What that amounts to

On open floor the price is two box drops and two contents tests per bot per frame. Only an edge makes it climb, and then for the frames on which the bot is at the edge.

We infer that Field drops a helper entity because `droptofloor` and `walkmove` were the only builtins in the QuakeC of his time that sweep a player-sized box; `traceline` sweeps a point.

## 8.9 The dm6 duel: the jump onto m57 {#sec-8-9}

In the order of the game, this is the earliest of the duel's movements. The bot is still at m121, before the run along m57 → m122 that [§7.10](07-moving-like-a-player.md#sec-7-10) describes and before the shot in [§6.10](06-looking-and-firing.md#sec-6-10). We now look at the check that made it jump.

### Waiting for the ledge to come within reach

On the link from marker m121 to m57 the description is 3204, `DIFFICULT` + `WAIT_GROUND` + `JUMP_LEDGE` + `LOOKAHEAD`, and m57's point lies 96 units above m121's ([Table 2.7](02-the-waypoint-graph.md#table-2-7)). On every frame of this link, `AvoidHazards` tests the ledge jump first.

At m121, assuming zero vertical speed, the rise is 96 units, more than twice what a standing jump reaches, so nothing is pressed, the wall branch is skipped, and the fall prediction runs; under the example's assumption that the way up has no drop, it finds none.

With zero vertical speed at the trigger, the bot must gain at least 50.4375 units before the ledge jump: by the step retry if the way up is stairs ([§7.8](07-moving-like-a-player.md#sec-7-8)), by its own motion if it is a slope. On the first frame on which the remaining rise is at most 45.5625 units, more if the floor is carrying the bot upward, the bot presses jump. [§7.10](07-moving-like-a-player.md#sec-7-10) follows the jump through the engine and the landing.

### Does the jump need the step retry?

[Chapter 7](07-moving-like-a-player.md)'s step retry lifts a bot in the air onto any lip within 18 units of its feet. The jump test does not count on it: it checks only the ideal apex height, not actual clearance or landing, and a bot that meets the lip near its apex lands without help.

But the jump starts on the first frame on which the apex suffices, with no test of horizontal distance, so at the apex the feet clear the lip by only $45.5625 - \Delta z$ units, little when the remaining rise is near the limit, and the bot may meet the face of the ledge before or after its apex. Then the step retry may lift it if its feet are within 18 units of the lip and the retry succeeds, which widens the window from 45.5625 to about 63.5 units of rise at the moment of contact.

We infer that the retry is the margin that makes early and late ledge jumps land. Whether this jump meets the face at all depends on geometry the example does not know, so the code cannot settle whether m121 → m57 relies on it.

## 8.10 What hazard avoidance depends on {#sec-8-10}

[Table 8.8](#table-8-5) gives the numbers that were tuned by hand, and [Table 8.9](#table-8-6) sorts every decisive input by where it comes from.

###### Table 8.8 — Tuned constants of hazard avoidance {#table-8-5}

| Where | Constant | Value | Unit |
|---|---|---|---|
| `AvoidHazards` 123, 133, 138, 170, 185, 194 | probe distances ahead | 16 and 32 | units |
| `AvoidHazards` 108, 112 | fall depth | 36 | units |
| `NewVelocityForArrow` 23; `AvoidEdge` 228; `RunAlongEdge` 275 | hold of a hazard's key, copied into the edge hold | 0.15 | s |
| `AvoidHazards` 70 | speed below which a wall has stopped the bot | 32 | units/s |
| `AvoidHazards` 79 | chance of reversing in a corner | 0.5 | |
| `CanJumpOver` 348, 390 | simulation step, refined step | 32, 8 | units |
| `CanJumpOver` 354 | most steps | 20 | |
| `CanJumpOver` 415 | landing clearance from any `UNREACHABLE` entity, the bot included | 84 | units |
| `RunAlongEdge` 274 | heading that also holds the edge | `n·d` > 0.5 | 60° |

*The fall depth equals twice the engine's step height. Field's comment on the clients' type gives the purpose of the clearance, "don't jump onto/at other clients", but not the distance.*

###### Table 8.9 — Decisive inputs of hazard avoidance {#table-8-6}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `AvoidHazards` 40 | `JUMP_LEDGE` on the link | map data | 4, 6, 3 links | the link's description |
| `AvoidHazards` 45, 112 | the linked marker's point: the rise to jump; the lowered fall depth | map data | marker coordinates and `.view_ofs_z` | the waypoint file |
| `CanJumpOver` 418 | `UNREACHABLE` markers near a landing | map data | 20, 3, 0 markers | the waypoint file; clients carry the type too |
| `AvoidHazards` 55 | apex test | derived constant | 0.000625 = 0.5 / 800 | comment; gravity forced to 800 |
| `AvoidHazards` 47, 122, 175 | rise needing a jump; the probe's lift | derived constant | 18 units | inferred: the engine's `STEPSIZE` |
| `CanJumpOver` 352, 391, 397 | gravity per simulation step | derived constant | 12800 = 800 × 16, 9600 = 800 × 12, 800 | comments |
| `FallSpot`; `TestTopBlock`; `TestBottomBlock`; `RunAlongEdge` 250 | box and offsets: corners ±16, top 32, feet 24, 24.1 | derived constant | units | the player's box `VEC_HULL_MIN`, `VEC_HULL_MAX` |
| `FallSpot` 189 | second drop from 256 units lower | derived constant | 256 units | the reach of the engine's `droptofloor` |
| all of [Table 8.8](#table-8-5) | the 9 rows | tuned constant | | |
| `AvoidHazards` 53, 157; `RunAlongEdge` 245 | jump speed | derived constant | 270 units/s | *counted in [Chapter 7](07-moving-like-a-player.md)* |
| `FallSpot` 176–215 | floor, wall or lava below a point | general logic | | the map's geometry through the engine |
| `AvoidHazards` 144–180, 187–205 | act only if the spot ahead is worse than here | general logic | | |
| `AvoidHazards` 63–96 | slide along a wall or back away | general logic | | |
| `CanJumpOver` 354–449 | the simulated flight, bent by `turning_speed` | general logic | | |
| `AvoidEdge`; `RunAlongEdge` 250–275 | reverse the key, or mirror it in the edge | general logic | | |
| `FrameAI` 1673–1680, 1780–1787 | players removed from the probes | general logic | | |
| `AvoidHazards` 67, 98, 104 | floor prediction skips water or zero horizontal speed; wall branch can return on a water jump | general logic | | |
| `AvoidEdge` 222–223 | `lavacheat` | server option | off | Field's readme |

*At default settings the table has 3 rows of map data, 9 tuned constants, 5 derived constants, no skill settings and 7 of general logic; 1 row is a server option, counted separately. The jump speed is counted in [Chapter 7](07-moving-like-a-player.md).*

No skill field is read directly here. Given identical inputs to the hazard check, the same branches apply at skill 0 and skill 200; earlier skill-dependent decisions may change those inputs.

The map enters through one link bit, the marker positions and the unreachable markers; the jumps the bot works out rest on its general simulation and on nine numbers Field chose.

## What this means in practice {#practical-meaning}

When a Frogbot jumps, ask which kind of jump it was. Up to a ledge, somebody marked the spot. Across a gap, the bot worked it out. So on a new map with waypoints but no ledge marks, it can still avoid lava and jump some gaps, but it will not climb a ledge that needs a jump.

The bot's own test has limits in both directions. It can refuse a gap that a player would cross, because it rejects any landing too close to where it already is. It can also accept a long drop, because it allows for one whenever the next waypoint is low. It checks for lava but not for slime. If a bot falls or refuses to jump, check the waypoints around the spot before you change the code.

If you write QuakeC and a Frogbot falls off a ledge, look in four places.

- *The probe.* It is a player's box 16 and 32 units ahead, so on a head-on approach the bot notices a straight edge only when its origin is at it or 16 units before.
- *The fall depth.* It is 36 units below the bot, or 36 units below its next marker if that is lower, so a marker placed low makes a deep drop acceptable.
- *The contents.* Only lava is a hazard by contents, so slime is crossed if it is shallow.
- *The turn-back.* It is a key, limited by friction and, in the air, by the air rule, unless `lavacheat` resets horizontal speed when the key changes.

If a bot refuses a crossing a player would make, look first at `CanJumpOver`'s 84-unit test, which counts the bot itself. If it will not climb a ledge, look for `JUMP_LEDGE` in the link's description and then at the height. From rest, the jump is pressed only when the remaining rise is greater than 18 and at most about 45.6 units.

The cost is small on open floor, two box drops and two contents tests per bot per frame, and can grow to dozens of drops at an edge. A port that moves bots as engine clients can keep the idea of this chapter, a simulation of the next moment with the player's own box, but must recompute it with its own velocity and frame order.

## 8.11 Other implementation details {#sec-8-11}

- `SHORT_HAZARD` (512) is read by no code outside the editor, here or anywhere else, although its name suggests this chapter ([§B.4](appendix-b-waypoint-format.md#sec-b-4)).
- `HIGH_ENOUGH` is read only by `EvalPath` ([§5.5](05-following-a-route.md#sec-5-5)).
- `NOT_JUMP_LEDGE` (`defs.qc` 1589), every bit except `JUMP_LEDGE`, is defined and never used.
- The commented-out lines in `CanJumpOver` (358–363) would show each simulated point as a player model; they are a debugging aid.
- `BestArrowForDirection` belongs to [Chapter 5](05-following-a-route.md#sec-5-8), and `VelocityForArrow` and `obstruction` to [Chapter 7](07-moving-like-a-player.md).

## 8.12 What changed in Frogbot 0.13 {#sec-8-12}

In 0.13, Field's later test version, hazard avoidance moves into a new file, `bothazd.qc`, together with the explosion alerts, and `AvoidHazards` more than doubles, from 172 lines to 368 (0.13 `bothazd.qc` 137–504; 54% similar by the project's comparison).

**The ledge jump** gains conditions: a bot moving at or below 100 units per second before the key jumps only within 80 horizontal units of the marker, a bot blocked by the ledge's face backs off after 0.15 seconds, and a jump adds `WAIT_GROUND` (142–199).

**The probe.** `FallSpot` gives way in hazard prediction to `FallSpotGround` and `FallSpotAir`; `PredictSpot` instead serves enemy prediction (0.13 `botutil.qc` 141, 181, 224). `RunAlongEdge` is gone as a function: its edge trace survives inline in `AvoidHazards` under a comment with its old name (415–441). `TestTopBlock` and `TestBottomBlock` are unchanged.

**No dodging on jumps.** `JUMP_LEDGE` now implies `NO_DODGE`: `TravelTime` adds it to every such link (0.13 `route_calc.qc` 186–187), a simulated crossing that succeeds sets it in `.path_state` (`bothazd.qc` 427, 436), and the dodge skips any link that has it (0.13 `botthink.qc` 169).

Today's bots descend from 0.13 ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)); we have not traced how much of this they keep.
