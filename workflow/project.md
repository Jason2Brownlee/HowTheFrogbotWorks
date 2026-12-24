# How the Frogbot Works

[Working agreement](instructions.md) · [House style](style.md) · [Brief](research/brief.json) · [Handoff procedure](operator.md) · [Status](status.md)

These are the live, book-specific instructions. They take precedence over the generic defaults in the working agreement where the two differ. The seed chat set them on 18 December 2026. Every item marked **assumption** is reversible. Change it here and in [brief.json](research/brief.json) together.

## Identity

| Field | Value | State |
|---|---|---|
| Title | How the Frogbot Works | Settled by the identity task, 18 December 2026 |
| Subtitle | Reading the Source Code of a 1998 Quake Bot | Settled by the identity task, 18 December 2026 |
| Project name | `HowTheFrogbotWorks` | Decided by Jason, 18 December 2026, to match his live repository. Replaces `HowFrogbotWorks`. |
| Repository | <https://github.com/Jason2Brownlee/HowTheFrogbotWorks> | **Live and public.** Recorded live by the rename chat on 18 December 2026 (one commit, an early copy of the project); rechecked on 23 December 2026 (metadata task): public, one branch (`main`), no tags. On 24 December 2026 (release review) `main` was at `6d214fc` and matched the reviewed v1.0 files; still no tag. Filled in book.json. |
| Site base | <https://jasonbrownlee.me/HowTheFrogbotWorks/> | **Live.** Home, synopsis, Introduction and Chapter 9 loaded on 23 December 2026 (public task). On 24 December 2026 it served the v1.0 pages and downloads, byte for byte (release review). Used as `baseURL` in hugo.toml. |
| Author | Jason Brownlee | From the notes. Byline and biography kept by Jason, 23 December 2026 ("no change, i'm happy"). |
| Identifier | <https://jasonbrownlee.me/HowTheFrogbotWorks/> | The live website serves as the edition identifier (metadata task). No DOI or ISBN has been supplied. |
| Rights | Copyright © 2026 Jason Brownlee, code excerpts excluded | The wording on the copyright page stands (23 December 2026, read from Jason's "no change, i'm happy"). No licence is granted for the text and the repository has no licence file; the stored code keeps its own terms, set out in [code/README.md](code/README.md). Reversible: a licence needs Jason's explicit choice. |
| Date and version | 24 December 2026, `v1.0` | Stated by Jason in the package task ("use v1.0 and todays date"). Filled in book.json with `ready` true. The public pages write it as Version 1.0. |
| Cover | `static/HowTheFrogbotWorksKindle.jpg` | Supplied by Jason, 24 December 2026, for the EPUB and the website only ("just the epub", "and website"). The landing page shows a 280-pixel copy, `static/cover_small.jpg`. The PDF and the print interior carry no cover. |

`book.json` gives the live repository and the live website. The website home links to the companion repository, and the README links to the website.

**Why this title.** *How the Frogbot Works* promises an explanation of a mechanism, which the book delivers even if the answer is that much of the skill lives in hand-placed waypoints and tuned numbers. The subtitle says what the book is (a reading of source code), what it reads (a bot for Quake) and when it dates from (0.12c's readme is dated 23 October 1998). It drops the seed's "Classic", an unverified status claim that the usage task has not yet checked, and "Code Walkthrough", which says the method without the subject. It names neither Field nor the version: both appear in the first lines of every entry point, and the subtitle sits directly above Jason's byline, where another person's name invites a misreading of authorship.

## The version studied

Decided by Jason on 18 December 2026 (A1, confirmed in the lineage task): the book studies **Frogbot 0.12c**, the archive `frogbot012c.zip` (SHA-256 `f2cc4c5a…a8325`, readme dated 23 October 1998), stored unchanged in `workflow/code/0.12c/`. The book defines this once, in the introduction. Everywhere else the bot is *the Frogbot* (one bot is *a Frogbot*), without a version. A version is written only for another release (0.13, Frogbot Physics 0.00) or where a comparison needs it. The records may keep writing 0.12c for precision.

## The question

*How does the Frogbot decide, on each server frame, which movement keys, jump, fire and aim a player would use, and how does its QuakeC then play out those inputs as the engine would? How much of that skill is general logic rather than hand-placed map data and tuned numbers, and which parts are Field's own rather than id Software's QuakeC?*

This is a code walkthrough. No new method, invention or experiment is needed. The primary evidence is the source code itself. The boundary task (18 December 2026) reworded the seed question after reading the 0.12c archive: a bot is not a network client but an ordinary entity that Field's code treats as a client, whose inputs are fields (`.arrow`, `.button2`, `.button0_`, `.v_angle`) and whose movement Field's QuakeC emulates. The reasoning, counts and tests are in [research/boundary.md](research/boundary.md).

## Primary mode

`synthesis`. The answer is an explanation that no single file, readme or essay makes easy to see. It reconciles the 0.12c source, id's base QuakeC, Field's readmes and the release archives. A catalog of releases supports it, as an appendix, but is not the goal.

## Why Jason cares

Jason is a programmer with a working knowledge of algorithms who wants to know how the Frogbot works. He has collected almost all released versions and reconstructed the release history in his own essay. He understands the bot to be very popular and an important foundation for the Quake bots that serious QuakeWorld players use today, and wants to know why the community still prefers it. The book should explain the code to people like him.

## Readers and their decision

- **The cover-to-cover reader.** A programmer interested in Quake. Afterward they can explain how the bot works in their own words.
- **The QuakeC programmer.** Afterward they can decide where to change the bot to alter a behavior, and what they must carry with them to adapt it for a mod.

The reader's decision is therefore *where in the code a given behavior lives, and what changing or porting it would involve*.

## Success, including a negative answer

The book succeeds if a reader can follow one bot through one server frame from `StartFrame` to its emulated movement, with each step tied to a named function in 0.12c, can tell Field's code from id's and from third-party code, and can say for each behavior whether it rests on general logic, per-map waypoint data, a tuned constant or the skill setting.

It still succeeds if some parts resist explanation. A precise statement such as "this constant is tuned by hand and the code gives no rationale" or "this behavior depends on waypoint data rather than logic" is a useful finding. If a subsystem is too tangled for excerpts to help, explain it in prose that names the functions involved, and say so.

## Scope

In scope:

- The QuakeC source of Frogbot 0.12c, read as the canonical text. Read the code shared by both builds; where the QUAKE and QUAKEWORLD branches differ, follow the QUAKEWORLD branch and give the NetQuake branch as a labeled variant.
- Code on the per-frame path of a bot playing deathmatch on the three maps 0.12c supports (dm4, dm6, ztndm3) in a shipped build.
- The waypoint data for those maps and the map-file format that `LoadMarkers` reads, as evidence for the data-versus-logic question.
- A diff of each build against the matching id Software QuakeC (1.06 progs for QUAKE, QuakeWorld progs for QUAKEWORLD) to separate reused, modified, new and third-party code.
- The 0.13 test source, and the readmes of earlier releases, only where they explain a design choice in 0.12c.
- The Frogbot Physics patch (0.00 and 0.01) as the origin of the movement code.
- A compact release history appendix built from the release archives and readmes listed in Jason's Quake Bot Archive (`bin/` and `bin/frogbot/`, the definitive listing of available Frogbot files), with Brownlee's essay used only as notes on where to look. Written by the history task as Appendix A (`appendix-a-release-history.md`, weight 910). The map task fixed the other appendices: B, Waypoint file format (`appendix-b-waypoint-format.md`, 920), and C, File and function index with the lineage table (`appendix-c-function-index.md`, 930).
- A short, bounded account of documented current use and which codebase each use derives from, if primary evidence supports one.

Out of scope:

- Line-by-line diffs of every release as book content.
- Decompiling the binary-only releases (0.00 to 0.11b).
- The later modifications built on the Frogbot, other Quake bots and modern ports' own changes, beyond the bounded usage note.
- Third-party code in the 0.12c tree that bots do not use: Kasuha's KasCam camera (`kascam.qc`), Zoid's CTF code and grappling hook (`hook.qc`, parts of `teamplay.qc`), and observer modes (`observ.qc`). One identifying sentence only.
- The in-game waypoint editor of the `MANUAL` build and any external editor, except the saved map-file format. (The seed called this "the FBEdit waypoint editor"; the 0.12c readme credits Tony Browneller only with a bot *name* editor, so that name is unverified.)
- Why players prefer the bot, beyond documented uses. Any link from code features to perceived human-likeness is labeled inference.
- Quake engine C code, except where QuakeC hands control to it.
- New bot features, benchmarks or AI experiments.

## Boundary of the walkthrough

- **Unit of analysis.** A behavior traced through one server frame, grouped into chapters by stage of the frame. Each function has one canonical home, in the stage where its decisive effect occurs. A file and function index appendix serves readers who start from a filename. Files are not the unit, because Frogbot logic sits inside id-named files such as `client.qc` and `items.qc`.
- **Classification test.** For each behavior, follow its decisive branch and classify every input as map data, tuned constant, derived constant, skill parameter or general logic. Report the partition with counts. A branch gated by a server setting (look or lava cheat, deathmatch mode, teamplay, optional item modes) is recorded as *server option* and counted separately; the partition is reported at default settings (map task, reversible). Each chapter records its rows in [research/classification.md](research/classification.md). Definitions and examples are in [research/boundary.md](research/boundary.md#2-competing-answers-and-how-a-reader-can-tell-them-apart).
- **Chapter depth.** A chapter stops when every function on the behavior's decisive path is named with file, caller and frame stage; every decisive input is classified; every tuned constant is listed with value, implied unit and recoverable rationale or none; and every function has a lineage label. It does not follow unchanged id code or builtins beyond their contract, and gives the other build's branch one sentence unless the behavior changes.
- **Stopping rule.** A topic enters the book only if it lies on the per-frame path of a bot playing deathmatch on dm4, dm6 or ztndm3 in a shipped 0.12c build (`MANUAL` excluded), or is needed to classify that path as Field's, id's or third-party code. Everything else gets at most one sentence. An exception needs a recorded scope change here and in brief.json first. **Exception (21 December 2026, requested by Jason):** Appendix B §B.9 lists the published waypoint files for other maps and the release that can load each kind; the Introduction, Chapters 1 and 2 and Appendix A point to it. The chapters still trace only dm4, dm6 and ztndm3.

## Named assumptions

- **A1. Anchor release.** Decided by Jason on 18 December 2026: 0.12c is the canonical text, with 0.13 only as labeled contrast. Reopening test, if new evidence warrants it: the inventory task diffs the frame-path functions (`StartFrame`, `FrameAI`, `VelocityForArrow`, `AvoidHazards`, `UpdateGoal`, `EvalPath`, `BestLook`, `SetFireButton`, `SetAttribs`, `LoadMarkers`, `TravelTime`) of 0.13 against 0.12c. Reopen the anchor only if they differ materially **and** the usage task shows today's maintained Frogbot derives from 0.13. The inventory task found that they do differ materially (C14). **Usage result (19 December 2026):** every documented current use descends from 0.13 through Frogbot Clan Arena, and today's maintained bot (KTX) is a C translation that moves by engine physics, not Field's QuakeC (C23, C24; [research/search.md](research/search.md)). Both conditions held, so the anchor was reopened. **Decided by Jason on 19 December 2026: keep 0.12c**, because no descendant runs either release's code and 0.12c is the release Field called current; say in the book that today's bots descend from 0.13 and give 0.13 as labeled contrast where a chapter's subject changed there.
- **A2. Mode.** Synthesis, as above.
- **A3. Base code.** Per build, not either-or. One tree builds `progs.dat` (`#define QUAKE`) and `qwprogs.dat` (`#define QUAKEWORLD`). The lineage task resolves the preprocessor and diffs the QUAKE build against id's 1.06 progs and the QUAKEWORLD build against id's QuakeWorld progs, with a third-party class. The build omits id's monster files. **Lineage result (19 December 2026):** both builds start from id's QuakeC 1.06 (Frogbot Physics 0.00 ships id's 1.06 `player.qc` and `misc.qc` byte for byte; 0.12c carries the 1.06 changes over 1.01), and the shared text also merges QuakeWorld progs code, so neither build is a clean modification of one base. About three quarters of the frame-path code is Field's. Which QuakeWorld progs version Field used is unidentified. Details in [research/lineage.md](research/lineage.md).
- **A4. Community use.** Only documented current uses and the codebase each derives from, in one short section or appendix. The code cannot answer why players prefer the bot. If a modern port reimplements the bot, the book says it explains the ancestor. **Done (19 December 2026):** [Appendix A §A.4](../content/docs/appendix-a-release-history.md#sec-a-4) records KTX, nQuake, ezQuake and FTEQW with their lineage; the book says it explains the ancestor. Preference is not claimed.
- **A5. Structure.** Chapters follow stages of the server frame, with the behavior as unit. **Fixed by the map task (19 December 2026):** nine chapters in dependency order: one frame and the bot's life cycle, the waypoint graph and route times, noticing an enemy, choosing a goal, following a route, looking and firing, moving like a player, avoiding hazards, and a short chapter on the whole-bot partition. Function homes, blocks explained outside their home, cuts and planned 0.13 contrasts are in [research/chapter_map.md](research/chapter_map.md); each chapter's full brief is in brief.json `chapters`.
- **A6. Diagrams.** One visual vocabulary for the whole book. **Fixed by the running-example task (19 December 2026)** in the style guide (*Visual roles*) and the legend figure `static/figures/legend_diagram_vocabulary.svg`. Use the current five roles in style.md and the Introduction legend. Replace all ASCII diagrams and draw or revise diagrams requested in reader notes. Other figures need a clear explanatory benefit. Split long function tables by stage or pass.
- **A7. Remaining plan (22 December 2026).** Combine verification and repairs for Chapters 6–9. Teach during reader rounds 5–9. Integrate the computation decision, retain independent technical and final reviews, one short-path pass, one whole-book author reading and all publication checks. Add work only for unresolved material defects.
- **A9. Build branch.** Where builds differ, follow QUAKEWORLD and label the NetQuake variant. In `botai.qc` only 54 of 2,335 lines are QUAKE-only and none QUAKEWORLD-only; differences concentrate in `botphys.qc`, `botimp.qc` and `client.qc`. Reversible if lineage or usage finds a reason.
- **A10. Version and sources.** Decided by Jason on 18 December 2026: the version studied is Frogbot 0.12c, defined once in the introduction and called *the Frogbot* elsewhere; Brownlee's essay is notes, never a cited source. See *The version studied* and the local working rules.
- **A11. Licence stance.** Decided by Jason on 18 December 2026, in his words: "we will cover all code assuming a public licence and state this as a fact up front." The book treats all the code it covers as publicly licensed and says so at the start, naming Field's 2007 GPL permission (C04) and id's GPL release of its QuakeC. Scope as the inventory task recorded it: Field's grant names no GPL version and covers Field's code; the credited third-party code (KasCam, Zoid's CTF and hook) is outside the grant and outside the book's walkthrough (one identifying sentence). Recorded by the map task on 19 December 2026; the decision reached the project files late because the update that first recorded it was never applied. Still open for a later task: the repository's own licence and the copyright page wording.

## Conflicts noted at seed

- The notes say the bot was developed "over about 6 months". Brownlee's essay says "about one year in 1998". **Resolved by the history task (19 December 2026, C21):** the book states dated primary facts and no duration. Frogbot Physics is dated 7 January 1998, the first bot 9 March 1998, 0.12c 23 October 1998 and the 0.13 test 26 April 1999; the start of work is undated in any file read (the physics readme implies work before January 1998). Neither figure appears in the book. See [Appendix A](../content/docs/appendix-a-release-history.md#sec-a-3).
- The notes say Frogbot is built into current engines, distributions and mods. The essay reports inclusion by default in modern QuakeWorld ports. Neither has been checked against a primary source. Since the essay is not a source, the lineage task removed the statement from the introduction. **Resolved by the usage task (19 December 2026):** modern QuakeWorld packages (nQuake, hosted by ezQuake or FTEQW) ship KTX's C translation of FBCA, which is built on 0.13; preference is untested and stays out (C05 withdrawn, C23-C25).
- The 0.12c readme grants only intact redistribution under "Copyright 1998, Robert Field". The GPL permission comes from outside the archive (C04, verified at quakeworld.nu by the inventory task; no GPL version named). It covers Field's code, not the credited third-party code or id's QuakeC. The inventory task stored the 0.12c source unchanged and 0.13 without its Creepcam files; the reasoning is in [research/code_inventory.md](research/code_inventory.md#4-licence-and-storage-decision).
- Source code exists only for the Physics patch, the 0.12 series and 0.13. "Learning from changes across prior versions" is limited to readmes, announcements and observed behavior for 0.00 to 0.11b.

## Local working rules

- **Code is the evidence.** Every behavioral claim names the file and function in 0.12c that supports it. Distinguish what the code does, what a comment or readme says and what we infer.
- **Excerpts.** Quote short QuakeC excerpts, usually one function or under about 25 lines. Mark every omission explicitly inside the excerpt. Copy text exactly, including Field's spelling. Never paraphrase code inside a code block.
- **Keep the source in the ZIP.** The plain-text source of 0.12c is stored unchanged under `workflow/code/0.12c/`, and 0.13 under `workflow/code/0.13/`, so that every later chat can read it without new attachments. The function inventory with path, build and third-party flags is [research/code_inventory.md](research/code_inventory.md). Do the same for the base QuakeC only if its license allows. Binary files stay out.
- **Version labels.** Define the version once (see *The version studied*) and then write *the Frogbot*. Write 0.13, Frogbot Physics 0.00 and so on for other releases, and mark any excerpt that is not from the version studied.
- **Brownlee's essay is notes, not a source.** Decided by Jason on 18 December 2026. The essay (L01) records what Jason knew and where to look. Never cite it or attribute a fact to it; find and cite the archive, readme, announcement or code it points to, or leave the fact out. The book supersedes it.
- **Chapter verification.** Check all excerpts, callers, edges, behavior, attribution and decisive inputs against source. Record material findings, fix in place, verify anchors and run check_excerpts.py, partition.py and make check.
- **Reader rounds.** Use Jason’s Hugo notes, repair explanations and record dispositions. Replace all ASCII diagrams and draw or revise diagrams requested in reader notes. Other figures need a clear explanatory benefit. Split long function tables by stage or pass. Keep the visual vocabulary and render checks in style.md.
- **Diagrams over listings.** Prefer call graphs, state diagrams and abstracted flow diagrams that fit 720 units wide without wrapping. Split or abstract rather than shrink.
- **Private notes.** Jason's raw seed notes stay out of the repository. A paraphrase of his motivation is in [research/preface_seed.md](research/preface_seed.md).
