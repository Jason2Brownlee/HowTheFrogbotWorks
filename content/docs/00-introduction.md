---
title: "Introduction"
weight: 9
---

A bot for a first-person shooter has an awkward job. It has to read a map it cannot see, decide what is worth fetching or fighting, aim, and then act on all of it. A program is free to move its bot directly; the harder course is to act only through the controls a person would use. A human player does most of this without thinking. A program has to spell out every step.

In January 1998 Robert Field released Frogbot Physics, a stand-alone QuakeC patch that took the hard route. It gave a bot the player's own movement, so that the bot could be driven, in Field's words, "by arrow keys and jump and fire buttons just like a player uses." His readme called it "a subset of the Frogbot mod I am currently developing." The bot itself, the Frogbot, followed in a run of numbered releases.

The first playable Frogbot appeared in March 1998. Version 0.12, in October 1998, was the first Frogbot release to include its QuakeC source ("Source included," says its readme). This book reads **Frogbot 0.12c**, the archive `frogbot012c.zip` whose readme is dated 23 October 1998. It is the last 0.12 release known, and the version that Field's later readme treats as the current one. From here on, *the Frogbot* means that release. Any other version is named. A final "test version," 0.13, appeared in April 1999, and Field's readme for it says it "does not replace older frogbot versions." In 2007, in a statement reported on quakeworld.nu, Field gave permission to release all versions of the Frogbot under the GNU General Public License. [Appendix A](appendix-a-release-history.md) lists every release with its date and what its readme says changed.

## The question

This book asks one question of the source code.

*How does the Frogbot decide, on each server frame, which movement keys, jump, fire and aim a player would use, and how does its QuakeC then play out those inputs as the engine would? How much of that skill is general logic rather than hand-placed map data and tuned numbers, and which parts are Field's own rather than id Software's QuakeC?*

The first part is literal. A Frogbot counts against the server's player limit and appears on the scoreboard, but it is not a connected client, and the engine does not move it as a player. Each frame the bot sets a handful of fields that stand for a direction key, the jump button, the fire button and the crosshair, and Field's own QuakeC then works out how a player with those inputs would accelerate, slide and fall.

The second part allows a disappointing answer. The bot only plays on maps that someone has annotated by hand. Field shipped waypoint data for three maps, dm4, dm6 and ztndm3, compiled into the code, and the bot refuses to load on any other map until a waypoint file for it is compiled in. Such files were published. One collection in the Quake Bot Archive covers 125 more maps, and the files for 107 of them fit this release once each is added to the source and the mod is recompiled ([§B.9](appendix-b-waypoint-format.md#sec-b-9)). Every one of those files is still a set of annotations made for one map. Much of what looks like skill could live in those annotations and in numbers chosen by trial, rather than in general logic. We will not assume either way. For each behavior we follow the condition that changes what the bot does and ask what it reads: the map's waypoints, a hand-tuned number, the bot's skill setting or something the code computes from the game.

Field's readme files tell us what he wanted the bot to do. The code tells us what it actually does. Where the two disagree, we follow the code.

## How we will read the code {#reading-the-code}

We read the source as a working program, following one bot through one server frame. Each chapter takes one stage of that frame, such as choosing where to go, finding the way, looking and firing, or moving, and traces the behavior through every function and file it touches, with short excerpts, call graphs and state diagrams. A chapter ends when each decision on that path is tied to a named function and to what it depends on. Where Field's code builds on id Software's QuakeC, we compare the two so you can see what he reused, what he changed and what he added. Measured that way, about three quarters of the code a bot runs each frame is Field's own, and all of its decision-making is. The same source builds a NetQuake and a QuakeWorld version of the bot. They share almost all of the decision-making code, and where they differ we follow the QuakeWorld version and note the other.

One game runs through the whole book. On dm6, a single bot at the default skill plays one human opponent. It spawns, settles on that opponent as its enemy, fetches a rocket launcher, then turns to hunt the opponent along a route that includes a jump onto a ledge, hears the opponent fire and answers with a rocket. Each chapter explains its own part of that encounter. The game is a trace of the code under stated conditions, not a recording, so where it depends on the map's geometry or on chance we say what we assumed.

Code excerpts are kept short. A single function, or the few lines that make a decision, teaches more than a listing that runs for pages. When we leave lines out of an excerpt, the excerpt says so. Larger ideas are drawn as diagrams that use the same shapes and colors throughout the book. The key below gives all of them; most figures need only the first few, and each figure's caption says what kind of figure it is.

![Key to the book's diagrams: in code figures, a teal rounded box is Field's code, a white rounded box id's code, a dashed white box id's code as modified by Field, a gray square box with a heavy top rule the engine, an orange square box data, a diamond a decision, a gray dotted box code not used or only in 0.13, a solid arrow a call and a dashed orange arrow a data read or write; in map views, orange dots are waypoints and arrows are links; in state diagrams, white rounded boxes are states and arrows are transitions; in perception views, seen from above, an ink dot is the bot, white circles are other players, a gray wedge is the field of view, a dashed circle the hearing range and a heavy bar a wall; in plots of an exact formula, ink curves are told apart by their dash pattern and named in a key](/figures/legend_diagram_vocabulary.svg)

*Key to the diagrams. Lineage colors appear only in code figures such as call graphs and timelines.*

## Who this book is for

You do not need to have written QuakeC. If you can read a C-like language and have played Quake, you have enough background. We introduce QuakeC's conventions and the parts of the game engine it talks to as they are needed.

There are two ways to use the book.

- **To understand the bot.** Read from start to finish. You should come away able to explain, in your own words, how the Frogbot moves, chooses and fights.
- **To change the bot.** If you already write QuakeC, use the book as a map of the code. It should tell you which functions to change to alter a behavior, and what you would have to carry with you to adapt the bot to a different mod. If you start from a file or a function name, [Appendix C](appendix-c-function-index.md) gives the chapter that covers it.

## What this book leaves out

This is a walkthrough of one codebase. It does not compare every release line by line, and it does not reverse-engineer the early releases that shipped without source code. It does not survey the many modifications others built on the Frogbot, compare it with other Quake bots or explain the Quake engine beyond the points where QuakeC hands control to it.

The source also carries code the bots never use, including a spectator camera and capture-the-flag code that Field credits to other authors, and a waypoint editor that is compiled out of the released game. We name these once and leave them aside. Finally, the code can show how the bot plays but not how players received it, and the book does not try to say. The bots that QuakeWorld players use today are a later C translation of a mod built on 0.13, not this code, and they move through the engine's own player physics. [§A.4](appendix-a-release-history.md#sec-a-4) traces that line and what it keeps from the code read here.
