---
title: "How the Frogbot Works"
---

*A Code Walkthrough of the Classic Quake Bot*

**Jason Brownlee**

*How do you make a computer opponent move and fight like a person, using nothing but the scripting language that shipped with the game?*

In 1998 Robert Field set out to build a Quake bot that played like a human. Instead of sliding a monster across the floor, his Frogbot was meant to steer with the same movement, jump and fire commands a player uses, all in QuakeC. The bot became a long-lived opponent in the Quake community, and its source code is now available under the GPL.

This book reads that source code with you. It follows the last stable release, version 0.12c, through the questions a programmer would ask of it. What happens on every server frame? How does the bot know where it can go? How does it pick what to chase, how does it aim, and how does it turn a decision into a key press? Which parts did Field write, and which came from id Software's own QuakeC?

Each answer is grounded in the code itself. Short functions and excerpts, call graphs, state diagrams and plain explanation take the place of page-long listings.

If you are a programmer with an interest in Quake, you can read it cover to cover and come away able to explain how the bot works. If you write QuakeC, you should finish knowing where to change the bot and what you would have to adapt to move it into a mod of your own.

[Read the introduction](00-introduction.md)
