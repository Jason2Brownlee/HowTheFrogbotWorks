# Code inventory of the Frogbot releases

[Boundary](boundary.md) · [Sources](sources.md) · [Claims](claims.md) · [Stored source](../code/README.md) · [Machine-readable inventory](code_inventory.json)

Task `search` (Inventory the releases and source code), 18 December 2026. Inputs: the five Frogbot archives Jason attached to this chat. Method: every archive was listed and hashed; `readme.txt`, `srcnotes.txt`, `frogphys00.txt`, `preprogs.src`, `settings.h` and `progs.src` were read in full; every `.qc` file of 0.12c was parsed for function definitions, preprocessor branches and call edges with a throwaway script, and the functions on the bot's frame path were spot-read by hand. Nothing was compiled or run. Roles are provisional readings of each body, not chapter text.

## 1. Findings

1. **All five archives are byte-identical to the copies in Jason's public Quake Bot Archive.** Each SHA-256 below matches the file of the same name under `bin/` in <https://github.com/Jason2Brownlee/QuakeBotArchive>, retrieved 18 December 2026. That is the provenance we can verify. Where Jason first obtained each archive is not recorded in the archive repository.
2. **Field's GPL permission is verified at its source, but it does not cover everything in the trees.** The quakeworld.nu news item of 4 October 2007 quotes Field: "I give permission to release all versions of the Frogbot under the GPL (GNU General Public License)." It names no GPL version. Inside the archives the only licence text is Field's 1998 notice, which allows redistribution only of the intact archive. Third-party code is credited but carries no licence: Kasuha's KasCam, Zoid's CTF and hook code, and in 0.13 the Creepcam code, whose use the 0.13 readme says needs its authors' permission. id's QuakeC base is the lineage task's question.
3. **Source is now stored under `workflow/code/`.** 0.12c is stored complete and unchanged (source, build notes, configs, bot profiles; no binaries). 0.13 is stored unchanged except that the three Creepcam files are left out, because of the readme's explicit permission condition. They are off the bot's path. See [section 4](#4-licence-and-storage-decision).
4. **0.12c has 32 `.qc` files, 23,321 lines and 749 function definitions** (including both variants where a function is defined separately for QUAKE and QUAKEWORLD). Of these, 41 compile only under `MANUAL` (all in `marker.qc`), 40 only under QUAKE and 24 only under QUAKEWORLD. 212 lie on the per-frame path of a bot in at least one shipped build; 186 more are engine callbacks a bot can trigger (item pickups, projectiles, doors, death animations).
5. **Correction to the boundary record.** A Frogbot is not an engine client slot. `InitFrogbots` (`lists.qc`) spawns a pool of `maxplayers` ordinary entities at map load, and `AddBot` takes one of them (`EntityAt(first_frogbot, maxplayers - numberofbots)`). Field's own `Add_client` puts it on his client list and sets `FL_CLIENT`. The bot does take a scoreboard position (`score_pos`), and in the NetQuake build it borrows the real client-slot entity as a display shadow (`.aiment`, positioned each frame in `FrogbotPostPhysics`). Because the engine never treats it as a client, it never calls `PlayerPreThink` or `PlayerPostThink` for it. Field's code calls the shared halves itself (`PlayerPreThink_apply` from `FrameAI`, `PlayerPostThink_apply` from `FrogbotPostPhysics`). The introduction's sentence that a Frogbot "occupies one of the server's player slots" still holds in the scoreboard sense. Claim C08 and project.md are reworded.
6. **Field wraps several builtins.** In `defs.qc` and `botai.qc`, `sound`, `remove`, `sprint`, `bprint` and `stuffcmd` are QuakeC functions that call the renamed builtins (`sound_apply`, `remove_apply`, …). The `sound` wrapper calls `check_sound`, which is how bots "hear" a player within 1,000 units. The lineage diff must treat these as Field's code, not as id's builtin calls.
7. **A1 test: the frame-path functions differ materially in 0.13.** Of the eleven functions named in A1, `FrameAI`, `BestLook` and `LoadMarkers` no longer exist in 0.13. The other eight all changed, with 33–90% of normalized lines matching. In 0.13 the skill scale runs 0–20, and `SetAttribs` drives most behaviour parameters from a fixed `smartness = 10` instead of from skill. Teleporter travel time changes from 0.5 s to 0, water links get their own speed, and route computation gains a dozen further stages (`Calc_G_time_3_path` to `Calc_G_time_14`). The first reopening condition holds. The second (today's maintained Frogbot derives from 0.13) is untested until the usage task, so the anchor stays 0.12c. No decision is needed now.
8. **Releases without source.** 0.00 to 0.11b ship without QuakeC source (Brownlee's essay, L01; none was supplied here). Source exists for Frogbot Physics 0.00 and 0.01, 0.12b, 0.12c and 0.13. Archives listed in the Quake Bot Archive but not supplied here are 0.00, 0.03, 0.05, 0.07, 0.09, 0.11b, `frogfix1.zip`, and (as names only, no file) 0.12a, 0.11a and `frogbot_demo.zip`.

## 2. Archives

| Archive | Release | Readme date | Bytes | Entries | SHA-256 | QuakeC source | Provenance |
|---|---|---|---:|---:|---|---|---|
| `frogbot012c.zip` | 0.12c | 23 Oct 1998 | 384,238 | 57 | `f2cc4c5a8ed8eccfa04d5a7e55f03c7d7c03d6bdfe181821cdf44dcdc54a8325` | yes, `frogbot/src/`, 32 `.qc` + `preprogs.src` | Attached by Jason; identical to QuakeBotArchive `bin/frogbot012c.zip` |
| `frogbot013.zip` | 0.13 test | 26 Apr 1999 | 494,791 | 12 (+73 in nested zips) | `3ab7a6ef1b1bfb6faded7da662f7a29b1549692941cc5bee2ec55c32033e6ed4` | yes, nested `src.zip`, 52 `.qc`, 31,339 lines, plus `settings.h`, `maps.h`, `progdefs.h`, `progs.src` | Attached by Jason; identical to `bin/frogbot013.zip` |
| `frogbot012b.zip` | 0.12b | 19 Oct 1998 | 383,221 | 57 | `4b464d8d1f1383cbf8e6925377cae9a0c765e7a52c315e7d3e0acfc9e41417fe` | yes, same 32 files as 0.12c | Attached by Jason; identical to `bin/frogbot012b.zip` |
| `frogphys00.zip` | Physics 0.00 | 7 Jan 1998 | 125,778 | 23 | `f123b9856465040232b71ff2c1ed711a96e4589512453a4b7ee4fbf215bb837e` | yes, 19 `.qc`, `frogphys.qcp` | Attached by Jason; identical to `bin/frogphys00.zip` |
| `frogphys001.zip` | Physics 0.01 | 7 Jan 1998 (readme unchanged) | 125,824 | 24 | `9cf5be1cf5c5ed0dba007f9086b7f9e4339ef703ef9dff0b8f1a34d4522ad4b1` | yes, as 0.00 | Attached by Jason; identical to `bin/frogphys001.zip` |

Notes on contents:

- **0.12c** holds `readme.txt`, `srcnotes.txt`, `progs.dat`, `qwprogs.dat`, `quake.rc`, `frogbot.cfg`, `frontend.cfg`, 17 `.bot` profiles and `src/`.
- **0.12b to 0.12c.** The same 57 file names. 19 of the 33 source files differ, most in `botimp.qc` (277 changed lines), `botthink.qc` (191), `triggers.qc` (117), `marker.qc` (109) and `defs.qc` (111). The readme adds `noflash`; `srcnotes.txt` adds `@` to the batch lines and note 8 on saving map files. The bot profiles are identical.
- **0.13** holds `readme.txt`, `readme012c.txt` (byte-identical to the 0.12c `readme.txt`), both binaries, five configs, `bots.zip` (17 profiles) and `src.zip`. It still supports only dm4, dm6 and ztndm3 (`maps.h`).
- **Physics 0.01 against 0.00.** Only `botphys.qc` (one water-jump line: `self.velocity = self.movedir + '0 0 1' * self.velocity_z` becomes separate x and y assignments) and `Pak0.pak` differ, and 0.01 adds `progs.dat`. The two `frogphys00.txt` readmes are identical, so 0.01 carries no separate readme or date.

Full file lists with sizes, dates and digests are in [section 9](#9-archive-file-lists).

## 3. Build notes from the archives

- **0.12c** (`srcnotes.txt`): compile with John Cook's `preqcc` precompiler, then a QuakeC compiler (`qcc.exe`). `defs.qc` must begin with exactly one of `#define QUAKE`, `#define QUAKE` plus `#define MANUAL`, or `#define QUAKEWORLD`. The first line of `preprogs.src` names the output: `#pragma PROGS_DAT ../progs.dat` for QUAKE, `../qwprogs.dat` for QUAKEWORLD. The shipped tree is set for QUAKE. The readme says the release was compiled with Mr Elusive's `meqcc.exe`. Waypoint editing needs the `MANUAL` build, `-condebug`, and a cut and paste of `SaveMarkers` output into a map file listed in `preprogs.src` and loaded in `LoadMarkers`.
- **0.13** (`readme.txt`): compile with `meqcc` v1.2 (10 December 1998). Options live in `settings.h` (`QUAKE`, `MANUAL`, `CREEPCAM`, `KASCAM`, `MAZE`, `CONSOLE`, `LETTERCODES`, `TALK`, `ARCADE`), and QuakeWorld is selected by removing `#define QUAKE`, which then undefines the NetQuake-only extras. Three demo builds needed small source edits (`runambush`, `height`). The readme says the source is "warts and all" and may be broken outside deathmatch 6 without powerups.
- **Physics 0.00**: a `frogphys.qcp` project file for a QuakeC IDE lists the files. The readme explains how Field reverse-engineered `MOVETYPE_WALK` from printed velocities.

## 4. Licence and storage decision

Permission texts found, quoted exactly:

- 0.12b, 0.12c and 0.13 (`readme012c.txt`): "The modifications included in this archive are Copyright 1998, Robert Field. The original QuakeC source is Copyright 1996, id software." and "You may distribute this Quake modification in any electronic format as long as all the files in this archive remain intact and unmodified and are distributed together."
- Physics 0.00 and 0.01 add: "Authors MAY use these modifications as a basis for other publicly available work, on condition that they acknowledge that they are using my work by retaining the sprint statement "This mod uses the Frogbot physics code, which was developed by Robert Field."" and require that derived public works include their QuakeC source.
- 0.13 on Creepcam: "You must seek the permission of the authors of Creepcam before using any of the included Creepcam code." Its thanks section adds that Simon Byrnand allowed Field to use the code.
- No GPL text, `COPYING` file or GPL header appears in any archive.
- Outside the archives: quakeworld.nu news item 177, 4 October 2007, by JohnNy_cz, quotes Field's grant for "all versions of the Frogbot", with no GPL version.

Decision. Field's 2007 grant covers his code in every release, and the project needs the text in every later chat, so the 0.12c tree is stored complete and unchanged. That includes the credited third-party files, which are inseparable from id-named files (CTF lines run through `items.qc`, `weapons.qc`, `client.qc`, `player.qc`, `world.qc`). The same files are already public in the Quake Bot Archive. The 0.13 Creepcam files (`Creephks.qc`, `Creepmov.qc`, `Creepswc.qc`) are left out because the readme sets a permission condition we cannot show was met. They are off the bot's path, and 0.13 is contrast only. The remaining risk is the licence of KasCam and Zoid's code, which no grant covers. The book quotes none of it. If Jason prefers caution before pushing to a public repository, deleting `workflow/code/0.12c/src/kascam.qc` and `hook.qc` costs the book nothing. A licence for the repository and the book is a separate later task; see the open issues.

## 5. Entry points and how control reaches the bot

Engine entry points defined in 0.12c, both builds unless marked: `main` (empty), `worldspawn`, `StartFrame`, `PlayerPreThink`, `PlayerPostThink`, `ClientConnect`, `PutClientInServer`, `ClientDisconnect`, `ClientKill`, `SetNewParms`, `SetChangeParms`, and in QUAKEWORLD only `SpectatorConnect`, `SpectatorThink`, `SpectatorDisconnect`. Spawn functions such as `info_player_deathmatch`, `item_*`, `weapon_*` and `trigger_teleport` run at map load.

Map load:

1. `worldspawn` (`world.qc`) precaches and schedules `InitFrogbots` as a think on the `dropper` entity 0.2 s later.
2. `InitFrogbots` (`lists.qc`) spawns the bot pool and the `postphysics` entity (think `FrogbotPostPhysics`), spawns runes, and calls `LoadMarkers` (`marker.qc`).
3. `LoadMarkers` calls `map_dm4`, `map_dm6` or `map_ztndm3` by `mapname`, otherwise sets `invalid_map`. Each map file creates markers with `N`, assigns goals (`G1`–`G24`), zones (`Z1`–`Z16`), links (`.P0`–`.P5`) and link descriptions (`.D0`–`.D5`). `spawn_load` then starts route computation as staged thinks (`Calc_G_time_1`, `Calc_G_time_2`, `Calc_G_time_2_apply`) spread over frames.

Adding a bot: an impulse command (`ImpulseCommands` in `botimp.qc`) or a saved profile (`LoadFrogbot`, called from `StartFrame` after a map change) reaches `AddBot`. It takes a pool entity, sets name, colours and `SetAttribs`, then calls `ClientConnect_apply` and `PutClientInServer` (`client.qc`). There the bot gets `MOVETYPE_STEP` and `touch = thud_touch` instead of `MOVETYPE_WALK`.

Each server frame:

1. The engine calls `StartFrame` (`world.qc`). It computes `real_frametime` (QW: from `time - old_time`), periodically runs `CheckParameters`, sets the marker-touch tick (`marker_time`, every 0.1 s) and the per-frame friction constants. Then it sets `postphysics.nextthink = 0.001` so `FrogbotPostPhysics` runs later in this frame, runs `LoadFrogbot` while bots are loading, and calls `FrameAI`.
2. `FrameAI` (`botai.qc`, 686 lines) has three passes over Field's client list (`first_client`):
   - **Before physics, for bots:** clear `.button2`; apply `DoFriction` (and in NetQuake `DoubleFriction`); then `VelocityForArrow` (`botphys.qc`) turns the current `.arrow` into a velocity as a player's acceleration would, and `AvoidHazards` (`botthink.qc`) predicts the next position, jumps on `JUMP_LEDGE` links and steers away from edges (`AvoidEdge`, `RunAlongEdge`, `CanJumpOver`). Other clients are made non-solid during this pass.
   - **Think, every 0.19–0.21 s per client** (`frogbot_nextthink`): `UpdateWeapons` when flagged; locate the current marker (`LocateMarker`); choose or keep an enemy (`Visible_360`, `Visible_infront`, `BestEnemy`); refresh the goal every 2–3 s (`UpdateGoal`, which calls each item's `.desire` function through `EvalGoal` and `EvalGoal2`); step along the waypoint graph (`frogbot_marker_touch`, `EvalPath`); choose movement keys (`BestArrowForDirection`, with dodging); aim the "mouse" (`BestLook` or the enemy, with skill-limited turning); choose a weapon (`SelectWeapon`); and every `firing_reflex` seconds decide fire (`SetFireButton`).
   - **Pre-think emulation for bots:** water level from `pointcontents`, `PlayerPreThink_apply` (`client.qc`) as the engine would run it for a player, a gravity correction, and `PlayerDeathThink` for dead bots.
3. The engine moves every entity. A bot moves as a `MOVETYPE_STEP` entity, and Field manipulates `FL_ONGROUND` through `thud_touch` and `FL_THUD` (not yet traced). Engine callbacks fire during this pass: item touches (`health_touch`, `weapon_touch`, `BackpackTouch` and others), `teleport_touch`, door and platform triggers, projectile thinks (`RocketAlert` and `GrenadeAlert1` warn bots of explosions by marking markers).
4. `FrogbotPostPhysics` (`botphys.qc`) runs as `postphysics`'s think. We infer it runs after the bots move, because the engine runs entities in number order and this entity was spawned after the pool. For each bot it restores ground and water state, finds wall contact (`obstruction`), retries a step with `walkmove`, and calls `PlayerPostThink_apply` (weapon fire through `W_Attack`, impulses, powerup expiry). In QW with the proxy option it broadcasts `SetPlayerInfo`. In NetQuake it moves the display shadows and runs the KasCam cameras.

For a human client the engine calls `PlayerPreThink` and `PlayerPostThink`, which call the same `_apply` halves. The `frogbot` command (`ToggleFrogbot`) lets `FrameAI` drive a human player's entity too (NetQuake only).

## 6. Path, build and third-party flags

Every 0.12c function has a row in [section 8](#8-function-inventory-for-012c), and the same data with call edges is in [code_inventory.json](code_inventory.json). The path label is computed per build from call edges, starting at `StartFrame` and `FrogbotPostPhysics`. It follows calls through function-valued fields (`.desire`, `.zone_marker`, `.sub_arrival_time`, `.th_die`, `.th_pain`, `.use`, `.think1`) but not `.think`, `.touch` or `.blocked`, which the engine dispatches. Load-only branches of `StartFrame` (`LoadFrogbot`, `CheckParameters`, `InitParameters`) are cut, and the third-party files are not entered. The labels:

| Label | Meaning | Functions |
|---|---|---:|
| F | On the per-frame path of a bot in a shipped build | 212 |
| E | Engine-dispatched callback a bot's frame can trigger (touch, think, blocked, animation frames) | 186 |
| C | Connect, bot spawn and removal, or periodic server housekeeping | 61 |
| L | Map load: spawn functions, waypoint data, route computation | 161 |
| H | Human clients only: commands, impulses, cameras, observers | 66 |
| X | Compiled but not reached in a shipped build (for example hook code bots never fire) | 22 |
| – | `MANUAL` build only | 41 |

Counts use the QUAKEWORLD label where a function exists in that build, otherwise the QUAKE label. Limits: the labels over-include rather than miss (F includes message printing on the death path), and E does not check which entity classes exist on dm4, dm6 and ztndm3, because the map BSPs were not supplied. Chapters must confirm a function's stage before relying on its label.

Third-party flags come from file headers and Field's own markers `// CTF ->`, `// CTF <-`, `// KasCam ->` and `// KasCam <-`: KasCam (`kascam.qc`, NetQuake only, 21 functions), hook (`hook.qc`, 17), observer (`observ.qc`, 5), CTF (15 functions: `teamplay.qc`, whose only live function has a commented-out body; the rune functions in `items.qc`; `SetWeapon` and the rune sounds in `weapons.qc`; the hook animation frames in `player.qc`), and 13 functions that contain marked CTF or KasCam lines inside Field's or id's code. `goal_rune`, the bots' desire for runes, sits inside the CTF-marked block but is Field's bot code. The lineage task settled these cases and added per-build lineage labels (`lineage_QUAKE`, `lineage_QUAKEWORLD`) to [code_inventory.json](code_inventory.json); see [lineage.md](lineage.md).

## 7. 0.12c against 0.13

File level: 29 file names are shared. All differ byte for byte, `server.qc` and `version.qc` included. 0.12c's `botai.qc`, `marker.qc` and `teamplay.qc` are gone in 0.13. 0.13 adds 23 `.qc` files: bot AI split into `botenemy`, `botgoals`, `bothazd`, `botpath`, `botstat` and `botweap`; routing in `route_calc`, `route_fields`, `route_lookup`, `marker_load`, `marker_util` and `loadmap`; editor code in `manual.qc`; and extras (`array`, `maze`, `arcade`, `console`, `talk`, `lettcode`, `load`, Creepcam). Every 0.12c `.qc` file except those three has a counterpart. 0.13 has 52 `.qc` files and 31,339 lines.

Function level, by name after removing comments and whitespace: 423 names identical, 298 changed, 22 removed and 369 added. 170 of the additions are in `route_lookup.qc`, 31 are Creepcam and 20 are the maze game. Of the 212 F-path functions of 0.12c, 128 are unchanged (38 of them moved to another file), 78 changed and 6 were removed (`FrameAI`, `BestLook`, `RunAlongEdge`, `FallSpot`, `NonTeleport`, `InitDynamicItem`).

**A1 test** (frame-path functions named in project.md):

| Function | 0.12c | 0.13 | Matching lines | Material difference |
|---|---|---|---|---|
| `StartFrame` | `world.qc`, 35 lines | `world.qc`, 67 | 17 | Yes: staged init (`InitFrogbots1`/`2`), hazard timer, optional double bot physics in QW, `FrogbotPrePhysics1` replaces `FrameAI` |
| `FrameAI` | `botai.qc`, 686 lines | removed | — | Yes: split into `FrogbotPrePhysics1`/`2`, `ThinkTime` and others |
| `VelocityForArrow` | `botphys.qc` | `botphys.qc` | 127 of 135 | Yes but small: air-turning rate capped at 270°/s under a new `AIR_ACCELERATION` state, `frametime` instead of `real_frametime` |
| `AvoidHazards` | `botthink.qc`, 150 | `bothazd.qc`, 299 | 121 | Yes: doubled, new hazard prediction |
| `UpdateGoal` | `botai.qc`, 204 | `botgoals.qc`, 166 | 143 | Yes |
| `EvalPath` | `botai.qc`, 73 | `botpath.qc`, 74 | 56 | Yes |
| `BestLook` | `botai.qc` | removed (commented-out name in `botpath.qc`) | — | Yes |
| `SetFireButton` | `botai.qc`, 164 | `botweap.qc`, 180 | 78 | Yes |
| `SetAttribs` | `botimp.qc`, 29 | `botimp.qc`, 27 | 14 | Yes: skill 0–20; most parameters fixed by `smartness = 10` |
| `LoadMarkers` | `marker.qc` | removed (`LoadMap` in `loadmap.qc`) | — | Yes |
| `TravelTime` | `marker.qc`, 7 | `route_calc.qc`, 18 | 5 | Yes: teleport 0 s, water speed, `JUMP_LEDGE` implies `NO_DODGE` |

Line counts here are non-blank lines after comments are removed. Result: the frame-path functions differ materially. Per A1 the anchor reopens only if the usage task also finds that today's maintained Frogbot derives from 0.13. Until then 0.12c stands.

## 8. Function inventory for 0.12c

Per-file summary. Line counts are raw; build-only counts are non-blank, non-directive lines inside `#ifdef` blocks. The boundary task's figures (for example 54 QUAKE-only lines in `botai.qc`) counted blank lines and differ slightly.

| File | Lines | Functions | QUAKE-only lines | QW-only lines | MANUAL-only lines | Functions on F path | Third party |
|---|---:|---:|---:|---:|---:|---:|---|
| `defs.qc` | 2230 | 12 | 197 | 197 | 21 | 3 | — |
| `kascam.qc` | 1072 | 21 | 960 | 0 | 0 | 0 | KasCam (Kasuha) |
| `teamplay.qc` | 536 | 1 | 0 | 0 | 0 | 0 | Threewave CTF |
| `subs.qc` | 153 | 8 | 0 | 0 | 0 | 2 | — |
| `combat.qc` | 300 | 4 | 6 | 0 | 2 | 4 | — |
| `items.qc` | 2016 | 76 | 40 | 10 | 14 | 34 | CTF, contains CTF lines |
| `observ.qc` | 166 | 5 | 41 | 77 | 0 | 0 | observer (from CTF) |
| `weapons.qc` | 1575 | 36 | 67 | 121 | 0 | 19 | CTF, contains CTF lines |
| `world.qc` | 440 | 9 | 106 | 35 | 1 | 3 | contains CTF lines |
| `version.qc` | 4 | 1 | 0 | 0 | 0 | 0 | — |
| `client.qc` | 1949 | 39 | 81 | 53 | 0 | 13 | contains CTF lines, contains KasCam lines |
| `player.qc` | 719 | 120 | 21 | 13 | 0 | 26 | CTF |
| `doors.qc` | 727 | 27 | 0 | 0 | 2 | 5 | — |
| `buttons.qc` | 163 | 8 | 0 | 0 | 0 | 2 | — |
| `triggers.qc` | 591 | 27 | 7 | 6 | 2 | 5 | — |
| `plats.qc` | 327 | 14 | 0 | 0 | 0 | 0 | — |
| `misc.qc` | 457 | 35 | 2 | 1 | 0 | 2 | — |
| `hook.qc` | 666 | 17 | 230 | 349 | 0 | 0 | Zoid hook |
| `server.qc` | 17 | 17 | 0 | 0 | 0 | 0 | — |
| `mathutil.qc` | 41 | 2 | 33 | 0 | 0 | 1 | — |
| `lists.qc` | 412 | 13 | 28 | 119 | 0 | 3 | — |
| `botutil.qc` | 452 | 8 | 3 | 0 | 0 | 8 | — |
| `botphys.qc` | 426 | 6 | 74 | 14 | 0 | 5 | — |
| `botthink.qc` | 276 | 4 | 0 | 0 | 3 | 4 | — |
| `botai.qc` | 2347 | 23 | 49 | 0 | 2 | 18 | — |
| `marker.qc` | 2786 | 148 | 0 | 0 | 1231 | 50 | — |
| `names.qc` | 539 | 17 | 4 | 56 | 0 | 5 | — |
| `botimp.qc` | 1696 | 44 | 136 | 57 | 6 | 0 | — |
| `match.qc` | 163 | 4 | 0 | 0 | 0 | 0 | — |
| `map_dm6.qc` | 26 | 1 | 0 | 0 | 0 | 0 | — |
| `map_dm4.qc` | 22 | 1 | 0 | 0 | 0 | 0 | — |
| `map_ztndm3.qc` | 27 | 1 | 0 | 0 | 0 | 0 | — |
| **Total** | **23321** | **749** | **2085** | **1108** | **1284** | **212** | |

Function rows, in compile order. **Path** uses the labels in [section 6](#6-path-build-and-third-party-flags); where the builds differ both are given. **In 0.13** compares the same-named function after removing comments and whitespace.

#### `defs.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 1167–1170 | `remove` | both | E | — | changed (22% similar), in array.qc | Wrapper over the remove builtin (renamed remove_apply) that removes self. |
| 1183–1187 | `stuffcmd` | both | F | — | changed (80% similar) | Wrapper over stuffcmd that only sends to real players (not bots). |
| 1297–1316 | `sprint` | both | F | — | changed (40% similar) | Wrapper over sprint that skips bots and respects the client's message level. |
| 1318–1328 | `bprint` | both | F | — | changed (47% similar) | Broadcast print implemented as sprint to each player. |
| 1331–1335 | `bprint_ftos` | both | C | — | identical | Broadcasts a number. |
| 1337–1341 | `bprintold_ftos` | both | C | — | identical | Broadcasts a number with the original bprint builtin. |
| 1343–1347 | `sprint_ftos` | both | E | — | identical | Prints a number to a client. |
| 1349–1353 | `localcmd_ftos` | both | C | — | identical | Sends a number to the server console. |
| 1355–1359 | `stuffcmd_ftos` | both | C | — | identical | Sends a number to a client console. |
| 1386–1390 | `cvar_set_` | both | C | — | identical | Sets a cvar to a number. |
| 1392–1400 | `cvar_log` | both | C | — | identical | Sets a cvar to a number and announces the change. |
| 1402–1406 | `sprint_` | both | H | — | identical | Prints a number to msg_entity. |

#### `kascam.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 49–52 | `CamVectors` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam vectors. |
| 55–114 | `CamReport` | QUAKE | H (QUAKE only) | KasCam | changed (98% similar) | KasCam camera (NetQuake): cam report. |
| 118–138 | `CamSqrt` | QUAKE | C (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam sqrt. |
| 142–146 | `CamVisible` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam visible. |
| 151–163 | `CamVisibleEnt` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam visible ent. |
| 167–177 | `CamHurry` | QUAKE | C (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam hurry. |
| 189–233 | `CamSmooth` | QUAKE | C (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam smooth. |
| 242–264 | `TryFlybyVector` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): try flyby vector. |
| 270–338 | `CamUpdatePos` | QUAKE | C (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam update pos. |
| 342–353 | `CamGoIdle` | QUAKE | C (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam go idle. |
| 357–363 | `CamFlybyTarget` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam flyby target. |
| 368–532 | `CamInitFlybyMode` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam init flyby mode. |
| 536–552 | `GetFollowCam` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): get follow cam. |
| 556–567 | `GetFollowTrg` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): get follow trg. |
| 571–594 | `CamUpdValues` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam upd values. |
| 598–751 | `CamIdleThink` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam idle think. |
| 755–839 | `CamFlyByThink` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam fly by think. |
| 843–864 | `CamFollowThink` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam follow think. |
| 868–956 | `CamFixedThink` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam fixed think. |
| 965–1048 | `CamThink` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam think. |
| 1052–1070 | `CamClientInit` | QUAKE | H (QUAKE only) | KasCam | identical | KasCam camera (NetQuake): cam client init. |

#### `teamplay.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 139–157 | `TeamCaptureDropFlagOfPlayer` | both | X | CTF | removed | CTF: drops a carried flag; body commented out, so it does nothing. |

#### `subs.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 1–1 | `SUB_Remove` | both | E | — | changed (0% similar) | Removes self. |
| 3–7 | `SUB_DelayRemove` | both | E | — | identical | Removes self on the next frame. |
| 14–27 | `SetMovedir` | both | L | — | identical | Converts angles to a move direction for doors and triggers. |
| 34–44 | `InitTrigger` | both | L | — | identical | Common trigger setup. |
| 46–78 | `SUB_CalcMove` | both | F | — | identical | Moves a brush entity to a destination at a speed. |
| 85–90 | `SUB_CalcMoveDone` | both | E | — | identical | Finishes a brush move. |
| 94–99 | `DelayThink` | both | E | — | changed (83% similar) | Delayed target firing. |
| 118–153 | `SUB_UseTargets` | both | F | — | identical | Fires an entity's targets and kills killtargets. |

#### `combat.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 14–33 | `CanDamage` | both | F | — | identical | Whether an explosion at the inflictor can reach the target (traces). |
| 43–51 | `TeamArmorDam` | both | F | — | identical | Whether armour may absorb damage from this attacker under armour-protect teamplay. |
| 61–239 | `T_Damage` | both | F | — | changed (85% similar) | Applies damage with quad, runes, armour and teamplay rules; updates bot damage values; calls pain/die. |
| 247–300 | `T_RadiusDamage` | both | F | — | identical | Applies splash damage to entities in the takedamage list within radius. |

#### `items.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 32–36 | `bf` | both | E | — | changed (35% similar) | Sends the bonus-flash command unless the client disabled flashes. |
| 42–48 | `SUB_regen` | both | E | — | changed (86% similar) | Item respawn: restores model and solidity, plays sound, reassigns bot goal data. |
| 50–53 | `goal_NULL` | both | F | — | identical | Desire function for items bots ignore: zero. |
| 62–99 | `PlaceItem` | both | L | — | removed | Delayed item setup: drops to floor, links to waypoint list and assigns virtual goal. |
| 108–115 | `StartItem` | both | L | — | changed (50% similar) | Common item spawn setup; queues the item for waypoint saving and schedules PlaceItem. |
| 138–141 | `goal_health0` | both | F | — | identical | Desire function for small health (reads desire_health0). |
| 143–146 | `goal_health2` | both | F | — | identical | Desire function for megahealth. |
| 148–189 | `item_health` | both | L | — | changed (84% similar) | Spawn function for health boxes; sets desire function. |
| 191–262 | `health_touch` | both | E | — | changed (81% similar) | Health pickup touch. |
| 264–288 | `item_megahealth_rot` | both | E | contains CTF lines | changed (86% similar) | Megahealth decay think. |
| 298–358 | `armor_touch` | both | E | — | changed (84% similar) | Armour pickup touch. |
| 363–366 | `goal_armor1` | both | F | — | identical | Desire function for green armour. |
| 368–384 | `item_armor1` | both | L | — | changed (71% similar) | Spawn function for green armour. |
| 388–405 | `goal_armor2` | both | F | — | identical | Desire function for yellow armour. |
| 407–423 | `item_armor2` | both | L | — | changed (74% similar) | Spawn function for yellow armour. |
| 427–443 | `goal_armorInv` | both | F | — | identical | Desire function for red armour. |
| 445–461 | `item_armorInv` | both | L | — | changed (74% similar) | Spawn function for red armour. |
| 471–481 | `bound_ammo` | both | E | — | identical | Clamps a player's ammo to maximums. |
| 484–499 | `RankForWeapon` | both | E | — | identical | Ranks a weapon for automatic switching. |
| 508–515 | `Deathmatch_Weapon` | both | E | — | changed (64% similar) | Switches to a picked-up weapon if it ranks higher. |
| 523–603 | `weapon_touch` | both | E | — | changed (79% similar) | Weapon pickup touch. |
| 609–612 | `goal_supershotgun1` | both | F | — | identical | Desire function for the super shotgun (weapons-respawn modes). |
| 614–620 | `goal_supershotgun2` | both | F | — | identical | Desire function for the super shotgun (weapons-stay mode: zero if held). |
| 622–642 | `weapon_supershotgun` | both | L | — | changed (55% similar) | Spawn function for the super shotgun. |
| 647–650 | `goal_nailgun1` | both | F | — | identical | Desire function for the nailgun. |
| 652–658 | `goal_nailgun2` | both | F | — | identical | Desire function for the nailgun (weapons stay). |
| 660–680 | `weapon_nailgun` | both | L | — | changed (55% similar) | Spawn function for the nailgun. |
| 685–688 | `goal_supernailgun1` | both | F | — | identical | Desire function for the super nailgun. |
| 690–696 | `goal_supernailgun2` | both | F | — | identical | Desire function for the super nailgun (weapons stay). |
| 698–718 | `weapon_supernailgun` | both | L | — | changed (55% similar) | Spawn function for the super nailgun. |
| 723–726 | `goal_grenadelauncher1` | both | F | — | identical | Desire function for the grenade launcher. |
| 728–734 | `goal_grenadelauncher2` | both | F | — | identical | Desire function for the grenade launcher (weapons stay). |
| 736–754 | `weapon_grenadelauncher` | both | L | — | changed (52% similar) | Spawn function for the grenade launcher. |
| 759–762 | `goal_rocketlauncher1` | both | F | — | identical | Desire function for the rocket launcher, adding the enemy's desire for it. |
| 764–770 | `goal_rocketlauncher2` | both | F | — | identical | Desire function for the rocket launcher (zero if held). |
| 772–790 | `weapon_rocketlauncher` | both | L | — | changed (52% similar) | Spawn function for the rocket launcher. |
| 796–799 | `goal_lightning1` | both | F | — | identical | Desire function for the lightning gun. |
| 801–807 | `goal_lightning2` | both | F | — | identical | Desire function for the lightning gun (weapons stay). |
| 809–827 | `weapon_lightning` | both | L | — | changed (52% similar) | Spawn function for the lightning gun. |
| 838–925 | `ammo_touch` | both | E | — | changed (82% similar) | Ammo pickup touch. |
| 932–938 | `goal_shells` | both | F | — | identical | Desire function for shells. |
| 940–967 | `item_shells` | both | L | — | changed (81% similar) | Spawn function for shells. |
| 972–978 | `goal_spikes` | both | F | — | identical | Desire function for nails (zero at 200). |
| 980–1007 | `item_spikes` | both | L | — | changed (81% similar) | Spawn function for nails. |
| 1012–1019 | `goal_rockets` | both | F | — | identical | Desire function for rockets. |
| 1021–1046 | `item_rockets` | both | L | — | changed (80% similar) | Spawn function for rockets. |
| 1052–1058 | `goal_cells` | both | F | — | identical | Desire function for cells. |
| 1060–1087 | `item_cells` | both | L | — | changed (81% similar) | Spawn function for cells. |
| 1098–1173 | `item_weapon` | both | L | — | changed (93% similar) | Spawn function for old-style ammo boxes. |
| 1182–1182 | `item_key1` | both | L | — | changed (0% similar) | Spawn function for silver key (removed or unused in deathmatch). |
| 1184–1184 | `item_key2` | both | L | — | changed (0% similar) | Spawn function for gold key. |
| 1193–1193 | `item_sigil` | both | L | — | changed (0% similar) | Spawn function for sigil. |
| 1203–1309 | `powerup_touch` | both | E | — | changed (41% similar) | Powerup pickup touch. |
| 1315–1333 | `item_artifact_invulnerability` | both | L | — | changed (71% similar) | Spawn function for the pentagram. |
| 1335–1354 | `lose_artifact_invulnerability` | both | F | — | identical | Ends pentagram effects. |
| 1359–1374 | `item_artifact_envirosuit` | both | L | — | changed (90% similar) | Spawn function for the biosuit. |
| 1376–1381 | `lose_artifact_envirosuit` | both | F | — | identical | Ends biosuit effects. |
| 1387–1390 | `goal_artifact_invisibility` | both | F | — | identical | Desire function for the ring. |
| 1392–1410 | `item_artifact_invisibility` | both | L | — | changed (46% similar) | Spawn function for the ring. |
| 1412–1442 | `lose_artifact_invisibility` | both | F | — | changed (42% similar) | Ends ring effects. |
| 1448–1451 | `goal_artifact_super_damage` | both | F | — | identical | Desire function for quad: 200 plus total_damage. |
| 1453–1478 | `item_artifact_super_damage` | both | L | — | changed (40% similar) | Spawn function for quad. |
| 1480–1499 | `lose_artifact_super_damage` | both | F | — | identical | Ends quad effects. |
| 1517–1549 | `LocateDynamicItem` | both | E | — | changed (50% similar) | Think on backpacks and runes: keeps their nearest marker current or removes/respawns them. |
| 1557–1560 | `G_is_connected` | both | X | — | identical | Stub returning TRUE (unreferenced). |
| 1568–1578 | `InitDynamicItem` | both | F | — | removed | Attaches a dropped item to its nearest waypoint and schedules LocateDynamicItem. |
| 1580–1586 | `goal_health_backpack` | both | F | — | identical | Desire function for backpacks: 20. |
| 1588–1718 | `BackpackTouch` | both | E | — | removed | Backpack pickup touch; refreshes bots' goals. |
| 1726–1820 | `DropBackpack` | both | F | — | changed (83% similar) | Drops a backpack on death and registers it as a dynamic bot goal. |
| 1838–1844 | `goal_rune` | both | F | CTF | identical | Desire function for runes: 200 if the bot has none. |
| 1846–1852 | `SelectRuneSpawnPoint` | both | E | CTF | identical | Runes (CTF): picks a spawn point for a rune. |
| 1854–1894 | `RuneTouch` | both | E | CTF | changed (81% similar) | Runes (CTF): rune pickup touch. |
| 1898–1908 | `RuneRespawn` | both | E | CTF | changed (88% similar) | Runes (CTF): moves a rune to a new spawn point. |
| 1910–1962 | `Do_DropRune` | both | F | CTF | changed (83% similar) | Runes (CTF): spawns and tosses a rune entity. |
| 1970–1981 | `DropRune` | both | F | CTF | identical | Runes (CTF): drops a player's rune on death. |
| 1990–2015 | `SpawnRunes` | both | C | CTF | identical | Runes (CTF): spawns the four runes at match start. |

#### `observ.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 1–15 | `ObserverTeleporter` | both | H | observer | identical | Observer: lets observers pass through teleporters. |
| 19–68 | `ObserverPreThink` | QUAKE | H (QUAKE only) | observer | changed (96% similar) | Observer (NetQuake): observer flight movement. |
| 97–123 | `SpectatorConnect` | QUAKEWORLD | H (QW only) | observer | changed (95% similar) | Observer (QuakeWorld): spectator connect; frees a slot by removing a bot. |
| 132–138 | `SpectatorDisconnect` | QUAKEWORLD | H (QW only) | observer | identical | Observer (QuakeWorld): spectator leaves. |
| 147–165 | `SpectatorThink` | QUAKEWORLD | H (QW only) | observer | identical | Observer (QuakeWorld): spectator per-frame think and commands. |

#### `weapons.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 13–37 | `W_Precache` | both | L | contains CTF lines | identical | Precaches weapon sounds. |
| 39–42 | `crandom` | both | F | — | identical | Random number in -1..1. |
| 50–53 | `SpawnBlood` | QUAKE | F (QUAKE only) | — | identical | Blood particle effect. |
| 57–66 | `SpawnBlood` | QUAKEWORLD | E (QW only) | — | identical | Blood particle effect. |
| 74–136 | `W_FireAxe` | both | E | — | identical | Fires the axe. |
| 147–159 | `spawn_touchblood` | both | E | — | changed (62% similar) | Blood on axe hit. |
| 188–288 | `FireBullets` | both | F | — | identical | Fires shotgun pellets. |
| 295–321 | `W_FireShotgun` | both | F | — | changed (90% similar) | Fires the shotgun or super shotgun. |
| 331–331 | `s_explode1` | both | E (QUAKE) / X (QW) | — | identical | Explosion sprite animation frame. |
| 332–332 | `s_explode2` | both | E | — | identical | Explosion sprite animation frame. |
| 333–333 | `s_explode3` | both | E | — | identical | Explosion sprite animation frame. |
| 334–334 | `s_explode4` | both | E | — | identical | Explosion sprite animation frame. |
| 335–335 | `s_explode5` | both | E | — | identical | Explosion sprite animation frame. |
| 336–336 | `s_explode6` | both | E | — | identical | Explosion sprite animation frame. |
| 340–348 | `BecomeExplosion` | QUAKE | E (QUAKE only) | — | changed (89% similar) | NetQuake explosion sprite. |
| 352–356 | `Missile_Remove` | both | E | — | changed (80% similar) | Removes a missile. |
| 358–411 | `T_MissileTouch` | both | E | — | changed (86% similar) | Rocket impact: damage and explosion. |
| 421–441 | `LightningHit` | both | F | — | identical | Lightning hit effect and damage. |
| 449–478 | `LightningDamage` | both | F | — | identical | Traces and applies lightning damage. |
| 481–578 | `W_FireLightning` | both | F | — | changed (96% similar) | Fires the lightning gun (discharge in water). |
| 583–610 | `GrenadeExplode` | both | E | — | changed (96% similar) | Grenade explosion. |
| 612–628 | `GrenadeTouch` | both | E | — | changed (79% similar) | Grenade bounce or impact. |
| 642–660 | `launch_spike` | both | F | — | changed (33% similar) | Spawns a nail. |
| 662–744 | `W_FireSpikes` | both | F | contains CTF lines | changed (80% similar) | Fires the nailgun or super nailgun. |
| 746–793 | `spike_touch` | both | E | — | changed (36% similar) | Nail impact. |
| 795–842 | `superspike_touch` | both | E | — | changed (36% similar) | Super nail impact. |
| 852–917 | `W_SetCurrentAmmo` | both | F | contains CTF lines | changed (85% similar) | Sets current ammo and weapon model. |
| 919–940 | `W_BestWeapon` | both | F | — | identical | Best available weapon. |
| 961–1215 | `W_Attack` | both | F | contains CTF lines | changed (79% similar) | Fires the current weapon and starts its animation; firing rockets and grenades attaches bot alert thinks. |
| 1218–1230 | `SetWeapon` | both | F | CTF | identical | Changes to a requested weapon if held and loaded. |
| 1239–1322 | `W_ChangeWeapon` | both | F | contains CTF lines | identical | Weapon impulse handling. |
| 1331–1408 | `CycleWeaponCommand` | both | F | — | identical | Next-weapon impulse. |
| 1417–1490 | `CycleWeaponReverseCommand` | both | F | — | identical | Previous-weapon impulse. |
| 1500–1532 | `SuperDamageSound` | both | F | CTF | identical | Quad sound. |
| 1541–1553 | `RegenerationSound` | both | F | CTF | identical | Regeneration rune sound. |
| 1562–1574 | `HasteSound` | both | F | CTF | identical | Haste rune sound. |

#### `world.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 12–12 | `main` | both | H | — | identical | Engine stub (empty). |
| 32–226 | `worldspawn` | both | L | contains CTF lines | changed (85% similar) | Map load: precaches, lightstyles, schedules InitFrogbots on the dropper entity. |
| 234–290 | `StartFrame` | both | F | — | changed (33% similar) | Engine entry each server frame: frame time, physics constants, parameter checks, bot loading, FrameAI. |
| 301–314 | `FindClientBodyQue` | QUAKE | C (QUAKE only) | — | changed (90% similar) | NetQuake: links a body-queue entry to a client slot for coloured corpses. |
| 316–336 | `AssignClientBodyQue` | QUAKE | C (QUAKE only) | — | identical | NetQuake: assigns scoreboard positions and body-queue entries. |
| 338–344 | `InitBodyQue` | QUAKE | C (QUAKE only) | — | identical | Creates the body queue. |
| 348–409 | `CopyToBodyQue` | QUAKE | F (QUAKE only) | — | changed (73% similar) | Copies a dead client's body into the body queue. |
| 414–421 | `InitBodyQue` | QUAKEWORLD | C (QW only) | — | identical | Creates the body queue. |
| 425–439 | `CopyToBodyQue` | QUAKEWORLD | F (QW only) | — | changed (73% similar) | Copies a dead client's body into the body queue. |

#### `version.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 1–4 | `sprint_version` | both | H | — | identical | Prints the version string 0.12c. |

#### `client.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 56–56 | `info_intermission` | both | L | — | identical | Spawn function for intermission camera points (empty). |
| 58–82 | `SetChangeParms` | both | H | — | changed (51% similar) | Saves a client's settings and bot info into parms before a level change. |
| 84–107 | `SetNewParms` | both | H | — | changed (74% similar) | Default parms for a new client. |
| 115–143 | `ResetItems` | both | F | contains CTF lines | changed (51% similar) | On death, disconnect or observe: clears enemy references, powerups, runes, hook and flag. |
| 145–210 | `NewItems` | both | F | contains CTF lines | changed (98% similar) | Gives a spawning client its starting health, armour, weapons and ammo by deathmatch mode; updates bot damage and weapons. |
| 219–232 | `FindIntermission` | both | H | — | identical | Finds the intermission camera point. |
| 235–238 | `GotoNextMap` | QUAKE | C (QUAKE only) | — | identical | Changes to the next map (QuakeWorld version reads a map list from localinfo). |
| 242–253 | `GotoNextMap` | QUAKEWORLD | C (QW only) | — | identical | Changes to the next map (QuakeWorld version reads a map list from localinfo). |
| 263–272 | `IntermissionThink` | both | H | — | changed (80% similar) | During intermission, waits for a button then changes map. |
| 274–333 | `execute_changelevel` | both | H | — | changed (47% similar) | Starts the intermission: removes postphysics, moves clients to the intermission view. |
| 338–352 | `check_trigger` | both | E | — | changed (78% similar) | Removes trigger_changelevel entities in deathmatch and unlinks them from the teleport list. |
| 354–362 | `trigger_changelevel` | both | L | — | changed (86% similar) | Spawn function for trigger_changelevel; queued for waypoint saving. |
| 376–382 | `respawn` | both | F | — | identical | Copies the dead body to the body queue and calls PutClientInServer. |
| 392–405 | `ClientKill` | both | F | — | changed (73% similar) | Suicide command: frag penalty, ResetItems and respawn. |
| 413–428 | `ForceGib` | both | C | — | identical | Gibs a client immediately (team change, match start). |
| 436–446 | `ChangeTeam` | both | H | — | changed (95% similar) | Team change by pants colour: gibs the player and announces it. |
| 454–473 | `PrepareToObserve` | both | H (QUAKE) / X (QW) | — | changed (58% similar) | Removes a client from game lists and items before becoming a camera or observer. |
| 481–488 | `PrepareToClient` | both | H | — | changed (93% similar) | Returns an observer to the game lists and respawns it. |
| 497–553 | `SelectSpawnPoint` | both | F | — | changed (91% similar) | Chooses a deathmatch spawn spot away from other players. |
| 562–670 | `PutClientInServer` | both | F | — | changed (11% similar) | Spawns a client or bot: position, stats, model; a bot gets MOVETYPE_STEP and thud_touch. |
| 685–688 | `info_player_start` | both | L | — | changed (75% similar) | Spawn function: removes the entity (deathmatch only). |
| 694–697 | `info_player_start2` | both | L | — | changed (75% similar) | Spawn function: removes the entity. |
| 702–702 | `testplayerstart` | both | L | — | changed (0% similar) | Spawn function: removes the entity. |
| 707–744 | `info_player_deathmatch` | both | L | contains CTF lines | changed (86% similar) | Spawn function: makes deathmatch spawn points touchable markers for the waypoint graph. |
| 749–749 | `info_player_coop` | both | L | — | changed (0% similar) | Spawn function: removes the entity. |
| 763–773 | `NextLevel` | both | F | — | identical | Ends the game when a limit is reached and schedules execute_changelevel. |
| 777–806 | `PlayerDeathThink` | both | F | — | changed (64% similar) | While dead, slows the body and respawns on button press (bots respawn automatically). |
| 815–1062 | `PlayerPreThink_apply` | both | F | contains CTF lines | changed (86% similar) | Pre-physics player logic shared by humans and bots: water, jumping, lava/slime damage, powerup timers. |
| 1064–1096 | `PlayerPreThink` | both | H | — | changed (60% similar) | Engine entry before physics for real clients: intermission, observer, death or PlayerPreThink_apply. |
| 1105–1413 | `PlayerPostThink_apply` | both | F | — | changed (42% similar) | Post-physics player logic shared by humans and bots: weapon fire, impulses, falling damage, powerup expiry, angle fixes. |
| 1415–1448 | `PlayerPostThink` | both | H | — | changed (84% similar) | Engine entry after physics for real clients: impulses, team change, PlayerPostThink_apply. |
| 1457–1499 | `LoadPlayer_apply` | both | H | — | changed (78% similar) | Staged per-frame setup of a connecting human client: aliases, scoreboard, version and rules messages. |
| 1501–1511 | `LoadPlayer` | both | C | — | identical | Spawns the helper entity that runs LoadPlayer_apply for a connecting client. |
| 1513–1523 | `goal_client` | both | F | — | identical | Desire to chase an enemy client (deathmatch modes other than 6), from damage and firepower. |
| 1525–1533 | `goal_client6` | both | F | — | identical | Desire to chase an enemy client in deathmatch 6. |
| 1535–1562 | `ClientConnect_apply` | both | C | contains KasCam lines | changed (91% similar) | Shared connect logic for humans and bots: announce, add to client list, body queue. |
| 1564–1643 | `ClientConnect` | both | C | — | changed (73% similar) | Engine entry on human connect: frees a slot by removing a bot if full, then ClientConnect_apply and LoadPlayer. |
| 1652–1693 | `ClientDisconnect` | both | C | contains KasCam lines | changed (89% similar) | Engine entry on disconnect (also used for bots): removes from lists, drops items, frees slot. |
| 1702–1949 | `ClientObituary` | both | F | — | changed (99% similar) | Prints death messages and adjusts frags. |

#### `player.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 91–121 | `player_run_` | both | F | — | identical | Shared player run/stand animation step. |
| 123–129 | `player_run` | both | F | — | identical | Player run/stand animation think. |
| 134–139 | `muzzleflash` | QUAKEWORLD | F (QW only) | — | changed (83% similar) | QuakeWorld muzzle-flash effect. |
| 144–155 | `player_shot1` | both | F | — | identical | Player animation frame (shotgun attack 1). |
| 156–156 | `player_shot2` | both | E | — | identical | Player animation frame (shotgun attack 2). |
| 157–157 | `player_shot3` | both | E | — | identical | Player animation frame (shotgun attack 3). |
| 158–158 | `player_shot4` | both | E | — | identical | Player animation frame (shotgun attack 4). |
| 159–159 | `player_shot5` | both | E | — | identical | Player animation frame (shotgun attack 5). |
| 160–160 | `player_shot6` | both | E | — | identical | Player animation frame (shotgun attack 6). |
| 162–162 | `player_axe1` | both | F | — | identical | Player animation frame (axe attack 1). |
| 163–163 | `player_axe2` | both | E | — | identical | Player animation frame (axe attack 2). |
| 164–164 | `player_axe3` | both | E | — | identical | Player animation frame (axe attack 3). |
| 165–165 | `player_axe4` | both | E | — | identical | Player animation frame (axe attack 4). |
| 167–167 | `player_axeb1` | both | F | — | identical | Player animation frame (axe attack 1). |
| 168–168 | `player_axeb2` | both | E | — | identical | Player animation frame (axe attack 2). |
| 169–169 | `player_axeb3` | both | E | — | identical | Player animation frame (axe attack 3). |
| 170–170 | `player_axeb4` | both | E | — | identical | Player animation frame (axe attack 4). |
| 172–172 | `player_axec1` | both | F | — | identical | Player animation frame (axe attack 1). |
| 173–173 | `player_axec2` | both | E | — | identical | Player animation frame (axe attack 2). |
| 174–174 | `player_axec3` | both | E | — | identical | Player animation frame (axe attack 3). |
| 175–175 | `player_axec4` | both | E | — | identical | Player animation frame (axe attack 4). |
| 177–177 | `player_axed1` | both | F | — | identical | Player animation frame (axe attack 1). |
| 178–178 | `player_axed2` | both | E | — | identical | Player animation frame (axe attack 2). |
| 179–179 | `player_axed3` | both | E | — | identical | Player animation frame (axe attack 3). |
| 180–180 | `player_axed4` | both | E | — | identical | Player animation frame (axe attack 4). |
| 183–183 | `player_chain1` | both | F | CTF | identical | Player animation frame (grappling hook 1). |
| 184–184 | `player_chain2` | both | E | CTF | identical | Player animation frame (grappling hook 2). |
| 186–209 | `player_chain3` | both | E | CTF | identical | Player animation frame (grappling hook 3). |
| 214–238 | `player_nail1` | both | F | — | changed (90% similar) | Player animation frame (nailgun attack 1). |
| 240–264 | `player_nail2` | both | E | — | changed (90% similar) | Player animation frame (nailgun attack 2). |
| 268–291 | `player_light1` | both | F | — | changed (94% similar) | Player animation frame (lightning attack 1). |
| 293–316 | `player_light2` | both | E | — | changed (94% similar) | Player animation frame (lightning attack 2). |
| 321–332 | `player_rocket1` | both | F | — | identical | Player animation frame (rocket attack 1). |
| 333–333 | `player_rocket2` | both | E | — | identical | Player animation frame (rocket attack 2). |
| 334–334 | `player_rocket3` | both | E | — | identical | Player animation frame (rocket attack 3). |
| 335–335 | `player_rocket4` | both | E | — | identical | Player animation frame (rocket attack 4). |
| 336–336 | `player_rocket5` | both | E | — | identical | Player animation frame (rocket attack 5). |
| 337–337 | `player_rocket6` | both | E | — | identical | Player animation frame (rocket attack 6). |
| 340–340 | `player_pain2` | both | E | — | identical | Player animation frame (pain 2). |
| 341–341 | `player_pain3` | both | E | — | identical | Player animation frame (pain 3). |
| 342–342 | `player_pain4` | both | E | — | identical | Player animation frame (pain 4). |
| 343–343 | `player_pain5` | both | E | — | identical | Player animation frame (pain 5). |
| 344–344 | `player_pain6` | both | E | — | identical | Player animation frame (pain 6). |
| 346–346 | `player_axpain2` | both | E | — | identical | Player animation frame (pain (axe) 2). |
| 347–347 | `player_axpain3` | both | E | — | identical | Player animation frame (pain (axe) 3). |
| 348–348 | `player_axpain4` | both | E | — | identical | Player animation frame (pain (axe) 4). |
| 349–349 | `player_axpain5` | both | E | — | identical | Player animation frame (pain (axe) 5). |
| 350–350 | `player_axpain6` | both | E | — | identical | Player animation frame (pain (axe) 6). |
| 352–438 | `PlayerPain` | both | F | — | identical | Player pain handling: animation and sound. |
| 447–465 | `DeathBubblesSpawn` | both | E | — | changed (95% similar) | Spawns one death bubble. |
| 467–475 | `DeathBubbles` | both | F | — | identical | Starts death bubbles when dying underwater. |
| 478–504 | `DeathSound` | both | F | — | identical | Plays a death sound. |
| 507–512 | `PlayerDead` | both | E | — | identical | End of death animation: body stays. |
| 514–526 | `VelocityForDamage` | both | F | — | changed (92% similar) | Velocity for gibs from damage. |
| 528–544 | `ThrowGib` | both | F | — | changed (88% similar) | Throws a gib. |
| 546–590 | `GibPlayer` | both | F | — | changed (63% similar) | Gibs a player. |
| 592–643 | `PlayerDie` | both | F | — | changed (83% similar) | Player death: drops backpack and rune, starts death animation. |
| 645–650 | `set_suicide_frame` | both | F | — | identical | Sets the death frame for suicide or disconnect. |
| 653–653 | `player_diea1` | both | F | — | identical | Player animation frame (death 1). |
| 654–654 | `player_diea2` | both | E | — | identical | Player animation frame (death 2). |
| 655–655 | `player_diea3` | both | E | — | identical | Player animation frame (death 3). |
| 656–656 | `player_diea4` | both | E | — | identical | Player animation frame (death 4). |
| 657–657 | `player_diea5` | both | E | — | identical | Player animation frame (death 5). |
| 658–658 | `player_diea6` | both | E | — | identical | Player animation frame (death 6). |
| 659–659 | `player_diea7` | both | E | — | identical | Player animation frame (death 7). |
| 660–660 | `player_diea8` | both | E | — | identical | Player animation frame (death 8). |
| 661–661 | `player_diea9` | both | E | — | identical | Player animation frame (death 9). |
| 662–662 | `player_diea10` | both | E | — | identical | Player animation frame (death 10). |
| 663–663 | `player_diea11` | both | E | — | identical | Player animation frame (death 11). |
| 665–665 | `player_dieb1` | both | F | — | identical | Player animation frame (death 1). |
| 666–666 | `player_dieb2` | both | E | — | identical | Player animation frame (death 2). |
| 667–667 | `player_dieb3` | both | E | — | identical | Player animation frame (death 3). |
| 668–668 | `player_dieb4` | both | E | — | identical | Player animation frame (death 4). |
| 669–669 | `player_dieb5` | both | E | — | identical | Player animation frame (death 5). |
| 670–670 | `player_dieb6` | both | E | — | identical | Player animation frame (death 6). |
| 671–671 | `player_dieb7` | both | E | — | identical | Player animation frame (death 7). |
| 672–672 | `player_dieb8` | both | E | — | identical | Player animation frame (death 8). |
| 673–673 | `player_dieb9` | both | E | — | identical | Player animation frame (death 9). |
| 675–675 | `player_diec1` | both | F | — | identical | Player animation frame (death 1). |
| 676–676 | `player_diec2` | both | E | — | identical | Player animation frame (death 2). |
| 677–677 | `player_diec3` | both | E | — | identical | Player animation frame (death 3). |
| 678–678 | `player_diec4` | both | E | — | identical | Player animation frame (death 4). |
| 679–679 | `player_diec5` | both | E | — | identical | Player animation frame (death 5). |
| 680–680 | `player_diec6` | both | E | — | identical | Player animation frame (death 6). |
| 681–681 | `player_diec7` | both | E | — | identical | Player animation frame (death 7). |
| 682–682 | `player_diec8` | both | E | — | identical | Player animation frame (death 8). |
| 683–683 | `player_diec9` | both | E | — | identical | Player animation frame (death 9). |
| 684–684 | `player_diec10` | both | E | — | identical | Player animation frame (death 10). |
| 685–685 | `player_diec11` | both | E | — | identical | Player animation frame (death 11). |
| 686–686 | `player_diec12` | both | E | — | identical | Player animation frame (death 12). |
| 687–687 | `player_diec13` | both | E | — | identical | Player animation frame (death 13). |
| 688–688 | `player_diec14` | both | E | — | identical | Player animation frame (death 14). |
| 689–689 | `player_diec15` | both | E | — | identical | Player animation frame (death 15). |
| 691–691 | `player_died1` | both | F | — | identical | Player animation frame (death 1). |
| 692–692 | `player_died2` | both | E | — | identical | Player animation frame (death 2). |
| 693–693 | `player_died3` | both | E | — | identical | Player animation frame (death 3). |
| 694–694 | `player_died4` | both | E | — | identical | Player animation frame (death 4). |
| 695–695 | `player_died5` | both | E | — | identical | Player animation frame (death 5). |
| 696–696 | `player_died6` | both | E | — | identical | Player animation frame (death 6). |
| 697–697 | `player_died7` | both | E | — | identical | Player animation frame (death 7). |
| 698–698 | `player_died8` | both | E | — | identical | Player animation frame (death 8). |
| 699–699 | `player_died9` | both | E | — | identical | Player animation frame (death 9). |
| 701–701 | `player_diee1` | both | F | — | identical | Player animation frame (death 1). |
| 702–702 | `player_diee2` | both | E | — | identical | Player animation frame (death 2). |
| 703–703 | `player_diee3` | both | E | — | identical | Player animation frame (death 3). |
| 704–704 | `player_diee4` | both | E | — | identical | Player animation frame (death 4). |
| 705–705 | `player_diee5` | both | E | — | identical | Player animation frame (death 5). |
| 706–706 | `player_diee6` | both | E | — | identical | Player animation frame (death 6). |
| 707–707 | `player_diee7` | both | E | — | identical | Player animation frame (death 7). |
| 708–708 | `player_diee8` | both | E | — | identical | Player animation frame (death 8). |
| 709–709 | `player_diee9` | both | E | — | identical | Player animation frame (death 9). |
| 711–711 | `player_die_ax1` | both | F | — | identical | Player animation frame (death (axe) 1). |
| 712–712 | `player_die_ax2` | both | E | — | identical | Player animation frame (death (axe) 2). |
| 713–713 | `player_die_ax3` | both | E | — | identical | Player animation frame (death (axe) 3). |
| 714–714 | `player_die_ax4` | both | E | — | identical | Player animation frame (death (axe) 4). |
| 715–715 | `player_die_ax5` | both | E | — | identical | Player animation frame (death (axe) 5). |
| 716–716 | `player_die_ax6` | both | E | — | identical | Player animation frame (death (axe) 6). |
| 717–717 | `player_die_ax7` | both | E | — | identical | Player animation frame (death (axe) 7). |
| 718–718 | `player_die_ax8` | both | E | — | identical | Player animation frame (death (axe) 8). |
| 719–719 | `player_die_ax9` | both | E | — | identical | Player animation frame (death (axe) 9). |

#### `doors.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 33–45 | `door_blocked` | both | E | — | changed (70% similar) | Door blocked by an entity: damages it and reverses. |
| 48–57 | `door_hit_top` | both | E | — | identical | Door fully open: waits then closes. |
| 59–64 | `door_hit_bottom` | both | E | — | identical | Door fully closed. |
| 66–79 | `door_go_down` | both | F | — | identical | Starts closing the door. |
| 81–99 | `door_go_up` | both | F | — | identical | Starts opening the door and fires targets. |
| 101–108 | `door_target` | both | E | — | identical | Thinks to fire a door's targets. |
| 110–118 | `check_door_open` | both | E | — | changed (78% similar) | If a door is opened by another entity's trigger, fixes it open and clears its targetname (provisional reading). |
| 127–152 | `door_use` | both | F | — | identical | Opens linked doors when used. |
| 154–171 | `door_trigger_touch` | both | E | — | changed (79% similar) | Touch on a door's trigger field: opens it. |
| 174–180 | `door_killed` | both | F | — | identical | Shot door: opens it. |
| 191–203 | `spawn_field` | both | L | — | removed | Spawns the trigger field around linked doors. |
| 206–221 | `EntitiesTouching` | both | L | — | identical | Tests whether two door entities' boxes touch. |
| 231–297 | `LinkDoors` | both | L | — | changed (83% similar) | Links touching doors into a group and spawns their trigger field. |
| 323–451 | `func_door` | both | L | — | changed (92% similar) | Spawn function for func_door. |
| 476–502 | `fd_secret_use` | both | F | — | changed (95% similar) | Secret door use: starts its move sequence. |
| 505–511 | `fd_secret_move1` | both | E | — | changed (86% similar) | Secret door move stage 1. |
| 514–520 | `fd_secret_move2` | both | E | — | identical | Secret door move stage 2. |
| 523–529 | `fd_secret_move3` | both | E | — | identical | Secret door move stage 3. |
| 532–538 | `fd_secret_move4` | both | E | — | identical | Secret door move stage 4. |
| 541–547 | `fd_secret_move5` | both | E | — | identical | Secret door move stage 5. |
| 549–555 | `fd_secret_move6` | both | E | — | identical | Secret door move stage 6. |
| 557–567 | `fd_secret_done` | both | E | — | identical | Secret door returned. |
| 569–581 | `secret_blocked` | both | E | — | changed (70% similar) | Secret door blocked: damages the blocker. |
| 589–599 | `secret_touch` | both | E | — | changed (69% similar) | Touch on a secret door: prints its message. |
| 601–608 | `secret_target` | both | E | — | identical | Fires a secret door's targets. |
| 610–615 | `check_secret_open` | both | E | — | identical | If a secret door is opened by a trigger, fixes it open (provisional reading). |
| 635–727 | `func_door_secret` | both | L | — | changed (94% similar) | Spawn function for func_door_secret. |

#### `buttons.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 6–14 | `button_wait` | both | E | — | identical | Button reached pressed position: fires targets and schedules return. |
| 16–19 | `button_done` | both | E | — | identical | Button returned to rest. |
| 21–29 | `button_return` | both | E | — | identical | Moves the button back to rest. |
| 32–34 | `button_blocked` | both | E | — | identical | Blocked handler for buttons (does nothing). |
| 37–52 | `button_fire` | both | F | — | identical | Starts pressing the button and plays its sound. |
| 54–64 | `button_touch` | both | E | — | changed (71% similar) | Touch: a client presses the button. |
| 66–72 | `button_killed` | both | F | — | identical | Shot button: presses it. |
| 90–163 | `func_button` | both | L | — | changed (93% similar) | Spawn function for func_button. |

#### `triggers.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 6–14 | `multi_wait` | both | E | — | identical | Re-arms a trigger_multiple. |
| 20–41 | `multi_trigger` | both | F | — | identical | Fires a trigger_multiple. |
| 43–47 | `multi_killed` | both | F | — | identical | Shot trigger: fires it. |
| 49–53 | `multi_use` | both | F | — | identical | Used trigger: fires it. |
| 55–70 | `multi_touch` | both | E | — | changed (78% similar) | Touch on trigger_multiple. |
| 85–129 | `trigger_multiple_create` | both | L | — | identical | Shared trigger_multiple setup. |
| 131–137 | `trigger_multiple` | both | L | — | identical | Spawn function for trigger_multiple. |
| 152–158 | `trigger_once` | both | L | — | identical | Spawn function for trigger_once. |
| 165–168 | `trigger_relay` | both | L | — | identical | Spawn function for trigger_relay. |
| 181–187 | `trigger_secret` | both | L | — | identical | Spawn function for trigger_secret. |
| 199–205 | `trigger_counter` | both | L | — | identical | Spawn function for trigger_counter. |
| 218–237 | `play_teleport` | both | E | — | changed (95% similar) | Plays a teleport sound. |
| 239–263 | `spawn_tfog` | both | F | — | identical | Spawns teleport fog. |
| 266–301 | `tdeath_touch` | both | E | — | changed (84% similar) | Telefrag touch. |
| 304–320 | `spawn_tdeath` | both | F | — | changed (97% similar) | Spawns the telefrag trigger. |
| 322–391 | `teleport_touch` | both | E | — | changed (54% similar) | Teleporter touch: moves client (bots included) and keeps speed. |
| 396–415 | `GetSource` | both | E | — | changed (57% similar) | Teleport destination setup: keeps a destination that some teleporter targets, otherwise removes it. |
| 417–424 | `info_teleport_destination` | both | L | — | changed (83% similar) | Spawn function for teleport destinations. |
| 431–434 | `GetDest` | both | E | — | changed (62% similar) | Stores a teleporter's destination entity in .enemy. |
| 436–466 | `trigger_teleport` | both | L | — | changed (78% similar) | Spawn function for teleporters; adds them to the waypoint and teleport lists. |
| 480–486 | `trigger_setskill` | both | L | — | changed (80% similar) | Spawn function: removed in this build. |
| 500–506 | `trigger_onlyregistered` | both | L | — | identical | Spawn function for registered-only triggers. |
| 510–526 | `hurt_touch` | both | E | — | removed | Trigger_hurt touch. |
| 533–543 | `trigger_hurt` | both | L | — | changed (62% similar) | Spawn function for trigger_hurt. |
| 549–566 | `trigger_push_touch` | both | E | — | changed (59% similar) | Push trigger touch. |
| 572–587 | `trigger_push` | both | L | — | changed (93% similar) | Spawn function for trigger_push. |
| 591–591 | `trigger_monsterjump` | both | L | — | changed (0% similar) | Spawn function: removed. |

#### `plats.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 7–36 | `plat_spawn_inside_trigger` | both | L | — | identical | Spawns a platform's trigger field. |
| 38–45 | `plat_hit_top` | both | E | — | identical | Platform reached top. |
| 47–52 | `plat_hit_bottom` | both | E | — | identical | Platform reached bottom. |
| 54–61 | `plat_go_down` | both | E | — | identical | Starts lowering a platform. |
| 63–70 | `plat_go_up` | both | E | — | identical | Starts raising a platform. |
| 72–85 | `plat_center_touch` | both | E | — | changed (69% similar) | Touch on a platform trigger: raises it. |
| 88–101 | `plat_crush` | both | E | — | identical | Platform blocked: damages the blocker. |
| 117–181 | `func_plat` | both | L | — | changed (91% similar) | Spawn function for func_plat. |
| 188–200 | `train_blocked` | both | E | — | changed (70% similar) | Train blocked: damages the blocker. |
| 202–214 | `train_wait` | both | E | — | identical | Train at a path corner: waits. |
| 216–225 | `train_next` | both | E | — | identical | Moves a train to its next path corner. |
| 227–237 | `train_touch` | both | E | — | changed (62% similar) | Touch on a train (no effect in this build). |
| 239–281 | `func_train_find` | both | L | — | changed (75% similar) | Delayed train setup: finds first path corner. |
| 294–327 | `func_train` | both | L | — | changed (94% similar) | Spawn function for func_train. |

#### `misc.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 4–7 | `info_null` | both | L | — | changed (75% similar) | Spawn function: removes the entity. |
| 19–28 | `light` | both | L | — | changed (70% similar) | Spawn function for a light entity. |
| 37–43 | `light_fluoro` | both | L | — | changed (71% similar) | Spawn function for a light entity. |
| 51–57 | `light_fluorospark` | both | L | — | changed (71% similar) | Spawn function for a light entity. |
| 64–69 | `light_globe` | both | L | — | identical | Spawn function for a light entity. |
| 71–79 | `FireAmbient` | both | L | — | identical | Plays a torch ambient sound. |
| 86–89 | `light_torch_small_walltorch` | both | L | — | identical | Spawn function for a light entity. |
| 94–98 | `light_flame_large_yellow` | both | L | — | identical | Spawn function for a light entity. |
| 103–106 | `light_flame_small_yellow` | both | L | — | identical | Spawn function for a light entity. |
| 111–114 | `light_flame_small_white` | both | L | — | identical | Spawn function for a light entity. |
| 123–123 | `misc_fireball` | both | L | — | changed (0% similar) | Spawn function for lava fireball launcher. |
| 131–131 | `misc_explobox` | both | L | — | changed (0% similar) | Spawn function for exploding box. |
| 137–137 | `misc_explobox2` | both | L | — | changed (0% similar) | Spawn function for small exploding box. |
| 144–188 | `Laser_Touch` | both | E | — | changed (95% similar) | Touch of a trap laser. |
| 190–213 | `LaunchLaser` | both | F | — | identical | Fires a trap laser. |
| 215–232 | `spikeshooter_use` | both | F | — | changed (81% similar) | Fires a spike shooter. |
| 234–239 | `shooter_think` | both | E | — | identical | Repeating trap shooter think. |
| 246–259 | `trap_spikeshooter_create` | both | L | — | identical | Shared spawn setup for spike shooters. |
| 261–264 | `trap_spikeshooter` | both | L | — | identical | Spawn function for spike shooters. |
| 271–279 | `trap_shooter` | both | L | — | identical | Spawn function for repeating shooters. |
| 293–296 | `air_bubbles` | both | L | — | changed (75% similar) | Spawn function for air bubbles (removed in deathmatch). |
| 298–333 | `bubble_bob` | both | E | — | changed (97% similar) | Bubble movement think. |
| 346–357 | `func_wall` | both | L | — | changed (92% similar) | Spawn function for func_wall. |
| 362–370 | `func_illusionary` | both | L | — | identical | Spawn function for func_illusionary. |
| 375–378 | `func_episodegate` | both | L | — | changed (75% similar) | Spawn function for episode gates. |
| 383–389 | `func_bossgate` | both | L | — | identical | Spawn function for boss gates. |
| 395–399 | `ambient_suck_wind` | both | L | — | identical | Spawn function for an ambient sound. |
| 403–407 | `ambient_drone` | both | L | — | identical | Spawn function for an ambient sound. |
| 411–415 | `ambient_flouro_buzz` | both | L | — | identical | Spawn function for an ambient sound. |
| 418–422 | `ambient_drip` | both | L | — | identical | Spawn function for an ambient sound. |
| 425–429 | `ambient_comp_hum` | both | L | — | identical | Spawn function for an ambient sound. |
| 432–436 | `ambient_thunder` | both | L | — | identical | Spawn function for an ambient sound. |
| 439–443 | `ambient_light_buzz` | both | L | — | identical | Spawn function for an ambient sound. |
| 446–450 | `ambient_swamp1` | both | L | — | identical | Spawn function for an ambient sound. |
| 453–457 | `ambient_swamp2` | both | L | — | identical | Spawn function for an ambient sound. |

#### `hook.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 6–13 | `LinkPos` | QUAKE | X (QUAKE only) | hook | changed (88% similar) | Hook (NetQuake): positions a chain link between player and hook. |
| 19–33 | `HookVanish` | QUAKE | X (QUAKE only) | hook | changed (93% similar) | Hook (NetQuake): removes the hook and chain. |
| 35–43 | `UnHookPlayer` | QUAKE | X (QUAKE only) | hook | identical | Hook: releases a player from the grapple. |
| 49–127 | `HookPull` | QUAKE | X (QUAKE only) | hook | changed (97% similar) | Hook (NetQuake): pulls the player toward the anchored hook. |
| 133–184 | `T_ChainTouch` | QUAKE | X (QUAKE only) | hook | changed (96% similar) | Hook (NetQuake): touch when the hook hits something. |
| 190–258 | `W_FireChain` | QUAKE | X (QUAKE only) | hook | changed (99% similar) | Hook: fires the grappling hook. |
| 282–298 | `Reset_Grapple` | QUAKEWORLD | H (QW only) | hook | identical | Hook (QuakeWorld): removes the grapple and resets the owner. |
| 300–304 | `UnHookPlayer` | QUAKEWORLD | X (QW only) | hook | identical | Hook: releases a player from the grapple. |
| 312–367 | `Grapple_Track` | QUAKEWORLD | X (QW only) | hook | identical | Hook (QuakeWorld): keeps the hook attached to a moving target. |
| 372–389 | `MakeLink` | QUAKEWORLD | X (QW only) | hook | identical | Hook (QuakeWorld): spawns a chain link. |
| 397–413 | `Remove_Chain` | QUAKEWORLD | X (QW only) | hook | identical | Hook (QuakeWorld): removes chain links. |
| 420–439 | `Update_Chain` | QUAKEWORLD | X (QW only) | hook | identical | Hook (QuakeWorld): repositions chain links. |
| 444–453 | `Build_Chain` | QUAKEWORLD | X (QW only) | hook | identical | Hook (QuakeWorld): creates the chain. |
| 460–486 | `Check_Overhead` | QUAKEWORLD | X (QW only) | hook | identical | Hook (QuakeWorld): checks for a ceiling above the player. |
| 492–573 | `Anchor_Grapple` | QUAKEWORLD | X (QW only) | hook | changed (96% similar) | Hook (QuakeWorld): anchors the hook on impact. |
| 579–619 | `W_FireChain` | QUAKEWORLD | X (QW only) | hook | changed (99% similar) | Hook: fires the grappling hook. |
| 624–665 | `Service_Grapple` | QUAKEWORLD | H (QW only) | hook | changed (97% similar) | Hook (QuakeWorld): per-frame pull toward the grapple. |

#### `server.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 1–1 | `monster_zombie` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 2–2 | `monster_ogre` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 3–3 | `monster_demon1` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 4–4 | `monster_shambler` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 5–5 | `monster_knight` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 6–6 | `monster_army` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 7–7 | `monster_wizard` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 8–8 | `monster_dog` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 9–9 | `monster_boss` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 10–10 | `monster_tarbaby` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 11–11 | `monster_hell_knight` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 12–12 | `monster_fish` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 13–13 | `monster_shalrath` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 14–14 | `monster_enforcer` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 15–15 | `monster_oldone` | both | L | — | changed (0% similar) | Spawn function stub: removes the monster (monsters are not compiled). |
| 16–16 | `event_lightning` | both | L | — | changed (0% similar) | Spawn function: removed (boss event). |
| 17–17 | `path_corner` | both | L | — | identical | Spawn function for path corners (trains). |

#### `mathutil.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 10–18 | `FixedAngle` | QUAKE | F (QUAKE only) | — | identical | NetQuake fix for the fixangle rounding bug (360/256 steps). |
| 27–40 | `FixedAngle2` | QUAKE | C (QUAKE only) | — | identical | NetQuake fix for the fixangle rounding bug, alternate rounding. |

#### `lists.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 15–26 | `AddToList` | both | F | — | identical | Inserts self at the head of a doubly linked entity list. |
| 28–37 | `RemoveFromList` | both | E | — | identical | Removes self from a doubly linked entity list. |
| 39–44 | `Add_takedamage` | both | L | — | identical | Adds a damageable non-client entity to the takedamage list. |
| 46–62 | `UpdateRadiusDamage` | both | C | — | identical | Keeps clients linked ahead of other damageable entities for T_RadiusDamage. |
| 64–83 | `Add_client` | both | C | — | changed (71% similar) | Adds self to the client list, gives it a team, and updates radius-damage linking. |
| 85–121 | `RemoveFromAllLists` | both | C | — | changed (68% similar) | Removes a client from client and takedamage lists and detaches cameras watching it. |
| 129–138 | `EntityAt` | both | C | — | changed (74% similar) | Returns the entity a given number of slots after a start entity. |
| 146–173 | `InitFrogbots` | both | L | — | removed | Map-load think: reserves bot entities, loads waypoints (LoadMarkers) and runes. |
| 181–193 | `UpdateFrags` | both | F | — | changed (91% similar) | Checks fraglimit and updates a bot's scoreboard frags. |
| 201–223 | `ClearName` | both | C | — | identical | Clears a removed bot's scoreboard name. |
| 231–324 | `SetColorName` | both | C | — | identical | Writes a bot's name, colours and (QW) ping/skin to clients' scoreboards. |
| 332–370 | `SetScoreboard` | both | H | — | changed (97% similar) | Sends all bots' scoreboard entries to a newly connected client. |
| 373–411 | `SetPlayerInfo` | QUAKEWORLD | F (QW only) | — | identical | QuakeWorld/Qizmo: broadcasts svc_playerinfo for a bot to emulate client prediction messages. |

#### `botutil.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 8–74 | `BestArrowForDirection` | both | F | — | changed (96% similar) | Chooses the one of eight movement arrows whose direction best matches dir_move. |
| 82–94 | `NonTeleport` | both | F | — | removed | Tests via zone markers that the route to visible_object does not pass through a teleporter. |
| 102–126 | `Visible_360` | both | F | — | changed (59% similar) | Visibility test ignoring facing (lookcheat or traceline), with invisibility handling. |
| 135–168 | `Visible_infront` | both | F | — | changed (56% similar) | Visibility test within a 120-degree field of view. |
| 176–215 | `FallSpot` | both | F | — | removed | Uses droptofloor on a helper entity to find whether a test point would fall, and how far. |
| 223–276 | `TestTopBlock` | both | F | — | identical | Traces the top corners of the bot's box along a jump arc to detect a ceiling or obstruction. |
| 284–337 | `TestBottomBlock` | both | F | — | identical | Traces the bottom corners of the bot's box along a jump arc to detect a ledge or wall. |
| 345–452 | `CanJumpOver` | both | F | — | changed (75% similar) | Simulates a jump arc in 32-unit steps to decide whether the bot can clear a gap. |

#### `botphys.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 9–66 | `obstruction` | both | F | — | changed (68% similar) | After physics, sets obstruction_normal to the horizontal normal of a wall the bot ran into. |
| 76–243 | `VelocityForArrow` | both | F | — | changed (90% similar) | Movement emulation: sets the bot's velocity from its .arrow direction as player acceleration would (ground, air, water). |
| 252–266 | `DoubleFriction` | QUAKE | F (QUAKE only) | — | identical | NetQuake only: tests for an edge ahead where the engine would apply double friction. |
| 275–324 | `DoFriction` | both | F | — | changed (46% similar) | Applies ground friction (sv_friction, stopspeed 100) to the bot's velocity as the engine does for players. |
| 333–339 | `thud_touch` | both | E | — | changed (53% similar) | Touch on bots that suppresses the landing thud by adjusting FL_ONGROUND/FL_THUD. |
| 347–426 | `FrogbotPostPhysics` | both | F | — | changed (9% similar) | Think run after entity physics each frame: step/obstruction handling and PlayerPostThink_apply for bots; QW player-info and NetQuake body/camera updates. |

#### `botthink.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 19–28 | `NewVelocityForArrow` | both | F | — | changed (82% similar), in bothazd.qc | Switches the bot to a new arrow and recomputes its velocity. |
| 36–207 | `AvoidHazards` | both | F | — | changed (54% similar), in bothazd.qc | Predicts the bot's next position; jumps on JUMP_LEDGE links and steers away from ledges, lava and gaps. |
| 215–230 | `AvoidEdge` | both | F | — | changed (93% similar), in bothazd.qc | Reverses or redirects the bot's arrow away from a detected edge (or zeroes velocity with lavacheat). |
| 238–276 | `RunAlongEdge` | both | F | — | removed | At an edge, tries to jump over the gap (CanJumpOver) or turns to run along it. |

#### `botai.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 30–57 | `EvalLook` | both | F | — | changed (57% similar), in botpath.qc | Scores one candidate look target (a linked marker) for BestLook; skips NO_LOOK links and the closed dm6 door. |
| 65–86 | `check_sound` | both | F | — | identical, in botenemy.qc | Lets bots within 1000 units "hear" a sound made by a client and turn to look at it if visible. |
| 94–99 | `sound` | both | F | — | identical, in botenemy.qc | Wrapper over the sound builtin (renamed sound_apply) that also calls check_sound so bots react to noise. |
| 107–164 | `BestEnemy` | both | F | — | changed (40% similar), in botenemy.qc | Picks the enemy with the best score from route time between markers and predicted threat; sets enemy_. |
| 172–235 | `EvalGoal` | both | F | — | changed (64% similar), in botgoals.qc | Calls an item's .desire function, discounts items a teammate is waiting for, and scores the goal by desire over travel time. |
| 243–295 | `EvalGoal2` | both | F | — | changed (90% similar), in botgoals.qc | Second-stage goal scoring: considers chaining a nearby goal after the best goal using saved desire and zone times. |
| 303–540 | `UpdateGoal` | both | F | — | changed (77% similar), in botgoals.qc | Every 2-3 s re-evaluates all goals (items, enemy) through EvalGoal/EvalGoal2 and sets the bot's goalentity. |
| 548–557 | `UpdateGoalEntity` | both | E | — | changed (75% similar), in botgoals.qc | Forces every bot whose goal is this entity to refresh its goal (called when an item is taken or moves). |
| 565–657 | `UpdateTotalDamage` | both | F | — | identical, in botstat.qc | Computes a client's effective health (total_damage) from health and armour, and its firepower, for desire and threat. |
| 665–804 | `UpdateWeapons` | both | F | — | changed (99% similar), in botweap.qc | Recomputes a bot's firepower and per-item desire fields (weapons, ammo, armour, health) from its inventory. |
| 812–893 | `EvalPath` | both | F | — | changed (76% similar), in botpath.qc | Scores one outgoing waypoint link toward the goal using route times; handles dm6 door and link descriptions. |
| 901–1099 | `frogbot_marker_touch` | both | F | — | changed (53% similar), in botpath.qc | Path step: when the bot reaches/touches a marker, chooses the next linked marker (via EvalPath) and sets path_state flags. |
| 1107–1188 | `BestLook` | both | F | — | removed | Chooses where the bot looks: the enemy if visible, otherwise the best-scoring nearby marker (EvalLook); look_anywhere skill. |
| 1196–1389 | `SetFireButton` | both | F | — | changed (45% similar), in botweap.qc | Decides whether to press fire this think (button0_), with aim/prediction for rockets and grenades, and weapon switching. |
| 1397–1421 | `RocketSafe` | both | F | — | identical, in botweap.qc | Estimates self splash damage at the enemy distance to decide if firing a rocket is safe. |
| 1429–1534 | `DesiredWeapon` | both | F | — | identical, in botweap.qc | Chooses the preferred weapon for the current enemy distance, ammo and rl_pref; may avoid rockets. |
| 1542–1563 | `CheckNewWeapon` | both | F | — | changed (96% similar), in botweap.qc | Sets the impulse that selects desired_weapon if the bot is not already holding it. |
| 1571–1592 | `SelectWeapon` | both | F | — | identical, in botweap.qc | Think-time weapon choice wrapper: special cases (dm6 door, rocket jump) then DesiredWeapon and CheckNewWeapon. |
| 1600–1629 | `ExplodeAlert` | both | E | — | changed (96% similar), in bothazd.qc | Marks waypoints within 200 units of an impending explosion as dangerous until the explosion time. |
| 1631–1636 | `GrenadeAlert2` | both | E | — | identical, in bothazd.qc | Grenade think: second stage, sets explode think and raises ExplodeAlert at the grenade's position. |
| 1638–1643 | `GrenadeAlert1` | both | E | — | identical, in bothazd.qc | Grenade think: first stage after 0.75 s, schedules GrenadeAlert2 and raises ExplodeAlert. |
| 1645–1654 | `RocketAlert` | both | E | — | identical, in bothazd.qc | Rocket think: traces the rocket's path and raises ExplodeAlert at the predicted impact point. |
| 1662–2347 | `FrameAI` | both | F | — | removed | Per-frame driver for all clients: friction, VelocityForArrow and AvoidHazards for bots, then the ~5 Hz think (enemy, goal, path, arrows, mouse, weapon, fire) and pre-physics emulation. |

#### `marker.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 12–36 | `spawn_marker` | both | L | — | changed (67% similar), in marker_util.qc | Creates a marker entity at a rounded origin. |
| 44–60 | `check_marker` | both | E | — | changed (80% similar), in marker_util.qc | When a client touches a marker, records which client is near it and whether it is its closest marker. |
| 68–73 | `marker_touch` | both | E | — | changed (55% similar), in marker_util.qc | Touch on markers: calls check_marker on marker-check frames. |
| 82–110 | `LocateMarker` | both | F | — | changed (85% similar), in marker_util.qc | Finds the closest visible marker to a point (bot lost or dropped item). |
| 119–125 | `N` | both | L | — | identical, in marker_load.qc | Map-data helper: creates the next numbered marker (m1, m2, ...). |
| 133–138 | `LSQ` | both | L | — | changed (60% similar), in marker_load.qc | Shifts the marker queue so the next markers fill variables m1-m50. |
| 146–207 | `AddToQue_apply` | both | L | — | changed (96% similar), in marker_load.qc | Maintains the rolling queue of up to 50 marker variables used by map data. |
| 209–214 | `AddToQue` | both | L | — | changed (60% similar), in marker_load.qc | Numbers self as the next marker and adds it to the queue. |
| 222–237 | `ExistsPath` | both | F | — | changed (53% similar), in marker_util.qc | Whether a direct link (P0-P5) exists from from_marker to to_marker. |
| 245–289 | `AssignVirtualGoal` | both | E | — | changed (31% similar), in marker_util.qc | Sets each marker's nearest-goal fields for the goal entity in its zone. |
| 297–301 | `set_view_ofs_z` | both | L | — | removed | Sets a marker's view offset from its box. |
| 309–317 | `InvalidMap` | both | C | — | changed (90% similar), in loadmap.qc | Prints that the current map is not supported. |
| 333–379 | `LoadMarkers` | both | L | — | removed | Loads waypoint data for dm4, dm6 or ztndm3 by mapname (else invalid_map) and starts route computation. |
| 387–395 | `spawn_load` | both | L | — | changed (30% similar), in load.qc | Schedules route computation (Calc_G_time_2) as a staged think. |
| 403–409 | `TravelTime` | both | L | — | changed (40% similar), in route_calc.qc | Link travel time: distance over sv_maxspeed, or 0.5 s for a teleporter. |
| 417–576 | `Calc_G_time_1` | both | L | — | changed (16% similar), in route_calc.qc | Load-time route computation, stage 1: link times and initial goal times per marker. |
| 584–666 | `Calc_G_time_2_apply` | both | L | — | removed | Relaxes one marker's goal times through its links (shortest path update). |
| 674–746 | `Calc_G_time_2` | both | L | — | changed (18% similar), in route_calc.qc | Load-time route computation, stage 2: iterates Calc_G_time_2_apply until no change, across frames. |
| 755–755 | `G1` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 1. |
| 756–756 | `G2` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 2. |
| 757–757 | `G3` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 3. |
| 758–758 | `G4` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 4. |
| 759–759 | `G5` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 5. |
| 760–760 | `G6` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 6. |
| 761–761 | `G7` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 7. |
| 762–762 | `G8` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 8. |
| 763–763 | `G9` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 9. |
| 764–764 | `G10` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 10. |
| 765–765 | `G11` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 11. |
| 766–766 | `G12` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 12. |
| 767–767 | `G13` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 13. |
| 768–768 | `G14` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 14. |
| 769–769 | `G15` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 15. |
| 770–770 | `G16` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 16. |
| 771–771 | `G17` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 17. |
| 772–772 | `G18` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 18. |
| 773–773 | `G19` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 19. |
| 774–774 | `G20` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 20. |
| 775–775 | `G21` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 21. |
| 776–776 | `G22` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 22. |
| 777–777 | `G23` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 23. |
| 778–778 | `G24` | both | L | — | identical, in route_fields.qc | Map-data helper: gives a marker goal index 24. |
| 781–781 | `S1_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 1. |
| 782–782 | `S2_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 2. |
| 783–783 | `S3_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 3. |
| 784–784 | `S4_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 4. |
| 785–785 | `S5_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 5. |
| 786–786 | `S6_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 6. |
| 787–787 | `S7_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 7. |
| 788–788 | `S8_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 8. |
| 789–789 | `S9_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 9. |
| 790–790 | `S10_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 10. |
| 791–791 | `S11_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 11. |
| 792–792 | `S12_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 12. |
| 793–793 | `S13_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 13. |
| 794–794 | `S14_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 14. |
| 795–795 | `S15_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 15. |
| 796–796 | `S16_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 16. |
| 797–797 | `S17_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 17. |
| 798–798 | `S18_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 18. |
| 799–799 | `S19_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 19. |
| 800–800 | `S20_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 20. |
| 801–801 | `S21_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 21. |
| 802–802 | `S22_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 22. |
| 803–803 | `S23_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 23. |
| 804–804 | `S24_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 24. |
| 805–805 | `S25_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 25. |
| 806–806 | `S26_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 26. |
| 807–807 | `S27_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 27. |
| 808–808 | `S28_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 28. |
| 809–809 | `S29_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 29. |
| 810–810 | `S30_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 30. |
| 811–811 | `S31_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 31. |
| 812–812 | `S32_time_` | both | F | — | identical, in route_lookup.qc | sub_arrival_time function: travel time to sub-zone 32. |
| 815–972 | `Set_sub_arrival_time` | both | L | — | changed (76% similar), in route_fields.qc | Assigns a marker's sub-zone index and its sub_arrival_time function. |
| 976–980 | `Z1_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 1 data for route lookups. |
| 982–1000 | `Z1` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 1 and links it into the zone list. |
| 1003–1007 | `Z2_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 2 data for route lookups. |
| 1009–1027 | `Z2` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 2 and links it into the zone list. |
| 1030–1034 | `Z3_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 3 data for route lookups. |
| 1036–1054 | `Z3` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 3 and links it into the zone list. |
| 1057–1061 | `Z4_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 4 data for route lookups. |
| 1063–1081 | `Z4` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 4 and links it into the zone list. |
| 1084–1088 | `Z5_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 5 data for route lookups. |
| 1090–1108 | `Z5` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 5 and links it into the zone list. |
| 1111–1115 | `Z6_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 6 data for route lookups. |
| 1117–1135 | `Z6` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 6 and links it into the zone list. |
| 1138–1142 | `Z7_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 7 data for route lookups. |
| 1144–1162 | `Z7` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 7 and links it into the zone list. |
| 1165–1169 | `Z8_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 8 data for route lookups. |
| 1171–1189 | `Z8` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 8 and links it into the zone list. |
| 1192–1196 | `Z9_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 9 data for route lookups. |
| 1198–1216 | `Z9` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 9 and links it into the zone list. |
| 1219–1223 | `Z10_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 10 data for route lookups. |
| 1225–1243 | `Z10` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 10 and links it into the zone list. |
| 1246–1250 | `Z11_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 11 data for route lookups. |
| 1252–1270 | `Z11` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 11 and links it into the zone list. |
| 1273–1277 | `Z12_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 12 data for route lookups. |
| 1279–1297 | `Z12` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 12 and links it into the zone list. |
| 1300–1304 | `Z13_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 13 data for route lookups. |
| 1306–1324 | `Z13` | both | L | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 13 and links it into the zone list. |
| 1327–1331 | `Z14_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 14 data for route lookups. |
| 1333–1351 | `Z14` | both | X | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 14 and links it into the zone list. |
| 1354–1358 | `Z15_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 15 data for route lookups. |
| 1360–1378 | `Z15` | both | X | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 15 and links it into the zone list. |
| 1381–1385 | `Z16_marker` | both | F | — | changed (0% similar), in route_lookup.qc | zone_marker function: selects zone 16 data for route lookups. |
| 1387–1405 | `Z16` | both | X | — | changed (65% similar), in route_fields.qc | Map-data helper: puts a marker in zone 16 and links it into the zone list. |
| 1426–1440 | `FrogbotManual` | MANUAL | - | — | removed | MANUAL editor: Editor mode per-frame handler that replaces bot thinking. |
| 1448–1523 | `manual_marker_touch` | MANUAL | - | — | changed (79% similar), in manual.qc | MANUAL editor: Editor touch on markers: tracks the closest marker. |
| 1531–1568 | `RemoveActiveMarker` | MANUAL | - | — | changed (78% similar), in manual.qc | MANUAL editor: remove active marker. |
| 1576–1591 | `DisableActiveMarker` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: disable active marker. |
| 1599–1612 | `ClearActiveMarker` | MANUAL | - | — | changed (85% similar), in manual.qc | MANUAL editor: clear active marker. |
| 1620–1632 | `DisplayZone` | MANUAL | - | — | changed (70% similar), in manual.qc | MANUAL editor: display zone. |
| 1640–1645 | `Display` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: display. |
| 1653–1692 | `MarkerDisplay` | MANUAL | - | — | changed (58% similar), in manual.qc | MANUAL editor: marker display. |
| 1700–1752 | `ConnectMarker` | MANUAL | - | — | changed (67% similar), in manual.qc | MANUAL editor: connect marker. |
| 1760–1798 | `DisconnectMarker` | MANUAL | - | — | changed (87% similar), in manual.qc | MANUAL editor: disconnect marker. |
| 1806–1813 | `PrintDescription` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: print description. |
| 1821–1856 | `DescriptionMarker` | MANUAL | - | — | changed (82% similar), in manual.qc | MANUAL editor: description marker. |
| 1864–1873 | `Save_m_G` | MANUAL | - | — | removed | MANUAL editor: save m g. |
| 1881–1893 | `Save_m_P` | MANUAL | - | — | changed (96% similar), in manual.qc | MANUAL editor: save m p. |
| 1901–1916 | `Save_m_D` | MANUAL | - | — | changed (85% similar), in manual.qc | MANUAL editor: save m d. |
| 1924–1929 | `Save_dm6_door` | MANUAL | - | — | changed (92% similar), in manual.qc | MANUAL editor: save dm6 door. |
| 1937–1956 | `SaveMarkers` | MANUAL | - | — | changed (75% similar), in manual.qc | MANUAL editor: Prints the map waypoint data as QuakeC to the console. |
| 1964–2004 | `SaveCoords` | MANUAL | - | — | changed (76% similar), in manual.qc | MANUAL editor: save coords. |
| 2012–2139 | `SavePaths` | MANUAL | - | — | changed (66% similar), in manual.qc | MANUAL editor: save paths. |
| 2147–2170 | `DisplayAllMarkers` | MANUAL | - | — | changed (65% similar), in manual.qc | MANUAL editor: display all markers. |
| 2178–2195 | `MoveActiveMarker` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: move active marker. |
| 2203–2220 | `VerMoveActiveMarker` | MANUAL | - | — | changed (88% similar), in manual.qc | MANUAL editor: ver move active marker. |
| 2228–2239 | `HideAllMarkers` | MANUAL | - | — | changed (67% similar), in manual.qc | MANUAL editor: hide all markers. |
| 2247–2266 | `changed_view_ofs_z` | MANUAL | - | — | changed (36% similar), in manual.qc | MANUAL editor: changed view ofs z. |
| 2274–2289 | `print_goal` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: print goal. |
| 2297–2303 | `IncGoal` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: inc goal. |
| 2311–2317 | `DecGoal` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: dec goal. |
| 2325–2404 | `SetGoal` | MANUAL | - | — | changed (49% similar), in manual.qc | MANUAL editor: set goal. |
| 2412–2430 | `PrintGoals` | MANUAL | - | — | removed | MANUAL editor: print goals. |
| 2438–2452 | `ToggleManualMode` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: toggle manual mode. |
| 2460–2472 | `ToggleActiveMarker` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: toggle active marker. |
| 2480–2492 | `ToggleOneWayMode` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: toggle one way mode. |
| 2500–2536 | `ToggleConnectMarkersMode` | MANUAL | - | — | changed (97% similar), in manual.qc | MANUAL editor: toggle connect markers mode. |
| 2544–2612 | `CycleDescriptionMode` | MANUAL | - | — | changed (66% similar), in manual.qc | MANUAL editor: cycle description mode. |
| 2620–2624 | `DefaultMarkerMode` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: default marker mode. |
| 2632–2644 | `ToggleClosestMarkerMode` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: toggle closest marker mode. |
| 2652–2655 | `DisplayTravelTime` | MANUAL | - | — | identical, in manual.qc | MANUAL editor: display travel time. |
| 2663–2680 | `CycleDisplayMode` | MANUAL | - | — | changed (83% similar), in manual.qc | MANUAL editor: cycle display mode. |
| 2688–2706 | `CheckAllZones` | MANUAL | - | — | changed (63% similar), in manual.qc | MANUAL editor: Reports markers without a zone. |
| 2714–2732 | `CheckAllGoals` | MANUAL | - | — | changed (63% similar), in manual.qc | MANUAL editor: Reports items without a goal index. |
| 2740–2784 | `ManualImpulseCommands` | MANUAL | - | — | changed (96% similar), in manual.qc | MANUAL editor: Dispatches waypoint-editor impulse commands. |

#### `names.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 10–17 | `CopyName` | both | C | — | identical | Copies a name's five packed character blocks between entities. |
| 26–31 | `CopyQWSkin` | QUAKEWORLD | C (QW only) | — | identical | Copies packed QuakeWorld skin blocks between entities. |
| 40–49 | `NamesEqual` | both | C | — | identical | Compares two packed names. |
| 58–77 | `insert_block` | both | C | — | identical | Appends a character to a packed three-character block (returns 0 if full). |
| 85–114 | `insert_netname` | both | C | — | identical | Appends a character to a client's packed name. |
| 123–140 | `insert_qwskin` | QUAKEWORLD | H (QW only) | — | identical | Appends a character to a client's packed QW skin name. |
| 149–167 | `print_block` | both | F | — | identical | Writes the characters of a packed block to a message. |
| 175–182 | `WriteName_apply` | both | F | — | identical | Writes a packed name to a message. |
| 191–196 | `WriteQWSkin` | QUAKEWORLD | C (QW only) | — | identical | Writes a packed QW skin name to a message. |
| 205–214 | `WriteName` | both | F | — | changed (90% similar) | Writes a client's name (netname for players, packed for bots). |
| 222–241 | `sprint_netname` | both | F | — | changed (40% similar) | Prints a client's name to msg_entity. |
| 249–259 | `bprint_netname` | both | F | — | changed (38% similar) | Broadcasts a client's name. |
| 268–311 | `LetterCodes` | both | H | — | identical, in lettcode.qc | Prints the impulse codes for name characters (lettercodes command). |
| 319–449 | `MakeFrogbot` | both | H | — | identical | Parses .bot file impulse sequences (name=, skin=, colours, admin=) and builds a bot profile. |
| 457–504 | `NumberToString_apply` | both | C | — | identical | Appends a number's digits to a packed name. |
| 512–517 | `NumberToString` | both | H | — | changed (83% similar) | Writes a number via a packed name. |
| 525–539 | `SetName` | both | H | — | changed (93% similar) | Stuffs a name command built from a packed name (setname). |

#### `botimp.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 11–16 | `not_supported` | QUAKEWORLD | H (QW only) | — | changed (80% similar) | Prints that a mode is only available in NetQuake (QuakeWorld build stub). |
| 32–68 | `SetAttribs` | both | C | — | changed (50% similar) | Sets a bot's skill-derived fields (accuracy, mouse, look_anywhere, lookahead_time, prediction_error, firing_reflex, cheat_aim). |
| 70–94 | `SetGame` | both | C | — | changed (92% similar) | Unpacks the gamemode bit field into game_* option globals (powerups, runes, hook, CTF, physics cheats). |
| 102–212 | `InitParameters` | both | C | — | changed (79% similar) | First-frame setup: counts client slots, reads cvars and saved settings, initialises game mode and body queue. |
| 220–231 | `SaveTemp1` | both | C | — | identical | Saves skill into the temp1 cvar/localinfo so it survives a map change. |
| 239–248 | `SetSkill` | both | C | — | identical | Sets the skill cvar and stores it as the default bot skill. |
| 256–259 | `LoadTemp1` | both | C | — | identical | Restores skill from temp1. |
| 267–284 | `localsave` | both | C | — | identical | Stores one value of a bot's profile in a registered alias/localinfo slot to persist bots across maps. |
| 292–303 | `localload` | both | C | — | identical | Requests one stored bot-profile value back from the console (staged across frames). |
| 311–331 | `SaveFrogbot` | both | C | — | identical | Saves a bot's colour, skill and name blocks with localsave. |
| 339–413 | `LoadFrogbot` | both | C | — | identical | Staged reload of saved bots after a map change; calls AddBot when a profile is complete. |
| 421–558 | `CheckParameters` | both | C | — | changed (76% similar) | Every few seconds checks timelimit, fraglimit, skill and match state; drives the countdown. |
| 566–578 | `BotExists` | both | C | — | identical | Returns TRUE if another bot already has this bot's name. |
| 586–594 | `HCFrogbot` | both | C | — | identical | Fills a bot's colour and name blocks from hard-coded values. |
| 602–630 | `BeenSpawned` | both | C | — | identical | Tests and sets the bit recording that a given random bot profile has already been used. |
| 638–688 | `SpawnHardBot` | both | C | — | identical | Chooses an unused built-in bot name/profile (or numbered "Frogbot #") for a new bot. |
| 696–712 | `SpawnBot` | both | C | — | identical | Picks a random unused .bot file and stuffs an exec command to the client to load it. |
| 720–742 | `AddRandomBot` | both | C | — | identical | Starts adding a random bot: initialises the profile list then calls SpawnBot or SpawnHardBot. |
| 750–765 | `ServerFull` | both | C | — | identical | Prints that the server is full. |
| 776–870 | `AddBot` | both | C | — | changed (88% similar) | Creates a bot in a spare client entity: checks map support and slots, sets name, colours, attributes, then ClientConnect_apply and PutClientInServer. |
| 878–889 | `AddBots` | both | H | — | identical | Adds up to N bots in a loop (addbot= / add2bots etc.). |
| 897–905 | `ClearSpawnBits` | both | C | — | identical | Clears every player's record of which random bot profiles were spawned. |
| 913–946 | `RemoveBot` | both | C | — | changed (96% similar) | Removes the most recently added bot: scoreboard name, ClientDisconnect, saved profile. |
| 948–954 | `AutoRemoveBot` | both | H | — | changed (86% similar) | Think that removes bots one by one, 0.1 s apart, until none remain. |
| 956–961 | `RemoveAllBots` | both | H | — | identical | Spawns a helper entity whose think is AutoRemoveBot. |
| 969–1024 | `BecomeBot` | both | H | — | changed (96% similar) | "frogbot" command: hands a human player's controls to the bot AI (NetQuake only). |
| 1032–1055 | `BecomePlayer` | both | H | — | changed (83% similar) | Returns control of a client from bot AI or camera to the human player. |
| 1063–1069 | `ToggleFrogbot` | both | H | — | changed (86% similar) | Toggles BecomeBot/BecomePlayer for the "frogbot" command. |
| 1078–1084 | `ToggleKascam` | QUAKE | H (QUAKE only) | — | identical | Toggles the KasCam camera for a client (glue to third-party KasCam). |
| 1093–1108 | `ToggleFlash` | both | H | — | identical | Toggles the client's screen-flash preference (noflash command). |
| 1116–1122 | `ToggleFramerate` | both | H | — | identical | Toggles printing of frame rates. |
| 1130–1149 | `ToggleGameMode` | both | H | — | identical | Toggles a gamemode bit in the samelevel cvar for the next map. |
| 1157–1179 | `ToggleGameModeNow` | both | H | — | identical | Toggles a gamemode bit immediately and reapplies SetGame. |
| 1187–1196 | `print_boolean` | both | H | — | identical | Prints whether a gamemode option is enabled. |
| 1204–1253 | `PrintRules` | both | H | — | changed (95% similar) | Prints current deathmatch, teamplay, limits and options to the client. |
| 1261–1271 | `PrintFramerate` | both | H | — | changed (91% similar) | Prints instantaneous and average server frame rate. |
| 1279–1299 | `PrintTime` | both | H | — | identical | Prints match time elapsed or remaining. |
| 1308–1312 | `SetSkin` | QUAKE | H (QUAKE only) | — | identical | Applies a bot's chosen skin in NetQuake if skins are enabled. |
| 1321–1335 | `AddBotError` | both | H | — | changed (82% similar) | Reports a malformed .bot file and resets the input state. |
| 1343–1348 | `NoAdmin` | both | H | — | identical | Prints the no-admin-privileges message. |
| 1356–1363 | `alias` | both | H | — | removed | Stuffs an "alias name impulse N" command to a client. |
| 1365–1415 | `SetImpulses1` | both | H | — | removed | Defines the first block of console aliases (commands) on a connecting client. |
| 1417–1457 | `SetImpulses2` | both | H | — | removed | Defines the second block of console aliases on a connecting client. |
| 1465–1696 | `ImpulseCommands` | both | H | — | changed (90% similar) | Dispatches all impulse-coded user and admin commands (addbot, removebot, toggles, = commands, name input). |

#### `match.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 25–120 | `DoCountDown` | both | C | — | changed (93% similar) | Match mode countdown and start: settings, gibs and runes. |
| 128–136 | `ReadyTyped` | both | H | — | identical | "ready" command: starts the 15-second match timer. |
| 144–149 | `MatchStartItem` | both | L | — | removed | Think that respawns items at match start. |
| 157–163 | `GameSettings` | both | C | — | identical | Applies deathmatch-mode settings when play starts. |

#### `map_dm6.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 1–26 | `map_dm6` | both | L | — | changed (21% similar) | Waypoint data for dm6, including the dm6_door. |

#### `map_dm4.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 1–22 | `map_dm4` | both | L | — | changed (25% similar) | Waypoint data for dm4: creates markers (N), sets goals, zones, links (P0-P5) and descriptions (D0-D5). |

#### `map_ztndm3.qc`

| Lines | Function | Build | Path | Third party | In 0.13 | Provisional role |
|---|---|---|---|---|---|---|
| 1–27 | `map_ztndm3` | both | L | — | changed (26% similar) | Waypoint data for ztndm3. |

## 9. Archive file lists

Sizes are uncompressed bytes. Dates are the archive's own timestamps. Paths after `!` are inside a nested zip.

#### `frogbot012c.zip`

384,238 bytes, 57 entries, SHA-256 `f2cc4c5a8ed8eccfa04d5a7e55f03c7d7c03d6bdfe181821cdf44dcdc54a8325`

| Path | Bytes | Date in archive | SHA-256 |
|---|---:|---|---|
| `frogbot/srcnotes.txt` | 2,261 | 1998-10-21 17:41 | `5b5f2ae9e05d046d18bbdf09f90f7595c9153803e021b3eeba0db8cdeaf3b95d` |
| `frogbot/frontend.cfg` | 122 | 1998-10-14 19:00 | `d1ce9acd3d357b854e0227216de625e42281a1ee26b6e231b538ed1cd88e5519` |
| `frogbot/progs.dat` | 360,084 | 1998-10-23 05:59 | `f13a3e463fe1f18c0d2df4e3d25978e9e1cd120c4237532ddf64593c79a0331d` |
| `frogbot/quake.rc` | 338 | 1998-10-16 15:51 | `811516cc89cb75071836ad4e7d7be0a7db68f21051635adf0b9b7aa22dbfd428` |
| `frogbot/qwprogs.dat` | 338,272 | 1998-10-23 05:58 | `00a0cde9feca7a043c373ae9043335b5cecf52e4fcb4d873f685fac5a8c988d3` |
| `frogbot/readme.txt` | 20,486 | 1998-10-23 05:42 | `2567bd5f34234cb6a169b109b0369732396d230906777f2a8b35bd7d95625b1b` |
| `frogbot/frogbot.cfg` | 604 | 1998-07-14 09:13 | `9a2e6a41a0ff0c396aad54d9f7c72e4157ad0f05ee6a037c945d76667b461a93` |
| `frogbot/bots/zap.bot` | 217 | 1998-05-22 02:17 | `9a1045701a984e75b4ac92090178ad92a3f3280e9a00141661b76838e199c154` |
| `frogbot/bots/bro.bot` | 217 | 1998-05-17 17:11 | `dd96d4668c1f2bdffd893390eb35381baedf77f64d2504ed07e74ec3a4e43174` |
| `frogbot/bots/corpgrin.bot` | 480 | 1998-05-17 17:11 | `2fbbd423414100175705de2f720b600483ff159e91c56b327baea068b4fab3f6` |
| `frogbot/bots/dizzy.bot` | 265 | 1998-05-17 17:12 | `10db4f38fe0be90e6627af00f8190a5b0a7fd2f3f8a0d78088d373f7085a6eb7` |
| `frogbot/bots/dragon.bot` | 325 | 1998-05-17 17:12 | `e96f9d83bdc69955d3b79e2ea590dd2f123fab2ceca34f02bebd453c04d34a7d` |
| `frogbot/bots/dude.bot` | 241 | 1998-05-17 17:12 | `47021f671067ae089341cb4dffecc4661edf01ecf9ea866b950b33b95f9b7928` |
| `frogbot/bots/fraggod.bot` | 336 | 1998-05-17 17:15 | `f777572c50c8005ebb553de4dfed3b52b7a7f617d74de527f79e1dee322e0ccf` |
| `frogbot/bots/genfail.bot` | 506 | 1998-05-17 17:15 | `90872e130cb13b150d30118f6350b7eb748a3c4ea869770edc32e4cd649a3188` |
| `frogbot/bots/girlie.bot` | 288 | 1998-05-17 17:16 | `c25db3353c0fb982ac249e3f04f9b33019a3791630026f07345e21764d4fd5f9` |
| `frogbot/bots/goldboy.bot` | 362 | 1998-05-17 17:16 | `bbcce805fe60b51d6055d172212425260bec4ceecb5b79c74f880f350b2626d1` |
| `frogbot/bots/hello.bot` | 701 | 1998-07-14 06:05 | `ceb8e41753bc5124e63979434e8a8e5cfee310a60c72efc8caf188f4aca473d7` |
| `frogbot/bots/killmach.bot` | 505 | 1998-05-17 17:17 | `df856a684749b5ec87ff10f117d2bd5a00845a90fab413a5e89d5fe39bb10e36` |
| `frogbot/bots/reptile.bot` | 313 | 1998-05-17 17:18 | `955da273b9a005974e77c91d222234f2aecddf5e879b7e5b2900e66568ecbc00` |
| `frogbot/bots/supman.bot` | 337 | 1998-05-17 17:18 | `1cf53d7953291ab0a9cb818b151facdfdafe4a20cae90cb0c3bbc432f7c31d29` |
| `frogbot/bots/thresh.bot` | 288 | 1998-05-17 17:18 | `be70d7b5f4c4443a0766e28e65cd95e5d944c337ee49c570b40fc09a293088c2` |
| `frogbot/bots/yoda.bot` | 277 | 1998-05-17 17:19 | `f390c25f0b1987700234a9c83360b0d4cfa908192852d73f6eea9483a59120b5` |
| `frogbot/bots/add2quak.bot` | 481 | 1998-05-17 17:11 | `54e39fc9fc4147eebf800acdc070d8b7077b3d0fa6e06e68f35cf50ff861459c` |
| `frogbot/src/world.qc` | 11,514 | 1998-10-18 16:38 | `860a01d8e51d0b234009ab377546d2e1c704732639db1fb39de5eb84699aa4dd` |
| `frogbot/src/botimp.qc` | 34,024 | 1998-10-23 05:53 | `9a07386cdfc2cedf48f885e6286061ba0debf5c691036aca1c033ddbe60b2e70` |
| `frogbot/src/botphys.qc` | 9,383 | 1998-10-23 04:01 | `f19dddd8a129add0457822c772ed074069b854ef783eb5118087f4b7e42be1fc` |
| `frogbot/src/botthink.qc` | 5,642 | 1998-10-23 05:31 | `eacdbb3df952461644341d99c4854a7ccf16da7d57cb60eda050f565b0d87ba8` |
| `frogbot/src/botutil.qc` | 9,689 | 1998-10-23 04:59 | `5d29ad8d871dfe6057bd6e062572f06b787842269838d6af417a46ccc48acd04` |
| `frogbot/src/buttons.qc` | 3,322 | 1998-10-21 15:19 | `fd13a1b332f31c287c7abcabad026ed820c9eaa56bb23b80c9f9db8b0bc6d704` |
| `frogbot/src/client.qc` | 42,448 | 1998-10-23 05:53 | `696acfa50bb87f33d25403e04cbced736a603510725f48ea391160c677cf86eb` |
| `frogbot/src/combat.qc` | 6,592 | 1998-10-21 16:25 | `dbcea821efa2b3725eb8d37407e5b7cebdca1584adbcd6e5c7efd98b8ff8ab32` |
| `frogbot/src/defs.qc` | 52,091 | 1998-10-23 05:58 | `eac970e82d5547c0e6c6f9ac8b3f61ea101bdfeea78ae56b05c15ea1822c8128` |
| `frogbot/src/doors.qc` | 15,932 | 1998-10-21 15:19 | `4c0e5a874e3f7ba3a556a34c0f083cd71bf39fa9687aea3fae499959d19656e2` |
| `frogbot/src/hook.qc` | 17,095 | 1998-10-14 16:57 | `99566a68d086fcbd45ce32ca91f8b119e03505519ea6aee50910dddb15095724` |
| `frogbot/src/items.qc` | 42,871 | 1998-10-21 17:54 | `eb9eb26153af5741b1903ef09846629a949e828cabd6411831f633ca384c6ba6` |
| `frogbot/src/kascam.qc` | 24,448 | 1998-10-16 01:33 | `d0d228be0ff7682f79f110b71526d6ba94d6c87061a667ff90534e2e4501d006` |
| `frogbot/src/lists.qc` | 8,738 | 1998-10-15 23:10 | `1048e963ece72186e4b6c8a0c6bffa6870ff034b1d061a7211b087e591bdf0f0` |
| `frogbot/src/map_dm4.qc` | 6,576 | 1998-10-21 16:11 | `faea1149706f69bc9b487174955425a4217fd2ff7ac8d83d0587cbca92d1b6af` |
| `frogbot/src/map_dm6.qc` | 9,451 | 1998-10-21 16:10 | `3a54f92c2b583ffcfd7c8fbaefa37bfc031d2dc219fde4b5b4bf5672097e77d5` |
| `frogbot/src/map_ztndm3.qc` | 8,475 | 1998-10-21 18:01 | `3be265cf6475b97270db490470cbae1db80f2c4932061ee0c3889169660d0687` |
| `frogbot/src/marker.qc` | 63,008 | 1998-10-21 18:06 | `f221ec562537cb29da7c6ea367ecb6957c1660ba7df431569dff43322b36a300` |
| `frogbot/src/match.qc` | 2,539 | 1998-10-15 11:11 | `1609fcd0b5e932940406d696773861c9ce1723789985c1f437cee276f410a7e2` |
| `frogbot/src/mathutil.qc` | 874 | 1998-07-06 04:36 | `d6f69354fb8760b194da008a8e5d1618bfcc62b72886b968e44a298e9cdb6763` |
| `frogbot/src/misc.qc` | 10,250 | 1998-10-21 15:46 | `ed70fa4412cecc904b22c2316944805c0196ff53a0ae6182aa05325469a057bc` |
| `frogbot/src/names.qc` | 10,053 | 1998-10-16 14:26 | `b5e6af4e71a047d0aae37b6157c327ce2c500bffafb0b8bc8caadfc136b1b8c4` |
| `frogbot/src/observ.qc` | 3,436 | 1998-10-14 18:27 | `ba3b5584c58310f56612611f9b3dabcf1d860c5f8a8293f3a7d3d43418e7d1a0` |
| `frogbot/src/plats.qc` | 7,021 | 1998-10-21 15:22 | `8aff7a66ec05b1d6bf7b63fc8c782becbdeeedffbcac161abd59127e0299101e` |
| `frogbot/src/player.qc` | 18,681 | 1998-10-14 16:41 | `bdb6e4d22c081d509bde951205ea6904407c5dff4b2c4bcecac0178d273f9f57` |
| `frogbot/src/preprogs.src` | 442 | 1998-10-23 05:58 | `618b4259dc181bae1c0c2b0828aeff66ed0bfe9fb9bb46867b1f05faacd22268` |
| `frogbot/src/server.qc` | 636 | 1998-06-29 19:11 | `8fa4a2822dff9368ef15ba994b30552782b9ee9439745e676a0886cdd01064b8` |
| `frogbot/src/subs.qc` | 3,215 | 1998-07-09 11:24 | `b8cb785eacfaa4e659e9dfd97ce5de4005f87443a6ecff55c14eb0c244ca975a` |
| `frogbot/src/teamplay.qc` | 17,121 | 1998-07-14 20:58 | `4121d96b2606ca34b195168fb44e0d5e1959103db17db42552a9f9f0d46b515c` |
| `frogbot/src/triggers.qc` | 12,924 | 1998-10-21 18:11 | `7e16ea4029a2e1d1b2234295f4a3607d55390ecafda0ba9e34f4a96abb214abb` |
| `frogbot/src/version.qc` | 51 | 1998-10-21 16:25 | `7ab31ff9014be624e0f673fa57904257f1f8e69b394cbdc444121f4f8e70b24c` |
| `frogbot/src/weapons.qc` | 32,766 | 1998-10-21 11:50 | `7dc1362db14c4d9ce779be6962a3eeb906aa4ec90f00a97bfb6a4df34f661b1b` |
| `frogbot/src/botai.qc` | 53,728 | 1998-10-23 02:26 | `5a18a3c9bf85400daaec3ea670977b6e29843ba2462ee9b8cc00006314678863` |

#### `frogbot013.zip`

494,791 bytes, 12 entries, SHA-256 `3ab7a6ef1b1bfb6faded7da662f7a29b1549692941cc5bee2ec55c32033e6ed4`

| Path | Bytes | Date in archive | SHA-256 |
|---|---:|---|---|
| `src.zip` | 170,074 | 1999-04-26 04:08 | `150a764aad5c9663db3dc3d865e146815b3079ab2d0ceadbad28c0769ae0ede9` |
| `src.zip!arcade.qc` | 654 | 1998-12-23 22:44 | `96b31ab7c5e878850ae00820339bf579f08b58407344718df426cdc37e0750bb` |
| `src.zip!array.qc` | 16,644 | 1999-01-05 00:31 | `d561bbc15fffd7bc213a0634ed8938e92a960c1ba63243047f093bd713acd505` |
| `src.zip!botenemy.qc` | 3,419 | 1999-01-08 20:46 | `826d04140d862d3dddf192650afc77ac7a1eecfcac82683ab07776a9b827e99d` |
| `src.zip!botgoals.qc` | 11,564 | 1999-04-26 00:02 | `a539af6b08df54da2644653cc7cf6aa5c8d9617d123b81250e2b30a774b7730e` |
| `src.zip!bothazd.qc` | 12,014 | 1999-01-08 22:32 | `78c0e9de9cc2f17bc9356a82da2c8c5319902c855c3deee3bbf86451bafe05e3` |
| `src.zip!botimp.qc` | 30,761 | 1999-01-07 22:49 | `c461ee4f1f31399d54ab55265fbfb8d3a5c44437eeb8ad395857e5b4286c59f9` |
| `src.zip!botpath.qc` | 12,888 | 1999-04-26 00:02 | `0becf19efd1a50c68f3e8724126e467a433c35536814b79fb459571d04b2d68c` |
| `src.zip!botphys.qc` | 17,121 | 1999-01-07 22:48 | `82ebedf22ac30b747af7af9c99ddef50eaad1203771a24120d701a66363c9bb1` |
| `src.zip!botstat.qc` | 2,608 | 1998-12-31 22:15 | `fb383656e41fc17d6ecdcd97bd92215cea2bbb2cebbef3871a4a754cabf5b94f` |
| `src.zip!botthink.qc` | 10,906 | 1999-01-09 01:28 | `9e4a3f21cdd9a8eb9cc37ac84cfa3f48460ea2af117a08e6976b0931af14f633` |
| `src.zip!botutil.qc` | 10,472 | 1999-01-08 22:32 | `d3fcd9007a10a74442bfce7f421001aba1228cfb4cb3788f97e836097bc3f10d` |
| `src.zip!botweap.qc` | 12,540 | 1999-04-26 00:01 | `f45a94e103df46cc29b7615bf70cf939ff9399206a9c07cb1689fef4b9dd9825` |
| `src.zip!buttons.qc` | 3,568 | 1999-01-07 20:20 | `39505e0d3bd937e7f6f36670984a862794014a05866c08aad0f0dafdfdc142c3` |
| `src.zip!client.qc` | 42,919 | 1999-01-08 22:45 | `72e42e5e1f2e047f424afd6b1f6f68aac81641423942f3b04b254387961a3749` |
| `src.zip!combat.qc` | 6,576 | 1999-01-07 22:41 | `e8cb13d5deb94aa0d4a949cedbeb87a8e76004a20975d7a51bc45cba2e14328b` |
| `src.zip!console.qc` | 3,057 | 1998-12-23 22:29 | `e36ed8a554061bed86a99dcf0153dd134b6c92000c103cf7886f259d7c3f9d55` |
| `src.zip!Creephks.qc` | 4,404 | 1998-12-12 14:42 | `9650b6ebb6d3599a7288deda414d815ae757c3f1bf064cf7f3031608ab9c366e` |
| `src.zip!Creepmov.qc` | 18,426 | 1998-12-12 14:44 | `06b839d8f658617d8aa9f524c44a7e7967ea3b60ec0814ac9ea5d6d1c5b68b50` |
| `src.zip!Creepswc.qc` | 8,961 | 1998-12-14 17:52 | `386b4b0840e2f0967675c780feaaa19c831cbcf2e87cfb520d8c4eaf6ca0ef34` |
| `src.zip!defs.qc` | 62,720 | 1999-04-26 03:50 | `dbd448496db4376c2f6939c555fffef125bb69565be931ffb4fc086f3342fb4c` |
| `src.zip!doors.qc` | 17,311 | 1999-01-07 20:38 | `34bbb69fac6d4c4a1f76a1e3d6232702e99092bd8d92c861418951eacaaab285` |
| `src.zip!hook.qc` | 17,103 | 1999-01-05 22:57 | `b9c5def15a9c146e947386a8a1c961f6eb5cef2b16d4049194991b842be1e7d3` |
| `src.zip!items.qc` | 48,473 | 1999-01-09 07:44 | `a4cacfd5ab49c50bd0ccbe182ef54257571dcf137b871330734a2aea6cf7ead9` |
| `src.zip!kascam.qc` | 24,407 | 1998-12-12 14:52 | `7d971796ca8bb7f899bb3a0086bcd9324e6bd0243807178034b80cdc7eba2349` |
| `src.zip!lettcode.qc` | 973 | 1998-12-23 21:50 | `b9db1b4619c3bd900f1a43de884b6472ad0b43446b5a51b4d407beedaeee6faf` |
| `src.zip!lists.qc` | 12,056 | 1999-04-26 01:44 | `906762f2df1a9da9c96a61c9ab9133419793a2a6b301c5cca2d32f02988304ad` |
| `src.zip!load.qc` | 1,620 | 1999-04-26 02:13 | `95702f80badf9b39a9f62d4399e3a634315f7eb756100601685f2db8e03e45ff` |
| `src.zip!loadmap.qc` | 1,750 | 1999-01-09 08:12 | `0b25fc032ab6cd8075231dc7e2be81ee2f8b02aa74ff7f46987d09f554fd7530` |
| `src.zip!manual.qc` | 33,664 | 1999-01-09 07:14 | `02d19e2937e1d1080d4dd5736135702e71e6a5cf8901ec67ac33e8c1dcbb47a0` |
| `src.zip!map_dm4.qc` | 6,427 | 1999-01-04 06:10 | `ce6a823c1ed85cd8c2933512d97d553e669d3b91117cc5cbb530da14dd03eb6d` |
| `src.zip!map_dm6.qc` | 8,264 | 1998-12-17 19:32 | `369d672239bb812eac6c4ab8c08d6a8c4eb4498856fecee549394782abbd1f6f` |
| `src.zip!map_ztndm3.qc` | 8,373 | 1998-12-17 19:32 | `9eaf0a2c842a8ebfaf4d1d2441c5ac8a76992c3856f7c4e26e86d94983a1c56a` |
| `src.zip!maps.h` | 54 | 1999-04-25 23:15 | `5a2df3aeb465ed6c763625dd19148439a61cae34be38b2bd9e69757db78e8015` |
| `src.zip!marker_load.qc` | 4,450 | 1999-01-09 06:59 | `3c523eece668729af01fffce4354d6bbeb8e0c03d7cc37118a5a5e76f7a433b4` |
| `src.zip!marker_util.qc` | 6,640 | 1999-01-09 08:02 | `a151bbaf9c71a3af23849a0b454517232aaffafe7181c279d77662058c980d22` |
| `src.zip!match.qc` | 2,515 | 1998-12-10 15:24 | `54499ab2e77294e5ff4f96ffe06a06d67f3a897f0a3c40374ccc1ef9c1b287c2` |
| `src.zip!mathutil.qc` | 890 | 1998-12-12 14:58 | `4c56a2d6e446f120a07ffcc4200136d004e0a4cc875d5fcd666019f770ad1677` |
| `src.zip!maze.qc` | 18,071 | 1999-04-26 03:43 | `06f17b6d30157a0c64e343aabf29ec21fea0565c7979c178270c4b482d65c05a` |
| `src.zip!misc.qc` | 10,496 | 1998-12-26 22:55 | `2b3966651421df443ffbf2d484c8a0f30c5d87698d0ba46e43d173bdc79f1b7b` |
| `src.zip!names.qc` | 9,174 | 1998-12-23 22:43 | `46c9e1e7c97407c203fd68223f971cc24f8ad960eba2ae4087a3327d195d2779` |
| `src.zip!observ.qc` | 3,610 | 1999-04-26 01:43 | `5526b939dcd08c5785a022503ec222811cda83e548f4a4767d75bc037d898e31` |
| `src.zip!plats.qc` | 7,966 | 1999-01-07 22:40 | `838724a6ad7bc2a7242897a1b09d853096532b6e05a4132908ea8d81ca6032c8` |
| `src.zip!player.qc` | 18,572 | 1999-01-05 22:56 | `5a4fb38b2d5db98e9bf13eaacb8a563cc39e67aa272b7a24fd4bc8ac3288a968` |
| `src.zip!progdefs.h` | 2,598 | 1999-04-26 04:01 | `99e562ac15081804245e7c7018956f2241cffa00a024a954c97183248bd00ea4` |
| `src.zip!progs.src` | 627 | 1999-04-26 01:45 | `954c7604abd2fccd6e4e1968b585a5778d54ac0963ee0aae9a2b36baaff3055e` |
| `src.zip!route_calc.qc` | 65,403 | 1999-01-09 07:28 | `aaf237e48280f6d839b8183d6b01d453748208a6700625f615be330123091c0a` |
| `src.zip!route_fields.qc` | 24,510 | 1999-01-09 07:23 | `b4f2e772b7978183709ffcf595c5c23d8b450438fdf05b3a2feae8297e80e190` |
| `src.zip!route_lookup.qc` | 22,545 | 1999-01-09 08:04 | `e9a53d8dbf037e2befdedbe0d4a2f067d81486b33e1e50f0b0be8152e9d5e0b5` |
| `src.zip!server.qc` | 716 | 1998-11-23 21:23 | `10d4f068f3d2419dff85cdefdc74af72db309c779a730caa21c459dfb19259d5` |
| `src.zip!settings.h` | 280 | 1999-04-26 01:44 | `ac18004abda3716c41b56f03f29bcac86ae5a47634fc9c91f6f9feb33afb71a3` |
| `src.zip!subs.qc` | 3,277 | 1998-12-15 18:44 | `eb49be45efadc52a58909e48105d46015d64db386946590fcc48f16f8507a396` |
| `src.zip!talk.qc` | 1,799 | 1998-12-24 14:47 | `cd58517f1e7338874ec496c07f32c707f92cb93d4ce7a75f1040d5e4095d925b` |
| `src.zip!triggers.qc` | 14,412 | 1999-01-07 22:47 | `1424641707e325585e15ba70ab66b10de52a7de2fe344adbacaffa0e9c2ebdc1` |
| `src.zip!version.qc` | 107 | 1999-04-25 23:04 | `b0e70540585f7d8d3c813315938548149591ab357c91ae2a0c5692e38690ad6a` |
| `src.zip!weapons.qc` | 34,450 | 1999-04-26 01:10 | `f2e169e42550553a13e0b352a664f5378322b0f4dfcd54470d8c6f688840aca6` |
| `src.zip!world.qc` | 13,405 | 1999-01-09 08:03 | `609d6def2e2fbf340ac649c4d7565cd9e2b9e5dc475cf04fca6bac177642af02` |
| `bots.zip` | 3,846 | 1999-04-25 23:37 | `cb3812b7c0859ff221c30f054eaf1f200abb0eed080eacb0f84f9aac5dbe8281` |
| `bots.zip!zap.bot` | 217 | 1998-05-22 02:17 | `9a1045701a984e75b4ac92090178ad92a3f3280e9a00141661b76838e199c154` |
| `bots.zip!bro.bot` | 217 | 1998-05-17 17:11 | `dd96d4668c1f2bdffd893390eb35381baedf77f64d2504ed07e74ec3a4e43174` |
| `bots.zip!corpgrin.bot` | 480 | 1998-05-17 17:11 | `2fbbd423414100175705de2f720b600483ff159e91c56b327baea068b4fab3f6` |
| `bots.zip!dizzy.bot` | 265 | 1998-05-17 17:12 | `10db4f38fe0be90e6627af00f8190a5b0a7fd2f3f8a0d78088d373f7085a6eb7` |
| `bots.zip!dragon.bot` | 325 | 1998-05-17 17:12 | `e96f9d83bdc69955d3b79e2ea590dd2f123fab2ceca34f02bebd453c04d34a7d` |
| `bots.zip!dude.bot` | 241 | 1998-05-17 17:12 | `47021f671067ae089341cb4dffecc4661edf01ecf9ea866b950b33b95f9b7928` |
| `bots.zip!fraggod.bot` | 336 | 1998-05-17 17:15 | `f777572c50c8005ebb553de4dfed3b52b7a7f617d74de527f79e1dee322e0ccf` |
| `bots.zip!genfail.bot` | 506 | 1998-05-17 17:15 | `90872e130cb13b150d30118f6350b7eb748a3c4ea869770edc32e4cd649a3188` |
| `bots.zip!girlie.bot` | 288 | 1998-05-17 17:16 | `c25db3353c0fb982ac249e3f04f9b33019a3791630026f07345e21764d4fd5f9` |
| `bots.zip!goldboy.bot` | 362 | 1998-05-17 17:16 | `bbcce805fe60b51d6055d172212425260bec4ceecb5b79c74f880f350b2626d1` |
| `bots.zip!hello.bot` | 701 | 1998-07-14 06:05 | `ceb8e41753bc5124e63979434e8a8e5cfee310a60c72efc8caf188f4aca473d7` |
| `bots.zip!killmach.bot` | 505 | 1998-05-17 17:17 | `df856a684749b5ec87ff10f117d2bd5a00845a90fab413a5e89d5fe39bb10e36` |
| `bots.zip!reptile.bot` | 313 | 1998-05-17 17:18 | `955da273b9a005974e77c91d222234f2aecddf5e879b7e5b2900e66568ecbc00` |
| `bots.zip!supman.bot` | 337 | 1998-05-17 17:18 | `1cf53d7953291ab0a9cb818b151facdfdafe4a20cae90cb0c3bbc432f7c31d29` |
| `bots.zip!thresh.bot` | 288 | 1998-05-17 17:18 | `be70d7b5f4c4443a0766e28e65cd95e5d944c337ee49c570b40fc09a293088c2` |
| `bots.zip!yoda.bot` | 277 | 1998-05-17 17:19 | `f390c25f0b1987700234a9c83360b0d4cfa908192852d73f6eea9483a59120b5` |
| `bots.zip!add2quak.bot` | 481 | 1998-05-17 17:11 | `54e39fc9fc4147eebf800acdc070d8b7077b3d0fa6e06e68f35cf50ff861459c` |
| `console1.cfg` | 1,150 | 1998-12-23 22:53 | `da988967aa60d3f280a825c4e08de458497dcf0462a82d97daae3047c644757c` |
| `console2.cfg` | 864 | 1998-11-12 06:49 | `62b90629ccd8f99bf3c0171c0720f396b3b89b559e6e4ae62a8a9ed047b5a908` |
| `frogbot.cfg` | 604 | 1998-07-14 09:13 | `9a2e6a41a0ff0c396aad54d9f7c72e4157ad0f05ee6a037c945d76667b461a93` |
| `quake.rc` | 354 | 1998-11-17 17:22 | `582bf942fa7044b7bfe3c1c8a304ac3b34bb933d29d2e4c6f6ec686bf2ca2081` |
| `readme.txt` | 7,072 | 1999-04-26 04:52 | `2eb9065d45b86f971b9c7455c823b24a2e1c991c425fa399bb459c78760cedd0` |
| `readme012c.txt` | 20,486 | 1998-10-23 05:42 | `2567bd5f34234cb6a169b109b0369732396d230906777f2a8b35bd7d95625b1b` |
| `alias.cfg` | 1,831 | 1998-12-23 21:27 | `35d686f36c9708f4c6c4fe51104038c81f7a447884598d29b336d4106e7a389d` |
| `qwprogs.dat` | 418,212 | 1999-04-26 04:11 | `20814a2b79eac383fc0bff28d5a49b5b6b7373a43247c3077640d2e20817acec` |
| `progs.dat` | 491,072 | 1999-04-26 04:10 | `3266d146ec0f285645849f519872b086e2996905dc6a8d5f5b8a93f0fb559253` |
| `frontend.cfg` | 138 | 1998-11-17 17:22 | `d4f5325cfc5a21b9a966144a1715361391c0a899f2b5b677ce1f784ad0fa4bb7` |

#### `frogbot012b.zip`

383,221 bytes, 57 entries, SHA-256 `4b464d8d1f1383cbf8e6925377cae9a0c765e7a52c315e7d3e0acfc9e41417fe`

| Path | Bytes | Date in archive | SHA-256 |
|---|---:|---|---|
| `frogbot/srcnotes.txt` | 1,993 | 1998-10-19 14:41 | `c28ca261858ed3b10c0608a9cf402fd337f702573f5ec159e30e5c64659b6275` |
| `frogbot/frontend.cfg` | 122 | 1998-10-14 19:00 | `d1ce9acd3d357b854e0227216de625e42281a1ee26b6e231b538ed1cd88e5519` |
| `frogbot/progs.dat` | 359,724 | 1998-10-19 13:41 | `6da878a6ba1dbe635f72e8a21bbe2ca2f94029a04df081e9162050482d23cb8c` |
| `frogbot/quake.rc` | 338 | 1998-10-16 15:51 | `811516cc89cb75071836ad4e7d7be0a7db68f21051635adf0b9b7aa22dbfd428` |
| `frogbot/qwprogs.dat` | 337,852 | 1998-10-19 13:42 | `7c4d3df54baddf17e3526ee644eb084aee91be0f901ddddb593b4832a7a9c90f` |
| `frogbot/readme.txt` | 20,263 | 1998-10-19 13:47 | `cdd8a2882652d1752a0ac59f4e02ce2260936aa30c6ec50a53e1c11345cee627` |
| `frogbot/frogbot.cfg` | 604 | 1998-07-14 09:13 | `9a2e6a41a0ff0c396aad54d9f7c72e4157ad0f05ee6a037c945d76667b461a93` |
| `frogbot/bots/zap.bot` | 217 | 1998-05-22 02:17 | `9a1045701a984e75b4ac92090178ad92a3f3280e9a00141661b76838e199c154` |
| `frogbot/bots/bro.bot` | 217 | 1998-05-17 17:11 | `dd96d4668c1f2bdffd893390eb35381baedf77f64d2504ed07e74ec3a4e43174` |
| `frogbot/bots/corpgrin.bot` | 480 | 1998-05-17 17:11 | `2fbbd423414100175705de2f720b600483ff159e91c56b327baea068b4fab3f6` |
| `frogbot/bots/dizzy.bot` | 265 | 1998-05-17 17:12 | `10db4f38fe0be90e6627af00f8190a5b0a7fd2f3f8a0d78088d373f7085a6eb7` |
| `frogbot/bots/dragon.bot` | 325 | 1998-05-17 17:12 | `e96f9d83bdc69955d3b79e2ea590dd2f123fab2ceca34f02bebd453c04d34a7d` |
| `frogbot/bots/dude.bot` | 241 | 1998-05-17 17:12 | `47021f671067ae089341cb4dffecc4661edf01ecf9ea866b950b33b95f9b7928` |
| `frogbot/bots/fraggod.bot` | 336 | 1998-05-17 17:15 | `f777572c50c8005ebb553de4dfed3b52b7a7f617d74de527f79e1dee322e0ccf` |
| `frogbot/bots/genfail.bot` | 506 | 1998-05-17 17:15 | `90872e130cb13b150d30118f6350b7eb748a3c4ea869770edc32e4cd649a3188` |
| `frogbot/bots/girlie.bot` | 288 | 1998-05-17 17:16 | `c25db3353c0fb982ac249e3f04f9b33019a3791630026f07345e21764d4fd5f9` |
| `frogbot/bots/goldboy.bot` | 362 | 1998-05-17 17:16 | `bbcce805fe60b51d6055d172212425260bec4ceecb5b79c74f880f350b2626d1` |
| `frogbot/bots/hello.bot` | 701 | 1998-07-14 06:05 | `ceb8e41753bc5124e63979434e8a8e5cfee310a60c72efc8caf188f4aca473d7` |
| `frogbot/bots/killmach.bot` | 505 | 1998-05-17 17:17 | `df856a684749b5ec87ff10f117d2bd5a00845a90fab413a5e89d5fe39bb10e36` |
| `frogbot/bots/reptile.bot` | 313 | 1998-05-17 17:18 | `955da273b9a005974e77c91d222234f2aecddf5e879b7e5b2900e66568ecbc00` |
| `frogbot/bots/supman.bot` | 337 | 1998-05-17 17:18 | `1cf53d7953291ab0a9cb818b151facdfdafe4a20cae90cb0c3bbc432f7c31d29` |
| `frogbot/bots/thresh.bot` | 288 | 1998-05-17 17:18 | `be70d7b5f4c4443a0766e28e65cd95e5d944c337ee49c570b40fc09a293088c2` |
| `frogbot/bots/yoda.bot` | 277 | 1998-05-17 17:19 | `f390c25f0b1987700234a9c83360b0d4cfa908192852d73f6eea9483a59120b5` |
| `frogbot/bots/add2quak.bot` | 481 | 1998-05-17 17:11 | `54e39fc9fc4147eebf800acdc070d8b7077b3d0fa6e06e68f35cf50ff861459c` |
| `frogbot/src/world.qc` | 11,514 | 1998-10-18 16:38 | `860a01d8e51d0b234009ab377546d2e1c704732639db1fb39de5eb84699aa4dd` |
| `frogbot/src/botimp.qc` | 32,056 | 1998-10-16 23:44 | `289d0a7d3cc818654c60f27c2b91a817e98fa2ef92403a13a4e13df29cf9019a` |
| `frogbot/src/botphys.qc` | 9,312 | 1998-10-18 16:38 | `c498d75071a68730d0e63efd9cad845509b4aba7bcd1f5376aa4d3e4bf288553` |
| `frogbot/src/botthink.qc` | 5,941 | 1998-10-17 01:53 | `bd7944785ce090960e5030a65142d3bf364a01fe5e67e46e3f2dba04f1eb8d8b` |
| `frogbot/src/botutil.qc` | 9,943 | 1998-10-17 03:54 | `ee4685d4da5274db8c6edb9e043f86af5c99ca9fbc603e3c48126dea29314ccb` |
| `frogbot/src/buttons.qc` | 3,413 | 1998-10-14 16:45 | `26a9e0b6e85734863bf711005dca8a33d8fca6c978d3281cf0e527a0da94fa14` |
| `frogbot/src/client.qc` | 42,203 | 1998-10-17 03:16 | `b10bc3644da2bf9789c7f55a83a26b412ab471bc437bfc4749fd3692a6caa085` |
| `frogbot/src/combat.qc` | 6,422 | 1998-10-14 21:07 | `54bd51dac1e33886571b86c108932e5ff895c76cc977e3b4971b131b54158018` |
| `frogbot/src/defs.qc` | 49,803 | 1998-10-19 13:44 | `93e221a55de91959bbbe7125b34877f903eedbbafbca3348487684646a449a45` |
| `frogbot/src/doors.qc` | 16,218 | 1998-10-14 16:43 | `96360dd4c2b053d3492afdfa7bce6d47c7f398fbea31bb5cf2a3cf5b2a0be40d` |
| `frogbot/src/hook.qc` | 17,095 | 1998-10-14 16:57 | `99566a68d086fcbd45ce32ca91f8b119e03505519ea6aee50910dddb15095724` |
| `frogbot/src/items.qc` | 42,969 | 1998-10-19 13:18 | `0eb82d291863f1917f19417992b488acdad59e2b405d0a37e402f1d78b086e20` |
| `frogbot/src/kascam.qc` | 24,448 | 1998-10-16 01:33 | `d0d228be0ff7682f79f110b71526d6ba94d6c87061a667ff90534e2e4501d006` |
| `frogbot/src/lists.qc` | 8,738 | 1998-10-15 23:10 | `1048e963ece72186e4b6c8a0c6bffa6870ff034b1d061a7211b087e591bdf0f0` |
| `frogbot/src/map_dm4.qc` | 6,571 | 1998-10-18 01:28 | `d5ac03553cf7bf0514211cb086b6ef560ca0611cbf7f2792e31066e61ca8d687` |
| `frogbot/src/map_dm6.qc` | 9,446 | 1998-10-17 01:27 | `cb5ca2d4be0b19e40efa419aaa47a1dab6580a8acc09122ad2df2872940a8457` |
| `frogbot/src/map_ztndm3.qc` | 8,460 | 1998-10-16 03:01 | `3d31021ff434b15336bd7f2a3a75fc3e49012a6a447a26a443d8e3d878ef41b0` |
| `frogbot/src/marker.qc` | 62,721 | 1998-10-19 13:36 | `911cc8518a59b7c148c4f1f3d8ee31d2d5b682bd8f09f855e93c3d0e9a58c2b5` |
| `frogbot/src/match.qc` | 2,539 | 1998-10-15 11:11 | `1609fcd0b5e932940406d696773861c9ce1723789985c1f437cee276f410a7e2` |
| `frogbot/src/mathutil.qc` | 874 | 1998-07-06 04:36 | `d6f69354fb8760b194da008a8e5d1618bfcc62b72886b968e44a298e9cdb6763` |
| `frogbot/src/misc.qc` | 10,249 | 1998-10-14 16:59 | `55f34f3da120442437dd97aa4351e4651a32e3837409ac18d2e39a8bffccb304` |
| `frogbot/src/names.qc` | 10,053 | 1998-10-16 14:26 | `b5e6af4e71a047d0aae37b6157c327ce2c500bffafb0b8bc8caadfc136b1b8c4` |
| `frogbot/src/observ.qc` | 3,436 | 1998-10-14 18:27 | `ba3b5584c58310f56612611f9b3dabcf1d860c5f8a8293f3a7d3d43418e7d1a0` |
| `frogbot/src/plats.qc` | 7,202 | 1998-10-14 16:48 | `e87678ce2ad33bf65036b54e806141e7996fb913413433e647babf37b3db736a` |
| `frogbot/src/player.qc` | 18,681 | 1998-10-14 16:41 | `bdb6e4d22c081d509bde951205ea6904407c5dff4b2c4bcecac0178d273f9f57` |
| `frogbot/src/preprogs.src` | 442 | 1998-10-19 13:45 | `618b4259dc181bae1c0c2b0828aeff66ed0bfe9fb9bb46867b1f05faacd22268` |
| `frogbot/src/server.qc` | 636 | 1998-06-29 19:11 | `8fa4a2822dff9368ef15ba994b30552782b9ee9439745e676a0886cdd01064b8` |
| `frogbot/src/subs.qc` | 3,215 | 1998-07-09 11:24 | `b8cb785eacfaa4e659e9dfd97ce5de4005f87443a6ecff55c14eb0c244ca975a` |
| `frogbot/src/teamplay.qc` | 17,121 | 1998-07-14 20:58 | `4121d96b2606ca34b195168fb44e0d5e1959103db17db42552a9f9f0d46b515c` |
| `frogbot/src/triggers.qc` | 12,509 | 1998-10-15 11:06 | `dab02da7fa13d2d743f7d667836262f4cb6782c49778b9c6f6be4f3646bb3161` |
| `frogbot/src/version.qc` | 51 | 1998-10-19 13:22 | `ba7d7dbdecd87e8f9cdbd26c2247adc28f932076a663263452992ec84fc7f668` |
| `frogbot/src/weapons.qc` | 32,766 | 1998-10-14 18:34 | `7dc1362db14c4d9ce779be6962a3eeb906aa4ec90f00a97bfb6a4df34f661b1b` |
| `frogbot/src/botai.qc` | 53,722 | 1998-10-19 13:40 | `1723066cc6c68dee07fbb0db09be2b8633050e01c800cdf8e5e714048446cbfe` |

#### `frogphys00.zip`

125,778 bytes, 23 entries, SHA-256 `f123b9856465040232b71ff2c1ed711a96e4589512453a4b7ee4fbf215bb837e`

| Path | Bytes | Date in archive | SHA-256 |
|---|---:|---|---|
| `botimp.qc` | 3,785 | 1998-01-07 19:40 | `06748728d6b30cf1d95b175db7f00c455fc4af9c2c3d4df5119dc8e3a4b8dc6a` |
| `weapons.qc` | 23,182 | 1998-01-07 06:49 | `422f9e4a45d2514ec7df24a6b3922513c9a6d1ef0ef165716fb9923732b90c4f` |
| `triggers.qc` | 12,322 | 1998-01-07 07:02 | `a465c37cb8ab8c06ae707a27f985d05c4f480ffe5a1dda0f510cf8c60efd53cf` |
| `subs.qc` | 4,735 | 1998-01-07 06:16 | `5f895756e4a008f4499387997063a203c94f0c749043bc0519c2672bd99957db` |
| `server.qc` | 2,165 | 1998-01-07 06:19 | `fc2f39d34297c7ecb77861af518fee720ba99297c8cdd9f006578b04ee7efc57` |
| `player.qc` | 17,554 | 1996-09-26 10:15 | `659665c41b4cc226055e037fc9d2b89f9ad3836a2c9a7517e1655ad18338b380` |
| `plats.qc` | 7,888 | 1998-01-07 06:46 | `32458f1bb65e137dc1b36ef51a3118b143cb415942c571a421edc66dab01524b` |
| `Pak0.pak` | 194,913 | 1998-01-07 22:47 | `b27883428ef860ab3fbefed6bb7c6d77c6d1004134d8edb89d8407f82b4663c5` |
| `misc.qc` | 15,088 | 1996-09-26 10:15 | `4e0d19a0d6016645fbf79a4ffd1aca334cdfeb6c6c327617cbcfbb0b336d9e20` |
| `mathutil.qc` | 2,424 | 1998-01-07 15:29 | `c62d7f271353a92f7713e28fa3551cf7f8bd52f5affd24164f6ce6978031ec9e` |
| `lists.qc` | 1,235 | 1998-01-07 22:36 | `c36f326637b43f375dbdf8fb8a9de71fcfd386d4724be48f98b69ea78d564449` |
| `items.qc` | 25,924 | 1998-01-07 06:35 | `90fbe1a4eed8942eb3cd31acad99ed4bb57e8391fd71ee714e1233f0ffaf0c6d` |
| `frogphys00.txt` | 8,175 | 1998-01-07 22:58 | `e0b8e071df081245bccbd58c64207648c94762b6fc3c355f07a76c5b44095e9e` |
| `frogphys.qcp` | 502 | 1998-01-07 06:20 | `eb44d3819fdbcf77cd793f958f011420288b332ff0532a1a5b1f04e2ec7aeeee` |
| `doors.qc` | 15,564 | 1998-01-07 06:46 | `588383c4c36177cd556ae0f989f5cd753ba92690e902a3a3351eb706cbbe76d6` |
| `defs.qc` | 17,228 | 1998-01-07 18:20 | `cae1203b29a7be02d2fc0960c76516d09d04b535c139c116b068298f3f707039` |
| `config.cfg` | 3,363 | 1998-01-07 22:51 | `c32c28b592db92c30c963938feb7b1684ad4c5e8b217ec72c37c756511d1c8bc` |
| `combat.qc` | 5,393 | 1998-01-07 06:58 | `dd3b949dee152c683eccc11e43c5018b77b7c1cd51fb2b38bfdaa18b6893f6ef` |
| `client.qc` | 26,131 | 1998-01-07 18:02 | `b936b4a53d8acb546c51e047f4edfb03a5cc106ca2bb843068bd9ef0808cc056` |
| `buttons.qc` | 2,914 | 1998-01-07 06:51 | `cc04ac40de1011da16f135d22299eaed36ce6eef8ad8ea28864ac7d2c35f161e` |
| `botthink.qc` | 1,920 | 1998-01-07 17:07 | `b11824fb3b0a007e0f7470f9354dd8802cfcdde85400de18c2a90ea5e1215ba6` |
| `botphys.qc` | 8,951 | 1998-01-05 15:13 | `0822506e5a7bfd276bc28af11eb8bdfb67cd8e840d2710b967b0fe84de49011c` |
| `world.qc` | 12,058 | 1998-01-07 15:29 | `7d6e5b0c3b36b38bd878d1676d1cd0382fa42efe630553666855b7a9c551dbaf` |

#### `frogphys001.zip`

125,824 bytes, 24 entries, SHA-256 `9cf5be1cf5c5ed0dba007f9086b7f9e4339ef703ef9dff0b8f1a34d4522ad4b1`

| Path | Bytes | Date in archive | SHA-256 |
|---|---:|---|---|
| `botimp.qc` | 3,785 | 1998-01-07 19:40 | `06748728d6b30cf1d95b175db7f00c455fc4af9c2c3d4df5119dc8e3a4b8dc6a` |
| `weapons.qc` | 23,182 | 1998-01-07 06:49 | `422f9e4a45d2514ec7df24a6b3922513c9a6d1ef0ef165716fb9923732b90c4f` |
| `triggers.qc` | 12,322 | 1998-01-07 07:02 | `a465c37cb8ab8c06ae707a27f985d05c4f480ffe5a1dda0f510cf8c60efd53cf` |
| `subs.qc` | 4,735 | 1998-01-07 06:16 | `5f895756e4a008f4499387997063a203c94f0c749043bc0519c2672bd99957db` |
| `server.qc` | 2,165 | 1998-01-07 06:19 | `fc2f39d34297c7ecb77861af518fee720ba99297c8cdd9f006578b04ee7efc57` |
| `progs.dat` | 193,552 | 1998-01-09 00:16 | `d375020e2f951b9374f64607541720afcd2a409fa22898510eb05329990aa7fc` |
| `player.qc` | 17,554 | 1996-09-26 10:15 | `659665c41b4cc226055e037fc9d2b89f9ad3836a2c9a7517e1655ad18338b380` |
| `plats.qc` | 7,888 | 1998-01-07 06:46 | `32458f1bb65e137dc1b36ef51a3118b143cb415942c571a421edc66dab01524b` |
| `Pak0.pak` | 1,261 | 1998-01-08 22:45 | `6e8863af646abbbfd8552f244580d291faa444860b2958c18e35e630d750f95d` |
| `misc.qc` | 15,088 | 1996-09-26 10:15 | `4e0d19a0d6016645fbf79a4ffd1aca334cdfeb6c6c327617cbcfbb0b336d9e20` |
| `mathutil.qc` | 2,424 | 1998-01-07 15:29 | `c62d7f271353a92f7713e28fa3551cf7f8bd52f5affd24164f6ce6978031ec9e` |
| `lists.qc` | 1,235 | 1998-01-07 22:36 | `c36f326637b43f375dbdf8fb8a9de71fcfd386d4724be48f98b69ea78d564449` |
| `items.qc` | 25,924 | 1998-01-07 06:35 | `90fbe1a4eed8942eb3cd31acad99ed4bb57e8391fd71ee714e1233f0ffaf0c6d` |
| `frogphys00.txt` | 8,175 | 1998-01-07 22:58 | `e0b8e071df081245bccbd58c64207648c94762b6fc3c355f07a76c5b44095e9e` |
| `frogphys.qcp` | 502 | 1998-01-07 06:20 | `eb44d3819fdbcf77cd793f958f011420288b332ff0532a1a5b1f04e2ec7aeeee` |
| `doors.qc` | 15,564 | 1998-01-07 06:46 | `588383c4c36177cd556ae0f989f5cd753ba92690e902a3a3351eb706cbbe76d6` |
| `defs.qc` | 17,228 | 1998-01-07 18:20 | `cae1203b29a7be02d2fc0960c76516d09d04b535c139c116b068298f3f707039` |
| `config.cfg` | 3,363 | 1998-01-09 00:24 | `c32c28b592db92c30c963938feb7b1684ad4c5e8b217ec72c37c756511d1c8bc` |
| `combat.qc` | 5,393 | 1998-01-07 06:58 | `dd3b949dee152c683eccc11e43c5018b77b7c1cd51fb2b38bfdaa18b6893f6ef` |
| `client.qc` | 26,131 | 1998-01-07 18:02 | `b936b4a53d8acb546c51e047f4edfb03a5cc106ca2bb843068bd9ef0808cc056` |
| `buttons.qc` | 2,914 | 1998-01-07 06:51 | `cc04ac40de1011da16f135d22299eaed36ce6eef8ad8ea28864ac7d2c35f161e` |
| `botthink.qc` | 1,920 | 1998-01-07 17:07 | `b11824fb3b0a007e0f7470f9354dd8802cfcdde85400de18c2a90ea5e1215ba6` |
| `botphys.qc` | 8,966 | 1998-01-09 00:16 | `db8d17875ef601792e83d68a43de21c1991aae3c3ea02dcd9e9ca666dd7dddde` |
| `world.qc` | 12,058 | 1998-01-07 15:29 | `7d6e5b0c3b36b38bd878d1676d1cd0382fa42efe630553666855b7a9c551dbaf` |
