---
title: "How to Read the Diagrams"
weight: 9
---

The figures in this book are of seven kinds. Each kind has its own small set of shapes, and the shapes mean the same thing in every chapter. You do not need to learn them now. Come back when a figure puzzles you.

The caption under each figure says what kind it is, and whether it shows the code exactly, simplifies it, or draws an invented example.

## Code figures {#code-figures}

Call graphs, flow charts and timelines show pieces of the program. The outline of a box says whose code it is.

![Key to code figures. A teal rounded box with a tint is Field's code, a white rounded box is id's code, a dashed white rounded box is id's code as modified by Field, a gray square box with a heavy top rule is the engine, an orange square box is data and a diamond is a decision. A solid ink arrow is a call or the flow of control. A dashed orange arrow is data moving to its reader.](/figures/legend_diagram_vocabulary.svg)

*Names with parentheses are functions. Names that begin with a dot are fields of an entity.*

## State diagrams {#state-diagrams}

A state diagram shows conditions that a bot can be in and the events that move it from one to another. Its boxes are not pieces of code, so they carry no color.

![Key to state diagrams. A white rounded box with an ink outline is a state, an ink arrow with a label is a transition, and a gray ground groups several states.](/figures/legend_state_diagrams.svg)

*[Figure 1.4](01-one-server-frame.md#f04-bot-life-cycle) and [Figure 5.1](05-following-a-route.md#f30) are state diagrams.*

## Map views {#map-views}

A map view shows waypoints and the links between them.

![Key to map views. An orange dot is a waypoint with its m number, a heavy ink arrow is a link on the route the bot takes, a thin ink arrow is any other link, orange capitals name a description bit, a gray ground is a zone and a dotted outline marks waypoints whose position is unknown.](/figures/legend_map_views.svg)

*The caption says whether the waypoints are drawn from their coordinates or only arranged for clarity.*

## Perception views {#perception-views}

A perception view looks down on a bot and shows what it can see and hear.

![Key to perception views. A solid ink dot with an arrow is the bot and where it looks, a white circle with a letter is a place where another player stands, a gray wedge is the field of view, a thin dashed circle is the hearing range, a heavy bar is a wall, a thin ink line is a clear line of sight and a gray dashed line with a cross is a blocked one.](/figures/legend_perception_views.svg)

*Angles and distances share one scale. The places of the players are invented.*

## Direction diagrams {#direction-diagrams}

A direction diagram compares arrows that start from one point, such as the directions of the movement keys.

![Key to direction diagrams. An ink arrow is a direction or a velocity, a dashed orange arrow is the direction the code is given and a thin gray dashed line is a construction line.](/figures/legend_direction_diagrams.svg)

*[Figure 5.3](05-following-a-route.md#f32), [Figure 6.2](06-looking-and-firing.md#f34) and [Figure 7.3](07-moving-like-a-player.md#f45) are direction diagrams. In [Figure 7.3](07-moving-like-a-player.md#f45) the orange dot is a waypoint, as in a map view.*

## Side views {#side-views}

A side view shows the bot and the floor from the side, with the places where the code tests for a fall.

![Key to side views. A solid ink box is the bot with a dot at its origin, a dashed orange box is a place the code tests, a gray ground with an ink edge is solid floor, an ink arrow is a drop or a measured distance and a gray dashed line is a level or a construction line.](/figures/legend_side_views.svg)

*[Figure 8.2](08-avoiding-hazards.md#f46) is a side view.*

## Plots {#plots}

A plot shows how one quantity changes with another.

![Key to plots. Axes are named and have units, curves are ink lines told apart by dash pattern, and a dot marks an exact value.](/figures/legend_plots.svg)

*No plot in this book comes from a recorded game.*
