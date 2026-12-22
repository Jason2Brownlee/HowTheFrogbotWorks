---
title: "Preface"
weight: 5
---

*When a computer opponent does something clever, did it work that out, or did somebody tell it?*

I am a programmer with a basic understanding of algorithms, and I wanted to know how the Frogbot works.

Robert Field wrote the Frogbot for Quake in 1998. I run an archive of Quake bots, and for it I have gathered almost every version of this one and pieced together the order in which they appeared. That gave me names and dates. It could not tell me how the bot decides where to go, or when to turn and fire.

The puzzle starts with the way Field chose to do it. His readme for the first piece he released describes a bot controlled "by arrow keys and jump and fire buttons just like a player uses." A person at those keys brings eyes, hands and a memory of the map. The bot has only a program, written in the scripting language that came with the game. Something in that program has to stand in for the rest.

It could be reasoning that would serve on any map. It could also be a set of notes that somebody wrote about each map by hand, and a pile of numbers adjusted until the bot looked right. In the middle of a game, you might never know which one you were fighting.

I think of the Frogbot as a favorite of serious players, above all in QuakeWorld, and as a foundation for bots that came later. The first half of that is my impression, and this book does not test it. The second half has left a trail. The bots in KTX, a QuakeWorld game mod still distributed today, [descend from Field's work](appendix-a-release-history.md#sec-a-4).

I wanted an explanation that rests on the source code, because code does not lie. A readme says what its author meant to build. The code says what the program does. It does have silences: it rarely says why a number was chosen, and it cannot say whether the bot is any good.

If you have played Quake and can follow a little code, I hope you finish this book able to explain the bot to somebody else. If you write QuakeC, I hope you finish it able to change the bot, or to carry it into a mod of your own.

[What We Know](00-summary.md) gives the short answer. [The closing chapter](90-conclusion.md) comes back to the question at the top of this page.
