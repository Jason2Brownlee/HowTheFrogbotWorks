---
title: "Chapter 2: The waypoint graph and its route times"
weight: 20
---

*What does the bot know about a map before its first move, and which of that knowledge is typed in by hand?*

It knows a list of places and the connections between them. Each place, called a *waypoint*, has a position, up to six onward connections and notes on any connection that is hard to follow. If the bot can fetch something there, the waypoint usually has a goal number too. Nothing else about the level's shape is given to the bot in advance.

Almost all of this is prepared by hand, one map at a time. Field did it for three maps, dm4, dm6 and ztndm3. The level itself supplies only its own items, spawn points, doors and teleporters, with their positions.

What the code works out is time. As the level starts, it computes how long the trips between waypoints should take, assuming a straight run at full speed along each connection and a fixed half second for a teleporter. Those times are only as good as the connections, and they never change during play.

## 2.1 One load, read by everything after it {#sec-2-1}

The load in this chapter runs once, in the first moments of a level, before any Frogbot is added, and every later chapter reads what it leaves behind: `BestEnemy`, `UpdateGoal`, `EvalPath` and `frogbot_marker_touch` all look up route times in the tables built here. A *marker* in this chapter is an entity that carries the flag `FL_MARKER`, which is how the routing code recognizes a waypoint. Some markers are the map's own entities (items, spawn points, doors, teleporters). The others are the waypoints that Field's file adds.

The entry point is `LoadMarkers` (`marker.qc`), the last statement of `InitFrogbots` ([§1.2](01-one-server-frame.md#sec-1-2)). `worldspawn` schedules `InitFrogbots` as a think 0.2 seconds ahead, by which time the engine has run every spawn function of the map. The rest of the load is spread over frames, because the QuakeC interpreter limits a single call, and Field's comments in `AddToQue_apply`, `Calc_G_time_1` and `Calc_G_time_2` all read "Max 100000 commands in a function call".

[Figure 2.1](#f06-load-pipeline) draws the load as a call graph in five bands, one for each moment at which part of it runs. A teal rounded box is Field's code, a dashed white one is id's code as Field modified it, a gray square box with a heavy top rule is the engine, and an orange square box is a stored value, written along a dashed orange arrow. The [diagram key](00-diagram-key.md) explains every shape. Notice that only band 2 reads the waypoint file. Every band after it computes from what band 2 stored.

###### Figure 2.1 — The waypoint load across frames {#f06-load-pipeline}

![Call graph in five time bands. At map load worldspawn schedules dropper's think 0.2 seconds ahead and each map entity's spawn function calls AddToQue, which numbers it. When dropper thinks, InitFrogbots calls LoadMarkers, which runs map_dm6, map_dm4 or map_ztndm3 and then spawn_load twenty times; any other map stops the load. On the next engine pass the first loader runs Calc_G_time_1, which calls TravelTime once per link. On each later frame each of the twenty loaders runs Calc_G_time_2, which calls Calc_G_time_2_apply once per link, until a whole pass changes nothing. Afterwards BestEnemy, EvalGoal, UpdateGoal, EvalPath and frogbot_marker_touch call the zone and sub-zone lookups and ExistsPath, and items call AssignVirtualGoal.](/figures/f06_load_pipeline.svg)

*Call graph of the QuakeWorld build, generated from the project's function inventory and checked against `world.qc`, `lists.qc`, `marker.qc` and `botai.qc`. Bands run down the page in time, and calls run left to right within a band. All of it is Field's code except `worldspawn`. Band 2 is detailed in [§2.4](#sec-2-4), bands 3 and 4 in [Figure 2.3](#f08-first-pass) and [Figure 2.4](#f09-relax-think), and band 5's lookups in [Figure 2.5](#f10-zone-lookup).*

Each section below starts from the functions it explains, with their files, callers and lineage in a table beside the prose. Nothing in `marker.qc` outside the `MANUAL` build branches on `QUAKE` or `QUAKEWORLD`, so everything below holds for both builds.

One detail of the entry point differs between the builds, without changing the result. In the NetQuake build `worldspawn` calls `InitParameters`, which creates the `dropper` entity (`botimp.qc`), before it sets `dropper.nextthink`. In the QuakeWorld build `InitParameters` runs from `StartFrame` instead (`world.qc`), and id's QuakeWorld engine calls `StartFrame` once before it loads the map, so `dropper` already exists when `worldspawn` runs. In both builds `InitFrogbots` runs as `dropper`'s think, and the waypoint code is the same.

## 2.2 The data on a marker {#sec-2-2}

A marker is an entity, and everything the loader knows about it is a field on that entity. QuakeC of this period has no arrays, so each table of times is a run of separately named fields, and the loader repeats one line per field. [Table 2.1](#table-2-1) groups them by who writes them. The first five rows are what the waypoint file supplies; everything below them is built by the loader.

###### Table 2.1 — Fields a marker carries {#table-2-1}

| Fields | Holds | Written by | Class |
|---|---|---|---|
| `.P0` to `.P5` | up to six markers this one links to | waypoint file `mK.Pn=mJ` | map data |
| `.D0` to `.D5` | bits describing each link ([Table B.2](appendix-b-waypoint-format.md#table-b-2)) | waypoint file `mK.Dn=V` | map data |
| `.Z_` (and `.Z_head`, `.Z_next`, `.S_`) | zone number; first and next member of the zone; index within the zone | `Zn(mK)` | map data (the zone), loader bookkeeping (the rest) |
| `.G_` | goal number of a marker that is an item | `Gn(mK)`, or an item's spawn function | map data |
| `.T`, `.view_ofs_z` | marker type; height of the marker's point | waypoint file | map data |
| `.P0_time` to `.P5_time` | seconds to walk each link | `Calc_G_time_1`, `TravelTime` | derived |
| `.G1_` to `.G24_` and `.G1_time` to `.G24_time` | nearest member of each goal, and seconds to it | `Calc_G_time_1`, `Calc_G_time_2_apply` | derived |
| `.Z1_` to `.Z16_` and `.Z1_time` to `.Z16_time` | nearest member of each zone, and seconds to it | same | derived |
| `.S1_time` to `.S32_time` | seconds, inside the marker's own zone, to the zone's n-th member | same | derived |
| `.Z1_task` | the link descriptions along the route into zone 1, ORed together | `Calc_G_time_2_apply` | derived |
| `.zone_marker`, `.sub_arrival_time` | the lookup functions for this marker as a destination | `Zn()`, `Set_sub_arrival_time` | derived |
| `.virtual_goal` | stand-in goal while an item is respawning | `AssignVirtualGoal` | derived, at run time |

*Field names are from `defs.qc` (1544 to 1730). Each marker therefore carries 24 + 16 + 32 = 72 times to destinations, plus the 24 + 16 entities that say which member each time leads to.*

The numbered markers themselves are 300 global entity variables, `m1` to `m300` (`defs.qc`), which the waypoint file uses to name markers. [Appendix B](appendix-b-waypoint-format.md) gives the file's grammar and its per-map tables; this chapter explains only what the loader does with them.

## 2.3 How an entity becomes a marker {#sec-2-3}

A marker is placed by one of three main routes, and each gives it a box that the engine's touch code uses and a *point*, the position that every route time measures to. [Table 2.2](#table-2-2) lists the functions that do it, all explained in this section.

###### Table 2.2 — Functions that make an entity a marker, at map load {#table-2-2}

| Function | File | Called by | Lineage |
|---|---|---|---|
| `spawn_marker` | `marker.qc` | `N` | Field's code |
| `AddToQue`, `AddToQue_apply` | `marker.qc` | `N`, the spawn functions of queued entities; `LSQ` (the second only) | Field's code |
| `info_player_deathmatch` | `client.qc` | the engine, at spawn | Field's code; replaces id's, keeping 7 of its tokens (contains CTF lines) |
| `StartItem` | `items.qc` | the item spawn functions | id's code as modified by Field |
| `PlaceItem` | `items.qc` | the engine, as `StartItem`'s think 0.2 s after the item spawns | Field's code; replaces id's, keeping 60 of its 145 tokens |
| `trigger_teleport` | `triggers.qc` | the engine, at spawn | id's code as modified by Field |
| `info_teleport_destination` | `triggers.qc` | the engine, at spawn | Field's code; replaces id's, keeping 16 of its 25 tokens |
| `GetSource` | `triggers.qc` | the engine, as `info_teleport_destination`'s think 0.1 s after it spawns | Field's code |
| `set_view_ofs_z` | `marker.qc` | `func_door`, `func_door_secret`, `func_button`, `func_plat`, `func_train_find` | Field's code |

*Lineage in this chapter's tables is the QuakeWorld build's label from the project's lineage comparison: functions the comparison finds new or replaced are Field's code, modified ones are id's code as modified by Field. Both builds give the same label for every function in the chapter.*

*From `marker.qc`, `spawn_marker()` (Field's code), with the `MANUAL` branch left out.*

```c
entity(vector org) spawn_marker =
{
    marker_ = spawn();
    marker_.classname = "marker";
    marker_.flags = FL_MARKER;
    marker_.origin_x = rint(org_x);
    marker_.origin_y = rint(org_y);
    marker_.origin_z = rint(org_z);
    marker_.solid = SOLID_TRIGGER;
    marker_.touch = marker_touch;
    marker_.frame = 12;
    // [lines omitted]
    marker_.view_ofs = '81 81 25';
    setsize (marker_, '-80 -80 -24', '80 80 32');
};
```

The first route is the `N('x y z')` statement of a waypoint file, which calls `spawn_marker` and then `AddToQue`. The marker is a trigger (`SOLID_TRIGGER`) with a touch function, a box 160 units wide in x and y and 56 high, and `.view_ofs` of (81, 81, 25); its `.frame` of 12 is not read by anything in this chapter. The route code measures distances to `absmin + view_ofs`, not to the origin. The numbers are chosen so that this sum is the origin. The engine's `SV_LinkEdict` (id's `world.c`) widens the absolute box of an ordinary entity by one unit in every direction, so `absmin` is the origin plus (−81, −81, −25), and `.view_ofs` cancels it exactly. This reading is ours: the code never says it, and we took the engine's rule from id's NetQuake source rather than the QuakeWorld server's copy.

The second route is the spawn point. `info_player_deathmatch` queues itself and gives itself the same trigger flag, touch function, box and `.view_ofs` as a placed marker, so a deathmatch spawn spot is a marker whose point is its origin.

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

The third route is the item. `StartItem` queues the item, sets a provisional `.view_ofs` and schedules `PlaceItem` 0.2 seconds ahead.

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

If `droptofloor` finds the floor, the item gets `FL_MARKER` and `.view_ofs` (31, 31, 25), and `AssignVirtualGoal` runs once ([§2.8](#sec-2-8)). `FL_ITEM` makes the engine widen an item's box by 15 units in x and y, not one in every direction. Every item's box is 32 units wide, so 15 + 16 = 31 puts the point at the middle of the box in x and y, and 25 puts it 25 units above the box's bottom, which `droptofloor` has set on the floor. That is why item boxes need no per-item override. It also puts an item's point one unit higher than any other marker's, which sits 24 units above its box's bottom. We infer that 25 is the convention of the other markers, 24 plus the engine's one-unit widening, kept for an item whose `FL_ITEM` widening adds nothing in z. `StartItem`'s provisional (17, 17, 25) follows the same convention for a box widened by one unit everywhere. No comment says so. An item that a server setting removes keeps its place in the graph. Its spawn function sets `FL_REMOVE` for health and armor above `deathmatch` 5, weapons above `deathmatch` 3, ammunition in `deathmatch` 4 and 6, and the invulnerability, invisibility and quad powerups when the server's `powerup` option is off. The option is the bit of value 1 in the `samelevel` setting; the archive sets no value, so we take the engine's default of 0, which leaves it off. `PlaceItem` then clears its model and sets its `nextthink` to −1, so it never comes back, but it still gets `FL_MARKER` and its number, so links through it keep working. `AssignVirtualGoal` treats it as an item that is waiting.

[Figure 2.2](#f07-marker-routes) puts the three main routes side by side. Notice that the item is the only one that can fail: an item that does not find the floor is removed.

###### Figure 2.2 — Three routes by which an entity becomes a marker {#f07-marker-routes}

![Call graph and flow. N calls spawn_marker and AddToQue, and info_player_deathmatch calls AddToQue and sets its own fields; both give the entity FL_MARKER and a .view_ofs of 81, 81, 25, so its point is its origin. StartItem calls AddToQue and schedules PlaceItem 0.2 seconds later; if droptofloor finds the floor, PlaceItem sets FL_MARKER and a .view_ofs of 31, 31, 25, a point 25 units above the floor, then calls AssignVirtualGoal; otherwise it removes the item.](/figures/f07_marker_routes.svg)

*Generated from the project's function inventory and checked against `marker.qc`, `client.qc` and `items.qc`. `StartItem` is id's code as modified by Field; the rest is Field's code. Teleporters, their destinations and doors take smaller routes of their own, described next.*

Teleporters take a route of their own, in `triggers.qc`. `trigger_teleport` queues itself first. A teleporter with a `targetname`, one that teleports only when something fires it, then removes itself, so it keeps its number but never becomes a marker. Any other teleporter sets `FL_MARKER` and a `.view_ofs` of half its widened extent in x and y and 25 in z, which puts its point at the middle of its box in x and y and 24 units above its bottom. `info_teleport_destination` queues itself and schedules Field's `GetSource` 0.1 seconds later. If some entity names the destination as its `target`, `GetSource` raises its origin 27 units, as id's version of the destination does, and gives it the spawn spot's trigger flag, touch function, box and `.view_ofs`, so its point is the raised origin. Otherwise `GetSource` removes it, and it too keeps only its number. Those triggers are the teleporters that `TravelTime` tests for ([§2.5](#sec-2-5)). Other triggers, such as `trigger_multiple`, `trigger_push`, `trigger_hurt` and `trigger_changelevel`, also queue themselves but never become markers, so the numbering does not depend on which entities are markers.

Doors, buttons, platforms and trains take a fourth, smaller route: `set_view_ofs_z` (`marker.qc`) sets `.view_ofs` to half the box's extent in x and y, which centres the point, and the box's height plus 23 in z, which puts it 24 units above the entity's top (23 plus the engine's one-unit widening). We infer that 24 is the height of a standing player's origin above the surface, since Quake's player hull starts 24 below the origin; no comment says so. These entities become markers only when the spawn function decides they are one: `func_door` sets `FL_MARKER` only for a door that is shot or triggered open (`doors.qc`).

[Table 2.3](#table-2-3) gives the decisive inputs of these routes by the book's classes, with each tuned constant's value and recoverable rationale.

###### Table 2.3 — Inputs that place a marker's box and point {#table-2-3}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `spawn_marker`, `info_player_deathmatch`, `GetSource` | box | tuned constant | (−80, −80, −24) to (80, 80, 32) units | none recoverable; we infer a forgiving touch |
| `spawn_marker`, `info_player_deathmatch`, `GetSource` | `.view_ofs` (81, 81, 25) | derived constant | units | the engine's one-unit box widening |
| `PlaceItem` | `.view_ofs` x, y 31 | derived constant | 15 + 16 units | the engine's 15-unit item widening plus half a 32-unit box |
| `PlaceItem` | `.view_ofs` z 25 | derived constant | units above the floor | 24 + 1 by the convention of the other markers (inferred); `FL_ITEM` does not widen z, so the point is 25 above the floor |
| `trigger_teleport` | `.view_ofs`: half the widened extent, z 25 | derived constant | units | the engine's one-unit widening; the point is the box's middle in x and y, 24 above its bottom |
| `GetSource` | destination origin raised `+ 27` | tuned constant (id's) | 27 units | id's `info_teleport_destination` raises it by the same amount; none recoverable |
| `set_view_ofs_z` | `+ 23` and half extents | derived constant | units | we infer 24 − 1, a player's origin height less the widening; not stated |
| spawn functions | which entity kinds queue and set `FL_MARKER` | general logic over the BSP | | |
| `PlaceItem`, `info_player_deathmatch` | `FL_REMOVE` by `deathmatch` mode or the `powerup` option (value 1 of `samelevel`, off at an assumed default of 0); rune precaching | server option | | outside the count |

Every route calls `AddToQue`, which numbers the entity in spawn order. The numbering is why the waypoint file is valid for one build of one map: a map's own entities take `m1` upward in the engine's spawn order, and `N` waypoints take the numbers after them ([§B.2](appendix-b-waypoint-format.md#sec-b-2)). The queue holds 300 numbers, `m1` to `m300`; `AddToQue_apply` stores nothing past the 300th entity and, outside the `MANUAL` build, says nothing. No supported map comes near the limit: the largest, ztndm3, has 132 markers.

## 2.4 What the loader reads from a waypoint file {#sec-2-4}

`LoadMarkers` is a dispatch by map name and a launcher for the route computation. It runs inside `dropper`'s think, in band 2 of [Figure 2.1](#f06-load-pipeline), and [Table 2.4](#table-2-4) lists the functions it reaches while it reads a map.

###### Table 2.4 — Functions that read a waypoint file, in `dropper`'s think {#table-2-4}

| Function | File | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `LoadMarkers` | `marker.qc` | `InitFrogbots` | Field's code | this section |
| `InvalidMap` | `marker.qc` | `AddBot`, `BecomeBot`, `LoadPlayer_apply`, when a bot is asked for | Field's code | this section |
| `map_dm6`, `map_dm4`, `map_ztndm3` | `map_dm6.qc`, `map_dm4.qc`, `map_ztndm3.qc` | `LoadMarkers` | Field's code (all data) | this section; [Appendix B](appendix-b-waypoint-format.md) |
| `N`, `LSQ` | `marker.qc` | the map function | Field's code | [§2.3](#sec-2-3), this section |
| `G1` to `G24` | `marker.qc` | the map function; for `G19` to `G24` also the item spawn functions `item_cells`, `item_shells`, `item_spikes`, `item_weapon`, `weapon_nailgun`, `weapon_supernailgun` and `weapon_supershotgun` | Field's code | [§2.7](#sec-2-7), [§2.8](#sec-2-8) |
| `Z1` to `Z16` | `marker.qc` | the map function | Field's code (`Z14` to `Z16` are compiled but no map calls them) | [§2.7](#sec-2-7) |
| `Set_sub_arrival_time` | `marker.qc` | `Z1` to `Z16` | Field's code | [§2.7](#sec-2-7) |
| `spawn_load` | `marker.qc` | `LoadMarkers` | Field's code | this section |

*From `marker.qc`, `LoadMarkers()` (Field's code), with the commented-out maps and most of the loader entities left out.*

```c
void() LoadMarkers =
{
    item_marker_index = marker_index;

    if (mapname == "dm6")
        map_dm6();
    else if (mapname == "dm4")
        map_dm4();
    else if (mapname == "ztndm3")
        map_ztndm3();
    // [lines omitted]
    else
    {
        load_frogbots = invalid_map = TRUE;
        return;
    }

    m = first_ent;
    // [lines omitted]
    load_position1 = spawn_load();
    load_position2 = spawn_load();
    // [lines omitted]
    load_position20 = spawn_load();
    // [lines omitted]
    load_position1.think = Calc_G_time_1;
};
```

The three names are the three map functions, and anything else sets `invalid_map` and `load_frogbots` and returns without starting the route computation, so `markers_loaded` stays false. `InvalidMap` then tells a human who tries to add a bot that the supported maps are dm4, dm6 and ztndm3. The comment above the function, "Make sure InvalidMap is updated!!!", records that the list of maps exists in two places. Which maps exist is map data, and it is the whole of the code's knowledge of which levels it can play.

Before the dispatch, `item_marker_index` copies the count of queued entities. Only the `MANUAL` build's editor uses it. After a supported map has run, `LoadMarkers` spawns twenty loader entities with `spawn_load`, which gives each a think of `Calc_G_time_2` and a `nextthink` of 0.001, a time long past, so the engine runs the think on its next pass. It then makes the first of them run `Calc_G_time_1` instead.

The map function is a list of statements, and the loader runs it like any QuakeC function.

*From `map_dm6.qc`, `map_dm6()` (Field's code), with most of the data left out.*

```c
void() map_dm6 =
{
N('152 -841 171');N('1522 -1090 40');N('1145 -1090 -40');N('1503 -555 88');N('1072 -453 40');N('710 -1089 56');N('299 -1088 112');N('1025 -706 40');N('1278 -436 40');N('1515 -287 40');
// [lines omitted]
N('554 -1089 113');N('410 -1676 40');N('248 -843 168');
LSQ();
// [lines omitted]
Z9(m41);m41.P0=m98;m41.P1=m29;m41.P2=m121;m41.P3=m96;m41.P4=m109;m41.P5=m112;m41.D0=1024;m41.D1=1024;m41.D2=3076;m41.D3=1024;m41.D4=1025;m41.D5=265;dm6_door=m41;
// [lines omitted]
Z12(m122);m122.P0=m57;m122.P1=m120;Z7(m123);m123.P0=m1;m123.P1=m38;m123.P2=m114;m123.P3=m88;m123.P4=m26;m123.D0=2048;m124.T=1;Z12(m124);m124.P0=m94;
};
```

The first omitted block is six more lines of `N` calls, 73 waypoints in all. `LSQ()` pads the last, partly filled block of 50 with `world`, which shifts that block's entries down to its start, so that `mN` is the N-th entity queued (on dm6 that block holds m101 to m124) ([§B.2](appendix-b-waypoint-format.md#sec-b-2)). The line for m41 gives the door that dm6's code watches six links, five of them with `JUMP_LEDGE` set (1024, 1025 and 3076, [Table B.2](appendix-b-waypoint-format.md#table-b-2)) and one `DM6_DOOR` (265), and records it as `dm6_door`. The last lines place m122 in zone 12 with links to m57 and m120, and mark m124 `UNREACHABLE` (`.T=1`). Nothing in the file is a time. The three files differ in size and in how much Field annotated, as [Table 2.5](#table-2-5) shows, and [Table B.3](appendix-b-waypoint-format.md#table-b-3) gives the remaining counts.

###### Table 2.5 — What each waypoint file supplies {#table-2-5}

| | dm4 | dm6 | ztndm3 |
|---|---:|---:|---:|
| Markers (map entities + placed waypoints) | 114 (54 + 60) | 124 (51 + 73) | 132 (51 + 81) |
| Links (`.P0` to `.P5`) | 331 | 446 | 467 |
| Described links (`.D0` to `.D5`) | 26 | 168 | 10 |
| Zones | 12 | 13 | 11 |
| Goal numbers written | 18 | 16 | 20 |
| Markers with a zone | 113 | 123 | 131 |

*Counted from the three waypoint files with `grep` and again with `workflow/tools/waypoints.py`; the two agree. The split between map entities and waypoints is the reading of [§B.2](appendix-b-waypoint-format.md#sec-b-2), not a check against the waypoint files.*

Every number in that table is typed in. [Table 2.6](#table-2-6) records the same inputs by class, together with the one input the files do not hold: the order in which the level's own entities spawn.

###### Table 2.6 — Inputs a waypoint file supplies {#table-2-6}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| waypoint files | positions of placed waypoints (`N`) | map data | 60, 73, 81 | typed or recorded with the editor; no comment |
| waypoint files | links `.P0` to `.P5` | map data | 331, 446, 467 | same |
| waypoint files | link descriptions `.D0` to `.D5` | map data | 26, 168, 10 | same |
| waypoint files | zone numbers `Zn` | map data | 12, 13, 11 zones | same |
| waypoint files | goal numbers `Gn` | map data | 18, 16, 20 numbers | same; items add 19 to 24 |
| waypoint files | marker type `.T` | map data | 20, 3, 0 | same |
| waypoint files | `.view_ofs_z` overrides | map data | 10, 5, 9 | same |
| `map_dm6` | `dm6_door` | map data | m41, dm6 only | same |
| the map's BSP | which entities queue, and in what order | map data | 54, 51, 51 | the engine's spawn order, outside the files |

*Counts are for dm4, dm6 and ztndm3 in that order.*

## 2.5 From links to seconds {#sec-2-5}

The first loader think, `Calc_G_time_1`, visits every marker once. For each marker that has a zone it converts each link to seconds with `TravelTime`, and then it writes the starting values of every table.

*From `marker.qc`, `Calc_G_time_1()` (Field's code), the link times.*

```c
void() Calc_G_time_1 =
{
    // [lines omitted]
    self.nextthink = 0.001;
    // [lines omitted]
    dropper.flags = FL_MARKER;
    // [lines omitted]
    while (TRUE)
    {
        if (m.flags & FL_MARKER)
        {
            m_pos = m.absmin + m.view_ofs;

            if (m.Z_)
            {
                if (m.P0)
                {
                    to_marker = m.P0;
                    TravelTime();
                    m.P0_time = traveltime;
                }
            // [lines omitted]
            }
```

*From `marker.qc`, `TravelTime()` (Field's code).*

```c
void() TravelTime =
{
    if (m.classname == "trigger_teleport")
        traveltime = 0.5;    // destination is only path
    else
        traveltime = ((vlen((to_marker.absmin + to_marker.view_ofs) - m_pos) / sv_maxspeed));
};
```

`m` is the global cursor over all entities, `m_pos` is the point of the marker being processed and `to_marker` is the link's target. The loop is over every entity (`nextent`) and `FL_MARKER` picks out the markers, so a pass touches every entity on the map. A marker with no zone gets no link times at all, which is why the file must zone every marker that has links ([§B.3](appendix-b-waypoint-format.md#sec-b-3)).

`TravelTime` is the whole model of how long a step takes. For a link out of a teleporter trigger it is 0.5 seconds, and Field's comment, "destination is only path", says why distance does not matter: a teleporter's one link leads to its destination. The value 0.5 is a tuned constant and no comment, readme or neighbouring code says where it comes from. For every other link the time is the straight-line distance between the two points, in Quake units, divided by `sv_maxspeed`, in units per second. That is a derived constant: `CheckParameters` (`botimp.qc` 532–551) forces the cvar to at least 320 and at most 400 units per second, so the default and the floor are both 320. Height counts as distance, but nothing else does. Stairs, ledges, jumps, doors, water and acceleration all cost what a straight run of the same length would, and a bot is assumed to run at full speed.

[Table 2.7](#table-2-7) applies the formula to the route in the running example, and to the one link on the way that goes elsewhere.

###### Table 2.7 — Link times on the dm6 duel's route {#table-2-7}

| Link | Zones | Description | Rise (units) | Distance (units) | `TravelTime` (s, at 320) |
|---|---|---|---:|---:|---:|
| m121 → m57 | 9 → 12 | 3204 = `DIFFICULT` + `WAIT_GROUND` + `JUMP_LEDGE` + `LOOKAHEAD` | +96 | 116.57 | 0.3643 |
| m57 → m122 | 12 → 12 | 8192 = `HIGH_ENOUGH` | +57 | 166.09 | 0.5190 |
| m122 → m120 | 12 → 12 | none | +15 | 159.72 | 0.4991 |
| m120 → m58 | 12 → 12 | none | −16 | 97.33 | 0.3042 |
| m121 → m112 | 9 → 1 | 256 = `DM6_DOOR` | −240 | 264.89 | 0.8278 |

*Computed from the `N` coordinates in `map_dm6.qc` with the formula of `TravelTime`; m57 is the sixth `N` call and so on ([§B.2](appendix-b-waypoint-format.md#sec-b-2)). The descriptions do not change the times: the link with `DM6_DOOR` is as short as its distance says, whether or not the door is open.*

After the link times, the same visit writes the starting values.

*Also from `Calc_G_time_1()`: the starting values and the end of the pass.*

```c
    if (!m.G1_) {m.G1_time = 1000; m.G1_ = dropper;}
    if (!m.G2_) {m.G2_time = 1000; m.G2_ = dropper;}
// [lines omitted]
    if (!m.Z1_) {m.Z1_time = 1000; m.Z1_ = dropper;}
// [lines omitted]
    if (m.S_ != 1) m.S1_time = 1000;
// [lines omitted]
    m.touch_marker = m;
// [lines omitted]
m = nextent(m);

if (!m)
{
    m = first_ent;
    no_change = TRUE;
    load_position1.think = Calc_G_time_2;

    dropper.flags = 0;

    return;
}
```

A marker that is a member of goal *k* (it was passed to `Gk`) keeps the default `.Gk_time` of 0 and has `.Gk_` pointing at itself; every other marker gets 1000 and the sentinel entity `dropper`. Zones work the same way. Sub-zone times are 1000 for every sub-zone except the marker's own, `.S_`. The value 1000 stands for "no route"; it is a tuned constant, and a real route of 1000 seconds or more could not be stored. The statement `m.touch_marker = m` makes each marker its own touch marker, so an item or a door used as a goal needs no lookup to find the waypoint it sits at (`EvalGoal` reads `goal_entity.touch_marker`). The pass ends by pointing the first loader at `Calc_G_time_2`, resetting the cursor and clearing `dropper`'s flags. Earlier in the function the code sets `dropper.flags = FL_MARKER`, so the loop also initializes `dropper` itself; no comment says why, and we do not know what depends on it.

[Figure 2.3](#f08-first-pass) puts the whole visit together, link times and starting values. Notice that the zone test guards only the link times: a marker without a zone still gets its starting values, but every one of its links keeps a time of zero.

###### Figure 2.3 — The first loader's think: `Calc_G_time_1` and `TravelTime` {#f08-first-pass}

![Flow chart. For each entity: if it lacks FL_MARKER, move on. If it is a marker in a zone, call TravelTime for each link that is set and store .Pn_time; TravelTime gives 0.5 seconds if the link starts at a trigger_teleport and otherwise the distance divided by sv_maxspeed, 320 to 400. Every marker then gets its starting values, 0 for its own goal, zone and sub-zone and 1000 with dropper for the others, and itself as touch marker. At the end of the entity list the first loader switches to Calc_G_time_2.](/figures/f08_first_pass.svg)

*Flow of `marker.qc` 403–409 and 417–565, generated from and checked against the stored source. Both functions are Field's code. The whole entity list is visited in one think; the batch counter in the source is commented out.*

## 2.6 Route times by relaxation {#sec-2-6}

Once `Calc_G_time_1` has finished, `Calc_G_time_2` finds the shortest times. It runs once per loader entity per frame, and each run visits up to 40 markers, so the passes over the graph are spread across frames. [Table 2.8](#table-2-8) lists the four functions of the route computation.

###### Table 2.8 — Functions that compute route times, in the loaders' thinks {#table-2-8}

| Function | File | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `Calc_G_time_1` | `marker.qc` | the first loader's first think | Field's code | [§2.5](#sec-2-5) |
| `TravelTime` | `marker.qc` | `Calc_G_time_1` | Field's code | [§2.5](#sec-2-5) |
| `Calc_G_time_2` | `marker.qc` | each loader's think, every later frame | Field's code | this section |
| `Calc_G_time_2_apply` | `marker.qc` | `Calc_G_time_2` | Field's code | this section |

*From `marker.qc`, `Calc_G_time_2_apply()` (Field's code), with all but the first goal, sub-zone and zone lines left out.*

```c
void() Calc_G_time_2_apply =
{
    if (m_P)
    {
        if (m.G1_time > (P_time + m_P.G1_time)) { no_change = FALSE; m.G1_ = m_P.G1_; m.G1_time = P_time + m_P.G1_time; }
        // [lines omitted]
        if (m.Z_ == m_P.Z_)
        {
            if (m.S1_time > (P_time + m_P.S1_time)) { no_change = FALSE; m.S1_time = P_time + m_P.S1_time; }
        // [lines omitted]
        }
        // [lines omitted]
        if (m.Z1_time > (P_time + m_P.Z1_time)) { no_change = FALSE; m.Z1_ = m_P.Z1_; m.Z1_time = P_time + m_P.Z1_time; m.Z1_task = m_D | m_P.Z1_task; }
        if (m.Z2_time > (P_time + m_P.Z2_time)) { no_change = FALSE; m.Z2_ = m_P.Z2_; m.Z2_time = P_time + m_P.Z2_time; }
        // [lines omitted]
        if (m.Z16_time > (P_time + m_P.Z16_time)) { no_change = FALSE; m.Z16_ = m_P.Z16_; m.Z16_time = P_time + m_P.Z16_time; }
    }
};
```

`m` is the marker being updated, `m_P` the marker at the far end of one of its links and `P_time` that link's time. Each line asks one question: if `m` goes by way of this link, is it quicker to reach this destination than the best time `m` already knows? If so, `m` records the new time and, for goals and zones, the member it leads to (`.G1_` and `.Z1_`), and sets `no_change` false. The test is strict, so a tie changes nothing. There are 24 goal lines, 32 sub-zone lines and 16 zone lines, 72 per link, and each looks like the ones shown. Two lines differ. Sub-zone times are updated only across a link inside one zone (`m.Z_ == m_P.Z_`). The line for zone 1 also sets `.Z1_task` to the link's description ORed with the neighbour's own, so that the whole route into zone 1 leaves a mask of the descriptions along it. Only zone 1 has this field.

*From `marker.qc`, `Calc_G_time_2()` (Field's code), with five of six links and the bookkeeping left out.*

```c
void() Calc_G_time_2 =
{
    local float count_;
    // [lines omitted]
    self.nextthink = 0.001;

    while (TRUE)
    {
        if (m.flags & FL_MARKER)
        {
            m_P = m.P0;
            m_D = m.D0;
            P_time = m.P0_time;
            Calc_G_time_2_apply();
            // [lines omitted]
            count_ = count_ + 1;
        }

        m = nextent(m);

        if (!m)
        {
            m = first_ent;

            if (no_change)
            {
                // [lines omitted]
                markers_loaded = load_frogbots = TRUE;
                // [lines omitted]
                return;
            }

            no_change = TRUE;
        }

        // load 40 at a time
        if (count_ == 40)
            return;
    }
};
```

`Calc_G_time_2` calls the apply function for each of the six link slots of each marker, then moves the shared cursor `m` along. [Figure 2.4](#f09-relax-think) draws one think and, on the right, the test the apply function repeats. Notice the two exits: a think stops after 40 markers, but the load stops only when the cursor wraps after a pass that changed nothing.

###### Figure 2.4 — One loader think in the later frames: `Calc_G_time_2` {#f09-relax-think}

![Flow chart. From the shared cursor m: for a marker, call Calc_G_time_2_apply for each of six slots and count the marker; move m to the next entity. At the end of the entity list, if no_change is still true, set markers_loaded and remove the loaders; otherwise set no_change true and begin a new pass. After 40 markers, return until the next think. The apply function, for each of 24 goals, 16 zones and, inside one zone, 32 sub-zones, stores the time through the link and the member it leads to when that time is strictly less than the stored one, and sets no_change false.](/figures/f09_relax_think.svg)

*Flow of `marker.qc` 584–747, generated from and checked against the stored source. Both functions are Field's code. The apply function does nothing for an empty slot. Only zone 1's test also stores the route's descriptions (`.Z1_task`).*

When the cursor runs off the end of the entity list it wraps to `first_ent`; if no line has changed anything since the last wrap, the tables are final, `markers_loaded` becomes true and `load_frogbots` is set, which lets `AddBot` accept bots ([§1.2](01-one-server-frame.md#sec-1-2)) and makes `StartFrame` call `LoadFrogbot`. Otherwise it clears `no_change` and the next pass begins. The loader entities are removed after the final pass, following their chain through `.next`.

### What this amounts to

This is a Bellman–Ford-style relaxation, in its distance-vector form. Each marker keeps, for each of 72 destinations, the best known time to the nearest member of that destination, and every pass offers each marker the time via each of its outgoing links, repeating until a full pass offers no improvement. The code supports the name on two grounds: it relaxes every edge pass after pass, in entity order, and its stopping rule is "a pass with no change". It differs from the textbook version in running all 72 destinations at once, in updating in place, and in storing the nearest member as well as the time.

Given non-negative link times, which `TravelTime` always produces, this stops. When it stops, each goal and zone entry is the shortest time over the link graph from that marker to the nearest member of the destination, and each sub-zone entry is the shortest time over the links that stay inside the marker's own zone, or 1000 if there is no such route. Each change lowers a value that cannot go below zero, and a value can only be lowered to the length of some path, of which there are finitely many; the longest shortest route has at most as many links as the map has markers, so at most that many passes are needed, and one more finds nothing to change. We checked this argument, though not the game, with a model of the loops in Python on 30 random graphs the size of dm6, using the same 20 loaders, 40 markers per think, shared cursor and stopping rule: every goal, zone and sub-zone table equalled the shortest times from Dijkstra's algorithm, taken over the zone's own links for a sub-zone table. The model is the script `workflow/tools/route_model.py` in the book's repository.

The guarantee has limits that follow from the code.

- **The times are static.** The tables are computed once. Descriptions, items, doors, enemies and a later change of `sv_maxspeed` do not alter them, so a route through the shut dm6 door still counts as short. The readers refuse such a link at run time ([§B.4](appendix-b-waypoint-format.md#sec-b-4)).
- **Only markers that are markers when the loop runs are initialized.** `Calc_G_time_1` skips any entity without `FL_MARKER`. A link to such an entity would read zero for every destination, and the code has no guard. Whether any link on the three maps does this cannot be checked without the waypoint files.
- **A marker with links and no zone** keeps link times of zero, as [§2.5](#sec-2-5) noted.
- **The order of the first thinks matters.** The first loader is the first of the twenty entities spawned, and we infer from the engine's order of thinks (not checked here) that it runs `Calc_G_time_1` before any other loader relaxes anything. Relaxation on uninitialized times would read zeros. The items share that frame: `StartItem` schedules `PlaceItem`, which makes an item a marker, for the same moment as `InitFrogbots`, so an item is initialized only if its entity slot comes before the first loader's. We infer that it does, because slots freed while the map loads are reused by the next entity spawned, and the bot entities and waypoints that `InitFrogbots` spawns take any that remain before the loaders are created; this was not run.

The constants in the scheme are the 40 markers per think, the 20 loaders and the 1000, and [Table 2.9](#table-2-9) lists them with the rest of the route computation's inputs. Field's comment beside the loop reads "Note: Max 100000 commands in a function call" (`marker.qc` 678) and a second says "load 40 at a time" (742). We infer that 40 was chosen to keep one think under the limit. By our count a marker visit costs about 2,200 interpreter instructions (six links, 72 comparisons each, about five instructions per comparison, plus overhead), so 40 visits come to roughly 90,000, just inside it; we have not counted instructions in a compiled progs. No comment gives the figure 20, and we infer that twenty loaders give up to 800 marker visits a frame, enough to finish a 124-marker map in a few frames. The commented-out lines at the end of `Calc_G_time_1` (a batch of 150) show that Field tried another batch size there.

###### Table 2.9 — Inputs of the route computation {#table-2-9}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `TravelTime` | straight-line distance of the two points | general logic | units | |
| `TravelTime` | `sv_maxspeed` | derived constant | 320 to 400 units/s, set in `CheckParameters` | the engine's run speed |
| `TravelTime` | teleporter link time | tuned constant | 0.5 s | comment "destination is only path"; the figure none recoverable |
| `Calc_G_time_1` | "no route" | tuned constant | 1000 s | none recoverable |
| `Calc_G_time_2` | markers visited per think | tuned constant | 40 | comment on the 100,000-instruction limit |
| `LoadMarkers` | loader entities | tuned constant | 20 | none recoverable |
| `Calc_G_time_2_apply` | relaxation: strictly shorter via a link | general logic | | |
| `Calc_G_time_2` | stop when a pass changes nothing | general logic | | |

## 2.7 Zones, sub-zones and how a lookup reads the tables {#sec-2-7}

The tables hold only a few of the possible destinations. A marker has no stored time to every other marker, which on dm6 would be 124 × 124 = 15,376 entries. It stores times to 24 goals, 16 zones and 32 sub-zones, and a lookup combines two of them. Zones are the units of this scheme. `Zn(mK)` puts a marker in zone *n*, and each zone is a list of at most 32 markers. A sub-zone is a marker's index within its zone, the order of the `Zn` calls in the file. [Table 2.10](#table-2-10) lists the functions that read the tables after the load.

###### Table 2.10 — Functions the think pass calls on the tables {#table-2-10}

| Function | File | Called by | Lineage | Explained in |
|---|---|---|---|---|
| `Z1_marker` to `Z16_marker`, `S1_time_` to `S32_time_` | `marker.qc` | `BestEnemy`, `EvalGoal`, `EvalGoal2`, `UpdateGoal`, `EvalPath`, `frogbot_marker_touch`, through `.zone_marker` and `.sub_arrival_time`; `NonTeleport` calls only `.zone_marker` | Field's code | this section |
| `ExistsPath` | `marker.qc` | `frogbot_marker_touch` | Field's code | this section |
| `AssignVirtualGoal` | `marker.qc` | `PlaceItem`, `SUB_regen`, `MatchStartItem` and the item touch functions (`health_touch`, `item_megahealth_rot`, `armor_touch`, `weapon_touch`, `ammo_touch`, `powerup_touch`) | Field's code | [§2.8](#sec-2-8) |

*From `marker.qc`: `G1()`, `S1_time_()`, `Z1_marker()` and `Z1()` (Field's code); the other 23, 31 and 15 are copies with other numbers.*

```c
void(entity marker) G1 = { marker.G1_ = marker; marker.G_ = 1; };
// [lines omitted]
void() S1_time_ = { traveltime = zone_time + middle_marker.S1_time; };
// [lines omitted]
entity() Z1_marker =
{
    middle_marker = from_marker.Z1_;
    zone_time = from_marker.Z1_time;
};

void(entity marker) Z1 =
{
    marker.Z1_ = marker;
    marker.Z_ = 1;
    marker.zone_marker = Z1_marker;
    Z1_S_index = Z1_S_index + 1;
    S_index = Z1_S_index;
    Set_sub_arrival_time(marker);

    if (Z1_tail)
    {
        Z1_tail.Z_next = marker;
        Z1_tail = marker;
    }
    else
        Z1_head = Z1_tail = marker;

    marker.Z_head = Z1_head;
};
```

`Z1` stores the marker as its own member of zone 1 (`.Z1_`), records the zone number (`.Z_`), gives it the next index (`Z1_S_index`), and calls `Set_sub_arrival_time`, which sets the marker's `.sub_arrival_time` to the right one of 32 functions through a binary search of nested `if` tests on the index. The lines about `Z1_tail` and `Z1_head` chain the zone's members for `AssignVirtualGoal`. `.zone_marker` is set to `Z1_marker`.

*From `marker.qc`, `Set_sub_arrival_time()` (Field's code), the first and last cases.*

```c
void(entity marker) Set_sub_arrival_time =
{
    marker.S_ = S_index;
    if (S_index <= 16)
    {
        if (S_index <= 8)
        {
            if (S_index <= 4)
            {
                if (S_index <= 2)
                {
                    if (S_index == 1)
                        marker.sub_arrival_time = S1_time_;
                    else
                        marker.sub_arrival_time = S2_time_;
                // [lines omitted]
                {
                    if (S_index == 31)
                        marker.sub_arrival_time = S31_time_;
                    else
                        marker.sub_arrival_time = S32_time_;
                }
            }
        }
    }
};
```

A lookup is two calls on the destination, with the start in a global.

*From `botai.qc`, `EvalGoal()` (Field's code), the lookup; the other readers in [Table 2.10](#table-2-10) repeat it with other start and end markers.*

```c
from_marker = touch_marker_;
to_marker = goal_entity.touch_marker;
to_marker.zone_marker();
to_marker.sub_arrival_time();
goal_time = traveltime;
```

The call chooses a function without using `self`. `Z12_marker`, for example, copies `from_marker.Z12_` into `middle_marker` and `from_marker.Z12_time` into `zone_time`, which is the nearest member of the destination's zone and how long it takes to reach it, and `S8_time_` then adds `middle_marker.S8_time`, the time inside that zone from the member to the destination. `Zk_marker` is declared as returning an entity, but its body returns nothing; the answers are the two globals.

[Figure 2.5](#f10-zone-lookup) follows one lookup from the file to the answer: the running example's price of m58 from m121. Notice that the destination carries the two functions, set once at load, and the start carries the two times they read.

###### Figure 2.5 — What `Z12` stores on m58, and how a lookup from m121 reads it {#f10-zone-lookup}

![Code figure in two parts. At load, the waypoint file's Z12(m58), the eighth Z12 call, runs Z12, which stores on m58 zone 12, itself as member and the lookup function Z12_marker, and calls Set_sub_arrival_time, which stores sub-zone 8 and S8_time_. In the think pass EvalGoal, from m121, calls m58's two function fields: Z12_marker reads m121's nearest zone-12 member, m57, and its time, at most 0.3643 seconds; S8_time_ adds m57's in-zone time to m58, 1.3223 seconds, for at most 1.6866 seconds.](/figures/f10_zone_lookup.svg)

*Generated from and checked against `marker.qc`, `botai.qc` and `map_dm6.qc`; the times are those of [Table 2.7](#table-2-7). All four functions are Field's code. "At most" because the map's own entities, whose positions are unknown, might offer a shorter way to zone 12.*

The scheme is two-level. A route time from A to B is the shortest time from A to the member of B's zone that is nearest to A, plus the shortest time from that member to B over links that stay inside the zone. When that second part exists, the sum is the length of a real route, so it is never less than the true shortest time. It equals the true time when some shortest route from A to B passes that nearest member and then stays in the zone. When the zone's own links do not lead from that member to B, the second part is the 1000 of "no route", and the lookup reads 1000 or more although the map has a route. The code does not guard against this, and the shipped files contain it. [Figure 2.6](#f11-zone-gap) shows one case on dm6.

###### Figure 2.6 — A lookup that reads 1000 on dm6: from m66 to m53 {#f11-zone-gap}

![Map view with a schematic layout. Zone 13 holds m13, m53 and m66, and m102 is in zone 9. Inside zone 13, m66 and m13 link to each other and m53 links to both, but no link inside the zone reaches m53, whose only incoming link is from m102. A lookup from m66 to m53 uses m66 itself as the nearest member and m66's sub-zone time to m53, which stays 1000; the route through m102 takes 0.9903 plus 0.5340, or 1.5243 seconds.](/figures/f11_zone_gap.svg)

*Exact example from `map_dm6.qc`, generated by a script that checks every link, zone and description it draws; times by the formula of `TravelTime` at 320. The layout is schematic: distance on the page means nothing, and m13 is a map entity whose position is unknown. The links of m66 and m13 to zone 3 are left out. Both `NO_LOOK` links also carry the unnamed bit of value 1 (33 in all).*

The pattern is general. Counting only the files' links and zones, a lookup from one member of a zone to another reads 1000 for 77 such pairs on dm4, 71 on dm6 and 29 on ztndm3, although the link graph has a route each time. The targets are 14, 5 and 2 markers that the zone's own links do not reach from every other member. Thirteen of the 21 have no link from their own zone at all, so they are entered only from another zone. The other eight, all on dm4, are reached from some members and not from others, because the zone's own links do not run from every member to them. Some have the single outgoing link of a teleporter trigger, so we infer that they are teleporters, and a teleporter is never a lookup's destination. Whether the others matter in play depends on what they are, which needs the maps' entity lists. The script `workflow/tools/zone_reach.py` in the book's repository lists them. Our model on the random graphs above cannot say how often this happens on a real map, because it draws each marker's zone at random, so its zones are seldom connected: there most pairs with a route read 1000, and of the rest most matched the shortest time exactly and a few overshot it. The running example is not affected, because zone 12's own links lead from m57 to m58.

For the dm6 duel, from m121 to m58, the lookup is `Z12_marker` then `S8_time_`, because m58 is the eighth `Z12` call in `map_dm6.qc` and so has sub-zone 8. The nearest zone-12 member from m121 is m57 unless some path through the map's own entities is shorter, which we cannot test because their positions are unknown, so `Z12_time` at m121 is at most 0.3643 seconds. Inside zone 12 the markers m57, m122, m120 and m58 form a chain: the links of m57, m122 and m120 that stay in the zone go only to their neighbors in it (m57 to m122, m122 to m57 and m120, m120 to m122 and m58), so `S8_time` at m57 is exactly 0.5190 + 0.4991 + 0.3042 = 1.3223 seconds. The lookup returns at most 1.6866 seconds, which is the sum of the first four rows of [Table 2.7](#table-2-7).

The only task record sits at zone 1. On dm6 zone 1 is the area behind the shut door (m44 to m47 and m112), and every link that enters it from outside carries `DM6_DOOR`: the five links, from m29, m41, m98, m109 and m121, all lead to m112 with descriptions 257, 265, 257, 257 and 256. A recount of the file gives the same five. So `.Z1_task` has the bit set at every marker outside zone 1 that can reach it, and is zero inside it, which makes the test `touch_marker_.Z1_task & DM6_DOOR` in `EvalGoal` (`botai.qc` 208) and in `frogbot_marker_touch` (1061) on dm6 a test of "the bot is outside zone 1" ([§B.5](appendix-b-waypoint-format.md#sec-b-5) gives the rest). On dm4 and ztndm3 nothing sets that bit.

`ExistsPath` (`marker.qc` 222–237) is the other lookup. It compares `to_marker` with each of the six links of `from_marker` and returns whether any is equal. `frogbot_marker_touch` calls it to check whether the marker a bot just touched is the one it was heading for (`botai.qc` 933 and 937). The test reads the file's links directly and uses no times.

## 2.8 Goals, and the stand-in goal for a respawning item {#sec-2-8}

A goal is a kind of item, and the tables answer the question "which member of goal *k* is nearest to this marker, and how long?" through `.Gk_` and `.Gk_time`. Only `.Gk_` is read at run time: `UpdateGoal` reads `touch_marker_.G1_.virtual_goal` and the 23 others twice, at `botai.qc` 356–402 and 478–524. No function outside `marker.qc` reads a `.Gk_time`, because `EvalGoal` computes the time to the chosen item again through the zone lookup above. We infer that the goal tables exist to name the nearest member cheaply, and the zone tables to price it.

An item that is taken stops being a goal until it respawns, and `AssignVirtualGoal` keeps the tables from sending a bot to an empty spot.

*From `marker.qc`, `AssignVirtualGoal()` (Field's code), with the middle of the nest left out.*

```c
void() AssignVirtualGoal =
{
    marker_ = self.Z_head;

    while (marker_)
    {
        test_goal = marker_;
        if (test_goal.nextthink)
        {
            goal_number = marker_.G_;

            test_goal = marker_.P0;
            if ((test_goal.G_ != goal_number) || (test_goal.nextthink))
            {
                test_goal = marker_.P1;
                if ((test_goal.G_ != goal_number) || (test_goal.nextthink))
                {
                    test_goal = marker_.P2;
                                // [lines omitted]
                                {
                                    if ((marker_.nextthink > 0) && (marker_.think == SUB_regen))
                                        test_goal = marker_;
                                    else
                                        test_goal = dropper;
                                }
                            }
                        }
                    }
                }
            }
        }
        marker_.virtual_goal = test_goal;

        marker_ = marker_.Z_next;
    }
};
```

The item that was just taken or respawned is `self`, and the function walks every marker in its zone (`.Z_head`, `.Z_next`). [Figure 2.7](#f12-virtual-goal) draws the nest as three tests. Notice that only the first test asks about the marker itself; the second looks only at its neighbors.

###### Figure 2.7 — `AssignVirtualGoal`: a stand-in for each member of the item's zone {#f12-virtual-goal}

![Flow chart over the members of the item's zone, from self.Z_head along .Z_next. A member that is not waiting is its own virtual goal. For a waiting member, the first of its links P0 to P5, in slot order, with the same goal number and not waiting becomes the stand-in. Otherwise a member whose think is SUB_regen with a positive .nextthink stays its own virtual goal, and anything else gets dropper, worth nothing.](/figures/f12_virtual_goal.svg)

*Flow of `marker.qc` 245–289, generated from and checked against the stored source. `AssignVirtualGoal` is Field's code. "Waiting" means a non-zero `.nextthink`, which a removed item has too (−1).*

In words, a marker that is not waiting on a think is its own virtual goal. One that is waiting (`.nextthink` non-zero, which is how items count down to respawning) is replaced by the first of its six links, in slot order, that has the same goal number and is not waiting. If none qualifies, a marker whose think is `SUB_regen` and whose `.nextthink` is positive stays its own virtual goal, so a bot may wait for it, and anything else, a removed item (`.nextthink` of −1) included, gets `dropper`, whose desire is `goal_NULL` (`botimp.qc` 127–128) and so is worth nothing. A goal number that no marker on the map has also resolves to `dropper`: `Calc_G_time_1` points those `.Gk_` at it. Only the markers of the item's own zone are updated, and an item in no zone has no `.Z_head`, so the function then updates nothing.

Items are the callers: the touch functions call it after setting a respawn time, `SUB_regen` calls it when the item comes back, `PlaceItem` calls it once, and `MatchStartItem` calls it at the start of a match. [Chapter 4](04-choosing-a-goal.md#sec-4-3) explains what `UpdateGoal` does with the result: it prices only the nearest member of each goal number, or that member's stand-in.

The lookups and the stand-in search are general logic over the map's data. [Table 2.11](#table-2-11) records them, with the fixed table sizes that bound every map.

###### Table 2.11 — Inputs of the lookups {#table-2-11}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `Zn`, `Set_sub_arrival_time` | sub-zone index is the order of calls | general logic over map data | | |
| `Zn_marker`, `Sn_time_` | zone time plus in-zone time | general logic over map data | | |
| `AssignVirtualGoal`, `ExistsPath` | stand-in search in slot order; link adjacency | general logic over map data | | |
| table sizes | 6 links, 24 goals, 16 zones, 32 sub-zones, 300 markers, queue blocks of 50 | tuned constant | counts | none recoverable; QuakeC has no arrays |

## 2.9 The dm6 duel: what the bot has before its first move {#sec-2-9}

On dm6 the loader runs 124 markers, 446 links and 168 described links through the steps above. The five markers of the duel's route all sit in zones 9 and 12, and [Table 2.7](#table-2-7) is the part of the graph that matters: one link that crosses from zone 9 to zone 12 by a jump, and three that stay in zone 12. [Figure 2.8](#f13-dm6-fragment) draws that fragment as the loader leaves it: markers by number with their zones and goals, links with their description bits and seconds. The six waypoints Field placed are drawn at their stored coordinates, seen from the side, because they all lie within five units of one line across the map. Notice the climb: m57 stands 96 units above m121, which is why the one link between them carries four description bits, while the time on it is only the straight-line distance.

###### Figure 2.8 — The dm6 duel's part of the waypoint graph {#f13-dm6-fragment}

![Side view of six waypoints at their stored coordinates. m58, m120, m122 and m57 lie on a raised walkway in zone 12; m121 in zone 9 is 96 units below m57; m112 in zone 1 is far below. The duel's route m121, m57, m122, m120, m58 is drawn heavy with link times 0.3643, 0.5190, 0.4991 and 0.3042 seconds; the first link carries DIFFICULT, WAIT_GROUND, JUMP_LEDGE and LOOKAHEAD and the second HIGH_ENOUGH. m121 also links to the door entity m41 and the item m23, goal 11, in zone 9, and to m112 with DM6_DOOR in 0.8278 seconds. Zone 1 holds m112 and the map entities m44, goal 5, m45, m46 and m47, goal 6, entered from m112.](/figures/f13_dm6_fragment.svg)

*Map view generated from `map_dm6.qc`; the script checks every marker, zone, goal, link and description it draws, and the times use the formula of `TravelTime` at 320 ([Table 2.7](#table-2-7)). The six placed waypoints are at their x and height coordinates on one scale; their y coordinates differ by at most 5 units. The map's own entities (m41, m23, m44 to m47) have no stored position and are placed schematically, inside dotted outlines. Heavy links are the route the bot takes later in the duel ([Chapter 5](05-following-a-route.md)). Left out: the other links of m57, m122, m120 and m58 (m57 also links to m23, m121, m109 and m41, and m58 to six markers in other zones), and the links among zone 1's entities.*

The bot's first decisions read these tables through `BestEnemy` and `UpdateGoal` ([Chapter 3](03-noticing-an-enemy.md) and [Chapter 4](04-choosing-a-goal.md)), but they were complete before it existed. At m121 the loader has stored, among 72 times, a time to the nearest zone-12 member (m57, at most 0.3643 s), a time to zone 1 of at most 0.8278 s whose `.Z1_task` includes `DM6_DOOR`, and the stored goal numbers of the items it can reach. Which of m1 to m51 is the rocket launcher, which the opponent's likely spawn spot, and what their positions are remain unknown without dm6's entity list.

## 2.10 What the load stage depends on {#sec-2-10}

The decisive inputs of this chapter sit in four tables beside the code they feed: the marker's box and point in [Table 2.3](#table-2-3), the waypoint file's data in [Table 2.6](#table-2-6), the route computation in [Table 2.9](#table-2-9) and the lookups in [Table 2.11](#table-2-11). The `LoadMarkers` dispatch on the map name is counted in [Chapter 1](01-one-server-frame.md#sec-1-8) and not again here. Together the tables hold 9 rows of map data, 7 tuned constants (one of them id's), 6 derived constants, no skill settings and 7 rows of general logic, and 1 server-option row, counted at default settings.

The picture is clear. Everything the bot knows about where it can go is typed in: markers, links, descriptions, zones, goals and one door. Everything the bot knows about how long it takes is computed from those and from one engine setting, `sv_maxspeed`, by logic that does not look at the map's name. Most of the tuned numbers in the load stage are capacities and batch sizes. The two of Field's that bear on the routes themselves are 0.5 seconds for a teleporter and 1000 for "no route"; id's 27-unit lift moves a teleport destination's point.

## What this means in practice {#practical-meaning}

The travel times come from the connections, so nobody has to type one. Correct a connection, rebuild the mod, and the next time the level loads every route that uses it is corrected too.

The weakness is that the times describe the file and not the level. A route through a shut door looks as quick as one through an open door. Stairs and jumps cost no more than flat ground of the same length. A connection that nobody drew does not exist when the bot chooses a route.

To play on a new map, look for a published file before you write one. [§B.9](appendix-b-waypoint-format.md#sec-b-9) lists 107 other maps whose files compile into this version. A file fits only the build of the level it was made for, because it refers to the level's own items by their order. The code will not warn you about most mistakes, so watch the bots play before you trust a file.

If you write QuakeC, a new map needs the pieces of [§B.8](appendix-b-waypoint-format.md#sec-b-8): a map function with waypoints, links, descriptions, zones and goals, its declaration and a branch in `LoadMarkers`, the name in `InvalidMap`'s message, and the file in `preprogs.src`. A port to another mod must carry the loader with the data. The loader needs a queue that the mod's spawn functions fill, the `FL_MARKER` and point conventions of [§2.3](#sec-2-3), and 72 named fields per marker for the route times. If you change the speed model, the place is `TravelTime`: one line sets the time for every ordinary link, and the relaxation, the zone scheme and every reader take it as given.

Check the data with tools, because the code does not. A marker without a zone, a link to an entity that is not a marker, a zone of more than 32 markers, or a zone whose own links do not reach one of its members can load without an error and give wrong times. The script `workflow/tools/waypoints.py` reports a marker with links and no zone and a zone of more than 32 markers. `workflow/tools/zone_reach.py` reports each member that others in its zone cannot reach, and how many cannot. A link to a non-marker needs the level's entity list.

## 2.11 Other implementation details {#sec-2-11}

### How waypoint files are made {#waypoint-editor}

The three shipped files were made inside the game. Field's source has a third build option, `MANUAL`, which compiles a waypoint editor into the NetQuake version (`FrogbotManual`, `SaveMarkers` and the rest of `marker.qc` from line 1411). The mapper walks through the level, places waypoints and links them with impulse commands, and `SaveMarkers` then prints the result to the console as QuakeC. The printout is pasted into a waypoint file and the mod is compiled again. Field's source notes (Field, 1998i) describe the steps, and [§B.8](appendix-b-waypoint-format.md#sec-b-8) gives the rules that a finished file has to keep. The editor's own code is outside this book.

A separate Windows program of 1998, the *Frogbot Editor* or *FBEdit*, has a similar name and a different job. Its help file says that it "was designed to make bot files" (*Frogbot Editor*, 1998). Those are the `.bot` profiles that give a bot its name, colors and skill. It does not make waypoints.

### Names that belong elsewhere

`check_marker`, `marker_touch` and `LocateMarker` in `marker.qc` decide which marker a bot is near, and [§5.3](05-following-a-route.md#sec-5-3) explains them. The `.T` marker type, which the loader leaves alone, is read by `CanJumpOver` ([Chapter 8](08-avoiding-hazards.md)), by the dynamic-item code ([Chapter 4](04-choosing-a-goal.md)) and by one pre-game branch of `T_Damage` (`combat.qc` 176), where a bot that is hit while invincible and whose touch marker is `UNREACHABLE` kills itself before the match starts. The editor's constants `NUMBER_GOALS`, `NUMBER_ZONES` and `NUMBER_SUBZONES` (`defs.qc` 1664, 1684 and 1711) record 24, 16 and 32 but only the editor reads them; the shipped loader's limits are the unrolled lists above. `info_player_deathmatch` also carries capture-the-flag precaching, inside lines Field marks `// CTF`.

## 2.12 What changed in Frogbot 0.13 {#sec-2-12}

In 0.13, Field's later test version, the loader is rewritten and the maps are the same three. `LoadMarkers` is replaced by `LoadMap` (`loadmap.qc`), which tries one `#ifdef MAP_...` branch per map name and finds only dm4, dm6 and ztndm3 enabled in the stored `maps.h`. `TravelTime` moves to `route_calc.qc` and changes in three ways: a link out of a teleporter takes 0 seconds, a link that starts or ends at a marker whose `.T` has `T_WATER` is marked `WATER_PATH` and divided by a separate `sv_maxwaterspeed`, and a `JUMP_LEDGE` link also gets `NO_DODGE` in its description. Link times are computed in 0.13's `Calc_G_time_2`, so the stage names no longer line up one for one. 0.13's `route_calc.qc` declares fifteen stages, `Calc_G_time_path` to `Calc_G_time_14`, where 0.12c has two. The first new one, `Calc_G_time_3_path`, relaxes sub-zone times as here and also records the next marker on each route (`.S1_next` and the like); we did not read the later stages. `route_lookup.qc` keeps the `S1_time_` to `S32_time_` lookups, adds an error function that returns 1,000,000, and adds functions such as `SightMarker` that trace lines between markers. The file format widens too: a marker can have eight links instead of six, and a map 24 zones instead of 16, so a waypoint file that uses the extra ones does not compile into the Frogbot ([§B.9](appendix-b-waypoint-format.md#sec-b-9)). Waypoint files are still hand-made: today's KTX bots read one file per map ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)).
