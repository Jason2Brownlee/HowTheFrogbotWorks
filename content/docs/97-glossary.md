---
title: "Glossary"
weight: 970
---

These are the words the book uses in a special sense. The first list belongs to Quake and QuakeC, and the second to the Frogbot.

## Quake and QuakeC {#quake-terms}

**Brush entity.** An entity whose shape is a piece of the level, such as a door, a button or a plat.

**BSP file.** See *level file*.

**Builtin.** A function that the engine supplies to QuakeC, such as `traceline` or `spawn`.

**Client.** To the engine, a connected person. The Frogbot's code keeps its own list of clients, which holds people and bots ([§1.2](01-one-server-frame.md#sec-1-2)).

**Cvar.** A console variable: a named setting, such as `sv_maxspeed`, that a server owner can change and QuakeC can read.

**Entity.** Any object in the game, and in QuakeC a reference to one ([QuakeC primer](00-quakec-primer.md#entities)).

**Field.** A named value that every entity has. Written with a dot, as in `.enemy`. With a capital letter, Field is Robert Field, who wrote the bot.

**Frame.** One step of the server. The game advances only in frames.

**Hull.** One of the box sizes against which the engine tests movement. A player's is 32 units wide and 56 high.

**Impulse.** A number that a player's console sends to the game as a command. The Frogbot takes orders such as "add a bot" this way.

**Level file.** The map itself as the engine loads it, a `.bsp` file such as `dm6.bsp`. It is not the same as a *waypoint file*.

**NetQuake.** The original multiplayer Quake, a name players gave it to set it apart from *QuakeWorld* ([Introduction](00-introduction.md#versions)).

**Plat.** A lift that rises when a player steps on it.

**Progs.** Compiled QuakeC. The file is `progs.dat` for NetQuake and `qwprogs.dat` for QuakeWorld.

**QuakeWorld.** id Software's separate version of Quake for play over the Internet. The examples in this book follow its build of the bot ([Introduction](00-introduction.md#versions)).

**Splash damage.** Damage from an explosion to things near it, or *splash* for short. The bot's code also calls it radius damage.

**Telefrag.** A kill made by teleporting or spawning into the space another player occupies.

**Think.** A function that an entity asks the engine to run at a set time. The bot's own *think* is a different thing ([§1.1](01-one-server-frame.md#sec-1-1)).

**Touch.** A function that the engine runs when two entities meet.

**Trace.** A test of what a straight line hits, made with `traceline`. The bot uses traces to ask what it can see.

**World.** The first entity, which stands for the level. In a reference it means "nothing" ([QuakeC primer](00-quakec-primer.md#entities)).

**Yaw and pitch.** The two angles of a view. Yaw turns it left or right, and pitch turns it up or down.

## The Frogbot {#frogbot-terms}

**Decisive input.** One thing that a decision in the code reads and that changes what the bot does. Each is put in one of five classes: map data, tuned constant, derived constant, skill setting or general logic ([Introduction](00-introduction.md#reading-the-code)). It is the unit of the counts in [Chapter 9](09-logic-data-and-constants.md#sec-9-1).

**Description.** The bits on a link that say how to take it, such as `JUMP_LEDGE` ([§B.4](appendix-b-waypoint-format.md#sec-b-4)).

**Desire.** How much the bot wants an item or an enemy, before travel time is considered. We also call it a *price* ([Chapter 4](04-choosing-a-goal.md)).

**Enemy.** The one player a bot has chosen to fight, in `.enemy`.

**Goal.** The one entity a bot is on its way to, in `.goalentity`. It may be an item or the enemy.

**Goal number.** A number from 1 to 24 that groups items of a kind on a map, so that the bot can ask for the nearest one of them. It is not a *goal*.

**Link.** A one-way connection from one marker to another. A marker has at most six.

**Look target.** The entity the bot is trying to face, in `.look_object`. Choosing a look target does not turn the view. That takes time ([Chapter 6](06-looking-and-firing.md)).

**Marker.** An entity that the bot can route to or from. It may be a waypoint somebody placed or something already on the map, such as an item.

**Running example.** The invented game on dm6 that the chapters follow ([Introduction](00-introduction.md#example)). Also called *the dm6 duel*.

**Score.** What the bot maximizes when it chooses a goal: a desire adjusted for the time it takes to get there ([the score, §4.1](04-choosing-a-goal.md#the-score)).

**Sub-zone.** The number of a marker within its zone. It names one marker and not an area.

**Waypoint.** A marker that somebody placed on the map by hand. In general talk about routes the book uses *waypoint* for any marker.

**Waypoint file.** The QuakeC file that marks one map for the bot, such as `map_dm6.qc` ([Appendix B](appendix-b-waypoint-format.md)).

**Weapon rating.** A number the code keeps for every player, in `.firepower`, to say how well armed that player is. It normally runs from 0 to 100 ([§4.4](04-choosing-a-goal.md#sec-4-4)). Something that is not a player, such as a waypoint, rates 0.

**Zone.** A group of markers that somebody put together so that travel times can be looked up in two steps ([§2.7](02-the-waypoint-graph.md#sec-2-7)).
