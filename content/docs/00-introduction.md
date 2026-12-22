---
title: "Introduction"
weight: 6
---

Suppose you are playing Quake on the map dm6 and you fire a shot. A Frogbot hears it, turns toward you and sends a rocket back. A person in its place would have used ears, eyes, a mouse and a few keys. The bot has only a program. Something in that program has to notice the shot, decide that you matter, find you, take aim and choose the moment to fire.

This book asks one question of that program.

*How does the Frogbot decide, on each server frame, which movement keys, jump, fire and aim a player would use, and how does its QuakeC then play out those inputs as the engine would? How much of that skill is general logic rather than hand-placed map data and tuned numbers, and which parts are Field's own rather than id Software's QuakeC?*

## What you need to know {#readers}

The book is for programmers who are curious about Quake or about how game bots work. You should be able to read a C-like language and you will follow the examples more easily if you have played Quake. You do not need to have written QuakeC, the language of the bot. A short [QuakeC primer](00-quakec-primer.md) comes just before [Chapter 1](01-one-server-frame.md), and the [glossary](97-glossary.md) explains the words that Quake programmers take for granted.

If you do write QuakeC, you should finish able to change the bot, or to carry it into a mod of your own.

## Two Quakes, and the code we read {#versions}

Quake was sold in 1996 with multiplayer built in. Players came to call that game *NetQuake*. At the end of the same year id Software released *QuakeWorld*, a separate version made for play over the Internet.

For this book the difference that matters is who moves a player. In NetQuake the server moves every player once in each of its own frames. In QuakeWorld each player's computer predicts its own movement, and the server moves that player when a command arrives over the network. A Frogbot sends no commands in either game, so its own code has to move it. The same source builds a version of the bot for each game, and the two share almost all of the decision-making. Our examples follow the QuakeWorld version. Where the NetQuake version differs in a way that matters, we say so.

Three bodies of source code appear in the book. We define them here and use the short names from now on.

- ***The Frogbot*** is version 0.12c, released by Robert Field in October 1998 (Field, 1998i). It is the last 0.12 release known, and it includes its source. Any other version is named. A later test version, 0.13, was an experiment that Field said "does not replace older frogbot versions" (Field, 1999). Each of the first eight chapters ends with a short section on what it changed. [Appendix A](appendix-a-release-history.md) has the whole history.
- ***id's QuakeC*** is the code that Field started from. We compare his code with two versions, and count the closer match: QuakeC 1.06, the last one for the original game (id Software, 1996), and the QuakeWorld QuakeC that id released under the GPL in 1999 (id Software, 1999).
- ***The engine*** is id's own C source for Quake and QuakeWorld, from the same GPL release (id Software, 1999). We look into it only where the bot's code hands control to it.

[§C.2](appendix-c-function-index.md#sec-c-2) says how the comparison with id's code was made.

## The parts of the bot {#architecture}

Before we follow the bot through time, it helps to see what it is made of. The drawing below shows the parts and what each one hands to the next.

![Diagram of the bot's parts. The waypoint graph of places, links and travel times feeds three parts: choosing an enemy, choosing a goal and following a route. Choosing an enemy passes .enemy to choosing a goal and .look_object to looking and aiming. Choosing a goal passes .goalentity to following a route. Following a route passes .arrow to moving like a player and .linked_marker to looking and aiming. Skill settings feed looking and aiming, which passes .v_angle to movement and to picking a weapon and firing. Movement passes .velocity to avoiding hazards, which passes .velocity and a jump to the engine. Firing passes .button0 to id's weapon code.](/figures/f43_architecture.svg)

*Conceptual schematic. Each box names the chapter that explains it, and each dashed arrow is a value that one part writes and another reads. It leaves out the smaller exchanges and says nothing about order in time.*

Read it from the top. Someone has marked the map with *waypoints*, and the bot has worked out how long it takes to get from one to another ([Chapter 2](02-the-waypoint-graph.md)). With those times it picks an **enemy** ([Chapter 3](03-noticing-an-enemy.md)) and then a **goal**, which is an item to fetch or the enemy itself ([Chapter 4](04-choosing-a-goal.md)). It follows waypoints toward the goal, one link at a time, by holding a direction key ([Chapter 5](05-following-a-route.md)). Separately it chooses where to **look**, turns its view and decides when to fire ([Chapter 6](06-looking-and-firing.md)). Field's copy of the player's movement rules turns the key into motion ([Chapter 7](07-moving-like-a-player.md)), and a last check looks for ledges and lava ([Chapter 8](08-avoiding-hazards.md)).

The enemy, the goal, the next waypoint and the thing being looked at are four separate values, and they can all differ. A bot can be at war with you, on its way to fetch a rocket launcher, walking toward a waypoint in between and watching a ledge. When a later chapter seems puzzling, ask which of the four it is about.

[Chapter 1](01-one-server-frame.md) puts these parts in order within one frame. [Chapter 9](09-logic-data-and-constants.md) adds up the results and works through three changes to the bot.

## How we will read the code {#reading-the-code}

**One frame at a time.** The server advances the game in short steps called *frames*. Each chapter takes one part of the bot's work and traces it through the functions that do it.

**What each decision reads.** For each behavior we find the condition that changes what the bot does, and ask what that condition reads. The answer falls into one of five classes.

- *Map data* is what somebody marked on the map by hand, such as a waypoint or a connection.
- A *tuned constant* is a number written in the code with no reason given.
- A *derived constant* is a number that follows from the engine's rules, such as gravity.
- A *skill setting* is a value computed from the bot's skill number.
- *General logic* is anything the code works out from the state of the game.

Field explained very few of his numbers. When we call one tuned, you can take it that neither the code nor his readme says why it has that value. We speak up only when there is a reason to report or a good guess to make.

**What we count.** Each chapter lists its decisive inputs in tables, and [Chapter 9](09-logic-data-and-constants.md#sec-9-1) adds them up. The unit is one row of those tables, meaning one thing that a decision reads. A row may stand for a single test or for a dozen related numbers. The totals therefore describe the source code. They do not say how often a rule runs in a game.

**Whose code it is.** A program compared each function with id's QuakeC, ignoring comments and layout. That shows what Field reused, what he changed and what he added.

**Excerpts you can check.** Code excerpts are short and are copied from the source, and a script checks them against it. We change two things to make them easier to read. Tabs become spaces, and a passage from deep inside a function is moved left to the margin. Where we leave lines out, the excerpt says so. File names and line numbers refer to the released source.

### One example game {#example}

One game runs through the chapters. On dm6, a single bot at the default skill plays one human opponent. The bot spawns, takes that opponent as its enemy and fetches a rocket launcher. Then it turns to hunt the opponent along a route that includes a jump onto a ledge, hears the opponent fire and answers with a rocket.

**This game was never played.** It is a trace that we worked out by hand from the code, under stated conditions. Where it depends on the shape of the map or on chance, the chapter says what we assumed. We call it the *running example*, or *the dm6 duel*.

## What this way of reading can miss {#limits}

This is a study of source code. We did not watch the bot play against people, and we did not follow it in a debugger. We ran it only in short trials with bots alone, to see that changes to the code took effect ([§9.8](09-logic-data-and-constants.md#sec-9-8)), and we ran a small model of its turning code ([§6.5](06-looking-and-firing.md#sec-6-5)).

Reading code shows what can happen and under what condition. It is weaker on what usually happens. Parts that look harmless alone can combine in play into something nobody would predict, and a rule that takes a page to explain may hardly ever apply. If you have watched the bot for years and something here does not match what you saw, please [tell me](99-about-the-author.md#feedback).

The book also has edges. It does not explain the Quake engine beyond the points where the bot depends on it, compare the Frogbot with other bots or survey the mods built on it. The source carries some code that the bots never use, including a spectator camera and capture-the-flag code by other authors, which we name and leave aside. The bots that QuakeWorld players meet today are a later relative of this one, traced in [§A.4](appendix-a-release-history.md#sec-a-4).

## Ways through the book {#routes}

Every chapter has the same shape. It opens with a question in italics and a short answer in plain language. Numbered sections then work through the code, and one near the end returns to the example game. *What this means in practice* draws the conclusions. In the first eight chapters, anything after that ending is reference material that you can skip.

### The whole book {#full-route}

Read [Chapter 1](01-one-server-frame.md) to [Chapter 9](09-logic-data-and-constants.md) in order and finish with [A Final Word](90-conclusion.md). The first two matter most, because every later chapter uses the frame from [Chapter 1](01-one-server-frame.md) and the travel times from [Chapter 2](02-the-waypoint-graph.md). [What We Know](00-summary.md) gives the findings in advance. Skip it if you would rather find them out along the way.

### The short route {#short-route}

You can learn how the bot works without reading its code, in less than a tenth of the length.

1. Read [What We Know](00-summary.md).
2. In each of the nine chapters, read from the top to the first numbered section. Then jump to *What this means in practice* and stop at the paragraph that begins "If you write QuakeC".
3. Finish with [A Final Word](90-conclusion.md).

If you have time for only three chapters, choose [Chapter 2](02-the-waypoint-graph.md) for what the bot is told about the map, [Chapter 4](04-choosing-a-goal.md) for what it wants and [Chapter 6](06-looking-and-firing.md) for how it aims.

### To change the bot {#change-route}

Read [Chapter 1](01-one-server-frame.md) for the order of events, then the three worked changes in [§9.8](09-logic-data-and-constants.md#sec-9-8): supporting a new map, changing what the bot wants and moving it into another mod. After that, read the chapter that covers the behavior you want to alter. Its practical ending names the functions to edit and what depends on them.

### To look something up {#look-up}

| To find… | Go to |
|---|---|
| a function whose name you know | the alphabetical index in [§C.6](appendix-c-function-index.md#sec-c-6) |
| the functions in a source file | [Table C.3](appendix-c-function-index.md#table-c-3), then the file's own list |
| what a Quake word means | the [glossary](97-glossary.md) |
| what a shape in a figure means | [How to Read the Diagrams](00-diagram-key.md) |
| what the skill number sets | [§1.5](01-one-server-frame.md#sec-1-5) for the formulas, [§6.9](06-looking-and-firing.md#sec-6-9) for their effect on aim |
| what a mark on a connection does | [Table 5.11](05-following-a-route.md#table-5-3) |
| how to write a waypoint file | [§B.8](appendix-b-waypoint-format.md#sec-b-8) |
| a published file for another map | [§B.9](appendix-b-waypoint-format.md#sec-b-9) |
| the inputs behind the counts | [Table 9.1](09-logic-data-and-constants.md#table-9-1) |
| what a port must carry | [§9.7](09-logic-data-and-constants.md#sec-9-7) |
| the date and changes of a release | [§A.1](appendix-a-release-history.md#sec-a-1) |
