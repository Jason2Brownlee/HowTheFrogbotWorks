# Lineage of the Frogbot source: Field's code, id's code and third-party code

[Research guide](README.md) · [Code inventory](code_inventory.md) · [Data](lineage.json) · [Tool](../tools/lineage.py) · [Sources](sources.md) · [Claims](claims.md)

Task `lineage` (Separate Field's code from id's QuakeC), 18–19 December 2026. The version studied is defined once in [section 2](#2-the-version-studied). Everything here is a measurement of the stored source; nothing was compiled or run.

## 1. Findings

1. **About three quarters of the bot's per-frame code is Field's.** Of the 29,201 code tokens in the 209 functions on a bot's frame path in the QUAKE build, 74% are Field's, 22% are id Software's text that survives in order, and 4% sit in lines Field marks as Zoid's CTF code. The QUAKEWORLD build gives 73%, 23% and 4% over 208 functions and 28,735 tokens. Counting id text only in functions classed unchanged or modified moves id's share down to 17–18% and Field's up to 78–79%, so Field's share lies between about 73% and 79%. ([§6](#6-how-much-of-the-frame-path-is-fields), C16)
2. **Filenames would mislead.** Half the frame path by size (116 functions, about 14,900 tokens) lives in id-named files such as `client.qc`, `items.qc` and `weapons.qc`, but only 43–45% of that half is id's surviving text. 39 frame-path functions in id-named files have no id counterpart at all: the 26 goal functions in `items.qc` that score each item for the bot (`goal_NULL` to `goal_rune`), the `lose_artifact_*` timers, `goal_client` and `goal_client6` in `client.qc`, and the builtin wrappers in `defs.qc`. Every function in Field's own files (`botai.qc`, `botphys.qc`, `botthink.qc`, `marker.qc` and the rest) is new. ([§6](#6-how-much-of-the-frame-path-is-fields), [§7](#7-file-classes))
3. **Field's per-frame decision code is wholly his.** Every function named in project assumption A1 that is on the frame path (`FrameAI`, `UpdateGoal`, `EvalPath`, `BestLook`, `SetFireButton`, `VelocityForArrow`, `AvoidHazards`, `FrogbotPostPhysics`) is new, and `SetAttribs`, `LoadMarkers` and `TravelTime` (spawn and load stages) are new too. The id code on the frame path is the game's own machinery that every player runs: damage (`T_Damage`, `T_RadiusDamage`), weapons (`W_Attack`, `W_FireLightning`, `launch_spike`), items, doors, triggers, death and the player animation frames. Field changed most of it. Only 12 frame-path functions (QUAKE) or 15 (QUAKEWORLD) are token-identical to id's, almost all animation frames such as `player_axe1` and helpers such as `crandom`. ([§8](#8-frame-path-functions))
4. **Both builds start from id's QuakeC 1.06, with QuakeWorld code merged into the shared text.** Frogbot Physics 0.00 (January 1998), Field's first released code, ships id's 1.06 `player.qc` and `misc.qc` byte for byte. The 0.12c source carries changes that id made between 1.01 and 1.06 (the backpack message in `BackpackTouch`, the telefrag check in `SelectSpawnPoint`, `CycleWeaponReverseCommand`, the shootable secret door in `func_door_secret`) and none of 1.01's text where they differ. But the shared code that both builds compile also carries QuakeWorld-only code: the deathmatch 4 rules in `W_FireAxe` and `W_FireLightning` (`weapons.qc` lines 101 and 493–497), `LightningHit`, `respawn` and QuakeWorld's `server.qc` monster stubs. So neither build is a clean modification of one id base. The QUAKE build is 1.06 plus QuakeWorld code; the QUAKEWORLD build is the same shared text plus a few QuakeWorld-only branches. ([§3](#3-which-id-code-each-build-starts-from), C17, C18)
5. **Which QuakeWorld progs Field used is not identifiable.** The only QuakeWorld QuakeC available is id's undated GPL release of December 1999. Field's 0.11 added the QuakeWorld version in 1998, so he may have worked from an earlier QuakeWorld progs that is not in hand. The QuakeWorld-derived functions match the GPL release closely (`respawn` 0.86, `LightningHit` 0.81, `CopyToBodyQue` 0.76 similarity), which is consistent with either. ([§3](#3-which-id-code-each-build-starts-from))
6. **Third-party code on the frame path is small and attributed only by Field's markers.** Six frame-path functions sit wholly inside Field's `// CTF ->` blocks (the rune code `DropRune` and `Do_DropRune`, `SetWeapon`, the rune sounds `RegenerationSound` and `HasteSound`, and the hook frame `player_chain1`), and 8 more contain marked lines. `goal_rune` sits inside a CTF block but is Field's bot code, because it sets `goal_desire`, which only Field's AI reads (`botai.qc` line 175). Zoid's CTF source is not in hand, so the split between Zoid's and Field's text inside the markers is untested. KasCam, the hook and the observer code are not on the frame path. ([§9](#9-third-party-code))
7. **Builtin wrappers are Field's.** `sound`, `remove`, `sprint`, `bprint`, `stuffcmd` and `centerprint` are QuakeC functions in Field's `defs.qc` that call the renamed builtins (`sound_apply` and so on); id declares the same names as builtins. They are classed new. *Correction by the Chapter 9 core (19 December 2026): the `centerprint` wrapper is inside a comment in 0.12c (`defs.qc` 1239–1246) and is not compiled, and `sound` is defined in `botai.qc` 94–99, not `defs.qc`; lineage.json lists exactly `remove`, `stuffcmd`, `sprint`, `bprint` and `sound` as wrappers.* Because id's functions call `remove(self)` and Field's wrapper takes no argument, many of id's functions differ only in those calls; the data flag them `wrapper_only` (for example `SUB_Remove`, `DelayThink` and the monster stubs).

## 2. The version studied

The book studies **Frogbot 0.12c**, the archive `frogbot012c.zip` (384,238 bytes, SHA-256 `f2cc4c5a8ed8eccfa04d5a7e55f03c7d7c03d6bdfe181821cdf44dcdc54a8325`; source L02), whose `readme.txt` is dated 23 October 1998. It is byte-identical to `bin/frogbot012c.zip` in Jason's Quake Bot Archive. Its source is stored unchanged in [`workflow/code/0.12c/`](../code/0.12c/). From here on, in the records and in the book, *the Frogbot* means this release. Any other release is named with its version (0.13, Frogbot Physics 0.00 and so on).

Of the shipped builds, this record covers two: `QUAKE` (NetQuake, `progs.dat`) and `QUAKEWORLD` (`qwprogs.dat`). `MANUAL`, the waypoint-editing build, is out of scope.

## 3. Which id code each build starts from

### Bases compared

| Base | What it is | Where it came from | Licence | Stored |
|---|---|---|---|---|
| id QuakeC 1.06 (L05) | `progs106.zip`, 38 entries, 36 `.qc` files dated 26 September 1996 (`client.qc` 29 September, `weapons.qc` 30 September) | Attached by Jason to this chat; SHA-256 `73fed47f2a1cc1f70acd29e72ed0b7304d2aef819275b3cd86de4c59adb855ef`; where he obtained it is not recorded | none in the archive; not part of id's 1999 GPL release | no |
| id QuakeC 1.01, GPL (L08) | `qcc/v101qc/` in `github.com/id-Software/Quake-Tools`, commit `c0d1b91c` | retrieved 18 December 2026 | GPL (repository `COPYING`) | no; used only to tell 1.01 from 1.06 |
| id QuakeWorld QuakeC, GPL (L09) | `qw-qc/` in `github.com/id-Software/Quake`, commit `bf4ac424`; token-identical to that repository's `QW/progs/` and to Jason's `qw-qc.tar.gz` | retrieved 18 December 2026 | GPL version 2 or later (file headers) | yes, [`workflow/code/id_qw/`](../code/id_qw/) |

id's December 1999 GPL release covers QuakeC 1.01, not 1.06. Field's 1998 readme says only "The original QuakeC source is Copyright 1996, id software."

### Evidence for 1.06 rather than 1.01

- **Physics 0.00 ships id's files.** `frogphys00.zip` (L04) contains `player.qc` and `misc.qc` whose SHA-256 digests equal those of the same files in `progs106.zip`, with the same size and date (26 September 1996). Its readme lists "Credits : id software".
- **1.06 changes present in 0.12c.** Where 1.01 and 1.06 differ, the 0.12c source has the 1.06 text: the itemized backpack message (`local float acount`, `items.qc` `BackpackTouch`, line 1590), the occupied-spawn check (`pcount`, `client.qc` `SelectSpawnPoint`, lines 509–520), `CycleWeaponReverseCommand` (`weapons.qc` line 1417, called from `client.qc` line 1139), `self.th_die = fd_secret_use` (`doors.qc` `func_door_secret`, line 715) and 100 rather than 200 as the ammo limit test in `ammo_touch`. 1.01's obituary line "checks if his weapon is loaded" is absent.
- **A similarity vote is inconclusive.** Over the 17 Frogbot functions whose id versions differ between 1.01 and 1.06, 9 are closer to 1.06 and 8 to 1.01. Field rewrote most of them, so whole-function similarity cannot separate two close versions. The feature test above decides.

QuakeWorld's progs also contain the 1.06 changes, so this evidence says the base is 1.06-era id code, NetQuake or QuakeWorld. The Physics 0.00 digests show that Field's NetQuake work started from the 1.06 files themselves.

### QuakeWorld code in the shared text

Each Frogbot function was compared with the same-named function in both id bases. Among the functions present in both bases with different id text:

| Build | Closer to 1.06 | Closer to QuakeWorld | Same distance | On the frame path: 1.06 / QW / same |
|---|---:|---:|---:|---|
| QUAKE | 50 | 50 | 230 | 23 / 6 / 37 |
| QUAKEWORLD | 29 | 71 | 230 | 13 / 15 / 37 |

The QUAKE build compiles QuakeWorld-only code: the deathmatch 4 axe and discharge rules (`weapons.qc` `W_FireAxe` line 101, `W_FireLightning` lines 493–497, `client.qc` `ClientObituary` line 1710 "selfwater"), a `LightningHit` derived from QuakeWorld's, `respawn` (0.86 similarity to QuakeWorld, 0.43 to 1.06) and `server.qc`, which is QuakeWorld's monster-removal file (94% of its tokens) and has no 1.06 counterpart. The QUAKEWORLD build in turn has functions closer to 1.06 than to QuakeWorld (`VelocityForDamage`, `PlayerDie`, `DeathSound`, `SUB_CalcMove`). The preprocessor branches do not separate a NetQuake base from a QuakeWorld base: they wrap engine differences (builtins, `checkbottom`, `particle`, physics constants) and the build-specific extras.

**Base of each build, stated precisely.** QUAKE: id's QuakeC 1.06, identified by file digests and 1.06-only changes, with QuakeWorld code merged into the shared files. QUAKEWORLD: the same shared text, whose id-derived part is a blend of 1.06 and QuakeWorld progs, plus QuakeWorld-only branches. The QuakeWorld progs version Field used is unidentified; the comparison uses id's 1999 GPL release, the only one available.

## 4. Method and tool

The tool is [`workflow/tools/lineage.py`](../tools/lineage.py) (Python standard library). Command, from the project root, with 1.06 and 1.01 unpacked outside the project:

```sh
python3 workflow/tools/lineage.py --q106 /path/to/progs106 --q101 /path/to/Quake-Tools/qcc/v101qc --qw workflow/code/id_qw --out workflow/research/lineage.json
```

1. **Preprocessor.** `preqcc` directives in the stored source are only `#define`, `#ifdef` and `#endif` (no `#else` or `#ifndef`, and no block nested inside another); `defs.qc` line 1 defines `QUAKE`. The tool resolves them with `{QUAKE}` and with `{QUAKEWORLD}`, `MANUAL` undefined, and blanks excluded lines so locators stay those of the stored files. Of 20,129 non-blank stored lines, the QUAKE build compiles 17,174 and the QUAKEWORLD build 16,197. The files in `preprogs.src` are compiled in its order; the 1.06 `progs.src` and QuakeWorld `progs.src` give the base file lists.
2. **Parsing.** Function definitions `type(args) name = [frame] { … };` are parsed from the resolved text. Builtin declarations (`= #n`) are recorded as builtins. All 749 inventory rows matched a parsed definition in their builds (none unmatched).
3. **Tokens.** Comments and whitespace are removed and each definition is cut into tokens (identifiers, numbers, strings, `$frame` names, operators). Layout and comment changes never count as code changes.
4. **Matching and similarity.** Each function is matched to the same-named id function and compared with `difflib.SequenceMatcher` (`autojunk` off). Similarity is its ratio, 2M/T, where M is the number of tokens in matching blocks and T the two lengths summed. Order of matching: same name in the build's own base and in the other base (the closer wins); a stem after removing `_apply`, `_create` or `_` (Field's renames, such as `PlayerPreThink_apply`); any id body with similarity ≥ 0.7 when both have ≥ 40 tokens.
5. **Classes.** *unchanged*: token-identical. *modified*: similarity ≥ 0.5, or a renamed or moved id body (≥ 0.7). *replaced*: an id function of the same name or stem exists but similarity < 0.5. *new*: no id counterpart, including the builtin wrappers. *third-party*: the inventory's KasCam, hook, observer or CTF flag (file headers and Field's `// CTF ->` and `// KasCam ->` markers) and no id function of the same name with similarity ≥ 0.5. Each row also keeps `class_vs_own_base_only`, the class from the build's own base alone.
6. **Attribution.** For each function, id's tokens are the matched tokens of its id counterpart; tokens in CTF- or KasCam-marked lines that are not id's are third-party; the rest are Field's.
7. **Files.** Each file's resolved tokens are compared with the same-named id file (own base, else the other). Classes: new (no id file), third-party (`kascam.qc`, `hook.qc`, `observ.qc`, `teamplay.qc`), unchanged (identical), modified (≥ 50% of its tokens are id's surviving text), replaced (< 50%).
8. **Frame path.** A function is on the frame path when its inventory path label for that build starts with F ([code_inventory.md §6](code_inventory.md#6-path-build-and-third-party-flags)). The union over both builds is 211 functions (`CopyToBodyQue` has a separate definition per build, so the inventory's 212 rows give 211 names).

**Limits.** Similarity is a measure of shared token order, not of authorship. `SequenceMatcher` also matches common short runs (`self . x = …`) by chance, so id's share in replaced functions is an upper estimate; the lower bound in [§6](#6-how-much-of-the-frame-path-is-fields) counts id tokens only in unchanged and modified functions. The 0.5 and 0.7 thresholds are conventions, and the per-function similarity is in the data so a reader can apply another. Third-party attribution rests on Field's markers, not a diff. Frame-path labels over-include, as the inventory notes.

## 5. Spot checks by hand

- `door_use` (`doors.qc` 127–152) has 0.24 similarity to id's `door_use` but 0.75 to id's `door_fire`: Field moved `door_fire`'s body into `door_use`. Classed modified, flag `moved-from:door_fire`.
- `PlayerPreThink_apply` (`client.qc` 815–1062) and `PlayerPostThink_apply` (1105–1413) contain about 90 and 110 tokens of id's `PlayerPreThink` and `PlayerPostThink` inside functions of 1,000 to 1,200 tokens; Field's `PlayerPreThink` and `PlayerPostThink` are short dispatchers. Classed replaced.
- `server.qc` in both builds is QuakeWorld's monster stubs with `remove(self)` changed to Field's `remove()`.
- `StartFrame` (`world.qc` 234–290) keeps little of id's (0.31 similarity): Field's version drives the whole bot frame.

## 6. How much of the frame path is Field's

Tokens are counted after removing comments and whitespace. Lines are the function's stored line span.

| Measure | QUAKE build | QUAKEWORLD build |
|---|---:|---:|
| Frame-path functions | 209 | 208 |
| Tokens | 29,201 | 28,735 |
| Lines | 7,080 | 7,050 |
| id's surviving tokens | 6,479 (22.2%) | 6,579 (22.9%) |
| … of which in unchanged or modified functions | 4,935 (16.9%) | 5,103 (17.8%) |
| Third-party tokens (CTF-marked) | 1,084 (3.7%) | 1,084 (3.8%) |
| Field's tokens | 21,638 (74.1%) | 21,072 (73.3%) |
| Field's tokens if id counts only in unchanged or modified functions | 23,182 (79.4%) | 22,548 (78.5%) |

| Class on the frame path | QUAKE functions | tokens | lines | QUAKEWORLD functions | tokens | lines |
|---|---:|---:|---:|---:|---:|---:|
| unchanged | 12 | 179 | 19 | 15 | 253 | 49 |
| modified | 44 | 6,375 | 1,539 | 43 | 6,386 | 1,491 |
| replaced | 15 | 6,157 | 1,619 | 13 | 5,924 | 1,592 |
| new | 132 | 15,977 | 3,798 | 131 | 15,659 | 3,813 |
| third-party | 6 | 513 | 105 | 6 | 513 | 105 |

Whole builds, for comparison: QUAKE 684 functions, 84,151 tokens, 68% Field's, 22% id's, 10% third-party (KasCam is NetQuake-only); QUAKEWORLD 668 functions, 78,767 tokens, 72% Field's, 23% id's, 5% third-party.

Six frame-path functions change class between builds because their preprocessed text or closest base differs: `CopyToBodyQue`, `FireBullets`, `LightningHit`, `GibPlayer`, `player_rocket1` and `player_shot1`.

## 7. File classes

"id share" is the fraction of the file's resolved tokens that are id's surviving text.

| File | QUAKE class | id share, QUAKE | QUAKEWORLD class | id share, QUAKEWORLD | Compared with |
|---|---|---:|---|---:|---|
| `defs.qc` | replaced | 27% | replaced | 28% | 1.06 `defs.qc`, QW `defs.qc` |
| `kascam.qc` | third-party | – | not compiled (7 tokens) | – | no id file of this name |
| `teamplay.qc` | third-party | – | third-party | – | no id file of this name |
| `subs.qc` | modified | 87% | modified | 83% | 1.06 `subs.qc`, QW `subs.qc` |
| `combat.qc` | replaced | 48% | modified | 51% | 1.06 `combat.qc`, QW `combat.qc` |
| `items.qc` | replaced | 44% | replaced | 48% | 1.06 `items.qc`, QW `items.qc` |
| `observ.qc` | third-party | – | third-party | – | no id file of this name |
| `weapons.qc` | modified | 52% | replaced | 42% | 1.06 `weapons.qc`, QW `weapons.qc` |
| `world.qc` | modified | 51% | modified | 72% | 1.06 `world.qc`, QW `world.qc` |
| `version.qc` | new | – | new | – | no id file of this name |
| `client.qc` | replaced | 31% | replaced | 38% | 1.06 `client.qc`, QW `client.qc` |
| `player.qc` | modified | 79% | modified | 82% | 1.06 `player.qc`, QW `player.qc` |
| `doors.qc` | modified | 65% | modified | 65% | 1.06 `doors.qc`, QW `doors.qc` |
| `buttons.qc` | modified | 70% | modified | 70% | 1.06 `buttons.qc`, QW `buttons.qc` |
| `triggers.qc` | modified | 69% | modified | 69% | 1.06 `triggers.qc`, QW `triggers.qc` |
| `plats.qc` | modified | 74% | modified | 75% | 1.06 `plats.qc`, QW `plats.qc` |
| `misc.qc` | modified | 75% | modified | 90% | 1.06 `misc.qc`, QW `misc.qc` |
| `hook.qc` | third-party | – | third-party | – | no id file of this name |
| `server.qc` | modified | 94% | modified | 94% | QW `server.qc` |
| `mathutil.qc` | new | – | not compiled | – | no id file of this name |
| `lists.qc` | new | – | new | – | no id file of this name |
| `botutil.qc` | new | – | new | – | no id file of this name |
| `botphys.qc` | new | – | new | – | no id file of this name |
| `botthink.qc` | new | – | new | – | no id file of this name |
| `botai.qc` | new | – | new | – | no id file of this name |
| `marker.qc` | new | – | new | – | no id file of this name |
| `names.qc` | new | – | new | – | no id file of this name |
| `botimp.qc` | new | – | new | – | no id file of this name |
| `match.qc` | new | – | new | – | no id file of this name |
| `map_dm6.qc` | new | – | new | – | no id file of this name |
| `map_dm4.qc` | new | – | new | – | no id file of this name |
| `map_ztndm3.qc` | new | – | new | – | no id file of this name |


The 1.06 base has 2,025 functions; 1,685 are not reused by the QUAKE build, mostly the monster files that the Frogbot does not compile (`ai.qc`, `fight.qc`, `monsters.qc` and the 15 monster files). The QuakeWorld base has 413; 76 are not reused (lists in [lineage.json](lineage.json), `base_functions_not_reused`).

## 8. Frame-path functions

Every function on the frame path of either build. Each build cell gives the class, the id function it was diffed against (1.06 or QW base) and the similarity. "not compiled" means the function does not exist in that build. Path labels are from the inventory (F frame, E engine callback, C connect or housekeeping, L load, H human only, X unreached).

| File | Function | Lines | Path Q/QW | QUAKE build | QUAKEWORLD build | Notes |
|---|---|---|---|---|---|---|
| `defs.qc` | `stuffcmd` | 1183–1187 | F/F | new (builtin wrapper) | new (builtin wrapper) |  |
| `defs.qc` | `sprint` | 1297–1316 | F/F | new (builtin wrapper) | new (builtin wrapper) |  |
| `defs.qc` | `bprint` | 1318–1328 | F/F | new (builtin wrapper) | new (builtin wrapper) |  |
| `subs.qc` | `SUB_CalcMove` | 46–78 | F/F | modified: 1.06 `SUB_CalcMove` 0.81 | modified: 1.06 `SUB_CalcMove` 0.81 |  |
| `subs.qc` | `SUB_UseTargets` | 118–153 | F/F | modified: 1.06 `SUB_UseTargets` 0.52 | modified: QW `SUB_UseTargets` 0.52 |  |
| `combat.qc` | `CanDamage` | 14–33 | F/F | modified: 1.06 `CanDamage` 0.68 | modified: QW `CanDamage` 0.68 |  |
| `combat.qc` | `TeamArmorDam` | 43–51 | F/F | new | new |  |
| `combat.qc` | `T_Damage` | 61–239 | F/F | replaced: QW `T_Damage` 0.47 | replaced: QW `T_Damage` 0.48 |  |
| `combat.qc` | `T_RadiusDamage` | 247–300 | F/F | replaced: 1.06 `T_RadiusDamage` 0.41 | replaced: 1.06 `T_RadiusDamage` 0.41 |  |
| `items.qc` | `goal_NULL` | 50–53 | F/F | new | new |  |
| `items.qc` | `goal_health0` | 138–141 | F/F | new | new |  |
| `items.qc` | `goal_health2` | 143–146 | F/F | new | new |  |
| `items.qc` | `goal_armor1` | 363–366 | F/F | new | new |  |
| `items.qc` | `goal_armor2` | 388–405 | F/F | new | new |  |
| `items.qc` | `goal_armorInv` | 427–443 | F/F | new | new |  |
| `items.qc` | `goal_supershotgun1` | 609–612 | F/F | new | new |  |
| `items.qc` | `goal_supershotgun2` | 614–620 | F/F | new | new |  |
| `items.qc` | `goal_nailgun1` | 647–650 | F/F | new | new |  |
| `items.qc` | `goal_nailgun2` | 652–658 | F/F | new | new |  |
| `items.qc` | `goal_supernailgun1` | 685–688 | F/F | new | new |  |
| `items.qc` | `goal_supernailgun2` | 690–696 | F/F | new | new |  |
| `items.qc` | `goal_grenadelauncher1` | 723–726 | F/F | new | new |  |
| `items.qc` | `goal_grenadelauncher2` | 728–734 | F/F | new | new |  |
| `items.qc` | `goal_rocketlauncher1` | 759–762 | F/F | new | new |  |
| `items.qc` | `goal_rocketlauncher2` | 764–770 | F/F | new | new |  |
| `items.qc` | `goal_lightning1` | 796–799 | F/F | new | new |  |
| `items.qc` | `goal_lightning2` | 801–807 | F/F | new | new |  |
| `items.qc` | `goal_shells` | 932–938 | F/F | new | new |  |
| `items.qc` | `goal_spikes` | 972–978 | F/F | new | new |  |
| `items.qc` | `goal_rockets` | 1012–1019 | F/F | new | new |  |
| `items.qc` | `goal_cells` | 1052–1058 | F/F | new | new |  |
| `items.qc` | `lose_artifact_invulnerability` | 1335–1354 | F/F | new | new |  |
| `items.qc` | `lose_artifact_envirosuit` | 1376–1381 | F/F | new | new |  |
| `items.qc` | `goal_artifact_invisibility` | 1387–1390 | F/F | new | new |  |
| `items.qc` | `lose_artifact_invisibility` | 1412–1442 | F/F | new | new |  |
| `items.qc` | `goal_artifact_super_damage` | 1448–1451 | F/F | new | new |  |
| `items.qc` | `lose_artifact_super_damage` | 1480–1499 | F/F | new | new |  |
| `items.qc` | `InitDynamicItem` | 1568–1578 | F/F | new | new |  |
| `items.qc` | `goal_health_backpack` | 1580–1586 | F/F | new | new |  |
| `items.qc` | `DropBackpack` | 1726–1820 | F/F | replaced: 1.06 `DropBackpack` 0.47 | replaced: QW `DropBackpack` 0.47 |  |
| `items.qc` | `goal_rune` | 1838–1844 | F/F | new | new | Field's bot code inside a CTF block |
| `items.qc` | `Do_DropRune` | 1910–1962 | F/F | third-party | third-party |  |
| `items.qc` | `DropRune` | 1970–1981 | F/F | third-party | third-party |  |
| `weapons.qc` | `crandom` | 39–42 | F/F | unchanged: 1.06 `crandom` 1.00 | unchanged: QW `crandom` 1.00 |  |
| `weapons.qc` | `SpawnBlood` | 50–53 (QUAKE), 57–66 (QW) | F/E | modified: 1.06 `SpawnBlood` 0.95 | modified: QW `SpawnBlood` 0.97 |  |
| `weapons.qc` | `FireBullets` | 188–288 | F/F | modified: 1.06 `FireBullets` 0.51 | replaced: QW `FireBullets` 0.47 |  |
| `weapons.qc` | `W_FireShotgun` | 295–321 | F/F | modified: 1.06 `W_FireShotgun` 0.72 | modified: QW `W_FireShotgun` 0.70 |  |
| `weapons.qc` | `LightningHit` | 421–441 | F/F | replaced: QW `LightningHit` 0.32 | modified: QW `LightningHit` 0.81 |  |
| `weapons.qc` | `LightningDamage` | 449–478 | F/F | modified: QW `LightningDamage` 0.64 | modified: QW `LightningDamage` 0.64 |  |
| `weapons.qc` | `W_FireLightning` | 481–578 | F/F | modified: 1.06 `W_FireLightning` 0.72 | modified: QW `W_FireLightning` 0.74 |  |
| `weapons.qc` | `launch_spike` | 642–660 | F/F | modified: 1.06 `launch_spike` 0.98 | modified: 1.06 `launch_spike` 0.98 |  |
| `weapons.qc` | `W_FireSpikes` | 662–744 | F/F | replaced: 1.06 `W_FireSpikes` 0.50 | replaced: QW `W_FireSpikes` 0.49 | 106 tokens in CTF-marked lines |
| `weapons.qc` | `W_SetCurrentAmmo` | 852–917 | F/F | modified: 1.06 `W_SetCurrentAmmo` 0.78 | modified: QW `W_SetCurrentAmmo` 0.78 | 32 tokens in CTF-marked lines |
| `weapons.qc` | `W_BestWeapon` | 919–940 | F/F | modified: 1.06 `W_BestWeapon` 0.65 | modified: 1.06 `W_BestWeapon` 0.65 |  |
| `weapons.qc` | `W_Attack` | 961–1215 | F/F | replaced: 1.06 `W_Attack` 0.38 | replaced: 1.06 `W_Attack` 0.37 | 177 tokens in CTF-marked lines |
| `weapons.qc` | `SetWeapon` | 1218–1230 | F/F | third-party | third-party |  |
| `weapons.qc` | `W_ChangeWeapon` | 1239–1322 | F/F | replaced: 1.06 `W_ChangeWeapon` 0.36 | replaced: 1.06 `W_ChangeWeapon` 0.36 | 13 tokens in CTF-marked lines |
| `weapons.qc` | `CycleWeaponCommand` | 1331–1408 | F/F | modified: 1.06 `CycleWeaponCommand` 0.72 | modified: 1.06 `CycleWeaponCommand` 0.72 |  |
| `weapons.qc` | `CycleWeaponReverseCommand` | 1417–1490 | F/F | modified: 1.06 `CycleWeaponReverseCommand` 0.75 | modified: QW `CycleWeaponReverseCommand` 0.75 |  |
| `weapons.qc` | `SuperDamageSound` | 1500–1532 | F/F | modified: 1.06 `SuperDamageSound` 0.51 | modified: QW `SuperDamageSound` 0.51 |  |
| `weapons.qc` | `RegenerationSound` | 1541–1553 | F/F | third-party | third-party |  |
| `weapons.qc` | `HasteSound` | 1562–1574 | F/F | third-party | third-party |  |
| `world.qc` | `StartFrame` | 234–290 | F/F | replaced: QW `StartFrame` 0.31 | replaced: QW `StartFrame` 0.29 |  |
| `world.qc` | `CopyToBodyQue` | 348–409 (QUAKE), 425–439 (QW) | F/F | replaced: 1.06 `CopyToBodyQue` 0.35 | modified: QW `CopyToBodyQue` 0.76 |  |
| `client.qc` | `ResetItems` | 115–143 | F/F | new | new | 12 tokens in CTF-marked lines |
| `client.qc` | `NewItems` | 145–210 | F/F | new | new | 14 tokens in CTF-marked lines |
| `client.qc` | `respawn` | 376–382 | F/F | modified: QW `respawn` 0.86 | modified: QW `respawn` 0.86 |  |
| `client.qc` | `ClientKill` | 392–405 | F/F | modified: 1.06 `ClientKill` 0.71 | modified: 1.06 `ClientKill` 0.71 |  |
| `client.qc` | `SelectSpawnPoint` | 497–553 | F/F | modified: QW `SelectSpawnPoint` 0.51 | modified: QW `SelectSpawnPoint` 0.51 |  |
| `client.qc` | `PutClientInServer` | 562–670 | F/F | replaced: 1.06 `PutClientInServer` 0.31 | replaced: 1.06 `PutClientInServer` 0.34 |  |
| `client.qc` | `NextLevel` | 763–773 | F/F | replaced: 1.06 `NextLevel` 0.24 | replaced: 1.06 `NextLevel` 0.24 |  |
| `client.qc` | `PlayerDeathThink` | 777–806 | F/F | modified: 1.06 `PlayerDeathThink` 0.90 | modified: QW `PlayerDeathThink` 0.90 |  |
| `client.qc` | `PlayerPreThink_apply` | 815–1062 | F/F | replaced: 1.06 `PlayerPreThink` 0.16 | replaced: QW `PlayerPreThink` 0.15 | 140 tokens in CTF-marked lines; renamed from `PlayerPreThink` |
| `client.qc` | `PlayerPostThink_apply` | 1105–1413 | F/F | replaced: 1.06 `PlayerPostThink` 0.17 | replaced: QW `PlayerPostThink` 0.17 | renamed from `PlayerPostThink` |
| `client.qc` | `goal_client` | 1513–1523 | F/F | new | new |  |
| `client.qc` | `goal_client6` | 1525–1533 | F/F | new | new |  |
| `client.qc` | `ClientObituary` | 1702–1949 | F/F | modified: QW `ClientObituary` 0.60 | modified: QW `ClientObituary` 0.60 |  |
| `player.qc` | `player_run_` | 91–121 | F/F | modified: 1.06 `player_run` 0.65 | modified: QW `player_run` 0.65 | renamed from `player_run` |
| `player.qc` | `player_run` | 123–129 | F/F | replaced: 1.06 `player_run` 0.30 | replaced: QW `player_run` 0.30 |  |
| `player.qc` | `muzzleflash` | 134–139 | –/F | not compiled | unchanged: QW `muzzleflash` 1.00 |  |
| `player.qc` | `player_shot1` | 144–155 | F/F | modified: 1.06 `player_shot1` 0.90 | unchanged: QW `player_shot1` 1.00 |  |
| `player.qc` | `player_axe1` | 162–162 | F/F | unchanged: 1.06 `player_axe1` 1.00 | unchanged: QW `player_axe1` 1.00 |  |
| `player.qc` | `player_axeb1` | 167–167 | F/F | unchanged: 1.06 `player_axeb1` 1.00 | unchanged: QW `player_axeb1` 1.00 |  |
| `player.qc` | `player_axec1` | 172–172 | F/F | unchanged: 1.06 `player_axec1` 1.00 | unchanged: QW `player_axec1` 1.00 |  |
| `player.qc` | `player_axed1` | 177–177 | F/F | unchanged: 1.06 `player_axed1` 1.00 | unchanged: QW `player_axed1` 1.00 |  |
| `player.qc` | `player_chain1` | 183–183 | F/F | third-party | third-party |  |
| `player.qc` | `player_nail1` | 214–238 | F/F | modified: 1.06 `player_nail1` 0.81 | modified: QW `player_nail1` 0.80 |  |
| `player.qc` | `player_light1` | 268–291 | F/F | modified: 1.06 `player_light1` 0.86 | modified: QW `player_light1` 0.88 |  |
| `player.qc` | `player_rocket1` | 321–332 | F/F | modified: 1.06 `player_rocket1` 0.90 | unchanged: QW `player_rocket1` 1.00 |  |
| `player.qc` | `PlayerPain` | 352–438 | F/F | modified: 1.06 `PainSound` 0.76 | modified: QW `PainSound` 0.76 | renamed from `PainSound` |
| `player.qc` | `DeathBubbles` | 467–475 | F/F | modified: 1.06 `DeathBubbles` 0.81 | modified: QW `DeathBubbles` 0.81 |  |
| `player.qc` | `DeathSound` | 478–504 | F/F | modified: 1.06 `DeathSound` 0.79 | modified: 1.06 `DeathSound` 0.79 |  |
| `player.qc` | `VelocityForDamage` | 514–526 | F/F | modified: 1.06 `VelocityForDamage` 0.75 | modified: 1.06 `VelocityForDamage` 0.75 |  |
| `player.qc` | `ThrowGib` | 528–544 | F/F | modified: 1.06 `ThrowGib` 0.93 | modified: QW `ThrowGib` 0.93 |  |
| `player.qc` | `GibPlayer` | 546–590 | F/F | replaced: 1.06 `GibPlayer` 0.48 | modified: QW `GibPlayer` 0.56 |  |
| `player.qc` | `PlayerDie` | 592–643 | F/F | modified: 1.06 `PlayerDie` 0.71 | modified: 1.06 `PlayerDie` 0.74 |  |
| `player.qc` | `set_suicide_frame` | 645–650 | F/F | modified: 1.06 `set_suicide_frame` 0.66 | modified: QW `set_suicide_frame` 0.66 |  |
| `player.qc` | `player_diea1` | 653–653 | F/F | unchanged: 1.06 `player_diea1` 1.00 | unchanged: QW `player_diea1` 1.00 |  |
| `player.qc` | `player_dieb1` | 665–665 | F/F | unchanged: 1.06 `player_dieb1` 1.00 | unchanged: QW `player_dieb1` 1.00 |  |
| `player.qc` | `player_diec1` | 675–675 | F/F | unchanged: 1.06 `player_diec1` 1.00 | unchanged: QW `player_diec1` 1.00 |  |
| `player.qc` | `player_died1` | 691–691 | F/F | unchanged: 1.06 `player_died1` 1.00 | unchanged: QW `player_died1` 1.00 |  |
| `player.qc` | `player_diee1` | 701–701 | F/F | unchanged: 1.06 `player_diee1` 1.00 | unchanged: QW `player_diee1` 1.00 |  |
| `player.qc` | `player_die_ax1` | 711–711 | F/F | unchanged: 1.06 `player_die_ax1` 1.00 | unchanged: QW `player_die_ax1` 1.00 |  |
| `doors.qc` | `door_go_down` | 66–79 | F/F | modified: 1.06 `door_go_down` 0.89 | modified: QW `door_go_down` 0.89 |  |
| `doors.qc` | `door_go_up` | 81–99 | F/F | modified: 1.06 `door_go_up` 0.85 | modified: QW `door_go_up` 0.85 |  |
| `doors.qc` | `door_use` | 127–152 | F/F | modified: body of QW `door_fire` 0.75 | modified: body of QW `door_fire` 0.75 | id body moved from `door_fire` |
| `doors.qc` | `door_killed` | 174–180 | F/F | modified: 1.06 `door_killed` 0.84 | modified: QW `door_killed` 0.84 |  |
| `doors.qc` | `fd_secret_use` | 476–502 | F/F | modified: 1.06 `fd_secret_use` 0.56 | modified: QW `fd_secret_use` 0.56 |  |
| `buttons.qc` | `button_fire` | 37–52 | F/F | modified: 1.06 `button_fire` 0.73 | modified: QW `button_fire` 0.73 |  |
| `buttons.qc` | `button_killed` | 66–72 | F/F | modified: 1.06 `button_killed` 0.97 | modified: QW `button_killed` 0.97 |  |
| `triggers.qc` | `multi_trigger` | 20–41 | F/F | modified: 1.06 `multi_trigger` 0.60 | modified: QW `multi_trigger` 0.60 |  |
| `triggers.qc` | `multi_killed` | 43–47 | F/F | modified: 1.06 `multi_killed` 0.94 | modified: QW `multi_killed` 0.94 |  |
| `triggers.qc` | `multi_use` | 49–53 | F/F | unchanged: 1.06 `multi_use` 1.00 | unchanged: QW `multi_use` 1.00 |  |
| `triggers.qc` | `spawn_tfog` | 239–263 | F/F | modified: 1.06 `spawn_tfog` 0.89 | modified: QW `spawn_tfog` 0.90 |  |
| `triggers.qc` | `spawn_tdeath` | 304–320 | F/F | modified: 1.06 `spawn_tdeath` 0.95 | modified: QW `spawn_tdeath` 0.95 |  |
| `misc.qc` | `LaunchLaser` | 190–213 | F/F | modified: 1.06 `LaunchLaser` 0.92 | modified: QW `LaunchLaser` 0.92 |  |
| `misc.qc` | `spikeshooter_use` | 215–232 | F/F | modified: 1.06 `spikeshooter_use` 0.94 | modified: QW `spikeshooter_use` 0.94 |  |
| `mathutil.qc` | `FixedAngle` | 10–18 | F/– | new | not compiled |  |
| `lists.qc` | `AddToList` | 15–26 | F/F | new | new |  |
| `lists.qc` | `UpdateFrags` | 181–193 | F/F | new | new |  |
| `lists.qc` | `SetPlayerInfo` | 373–411 | –/F | not compiled | new |  |
| `botutil.qc` | `BestArrowForDirection` | 8–74 | F/F | new | new |  |
| `botutil.qc` | `NonTeleport` | 82–94 | F/F | new | new |  |
| `botutil.qc` | `Visible_360` | 102–126 | F/F | new | new |  |
| `botutil.qc` | `Visible_infront` | 135–168 | F/F | new | new |  |
| `botutil.qc` | `FallSpot` | 176–215 | F/F | new | new |  |
| `botutil.qc` | `TestTopBlock` | 223–276 | F/F | new | new |  |
| `botutil.qc` | `TestBottomBlock` | 284–337 | F/F | new | new |  |
| `botutil.qc` | `CanJumpOver` | 345–452 | F/F | new | new |  |
| `botphys.qc` | `obstruction` | 9–66 | F/F | new | new |  |
| `botphys.qc` | `VelocityForArrow` | 76–243 | F/F | new | new |  |
| `botphys.qc` | `DoubleFriction` | 252–266 | F/– | new | not compiled |  |
| `botphys.qc` | `DoFriction` | 275–324 | F/F | new | new |  |
| `botphys.qc` | `FrogbotPostPhysics` | 347–426 | F/F | new | new |  |
| `botthink.qc` | `NewVelocityForArrow` | 19–28 | F/F | new | new |  |
| `botthink.qc` | `AvoidHazards` | 36–207 | F/F | new | new |  |
| `botthink.qc` | `AvoidEdge` | 215–230 | F/F | new | new |  |
| `botthink.qc` | `RunAlongEdge` | 238–276 | F/F | new | new |  |
| `botai.qc` | `EvalLook` | 30–57 | F/F | new | new |  |
| `botai.qc` | `check_sound` | 65–86 | F/F | new | new |  |
| `botai.qc` | `sound` | 94–99 | F/F | new (builtin wrapper) | new (builtin wrapper) |  |
| `botai.qc` | `BestEnemy` | 107–164 | F/F | new | new |  |
| `botai.qc` | `EvalGoal` | 172–235 | F/F | new | new |  |
| `botai.qc` | `EvalGoal2` | 243–295 | F/F | new | new |  |
| `botai.qc` | `UpdateGoal` | 303–540 | F/F | new | new |  |
| `botai.qc` | `UpdateTotalDamage` | 565–657 | F/F | new | new |  |
| `botai.qc` | `UpdateWeapons` | 665–804 | F/F | new | new |  |
| `botai.qc` | `EvalPath` | 812–893 | F/F | new | new |  |
| `botai.qc` | `frogbot_marker_touch` | 901–1099 | F/F | new | new |  |
| `botai.qc` | `BestLook` | 1107–1188 | F/F | new | new |  |
| `botai.qc` | `SetFireButton` | 1196–1389 | F/F | new | new |  |
| `botai.qc` | `RocketSafe` | 1397–1421 | F/F | new | new |  |
| `botai.qc` | `DesiredWeapon` | 1429–1534 | F/F | new | new |  |
| `botai.qc` | `CheckNewWeapon` | 1542–1563 | F/F | new | new |  |
| `botai.qc` | `SelectWeapon` | 1571–1592 | F/F | new | new |  |
| `botai.qc` | `FrameAI` | 1662–2347 | F/F | new | new |  |
| `marker.qc` | `LocateMarker` | 82–110 | F/F | new | new |  |
| `marker.qc` | `ExistsPath` | 222–237 | F/F | new | new |  |
| `marker.qc` | `S1_time_` | 781–781 | F/F | new | new |  |
| `marker.qc` | `S2_time_` | 782–782 | F/F | new | new |  |
| `marker.qc` | `S3_time_` | 783–783 | F/F | new | new |  |
| `marker.qc` | `S4_time_` | 784–784 | F/F | new | new |  |
| `marker.qc` | `S5_time_` | 785–785 | F/F | new | new |  |
| `marker.qc` | `S6_time_` | 786–786 | F/F | new | new |  |
| `marker.qc` | `S7_time_` | 787–787 | F/F | new | new |  |
| `marker.qc` | `S8_time_` | 788–788 | F/F | new | new |  |
| `marker.qc` | `S9_time_` | 789–789 | F/F | new | new |  |
| `marker.qc` | `S10_time_` | 790–790 | F/F | new | new |  |
| `marker.qc` | `S11_time_` | 791–791 | F/F | new | new |  |
| `marker.qc` | `S12_time_` | 792–792 | F/F | new | new |  |
| `marker.qc` | `S13_time_` | 793–793 | F/F | new | new |  |
| `marker.qc` | `S14_time_` | 794–794 | F/F | new | new |  |
| `marker.qc` | `S15_time_` | 795–795 | F/F | new | new |  |
| `marker.qc` | `S16_time_` | 796–796 | F/F | new | new |  |
| `marker.qc` | `S17_time_` | 797–797 | F/F | new | new |  |
| `marker.qc` | `S18_time_` | 798–798 | F/F | new | new |  |
| `marker.qc` | `S19_time_` | 799–799 | F/F | new | new |  |
| `marker.qc` | `S20_time_` | 800–800 | F/F | new | new |  |
| `marker.qc` | `S21_time_` | 801–801 | F/F | new | new |  |
| `marker.qc` | `S22_time_` | 802–802 | F/F | new | new |  |
| `marker.qc` | `S23_time_` | 803–803 | F/F | new | new |  |
| `marker.qc` | `S24_time_` | 804–804 | F/F | new | new |  |
| `marker.qc` | `S25_time_` | 805–805 | F/F | new | new |  |
| `marker.qc` | `S26_time_` | 806–806 | F/F | new | new |  |
| `marker.qc` | `S27_time_` | 807–807 | F/F | new | new |  |
| `marker.qc` | `S28_time_` | 808–808 | F/F | new | new |  |
| `marker.qc` | `S29_time_` | 809–809 | F/F | new | new |  |
| `marker.qc` | `S30_time_` | 810–810 | F/F | new | new |  |
| `marker.qc` | `S31_time_` | 811–811 | F/F | new | new |  |
| `marker.qc` | `S32_time_` | 812–812 | F/F | new | new |  |
| `marker.qc` | `Z1_marker` | 976–980 | F/F | new | new |  |
| `marker.qc` | `Z2_marker` | 1003–1007 | F/F | new | new |  |
| `marker.qc` | `Z3_marker` | 1030–1034 | F/F | new | new |  |
| `marker.qc` | `Z4_marker` | 1057–1061 | F/F | new | new |  |
| `marker.qc` | `Z5_marker` | 1084–1088 | F/F | new | new |  |
| `marker.qc` | `Z6_marker` | 1111–1115 | F/F | new | new |  |
| `marker.qc` | `Z7_marker` | 1138–1142 | F/F | new | new |  |
| `marker.qc` | `Z8_marker` | 1165–1169 | F/F | new | new |  |
| `marker.qc` | `Z9_marker` | 1192–1196 | F/F | new | new |  |
| `marker.qc` | `Z10_marker` | 1219–1223 | F/F | new | new |  |
| `marker.qc` | `Z11_marker` | 1246–1250 | F/F | new | new |  |
| `marker.qc` | `Z12_marker` | 1273–1277 | F/F | new | new |  |
| `marker.qc` | `Z13_marker` | 1300–1304 | F/F | new | new |  |
| `marker.qc` | `Z14_marker` | 1327–1331 | F/F | new | new |  |
| `marker.qc` | `Z15_marker` | 1354–1358 | F/F | new | new |  |
| `marker.qc` | `Z16_marker` | 1381–1385 | F/F | new | new |  |
| `names.qc` | `print_block` | 149–167 | F/F | new | new |  |
| `names.qc` | `WriteName_apply` | 175–182 | F/F | new | new |  |
| `names.qc` | `WriteName` | 205–214 | F/F | new | new |  |
| `names.qc` | `sprint_netname` | 222–241 | F/F | new | new |  |
| `names.qc` | `bprint_netname` | 249–259 | F/F | new | new |  |

## 9. Third-party code

| Code | Credit in `readme.txt` | Where | On the frame path |
|---|---|---|---|
| KasCam | "Karel 'Kasuha' Suhajda for the KasCam DeathMatch Camera code." | `kascam.qc` (NetQuake only), KasCam-marked lines in `client.qc` (`ClientConnect_apply`, `ClientDisconnect`) | no |
| CTF | "Dave 'Zoid' Kirsch for the CTF code." | `teamplay.qc`; rune code in `items.qc` (lines 1822–2016); `weapons.qc` and `client.qc` lines inside `// CTF ->` … `// CTF <-` | yes: 6 whole functions; 1,084 tokens including marked lines in 8 others |
| Grappling hook | Zoid (CTF credit) | `hook.qc`, `player_chain1`–`player_chain3` in `player.qc` | `player_chain1` only (animation frame) |
| Observer modes | readme: "a modification of the CTF observer mode" | `observ.qc` | no |

Other readme credits name people whose ideas Field used, not code he copied: Alan "Strider" Kivlin (scoreboard, color-bot and thud-removal methods), Mr Elusive (stair climbing), Simon Byrnand (bot physics idea), Uwe Girlich (DEM and QW format description). Their code is not in hand, so nothing here can test whether any of their text survives; the classes above count those functions as Field's.

`SuperDamageSound` (`weapons.qc` 1500–1532) sits inside a CTF block but is id's function modified (0.51 similarity), so it is classed modified with its marked tokens left to id where they match.

## 10. Where the lineage table should live in the book

- **The full table** belongs in the planned file and function index appendix (project.md, Boundary of the walkthrough): one row per frame-path function with file, stage and a lineage label in the style guide's words (*Field's code*, *id's code*, *id's code as modified by Field*, *third-party code*), generated from [lineage.json](lineage.json). Mapping: unchanged → id's code; modified → id's code as modified by Field; replaced and new → Field's code; third-party → third-party code (named).
- **Each chapter** gives the label of every function on its decisive path, as the chapter-depth rule already requires, and uses the diagram role for Field's, id's and modified id code.
- **The headline numbers** (about three quarters Field's, about a fifth id's, a few percent CTF) and the base finding belong in the chapter or section that answers the book's third question, which the map task places. The introduction can state the headline in one sentence.

## 11. Open

- The QuakeWorld progs version Field used is unidentified. An earlier QuakeWorld QuakeC (QuakeWorld 2.0–2.21 era), if Jason has one, could be diffed with the same tool.
- Zoid's ThreeWave CTF QuakeC, if supplied, would turn the CTF attribution from markers into a diff.
- `progs106.zip` has no recorded origin. Its two files in Physics 0.00 match by digest, which supports it as id's 1.06.
- The id share in replaced functions is an upper estimate; a hand reading of the 15 replaced frame-path functions in the chapters will settle each one.
