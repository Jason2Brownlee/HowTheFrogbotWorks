---
title: "Introduction"
weight: 9
---

A bot for a first-person shooter has an awkward job. It has to read a map it cannot see, decide what is worth fetching or fighting, aim, and then do all of it through the same controls a person would use. A human player does most of this without thinking. A program has to spell out every step.

In late 1997 Robert Field started on a Quake bot that would take the hard route. His first public release, a stand-alone physics patch in January 1998, rebuilt the player's walking movement in QuakeC so that a bot could be driven by the equivalent of arrow keys and jump and fire buttons. Field described this as emulating a player's movement exactly, where other bots of the time used a rough approximation (Brownlee, n.d.). The bot built on that foundation, the Frogbot, went through a rapid run of releases during 1998.

Version 0.12, released in October 1998, was the first to include its QuakeC source code. A short series of bug-fix releases followed, ending with 0.12c. A final "test" version, 0.13, appeared in April 1999. Field presented it as a technology demonstration and advised players not to replace 0.12c with it. In 2007 he gave permission for all versions of the Frogbot to be released under the GNU General Public License (Brownlee, n.d.).

Brownlee (n.d.) reports that the bot remained the preferred training opponent of dedicated QuakeWorld players and was later included by default in modern QuakeWorld ports. That long life is part of why the code is worth reading. A design that held a demanding audience for so long is worth understanding from the inside.

## The question

This book asks one question of the source code.

*How does Frogbot 0.12c turn each server frame into the movement, aim and fire commands a player would give, and which parts of that machinery are Field's own rather than id Software's original QuakeC?*

Field's readme files and interviews tell us what he wanted the bot to do. The code tells us what it actually does. Where the two disagree, we follow the code.

## How we will read the code

We read the 0.12c source as a working program. Each chapter takes one part of the bot's behavior, finds the functions responsible and walks through them with short excerpts, call graphs and state diagrams. Where Field's code builds on id Software's QuakeC, we compare the two so you can see what he reused, what he changed and what he added. The later 0.13 release and the readme files of earlier releases appear only where they help explain why the 0.12c code looks the way it does. Release names and dates follow Brownlee's reconstructed release history (Brownlee, n.d.).

Code excerpts are kept short. A single function, or the few lines that make a decision, teaches more than a listing that runs for pages. When we leave lines out of an excerpt, the excerpt says so. Larger ideas are drawn as diagrams that use the same shapes and colors throughout the book.

## Who this book is for

You do not need to have written QuakeC. If you can read a C-like language and have played Quake, you have enough background. We introduce QuakeC's conventions and the parts of the game engine it talks to as they are needed.

There are two ways to use the book.

- **To understand the bot.** Read from start to finish. You should come away able to explain, in your own words, how the Frogbot moves, chooses and fights.
- **To change the bot.** If you already write QuakeC, use the book as a map of the code. It should tell you which functions to change to alter a behavior, and what you would have to carry with you to adapt the bot to a different mod.

## What this book leaves out

This is a walkthrough of one codebase. It does not compare every release line by line, and it does not reverse-engineer the early releases that shipped without source code. It does not survey the many modifications others built on the Frogbot, compare it with other Quake bots or explain the Quake engine beyond the points where QuakeC hands control to it.
