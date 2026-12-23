---
title: "Appendix B — Waypoint file format"
weight: 920
---

*What exactly does a Frogbot waypoint file say, and what would you have to write to support a new map?*

The Frogbot knows three maps, dm4, dm6 and ztndm3, and each one is a QuakeC source file: `map_dm4.qc`, `map_dm6.qc` and `map_ztndm3.qc`. Each file defines one function that adds waypoints to the map and then sets fields on them: links between waypoints, descriptions of those links, zones, goal numbers, a marker type, a height and, on dm6 only, the door. This appendix gives the grammar of those files as the loader reads them, what each field means, which code reads it and how many of each the three maps carry. It describes the format, not the routing. The chapters explain how the bot uses these tables to choose a route.

The waypoint editor compiled into the `MANUAL` build writes this format with its `SaveMarkers` function, which prints a waypoint file to the console; the editor is otherwise outside this book. Waypoint files that other people published for other maps are listed in [§B.9](#sec-b-9), with the release that can load each kind.

## B.1 A waypoint file is a function {#sec-b-1}

A waypoint file holds one QuakeC function with no arguments, named `map_` followed by the map's name. The three files are compiled into the game like any other source file (they are the last three entries in `preprogs.src`). When a level starts, `worldspawn` schedules `InitFrogbots` 0.2 seconds later, and `InitFrogbots` calls `LoadMarkers` (`marker.qc`), which compares `mapname` with the three names and calls the matching function. Any other map sets `invalid_map`, and the bots refuse to join. By the time a map function runs, the engine has spawned all of the map's own entities.

Inside the function there are only statements of the nine forms in [Table B.1](#table-b-1). Each is an ordinary QuakeC statement ending in a semicolon. The files put many statements on one line, ten waypoints' worth at a time, because `SaveMarkers` printed them that way; line breaks carry no meaning.

###### Table B.1 — The statements of a waypoint file {#table-b-1}

| Form | Example from `map_dm6.qc` | What it does |
|---|---|---|
| `N('x y z')` | `N('776 -1085 -40')` | Spawns a waypoint at that point and gives it the next marker number. |
| `LSQ()` | `LSQ()` | Closes the numbering. Written once, after the last `N`. |
| `mK.Pn=mJ` | `m121.P0=m57` | Link number *n* (0 to 5) from marker K to marker J. |
| `mK.Dn=V` | `m121.D0=3204` | Description of link *n* of marker K: a sum of bits. |
| `Zn(mK)` | `Z9(m121)` | Puts marker K in zone *n* (1 to 16). |
| `Gn(mK)` | `G5(m44)` | Makes marker K a member of goal *n* (1 to 24). |
| `mK.T=V` | `m7.T=1` | Marker type. The only value is 1, `UNREACHABLE`. |
| `mK.view_ofs_z=V` | `m1.view_ofs_z=10` | Moves the height of marker K's point. |
| `dm6_door=mK` | `dm6_door=m41` | Names the door that dm6's special-case code watches. |

*All the statements after `LSQ()` are grouped by marker in the order `SaveMarkers` writes them: `.view_ofs_z`, `.T`, goal, zone, links, descriptions, and the door record. `LoadMarkers` does not depend on that order, but it does need every `N` to come before `LSQ()` and every other statement after it.*

Here are the last three waypoints of `map_dm6.qc`, the statement that closes the numbering, and the record of one waypoint.

*Reformatted from `map_dm6.qc`: the end of line 10, all of line 11 and part of line 24. The file puts many statements on one line; here each has its own, and `...` marks what is left out.*

```text
N('554 -1089 113');
N('410 -1676 40');
N('248 -843 168');
LSQ();
...
Z9(m121);
m121.P0 = m57;
m121.P1 = m41;
m121.P2 = m23;
m121.P3 = m112;
m121.D0 = 3204;
m121.D3 = 256;
```

The three `N` calls create markers m122, m123 and m124, the last of dm6's 124. Marker m121 lies in zone 9 and has four links, to m57, m41, m23 and m112. Two of the links carry a description: the first is 3204, which is `DIFFICULT` + `WAIT_GROUND` + `JUMP_LEDGE` + `LOOKAHEAD`, and the fourth is 256, `DM6_DOOR`. The names `m1` to `m300` are 300 global entity variables declared in `defs.qc`, which is why a map can have at most 300 numbered entities.

## B.2 Marker numbers {#sec-b-2}

A marker number is not stored in the file next to its waypoint. It is a position in a queue that the code fills while the level loads, and the file is only correct if it numbers the entities the same way.

`AddToQue` (`marker.qc`) appends the entity in `self` to the queue. The queue is kept in blocks of 50: `AddToQue_apply` shifts the variables of the current block down by one (`m1=m2; m2=m3;` … `m50=self`) and counts the entry in `que_size`. A block that is not full therefore holds its entries at its top end. `LSQ` ("left shift queue") pads the last block with `world` until `que_size` is a multiple of 50, which shifts its entries down to the start of the block (on dm6 the last block holds m101 to m124). After `LSQ`, `mN` is the N-th entity queued. Past 300 entries the shipped builds silently stop storing, and only the `MANUAL` build prints an error.

Two kinds of entity join the queue.

- **The map's own entities, first.** The spawn functions of items (through `StartItem`), deathmatch spawn points (`info_player_deathmatch`), doors and secret doors, buttons, plats, trains, teleporters and their destinations, the level exit, and the `trigger_multiple`, `trigger_once`, `trigger_secret`, `trigger_counter`, `trigger_setskill`, `trigger_onlyregistered`, `trigger_hurt` and `trigger_push` entities all call `AddToQue`. The engine runs those functions in the order the entities appear in the map's BSP file, before `LoadMarkers` runs.
- **The placed waypoints, after them.** Each `N` call spawns a waypoint with `spawn_marker` and queues it.

So a map's own entities take the low numbers in spawn order and the file's waypoints take the numbers after them, in the order of the `N` calls ([Table B.3](#table-b-3) gives the split for each map). The files agree with this reading: on all three maps every goal and every `.view_ofs_z` override, which only make sense on items and other map entities, falls below the first number left for the `N` calls. One of the three can be checked against its level. The entity list in a copy of `ztndm3.bsp` holds exactly 51 entities of the queued kinds that spawn in deathmatch, the number the file leaves for them. The same count agrees for ten other maps with published waypoint files ([§B.9](#sec-b-9)). The BSP files of dm4 and dm6 were not available, so which item or spawn point each low number is on those two maps remains unidentified.

A queued entity is a *marker*, an entity that the routing code treats as a waypoint, only if it also carries the flag `FL_MARKER`. Placed waypoints, items (once they settle on the floor), spawn points, teleporters, teleport destinations that some teleporter targets, and some doors, buttons, plats and trains set it (a door, for example, only if it is shot or triggered open). The trigger entities in the list above take a number but never become markers. In all three files one queued entity has no zone and no links (m50 on dm4 and dm6, m2 on ztndm3), which fits an entity of that kind. In `ztndm3.bsp` the second queued entity is indeed a `trigger_once`.

`spawn_marker` gives a placed waypoint a box from (−80, −80, −24) to (80, 80, 32) around its rounded origin, so that a player touches it from up to about 80 units away, and a `.view_ofs` of (81, 81, 25). The code measures every distance to a marker from its *point*, `absmin + view_ofs`, which for a placed waypoint is its origin.

The consequence for a new map: the numbers in its file are valid only for one BSP file. Before writing the file you must know how many entities of the queued kinds the map has and in what order they spawn, because every reference to `m1` and above depends on it. Recompiling the map with one more item renumbers every marker after it.

### How each kind of entity gets its point {#entity-points}

[§2.3](02-the-waypoint-graph.md#sec-2-3) works the calculation once, for a placed waypoint. The other kinds of entity reach the same two results, a box and a `.view_ofs`, through their own spawn functions. [Figure B.1](#f07-marker-routes) puts the three main routes side by side. Notice that the item is the only one that can fail: an item that does not find the floor is removed.

###### Figure B.1 — Three routes by which an entity becomes a marker {#f07-marker-routes}

![Call graph and flow. N calls spawn_marker and AddToQue, and info_player_deathmatch calls AddToQue and sets its own fields; both give the entity FL_MARKER and a .view_ofs of 81, 81, 25, so its point is its origin. StartItem calls AddToQue and schedules PlaceItem 0.2 seconds later; if droptofloor finds the floor, PlaceItem sets FL_MARKER and a .view_ofs of 31, 31, 25, a point 25 units above the floor, then calls AssignVirtualGoal; otherwise it removes the item.](/figures/f07_marker_routes.svg)

*Generated from an inventory of the source's functions and checked against `marker.qc`, `client.qc` and `items.qc`. `StartItem` is id's code as modified by Field; the rest is Field's code. Teleporters, their destinations and doors take smaller routes of their own, described below.*

**Placed waypoints.** `spawn_marker` also sets `.frame` to 12, which no part of the route code reads.

**Deathmatch spawn points.** The entity queues itself and gives itself the flag, touch function, box and `.view_ofs` of a placed waypoint, so its point is its origin.

*From `client.qc`, `info_player_deathmatch()` (Field's code), with the CTF block left out.*

```c
void() info_player_deathmatch =
{
// put on save que
    AddToQue();

    self.solid = SOLID_TRIGGER;
    self.touch = marker_touch;
    setsize (self, '-80 -80 -24', '80 80 32');

    self.view_ofs = '81 81 25';
    self.flags = FL_MARKER;

// [lines omitted]
};
```

**Items.** `StartItem` queues the item, sets a provisional `.view_ofs` and schedules `PlaceItem` 0.2 seconds ahead. `PlaceItem` drops the item to the floor and makes it a marker.

*From `items.qc`, `PlaceItem()` (Field's code, replacing id's), with the respawn lines left out.*

```c
void() PlaceItem =
{
    self.flags = self.flags | FL_ITEM;        // make extra wide
    self.mdl = self.model;        // so it can be restored on respawn
    self.solid = SOLID_TRIGGER;
    self.movetype = MOVETYPE_TOSS;    
//    self.velocity = '0 0 0';
    self.origin_z = self.origin_z + 6;
    if (droptofloor())
    {
        self.view_ofs = '31 31 25';

        self.flags = self.flags | FL_MARKER;
        // [lines omitted]
        AssignVirtualGoal();
    }
    else
    {
        remove();
    }
};
```

`AssignVirtualGoal` runs once here ([§2.8](02-the-waypoint-graph.md#sec-2-8)). `FL_ITEM` makes the engine widen an item's box by 15 units in x and y, not one in every direction. Every item's box is 32 units wide, so 15 + 16 = 31 puts the point at the middle of the box in x and y, and 25 puts it 25 units above the box's bottom, which `droptofloor` has set on the floor. That is why item boxes need no per-item override.

This puts an item's point one unit higher than any other marker's, which sits 24 units above its box's bottom. We infer that 25 is the convention of the other markers, 24 plus the engine's one-unit widening, kept for an item whose `FL_ITEM` widening adds nothing in z. `StartItem`'s provisional (17, 17, 25) follows the same convention for a box widened by one unit everywhere.

**Items a server setting removes.** The spawn function sets `FL_REMOVE` for health and armor above `deathmatch` 5, weapons above `deathmatch` 3, ammunition in `deathmatch` 4 and 6, and the invulnerability, invisibility and quad powerups when the server's `powerup` option is off. The option is the bit of value 1 in the `samelevel` setting. The archive sets no value, so we take the engine's default of 0, which leaves it off. `PlaceItem` then clears the item's model and sets its `nextthink` to −1, so it never comes back. It still gets `FL_MARKER` and its number, so links through it keep working.

**Teleporters.** `trigger_teleport` queues itself first. A teleporter with a `targetname`, one that teleports only when something fires it, then removes itself, so it keeps its number but never becomes a marker. Any other teleporter sets `FL_MARKER` and a `.view_ofs` of half its widened extent in x and y and 25 in z, which puts its point at the middle of its box in x and y and 24 units above its bottom. These triggers are the teleporters that `TravelTime` tests for ([§2.5](02-the-waypoint-graph.md#sec-2-5)).

**Teleport destinations.** `info_teleport_destination` queues itself and schedules Field's `GetSource` 0.1 seconds later. If some entity names the destination as its `target`, `GetSource` raises its origin 27 units, as id's version of the destination does, and gives it the spawn spot's trigger flag, touch function, box and `.view_ofs`, so its point is the raised origin. Otherwise `GetSource` removes it, and it too keeps only its number.

**Doors, buttons, platforms and trains.** The spawn functions `func_door`, `func_door_secret`, `func_button`, `func_plat` and `func_train_find` call `set_view_ofs_z` (`marker.qc`). It sets `.view_ofs` to half the box's extent in x and y, which centers the point, and the box's height plus 23 in z, which puts it 24 units above the entity's top (23 plus the engine's one-unit widening). We infer that 24 is the height of a standing player's origin above the surface, since Quake's player hull starts 24 below the origin. These entities become markers only when the spawn function decides they are one: `func_door` sets `FL_MARKER` only for a door that is shot or triggered open (`doors.qc`).

**Other triggers.** `trigger_multiple`, `trigger_push`, `trigger_hurt`, `trigger_changelevel` and the rest queue themselves but never become markers, so the numbering does not depend on which entities are markers.

## B.3 Links {#sec-b-3}

`mK.Pn=mJ` gives marker K a one-way link to marker J in slot *n*, from `.P0` to `.P5`. A marker has at most six links. A link in the opposite direction is a separate statement. Links may lead to and from items, spawn points, doors and teleporters as well as placed waypoints.

The slot number matters mainly for one description. A `LOOKAHEAD` description makes the bot judge a link by the target's `.P0` link ([§B.4](#sec-b-4)), so on such a target `.P0` should be the onward link. Otherwise the code visits all six slots in turn.

`LoadMarkers` turns each link into a travel time when the level loads. Two rules of that computation constrain the file. Times are computed only for markers that are in a zone, so every marker with links needs a `Zn` statement; and a link from a teleporter takes a fixed 0.5 seconds, so a teleporter should have a single link, to its destination (Field's comment reads "destination is only path").

## B.4 Link descriptions {#sec-b-4}

`mK.Dn=V` describes link *n* of marker K. The value is a sum of bits. A link with no `Dn` statement has description 0, and `SaveMarkers` writes a description only for a link that exists. [Table B.2](#table-b-2) lists every bit `defs.qc` names, the code that tests it and how many links on each map carry it.

###### Table B.2 — Description bits, their readers and their use on the three maps {#table-b-2}

| Bit | Name in `defs.qc` | Code that tests it, and the effect | dm4 | dm6 | ztndm3 |
|---:|---|---|---:|---:|---:|
| 1 | none | None by name | 0 | 125 | 0 |
| 2 | none | None by name | 0 | 19 | 0 |
| 4 | `DIFFICULT` | `frogbot_marker_touch` (`botai.qc` 1082): look at the next marker and ignore enemies. `FrameAI` (1928, 1961): giving up a link while an edge check holds the key, and no sidestep while facing a player ([§5.8](05-following-a-route.md#sec-5-8)). `VelocityForArrow` (`botphys.qc` 86): turning in the air. | 15 | 10 | 4 |
| 8 | none | None by name | 0 | 1 | 0 |
| 32 | `NO_LOOK` | `EvalLook` (`botai.qc` 34): the link's target is never chosen as a place to look. | 0 | 47 | 0 |
| 128 | `WAIT_GROUND` | `frogbot_marker_touch` (903): while the bot follows such a link, touching a marker counts only once it is on the ground or swimming. Comment: "when to register touch". | 7 | 1 | 1 |
| 256 | `DM6_DOOR` | `EvalPath` (826): the link is refused until the door has opened far enough (`dm6_door.origin_x` ≤ −64). `EvalLook` (36): not a place to look while the door is shut. Through `.Z1_task` and `.path_state`: `EvalGoal` (208), `frogbot_marker_touch` (1061, 1088), `SetFireButton` (1220), `SelectWeapon` (1573) and `FrameAI` (2032) handle shooting the door open. | 0 | 5 | 0 |
| 512 | `SHORT_HAZARD` | None. Only the `MANUAL` editor sets it. | 2 | 0 | 0 |
| 1024 | `JUMP_LEDGE` | `AvoidHazards` (`botthink.qc` 40): press jump when the next marker is a reachable ledge above the bot. | 4 | 6 | 3 |
| 2048 | `LOOKAHEAD` | `EvalPath` (838): score the link by the target's `.P0` instead of the target, unless the target is the goal's own marker. Comment: "look ahead to .P0". | 9 | 15 | 4 |
| 8192 | `HIGH_ENOUGH` | `EvalPath` (832): the link is refused while the bot's origin is more than 18 units below the current marker's point. | 0 | 1 | 0 |

*Counts are links whose description has the bit set; a link with several bits counts once in each row. Line numbers are in `botai.qc` unless the row names another file. `defs.qc` also defines `DISCONNECT_MARKERS` (1048576), which its comment calls "a path_mode not a path_state": it is an editor command and never appears in a file.*

The descriptions reach the bot by three routes. When the bot touches a marker, `EvalPath` reads the description of each candidate link, and `frogbot_marker_touch` copies the whole description of the chosen link into the bot's `.path_state`, where the per-frame code tests single bits. `EvalLook` reads the descriptions of the next marker's links when choosing where to look. When the level loads, `Calc_G_time_2_apply` ORs together the descriptions along each marker's fastest route into zone 1 and stores them in `.Z1_task` (only zone 1 has this field; see [§B.5](#sec-b-5)).

### The bits that nothing names

dm6 uses bits 1, 2 and 8, which `defs.qc` does not name. 88 of dm6's 168 descriptions carry nothing else (69 have the value 1 and 19 the value 2), and 56 more add bit 1 or bits 1 and 8 to a named bit, as in 33 (`NO_LOOK` + 1) or 265 (`DM6_DOOR` + 8 + 1). The `MANUAL` editor of this release cannot set these bits, since its description command steps only through the named ones. We infer that they come from an earlier editor: dm6 was the first map the Frogbot played ([Appendix A](appendix-a-release-history.md#sec-a-1)). The editor of the 0.13 test release writes back only `DM6_DOOR` and `JUMP_LEDGE` when it saves a description (`SAVED_DESCRIPTION` = 1280 in its `defs.qc`), so by then Field kept no other bit in the files.

`SHORT_HAZARD` (512) is in the opposite position. It is named, the editor can set it, and dm4 carries it on two links (from m109 and m110, both marked `UNREACHABLE`), but no code outside the editor tests it.

No code tests any of these four bits by value. They are not quite inert, though. `frogbot_marker_touch` calls `BestLook`, which picks somewhere new to look, only when `.path_state` is 0 (`botai.qc` 1080–1096). A link whose description is only bit 1 therefore still has one effect: when the bot takes it, the bot keeps its current look target instead of choosing anew at that marker (if it has none, `FrameAI` calls `BestLook` later in the think). Every non-zero description has this effect; `DIFFICULT` and `DM6_DOOR` replace it with a look target of their own. On dm6 it applies to the 88 links with only unnamed bits, and on dm4 to the two `SHORT_HAZARD` links. Whether Field meant this is not recorded; a writer of a new file who wants a plain link should give it no description at all.

## B.5 Zones and goals {#sec-b-5}

`Zn(mK)` puts marker K in zone *n*. There are 16 zone functions, `Z1` to `Z16`. Each sets the marker's `.Z_`, adds the marker to a list of the zone's markers in call order, and gives it the next sub-zone number in that zone, from 1 to 32. A zone can therefore hold at most 32 markers: `Set_sub_arrival_time` has no case beyond 32, so a 33rd marker would silently share the 32nd one's slot. A marker belongs to one zone. Zones are the units in which the loader stores route times, and every marker with links must have one ([§B.3](#sec-b-3)).

Zone 1 is also the *task zone*. Only zone 1's route table records the descriptions along the way (`.Z1_task`), and the code tests only the `DM6_DOOR` bit there. On dm6, zone 1 is the area behind the door that must be shot open. dm4 and ztndm3 use zone 1 as an ordinary zone.

`Gn(mK)` makes marker K a member of goal *n*, from `G1` to `G24`. It sets `.G_` to *n* and marks K as a starting point of goal *n*'s route table. Several markers can share one goal number: the loader keeps the travel time to the nearest of them, which suits several boxes of the same item. Goals belong on items; `SaveMarkers` writes a goal only for an item.

Six goal numbers are given out before the file runs. The spawn functions of six item kinds assign them: `item_cells` 19, `weapon_supernailgun` 20, `weapon_supershotgun` 21, `weapon_nailgun` 22, `item_spikes` 23 and `item_shells` 24 (`items.qc`; the old `item_weapon` entity, too, gives its shells and nails 24 and 23). A file uses `G1` to `G18` for everything else and repeats 19 to 24 only to add other markers to those groups, as ztndm3 does with `G20` and `G22`. A `Gn` call on an item that already has one of these numbers changes its `.G_` but leaves it a starting point of both route tables. The goal counts in [Table B.3](#table-b-3) are the numbers written in the files; at run time a map also has whichever of goals 19 to 24 its items create.

## B.6 Marker types, heights and the dm6 door {#sec-b-6}

`mK.T=1` marks marker K `UNREACHABLE`, the only marker type `defs.qc` defines. Every client also gets this type when it connects (`ClientConnect_apply`, `client.qc`). Four functions read it. `CanJumpOver` (`botutil.qc`) refuses a jump that would land within 84 units of such an entity. `LocateDynamicItem` and `InitDynamicItem` (`items.qc`) will not attach a dropped backpack or other moving item to an unreachable marker. In `T_Damage` (`combat.qc`), before a match starts, a Frogbot that is hit while invulnerable and standing at an unreachable marker kills itself. dm4 marks 20 placed waypoints this way, dm6 marks one map entity and two waypoints, and ztndm3 marks none.

`mK.view_ofs_z=V` sets the height of marker K's point above its `absmin`. The code measures distances to the point, and two tests read the height directly: `HIGH_ENOUGH` in `EvalPath` and the ledge test in `AvoidHazards`. Each kind of entity has its own default (25 for placed waypoints, items, spawn points and teleporters; the entity's height plus 23 for doors, buttons, plats and trains, from `set_view_ofs_z`), and a file overrides it only where the default point is in the wrong place. In all three files every override falls on a map entity: 10 on dm4, 5 on dm6 and 9 on ztndm3.

`dm6_door=mK` sets the global entity `dm6_door`. Only `map_dm6.qc` writes it, naming m41, the door that must be shot open to reach zone 1. `SaveMarkers` writes this record on dm6 for each entity whose class is `door`. The code tests the door's `.takedamage` (true while it is shut) and `.origin_x` in `EvalLook`, `EvalPath`, `EvalGoal`, `frogbot_marker_touch` and `FrameAI`. On dm4 and ztndm3 `dm6_door` stays `world`, and those tests never succeed. This record and the `DM6_DOOR` bit are the only map-specific code in the bot's decisions; supporting a new map with a similar door would mean new QuakeC, not just a new file.

## B.7 What the three maps contain {#sec-b-7}

[Table B.3](#table-b-3) counts each kind of statement in the three files. It shows how unequal the hand annotation is: dm6, the oldest of the three, has sixteen times as many link descriptions as ztndm3, while the three maps have similar numbers of waypoints and links.

###### Table B.3 — Waypoint data per map {#table-b-3}

| | dm4 | dm6 | ztndm3 |
|---|---:|---:|---:|
| Map entities numbered before the waypoints | 54 (m1–m54) | 51 (m1–m51) | 51 (m1–m51) |
| Placed waypoints (`N`) | 60 (m55–m114) | 73 (m52–m124) | 81 (m52–m132) |
| Links (`.P0`–`.P5`) | 331 | 446 | 467 |
| Described links (`.D0`–`.D5`) | 26 | 168 | 10 |
| … with a bit some code tests by name | 24 | 80 | 10 |
| … with only bits 1, 2 or 8 | 0 | 88 | 0 |
| `JUMP_LEDGE` links | 4 | 6 | 3 |
| Zones | 12 | 13 | 11 |
| Largest zone (markers) | 25 | 19 | 24 |
| Goal numbers written (`G` calls) | 18 (23) | 16 (20) | 20 (28) |
| `.T` markers | 20 | 3 | 0 |
| `.view_ofs_z` overrides | 10 | 5 | 9 |
| Map-specific record | none | `dm6_door=m41` | none |

*Counted from `map_dm4.qc`, `map_dm6.qc` and `map_ztndm3.qc` by the script `workflow/tools/waypoints.py` in the book's repository, which also checks each file against the grammar of [Table B.1](#table-b-1). The split between map entities and waypoints follows [§B.2](#sec-b-2). ztndm3's goal numbers are G1–G18, G20 and G22. Per-bit counts are in [Table B.2](#table-b-2).*

## B.8 Writing a file for a new map {#sec-b-8}

The format and the loader together set the following rules. A file that keeps them loads; whether the bot then plays the map well depends on where the waypoints, links and descriptions are put, which the chapters explain.

1. **Number the map's entities.** List, in BSP order, every entity whose spawn function calls `AddToQue` ([§B.2](#sec-b-2)). They are m1 to m*E*. The first `N` call becomes m*E*+1.
2. **Place waypoints.** Write one `N('x y z')` per waypoint, all before a single `LSQ()`. The total of map entities and waypoints must not exceed 300.
3. **Link them.** Give each marker at most six one-way links, `.P0` to `.P5`, to other markers, and a description only where a bit from [Table B.2](#table-b-2) is wanted. Use no unnamed bits. Put the onward link in `.P0` of any marker that a `LOOKAHEAD` link points to. Give a teleporter one link, to its destination.
4. **Zone them.** Put every marker that has links into exactly one of zones 1 to 16, with no more than 32 markers in a zone. Zone 1's extra task record matters only for `DM6_DOOR` links.
5. **Name the goals.** Give each item that the bot should fetch a goal number with `Gn`, using 1 to 18, sharing a number among items of the same kind. Items with built-in numbers 19 to 24 need nothing.
6. **Mark exceptions.** Add `.T=1` to markers a bot must not jump to or be stranded at, and `.view_ofs_z` where an entity's default point is wrong.
7. **Register the map.** Name the function `map_` plus the map name, declare it in `marker.qc`, add a branch to `LoadMarkers`, add the map to the message in `InvalidMap`, and list the file in `preprogs.src`.

The script that counts [Table B.3](#table-b-3) reports a file whose statements fall outside [Table B.1](#table-b-1), a link slot or description written twice, a description without a link, a marker with links but no zone, a zone with more than 32 markers, and a goal or marker number out of range.

## B.9 Published files for other maps {#sec-b-9}

The three shipped maps are not the only ones with waypoints. Other people wrote files for many more, and the Quake Bot Archive holds several collections of them. Almost all are QuakeC map functions in the format of this appendix, so they are source code: apart from the ready-built mods in [Table B.4](#table-b-4), a file does nothing until it is compiled in.

###### Table B.4 — Waypoint packages in the Quake Bot Archive {#table-b-4}

| Package | What it holds | Author and date given | What can load it |
|---|---|---|---|
| `frogbotmaps.zip` | 133 waypoint files, covering 125 maps besides dm4, dm6 and ztndm3 | No readme. One file, for fbdm1, names Algirdas "ZeCyber" Kepezinskas and says "For FrogBot v0.12c". File dates October 1998 to September 2003. | Once compiled in: the Frogbot for 107 of the 125 maps, 0.13 for all 125 |
| Thirteen `map_*.zip` | One file each: dm1, dm3, e1m1, e1m2, e1m3, e1m7, e2m2, efdm5, efdm6, efdm8, efdm10, start and ztndm6 | None. File dates November 1998 to May 1999. | Same as above: each is a byte-for-byte copy of a file in `frogbotmaps.zip` that fits both releases |
| `frogbot.lha`, with the maps in `frogmaps.lha` | A NetQuake build of 0.12c, optimized for the Amiga, that adds ztndm1, ztndm2, ztndm4, ztndm5, ztndm6, bless, rapture1, fribdev1, fribdev1_2 and fribdev1_3 | Christian Michael, 18 April 1999; waypoints credited to Brian Mathiasen, Hylke Beck, Jonathan Slark and Matt McChesney | Ready built; no waypoint source included |
| `src101.zip` | Source of Frogbot Clan Arena (FBCA) 1.01kt with 12 waypoint files | File dates to January 2004 | FBCA |
| `qwprogs1.rar` | An FBCA build and waypoint files for 15 maps | Unsigned change note, 12 July 2004 | FBCA |
| `src372.rar`, `src375.rar` and their builds | FBCA 1.01kt source that registers 372 and 375 maps, with their waypoint files | The 375-map version is credited to Trinca by a later readme. Newest files January and April 2006. | FBCA |
| `waypoint.zip` | A NetQuake build of FBCA 0.85 with the in-game waypoint editor | Unsigned. File dates 2013 and 2014. | Writes waypoint files; the bots of FBCA read them |

*From the Quake Bot Archive (Brownlee, 2026): Frogbot map files (1998–2003), Michael (1999), Trinca (2006) and Frogbot waypoint editor (2014). `frogbot.lha` and `frogmaps.lha` are in the archive's `bin/` folder and the rest in `bin/frogbot/`. File dates are those stored in the packages and may be dates of copying. The archive's `src252.rar` is an earlier state of the Trinca source without its waypoint files. The *Frogbot Editor* (1998), `fbedit12.zip` to `fbedit18.zip` in the same folder, edits the `.bot` files that name and color the bots, not waypoints; Field's 0.12c readme credits it to Tony Browneller (Field, 1998i). The list says what survives in one archive, not how much any of it was used.*

What decides whether a file fits is how many links and zones it uses. The Frogbot declares six link slots, `.P0` to `.P5`, and zones `Z1` to `Z16`. In 0.13 there are eight slots, `.P0` to `.P7`, and zones up to `Z24`, and FBCA keeps those limits. A file that uses `.P6` or `Z17` names something the Frogbot's source does not define, and the compiler stops. Eighteen of the 125 maps in `frogbotmaps.zip` have only files of that kind: aerowalk, airar, amphi2, argonaut, blizz2, condemn, ctf1, ctf2, ctf5, ctf8, e1m5duel, marena2, pkeg1, povdmm4, q1arena, ravage, ravage2 and spinev2. The collection's own versions of dm4, dm6 and ztndm3 are also of that kind.

To add a file that fits, follow step 7 of [§B.8](#sec-b-8) and look at two more things.

- **The guard lines.** 56 of the 133 files are wrapped in `#include "maps.h"` and `#ifdef MAP_` lines, which select maps in 0.13. The Frogbot has no `maps.h`. Delete the preprocessor lines and keep the function.
- **The descriptions.** 0.13 lists only `DM6_DOOR` and `JUMP_LEDGE` as values that a waypoint file sets, and its editor saves no others, so a file saved with it leaves out hints such as `WAIT_GROUND` and `LOOKAHEAD` that the Frogbot could use. FBCA gives bit 512 a new meaning, a rocket jump. The Frogbot tests no such bit, so it would treat that link as an ordinary one.

For 0.13, name the file in `progs.src`, define `MAP_` plus the map's name in `maps.h`, and add a branch to `LoadMap`. Field left branches there for eight maps he did not ship: dm1, dm2, dm3, e1m2, aerowalk, ukooldm2, ztndm1 and ztndm5.

*We checked the fit of the whole collection by compiling, not by playing. The files for all 107 maps that fit were added to the 0.12c source at once, each with its branch in `LoadMarkers`, and both its NetQuake and its QuakeWorld build compiled with a modern compiler, fteqcc. All 125 compiled into 0.13 in the same way. Field's readmes name other compilers, whose limits may be lower. Marker numbers were checked against the level for only the eleven maps whose BSP files are in `frogmaps.lha`, and only two added maps, ztndm1 and ztndm5, were run in an engine, with bots alone and for about a minute at a time ([Chapter 9](09-logic-data-and-constants.md#change-map)).*

The bots in KTX, the Frogbot's descendant in C, do not use map functions at all. They read a `.bot` text file per map ([§A.4](appendix-a-release-history.md#sec-a-4)), so neither kind of file loads in the other without conversion.
