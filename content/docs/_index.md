---
title: "How The Frogbot Works"
---

*Reading the Source Code of a 1998 Quake Bot*

**Jason Brownlee**

*A bot from 1998 hops up onto a ledge. A moment later it leaps across a gap. Which of those jumps did it work out for itself?*

Only the second. Somebody marked the ledge for it in advance. At the gap, the bot simulated its own flight and found safe ground on the far side. On the screen both look like the same skill. The source code tells them apart.

The bot is the Frogbot, which Robert Field wrote for Quake in the game's own scripting language, QuakeC. He built it to play through the direction keys, jump and fire buttons that a person uses. This book opens its source code and follows one bot, frame by frame, as it finds its way, picks its fights and pulls the trigger.

Along the way you will discover:

- how the bot knows where it can go, and why it cannot play on a map that nobody has marked
- how it weighs what an item is worth against the time it takes to get there
- why it always has an idea where you are, yet normally has to see or hear you before it takes aim
- how it turns its view as if a hand were moving a mouse, and why more skill does not improve everything
- how much of its play comes from general logic, and how much from map notes and numbers that somebody chose by hand

Short excerpts from the code, diagrams and plain explanation replace page-long listings. One duel on the map dm6, worked out by hand from the code, runs through the chapters and ties them together. The book is also clear about what code cannot tell you, such as how strong the bot is against people.

If you can read a C-like language and have played some Quake, you have what you need. A short primer covers QuakeC, and a short route takes you through the findings without the code. By the end you should be able to explain the bot to somebody else. If you write QuakeC, you should also know where to change it and what has to come along if you move it into a mod of your own.

**[Start with the Introduction](00-introduction.md)**
