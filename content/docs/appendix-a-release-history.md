---
title: "Appendix A — Release history"
weight: 910
---

*When did each Frogbot release appear, and what did Field say it changed?*

Field released a physics patch in January 1998, the first playable Frogbot on 9 March 1998, and a run of numbered releases through 0.12c on 23 October 1998. A last test build, 0.13, followed on 26 April 1999. Every date below comes from a readme inside a surviving release archive or from a dated announcement, and the changes are the ones Field's own readmes list.

## A.1 The releases {#sec-a-1}

[Table A.1](#table-a-1) lists the releases in order. The date is the *Date* line of the archive's readme unless the row says otherwise. "Source" means QuakeC source files in the archive. The releases without source shipped only compiled code (`progs.dat`, `qwprogs.dat` or a `Pak0.pak` file holding it).

###### Table A.1 — Frogbot releases, January 1998 to April 1999 {#table-a-1}

| Version | Archive | Date | Source | Headline changes in Field's readme |
|---|---|---|---|---|
| Physics 0.00 | [`frogphys00.zip`](https://raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/frogphys00.zip) | 7 Jan 1998 | Yes | Player movement rebuilt in QuakeC for a bot steered by hand with arrow keys, jump and fire. No AI. |
| Physics 0.01 | [`frogphys001.zip`](https://raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/frogphys001.zip) | 9 Jan 1998 (newest files; no new readme) | Yes | Same readme. Adds a compiled `progs.dat`; `botphys.qc` changes by one line. |
| 0.00 | [`frogbot000.zip`](https://raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/frogbot000.zip) | 9 Mar 1998 | No | First playable bot. One map, dm6. Skill 0 to 100. |
| 0.03 | [`frogbot003.zip`](https://raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/frogbot003.zip) | 22 Mar 1998 | No | Adds dm4. Deathmatch modes 1 to 5 "same rules as in QuakeWorld". Readme explains the choice of static waypoints. |
| 0.05 | [`frogbot005.zip`](https://raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/frogbot005.zip) | 29 Mar 1998 | No | Commands to remove bots. Kasuha's KasCam camera. Each bot keeps the skill it spawned with. |
| 0.07 | [`frogbot007.zip`](https://raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/frogbot007.zip) | 8 May 1998 | No | Ships `progs.dat` instead of `Pak0.pak`. Deathmatch 6, teamplay 0 to 5, skills 101 and 102 that cheat. Runes, grappling hook and Zoid's CTF code (bots use neither hook nor CTF). |
| 0.09 | [`frogbot009.zip`](https://raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/frogbot009.zip) | 18 May 1998 | No | Bots defined in `.bot` files. Skill 0 to 200, with cheating aim above 100. Commands for QuakeWorld-style wall sliding and for cheating around lava. |
| 0.11 | `frogbot011.zip`, **missing** | 14 Jul 1998 (announcement) | — | Announced with bug fixes, enhancements and a QuakeWorld version. |
| 0.11b | [`frogbot011b.zip`](https://raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/frogbot011b.zip) | 14 Jul 1998 | No | A QuakeWorld build alongside NetQuake. QuakeWorld emulation in the NetQuake build, better weapon choice, faster spawning. Still dm4 and dm6. |
| 0.12 (0.12a) | `frogbot012a.zip`, **missing** | 17 Oct 1998 (announcement) | Yes, by the announcement | Announced as version 0.12, with its source. Replaced by 0.12b within two days. |
| 0.12b | [`frogbot012b.zip`](https://raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/frogbot012b.zip) | 19 Oct 1998 | Yes | Source included. ztndm3 support. Curved jump prediction. Support for the Qizmo proxy. A jump bug fixed. |
| 0.12c | [`frogbot012c.zip`](https://raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/frogbot012c.zip) | 23 Oct 1998 | Yes | Adds the `noflash` command. Otherwise the 0.12b readme. |
| 0.13 test | [`frogbot013.zip`](https://raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/frogbot013.zip) | 26 Apr 1999 | Yes | "Does not replace older frogbot versions." Skill 0 to 20. Built to record demos; adds a maze game and other experiments. |

*Each file name links to the copy in the Quake Bot Archive (Brownlee, 2026). **Missing** means that no copy is known. The 0.07 archive was repacked after 1998, so its file times cannot confirm its date. The 0.09 readme has no version line; the version is taken from the file name. The rows for 0.11 and 0.12 rest on Blue's News items of 14 July and 17 October 1998 (Blue's News, 1998a, 1998b). The file name of 0.11 comes from the 0.11b readme, which still tells the reader to unzip `frogbot011.zip`. That of 0.12a is the one the archive lists as wanted.*

Field's readmes are the sources for the rows: Field (1998a) for Physics 0.00 and 0.01, Field (1998b) for 0.00, Field (1998c) for 0.03, Field (1998d) for 0.05, Field (1998e) for 0.07, Field (1998f) for 0.09, Field (1998g) for 0.11b, Field (1998h) for 0.12b, Field (1998i) for 0.12c and Field (1999) for 0.13.

Two releases are missing. If you have a copy of either, [please get in touch](99-about-the-author.md#feedback).

- **Version 0.11** was announced on 14 July 1998. The surviving 0.11b carries the same date.
- **Version 0.12** was announced on 17 October 1998, two days before the date of the 0.12b readme. The *a* sets it apart from the later 0.12b and 0.12c, and Field may not have used it: the readmes of 0.12b and 0.12c both speak of "What's new in version 0.12". It would be the first release of the Frogbot to include its source.

The numbering also skips versions (0.01, 0.02, 0.04 and so on). No archive or readme in hand says whether those numbers were ever released.

## A.2 How the design changed {#sec-a-2}

Field's readmes say more than what changed. In places they say why, and those reasons explain choices that the code of the Frogbot still carries.

### Movement before intelligence

The first thing Field published was not a bot that played. Frogbot Physics was "a subset of the Frogbot mod I am currently developing", in which, he wrote, "I have made MOVETYPE_WALK (ie. player physics model) out of MOVETYPE_STEP (ie. monster physics model)" (Field, 1998a). He says he reverse-engineered the player's movement by printing velocities frame by frame, and he asks anyone building on the patch not to change the bot's inputs faster than a person could: "A real player's fingers and reflexes aren't that fast." The same readme says the coming Frogbot thinks "an average of 5 thinks per second." The bot's decision-making came afterward.

### Static waypoints as a deliberate trade

From 0.03 on, each readme explains the navigation choice in the same words: "With the sacrifice of using static waypoints the Frogbot can achieve fluent navigation around a level, and moreover can actually be programmed in QuakeC (this is assuming todays relatively slow cpu speeds)" (Field, 1998c, "About the mod"). The cost of that trade shows in the map list. 0.00 played only dm6, 0.03 added dm4, and ztndm3 arrived with 0.12. From 0.11b the readmes list "More map support" as what is most needed. The 0.12c source notes explain why: a map's waypoints are QuakeC, saved from an in-game editing mode and compiled into the mod (Field, 1998i, `srcnotes.txt`, points 2 and 8). Others did extend the list. In April 1999 Christian Michael released a build of 0.12c, optimized for the Amiga, that plays ten more maps with waypoints he credits to four other authors (Michael, 1999), and [§B.9](appendix-b-waypoint-format.md#sec-b-9) lists the waypoint files that survive for more than a hundred others.

### One skill number, and when the bot may cheat

Skill ran from 0 to 100 in the first releases. 0.07 added skills 101 and 102, which give the bot "cheaty aim" and then, in Field's words, mean that Frogbots "can't be bounced" (Field, 1998e). 0.09 widened the range to 200, with aim that cheats above 100, and added a separate switch for cheating around lava and cliffs (Field, 1998f, "Skill settings" and "Physics altering commands"). 0.12 added an "experimental" `lookcheat` command. From 0.05 a bot keeps the skill it spawned with, so one game can mix skills (Field, 1998d).

### From NetQuake to QuakeWorld

The QuakeWorld version arrived in 0.11, and 0.11b also emulates QuakeWorld in the NetQuake build (Field, 1998g, "What's new in version 0.11"). Earlier readmes already lean that way: 0.03 offers deathmatch modes with "same rules as in QuakeWorld", and 0.09 has a wall-sliding switch that the readme says QuakeWorld players should turn on. The 0.12 readme reports a jump bug that ignored jump requests in five server frames each second. It did more harm in the QuakeWorld build, because that ran only 18.2 server frames a second. Field says he "hadn't tested adequately" there (Field, 1998i, "What's new in version 0.12").

### Source, and the third-party code in it

Releases 0.00 to 0.11b ship only compiled code. 0.12 was the first Frogbot release to include its QuakeC ("Source included"), together with notes on building the NetQuake, QuakeWorld and waypoint-editing variants from one tree with a preprocessor (Field, 1998h, `srcnotes.txt`). The third-party code that the book sets aside entered earlier: Kasuha's camera in 0.05 and Zoid's CTF code with 0.07, whose readme says bots do not use the hook.

### The test build as a demonstration

Field framed 0.13 as a test, not a successor. Its readme says it is "the build of the source, warts and all" that produced the demos in `frogbot_demo.zip`, and that it "could be viewed as a technology demo, displaying certain bot abilities which have yet to be integrated into a coherent whole" (Field, 1999, "Why release this 'version'?"). The readme dates those demos "1/9/99". Since the readme itself is dated 26 April 1999, the demos must be from 9 January 1999. The readme recommends only deathmatch 6 without powerups, and changes the skill scale to 0 to 20, "equivalent to skill 0 to 200 in v0.12c."

## A.3 How long the Frogbot was in development {#sec-a-3}

The surviving files support dates, not a duration. Field's first public patch, Frogbot Physics, is dated 7 January 1998, and he calls it "my first publicly distributed quakeC patch" (Field, 1998a). Its build time, he says, was "a couple of weeks", worked on "in between other parts of the Frogbot bot patch, which hasn't been released yet". We infer that work on the bot had begun before the end of 1997, but no file in hand says when it started.

The numbered releases then run from 9 March to 23 October 1998, about seven and a half months. With the physics patch counted, the public record of the 0.12 series spans about nine and a half months. The 0.13 test build of 26 April 1999 extends the record to about fifteen and a half months. None of these spans is the time the Frogbot took to make, so this book gives dates and no duration.

Two other records fall outside the table. A short text dated 29 January 1999, `frogfix1.zip`, replaces functions to fix crashes in 0.12c "and mods based on it" (*Bug fix for Frogbot v0.12c*, 1999). It names no author, so the book does not attribute it to Field. And on 4 October 2007 quakeworld.nu published Field's permission to release all versions of the Frogbot under the GNU General Public License (JohnNy_cz, 2007).

## A.4 The Frogbot today {#sec-a-4}

The Frogbot that QuakeWorld players meet today is not Field's QuakeC. It is a descendant written in C, and it descends from the 0.13 test build, not from 0.12c.

The line runs through one mod. In June 1999 Matt "Asdf" McChesney released Frogbot Clan Arena (FBCA), "a Quake mod combining the Frogbot and Clan Arena." The notes for its version 0.83 begin "Using Frogbot 0.13 Test as base instead of 0.12c", and the archive carries Field's 0.13 readme byte for byte (McChesney, 1999, `whatsnew.txt` and `readme.txt`). The QuakeWorld line of FBCA passed to ParboiL, whose 1.01kt final of March 2007, the latest of his builds in the Quake Bot Archive, still says "This mod based on frogbot 0.13test by Robert Field" (ParboiL, 2007, `fbca101kt_eng.txt`, first line). Its waypoint-loading and routing files differ from 0.13's by fewer than fifty lines each, except `route_calc.qc`. The map list grew most in this line: a build of FBCA 1.01kt dated April 2006, credited to Trinca, registers waypoints for 375 maps (Trinca, 2006).

In November 2016 the developer meag added these bots to KTX, a server-side game mod for QuakeWorld, by converting the QuakeC to C. The converted files say "Converted from .qc on 05/02/2016", and most keep the copyright lines of the FBCA 1.01kt files they came from, in sixteen of them beginning with "Robert 'Frog' Field" (QW-Group, 2026). They also keep 0.13's layout. Of the bot, routing and waypoint functions in KTX that share a name with a function of Field's, more than forty exist only in 0.13, such as `FrogbotPrePhysics1` and the `Calc_G_time_` routing stages, and none exist only in 0.12c.

KTX does not run Field's code, and it moves its bots differently. A KTX bot is a real client of the server. Each frame it hands the engine a movement command, and the server's own player physics moves it, as a comment in KTX's `bot_blocked.c` explains. The emulated player movement that Field built in Frogbot Physics, which this book reads, has no counterpart there. What KTX keeps is the need for hand-placed waypoints: each supported map has its own `.bot` file.

Distributions and engines carry this descendant rather than a bot of their own, as [Table A.2](#table-a-2) shows.

###### Table A.2 — Where the Frogbot's descendant ships today {#table-a-2}

| Project | What it ships or does | Bot code | Descends from |
|---|---|---|---|
| KTX (server mod) | The bots, built in by default | C translation of FBCA, extended since 2016 | 0.13 via FBCA 1.01kt |
| nQuake (installer) | The ezQuake client, a compiled KTX and waypoints for 56 maps; its startup text explains how to play against bots | None of its own | KTX |
| ezQuake (client) | Runs KTX in its built-in local server, with a small movement change "for Frogbots" | None of its own | KTX |
| FTEQW (engine) | Implements the calls KTX uses to add and drive bots | None of its own | KTX |

*Sources: QW-Group (2026), nQuake (2026), ezQuake (2026) and FTE (2026), the repositories as of December 2026. They show where the bot ships, not how many players use it or whether they prefer it to other bots, and the book makes no claim about either.*

So this book explains the ancestor. Its decision-making, waypoints and skill settings are where today's bots began, but a reader who opens KTX will find 0.13's file layout and routing, 0.13's skill scale of 0 to 20 rather than 0.12c's 0 to 200, and the engine's movement in place of Field's.
