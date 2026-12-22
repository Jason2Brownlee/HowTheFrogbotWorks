---
title: "Chapter 1: One server frame for one bot"
weight: 10
---

*What does the server run for a Frogbot on one frame, and in what order?*

It moves the bot on its last decision, then lets it make a new one. Once per frame the server calls the mod's frame code, which goes through the list of players three times. The first time, it turns the direction key each bot is already holding into motion and checks for edges ahead. The second time, any bot whose turn has come thinks again, about five times a second, and on a separate clock each bot decides whether to press fire. The third time does the work a player needs just before moving, such as starting a jump.

The engine then moves the bot. One last piece of the bot's code finishes the frame: it deals with walls and steps, turns the view and fires the weapon.

All this is needed because the server does not treat a Frogbot as a connected player. To the engine it is an ordinary object in the level, moved by the rules for monsters, so the mod must do for it what the engine does for a person.

## 1.1 One frame at a glance {#sec-1-1}

The [Introduction](00-introduction.md#architecture) says what the parts of the bot are. This section says when they run. [Figure 1.1](#f01-frame-timeline) shows the order, and under each step the chapter that explains it. Two of its boxes belong to the engine. The other five are Field's code, and four of them run inside the single call the engine makes to `StartFrame`. The [diagram key](00-diagram-key.md) explains the shapes.

###### Figure 1.1 — One server frame for a Frogbot {#f01-frame-timeline}

![Timeline of one server frame: the engine starts the frame and calls StartFrame, which calls FrameAI for three passes (steer bots, think when due, bots' pre-think); the engine then moves every entity except the human players, and FrogbotPostPhysics runs the bots' post-think. Under each step is the chapter that explains it.](/figures/f01_frame_timeline.svg)

*Conceptual schematic of the QuakeWorld build, read from `world.qc`, `botai.qc` and `botphys.qc`. The engine's physics step moves every entity except the human players, whom QuakeWorld moves after it, as it reads their packets. The position of `FrogbotPostPhysics` after the bots' movement, and of the humans' moves after the whole pass, are read from id's engine source in [§1.4](#sec-1-4). Entities later in the entity table than `postphysics`, such as the waypoints and anything spawned during play, are run after it. Under each box is the chapter that explains that step.*

The labels name the functions that [Table 1.1](#table-1-1) lists with their files, callers and lineage. Lineage here uses four words throughout the book: *Field's code* for functions he wrote or rewrote, *id's code* for id Software's QuakeC kept unchanged, *id's code as modified by Field*, and *third-party code*. The labels come from a token-level comparison of every function with [id's QuakeC](00-introduction.md#versions); for a function Field replaced, the table says when id's lines survive inside it. Each later section gives a short table of its own functions in the same form. [Appendix C](appendix-c-function-index.md) lists every function the book names by file, with the same labels, and [§C.2](appendix-c-function-index.md#sec-c-2) says how they were measured and how far to trust them.

###### Table 1.1 — Functions that run every frame {#table-1-1}

| Function | File | Called by | Stage | Lineage |
|---|---|---|---|---|
| `StartFrame` | `world.qc` | the engine, once per frame | frame start | Field's code; replaces id's, keeping only the frame counter |
| `FrameAI` | `botai.qc` | `StartFrame` | frame start | Field's code |
| `PlayerPreThink_apply` | `client.qc` | `FrameAI`, third pass; `PlayerPreThink` for humans | frame start | Field's code; replaces id's `PlayerPreThink` |
| `FrogbotPostPhysics` | `botphys.qc` | the engine, as the think of the `postphysics` entity | after entity physics | Field's code |
| `PlayerPostThink_apply` | `client.qc` | `FrogbotPostPhysics`; `PlayerPostThink` for humans | after entity physics | Field's code; replaces id's `PlayerPostThink` |

*Lineage in this chapter's tables is the QuakeWorld build's label from the project's lineage comparison.*

### Three things called a think

The word *think* has three meanings in this book, and they are easy to confuse.

- An *entity's think* is the engine's own timer. Any entity can hold a function in `.think` and a time in `.nextthink`, and the engine calls the function when the time comes ([QuakeC primer](00-quakec-primer.md#callbacks)). Rockets, doors and `postphysics` use it. A living bot's decisions do not.
- The *bot's think*, or simply *the think*, is the bot's round of decisions. `FrameAI` runs it about five times a second, when `.frogbot_nextthink` says so. When a later chapter says "at the next think", it means this one.
- The *fire think* is a second, separate timer for the trigger, kept in `.fire_nextthink`.

## 1.2 A bot is an entity on the Frogbot's client list {#sec-1-2}

Two different collections of players exist while the game runs, and most of this chapter depends on keeping them apart.

**The engine's client slots.** Every object in the game is an *entity*, a record of fields such as `.origin`, `.velocity` and `.flags`. The engine keeps all of them in one table and reserves a block at its start for connected people. For an entity in that block it reads network input, runs player physics, and calls the QuakeC functions `PlayerPreThink` and `PlayerPostThink`.

**The Frogbot's client list.** Field's code keeps its own linked list, which begins at `first_client` and continues through each entity's `.next`. It holds people and bots alike. Every per-player loop in this chapter walks this list.

A bot is on the second list only. The engine gives it none of the services in the first paragraph, so the Frogbot's code has to supply each of them.

### The pool of bot entities

The bots' entities are made before anyone asks for a bot. When the map loads, `worldspawn` schedules `InitFrogbots` to run 0.2 seconds later, as the think of a helper entity called [`dropper`](00-quakec-primer.md#dropper). `InitFrogbots` does three things in order.

1. It spawns a pool of ordinary entities, one for each of `maxplayers`, the Frogbot's own count of player slots, and numbers their `.score_pos` from 0 upward.
2. It spawns one more entity, `postphysics`, whose think is `FrogbotPostPhysics`.
3. It loads the map's waypoints with `LoadMarkers`.

### From the pool into the game

`AddBot` takes an entity from the pool and turns it into a player. A human's add-bot command reaches it through `ImpulseCommands` and usually `AddBots` ([§1.7](#sec-1-7) follows the route). The server also calls it to bring back bots saved at the end of the previous level (`LoadFrogbot`, [§1.3](#sec-1-3)).

It refuses in three cases: while saved bots are still being read back and the request comes from a human, until the waypoints and their route times have finished loading (`markers_loaded`), and when `scoreboardsize`, the count of humans and bots together, has reached `maxplayers`.

Otherwise it counts the new bot in `numberofbots` and takes the pool entity `EntityAt(first_frogbot, maxplayers - numberofbots)`. The first bot gets the last pool entry, the next bot the one before. Bots therefore fill the scoreboard positions from the top while humans fill them from the bottom.

`AddBot` then sets `.flags` to `FL_FROGBOT` and the class name to `"frogbot"`, copies the requested name, colors and skill, and calls three functions in order: `ClientConnect_apply`, `SetAttribs` and `PutClientInServer`.

[Figure 1.2](#f02-bot-joins) draws this route, from the command that asks for a bot to the functions that place it, and [Table 1.2](#table-1-2) gives each function's file, callers and lineage. Notice that one call, `AddBot`, does all of it: the bot is on the client list, has its skill settings and stands on a spawn spot before the frame that added it is over.

###### Figure 1.2 — How a pool entity becomes a player {#f02-bot-joins}

![Call graph: ImpulseCommands, AddBots and LoadFrogbot call AddBot, which calls in order EntityAt, ClientConnect_apply (which calls Add_client, which calls AddToList), SetAttribs and PutClientInServer (which calls SelectSpawnPoint and NewItems). All are Field's code except SelectSpawnPoint, id's code as modified by Field.](/figures/f02_bot_joins.svg)

*Call graph of the QuakeWorld build, generated from the project's function inventory and checked against `botimp.qc`, `client.qc` and `lists.qc`. Calls that only print, save or name the bot (`SaveFrogbot`, `SetColorName`, `UpdateFrags`, `AddRandomBot`) are left out. `ImpulseCommands` runs inside a human's `PlayerPostThink`.*

###### Table 1.2 — Functions that load the pool and add a bot {#table-1-2}

| Function | File | Called by | Stage | Lineage |
|---|---|---|---|---|
| `worldspawn` | `world.qc` | the engine, at map load | load | id's code as modified by Field (contains CTF lines) |
| `InitFrogbots` | `lists.qc` | the engine, as `dropper`'s think 0.2 s after `worldspawn`, in both builds | load | Field's code |
| `AddBot` | `botimp.qc` | `ImpulseCommands`, `LoadFrogbot`, `AddBots` | connect | Field's code |
| `EntityAt` | `lists.qc` | `AddBot` | connect | Field's code |
| `ClientConnect_apply` | `client.qc` | `AddBot`; `ClientConnect` for humans | connect | Field's code (contains KasCam-marked lines) |
| `Add_client`, `AddToList` | `lists.qc` | `ClientConnect_apply`; `Add_client` | connect | Field's code |
| `SetAttribs` | `botimp.qc` | `AddBot`; `BecomeBot` (NetQuake) | connect | Field's code |
| `PutClientInServer` | `client.qc` | `AddBot`, `respawn`; the engine, after `ClientConnect`, for humans | spawn | Field's code; replaces id's, keeping id's spawn lines (spot, hull size, air, weapon, `th_die`, teleport fog) |
| `SelectSpawnPoint` | `client.qc` | `PutClientInServer` | spawn | id's code as modified by Field |
| `NewItems` | `client.qc` | `PutClientInServer`; `InitParameters`, on `dropper` | spawn | Field's code (contains CTF lines) |

*`thud_touch`, which `PutClientInServer` installs, is Field's code and is explained in [Chapter 7](07-moving-like-a-player.md) with the rest of the movement.*

`ClientConnect_apply` is the half of connection that humans and bots share. It prints the "entered the game" message, calls `Add_client`, gives the bot `.desire = goal_client` (or `goal_client6` when `deathmatch` is above 3), and sets `.T = UNREACHABLE`; [Chapter 4](04-choosing-a-goal.md) explains what those two fields mean to other bots that chase this one. `Add_client` sets `.client_` and `FL_CLIENT` and links the entity into the Frogbot's doubly linked list of players with `AddToList`, which inserts `self` at the head, before the old `first_client`. 

A bot appears on the scoreboard because the Frogbot's code writes its name, colors and frags to the clients with scoreboard messages that carry its `.score_pos` (`SetColorName`, `UpdateFrags`). Its controls are fields, not network input: `.arrow` for the direction keys, `.button2` for jump, `.button0_` for fire and `.v_angle` for the crosshair. The rest of this chapter shows where Field's code reads them.

### How many bots fit

The size of the pool is a count, and the two builds make that count at different moments. `InitParameters` walks every entity in use after the world entity, before the map's own entities spawn, when only the engine's client slots exist.

In NetQuake this happens at the start of `worldspawn`, so the pool matches the server's player limit. In QuakeWorld it happens in `StartFrame`, which the engine calls once before it loads the map. The count is then the engine's 32 client slots, whatever the server's own limit, and the cap `if (maxplayers > 24)` reduces it to 24 (`botimp.qc` 104–121).

So in QuakeWorld the pool, and the most players with which a bot can still be added, is 24. A human who joins a full server is not refused but displaces the newest bot ([§1.9](#sec-1-9)). We read this from Field's code and id's engine source; the servers of 1998 may have differed.

## 1.3 StartFrame sets the frame's numbers {#sec-1-3}

From `world.qc`, with the NetQuake branches and the housekeeping lines left out:

```c
void() StartFrame =
{
// [lines omitted]
#ifdef QUAKEWORLD
    real_frametime = time - old_time;
    old_time = time;
//    real_frametime = 0.0549254;
#endif // QUAKEWORLD

// [lines omitted]
    marker_time = (time >= next_marker_time);
    if (marker_time)
        next_marker_time = time + 0.1;
        
    sv_accelerate_frametime = sv_accelerate * real_frametime;
    mouse_friction = 5400 * real_frametime;
    sv_friction_frametime = sv_friction * real_frametime;
    inv_sv_friction_framtime = 1 - sv_friction_frametime;
    sv_friction_frametime_100 = sv_friction_frametime * 100;    // sv_stopspeed = 100

// [lines omitted]
    if (postphysics)
    {
        postphysics.nextthink = 0.001;    // ie. this frame

        if (load_frogbots)
            LoadFrogbot();

        FrameAI();
    }

    framecount = framecount + 1;
};
```

The QuakeWorld build measures its own frame time. `real_frametime` is the time since the previous call, in seconds; the NetQuake build simply copies the engine's `frametime`. From the commented-out constant 0.0549254 we infer that Field once tried a fixed value; the code does not say why he measures rather than reading `frametime` in QuakeWorld. Every rate in the bot's movement is multiplied by `real_frametime`, so this is the frame's length for everything that follows.

`marker_time` is true on the first frame at or after `next_marker_time`, which is then set 0.1 seconds ahead. It throttles waypoint touches: `marker_touch` (`marker.qc`) and the touch functions of items, doors, buttons, platforms and teleporters that double as waypoints only record which waypoint a player is near on frames where `marker_time` is true, so at most about ten times a second. The 0.1 is a tuned constant. No comment or readme gives the reason; we infer that it limits the cost of the many touch calls a server gets each frame.

The next five lines precompute products the movement code would otherwise repeat for every bot. `sv_accelerate_frametime` and `sv_friction_frametime` are the server's acceleration and friction settings multiplied by the frame time, the same products the engine's own player physics uses; [Chapter 7](07-moving-like-a-player.md) shows how `VelocityForArrow` and `DoFriction` use them. These are derived constants, because their values follow from the engine's rules and cvars.

The factor 100 in `sv_friction_frametime_100` is the engine's default `sv_stopspeed`, written in as a number, so a server that changes `sv_stopspeed` would not change the bot.

`mouse_friction` is different. It is 5400 degrees per second squared times the frame time, the rate at which the bot's emulated mouse loses turning speed, and it has no counterpart in the engine. The same 5400 is added to every nonzero turning acceleration in `FrameAI`'s mouse block, so that the friction is cancelled while the bot is turning. [Chapter 6](06-looking-and-firing.md) explains that mouse. The value 5400 is a tuned constant with no recoverable rationale.

`if (postphysics)` is the gate for the whole bot. It is false until `InitFrogbots` has run, 0.2 seconds into the level, and true afterwards on every map, supported or not. Inside it, `StartFrame` sets `postphysics.nextthink` to 0.001, a time that is already in the past, which makes the engine run `FrogbotPostPhysics` later in this same frame. Then, at the start of each level and until it has read back any bots saved at the end of the last one, it calls `LoadFrogbot`, and finally it calls `FrameAI`. `LoadMarkers` starts that reading when the waypoints have loaded, or at once on an unsupported map; `LoadFrogbot` then reads one saved value per frame, adds each saved bot with `AddBot`, and stops at the first empty save slot, and until it stops `AddBot` ignores any human's add-bot command.

Whether the map is supported is decided elsewhere. `LoadMarkers` sets `invalid_map` when `mapname` is not dm4, dm6 or ztndm3, and on such a map `markers_loaded` never becomes true, so `AddBot` refuses every bot and tells a human who asks that the map is not supported. That test reads map data: whether the progs was compiled with a waypoint file for the map's name. The three files are QuakeC (`map_dm4.qc`, `map_dm6.qc`, `map_ztndm3.qc`), and `LoadMarkers` compares `mapname` with their three names, so a new map needs its own file compiled in and a branch in `LoadMarkers`. Files published for 107 other maps can be added this way ([§B.9](appendix-b-waypoint-format.md#sec-b-9)).

## 1.4 FrameAI makes three passes over the players {#sec-1-4}

`FrameAI` is 686 lines long, and most of it is the bot's decision-making written inline, in blocks that Field names with comments. Its shape is three loops over the client list. In outline:

```text
for every player on the list:          pass 1
    if it is a living bot:
        turn its held key into velocity, then check for hazards
for every player on the list:          pass 2
    if its think is due:
        schedule the next one, then decide
    if it is a living bot:
        if its fire think is due, decide whether to press fire
for every player who is not a human:   pass 3
    prepare it for the engine's physics
```

The source has the same shape. From `botai.qc`:

```c
void() FrameAI =
{
// [lines omitted]
    self = first_client;
    while (self)
    {
        if (self.flags & FL_FROGBOT)
        {
// [lines omitted]
            if (self.takedamage)
            {
                oldvelocity_ = self.velocity;
                VelocityForArrow();
                AvoidHazards();
            }
        }
// [lines omitted]
        self = self.next;
    }
// [lines omitted]
    self = first_client;
    while (self)
    {
        if (time >= self.frogbot_nextthink)
        {
// [lines omitted]
            self.frogbot_nextthink = self.frogbot_nextthink + 0.19 + (0.02 * random());
            if (self.frogbot_nextthink <= time)
                self.frogbot_nextthink = time + 0.2;
// [lines omitted]
        }

        if (self.flags & FL_FROGBOT)
        {
            if (self.takedamage)
            {
                if (time >= self.fire_nextthink)
                {
// [lines omitted]
                    SetFireButton();
                }
// [lines omitted]
            }
            self.button0 = self.button0_;
        }
        self = self.next;
    }
// [lines omitted]
    self = first_client;
    while (self)
    {
        if (!(self.flags & FL_PLAYER))
        {
// [lines omitted]
            if (self.takedamage)
            {
                PlayerPreThink_apply();
// [lines omitted]
            }
// [lines omitted]
        }

        self = self.next;
    }
// [lines omitted]
};
```

[Table 1.3](#table-1-3), [Table 1.4](#table-1-4) and [Table 1.5](#table-1-5) list, pass by pass, every block this skeleton leaves out and the chapter that explains it.

### Pass 1: apply the previous movement decision {#pass-1}

For each bot the first pass releases the jump button and applies ground or water friction to its velocity. Then, if the bot can take damage, which here means it is alive, two functions follow. `VelocityForArrow` turns the `.arrow` the bot chose at its last think into a new velocity, as a player's acceleration would. `AvoidHazards` predicts where that velocity leads and may press jump or turn the bot away from an edge.

This pass therefore acts on the arrow chosen at the *previous* think. The chapters explain the choice before the motion, because the motion consumes the choice.

Before the loop every player on the list is made non-solid, and after it their solidity is restored, so that hazard tests see the level rather than other players (Field's comments call these blocks `Remove_Obstacles` and `Restore_Obstacles`).

###### Table 1.3 — Blocks of the first pass {#table-1-3}

| Block (Field's comment, or its content) | Lines in `botai.qc` | Explained in |
|---|---|---|
| `Remove_Obstacles` and `Restore_Obstacles` around the pass | 1673–1680, 1780–1787 | [Chapter 8](08-avoiding-hazards.md) |
| Ground and water friction, water jump (`DoFriction`) | 1689–1714 | [Chapter 7](07-moving-like-a-player.md) |
| `VelocityForArrow` | 1737 | [Chapter 7](07-moving-like-a-player.md) |
| `AvoidHazards` | 1738 | [Chapter 8](08-avoiding-hazards.md) |
| NetQuake friction and aim corrections (`DoubleFriction`, `game_qwphysics`, `game_qwaim`) | 1691–1696, 1715–1731, 1741–1775 | [Chapter 7](07-moving-like-a-player.md) |

*Line numbers here and in Tables 1.4 and 1.5 are those of the stored `botai.qc`.*

### Pass 2: make new decisions {#pass-2}

A player thinks when `time` reaches its `.frogbot_nextthink`. The next think is scheduled 0.19 + 0.02 × `random()` seconds after the scheduled time of this one, so thinks come every 0.19 to 0.21 seconds and average 0.2; if the schedule has fallen behind the clock, the next think is set 0.2 seconds from now instead. Because the interval is added to the old schedule rather than to the current time, a bot thinks five times a second on average even when frames are uneven.

Field's comment ("think every 0.19 to 0.21 seconds") restates the numbers; it gives no reason for them. The 0.19, the 0.02 and the 0.2 are tuned constants. We infer that the random spread keeps several bots from thinking on the same frame, but nothing in the code or the readme says so.

This pass is not only for bots. Every living player on the list, human or bot, relocates its nearest waypoint with `LocateMarker` once it has touched none for 5 seconds, and again on every think until a touch restarts the timer, and a human whose `AWARE_SURROUNDINGS` flag is set gets a new `BestEnemy` when its enemy time runs out. The full decision sequence runs only for bots, and only once the bot's `AWARE_SURROUNDINGS` flag is set.

A bot that has just spawned lacks the flag, so its first think does nothing but clear its look target, waypoint links and goal and set the flag ([§1.7](#sec-1-7)). A dead bot's think releases fire and presses jump with probability one half, which is how it asks to respawn ([§1.6](#sec-1-6)).

The trigger has its own schedule. We keep two terms apart. The *fire check* runs on every frame for every living bot, and asks only whether the fire think is due. The *fire decision* is what happens when it is due: `SetFireButton` decides whether to press or release fire, and `.fire_nextthink` moves ahead by the bot's `.firing_reflex`. That interval runs from 0.5 seconds at skill 0 to 0.1 at skill 100, so a skilled bot decides about the trigger more often than it thinks, and an unskilled one less often.

Between fire decisions the check lets go of the button unless the weapon fires continuously. The pass ends by copying `.button0_` into `.button0`, the field id's weapon code reads.

[Figure 1.3](#f03-think-pass) follows one player through the second pass on one frame. Notice that two things happen on every frame whether or not a think is due: the test at the top, and a living bot's fire check at the bottom.

###### Figure 1.3 — One player in the second pass of FrameAI {#f03-think-pass}

![Flow chart: if the player's think is due, schedule the next one 0.19 to 0.21 seconds later; a dead bot releases fire and presses jump with probability one half; a living player calls LocateMarker after five seconds without a touch; without AWARE_SURROUNDINGS the think resets look, route and goal and sets the flag; with it a bot runs SetEnemy through SelectWeapon and a human gets BestEnemy when due. On every frame a living bot then checks whether its fire think, due every .firing_reflex seconds, has come, and copies .button0_ to .button0.](/figures/f03_think_pass.svg)

*Flow of `botai.qc` 1796–2254, generated from and checked against the stored source. All of it is Field's code. For a human the first think only clears the goal and sets the flag, and only once the waypoints have loaded; a dead human's think does nothing. Weapon bookkeeping (`UpdateWeapons`), which runs right after the schedule on some thinks, is left out.*

###### Table 1.4 — Blocks of the second pass {#table-1-4}

| Block (Field's comment, or its content) | Lines in `botai.qc` | Explained in |
|---|---|---|
| Think schedule | 1796–1810 | this section |
| Weapon bookkeeping (`UpdateWeapons`) | 1812–1819 | [Chapter 4](04-choosing-a-goal.md) |
| Nearest waypoint after 5 s without a touch (`LocateMarker`) | 1823–1827 | [Chapter 5](05-following-a-route.md) |
| `SetEnemy` | 1846–1904 | [Chapter 3](03-noticing-an-enemy.md) |
| `SetGoalentity` (`UpdateGoal` when `.goal_refresh_time` has passed) | 1906–1911 | [Chapter 4](04-choosing-a-goal.md) |
| `SetPath` (`frogbot_marker_touch`) | 1913–1918 | [Chapter 5](05-following-a-route.md) |
| `SetArrows`, with dodging (`BestArrowForDirection`) | 1920–1997 | [Chapter 5](05-following-a-route.md) |
| `SetMouse` (`BestLook`, aim and turning accelerations) | 1999–2172 | [Chapter 6](06-looking-and-firing.md) |
| `SelectWeapon`, on 40% of thinks | 2174–2179 | [Chapter 6](06-looking-and-firing.md) |
| Human players: `BestEnemy` when the enemy time runs out | 2181–2191 | [Chapter 3](03-noticing-an-enemy.md) |
| First think after spawning: reset and set `AWARE_SURROUNDINGS` | 2193–2211 | [§1.7](#sec-1-7) |
| Dead bot: release fire, press jump with probability 0.5 | 2213–2226 | [§1.6](#sec-1-6) |
| Fire think every `.firing_reflex` seconds (`SetFireButton`) | 2234–2254 | [Chapter 6](06-looking-and-firing.md) |

### Pass 3: prepare for physics {#pass-3}

The third pass emulates what the engine does for a player before physics, for every list member that is not a real player (`FL_PLAYER` marks humans). It measures the water level at three heights with `pointcontents`, and for a living bot it calls `PlayerPreThink_apply`, the half of `PlayerPreThink` that Field split off so that bots and humans share it. It then adjusts the ground flags that the Frogbot's movement code uses, and when the bot is in water or jumping out of it, it adds `800 * real_frametime` to the vertical velocity (Field's comment: "800 = sv_gravity"), which cancels one frame of gravity.

The same pass frees a bot stuck inside a wall: it jumps the bot, and once the stuck time, summed over all stuck bots, exceeds one second for each player on the list (`numberofclients`), it sets impulse 11 so that the bot kills itself.

For a dead bot the pass calls `PlayerDeathThink` instead.

###### Table 1.5 — Blocks of the third pass {#table-1-5}

| Block (Field's comment, or its content) | Lines in `botai.qc` | Explained in |
|---|---|---|
| Water level, stuck-bot recovery | 2263–2304 | [Chapter 7](07-moving-like-a-player.md) |
| `PlayerPreThink_apply`, ground flags, the gravity correction in water | 2306–2333 | [Chapter 7](07-moving-like-a-player.md) |
| `PlayerDeathThink` for a dead bot | 2334–2339 | [§1.6](#sec-1-6) |

*[Chapter 7](07-moving-like-a-player.md) traces the ground-flag handshake with `thud_touch`, which this chapter only names.*

### Engine physics {#engine-physics}

After `FrameAI` returns, the engine runs physics for every entity except the human players. A living bot has `MOVETYPE_STEP`, the movement type id gave to walking monsters, so the engine moves it by its rules for monsters rather than for players; [§7.3](07-moving-like-a-player.md#sec-7-3) shows how the Frogbot's ground flags and `thud_touch` make the engine slide the bot by its velocity on every frame. Items, teleporters and waypoints call their own touch functions when a bot or a human runs into them, and rockets in flight warn bots through their thinks.

Humans move at another moment. In NetQuake the engine moves them in the same pass as everything else, before the bots. In QuakeWorld it moves them afterward, as their packets arrive. Its server frame runs the physics pass first and reads the clients' packets only afterwards, and it skips the client slots inside the pass; each packet's moves then run between the engine's calls to the human's `PlayerPreThink` and `PlayerPostThink` (id Software, 1999, QuakeWorld `sv_phys.c` `SV_Physics` and `sv_main.c` `SV_Frame`). A human's add-bot command, which `ImpulseCommands` runs inside that `PlayerPostThink`, therefore takes effect after the bots' post-think, between two runs of [Figure 1.1](#f01-frame-timeline).

### After physics {#after-physics}

Last, the engine runs `postphysics`'s think. This comes after every bot has moved: the engine runs the entities that are not clients in the order of the entity table, and each new entity takes the first free slot, so `postphysics`, which `InitFrogbots` spawns after the whole pool, comes after every pool entity (id Software, 1999, QuakeWorld `sv_phys.c` `SV_Physics` and `pr_edict.c` `ED_Alloc`).

`FrogbotPostPhysics` walks the client list once more, and for each `MOVETYPE_STEP` entity it restores the water state, handles contact with walls and steps, and calls `PlayerPostThink_apply`, which fires the weapon, handles impulses and runs out powerups as the engine's `PlayerPostThink` would for a human. [Chapter 7](07-moving-like-a-player.md) owns this function.

So the order in [Figure 1.1](#f01-frame-timeline) is a bot's whole frame: numbers, movement from the last decision, new decisions, pre-think, the engine's physics, post-think. In QuakeWorld the human players' moves come after it.

### The clocks {#clocks}

Not everything in the frame happens on every frame. [Table 1.6](#table-clocks) gathers the clocks that later chapters refer to.

###### Table 1.6 — The clocks a bot runs on {#table-clocks}

| Clock | Interval | Kept in | What happens |
|---|---|---|---|
| server frame | set by the engine | `real_frametime` | the held key becomes motion, hazards are checked, the view turns |
| fire think | 0.5 s at skill 0 to 0.1 s at skill 100 | `.fire_nextthink`, `.firing_reflex` | `SetFireButton` decides about the trigger |
| waypoint touch | 0.1 s | `next_marker_time`, `marker_time` | a player's nearest waypoint may be recorded |
| think | 0.19 to 0.21 s | `.frogbot_nextthink` | enemy, goal, path, key, aim and weapon are reconsidered |
| goal refresh | 2 to 3 s | `.goal_refresh_time` | at the next think, `UpdateGoal` chooses a goal again |
| lost waypoint | 5 s without a touch | `.touch_marker_time` | at the next think, `LocateMarker` searches for the nearest waypoint |

*Intervals are read from the source and are the ordinary ones. Events can bring the goal refresh forward ([§4.8](04-choosing-a-goal.md#sec-4-8)). The last two clocks are tested only when the bot thinks, so they act up to 0.21 seconds late.*

## 1.5 Joining: one skill number becomes ten settings {#sec-1-5}

`SetAttribs` turns the bot's skill into ten per-bot fields. It is short enough to read whole. From `botimp.qc`:

```c
void() SetAttribs =
{
    skill_ = self.bot_skill;

    if (game_show_rules)
    {
        msg_level = PRINT_HIGH;
        bprint("(skill ");
        bprint_ftos(skill_);
        bprint(")\n");
    }

    if (skill_ <= 100)
    {
        self.cheat_aim = 0;
        self.accuracy = 45 - (skill_ * 0.225);    // 45 to 22.5
    }
    else
    {
        self.cheat_aim = (skill_ - 100) * 0.01;    // 0 to 1
        skill_ = 100;
    }

    self.mouse_accel = 2 + (skill_ * 0.08);    // 2 to 10
    self.dodge_amount = skill_ * 0.01;        // 0 to 1
    self.mouse_vel = skill_ * 0.5729578;    // 0 to 57.29578
    // ( 57.29578 = 180 / PI )

    self.look_anywhere = skill_ * 0.01;    // 0 to 1

    self.stop_turn_speed = 135 + (skill_ * 4.05);    // 135 to 540

    self.lookahead_time = 5 + (skill_ * 0.25);        // 5 to 30
    self.prediction_error = 1 - (skill_ * 0.01);    // 1 to 0

    self.firing_reflex = 1 / (2 + (skill_ * 0.08));        // 0.5 to 0.1
};
```

Skill runs from 0 to 200, and Field's readme calls the default, 100, "the hardest noncheating skill." Each formula is a straight line from a value at skill 0 to a value at skill 100, and the comments give the two ends. Above 100 the extra skill goes into `.cheat_aim`, a fraction from 0 to 1, and `skill_` is clamped to 100 for every other formula. [Table 1.7](#table-1-6) gives each setting, what it controls and the chapter that explains the code that reads it.

###### Table 1.7 — The skill dial set by SetAttribs {#table-1-6}

| Field | Formula (skill $s \le 100$) | Skill 0 → 100 | Unit | Read by | Chapter |
|---|---|---|---|---|---|
| `.accuracy` | $45 - 0.225s$ | 45 → 22.5 | degrees of aim error allowed, before random scaling | `SetFireButton` | [Chapter 6](06-looking-and-firing.md) |
| `.cheat_aim` | $0$; above 100, $(s - 100) \times 0.01$ | 0 (0 → 1 for skill 100 → 200) | fraction | `SetFireButton` | [Chapter 6](06-looking-and-firing.md) |
| `.mouse_accel` | $2 + 0.08s$ | 2 → 10 | turning acceleration per degree of aim error, $\mathrm{s}^{-2}$ | `FrameAI` (`SetMouse`) | [Chapter 6](06-looking-and-firing.md) |
| `.dodge_amount` | $0.01s$ | 0 → 1 | fraction | `FrameAI` (`SetArrows`) | [Chapter 5](05-following-a-route.md) |
| `.mouse_vel` | $0.5729578s$ | 0 → 57.29578 | degrees per radian, times skill fraction | `FrameAI` (`SetMouse`) | [Chapter 6](06-looking-and-firing.md) |
| `.look_anywhere` | $0.01s$ | 0 → 1 | probability | `BestLook` | [Chapter 6](06-looking-and-firing.md) |
| `.stop_turn_speed` | $135 + 4.05s$ | 135 → 540 | degrees per second | `PlayerPostThink_apply` | [Chapter 6](06-looking-and-firing.md) |
| `.lookahead_time` | $5 + 0.25s$ | 5 → 30 | seconds of travel time | `EvalGoal`, `EvalGoal2`, `UpdateGoal`, `EvalPath` | [Chapter 4](04-choosing-a-goal.md), [Chapter 5](05-following-a-route.md) |
| `.prediction_error` | $1 - 0.01s$ | 1 → 0 | fraction | `EvalGoal` | [Chapter 4](04-choosing-a-goal.md) |
| `.firing_reflex` | $1 / (2 + 0.08s)$ | 0.5 → 0.1 | seconds between fire thinks | `FrameAI` (fire think) | [Chapter 6](06-looking-and-firing.md) |

*Units are read from the code that consumes each field: `.accuracy` is compared with an aim error in degrees, `.mouse_accel` multiplies an angle error into a turning acceleration, `.stop_turn_speed` is compared with a turning speed in degrees per second, `.lookahead_time` with travel times in seconds. `.cheat_aim` and `.prediction_error` are 0 at skill 100.*

Each field is a *skill setting*. The end points of the lines, such as 45 and 22.5 or 2 and 10, are tuned constants: neither the code nor the readme says how Field chose them. Some were chosen together, since `.firing_reflex` is exactly the reciprocal of `.mouse_accel`, so a bot whose aim accelerates faster also decides about the fire button more often. The threshold 100, above which the bot cheats, is a design choice the readme states. [§6.9](06-looking-and-firing.md#sec-6-9) explains the one odd-looking factor, 0.5729578, and what each setting does to the aim.

One consequence of the code's shape deserves a note. Above skill 100 the formula for `.accuracy` is in the `if` branch that is skipped, so `.accuracy` keeps whatever value the pool entity already had: 0 for an entity that never held a bot, or the value of an earlier bot at skill 100 or below. The readme says that above 100 the bots "cheat with their aim"; the code also changes their accuracy in a way that depends on history. [§6.7](06-looking-and-firing.md#sec-6-7) works out what that does to firing: on an entity that never held a bot, the bot fires less readily than at skill 100 until about skill 134, while each shot it fires is pulled toward the target.

`PutClientInServer` then places the bot, as it places a human. It calls `SelectSpawnPoint`, id's function as modified by Field, which collects every `info_player_deathmatch` other than the last one used that has no living player within 84 units, and picks one of them at random.

If none qualifies, which needs a living player within 84 units of every spot but the last one used, a fallback picks one by a count Field never resets. Because that count grows on every spawn, its random index can run past the last spot; the walk through `find` then passes the world entity, and it can stop there, so a player can be put one unit above the map's origin. id's version resets the count on each call and cannot. We derive this from the code; it has not been run. On a map with *N* spots, *N* − 1 players can therefore force the fallback, and fewer can when spots lie close together.

The bot appears one unit above the spot. From `client.qc`, the lines that treat a bot differently:

```c
if (self.flags & FL_PLAYER)
{
// [lines omitted]
}
else
{
// [lines omitted]
    self.movetype = MOVETYPE_STEP;
    self.touch = thud_touch;

    self.oldwaterlevel = self.oldwatertype = 0;
}

if (self.flags & FL_FROGBOT)
{
// self.angles holds crosshair position
    self.real_pitch = self.angles_x;
    self.real_yaw = self.angles_y;
}

self.state = 0;
// [lines omitted]
self.touch_marker = spawn_pos;
self.Z_ = spawn_pos.Z_;
self.touch_marker_time = time + 5;
// [lines omitted]
```

A human gets `MOVETYPE_WALK`, the engine's player movement. A bot gets `MOVETYPE_STEP` and the touch function `thud_touch`, and its crosshair angles start from the spawn spot's facing. Then, for both, `.state` is cleared, which removes `AWARE_SURROUNDINGS` along with every other state flag. The bot's waypoint starts as the spawn spot itself, which is one of the map's queued markers, with five seconds before the think pass would look for a nearer one. `NewItems` gives the starting inventory: in `deathmatch` 1 to 3 the axe and shotgun, 25 shells and 100 health; the higher modes are server options that [Chapter 4](04-choosing-a-goal.md) describes with the goals they change.

## 1.6 Death and respawn {#sec-1-6}

A bot entity moves through six states, and every change of state is a call we can name. [Figure 1.4](#f04-bot-life-cycle) draws them, and [Table 1.8](#table-1-7) lists the functions of the death half of the cycle.

###### Figure 1.4 — The life cycle of a Frogbot entity {#f04-bot-life-cycle}

![State diagram: a pool entity becomes added through AddBot (EntityAt, ClientConnect_apply, SetAttribs); PutClientInServer clears its state, making it alive and unaware; the first think sets AWARE_SURROUNDINGS, making it alive and aware; when killed, PlayerDie makes it dying and PlayerDead makes it dead; PlayerDeathThink waits for the buttons to be released and pressed and calls respawn, back to alive and unaware; ClientKill on impulse 11 respawns an alive bot at once; RemoveBot returns a bot in any state on the client list to the pool through ClientDisconnect.](/figures/f04_bot_life_cycle.svg)

*State diagram of the QuakeWorld build, generated from and checked against `botimp.qc`, `client.qc`, `player.qc` and `botai.qc`. Each arrow is labeled with the call that makes it. A respawned bot re-enters the state "alive, unaware", so its next think is again a first think. A bot can also be killed or kill itself in that first think, by the same calls as from "alive, aware"; those two arrows are left out. Dying ends when the death animation does, or one second after the body is gibbed.*

###### Table 1.8 — Functions of death and respawn {#table-1-7}

| Function | File | Called by | Stage | Lineage |
|---|---|---|---|---|
| `PlayerDie` | `player.qc` | `T_Damage`, through `.th_die` | any time damage kills | id's code as modified by Field |
| `ResetItems` | `client.qc` | `PlayerDie`, `ClientKill`, `ClientDisconnect` | death or removal | Field's code (contains CTF lines) |
| `PlayerDeathThink` | `client.qc` | `FrameAI`, third pass; `PlayerPreThink` for humans | frame start | id's code as modified by Field |
| `respawn` | `client.qc` | `PlayerDeathThink`, `ClientKill` | frame start or after physics | id's code as modified by Field |
| `CopyToBodyQue` | `world.qc` | `respawn`, `ClientDisconnect` | as `respawn`, or removal | id's code as modified by Field (the NetQuake version is Field's code) |
| `ClientKill` | `client.qc` | `PlayerPostThink_apply`, on impulse 11; the engine, on a human's `kill` command | after entity physics | id's code as modified by Field |

When damage kills a bot, id's `T_Damage` calls the bot's `.th_die`, which `PutClientInServer` set to `PlayerDie`. `PlayerDie`, id's code as modified by Field, prints the obituary, drops a backpack, calls `ResetItems`, makes the body non-solid and unable to take damage, sets `MOVETYPE_TOSS`, and either throws gibs (`GibPlayer`, `ThrowGib`, `VelocityForDamage`) or plays one of id's death animations (`DeathSound` and the `player_die*` frame functions, which end in `PlayerDead`).

`ResetItems` tells the other players that this one is gone. For every player on the list whose enemy was the dead one, it clears that enemy, clears its look target if that is any client, and forces a goal refresh if its goal was the dead one. Then it clears the dead one's own enemy, drops runes and flags, releases the hook and ends powerups.

We follow this machinery only by its contract: `PlayerDie` sets `.deadflag` to `DEAD_DYING` and `.takedamage` to 0, and `PlayerDead`, at the last death frame or one second after `GibPlayer`, sets `DEAD_DEAD`. `FrameAI` treats a bot with `.takedamage` 0 as dead, and its third pass calls `PlayerDeathThink` only once `.deadflag` has reached `DEAD_DEAD`.

A dead bot has no keys to press, so the think pass presses one for it. On each think it sets `.button2`, jump, with probability one half, and the first pass releases jump again on every frame. `PlayerDeathThink`, id's code as modified by Field and called from the third pass, follows id's rule for a human: first wait until all buttons are up, then respawn when any button is down. A bot therefore respawns on one of its thinks after the death animation ends: on the first of them half the time, and on the second on average. The probability 0.5 is a tuned constant with no stated reason. `respawn` copies the body to the body queue with `CopyToBodyQue`, so that the corpse stays on the floor while the entity moves, and calls `PutClientInServer` again, which clears `.state` and so sends the bot back through the first think.

A bot can also die by its own command. When it is stuck inside a wall for too long the third pass sets impulse 11, and `PlayerPostThink_apply`, run from `FrogbotPostPhysics`, calls `ClientKill`: the suicide message, `ResetItems`, `set_suicide_frame`, a two-frag penalty and an immediate `respawn`.

## 1.7 The dm6 duel: from AddBot to the first think {#sec-1-7}

In the running example, one Frogbot at skill 100 (*the bot*) plays one human (*the opponent*) on dm6, in the QuakeWorld build at `deathmatch 1`. Suppose the opponent has asked for a bot, dm6's waypoints and route times have loaded, and `AddBot` succeeds. (The command is impulse 23. When no name is typed, `AddRandomBot` and `SpawnBot` first run a random `.bot` profile through the opponent's console, and only the `addbot` command at its end takes an entity.)

The bot gets the last entity of the pool, a place on the client list, and the skill-100 column of [Table 1.7](#table-1-6). `PutClientInServer` puts it on a random free deathmatch spawn spot. On dm6 that is one of the entity markers m1 to m51; which one cannot be told without the level's entity list. It stands there with `MOVETYPE_STEP`, `thud_touch` and `.state` 0.

On the next frame `StartFrame` calls `FrameAI`. In the first pass the bot is alive, so friction, `VelocityForArrow` and `AvoidHazards` run with `.arrow` still 0, and nothing moves it.

In the second pass its `.frogbot_nextthink` is 0, the value of a fresh pool entity, so it thinks at once, and since 0 + 0.19 + 0.02 × `random()` is in the past, its next think is set 0.2 seconds from now. Its waypoint is still the spawn spot, because the five seconds have not passed, so `LocateMarker` is not called. `AWARE_SURROUNDINGS` is clear, so this first think clears `.look_object`, `.linked_marker`, `.old_linked_marker`, `.goalentity`, `.goal_refresh_time`, `.linked_marker_time` and `.path_state`, and sets the flag. That is all it does. The fire think runs in the same pass, with no enemy to shoot at.

The third pass runs `PlayerPreThink_apply`, the engine drops the bot the one unit onto the spawn spot, and `FrogbotPostPhysics` runs `PlayerPostThink_apply`. About 0.2 seconds later comes the bot's first aware think, where [Chapter 3](03-noticing-an-enemy.md) picks up the story with `BestEnemy`.

[Figure 1.5](#f05-first-thinks) puts these first moments on one time line. Notice the three clocks: the passes that run on every frame, the think, which settles into steps of 0.19 to 0.21 seconds only after the reset, and the fire think, which at skill 100 runs every 0.1 seconds from the first frame.

###### Figure 1.5 — The example bot's first 0.7 seconds {#f05-first-thinks}

![Time line from 0 to 0.7 seconds: a band shows the passes that run every frame; the think runs at 0 (it sets the flag), at 0.2 (the first aware think), between 0.39 and 0.41 and between 0.58 and 0.62; the fire think runs every 0.1 seconds from 0.](/figures/f05_first_thinks.svg)

*Exact schedule from `FrameAI` (`botai.qc` 1808–1810 and 2242–2244), generated for a bot at skill 100 on a fresh pool entity. Time 0 is the bot's first frame, the one after the opponent's command added it. Each event runs on the first frame at or after the time drawn, and the frame length itself is not drawn. From the third think on, `random()` puts each think anywhere in its interval. The waypoint search waits five seconds, far to the right.*

## 1.8 What the frame itself depends on {#sec-1-8}

Following the book's classification test, each decisive input this chapter has met falls into one of five classes: *map data*, *tuned constant*, *derived constant*, *skill setting* or *general logic*. A branch gated by a server setting is counted apart, as a *server option*. [Table 1.9](#table-1-8) lists the inputs of the frame and the life cycle; the ten skill settings are in [Table 1.7](#table-1-6). [Chapter 9](09-logic-data-and-constants.md#table-9-1) sums these tables across the book.

###### Table 1.9 — Decisive inputs of the frame and the life cycle {#table-1-8}

| Where | Input | Class | Value |
|---|---|---|---|
| `StartFrame` | frame length: `time - old_time` (QuakeWorld), `frametime` (NetQuake) | general logic | seconds |
| `StartFrame` | waypoint-touch period | tuned constant | 0.1 s |
| `StartFrame` | `sv_accelerate` and `sv_friction` times the frame length | derived constant | server cvars |
| `StartFrame` | stop speed written as a number | derived constant | 100 units/s, the engine's default `sv_stopspeed` |
| `StartFrame` | mouse friction | tuned constant | 5400 degrees/s² |
| `StartFrame` | `if (postphysics)` | general logic | true once `InitFrogbots` has run |
| `worldspawn` | delay before `InitFrogbots` | tuned constant | 0.2 s |
| `InitParameters` | cap on `maxplayers`, the pool size (QuakeWorld) | tuned constant | 24 entities |
| `LoadMarkers`, `AddBot` | `invalid_map`: a waypoint file for `mapname` is compiled in | map data | dm4, dm6, ztndm3 |
| `AddBot` | `markers_loaded`, `scoreboardsize` against `maxplayers` | general logic | |
| `FrameAI` | think interval | tuned constant | 0.19 s + 0.02 s × `random()`; 0.2 s when behind |
| `FrameAI` | first think after spawning (`AWARE_SURROUNDINGS` clear) | general logic | |
| `FrameAI` | dead bot presses jump | tuned constant | probability 0.5 per think |
| `FrameAI` | gravity correction in water | derived constant | 800 units/s², the default `sv_gravity` |
| `PutClientInServer` | waypoint search after no touch | tuned constant | 5 s |
| `SelectSpawnPoint` | spot counts as occupied | tuned constant (id's) | living player within 84 units |
| `SetAttribs` | cheating above a threshold | tuned constant | skill 100, as the readme states |
| `ClientConnect_apply`, `NewItems` | `deathmatch` mode; `pre_game` (match mode) | server option | `deathmatch` ≤ 3 and match mode off in the example |

*The stuck-bot recovery in the third pass (`numberofclients` seconds) and the ground-flag handling are classified with the movement in [Chapter 7](07-moving-like-a-player.md). Random draws are chance, recorded with the constant that scales them.*

At the level of the frame, nothing reads waypoint data except the single test of whether the map has any. The schedule is a handful of tuned periods, the physics products are derived from the engine's settings, and the bot's individuality is one number spread over ten fields by straight lines.

## What this means in practice {#practical-meaning}

You can now follow a bot through one frame: move on the old key, think if it is time, prepare, let the engine move it, finish. A new direction key has no effect until the next frame. A press of the fire button acts on the same one.

The order also tells you where to look when something goes wrong. For a poor choice of goal or enemy, start with the thinking. For a bot that runs off an edge, start with the check at the beginning of the frame, which ran before that frame's thinking. For a bot that catches on a step, start with what happens after the engine moves it. The chapters follow the argument rather than the clock: first the map data, loaded before any bot joins ([Chapter 2](02-the-waypoint-graph.md)), then the thinking, the view and the trigger ([Chapter 3](03-noticing-an-enemy.md) to [Chapter 6](06-looking-and-firing.md)), then the motion ([Chapter 7](07-moving-like-a-player.md)) and the check for edges ([Chapter 8](08-avoiding-hazards.md)).

If you write QuakeC, the entry points are `StartFrame` and `FrogbotPostPhysics`, the think of the `postphysics` entity. A living bot is an entity on `first_client`'s list with `FL_FROGBOT` set and `MOVETYPE_STEP`. Put new behavior where its timing fits.

- To change what the bot decides, use the second pass, inside the `FL_FROGBOT` block. It runs about five times a second and sees the global copies (`enemy_`, `goalentity_`, `origin_`) that the blocks share.
- To steer the bot on every frame, use the first pass, which acts on the previous decision.
- To use the bot's position after the engine has moved it, use `FrogbotPostPhysics`, or `PlayerPostThink_apply` if human players should get the behavior too.

A port to another mod has to carry the pool, the client list, the three passes and the post-physics think together. Only an engine that runs its bots as clients can take over part of that work ([Chapter 7](07-moving-like-a-player.md#practical-meaning)).

## 1.9 Other implementation details {#sec-1-9}

Several things the source does around the frame are outside this book's path.

- **Server settings.** `CheckParameters` rereads the server's settings and limits about once a second. `InitParameters` sets them up once, before the map's entities spawn: from `worldspawn` in NetQuake, and from the `StartFrame` that the QuakeWorld engine runs before loading the map.
- **Saved bots and `.bot` files.** Bots can be saved and restored across map changes (`SaveFrogbot`, `LoadFrogbot`), and `.bot` files give them names, colors and skills (`SpawnBot` executes a random one).
- **Match mode.** `match.qc` adds countdowns and match rules that do not change how a bot plays.
- **Commands.** Impulse commands, console aliases and menus (`ImpulseCommands`, `SetImpulses1`, `SetImpulses2`) are how humans add, remove and configure bots.
- **Removing a bot.** `RemoveBot` hands the most recently added bot back to the pool through `ClientDisconnect` and marks its save slot empty. It runs on the remove-bot impulse, from `RemoveAllBots` (through a helper think, `AutoRemoveBot`, every 0.1 seconds), and when a human (`ClientConnect`) or, in QuakeWorld, a spectator (`SpectatorConnect`) joins a full server.
- **Scores and messages.** `names.qc`, `UpdateFrags`, `ClientObituary` and `NextLevel` handle the scoreboard and death messages.
- **A human driven as a bot.** In the NetQuake build only, the `frogbot` command (`ToggleFrogbot`, `BecomeBot`) hands a human's entity to `FrameAI`, which then drives it like a bot.
- **Third-party code that bots do not use.** Kasuha's KasCam camera (`kascam.qc`, NetQuake only), Zoid's capture-the-flag code and grappling hook (`teamplay.qc`, `hook.qc` and lines Field marks `// CTF`), and observer modes (`observ.qc`).

## 1.10 What changed in Frogbot 0.13 {#sec-1-10}

In 0.13, Field's later test version and the ancestor of today's bots, the frame is reorganized. `StartFrame` (`world.qc` in 0.13) clamps `real_frametime` to 0.1 seconds, initializes the bots in stages on the second and third frames (`InitFrogbots1`, `InitFrogbots2`), adds a hazard timer every 0.025 seconds and an optional double rate of bot physics in QuakeWorld, and schedules a `prephysics` entity alongside `postphysics`.

`FrameAI` is gone: its passes become `FrogbotPrePhysics1` and `FrogbotPrePhysics2` (`botphys.qc` in 0.13), and the think moves into `ThinkTime` (`botthink.qc` in 0.13), which 0.13's `PlayerPostThink_apply` calls.

`SetAttribs` (`botimp.qc` in 0.13) takes a skill from 0 to 20: up to 10 it sets only `.firing_reflex` and `.accuracy` (with the same end points as here), above 10 it sets a `.fast_aim` fraction like `.cheat_aim`, the other settings are fixed by a local `smartness = 10` at the values 0.12c gives skill 100, and `.mouse_accel` and `.mouse_vel` are no longer set there.
