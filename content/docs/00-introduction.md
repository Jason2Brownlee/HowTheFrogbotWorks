---
title: "Introduction"
weight: 9
---

Suppose you are playing Quake on the map dm6 and you fire a shot. A Frogbot hears it, turns toward you and sends a rocket back. A person in its place would have used ears, eyes, a mouse and a few keys. The bot has only a program. Something in that program has to notice the shot, decide that you matter, find you, take aim and choose the moment to fire.

There is an easier way to build an opponent. A program is free to move its creature directly, and Quake's own monsters never press a key. In January 1998 Robert Field released Frogbot Physics, a stand-alone QuakeC patch that took the harder course. It gave a bot the player's own movement, so that the bot could be driven, in Field's words, "by arrow keys and jump and fire buttons just like a player uses." His readme called it "a subset of the Frogbot mod I am currently developing." The bot itself, the Frogbot, followed in a run of numbered releases.

The first playable Frogbot appeared in March 1998. Version 0.12, in October 1998, was the first Frogbot release to include its QuakeC source ("Source included," says its readme). This book reads **Frogbot 0.12c**, the archive `frogbot012c.zip` whose readme is dated 23 October 1998. It is the last 0.12 release known, and the version that Field's later readme treats as the current one. From here on, *the Frogbot* means that release. Any other version is named. A final "test version," 0.13, appeared in April 1999, and Field's readme for it says it "does not replace older frogbot versions." In 2007, in a statement reported on quakeworld.nu, Field gave permission to release all versions of the Frogbot under the GNU General Public License. [Appendix A](appendix-a-release-history.md) lists every release with its date and what its readme says changed.

## The question

This book asks one question of the source code.

*How does the Frogbot decide, on each server frame, which movement keys, jump, fire and aim a player would use, and how does its QuakeC then play out those inputs as the engine would? How much of that skill is general logic rather than hand-placed map data and tuned numbers, and which parts are Field's own rather than id Software's QuakeC?*

The first part is literal. A Frogbot counts against the server's player limit and appears on the scoreboard, but it is not a connected client, and the engine does not move it as a player. Each frame the bot sets a handful of fields that stand for a direction key, the jump button, the fire button and the crosshair. Field's own QuakeC then works out how a player with those inputs would accelerate, slide and fall.

The second part allows a disappointing answer. The bot only plays on maps that someone has annotated by hand. Field compiled waypoint data for three maps, dm4, dm6 and ztndm3, into the code. On any other map the bot refuses to load until a waypoint file for it is compiled in. Such files were published, and those for 107 more maps fit this release ([§B.9](appendix-b-waypoint-format.md#sec-b-9)), but every one is still a set of annotations made for one map. Much of what looks like skill could live in those annotations and in numbers chosen by trial. We will not assume either way.

## How we will read the code {#reading-the-code}

We read the source as a working program and ask the same things of every part of it. The method has four parts.

**One frame at a time.** The server advances the game in short steps called *frames*. We follow one bot through one of them. Each chapter takes one job, such as choosing where to go or turning a key into motion, and traces it through every function and file it touches. Some of the work, such as preparing the map, happens before play begins, and we follow that too because the frame depends on it.

**What each decision reads.** For each behavior we find the condition that changes what the bot does, and ask what that condition reads. The answer falls into one of five classes.

- *Map data* is what somebody marked on the map by hand, such as a waypoint or a connection.
- A *tuned constant* is a number written in the code with no reason given.
- A *derived constant* is a number that follows from the engine's rules, such as gravity.
- A *skill setting* is a value computed from the bot's skill number.
- *General logic* is anything the code works out from the state of the game.

Choices that depend on a server option are counted apart. [Chapter 9](09-logic-data-and-constants.md#sec-9-1) adds up the classes for the whole bot.

**Whose code it is.** A program compared each function with id Software's QuakeC, ignoring comments and layout. That shows what Field reused, what he changed and what he added. The few parts that came from other authors are identified by his comments and credits. Measured this way, about three quarters of the code a bot runs each frame is Field's own, and all of its decision-making is. [§C.2](appendix-c-function-index.md#sec-c-2) gives the rules of the comparison and its limits.

**Excerpts you can check.** Code excerpts are short, usually one function or the few lines that make a decision. A script compares each excerpt in the chapters with a stored copy of Field's source. When we leave lines out, the excerpt says so.

Field's readme files tell us what he wanted the bot to do. The code tells us what it actually does. Where the two disagree, we follow the code. The same source builds a NetQuake and a QuakeWorld version of the bot, which share almost all of the decision-making. Where they differ we follow the QuakeWorld version and note the other.

One game runs through the chapters. On dm6, a single bot at the default skill plays one human opponent. It spawns, settles on that opponent as its enemy, fetches a rocket launcher, then turns to hunt the opponent along a route that includes a jump onto a ledge, hears the opponent fire and answers with a rocket. The game is a trace of the code under stated conditions, not a recording, so where it depends on the map's geometry or on chance we say what we assumed.

Larger ideas are drawn as diagrams that use the same shapes and colors throughout the book. The key below gives all of them; most figures need only the first few, and each figure's caption says what kind of figure it is.

![Key to the book's diagrams: in code figures, a teal rounded box is Field's code, a white rounded box id's code, a dashed white box id's code as modified by Field, a gray square box with a heavy top rule the engine, an orange square box data, a diamond a decision, a gray dotted box code not used or only in 0.13, a solid arrow a call and a dashed orange arrow a data read or write; in map views, orange dots are waypoints and arrows are links; in state diagrams, white rounded boxes are states and arrows are transitions; in perception views, seen from above, an ink dot is the bot, white circles are other players, a gray wedge is the field of view, a dashed circle the hearing range and a heavy bar a wall; in plots of an exact formula, ink curves are told apart by their dash pattern and named in a key](/figures/legend_diagram_vocabulary.svg)

*Key to the diagrams. Lineage colors appear only in code figures such as call graphs and timelines.*

## How the book is laid out {#layout}

The [Preface](00-preface.md) says why the question is worth asking, and [What We Know](00-summary.md) gives the short answer. Nine chapters then make the case. The first follows a whole frame, the next seven each take one part of the bot's work, and the last adds up the results.

- **[Chapter 1: One server frame for one bot](01-one-server-frame.md).** What the server runs for a bot on each frame, and in what order. How a bot joins, dies and comes back.
- **[Chapter 2: The waypoint graph and its route times](02-the-waypoint-graph.md).** The places and connections somebody marked on each map, and the travel times the code works out from them.
- **[Chapter 3: Noticing and choosing an enemy](03-noticing-an-enemy.md).** How a bot picks whom to fight, and what seeing, hearing and being hit add to that.
- **[Chapter 4: Choosing what to go for](04-choosing-a-goal.md).** How it puts a price on each item and on its enemy, then weighs the price against the time to get there.
- **[Chapter 5: Following a route through the waypoints](05-following-a-route.md).** How it picks the next waypoint and the direction key that leads there, one step at a time.
- **[Chapter 6: Looking, aiming and firing](06-looking-and-firing.md).** Where it looks, how its view turns, which weapon it holds, when it fires and what the skill setting changes.
- **[Chapter 7: Moving like a player](07-moving-like-a-player.md).** How a pressed key becomes motion, through the bot's own copy of the player's movement rules.
- **[Chapter 8: Avoiding ledges, gaps and lava](08-avoiding-hazards.md).** How it checks the floor ahead, and when it jumps, turns back or runs along an edge.
- **[Chapter 9: Logic, data and constants across the whole bot](09-logic-data-and-constants.md).** The count for the whole bot: how much is logic, how much is data or tuning, and whose code it is. Ends with three changes worked through.

[A Final Word on the Frogbot](90-conclusion.md) returns to the question, says how sure we can be and suggests what to study next. The reference material comes after it.

- **[Appendix A: Release history](appendix-a-release-history.md).** Every release we know of, with its date and what its readme says changed, and what became of the bot afterward.
- **[Appendix B: Waypoint file format](appendix-b-waypoint-format.md).** What a map file says, how to write one, and where to find published files for other maps.
- **[Appendix C: File and function index](appendix-c-function-index.md).** Every function the book names, with its source file, the chapter that explains it and whose code it is.
- **[Bibliography](98-references.md).** The releases, readmes, source code and articles the book cites.

Every chapter has the same shape. It opens with a question in italics and a short answer in plain language. Numbered sections then work through the code. The last section is always called *What this means in practice*.

## Choose a route {#routes}

You do not need to have written QuakeC. If you can read a C-like language and have played Quake, you have enough background for the whole book. The short route does not even need the code.

### The short route {#short-route}

Take this route to learn how the bot works without reading its source. It is less than a tenth of the length of the full one. In each chapter read from the top to the first numbered section, then go to the ending. In the endings, stop at the paragraph that begins "If you write QuakeC", because the rest is for people changing the code.

1. [What We Know](00-summary.md)
2. [Chapter 1, opening](01-one-server-frame.md), then its [practical ending](01-one-server-frame.md#practical-meaning)
3. [Chapter 2, opening](02-the-waypoint-graph.md), then its [practical ending](02-the-waypoint-graph.md#practical-meaning)
4. [Chapter 3, opening](03-noticing-an-enemy.md), then its [practical ending](03-noticing-an-enemy.md#practical-meaning)
5. [Chapter 4, opening](04-choosing-a-goal.md), then its [practical ending](04-choosing-a-goal.md#practical-meaning)
6. [Chapter 5, opening](05-following-a-route.md), then its [practical ending](05-following-a-route.md#practical-meaning)
7. [Chapter 6, opening](06-looking-and-firing.md), then its [practical ending](06-looking-and-firing.md#practical-meaning)
8. [Chapter 7, opening](07-moving-like-a-player.md), then its [practical ending](07-moving-like-a-player.md#practical-meaning)
9. [Chapter 8, opening](08-avoiding-hazards.md), then its [practical ending](08-avoiding-hazards.md#practical-meaning)
10. [Chapter 9, opening](09-logic-data-and-constants.md), then its [practical ending](09-logic-data-and-constants.md#practical-meaning)
11. [A Final Word on the Frogbot](90-conclusion.md)

### The full route {#full-route}

Take this route to be able to explain, in your own words, how the Frogbot moves, chooses and fights. Start with the [Preface](00-preface.md) and [What We Know](00-summary.md), read [Chapter 1](01-one-server-frame.md) to [Chapter 9](09-logic-data-and-constants.md) in order, and finish with [A Final Word](90-conclusion.md). Use the appendices when a chapter sends you there.

The order matters most at the start. Chapter 1 supplies the frame that every later chapter fits into, and Chapter 2 supplies the travel times that Chapters 3 to 5 rely on. On a first reading you can skip the sections called *Code named once* and *In 0.13* near the end of a chapter.

To see the example game on its own, read [§1.7](01-one-server-frame.md#sec-1-7), [§2.9](02-the-waypoint-graph.md#sec-2-9), [§3.8](03-noticing-an-enemy.md#sec-3-8), [§4.9](04-choosing-a-goal.md#sec-4-9), [§5.11](05-following-a-route.md#sec-5-11), [§6.10](06-looking-and-firing.md#sec-6-10), [§7.10](07-moving-like-a-player.md#sec-7-10) and [§8.9](08-avoiding-hazards.md#sec-8-9).

### The route for changing the bot {#change-route}

Take this route if you already write QuakeC and have a change in mind. Read [Chapter 1](01-one-server-frame.md) for the order of events, then the [three worked changes](09-logic-data-and-constants.md#three-changes) in Chapter 9: supporting a new map, changing what the bot wants and moving it into another mod. Then read the chapter that owns the behavior you want to alter. Its practical ending names the functions to edit and what depends on them.

### Where to look things up {#look-up}

| To find… | Go to |
|---|---|
| the chapter that explains a file or function | [Table C.3](appendix-c-function-index.md#table-c-3) for the file, then the function's row |
| what the skill number sets | [§1.5](01-one-server-frame.md#sec-1-5) for the formulas, [§6.9](06-looking-and-firing.md#sec-6-9) for their effect on aim |
| what a mark on a connection does | [Table 5.10](05-following-a-route.md#table-5-3) |
| how to write a map file | [§B.8](appendix-b-waypoint-format.md#sec-b-8) |
| a published file for another map | [§B.9](appendix-b-waypoint-format.md#sec-b-9) |
| the inputs behind the counts | [Table 9.1](09-logic-data-and-constants.md#table-9-1), which links to each chapter's own table |
| which code is Field's and which is id's | [§9.5](09-logic-data-and-constants.md#sec-9-5) for the totals, [§C.5](appendix-c-function-index.md#sec-c-5) for each function |
| what a port must carry | [§9.7](09-logic-data-and-constants.md#sec-9-7) |
| the date and changes of a release | [§A.1](appendix-a-release-history.md#sec-a-1) |
| the bots people play today | [§A.4](appendix-a-release-history.md#sec-a-4) |

To check the book's work, use its companion repository:

<https://github.com/Jason2Brownlee/HowTheFrogbotWorks>

These are the places to start.

- `workflow/code/0.12c/src/` holds the source this book reads. The Frogbot file names and line numbers in the text refer to it.
- `workflow/research/claims.md` lists the book's claims, each with its evidence and its limits.
- `workflow/research/example.md` gives the full trace of the dm6 game and everything it assumes.
- `workflow/models/` holds the model of the turning code used in [§6.5](06-looking-and-firing.md#sec-6-5), with its results.
- `workflow/tools/` holds the scripts that check the excerpts, compare the code with id's and count the inputs.

## What this book leaves out

This is a walkthrough of one codebase. It does not compare every release line by line, and it does not reverse-engineer the early releases that shipped without source code. It does not survey the many modifications others built on the Frogbot, compare it with other Quake bots or explain the Quake engine beyond the points where QuakeC hands control to it.

The source also carries code the bots never use, including a spectator camera and capture-the-flag code that Field credits to other authors, and a waypoint editor that is compiled out of the released game. We name these once and leave them aside.

Finally, the code can show how the bot plays but not how players received it, and the book does not try to say. The bots that QuakeWorld players use today are a later C translation of a mod built on 0.13, not this code, and they move through the engine's own player physics. [§A.4](appendix-a-release-history.md#sec-a-4) traces that line and what it keeps from the code read here.
