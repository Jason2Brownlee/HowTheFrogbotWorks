---
title: "Chapter 2: The waypoint graph and its route times"
weight: 20
---

*What does the bot know about a map before its first move, and which of that knowledge is typed in by hand?*

It knows a list of places and the connections between them. Each place, called a *waypoint*, has a position, up to six onward connections and notes on any connection that is hard to follow. If the bot can fetch something there, the waypoint usually has a goal number too. Nothing else about the level's shape is given to the bot in advance.

Almost all of this is prepared by hand, one map at a time. Field did it for three maps, dm4, dm6 and ztndm3. The level itself supplies only its own items, spawn points, doors and teleporters, with their positions.

What the code works out is time. As the level starts, it computes how long the trips between waypoints should take, assuming a straight run at full speed along each connection and a fixed half second for a teleporter. Those times are only as good as the connections, and they never change during play.

## 2.1 A graph, filled in once {#sec-2-1}

### The graph

Start with the abstract object. A *directed graph* is a set of vertices joined by one-way edges. It is *weighted* when each edge has a number, here a time in seconds. The Frogbot's map is a directed, weighted graph in which no vertex has more than six outgoing edges.

[Figure 2.1](#f44-tiny-graph) is a tiny one, with four vertices and four edges. We can go from A to D in two ways, directly in 3 seconds or by way of B in 2. We can go from C to A, but not back. The rest of the chapter is about finding the quicker way for every pair that matters, and storing the answer.

###### Figure 2.1 — A small directed, weighted graph {#f44-tiny-graph}

![Four markers in a row, C, A, B and D. One-way links run from C to A, A to B and B to D, each taking 1 second, and another runs from A over B to D and takes 3 seconds. The same links are written below as A.P0=B, A.P1=D, B.P0=D and C.P0=A.](/figures/f44_tiny_graph.svg)

*An invented example in the style of the book's map views, with letters for marker numbers. The layout is schematic. The line below the graph uses the form of a waypoint file. The figure's script runs the passes of [Table 2.8](#table-2-8) on this graph and checks them.*

The Frogbot has its own word for each part.

- **A vertex is a *marker*.** It is an entity that carries the flag `FL_MARKER`, which is how the routing code recognizes a waypoint. Some markers are the map's own entities (items, spawn points, doors, teleporters). The others are the waypoints that Field's file adds.
- **An edge is a *link*.** A marker keeps its outgoing links in six fields, `.P0` to `.P5`. A way back is a second link, stored on the other marker.
- **An edge can have a *description*.** It is a set of bits in `.D0` to `.D5` that say how to follow the link, for example by jumping.
- **The weight is a *travel time*.** The code computes it for each link and stores it in `.P0_time` to `.P5_time`.

The first three come from the map and its waypoint file. Only the weights are calculated.

### When it is filled in

The load in this chapter runs once, in the first moments of a level and before any Frogbot is added. Every later chapter reads what it leaves behind: `BestEnemy`, `UpdateGoal`, `EvalPath` and `frogbot_marker_touch` all look up route times in the tables built here.

The entry point is `LoadMarkers` (`marker.qc`), the last statement of `InitFrogbots` ([§1.2](01-one-server-frame.md#sec-1-2)). `worldspawn` schedules `InitFrogbots` as a think 0.2 seconds ahead, by which time the engine has run every spawn function of the map. The rest of the load is spread over frames, because the QuakeC interpreter limits a single call. Field's comments in `AddToQue_apply`, `Calc_G_time_1` and `Calc_G_time_2` all read "Max 100000 commands in a function call".

[Figure 2.2](#f06-load-pipeline) draws the load in five bands, one for each moment at which part of it runs. The [diagram key](00-diagram-key.md) explains the shapes. Notice that only band 2 reads the waypoint file. Every band after it computes from what band 2 stored.

###### Figure 2.2 — The waypoint load across frames {#f06-load-pipeline}

![Call graph in five time bands. At map load worldspawn schedules dropper's think 0.2 seconds ahead and each map entity's spawn function calls AddToQue, which numbers it. When dropper thinks, InitFrogbots calls LoadMarkers, which runs map_dm6, map_dm4 or map_ztndm3 and then spawn_load twenty times; any other map stops the load. On the next engine pass the first loader runs Calc_G_time_1, which calls TravelTime once per link. On each later frame each of the twenty loaders runs Calc_G_time_2, which calls Calc_G_time_2_apply once per link, until a whole pass changes nothing. Afterwards BestEnemy, EvalGoal, UpdateGoal, EvalPath and frogbot_marker_touch call the zone and sub-zone lookups and ExistsPath, and items call AssignVirtualGoal.](/figures/f06_load_pipeline.svg)

*Call graph of the QuakeWorld build, generated from the project's function inventory and checked against `world.qc`, `lists.qc`, `marker.qc` and `botai.qc`. Bands run down the page in time, and calls run left to right within a band. All of it is Field's code except `worldspawn`. Band 2 is detailed in [§2.4](#sec-2-4), bands 3 and 4 in [Figure 2.3](#f08-first-pass) and [Figure 2.4](#f09-relax-think), and band 5's lookups in [Figure 2.5](#f10-zone-lookup).*

The waypoint code is Field's throughout, and [§C.7](appendix-c-function-index.md#sec-c-7) lists its functions with their callers. Nothing in `marker.qc` outside the `MANUAL` build branches on `QUAKE` or `QUAKEWORLD`, so everything below holds for both builds.

## 2.2 The data on a marker {#sec-2-2}

Everything the loader knows about a marker is a field on that entity. Three of the words in the tables below need a definition first.

- **Zone.** A group of markers, numbered 1 to 16, that the author of the waypoint file put together. The routing code uses a zone as a coarse destination: "how long to zone 12?"
- **Sub-zone.** A marker's index within its zone, from 1 to 32. The name suggests a smaller area, but a sub-zone is one marker. m58 is the eighth marker of zone 12, so it is sub-zone 8 of that zone.
- **Goal number.** A number from 1 to 24 for a group of items that the bot can treat as alternatives, such as several boxes of the same kind. It lets the bot ask for the nearest of them.

[Table 2.1](#table-2-1) lists what is supplied from outside.

###### Table 2.1 — What a waypoint file sets on a marker {#table-2-1}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.P0` to `.P5` | six entity fields | the markers this one links to | `mK.Pn=mJ` | `Calc_G_time_1`, `Calc_G_time_2`, `AssignVirtualGoal`, `ExistsPath`, `frogbot_marker_touch`, `EvalPath`, `BestLook` |
| `.D0` to `.D5` | six numbers, used as bits | how to follow each link ([Table B.2](appendix-b-waypoint-format.md#table-b-2)) | `mK.Dn=V` | `Calc_G_time_2`, `frogbot_marker_touch`, `BestLook` |
| `.Z_` | one number | zone | `Zn(mK)` | `Calc_G_time_1`, `Calc_G_time_2_apply`, `EvalGoal`, `frogbot_marker_touch` |
| `.G_` | one number | goal number, on an item | `Gn(mK)`, or the item's spawn function | `AssignVirtualGoal` |
| `.T` | one number, used as bits | marker type | `mK.T=V` | `CanJumpOver`, `T_Damage`, `LocateDynamicItem`, `InitDynamicItem` |
| `.view_ofs_z` | part of a vector field | height of the marker's point ([§2.3](#sec-2-3)) | the entity's spawn code; `mK.view_ofs_z=V` where the file overrides it | every function that uses the point |

*All of it is map data in the book's classes. Field names are from `defs.qc` (1544 to 1730), and the statements in the Writer column are those of [Table B.1](appendix-b-waypoint-format.md#table-b-1).*

From these the loader answers three questions for every marker, before play begins:

1. Which member of goal number *k* is nearest, and how many seconds away is it?
2. Which member of zone *n* is nearest, and how many seconds away is it?
3. Inside my own zone, how many seconds away is the zone's *i*-th member?

QuakeC of this period has no arrays, so each table of answers is a run of separately named fields, and the loader repeats one line per field. [Table 2.2](#table-2-2) lists them.

###### Table 2.2 — What the loader computes for a marker {#table-2-2}

| Name | Storage | Meaning | Writer | Reader |
|---|---|---|---|---|
| `.P0_time` to `.P5_time` | six numbers | seconds to follow each link | `Calc_G_time_1`, from `TravelTime` | `Calc_G_time_2`, `frogbot_marker_touch` |
| `.G1_` to `.G24_` | 24 entity fields | question 1: nearest member of each goal | `Gn`, `Calc_G_time_1`, `Calc_G_time_2_apply` | `UpdateGoal` |
| `.G1_time` to `.G24_time` | 24 numbers | question 1: seconds to it | `Calc_G_time_1`, `Calc_G_time_2_apply` | the route computation only |
| `.Z1_` to `.Z16_` | 16 entity fields | question 2: nearest member of each zone | `Zn`, `Calc_G_time_1`, `Calc_G_time_2_apply` | `Z1_marker` to `Z16_marker` |
| `.Z1_time` to `.Z16_time` | 16 numbers | question 2: seconds to it | `Calc_G_time_1`, `Calc_G_time_2_apply` | `Z1_marker` to `Z16_marker` |
| `.S1_time` to `.S32_time` | 32 numbers | question 3: seconds to each member of the marker's own zone, staying inside it | `Calc_G_time_1`, `Calc_G_time_2_apply` | `S1_time_` to `S32_time_` |
| `.Z1_task` | one number, used as bits | the descriptions along the route into zone 1, ORed together | `Calc_G_time_2_apply` | `EvalGoal`, `frogbot_marker_touch` |
| `.S_` | one number | the marker's own sub-zone | `Set_sub_arrival_time` | `Calc_G_time_1` |
| `.Z_head`, `.Z_next` | two entity fields | first and next member of the zone | `Zn` | `AssignVirtualGoal` |
| `.zone_marker`, `.sub_arrival_time` | two function fields | the lookup functions for this marker as a destination | `Zn`, `Set_sub_arrival_time` | `BestEnemy`, `EvalGoal`, `EvalGoal2`, `UpdateGoal`, `EvalPath`, `frogbot_marker_touch`; `NonTeleport` uses only the first |
| `.virtual_goal` | one entity field | stand-in while an item is respawning ([§2.8](#sec-2-8)) | `AssignVirtualGoal`, during play too | `UpdateGoal` |

*All of it is derived from the data of [Table 2.1](#table-2-1) and the order of the file's calls. Each marker carries 24 + 16 + 32 = 72 times to destinations, plus the 24 + 16 entities that say which member each goal or zone time leads to.*

The numbered markers themselves are 300 global entity variables, `m1` to `m300` (`defs.qc`), which the waypoint file uses to name markers. [Appendix B](appendix-b-waypoint-format.md) gives the file's grammar and its per-map tables. This chapter explains only what the loader does with them.

## 2.3 A marker has a box and a point {#sec-2-3}

A marker does two jobs. It has to notice a player who arrives, and it has to be somewhere, so that a distance to it means something. It therefore has a *box*, which the engine's touch code uses, and a *point*, the position that every route time measures to.

The route code finds the point by adding two fields, `absmin + view_ofs`. `absmin` is the lowest corner of the entity's box in the level, and `.view_ofs` is an offset that the marker's spawn code chose. Take m57, which `map_dm6.qc` places at (710, −1089, 56).

1. Its box runs from (−80, −80, −24) to (80, 80, 32) around that origin, 160 units wide in x and y and 56 high. The lowest corner is (630, −1169, 32).
2. The engine widens the box of an ordinary entity by one unit in every direction, so `absmin` is (629, −1170, 31).
3. `.view_ofs` is (81, 81, 25). The sum is (710, −1089, 56), which is the origin again.

So the odd-looking 81, 81, 25 is the box's half-width and depth plus the engine's one unit, and it makes the point of a placed waypoint its origin.

This reading is ours, since the code never says it. The widening is in `SV_LinkEdict` (id's `world.c`), and we took it from id's NetQuake source rather than the QuakeWorld server's copy.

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

A waypoint file's `N('x y z')` calls `spawn_marker` and then `AddToQue`, which numbers the new marker.

### The other kinds of marker

Every other marker uses the same sum with other numbers.

- A **deathmatch spawn point** (`info_player_deathmatch`) uses the box and offset above, so its point is its origin. So does a **teleport destination** (`info_teleport_destination`, finished by `GetSource`), after its origin has been raised 27 units.
- An **item** (`StartItem`, then `PlaceItem`) has its point in the middle of its box and 25 units above the floor.
- A **teleporter** (`trigger_teleport`) has its point in the middle of its box and 24 units above the bottom.
- A **door, button, platform or train** that the routing uses has its point 24 units above its top (`set_view_ofs_z`).

[Table 2.3](#table-2-3) gives the numbers behind each. [Appendix B](appendix-b-waypoint-format.md#entity-points) shows the code and works through the cases in which an entity never becomes a marker.

###### Table 2.3 — Inputs that place a marker's box and point {#table-2-3}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `spawn_marker`, `info_player_deathmatch`, `GetSource` | box | tuned constant | (−80, −80, −24) to (80, 80, 32) units | we infer a forgiving touch |
| `spawn_marker`, `info_player_deathmatch`, `GetSource` | `.view_ofs` (81, 81, 25) | derived constant | units | the engine's one-unit box widening |
| `PlaceItem` | `.view_ofs` x, y 31 | derived constant | 15 + 16 units | the engine's 15-unit item widening plus half a 32-unit box |
| `PlaceItem` | `.view_ofs` z 25 | derived constant | units above the floor | 24 + 1 by the convention of the other markers (inferred); `FL_ITEM` does not widen z, so the point is 25 above the floor |
| `trigger_teleport` | `.view_ofs`: half the widened extent, z 25 | derived constant | units | the engine's one-unit widening; the point is the box's middle in x and y, 24 above its bottom |
| `GetSource` | destination origin raised `+ 27` | tuned constant (id's) | 27 units | id's `info_teleport_destination` raises it by the same amount |
| `set_view_ofs_z` | `+ 23` and half extents | derived constant | units | we infer 24 − 1, a player's origin height less the widening |
| spawn functions | which entity kinds queue and set `FL_MARKER` | general logic over the BSP | | |
| `PlaceItem`, `info_player_deathmatch` | `FL_REMOVE` by `deathmatch` mode or the `powerup` option (value 1 of `samelevel`, off at an assumed default of 0); rune precaching | server option | | outside the count |

### Removed items and the numbering

An item that a server setting removes keeps its place in the graph. It is invisible and never comes back, but it still gets `FL_MARKER` and its number, so links through it keep working. `AssignVirtualGoal` treats it as an item that is waiting ([§2.8](#sec-2-8)).

Every kind of marker calls `AddToQue`, which numbers the entities in spawn order. That is why a waypoint file is valid for one build of one map: a map's own entities take `m1` upward in the engine's spawn order, and `N` waypoints take the numbers after them ([§B.2](appendix-b-waypoint-format.md#sec-b-2)). The queue holds 300 numbers. `AddToQue_apply` stores nothing past the 300th entity and, outside the `MANUAL` build, says nothing. No supported map comes near the limit: the largest, ztndm3, has 132 markers.

## 2.4 What the loader reads from a waypoint file {#sec-2-4}

A waypoint file is a QuakeC function that is nothing but data. It places the waypoints with `N`, closes the numbering with `LSQ`, and then sets fields on one marker after another. Here is everything `map_dm6.qc` says about m121, the marker where the running example's route begins.

*Reformatted from `map_dm6.qc`, line 24. The file puts many statements on one line; here each has its own.*

```text
Z9(m121);
m121.P0 = m57;
m121.P1 = m41;
m121.P2 = m23;
m121.P3 = m112;
m121.D0 = 3204;
m121.D3 = 256;
```

The first statement puts m121 in zone 9. The next four are its links, and the last two describe the first and fourth of them. [Table 2.4](#table-2-4) reads them as edges of the graph.

###### Table 2.4 — The links of m121 {#table-2-4}

| Slot | Leads to | What is there | Description |
|---:|---|---|---|
| 0 | m57, zone 12 | a waypoint on the raised walkway | 3204: `DIFFICULT`, `WAIT_GROUND`, `JUMP_LEDGE` and `LOOKAHEAD` |
| 1 | m41, zone 9 | the door that has to be shot open | none |
| 2 | m23, zone 9 | an item with goal number 11 | none |
| 3 | m112, zone 1 | a waypoint behind that door | 256: `DM6_DOOR` |

*From `map_dm6.qc`. The bits are explained in [Table B.2](appendix-b-waypoint-format.md#table-b-2). Two of the six slots are empty.*

Nothing in the file is a time. The records of the other markers look the same, with a few statements that m121 does not need. `dm6_door=m41` names the door that dm6's code watches, and `m124.T=1` marks m124 `UNREACHABLE`. The door's own record is longer: six links, five of them with `JUMP_LEDGE` set (descriptions 1024, 1025 and 3076) and one with `DM6_DOOR` (265).

The three files differ in size and in how much Field annotated, as [Table 2.5](#table-2-5) shows. [Table B.3](appendix-b-waypoint-format.md#table-b-3) gives the remaining counts.

###### Table 2.5 — What each waypoint file supplies {#table-2-5}

| | dm4 | dm6 | ztndm3 |
|---|---:|---:|---:|
| Markers (map entities + placed waypoints) | 114 (54 + 60) | 124 (51 + 73) | 132 (51 + 81) |
| Links (`.P0` to `.P5`) | 331 | 446 | 467 |
| Described links (`.D0` to `.D5`) | 26 | 168 | 10 |
| Zones | 12 | 13 | 11 |
| Goal numbers written | 18 | 16 | 20 |
| Markers with a zone | 113 | 123 | 131 |

*Counted from the three waypoint files with `grep` and again with `workflow/tools/waypoints.py`; the two agree. The split between map entities and waypoints is the reading of [§B.2](appendix-b-waypoint-format.md#sec-b-2), which could be checked against the level file only for ztndm3.*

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

### Choosing the file

`LoadMarkers` runs inside `dropper`'s think, in band 2 of [Figure 2.2](#f06-load-pipeline). It does two things:

```text
compare the map's name with the three supported names
    call the matching map function
    no match: record that the map is invalid, and stop
make twenty small entities whose thinks will compute the routes
```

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

The names of the three map functions, `map_dm6`, `map_dm4` and `map_ztndm3`, are the whole of the code's knowledge of which levels it can play. Which maps exist is map data.

`spawn_load` gives each loader entity a think of `Calc_G_time_2` and a `nextthink` of 0.001, a time long past, so the engine runs the think on its next pass. The last line makes the first of them run `Calc_G_time_1` instead.

### An unsupported map

Any other map name sets `invalid_map` and `load_frogbots` and returns without starting the route computation, so `markers_loaded` stays false. `InvalidMap` then tells a human who asks for a bot (through `AddBot`, `BecomeBot` or `LoadPlayer_apply`) that the supported maps are dm4, dm6 and ztndm3. The comment above `LoadMarkers`, "Make sure InvalidMap is updated!!!", records that the list of maps exists in two places.

## 2.5 From links to seconds {#sec-2-5}

The time for a link is distance divided by speed. For m121 to m57 the two points are 116.57 units apart, and at 320 units per second that takes 0.3643 seconds. One kind of link is different: going through a teleporter takes half a second, wherever it leads.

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

`m` is the marker the link starts from, `m_pos` is its point and `to_marker` is the link's target. Field's comment, "destination is only path", says why distance does not matter for a teleporter: its one link leads to its destination. The 0.5 is a tuned constant.

The speed `sv_maxspeed` is a derived constant. `CheckParameters` (`botimp.qc` 532–551) forces the cvar to at least 320 and at most 400 units per second, so the default and the floor are both 320.

This is the whole model of how long a step takes. Height counts as distance, but nothing else does. Stairs, ledges, jumps, doors, water and acceleration all cost what a straight run of the same length would, and a bot is assumed to run at full speed.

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

### The first pass over the markers

The first loader's think, `Calc_G_time_1`, visits every entity once and prepares each marker for the search that follows:

```text
for each entity that is a marker:
    if it is in a zone:
        for each of its links: store the link's travel time
    for each goal number and zone:
        if the marker is itself a member: time 0, nearest member is itself
        otherwise: time 1000, nearest member is "none"
    for each sub-zone except its own: time 1000
```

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

The loop is over every entity (`nextent`), and `FL_MARKER` picks out the markers. After the link times, the same visit writes the starting values.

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

A member of goal *k* was passed to `Gk`, so its `.Gk_` already points at itself and its `.Gk_time` has the default of 0. Every other marker gets 1000 and the sentinel entity `dropper`. Zones work the same way. Sub-zone times are 1000 for every sub-zone except the marker's own, `.S_`.

The value 1000 stands for "no route". It is a tuned constant, and a real route of 1000 seconds or more could not be stored.

The statement `m.touch_marker = m` makes each marker its own touch marker, so an item or a door used as a goal needs no lookup to find the waypoint it sits at (`EvalGoal` reads `goal_entity.touch_marker`). The pass ends by pointing the first loader at `Calc_G_time_2` and resetting the cursor.

### A marker without a zone

The zone test guards only the link times. A marker without a zone still gets its starting values, but every one of its links keeps a time of zero. That is why the file must zone every marker that has links ([§B.3](appendix-b-waypoint-format.md#sec-b-3)). [Figure 2.3](#f08-first-pass) shows where the test sits in the visit.

###### Figure 2.3 — The first loader's think: `Calc_G_time_1` and `TravelTime` {#f08-first-pass}

![Flow chart. For each entity: if it lacks FL_MARKER, move on. If it is a marker in a zone, call TravelTime for each link that is set and store .Pn_time; TravelTime gives 0.5 seconds if the link starts at a trigger_teleport and otherwise the distance divided by sv_maxspeed, 320 to 400. Every marker then gets its starting values, 0 for its own goal, zone and sub-zone and 1000 with dropper for the others, and itself as touch marker. At the end of the entity list the first loader switches to Calc_G_time_2.](/figures/f08_first_pass.svg)

*Flow of `marker.qc` 403–409 and 417–565, generated from and checked against the stored source. Both functions are Field's code. The whole entity list is visited in one think; the batch counter in the source is commented out.*

## 2.6 Shortest times by relaxation {#sec-2-6}

Two results are easy to confuse, so we separate them now. This section computes *exact* shortest times, but only to the 72 destinations of [§2.2](#sec-2-2): goals, zones and members of the marker's own zone. [§2.7](#sec-2-7) then combines two of those times into an estimate for *any* pair of markers. The estimate can be exact, too long or missing altogether. The guarantee in this section does not extend to it.

### Relaxation on a tiny graph

Suppose we want the time from every vertex of [Figure 2.1](#f44-tiny-graph) to D. Each vertex keeps the best time it knows. D knows 0, and the others start at 1000, meaning "no route yet". Then we go round the vertices and apply one rule to every link:

```text
if (time of this link) + (best time of the vertex it leads to) < (my best time):
    my best time = that sum
```

This is called *relaxing* the link. We repeat until a whole pass changes nothing. [Table 2.8](#table-2-8) shows the best times after each pass, visiting A, B, C and D in that order.

###### Table 2.8 — Best known seconds to D, pass by pass {#table-2-8}

| | A | B | C | D | Changed? |
|---|---:|---:|---:|---:|---|
| Start | 1000 | 1000 | 1000 | 0 | |
| Pass 1 | 3 | 1 | 4 | 0 | yes |
| Pass 2 | 2 | 1 | 3 | 0 | yes |
| Pass 3 | 2 | 1 | 3 | 0 | no, so stop |

*Computed on the graph of [Figure 2.1](#f44-tiny-graph) with the rule and the visiting order of the Frogbot's code.*

In pass 1, A finds only the direct link of 3 seconds, because B knows nothing yet when A is visited. B then learns 1. C is visited after A, so it already uses A's new time and gets 1 + 3 = 4. In pass 2, A tries B again and improves to 1 + 1 = 2, and C follows to 3. Pass 3 finds nothing to improve, and the times are final.

This is the *Bellman–Ford* algorithm in its distance-vector form. News of a better route travels backward along the links, one or more links per pass, until everybody has heard it.

### The same rule for 72 destinations

The Frogbot runs this for all 72 destinations at once. For a goal or a zone several markers start at 0, one for each member, so the answer is the time to the nearest of them. The code also remembers which member that is.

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

`m` is the marker being updated, `m_P` the marker at the far end of one of its links and `P_time` that link's time. Each line is the rule above for one destination. When it finds an improvement it stores the new time, copies the nearest member from the neighbor (`.G1_` and `.Z1_`) and sets `no_change` false. The test is strict, so a tie changes nothing.

There are 24 goal lines, 32 sub-zone lines and 16 zone lines, 72 per link, and each looks like the ones shown. Two kinds differ.

- Sub-zone times are updated only across a link inside one zone (`m.Z_ == m_P.Z_`), so they count only routes that stay in the zone.
- The line for zone 1 also sets `.Z1_task` to the link's description ORed with the neighbor's own, so that the whole route into zone 1 leaves a mask of the descriptions along it. Only zone 1 has this field.

### Spreading the passes over frames

By our count a pass over dm6 would exceed the limit on one QuakeC call. `Calc_G_time_2` therefore works in batches. Twenty loader entities share one cursor, `m`, and each does this once per frame:

```text
repeat:
    if the entity at the cursor is a marker: relax its six link slots
    move the cursor on
    if that was the last entity:
        if the pass changed nothing: the tables are final, finish
        otherwise: begin a new pass from the first entity
until 40 markers have been visited
```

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

[Figure 2.4](#f09-relax-think) draws one think and, on the right, the test the apply function repeats. Notice the two exits: a think stops after 40 markers, but the load stops only when the cursor wraps after a pass that changed nothing.

###### Figure 2.4 — One loader think in the later frames: `Calc_G_time_2` {#f09-relax-think}

![Flow chart. From the shared cursor m: for a marker, call Calc_G_time_2_apply for each of six slots and count the marker; move m to the next entity. At the end of the entity list, if no_change is still true, set markers_loaded and remove the loaders; otherwise set no_change true and begin a new pass. After 40 markers, return until the next think. The apply function, for each of 24 goals, 16 zones and, inside one zone, 32 sub-zones, stores the time through the link and the member it leads to when that time is strictly less than the stored one, and sets no_change false.](/figures/f09_relax_think.svg)

*Flow of `marker.qc` 584–747, generated from and checked against the stored source. Both functions are Field's code. The apply function does nothing for an empty slot. Only zone 1's test also stores the route's descriptions (`.Z1_task`).*

When the tables are final, `markers_loaded` becomes true and `load_frogbots` is set, which lets `AddBot` accept bots ([§1.2](01-one-server-frame.md#sec-1-2)) and makes `StartFrame` call `LoadFrogbot`. The loader entities are then removed, following their chain through `.next`.

### Why the times are the shortest

The code supports the name Bellman–Ford on two grounds: it relaxes every edge pass after pass, in entity order, and its stopping rule is "a pass with no change". It differs from the textbook version in running all 72 destinations at once, in updating in place, and in storing the nearest member as well as the time.

Given non-negative link times, which `TravelTime` always produces, this stops. Each change lowers a value that cannot go below zero, and a value can only be lowered to the length of some path, of which there are finitely many. The longest shortest route has at most as many links as the map has markers, so at most that many passes are needed, and one more finds nothing to change.

When it stops, each goal and zone entry is the shortest time over the link graph from that marker to the nearest member of the destination. Each sub-zone entry is the shortest time over the links that stay inside the marker's own zone, or 1000 if there is no such route.

We checked this argument, though not the game, with a model of the loops in Python on 30 random graphs the size of dm6, using the same 20 loaders, 40 markers per think, shared cursor and stopping rule. Every goal, zone and sub-zone table equalled the shortest times from Dijkstra's algorithm, taken over the zone's own links for a sub-zone table. The model is the script `workflow/tools/route_model.py` in the book's repository.

### Where the guarantee ends

The guarantee has limits that follow from the code.

- **The times are static.** The tables are computed once. Descriptions, items, doors, enemies and a later change of `sv_maxspeed` do not alter them, so a route through the shut dm6 door still counts as short. The readers refuse such a link at run time ([§B.4](appendix-b-waypoint-format.md#sec-b-4)).
- **Only markers that are markers when the loop runs are initialized.** `Calc_G_time_1` skips any entity without `FL_MARKER`. A link to such an entity would read zero for every destination, and the code has no guard. Whether any link on the three maps does this cannot be checked without the maps' entity lists.
- **A marker with links and no zone** keeps link times of zero, as [§2.5](#sec-2-5) noted.
- **The first loader has to run first.** Relaxation on uninitialized times would read zeros. The first loader is the first of the twenty entities spawned, and we infer from the engine's order of thinks (not checked here) that it runs `Calc_G_time_1` before any other loader relaxes anything.
- **Items have to be placed before that.** `StartItem` schedules `PlaceItem`, which makes an item a marker, for the same moment as `InitFrogbots`, so an item is initialized only if its entity slot comes before the first loader's. We infer that it does, because slots freed while the map loads are reused by the next entity spawned, and the bot entities and waypoints that `InitFrogbots` spawns take any that remain before the loaders are created. This was not run.

### The batch sizes

[Table 2.9](#table-2-9) lists the constants of the scheme with the rest of the route computation's inputs. Field's comment beside the loop reads "Note: Max 100000 commands in a function call" (`marker.qc` 678) and a second says "load 40 at a time" (742), so we infer that 40 was chosen to keep one think under the limit.

By our count a marker visit costs about 2,200 interpreter instructions (six links, 72 comparisons each, about five instructions per comparison, plus overhead). Forty visits come to roughly 90,000, just inside the limit. We have not counted instructions in a compiled progs.

We infer that twenty loaders give up to 800 marker visits a frame, enough to finish a 124-marker map in a few frames. The commented-out lines at the end of `Calc_G_time_1` (a batch of 150) show that Field tried another batch size there.

###### Table 2.9 — Inputs of the route computation {#table-2-9}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `TravelTime` | straight-line distance of the two points | general logic | units | |
| `TravelTime` | `sv_maxspeed` | derived constant | 320 to 400 units/s, set in `CheckParameters` | the engine's run speed |
| `TravelTime` | teleporter link time | tuned constant | 0.5 s | comment "destination is only path" |
| `Calc_G_time_1` | "no route" | tuned constant | 1000 s | |
| `Calc_G_time_2` | markers visited per think | tuned constant | 40 | comment on the 100,000-instruction limit |
| `LoadMarkers` | loader entities | tuned constant | 20 | |
| `Calc_G_time_2_apply` | relaxation: strictly shorter via a link | general logic | | |
| `Calc_G_time_2` | stop when a pass changes nothing | general logic | | |

## 2.7 Looking up a time between two markers {#sec-2-7}

The tables hold times to goals, to zones and to members of one's own zone. They do not hold a time from every marker to every other, which on dm6 would be 124 × 124 = 15,376 entries. When the bot needs such a time, it adds two stored ones. The sum is quick to get, and it is an approximation: it can be longer than the shortest route, and it can say "no route" when there is one.

### From m121 to m58

In the running example the bot stands at m121, in zone 9, and wants to know how far m58 is. m58 is in zone 12, and it is the eighth marker there. [Table 2.10](#table-2-10) does the sum.

###### Table 2.10 — The lookup from m121 to m58 {#table-2-10}

| Step | Question | Where the answer is stored | Answer |
|---:|---|---|---|
| 1 | Which member of zone 12 is nearest to m121, and how far is it? | on m121, in `.Z12_` and `.Z12_time` | m57, at most 0.3643 s |
| 2 | How far is it from m57 to sub-zone 8, inside the zone? | on m57, in `.S8_time` | 0.5190 + 0.4991 + 0.3042 = 1.3223 s |
| | Total | | at most 1.6866 s |

*A derivation from `map_dm6.qc` with the link times of [Table 2.7](#table-2-7), whose first four rows add up to the total. "At most" because the map's own entities, whose positions are unknown, might offer a shorter way to zone 12.*

Step 2 is exact. Inside zone 12 the markers m57, m122, m120 and m58 form a chain: the links of m57, m122 and m120 that stay in the zone go only to their neighbors in it (m57 to m122, m122 to m57 and m120, m120 to m122 and m58).

The general rule, for any start A and destination B, is this:

```text
way_in = the member of B's zone nearest to A
time   = (A's time to B's zone) + (way_in's time to B's sub-zone)
```

### Why the destination holds two functions

In a language with arrays, the first step would read element 12 of a table on m121. QuakeC has no arrays, so the code has to name the field `.Z12_time` outright, and some piece of code has to know that 12 is the right number. That number depends only on the destination. So when the file calls `Z12(m58)`, the loader stores on m58 a function that reads zone-12 fields, and a second one that reads sub-zone-8 fields. A lookup calls both, with the start in a global.

*From `botai.qc`, `EvalGoal()` (Field's code), the lookup; the other readers repeat it with other start and end markers.*

```c
from_marker = touch_marker_;
to_marker = goal_entity.touch_marker;
to_marker.zone_marker();
to_marker.sub_arrival_time();
goal_time = traveltime;
```

`BestEnemy`, `EvalGoal2`, `UpdateGoal`, `EvalPath` and `frogbot_marker_touch` do the same. The functions they reach are `Z1_marker` to `Z16_marker` and `S1_time_` to `S32_time_`. Here are the first of each, with the two that a waypoint file calls.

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

`Z1_marker` performs step 1. It copies the nearest member into `middle_marker` and the time into `zone_time`. `S1_time_` performs step 2: it adds the member's in-zone time and leaves the sum in `traveltime`. For m58 the two functions are `Z12_marker` and `S8_time_`.

The waypoint file calls `G1` to `G24` and `Z1` to `Z16`. `Gn` only marks an item as a member of a goal number. `Zn` does more. `Z1` makes the marker its own nearest member of zone 1 (`.Z1_`), records the zone (`.Z_`), gives the marker the next index in the zone (`Z1_S_index`) and stores the two functions. The lines about `Z1_tail` and `Z1_head` chain the zone's members for `AssignVirtualGoal`.

The index has to be turned into one of 32 functions, and `Set_sub_arrival_time` does it by halving the range with nested `if` tests.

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

[Figure 2.5](#f10-zone-lookup) follows the lookup of [Table 2.10](#table-2-10) through these functions. Notice that the destination carries the two functions, set once at load, and the start carries the two values the first one reads.

###### Figure 2.5 — What `Z12` stores on m58, and how a lookup from m121 reads it {#f10-zone-lookup}

![Code figure in two parts. At load, the waypoint file's Z12(m58), the eighth Z12 call, runs Z12, which stores on m58 zone 12, itself as member and the lookup function Z12_marker, and calls Set_sub_arrival_time, which stores sub-zone 8 and S8_time_. In the think pass EvalGoal, from m121, calls m58's two function fields: Z12_marker reads m121's nearest zone-12 member, m57, and its time, at most 0.3643 seconds; S8_time_ adds m57's in-zone time to m58, 1.3223 seconds, for at most 1.6866 seconds.](/figures/f10_zone_lookup.svg)

*Generated from and checked against `marker.qc`, `botai.qc` and `map_dm6.qc`; the times are those of [Table 2.7](#table-2-7). All four functions are Field's code. "At most" because the map's own entities, whose positions are unknown, might offer a shorter way to zone 12.*

### When the sum is not the shortest time

The first step takes the member of B's zone that is nearest to A, and the second goes on from there without leaving the zone. A better route might enter the zone somewhere else, or leave it and come back.

When the second part exists, the sum is the length of a real route, so it is never less than the true shortest time. It equals the true time when some shortest route from A to B passes that nearest member and then stays in the zone.

### When the lookup reports no route

When the zone's own links do not lead from the nearest member to B, the second part is the 1000 of "no route". The lookup then reads 1000 or more although the map has a route. The code does not guard against this, and the shipped files contain it. [Figure 2.6](#f11-zone-gap) shows one case on dm6.

###### Figure 2.6 — A lookup that reads 1000 on dm6: from m66 to m53 {#f11-zone-gap}

![Map view with a schematic layout. Zone 13 holds m13, m53 and m66, and m102 is in zone 9. Inside zone 13, m66 and m13 link to each other and m53 links to both, but no link inside the zone reaches m53, whose only incoming link is from m102. A lookup from m66 to m53 uses m66 itself as the nearest member and m66's sub-zone time to m53, which stays 1000; the route through m102 takes 0.9903 plus 0.5340, or 1.5243 seconds.](/figures/f11_zone_gap.svg)

*Exact example from `map_dm6.qc`, generated by a script that checks every link, zone and description it draws; times by the formula of `TravelTime` at 320. The layout is schematic: distance on the page means nothing, and m13 is a map entity whose position is unknown. The links of m66 and m13 to zone 3 are left out. Both `NO_LOOK` links also carry the unnamed bit of value 1 (33 in all).*

The pattern is general. Counting only the files' links and zones, a lookup from one member of a zone to another reads 1000 for 77 such pairs on dm4, 71 on dm6 and 29 on ztndm3, although the link graph has a route each time.

The targets are 14, 5 and 2 markers that the zone's own links do not reach from every other member. Thirteen of the 21 have no link from their own zone at all, so they are entered only from another zone. The other eight, all on dm4, are reached from some members and not from others, because the zone's own links do not run from every member to them. The script `workflow/tools/zone_reach.py` in the book's repository lists them.

Some of the targets have the single outgoing link of a teleporter trigger, so we infer that they are teleporters, and a teleporter is never a lookup's destination. Whether the others matter in play depends on what they are, which needs the maps' entity lists.

Our model on the random graphs of [§2.6](#sec-2-6) cannot say how often this happens on a real map, because it draws each marker's zone at random, so its zones are seldom connected. There most pairs with a route read 1000, and of the rest most matched the shortest time exactly and a few overshot it. The running example is not affected, because zone 12's own links lead from m57 to m58.

### Zone 1 also records the route's descriptions

On dm6 zone 1 is the area behind the shut door (m44 to m47 and m112), and every link that enters it from outside carries `DM6_DOOR`. The five links, from m29, m41, m98, m109 and m121, all lead to m112, with descriptions 257, 265, 257, 257 and 256.

So `.Z1_task` has the bit set at every marker outside zone 1 that can reach it, and is zero inside it. That makes the test `touch_marker_.Z1_task & DM6_DOOR` in `EvalGoal` (`botai.qc` 208) and in `frogbot_marker_touch` (1061) on dm6 a test of "the bot is outside zone 1" ([§B.5](appendix-b-waypoint-format.md#sec-b-5) gives the rest). On dm4 and ztndm3 nothing sets that bit.

### Asking only whether two markers are linked

`ExistsPath` (`marker.qc` 222–237) is a simpler lookup. It compares `to_marker` with each of the six links of `from_marker` and returns whether any is equal. `frogbot_marker_touch` calls it to check whether the marker a bot just touched is the one it was heading for (`botai.qc` 933 and 937). `ExistsPath` reads the file's links directly and uses no times.

## 2.8 Goal numbers, and the stand-in for a respawning item {#sec-2-8}

A *goal number* and a bot's *goal* are different things. A goal number names a group of items on the map, such as goal 11, and it is fixed when the level loads. A bot's goal is the one entity it has decided to pursue, stored in its `.goalentity`, and it changes during play. It may be an item, or the enemy, who has no goal number. This section is about goal numbers. [Chapter 4](04-choosing-a-goal.md) explains how the bot gets from them to a goal.

The tables answer the question "which member of goal number *k* is nearest to this marker, and how long?" through `.Gk_` and `.Gk_time`. Only `.Gk_` is read at run time: `UpdateGoal` reads `touch_marker_.G1_.virtual_goal` and the 23 others twice, at `botai.qc` 356–402 and 478–524. No function outside `marker.qc` reads a `.Gk_time`, because `EvalGoal` computes the time to the chosen item again through the zone lookup above. We infer that the goal tables exist to name the nearest member cheaply, and the zone tables to price it.

### The stand-in

An item that is taken is no use to a bot until it respawns. `AssignVirtualGoal` therefore keeps in each marker's `.virtual_goal` the entity that should be considered in its place. When an item is taken or comes back, the function goes through the markers of that item's zone:

```text
for each marker in the zone:
    if it is not waiting to respawn:
        its stand-in is itself
    else if a marker it links to has the same goal number and is not waiting:
        its stand-in is the first such marker, in slot order
    else if it is an item that is counting down to its return:
        its stand-in is itself, so a bot may wait for it
    else:
        its stand-in is dropper, which is worth nothing
```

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

`self` is the item that was just taken or respawned, and `.Z_head` and `.Z_next` lead through its zone. "Waiting" is a non-zero `.nextthink`, which is how items count down to respawning. An item counting down has `SUB_regen` as its think and a positive `.nextthink`. [Figure 2.7](#f12-virtual-goal) draws the nest as three tests. Notice that only the first test asks about the marker itself; the second looks only at its neighbors.

###### Figure 2.7 — `AssignVirtualGoal`: a stand-in for each member of the item's zone {#f12-virtual-goal}

![Flow chart over the members of the item's zone, from self.Z_head along .Z_next. A member that is not waiting is its own virtual goal. For a waiting member, the first of its links P0 to P5, in slot order, with the same goal number and not waiting becomes the stand-in. Otherwise a member whose think is SUB_regen with a positive .nextthink stays its own virtual goal, and anything else gets dropper, worth nothing.](/figures/f12_virtual_goal.svg)

*Flow of `marker.qc` 245–289, generated from and checked against the stored source. `AssignVirtualGoal` is Field's code. "Waiting" means a non-zero `.nextthink`, which a removed item has too (−1).*

Items are the callers. The touch functions call it after setting a respawn time, `SUB_regen` calls it when the item comes back, `PlaceItem` calls it once, and `MatchStartItem` calls it at the start of a match. [§4.3](04-choosing-a-goal.md#sec-4-3) explains what `UpdateGoal` does with the result: it prices only the nearest member of each goal number, or that member's stand-in.

### Goals that resolve to nothing

An item that a server setting removed has a `.nextthink` of −1, so it counts as waiting but not as counting down. Without a usable neighbor it resolves to `dropper`, whose desire is `goal_NULL` (`botimp.qc` 127–128). A goal number that no marker on the map has also resolves to `dropper`, because `Calc_G_time_1` points those `.Gk_` at it.

Only the markers of the item's own zone are updated. An item in no zone has no `.Z_head`, so the function then updates nothing.

### The lookups' inputs

The lookups and the stand-in search are general logic over the map's data. [Table 2.11](#table-2-11) records them, with the fixed table sizes that bound every map.

###### Table 2.11 — Inputs of the lookups {#table-2-11}

| Where | Input | Class | Value | Rationale |
|---|---|---|---|---|
| `Zn`, `Set_sub_arrival_time` | sub-zone index is the order of calls | general logic over map data | | |
| `Zn_marker`, `Sn_time_` | zone time plus in-zone time | general logic over map data | | |
| `AssignVirtualGoal`, `ExistsPath` | stand-in search in slot order; link adjacency | general logic over map data | | |
| table sizes | 6 links, 24 goals, 16 zones, 32 sub-zones, 300 markers, queue blocks of 50 | tuned constant | counts | QuakeC has no arrays |

## 2.9 The dm6 duel: what the bot has before its first move {#sec-2-9}

On dm6 the loader runs 124 markers, 446 links and 168 described links through the steps above. The five markers of the duel's route all sit in zones 9 and 12, and [Table 2.7](#table-2-7) is the part of the graph that matters: one link that crosses from zone 9 to zone 12 by a jump, and three that stay in zone 12.

[Figure 2.8](#f13-dm6-fragment) draws that fragment as the loader leaves it: markers by number with their zones and goals, links with their description bits and seconds. The six waypoints Field placed are drawn at their stored coordinates, seen from the side, because they all lie within five units of one line across the map. Notice the climb: m57 stands 96 units above m121, which is why the one link between them carries four description bits, while the time on it is only the straight-line distance.

###### Figure 2.8 — The dm6 duel's part of the waypoint graph {#f13-dm6-fragment}

![Side view of six waypoints at their stored coordinates. m58, m120, m122 and m57 lie on a raised walkway in zone 12; m121 in zone 9 is 96 units below m57; m112 in zone 1 is far below. The duel's route m121, m57, m122, m120, m58 is drawn heavy with link times 0.3643, 0.5190, 0.4991 and 0.3042 seconds; the first link carries DIFFICULT, WAIT_GROUND, JUMP_LEDGE and LOOKAHEAD and the second HIGH_ENOUGH. m121 also links to the door entity m41 and the item m23, goal 11, in zone 9, and to m112 with DM6_DOOR in 0.8278 seconds. Zone 1 holds m112 and the map entities m44, goal 5, m45, m46 and m47, goal 6, entered from m112.](/figures/f13_dm6_fragment.svg)

*Map view generated from `map_dm6.qc`; the script checks every marker, zone, goal, link and description it draws, and the times use the formula of `TravelTime` at 320 ([Table 2.7](#table-2-7)). The six placed waypoints are at their x and height coordinates on one scale; their y coordinates differ by at most 5 units. The map's own entities (m41, m23, m44 to m47) have no stored position and are placed schematically, inside dotted outlines. Heavy links are the route the bot takes later in the duel ([Chapter 5](05-following-a-route.md)). Left out: the other links of m57, m122, m120 and m58 (m57 also links to m23, m121, m109 and m41, and m58 to six markers in other zones), and the links among zone 1's entities.*

The bot's first decisions read these tables through `BestEnemy` and `UpdateGoal` ([Chapter 3](03-noticing-an-enemy.md) and [Chapter 4](04-choosing-a-goal.md)), but they were complete before it existed. At m121 the loader has stored, among 72 times, a time to the nearest zone-12 member (m57, at most 0.3643 s), a time to zone 1 of at most 0.8278 s whose `.Z1_task` includes `DM6_DOOR`, and the stored goal numbers of the items it can reach. Which of m1 to m51 is the rocket launcher, which the opponent's likely spawn spot, and what their positions are remain unknown without dm6's entity list.

## 2.10 What the load stage depends on {#sec-2-10}

The decisive inputs of this chapter sit in four tables beside the code they feed: the marker's box and point in [Table 2.3](#table-2-3), the waypoint file's data in [Table 2.6](#table-2-6), the route computation in [Table 2.9](#table-2-9) and the lookups in [Table 2.11](#table-2-11). The `LoadMarkers` dispatch on the map name is counted in [Chapter 1](01-one-server-frame.md#sec-1-8) and not again here. Together the tables hold 9 rows of map data, 7 tuned constants (one of them id's), 6 derived constants, no skill settings and 7 rows of general logic, and 1 server-option row, counted at default settings.

Everything the bot knows about where it can go is typed in: markers, links, descriptions, zones, goals and one door. Everything the bot knows about how long it takes is computed from those and from one engine setting, `sv_maxspeed`, by logic that does not look at the map's name. Most of the tuned numbers in the load stage are capacities and batch sizes. The two of Field's that bear on the routes themselves are 0.5 seconds for a teleporter and 1000 for "no route"; id's 27-unit lift moves a teleport destination's point.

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

### Small points about the load

**When `dropper` is created.** This differs between the builds, without changing the result. In the NetQuake build `worldspawn` calls `InitParameters`, which creates the `dropper` entity (`botimp.qc`), before it sets `dropper.nextthink`. In the QuakeWorld build `InitParameters` runs from `StartFrame` instead (`world.qc`), and id's QuakeWorld engine calls `StartFrame` once before it loads the map, so `dropper` already exists when `worldspawn` runs. In both builds `InitFrogbots` runs as `dropper`'s think, and the waypoint code is the same.

**`dropper` as a marker.** `Calc_G_time_1` sets `dropper.flags = FL_MARKER` before its loop and clears the flags at the end, so the loop also initializes `dropper` itself. We do not know what depends on it.

**A count for the editor.** `LoadMarkers` begins by copying the number of queued entities into `item_marker_index`. Only the `MANUAL` build's editor uses it.

**A function that returns nothing.** `Z1_marker` and its copies are declared as returning an entity, but their bodies return nothing. The answers are the two globals.

### Names that belong elsewhere

`check_marker`, `marker_touch` and `LocateMarker` in `marker.qc` decide which marker a bot is near, and [§5.3](05-following-a-route.md#sec-5-3) explains them. The `.T` marker type, which the loader leaves alone, is read by `CanJumpOver` ([Chapter 8](08-avoiding-hazards.md)), by the dynamic-item code ([Chapter 4](04-choosing-a-goal.md)) and by one pre-game branch of `T_Damage` (`combat.qc` 176), where a bot that is hit while invincible and whose touch marker is `UNREACHABLE` kills itself before the match starts.

The editor's constants `NUMBER_GOALS`, `NUMBER_ZONES` and `NUMBER_SUBZONES` (`defs.qc` 1664, 1684 and 1711) record 24, 16 and 32 but only the editor reads them; the shipped loader's limits are the unrolled lists above. `info_player_deathmatch` also carries capture-the-flag precaching, inside lines Field marks `// CTF`.

## 2.12 What changed in Frogbot 0.13 {#sec-2-12}

In 0.13, Field's later test version, the loader is rewritten and the maps are the same three. `LoadMarkers` is replaced by `LoadMap` (`loadmap.qc`), which tries one `#ifdef MAP_...` branch per map name and finds only dm4, dm6 and ztndm3 enabled in the stored `maps.h`.

`TravelTime` moves to `route_calc.qc` and changes in three ways: a link out of a teleporter takes 0 seconds, a link that starts or ends at a marker whose `.T` has `T_WATER` is marked `WATER_PATH` and divided by a separate `sv_maxwaterspeed`, and a `JUMP_LEDGE` link also gets `NO_DODGE` in its description.

Link times are computed in 0.13's `Calc_G_time_2`, so the stage names no longer line up one for one. 0.13's `route_calc.qc` declares fifteen stages, `Calc_G_time_path` to `Calc_G_time_14`, where 0.12c has two. The first new one, `Calc_G_time_3_path`, relaxes sub-zone times as here and also records the next marker on each route (`.S1_next` and the like); we did not read the later stages. `route_lookup.qc` keeps the `S1_time_` to `S32_time_` lookups, adds an error function that returns 1,000,000, and adds functions such as `SightMarker` that trace lines between markers.

The file format widens too: a marker can have eight links instead of six, and a map 24 zones instead of 16, so a waypoint file that uses the extra ones does not compile into the Frogbot ([§B.9](appendix-b-waypoint-format.md#sec-b-9)). Waypoint files are still hand-made: today's KTX bots read one file per map ([Appendix A §A.4](appendix-a-release-history.md#sec-a-4)).
