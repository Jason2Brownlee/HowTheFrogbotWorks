# Boundary of the code walkthrough

[Brief](brief.json) · [Project](../project.md) · [Claims](claims.md) · [Sources](sources.md)

Task `boundary`, 18 December 2026. Evidence: frogbot012c.zip as supplied by Jason (L02, sha256 `f2cc4c5a8ed8eccfa04d5a7e55f03c7d7c03d6bdfe181821cdf44dcdc54a8325`). Inspected: the file list, `readme.txt` (what's new, credits, copyright), `srcnotes.txt`, `src/preprogs.src`, and the functions named below. Line counts are raw `wc -l`; the build-branch counts exclude preprocessor directive lines. Nothing was compiled or run. The source is not yet stored in the project; the inventory task does that after the licence check.

## 1. What the seed question got slightly wrong

The question says the bot turns each frame into "the movement, aim and fire commands a player would give". The code does something more specific and more interesting.

- A bot is not a network client. `AddBot` in `botimp.qc` takes a spare client entity (`EntityAt(first_frogbot, maxplayers - numberofbots)`) and marks it `FL_FROGBOT`. `PutClientInServer` in `client.qc` gives a live bot `MOVETYPE_STEP` and `thud_touch`, so the engine does not run player movement for it.
- Each frame `StartFrame` (`world.qc`) calls `FrameAI` (`botai.qc`). For each bot, `FrameAI` applies friction (`DoFriction`, `DoubleFriction` in `botphys.qc`), then `VelocityForArrow` and `AvoidHazards` (`botthink.qc`). The bot's "keys" are fields: `.arrow` (a movement direction chosen by `BestArrowForDirection` in `botutil.qc`), `.button2` (jump), `.button0_` (fire) and `.v_angle` (crosshair). QuakeC then reproduces the engine's player physics on those inputs.

*Correction, inventory task, 18 December 2026:* the bot is not one of the engine's client entities. `InitFrogbots` (`lists.qc`) spawns a pool of ordinary entities at map load, `AddBot` takes one of them, and `Add_client` puts it on Field's own client list. It takes a scoreboard position, and in NetQuake it borrows a client-slot entity as a display shadow (`.aiment`). See [code_inventory.md](code_inventory.md#1-findings), finding 5.

So the honest promise is: the bot chooses among the inputs a player has, and Field's QuakeC emulates what the engine would do with them. That is the Frogbot Physics idea (C01) still visible in 0.12c, and it is the spine of the book. The brief's question is reworded accordingly.

## 2. Competing answers and how a reader can tell them apart

Each answer leaves a different fingerprint in the code. The book can apply the same test to every behavior it explains.

**The classification test.** For a behavior, follow its decisive branch (the condition that changes what the bot does) and classify each input:

| Class | Fingerprint in 0.12c | Example found |
|---|---|---|
| Map data | Reads marker fields `.P0`–`.P5` (links), `.D0`–`.D5` (link descriptions), `Z1`–`Z16` zones, `G1`–`G24` goal indices, `.T` marker type, `.view_ofs_z`, or names a map (`mapname`, `dm6_door`) | `AvoidHazards` jumps only when the path state has `JUMP_LEDGE`, a flag placed by hand on individual links |
| Tuned constant | A literal with no derivation in code or comment | Item desires in `UpdateWeapons`: `desire_rockets = 20 - ammo_rockets`, `desire_rocketlauncher = 100 - firepower_` |
| Derived constant | A literal whose comment or form ties it to engine rules | `0.000625 = 0.5 / sv_gravity` in `AvoidHazards`; `57.29578 = 180 / PI` in `SetAttribs` |
| Skill parameter | A field set in `SetAttribs` (`botimp.qc`) from one skill number | `accuracy`, `mouse_accel`, `look_anywhere`, `lookahead_time`, `prediction_error`, `firing_reflex`; above skill 100, `cheat_aim` |
| General logic | Computed from game state at run time | Travel times computed at load by `TravelTime`, `Calc_G_time_1`, `Calc_G_time_2`; `goal_*` desire functions reading inventory and damage |

Signatures of each competing answer:

1. **Clean layers.** Each behavior's decisive branch lives in one cluster of functions, and data flows one way (perceive, choose goal, route, look and aim, move). Counter-evidence found: goal desirability is split between `UpdateWeapons`/`UpdateTotalDamage` in `botai.qc` and per-item `goal_*` functions inside id's `items.qc`; jumping depends on link flags from the map file and `AvoidHazards`.
2. **Tangle.** A behavior's decisive branch spans several files, and file boundaries do not match responsibilities. Partly confirmed: `client.qc` and `items.qc` (id's file names) carry Frogbot logic, and `botai.qc` contains map-specific code for one door on dm6 (`dm6_door`, `DM6_DOOR`, and a test `dm6_door.origin_x > -64` in `EvalPath`).
3. **Data and constants (the disappointing answer).** Decisive branches mostly read map data or tuned literals. Strongly supported for *where the bot can go and how it crosses hard links*: 0.12c ships waypoint data for exactly three maps, dm4, dm6 and ztndm3 (`LoadMarkers` in `marker.qc`; any other map sets `invalid_map` and no bots load). Per-link descriptions are frequent on dm6 (168 `D` assignments) and rare on dm4 (26) and ztndm3 (10). Not supported for *route costs*: the map files hold no travel times; the code computes them at load.
4. **Mostly id's code.** Not supported as a reading of size. Files named `bot*`, `marker`, `lists`, `names`, `match`, `mathutil` and `map_*` alone total 9,213 of 23,321 lines. Field also changed id-named files. The lineage diff must measure this, not file names.

**Working answer to test, not to publish yet.** The likely finding is a partition: map data says where the bot may go and where movement is hard; a small set of tuned weights says what it wants; one skill number scales how well it looks and aims; general logic computes route times, chooses among goals, and emulates player physics. The book should report that partition with counts, and should not choose between "clever logic" and "hand-placed data" in advance.

**Measured by Chapter 9 (19 December 2026).** Over 276 counted rows of the ledger: map data 32, tuned constant 92, derived constant 45, skill setting 21, general logic 86; server options 17 apart. The working answer holds with two corrections: tuned constants are the largest class and set nearly every timer and threshold, not only what the bot wants; and the skill number also reaches the goal horizon and dodging, while perception reads no skill and is mostly general logic. Verdicts on the four answers are in [Chapter 9 §9.6](../../content/docs/09-logic-data-and-constants.md#sec-9-6) (C113-C119).

## 3. Unit of analysis

Use the **behavior**, traced through one server frame, grouped into chapters by **stage of the frame** (inputs and physics emulation, where to go, how to get there, where to look and when to fire, staying alive). Files are wrong as a unit because Field's logic sits inside id-named files and one bot behavior crosses four or five files. Subsystems are close, but the subsystem boundaries are what the book is testing, so they cannot be the frame of the test. Each function still gets one canonical home: the chapter for the stage in which its decisive effect occurs. A file and function index appendix serves the QuakeC reader who starts from a filename.

## 4. How deep a chapter goes

A chapter stops when all of these hold:

1. Every function on the behavior's decisive path is named with its file, caller and the frame stage that calls it.
2. Every input to each decisive branch is classified with the test in §2.
3. Every tuned constant on the path is listed with its value, unit where the code implies one, and either its recoverable rationale or the statement that none is recoverable.
4. Each function on the path carries its lineage label (Field, id, id modified, third party).

It goes no deeper than that. It does not follow calls into unchanged id code or engine builtins beyond their contract, does not explain branches that do not change the bot's behavior, and treats the other build's branch in one sentence unless the branch changes the behavior.

## 5. Book-level stopping rule

A topic belongs in the book only if it lies on the per-frame path of a bot playing deathmatch on one of the three supported maps in a shipped 0.12c build (the `MANUAL` editor build excluded), or if it is needed to classify that path as Field's, id's or third-party code. Everything else gets at most one sentence and a pointer. A new topic that fails this rule needs a recorded scope change in project.md and brief.json before any chapter text.

## 6. Exclusions and assumptions checked

- **A1 anchor release.** Keep 0.12c. It is the release Field told players to keep (C03), its archive is in hand, and its README documents what changed. Jason confirmed 0.12c with 0.13 as contrast on 18 December 2026, after this analysis was drafted. The test below is kept only as the reopening condition: in the inventory task, diff 0.13 against 0.12c for the functions on the frame path (`StartFrame`, `FrameAI`, `VelocityForArrow`, `AvoidHazards`, `UpdateGoal`, `EvalPath`, `BestLook`, `SetFireButton`, `SetAttribs`, `LoadMarkers`, `TravelTime`). Reopen the anchor only if those functions differ materially **and** the usage task shows that today's maintained Frogbot derives from 0.13. If only one holds, keep 0.12c and use 0.13 as labeled contrast.
- **A3 base QuakeC.** The question is not binary. One source tree builds both `progs.dat` (`#define QUAKE`) and `qwprogs.dat` (`#define QUAKEWORLD`), and the archive ships both binaries. Named test for the lineage task: resolve the preprocessor for each build and diff the QUAKE build against id's 1.06 progs and the QUAKEWORLD build against id's QuakeWorld progs. The build omits id's monster files (`preprogs.src` lists no `ai.qc`, `fight.qc` or monster files).
- **A9 (new) build branch.** The bot's decision code barely depends on the build: in `botai.qc` 54 of 2,335 lines are QUAKE-only and none QUAKEWORLD-only, and `botthink.qc` has none of either. Differences concentrate in `botphys.qc` (76 QUAKE-only, 14 QUAKEWORLD-only lines) and spawning and scoreboard code in `botimp.qc` and `client.qc`. Read the shared code as the text. Where branches differ, follow the QUAKEWORLD branch, because current use is in QuakeWorld, and give the NetQuake branch as a labeled variant. Reversible if the lineage or usage task finds a reason.
- **A4 community use.** The code cannot say why players prefer the bot. Narrow the book's promise: report documented current uses and their lineage only. Any link between code features and perceived human-likeness is labeled inference. If a modern port reimplements the bot rather than running this QuakeC, the book says it explains the ancestor.
- **Third-party code (new exclusion).** The 0.12c tree contains code Field credits to others: Kasuha's KasCam camera (`kascam.qc`, 1,072 lines, NetQuake build only), Zoid's CTF code and grappling hook (`hook.qc`, parts of `teamplay.qc`, `items.qc`, `defs.qc`), and observer code (`observ.qc`). The readme says bots do not use the hook and CTF is not supported. Cut all of it, except one sentence identifying it so readers can ignore it. The lineage task adds a "third party" class.
- **FBEdit (correction).** project.md excluded "the FBEdit waypoint editor". The 0.12c readme credits Tony Browneller with a *name* editor for `.bot` files, and `srcnotes.txt` says waypoints are edited in-game with the `MANUAL` build (`ManualImpulseCommands` in `marker.qc`, about 1,386 lines compiled out of both shipped builds). Whether a separate tool called FBEdit exists is unverified. Exclusion rewritten as: the waypoint editor in the `MANUAL` build and any external editor, except the saved map-file format that `LoadMarkers` reads.
- **Copyright.** The 0.12c readme says the modifications are "Copyright 1998, Robert Field" and permits distribution only with the archive intact. The GPL permission (C04) comes later and from outside the archive. Storing source under `workflow/code/` still waits on the inventory task's licence check, as planned.
- **Other exclusions** (release diffs, binary-only releases, engine C code, new features) stand unchanged.

## 7. Consequences for later tasks

- Inventory: record the classification fields above per function, the three-map limit and the build-branch counts; run the A1 diff.
- Lineage: per-build diffs and a third-party class.
- Usage: report which codebase each current use derives from, which feeds the A1 test.
- Map: chapters by frame stage, behavior as unit, function index appendix.
- Core and code check: apply the chapter stopping rule and the classification test.
