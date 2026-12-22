---
title: "A Final Word on the Frogbot"
weight: 900
---

*When the bot does something clever, did it work that out, or did somebody tell it?*

Watch a Frogbot make two jumps. It runs at a ledge and hops up onto it. Later it comes to a gap, leaps, and lands on the far side. On the screen they look like the same skill.

For the ledge, somebody told it. A person marked that step in the waypoint file, and the bot has no test of its own for climbing. For the gap, it worked out the answer itself, by simulating its own flight and finding safe ground at the other end ([Chapter 8](08-avoiding-hazards.md#practical-meaning)).

The whole bot is like that. I wanted to know how it works, and much of the answer is learning to tell those two jumps apart.

## What we found

Somebody told the bot where it can go. The connections it follows come from a file made for that one map, and so do the warnings that a step is hard. Somebody also told it what most things are worth and how long to wait before changing its mind, in numbers that the code almost never explains.

The bot works out the rest. It computes how long each trip takes, which opponent is quickest to reach, which goal is the best bargain and which step leads there soonest. It works out how a pressed key becomes motion. The skill setting is a smaller, separate dial, which mostly governs looking, aiming and firing.

By our count, what was told and what is worked out or taken from the engine's rules account for about equal shares of the recorded inputs ([Chapter 9](09-logic-data-and-constants.md#sec-9-2)). As for whose work it is, about three quarters of the code a bot runs each frame is Field's by our estimate, and so is all of the bot's own decision-making.

## Which approach suits which bot

If you are building a bot, the Frogbot is most useful as a set of choices. We did not test them against each other in play, so take these as advice drawn from how the code works.

**Moving the bot.** If your engine can treat the bot as a real player, let it. The bot then follows the same movement rules as everyone else, and nobody has to write them twice. KTX, whose bots descend from the Frogbot, does this. Field's copy of the rules makes sense when you must work inside the game's scripting language and the engine will not move the bot for you. It also lets you [make exceptions at difficult spots](07-moving-like-a-player.md#practical-meaning).

**Marking or simulating.** Let the bot test a move for itself when the test is simple and the answer depends only on what lies just ahead. That works in places nobody has marked, though a cautious test will refuse some jumps a player would make. Mark the move by hand when the bot has no such test. The cost is that somebody has to do it for every map, and the code cannot tell when a mark is wrong.

**Pricing what the bot wants.** When the game's rules already say what something is worth, use them. The Frogbot prices health and armor mostly this way, by the extra damage it could survive. When no rule exists, a number chosen by hand will do, but write down why you chose it. The Frogbot's code gives almost no reasons for its own.

**Finding the way.** Working out travel times once, when the map loads, and then choosing one step at a time suits a map that stays the same. It suits a changing map less well. A route that was quick on paper may run through a door that is shut.

## What to try first

Leave the big project until last. Moving the bot into another mod means moving its map data, prices, movement and messages together.

Start with the bot unchanged, on a map it already supports. Then change one price, say what you expect to happen, and record what the bots choose. We did this with [the megahealth](09-logic-data-and-constants.md#change-priority). When we doubled its value, bots on one map chose it in about 9 per cent of their decisions, up from 6.

If you want to play somewhere new, look for a waypoint file before you write one. Published files for [107 more maps](appendix-b-waypoint-format.md#sec-b-9) compile into this version. Then watch the bots play, because compiling does not show that a file is right.

## How sure you can be

You can be most confident about what the code says. The path of a decision through the program can be checked line by line, and the source is there for anyone who wants to check it.

Be more careful with the counts. Sorting each input into a kind takes judgment, and one entry may stand for a single number or for a whole map's worth of connections. *About half* is a fair summary. It does not mean that half of the bot's skill comes from each side.

Be most careful about play. We ran short trials on a modern server, with bots alone, and they showed that our changes took effect. They did not show that any bot had become better. The duel that runs through the chapters was worked out by hand from the code, and nobody played it.

## What we did not cover

We read one version closely, in ordinary deathmatch at its default settings. We used the later test release, 0.13, for comparison and did not trace it from end to end. The earliest releases came without source code, and we did not try to recover it. We followed the family line through Frogbot Clan Arena to KTX, but did not explain how those bots play.

We also left out team play, other Quake bots and most of the engine. We did not measure how strong the Frogbot is, ask whether it feels human to fight, or find out why people chose to play it.

## What could be studied next

**Which part matters most?** This is the question I would most like to see answered. Take two copies of the bot that differ in one kind of input, such as its prices, and play them against each other many times. Then do the same for the waypoint file and for the skill. Our counts show how many of the recorded inputs belong to each kind. Only games can show how much it matters.

**How does it do against people?** Record real games. They would show how strong the bot is, where it gets stuck and whether its mistakes look like a person's.

**What changed in 0.13?** Its source survives, and today's bots descend from it. It already differs in how it finds routes and in [what the skill setting reaches](09-logic-data-and-constants.md#sec-9-9). It deserves the same reading, one frame at a time.

**What did the descendants keep?** KTX still needs a waypoint file made by hand, but it gave up Field's copy of the movement rules. Reading the two side by side would show what else changed once the engine moved the bot.

**Do the other waypoint files work?** Of the 107 that compile, we ran two. The rest are waiting for someone to load them and watch.

## Back to the question

What still interests me is how little the bot is given. It has a list of places, a table of prices and a few keys to press, and about five times a second it decides again. Some of its cleverness was written down in advance by a person who knew the map. Some of it happens there and then.

I said at the start that code does not lie. It can tell you which jump was which. To find out which one wins the game, you will have to play.
