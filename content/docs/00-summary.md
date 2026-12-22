---
title: "What We Know"
weight: 7
---

*How does the Frogbot decide what a player would press and where to aim, how much of its skill is general logic, and whose code is it?*

This page gives the findings of the whole book in a few minutes. It is optional: if you would rather discover them, go on to the [primer](00-quakec-primer.md) or [Chapter 1](01-one-server-frame.md).

The Frogbot is Robert Field's 1998 deathmatch bot for Quake, written in QuakeC, the language of Quake's game rules. This book reads version 0.12c. Every two or three seconds a bot picks something to fetch or fight by weighing what it is worth against how long it takes to reach. About five times a second it reconsiders where to look and which direction key to press. Separate checks work the trigger and watch for edges. Field's code then works out the bot's motion from a close copy of the player's own movement rules.

About half of that is general logic or the engine's own rules. Of the inputs that decide what the bot does at default settings, just under half are map annotations or numbers chosen by hand. About as many are computed from the game or follow from the engine's rules, and the rest, about one in thirteen, come from the skill setting ([Chapter 9](09-logic-data-and-constants.md#sec-9-2)). By our estimate, about three quarters of the code a bot runs each frame is Field's, and [all of the bot's own decision-making is](09-logic-data-and-constants.md#sec-9-5).

The most important condition is the map. A Frogbot plays only where someone has already marked the places it can go and how they connect. Without that file, called a waypoint file, no bot loads. With a poor one, sound logic follows bad directions.

## You can predict what it will go for

Look at what the bot lacks and what is close, and you can work out its likely next goal. It prefers valuable things nearby, stops for a quick pickup on the way, and hunts its enemy mainly when it rates itself the stronger. [Health and armor are priced](04-choosing-a-goal.md#health-and-armor) mostly by how much more damage the bot could survive, which follows from the game's own rules.

The other prices are less principled. Those for [weapons and ammunition](04-choosing-a-goal.md#weapons-and-ammunition) and for [the enemy](04-choosing-a-goal.md#the-enemy) rest on hand-picked numbers that the code almost never explains. An item placed on the map without a goal number is never wanted, however useful it would be.

You can predict its path in the same way. The bot plans no route. At each waypoint it takes the connection that promises the quickest trip, and [its momentum and chance settle the close calls](05-following-a-route.md#sec-5-5). It cannot consider a path that nobody marked.

## You cannot hide your whereabouts, but you can stay out of its sights

The bot always knows the last waypoint each player touched, even through walls, and [chooses its enemy](03-noticing-an-enemy.md#sec-3-3) mainly by travel time. A human opponent has no such knowledge.

Knowing is not aiming. To turn its aim on you, the bot normally needs [a clear line of sight](03-noticing-an-enemy.md#sec-3-5), and usually you must be in front of it. If it is already hunting you, has just seen you or [hears you nearby](03-noticing-an-enemy.md#sec-3-6), it can turn on you from any direction. Raising the skill changes none of these senses.

## You can buy a better shot with skill, within limits

Up to its default of 100, a higher skill makes the bot follow a moving target more closely, check the trigger more often and wait for a smaller error before it fires. It also [considers goals farther away](04-choosing-a-goal.md#sec-4-5) and dodges more. The bot turns its view as if with a mouse, and no random error is added to its aim. Its misses can come from lag, imperfect tracking, weapon spread and [a trigger that can fire early](06-looking-and-firing.md#sec-6-7).

More skill is not better in every respect. In our model of the turning code, a bot at skill 100 took longer to settle on a still target [than one at skill 50](06-looking-and-firing.md#sec-6-5). Above 100 the bot cheats by bending its shots toward the target, yet a bot just past 100 can also [fire less readily](06-looking-and-firing.md#sec-6-7) than one at 100.

## You can expect a player's mistakes from its movement

Because the bot moves mostly through a direction key and a jump button, it can overshoot a turn, lose speed against a wall or run off an edge, much as a person does. The price is [a second copy of the movement rules](07-moving-like-a-player.md#sec-7-9), which ignores some server settings and follows the original Quake even on a QuakeWorld server. It also has exceptions, such as [steering directly in the air](07-moving-like-a-player.md#sec-7-6) on connections marked as difficult.

The bot does work out some jumps for itself. It [simulates its own flight](08-avoiding-hazards.md#sec-8-6) over a gap or lava and jumps if it expects safe ground, with no mark on the map. That test can refuse a crossing a player would make. It can also accept a long drop when the next waypoint is low. A jump up to a ledge is different: [someone must mark it](08-avoiding-hazards.md#sec-8-3), because the bot has no test of its own for climbing.

## You can take it to more maps, if the waypoint file is right

Field supplied three maps. Other people wrote many more files, and those for [107 further maps](appendix-b-waypoint-format.md#sec-b-9) compile into this version without any change to the bot's logic.

Compiling is not the same as playing well. We ran only [two of those maps](09-logic-data-and-constants.md#change-map), with bots alone and for about a minute at a time. The code cannot tell a good waypoint file from a bad one. A file made for another build of the level can stop the server, and a missing mark can leave a bot trying [the same impossible step](05-following-a-route.md#sec-5-9) again and again.

## You can change one habit at a time

The kind of input tells you where to work. Edit the waypoint file to change where the bot goes, the prices to change what it wants, and the skill to change how it shoots. When we [doubled the value of the megahealth](09-logic-data-and-constants.md#change-priority), bots on one map chose it in about 9 per cent of their decisions instead of 6.

That shows a changed preference, not a better player. We did not test whether those bots win more. Moving the bot into another mod is a larger job, because [its data, prices, movement and message code](09-logic-data-and-constants.md#sec-9-7) have to travel together.

## What the counts cannot tell you

*About half* is a share of the inputs we recorded in the source. It does not say how often a rule runs in a game, or how much each input contributes to good play. Whether a map has a waypoint file is [a single entry in the count](09-logic-data-and-constants.md#sec-9-3), yet without that file there is no bot. To learn which inputs matter most, you would have to change one kind of input at a time and play the results against each other.

These findings come mainly from reading the code, helped by a small model and short trials with bots alone. We did not measure the bot against people. They also describe one version. The Frogbots that QuakeWorld players meet today [descend from a later one](appendix-a-release-history.md#sec-a-4). They still need hand-made waypoint files, but the server now moves them as it moves any player.
