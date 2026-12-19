# Search record: where the Frogbot is used today

Task: usage (Check where the Frogbot is used today), 19 December 2026. Question: is the Frogbot still the preferred bot of QuakeWorld players, is it built into current engines, distributions or mods, and which Field release does each documented use descend from? Results feed the A1 anchor test in [project.md](../project.md).

## Scope and inclusion

- **Included:** current projects named in Jason's notes or the task message (KTX by way of FBCA, nQuake, ezQuake, FTEQW), read in their own repositories or release archives; and the FBCA archives needed to trace KTX back to a Field release.
- **Excluded by instruction:** community surveys and forum opinion, the many other Frogbot mods (Holy Wars Frogbot Edition, qwsvfrog, the Amiga build, the 2005 FBCA waypoint packs except where named below), and any explanation of why players prefer the bot.
- **Not searched:** web search engines and forums. GitHub's search API was unavailable (no linked GitHub account), so every repository was cloned and searched locally instead. The search is therefore bounded to the named projects; a current use outside them would not be found.

## Queries and reads

| Date | Target | Query or read | Result |
|---|---|---|---|
| 19 Dec 2026 | `gh api search/code` for `frogbot` in QW-Group, fte-team, nQuake, ezQuake | Refused: no linked GitHub account | Replaced by local clones below |
| 19 Dec 2026 | `QW-Group/ktx`, shallow clone at aca79c3 (18 Dec 2026) | `grep -ril frogbot`; file headers of `src/bot_*.c`, `route_*.c`, `marker_*.c`; `CMakeLists.txt` `BOT_SUPPORT` | 29 files mention Frogbot. 22 bot/route/marker files say "Converted from .qc on 05/02/2016" (one 07/02/2016) and name their QuakeC origin (`bot/botthink.qc` etc.); copyright lines start "Robert 'Frog' Field" 1997-1999, then McChesney, Numb, DMSouL, Justice, 3d[Power], rxr, ParboiL. `BOT_SUPPORT` defaults ON. |
| 19 Dec 2026 | `QW-Group/ktx` full history (blobless clone) | `git log --diff-filter=A` on `src/bot_botthink.c`, `route_calc.c`, `marker_load.c` | Added in ca4c716, 8 Nov 2016, author meag, "FROGBOTS: Integrate frogbots into KTX". |
| 19 Dec 2026 | KTX `src/bot_blocked.c`, `bot_movement.c`, `bot_botphys.c` | read | Bots call `trap_SetBotCMD`; the server's player movement moves them ("In PR2 bots, we each bot sends command to server, and physics then match standard player movement, no cheating"). `FrogbotPrePhysics1/2` keep only bookkeeping. Field's movement emulation is absent. |
| 19 Dec 2026 | KTX vs stored 0.12c and 0.13 | Function-name comparison (`/tmp` script: QuakeC definitions by regex; C definitions in `bot_*.c`, `route_*.c`, `marker_*.c` by regex) | 468 KTX functions; 115 share a name with Field's QuakeC: 69 in both 0.12c and 0.13, 46 only in 0.13, 0 only in 0.12c. Regexes can miss definitions; the zero is the decisive count. |
| 19 Dec 2026 | Quake Bot Archive, blobless clone at 8113130 | `git ls-tree` for `frog|fbca` | 20 FBCA archives and texts in `bin/` (0.83 to 1.02kt); `bin/frogbot/` holds FBCA-derived builds. |
| 19 Dec 2026 | `bin/fbca083.zip` | `fbca.txt`, `whatsnew.txt`, file list; SHA-256 of `readme.txt` | FBCA 0.83, 15 Jun 1999, Matt 'Asdf' McChesney: "Using Frogbot 0.13 Test as base instead of 0.12c". Its `readme.txt` is byte-identical to the 0.13 readme; `readme012c.txt` to 0.12c's. |
| 19 Dec 2026 | `bin/fbca092kt-src.zip` (files to Jan 2002) | `cmp` against stored 0.13 | `route_fields.qc`, `route_lookup.qc`, `marker_load.qc`, `mathutil.qc`, `lists.qc` byte-identical to 0.13; tree keeps 0.13 extras (`arcade`, `array`, `maze`, Creepcam). |
| 19 Dec 2026 | `bin/fbca101final.zip` (`src.zip` 9 Oct 2007; readme 8 Mar 2007) | `doc/fbca101kt_eng.txt`; headers; line diffs against 0.13 | "This mod based on frogbot 0.13test by Robert Field". 21 of 22 KTX bot-file copyright blocks match the same-named FBCA 1.01kt file exactly (`client.qc` differs). Non-blank differing lines vs 0.13: route_fields 4, load 5, marker_load 15, route_lookup 39, marker_util 40, route_calc 400. |
| 19 Dec 2026 | `bin/fbca101kt.txt` | header | FBCA 1.01kt se, 7 Dec 2003, ParboiL: "combines Frogbot, Clan Arena and Kombat Teams (KTPro)". |
| 19 Dec 2026 | `bin/frogbots-099.zip` | `readme.txt` | Baker, 15 Oct 2008: FBCA 0.99Y is "a modification of Paraboil's FBCA 0.92KT", NetQuake. Not current; lineage only. |
| 19 Dec 2026 | `bin/frogbot/frogbot379_FTE+server+5808.7z` | file list; readmes; `strings` on `qwprogs.dat` | Third-party bundle (2021) of `fteqwsv.exe` with a QuakeC `qwprogs.dat` (2011) reporting `mod_version 1.01kt` and ParboiL; its readme (Lisbon, 2005) calls it "a modification of Parboil Fbca". Runs FBCA QuakeC on FTE's server; not an FTE release. |
| 19 Dec 2026 | `nQuake/distfiles`, shallow clone at aa26996 (6 Dec 2026) | `git ls-files`; `unzip -l gpl/qw/ktx.pk3`; `grep bot non-gpl/qw/autoexec.cfg` | Client package ships ezQuake and `qw/ktx.pk3` with `qwprogs.qvm` (built 28 May 2025) and 56 `bots/maps/*.bot` files; server configs carry the same waypoints. `autoexec.cfg` prints "instructions on how to play against bots" ("1 is easiest, 20 hardest"), under a comment "Frogbot instructions". |
| 19 Dec 2026 | `nQuake/nQuake` at d0e7eb7 (31 Oct 2022) | `grep -i bot` | Installer scripts only; no bot references beyond licence text. |
| 19 Dec 2026 | `ezQuake/ezquake-source` at 3edd9e9 (18 Dec 2026) | `grep -ril frogbot` | Two hits: `src/sv_user.c` ("temporary hack for Frogbots, who adjust after bumping into things", for PR2 bots) and `help_variables.json` (`cl_sv_packetsync`: disable for "older mods which fake players (frogbots)"). No bot logic. |
| 19 Dec 2026 | `fte-team/fteqw` at f09ac7c (2 Nov 2026) | `grep -ril frogbot`; `grep bot engine/server/pr_q1qvm.c` | One hit: `cmd.c` refuses to exec a config beginning "// This is nQuake's Frogbot config". `pr_q1qvm.c` implements `G_Add_Bot`, `G_Remove_Bot`, `G_SetBotUserInfo`, `G_SetBotCMD`, the calls KTX makes. No bot logic. |

## Answers

- **Built into current mods, distributions or engines:** supported, narrowed. Today's bot is KTX's, a 2016 C translation of ParboiL's FBCA 1.01kt QuakeC, which is built on Field's 0.13 test. nQuake ships it; ezQuake and FTEQW host it. None runs Field's QuakeC. The only Field-derived QuakeC still in circulation in these sources is FBCA itself and third-party bundles of it.
- **Preferred bot of QuakeWorld players:** not tested by primary sources. Shipping is evidence of availability, not of preference; the claim stays out of the book.
- **Which release:** 0.13 for every documented current use. The FBCA 0.83 notes imply FBCA before 0.83 used 0.12c; no current use descends from 0.12c.
- **A1:** both reopening conditions now hold (C14 and C23). The anchor reopens for Jason's decision; see the receipt.

## Not checked

- Older nQuake releases that shipped a "Frogbot config" (FTE's guard implies one); no copy was sought.
- KTX's per-function equivalence to FBCA QuakeC beyond headers and names; the route computation, skill and goal code were not diffed line by line.
- Other engines (mvdsv, QuakeSpasm, vkQuake, Ironwail) and other bots (for example in Quake re-release or KTX alternatives): outside the task's named leads.
