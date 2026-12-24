# Completed work

[Machine log](log.jsonl) · [Current status](status.md)

## 1. [Turn my notes into a working book](prompts/01_scope/seed.md)

Initialized the project as How the Frogbot Works (HowFrogbotWorks), a synthesis-mode code walkthrough of Frogbot 0.12c that asks how the bot turns each server frame into a player's movement, aim and fire commands and which parts are Field's rather than id's QuakeC. Replaced the README, both landing pages and the introduction, set hugo.toml and book.json, wrote the live project instructions, brief, book conventions, sources L01-L06 and claims C01-C06, and replaced the generic research queue with a leaner plan built around a code inventory, lineage diff and a code check per chapter.

**Decisions**

- Mode synthesis: the answer reconciles source, base QuakeC, readmes and the release history; no extension or experiment is needed.
- Anchor release 0.12c, with 0.13 as labeled contrast (assumption A1). Asked Jason on a decision card; the inventory task's diff can reopen it.
- Base QuakeC is left open between id's 1.06 and the QuakeWorld QuakeC because the 0.12 series also targets QuakeWorld; the lineage task decides by diff.
- Proposed identity HowFrogbotWorks, https://github.com/Jason2Brownlee/HowFrogbotWorks and https://jasonbrownlee.me/HowFrogbotWorks/; not verified, so book.json repository and website stay blank.
- Lean plan at Jason's request: removed scope_review, select, source, evidence_map, evidence_review, adversary, the six computation tasks, visual (merged into teach) and title_review; added lineage, history, usage and a per-chapter code_check gate; retitled search as the code inventory.
- Later chats store the GPL 0.12c source under workflow/code/ once the license text is verified, so chapter chats need no new attachments.
- Added a one-entry References page so the introduction's author-year citations resolve.

**Checks**

- make begin succeeded; workflow/next.md and plan.json both named seed.
- Read Brownlee's Frogbot essay in full from raw.githubusercontent.com (main branch, 18 Dec 2026, sha256 recorded in L01) to check every factual statement in the landing pages and introduction. No Frogbot archive or base QuakeC was inspected.
- python3 workflow/publication/book.py check passed.
- python3 workflow/tools/web.py check passed (layouts present, one chapter-toc, math delimiters intact).
- python3 workflow/tools/test_pack.py exited 0.
- Hugo is not installed in this environment, so make test-site and make site were not run; the rendered site is unverified.

**Open**

- Confirm the anchor release (0.12c recommended over 0.13) on the decision card; the inventory diff can reopen it.
- Conflict: the seed notes say development took about 6 months; Brownlee's essay says about one year in 1998 and dates work from Nov 1997 to Apr 1999. The history task resolves it with dated facts.
- Current use in engines, distributions and mods (C05) is unverified and attributed to Brownlee in the introduction; the usage task checks it.
- Pre-0.12 releases ship without source, so lessons from earlier versions are limited to readmes and announcements.
- GPL permission text has only been seen as quoted in the essay; the inventory task must find it in the archives or the original announcement before storing source in the repository.
- Proposed repository and site URLs are not created or verified.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.

## 2. [Draw the boundary of the code walkthrough](prompts/01_scope/boundary.md)

Drew the boundary of the walkthrough from the 0.12c archive ([research/boundary.md](research/boundary.md)). Reworded the question: a Frogbot sets input fields that a player's keys and mouse would set, and Field's QuakeC emulates the movement; the book also asks how much of the bot's skill is general logic versus hand-placed map data and tuned constants. 0.12c has waypoints for only dm4, dm6 and ztndm3. Set the unit of analysis (a behavior through one server frame, chapters by frame stage), a five-way classification test for each decision, a chapter depth rule and a book stopping rule. Recorded Jason's anchor decision (0.12c, 0.13 as contrast) with a reopening test, made the base QuakeC per build, followed the QuakeWorld branch where builds differ, cut third-party code (KasCam, CTF, hook, observer) and the MANUAL editor, and narrowed the community-use promise. Aligned brief, project, style, plan, sources (L02), claims C07-C12, the introduction and the synopsis.

**Decisions**

- Question reworded to inputs plus emulated physics, and a data-versus-logic part added, because the code shows bots are client entities moved by QuakeC rather than network clients (C08) and that bots run on only three hand-annotated maps (C07).
- Unit of analysis: a behavior traced through one server frame, chapters grouped by frame stage, one canonical home per function, plus a file and function index appendix. Files rejected because Frogbot logic sits inside id-named files.
- Classification test for every decisive input: map data, tuned constant, derived constant, skill setting, general logic. Vocabulary fixed in style.md.
- Chapter depth rule and book stopping rule recorded in project.md and brief.json.
- A1 settled: Jason chose 0.12c with 0.13 as contrast. The frame-path diff plus usage lineage is kept only as the condition for reopening it.
- A3: base QuakeC decided per build (QUAKE vs 1.06, QUAKEWORLD vs QuakeWorld progs) with a third-party class.
- A9 (new): where builds differ, follow the QUAKEWORLD branch and label the NetQuake variant.
- A4: community use narrowed to documented uses and their lineage; why players prefer the bot is not answered from code.
- Cut adjacent code: KasCam, Zoid's CTF and hook, observer modes, the MANUAL waypoint editor. The seed's 'FBEdit waypoint editor' label is unverified; the 0.12c readme credits Browneller only with a name editor.
- Refined future prompts for search, lineage, usage, map, example, core and code_check, and ran make refresh after editing plan.json.

**Checks**

- make begin run once before edits.
- Confirmed workflow/next.md names the boundary task.
- Read readme.txt, srcnotes.txt, preprogs.src and the named functions in frogbot012c.zip (sha256 f2cc4c5a...a8325); counted lines per file, waypoint fields per map, and QUAKE/QUAKEWORLD/MANUAL lines per file with a throwaway script.
- Nothing compiled or run; no 0.13 or id base source inspected.
- make refresh after plan edits, then make check passed.
- Introduction and synopsis edits staged and checked; delivered as manual edits.
- Replayed from a clean extraction to record Jason's anchor decision with a single receipt.

**Open**

- Conflict: the seed notes say development took about 6 months; Brownlee's essay says about one year in 1998 and dates work from Nov 1997 to Apr 1999. The history task resolves it with dated facts.
- Current use in engines, distributions and mods (C05) is unverified and attributed to Brownlee in the introduction; the usage task checks it and reports which codebase each use descends from.
- Pre-0.12 releases ship without source, so lessons from earlier versions are limited to readmes and announcements.
- The 0.12c readme grants only intact redistribution; GPL permission (C04) is outside the archive. The inventory task must verify it before storing source in the repository.
- Provenance of Jason's frogbot012c.zip copy is unrecorded.
- Whether a tool called FBEdit exists, and what it edited, is unverified; only matters if the map-file format appendix cites it.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Proposed repository and site URLs are not created or verified.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.

**Manual**

- content/docs/00-introduction.md
- content/docs/_index.md

## 3. [Settle the title and repository identity](prompts/01_scope/identity.md)

Settled the identity. Kept the title How the Frogbot Works and the project name HowFrogbotWorks, and replaced the subtitle A Code Walkthrough of the Classic Quake Bot with Reading the Source Code of a 1998 Quake Bot, which states the subject and method without the unverified word Classic. The repository and site base stay proposals, not live links: the GitHub owner exists but no public HowFrogbotWorks repository was found, and the site host was unreachable from this chat. Synchronized book.json, project.md, brief A8, the README and both landing pages; hugo.toml needed no change. Found that the boundary task's four reader edits were not in the supplied ZIP and staged them again unchanged.

**Decisions**

- Title kept: How the Frogbot Works promises an explanation of a mechanism, which holds even if the measured answer is that much of the skill lives in waypoint data and tuned constants.
- Subtitle set to Reading the Source Code of a 1998 Quake Bot. Dropped Classic (an unverified status claim pending the usage task) and Code Walkthrough (method without subject). Field and 0.12c stay out of the subtitle because both lead every entry point and Field's name above Jason's byline invites an authorship misreading.
- Project name HowFrogbotWorks kept; it matches the title.
- Repository https://github.com/Jason2Brownlee/HowFrogbotWorks and site base https://jasonbrownlee.me/HowFrogbotWorks/ confirmed as the intended locations but recorded as proposed, not live. book.json repository and website stay blank and no public page links to them until they exist.
- Reconciliation: the ZIP lacked the boundary task's reader edits (introduction question, method paragraph, exclusions paragraph, synopsis paragraph). Staged them again verbatim so the book reads as intended; the introduction matches the hash recorded by the boundary receipt.

**Checks**

- make begin run once before edits; it reported that content/docs/00-introduction.md and content/docs/_index.md differ from the last proposed manual edits.
- Confirmed workflow/next.md names the identity task.
- GitHub: raw.githubusercontent.com served Jason2Brownlee/QuakeBotArchive README (200) and returned 404 for Jason2Brownlee/HowFrogbotWorks main README on 18 Dec 2026. The GitHub API was not available to this chat.
- jasonbrownlee.me is not reachable from this environment; the site base is unverified.
- Searched the working copy for the old subtitle and identity strings; no stale copies remain outside archived prompts and history.
- Restaged synopsis matches the boundary receipt's manual hash. The restaged introduction follows the boundary chat's posted edits verbatim but does not match the receipt's hash, so that chat staged a slightly different text; the posted text, which is what Jason applies, is used.
- make check and make finish run on the staged copy.

**Open**

- Conflict: the seed notes say development took about 6 months; Brownlee's essay says about one year in 1998 and dates work from Nov 1997 to Apr 1999. The history task resolves it with dated facts.
- Current use in engines, distributions and mods (C05) is unverified and attributed to Brownlee in the introduction; the usage task checks it and reports which codebase each use descends from.
- Pre-0.12 releases ship without source, so lessons from earlier versions are limited to readmes and announcements.
- The 0.12c readme grants only intact redistribution; GPL permission (C04) is outside the archive. The inventory task must verify it before storing source in the repository.
- Provenance of Jason's frogbot012c.zip copy is unrecorded.
- Whether a tool called FBEdit exists, and what it edited, is unverified; only matters if the map-file format appendix cites it.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Repository https://github.com/Jason2Brownlee/HowFrogbotWorks and site https://jasonbrownlee.me/HowFrogbotWorks/ are proposed, not live. When created, fill book.json repository and website and add the companion links to the website home and README.
- Check that the boundary task's three introduction edits and one synopsis paragraph are applied locally; the identity-task ZIP lacked them.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.

**Manual**

- README.md
- content/_index.md
- content/docs/_index.md
- content/docs/00-introduction.md

## 4. [Inventory the releases and source code](prompts/02_evidence/search.md)

Inventoried the five Frogbot archives Jason supplied ([research/code_inventory.md](research/code_inventory.md)): file lists, sizes, SHA-256 digests, build notes and permission texts. All five are byte-identical to the copies in his public Quake Bot Archive. Verified Field's 2007 GPL grant at quakeworld.nu (no version named; it covers Field's code, not KasCam, Zoid's CTF and hook, or Creepcam) and stored the 0.12c source unchanged under workflow/code/0.12c/ and 0.13 without its Creepcam files under workflow/code/0.13/. Listed all 749 functions of 0.12c with a provisional role, path label (212 on a bot's frame path), build flag and third-party flag, traced the entry points from StartFrame and InitFrogbots to the bot's thinking and movement, and corrected the boundary record: a bot is a pooled ordinary entity on Field's own client list, not an engine client. Ran the A1 test: the frame-path functions differ materially in 0.13 (FrameAI, BestLook and LoadMarkers are gone; skill and routing changed), so only the usage result can reopen the anchor; 0.12c stands.

**Decisions**

- Stored 0.12c unchanged, including the credited third-party files, because Field's GPL grant covers all versions, the third-party lines are woven into id-named files, and the same files are already public in the Quake Bot Archive.
- Left the three 0.13 Creepcam files out of workflow/code/0.13/ because the 0.13 readme requires the Creepcam authors' permission; they are off the bot's path.
- Kept 0.12c as the anchor: A1's first condition now holds (C14) but the usage condition is untested.
- Reworded C08, project.md and a dated correction in boundary.md: a Frogbot is a pooled ordinary entity that Field's code treats as a client. The introduction's 'occupies one of the server's player slots' stays, because the bot does take a scoreboard slot.
- Defined six path labels (F, E, C, L, H, X) for the inventory and computed them from call edges per build; chapters must confirm a function's stage before relying on its label.
- Pointed the lineage task at code_inventory.json and the builtin wrappers, and narrowed the history task's attachments now that the readmes are stored.

**Checks**

- Hashed all five attached archives and the same-named files fetched from raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive/main/bin/; all five SHA-256 digests match.
- Read readme.txt and srcnotes.txt of 0.12c and 0.12b, readme.txt of 0.13, frogphys00.txt, preprogs.src, settings.h, progs.src and maps.h in full; confirmed readme012c.txt in 0.13 is byte-identical to the 0.12c readme.
- Fetched quakeworld.nu news item 177 and confirmed Field's grant wording; no GPL text exists in any archive.
- Parsed every 0.12c .qc file (749 function definitions); checked that no brace block outside a parsed function remained, so no definition was missed by the parser.
- Copied the stored 0.12c files and compared each byte for byte with the archive (cmp): no mismatch.
- Diffed 0.12c and 0.13 by file and by function name with comments and whitespace removed; read the SetAttribs, TravelTime, VelocityForArrow and StartFrame diffs by hand.
- Confirmed that the identity task's four reader edits (README, home, synopsis, introduction) are present in the supplied ZIP.
- Checked that https://github.com/Jason2Brownlee/HowTheFrogbotWorks exists and is public (one commit, 'instructions', an older seed-stage copy of the project); github.com/Jason2Brownlee/HowFrogbotWorks is not the live name.
- Not done: no compile or run of any build; map BSPs not supplied, so entity classes per map are unchecked; the Hugo site was not rendered.

**Open**

- Conflict: the seed notes say development took about 6 months; Brownlee's essay says about one year in 1998 and dates work from Nov 1997 to Apr 1999. The history task resolves it with dated facts.
- Current use in engines, distributions and mods (C05) is unverified and attributed to Brownlee in the introduction; the usage task checks it, reports which codebase each use descends from, and now alone decides whether the A1 anchor reopens (C14 already holds).
- Releases 0.00 to 0.11b ship without source; lessons from them are limited to readmes and announcements. Archives for 0.00, 0.03, 0.05, 0.07, 0.09, 0.11b and frogfix1.zip exist in the Quake Bot Archive but were not inspected.
- Identity conflict: Jason's live repository is github.com/Jason2Brownlee/HowTheFrogbotWorks, but project.md, brief A8, hugo.toml baseURL and the README use HowFrogbotWorks. Smallest fix: adopt HowTheFrogbotWorks in project.md, brief A8 and hugo.toml, fill book.json repository, and add the companion link to the website home and README in one ad hoc change; or rename the GitHub repository. Site base https://jasonbrownlee.me/HowFrogbotWorks/ remains unverified.
- Licensing for a later task: Field's grant names no GPL version and does not cover KasCam, Zoid's CTF and hook code, or id's QuakeC (lineage task). The repository's stored source must stay under the GPL, but book prose need not be GPL; choose a licence for the repository and the book and write the copyright page.
- Whether a tool called FBEdit exists, and what it edited, is unverified; only matters if the map-file format appendix cites it.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- How a MOVETYPE_STEP bot is moved on the ground by the engine (FL_ONGROUND, FL_THUD, thud_touch) is not yet traced; the physics chapter owns it.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.

## 5. [Separate Field's code from id's QuakeC](prompts/02_evidence/lineage.md)

Separated Field's code from id's QuakeC with a new standard-library tool, workflow/tools/lineage.py, recorded in [research/lineage.md](research/lineage.md) and lineage.json. It resolves the preqcc branches for the QUAKE and QUAKEWORLD builds, parses every function, and diffs comment-free token sequences against id's QuakeC 1.06 (Jason's progs106.zip) and id's GPL QuakeWorld QuakeC (id-Software/Quake qw-qc, token-identical to Jason's qw-qc.tar.gz, now stored in workflow/code/id_qw/). All 211 frame-path functions in both builds have a class backed by the diff. About three quarters of the frame-path code is Field's (74% of tokens in QUAKE, 73% in QUAKEWORLD; 78-79% if id text counts only in unchanged or modified functions), id's surviving text is about a fifth, and CTF-marked lines about 4%. Every decision function (FrameAI, UpdateGoal, EvalPath, BestLook, SetFireButton, VelocityForArrow, AvoidHazards) is new; id's share is game machinery Field mostly modified. Half the frame path sits in id-named files, so filenames would have misled. Both builds start from id's 1.06 (Physics 0.00 ships id's 1.06 player.qc and misc.qc byte for byte; 0.12c has 1.06's changes over the GPL 1.01), but the shared text merges QuakeWorld progs code, and the QuakeWorld progs version Field used is unidentified. Applied Jason's two rules: the version is defined once (Frogbot 0.12c) and called the Frogbot elsewhere, and Brownlee's essay is notes, never a source. The introduction now cites Field's readmes instead of the essay, drops the unverified popularity paragraph and states the lineage headline. Recorded the Quake Bot Archive listing as the definitive file list (L10); its fbedit12.txt shows FBEdit edits bot name files.

**Decisions**

- Classes use whichever same-named id function (1.06 or QuakeWorld) is closer, because the shared text blends both; the class against the build's own base alone is kept in lineage.json.
- Thresholds: modified at token similarity >= 0.5; renamed or moved id bodies at >= 0.7 with >= 40 tokens. Per-function similarity is recorded so another threshold can be applied.
- Third-party attribution follows Field's // CTF -> and // KasCam -> markers and file headers; goal_rune is Field's code inside a CTF block (it sets goal_desire, read only by botai.qc). Readme credits for ideas (Kivlin, Mr Elusive, Byrnand, Girlich) are not code and count as Field's.
- Stored id's QuakeWorld QuakeC (GPL v2 or later) under workflow/code/id_qw/. Did not store progs106.zip: it has no licence and id's GPL release is 1.01.
- Lineage table home: the planned file and function index appendix, plus per-chapter labels; headline numbers in the section the map task assigns to the book's third question.
- Jason's direction (18 Dec 2026): the version studied is defined once as Frogbot 0.12c and is the Frogbot elsewhere; recorded as A10 in project.md and brief.json and in the style guide's names and excerpt rules.
- Jason's direction (18 Dec 2026): Brownlee's essay is notes, never a source. L01 is now a lead; C01 and C03 re-based on Field's readmes, C02 qualified, C05 and C06 open; the introduction no longer cites the essay; the history task now builds on the Quake Bot Archive files.
- The introduction's interdependent edits are installed by update.zip rather than as manual edits.
- Edited future plan rows history, map and core and ran make refresh to regenerate their prompts.

**Checks**

- make begin; make refresh after editing plan.json; make check and make test passed silently.
- Ran workflow/tools/lineage.py on the stored 0.12c source against progs106.zip, id-Software/Quake-Tools qcc/v101qc and workflow/code/id_qw; all 749 inventory rows matched a parsed function in their builds.
- Compared three QuakeWorld copies token by token (id qw-qc, id QW/progs, Jason's qw-qc.tar.gz): identical.
- SHA-256 of frogphys00.zip player.qc and misc.qc equal those in progs106.zip; frogphys00.zip re-fetched from the Quake Bot Archive matches L04.
- Grepped 1.06-only and QuakeWorld-only features in the stored source and checked that the QuakeWorld lines compile in the QUAKE build after preprocessing.
- Read by hand: door_use against door_fire, PlayerPreThink_apply, server.qc, StartFrame, goal_rune, W_FireLightning.
- Verified quotations in the introduction against frogphys00.txt, the 0.12c readme and the 0.13 readme.
- Not run: Hugo rendering (hugo is not installed here).

**Open**

- Conflict: the seed notes say development took about 6 months; Brownlee's essay (notes, not a source) says about one year. The history task settles it with dated primary facts from the Quake Bot Archive files.
- Current use in engines, distributions and mods (C05) rests only on the essay and was removed from the introduction; the usage task checks it, reports which codebase each use descends from, and alone decides whether the A1 anchor reopens (C14 already holds).
- Claims C02 (0.12c last of its series) and C06 (November 1997 start, static waypoints) still lack primary sources; the history task re-bases or narrows them.
- Releases 0.00 to 0.11b ship without source; lessons from them are limited to readmes and announcements. Their archives are listed in the Quake Bot Archive (L10) but were not opened.
- Identity conflict: Jason's live repository is github.com/Jason2Brownlee/HowTheFrogbotWorks, but project.md, brief A8 and hugo.toml baseURL use HowFrogbotWorks (README and home page already link HowTheFrogbotWorks). Smallest fix: one identity chat adopting HowTheFrogbotWorks in project.md, brief A8, hugo.toml and book.json. Site base https://jasonbrownlee.me/HowFrogbotWorks/ remains unverified.
- Licensing for a later task: Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code. id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines. Choose a licence for the repository and the book and write the copyright page.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- How a MOVETYPE_STEP bot is moved on the ground by the engine (FL_ONGROUND, FL_THUD, thud_touch) is not yet traced; the physics chapter owns it.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.

## 6. [Write the release history appendix](prompts/02_evidence/history.md)

Wrote Appendix A, Release history ([content/docs/appendix-a-release-history.md](../content/docs/appendix-a-release-history.md)), from the release archives and readmes in Jason's Quake Bot Archive at commit 8113130: a table of twelve releases from Frogbot Physics 0.00 (7 Jan 1998) to the 0.13 test (26 Apr 1999) with archive, readme date, whether source is included and the readme's headline changes, plus short notes on design changes Field's readmes explain (movement first, static waypoints as a deliberate trade, skill and cheating, the move to QuakeWorld, source and third-party code, 0.13 as a demo). Started the bibliography (98-references.md). Every date rests on a readme or on Blue's News (0.11, 14 Jul 1998); the essay is cited nowhere. Resolved the duration conflict by stating dates, not a duration (C21). Re-based C01, C02 and C03 on readmes and narrowed C06: the static-waypoint rationale is Field's own from 0.03, but the November 1997 start and the abandoned dynamic waypoints rest on an interview that could not be reached. Found that 0.12 was the first bot release with source but the Physics patch already shipped QuakeC, that frogfix1 is unsigned, and that 0.07's archive is a later repack.

**Decisions**

- The release history is Appendix A (weight 910). A later file and function index appendix follows as Appendix B unless a reader-order reason forces relettering.
- Dates are the readme Date lines; Physics 0.01 is dated by its newest files and 0.11 by a Blue's News announcement. No duration is stated in the book; the seed's 'about 6 months' and the essay's 'about one year' are both dropped (C21).
- The unsuffixed 0.12 and 0.11 are mentioned but undated beyond the primary record; version numbers missing from the listing are not speculated about.
- frogfix1.zip is cited as an unsigned 1999 text, not as Field's.
- Third-party packages in bin/ (Holy Wars Frogbot Edition, qwsvfrog, FBCA, the optimized Amiga build) stay out of the release table and are recorded as usage-task leads (L14).
- Bibliography entries use Field (1998a-i) in release order and Field (1999); the archive copies at commit 8113130 are the inspected editions.
- Introduction: 'the last of that series' replaced by a sourced statement (last 0.12 release known; Field's 0.13 readme treats 0.12c as current), 'first' limited to Frogbot releases, a link to Appendix A added, and the unsourced 'and interviews' removed. Given to Jason as manual edits.

**Checks**

- Retrieved every bin/ file whose name contains frog at QuakeBotArchive commit 8113130 (HEAD on 19 Dec 2026). SHA-256 of frogphys00, frogphys001, frogbot012b, frogbot012c and frogbot013 equal L02-L04 and L07.
- Read in full the readmes of Physics 0.00 and releases 0.00, 0.03, 0.05, 0.07, 0.09, 0.11b, 0.12b, 0.12c and 0.13, and the 0.12b/0.12c srcnotes; diffed the 0.12b and 0.12c readmes (noflash, Qizmo URL); compared the standalone bin/*.txt readmes with the archive copies.
- Listed every archive with entry timestamps; confirmed releases 0.00-0.11b contain no .qc files and 0.07 entries are dated 2025.
- Fetched Blue's News July 1998 (0.11 item, 14 Jul 1998) and February 1998 (headline only). web.archive.org copies of the interview and Metropolis pages were blocked; bluesnews.com/s/231003 failed.
- Read headers of third-party packages (ofrogbot012c, frogbot.txt, qwsvfrog, frogsvsp, hw_frogbot13, hw_frogbot14i, frogbots-099).
- python3 workflow/publication/book.py check passes on the staged book (after renaming a '### 0.13 ...' heading the checker read as a section number).

**Open**

- Current use in engines, distributions and mods (C05) rests only on the essay and was removed from the introduction; the usage task checks it, reports which codebase each use descends from, and alone decides whether the A1 anchor reopens (C14 already holds).
- Identity conflict: Jason's live repository is github.com/Jason2Brownlee/HowTheFrogbotWorks, but project.md, brief A8 and hugo.toml baseURL use HowFrogbotWorks (README and home page already link HowTheFrogbotWorks). Smallest fix: one identity chat adopting HowTheFrogbotWorks in project.md, brief A8, hugo.toml and book.json. Site base https://jasonbrownlee.me/HowFrogbotWorks/ remains unverified.
- Licensing for a later task: Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code. id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines. Choose a licence for the repository and the book and write the copyright page.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- How a MOVETYPE_STEP bot is moved on the ground by the engine (FL_ONGROUND, FL_THUD, thud_touch) is not yet traced; the physics chapter owns it.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.

**Manual**

- content/docs/00-introduction.md

## 7. [Check where the Frogbot is used today](prompts/02_evidence/usage.md)

Checked where the Frogbot is used today ([research/search.md](research/search.md)). Every documented current use descends from Field's 0.13 test, not 0.12c, and none runs Field's QuakeC. Matt McChesney's Frogbot Clan Arena switched its base from 0.12c to 0.13 in version 0.83 (June 1999); ParboiL's FBCA 1.01kt (2007) still says it is based on 0.13test; and in November 2016 meag converted FBCA 1.01kt's QuakeC to C inside KTX, the QuakeWorld server mod, keeping its copyright blocks (21 of 22 identical) and 0.13's layout (46 KTX functions named only in 0.13, none only in 0.12c). KTX bots are engine clients moved by the server's player physics, so Field's emulated movement is gone, while per-map waypoint files remain. nQuake ships ezQuake with a compiled KTX and waypoints for 56 maps; ezQuake and FTEQW host KTX bots and contain no Frogbot logic. The preference claim has no primary support and stays out (C05 withdrawn; C23-C25 added). Wrote Appendix A §A.4 with Table A.2, revised the introduction's closing paragraph to point to it, and added six bibliography entries. Both A1 reopening conditions now hold; 0.12c is kept provisionally pending Jason's decision.

**Decisions**

- A1 reopened: both conditions hold (C14 and C23). Recommended and applied provisionally: keep 0.12c as the text studied, state that today's bots descend from 0.13, and give 0.13 as labeled contrast where a chapter's subject changed. Jason to confirm or switch to 0.13.
- C05 withdrawn: shipping is not preference, and no primary source tests preference. The book says so in the Table A.2 note.
- Usage note placed in Appendix A as §A.4 (with Table A.2) rather than a new chapter or appendix, because it continues the release line and fits the stopping rule's one bounded note.
- Reader files shipped complete in update.zip (Jason's standing preference relayed in the project chat), so the manual list is empty.
- Excluded per task: community surveys, other Frogbot mods (Holy Wars, qwsvfrog, Amiga build) and why players prefer the bot. Third-party FBCA bundles (0.99Y, the FTE server bundle) recorded as L21 but not cited in the book.

**Checks**

- Cloned QW-Group/ktx (aca79c3, with history), ezQuake/ezquake-source (3edd9e9), fte-team/fteqw (f09ac7c), nQuake/distfiles (aa26996) and nQuake/nQuake (d0e7eb7); grep for frogbot and bot APIs; read cited passages.
- Read FBCA 0.83, 0.92kt source, 1.01kt se and 1.01kt final, 0.99Y and the FTE bundle from the Quake Bot Archive at 8113130; compared FBCA 0.83 readme.txt digest with stored 0.13 readme (identical) and FBCA files with stored 0.13 sources (cmp and line diffs).
- Compared 21 of 22 KTX bot-file copyright blocks with FBCA 1.01kt final (identical; client.qc differs).
- Function-name comparison of KTX against stored 0.12c and 0.13 by regex: 69 shared with both, 46 only 0.13, 0 only 0.12c.
- GitHub code search API unavailable (no linked account); replaced by local clones. Web search engines and forums not used.
- make finish book checks (below).

**Open**

- A1 decision for Jason: keep 0.12c (recommended, applied provisionally) or switch the anchor to 0.13 now that today's bots are shown to descend from 0.13 (C23). Switching would redo the inventory path labels and lineage diff on 0.13.
- Identity conflict: Jason's live repository is github.com/Jason2Brownlee/HowTheFrogbotWorks, but project.md, brief A8 and hugo.toml baseURL use HowFrogbotWorks (README and home page already link HowTheFrogbotWorks). Smallest fix: one identity chat adopting HowTheFrogbotWorks in project.md, brief A8, hugo.toml and book.json. Site base https://jasonbrownlee.me/HowFrogbotWorks/ remains unverified.
- Licensing for a later task: Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code. id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines. Choose a licence for the repository and the book and write the copyright page.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- How a MOVETYPE_STEP bot is moved on the ground by the engine (FL_ONGROUND, FL_THUD, thud_touch) is not yet traced; the physics chapter owns it.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.

## 8. [Map the code onto chapters](prompts/03_framework/map.md)

Mapped the code onto nine chapters ([research/chapter_map.md](research/chapter_map.md)), ordered by dependency within one server frame: 1 one frame and the bot's life cycle (StartFrame, FrameAI as driver, AddBot, SetAttribs, PutClientInServer), 2 the waypoint graph and route times (LoadMarkers, map files, TravelTime, Calc_G_time_*), 3 noticing an enemy (BestEnemy, visibility, the sound wrapper), 4 choosing a goal (UpdateGoal, EvalGoal, the goal_* desire functions in id's items.qc), 5 following a route (frogbot_marker_touch, EvalPath, BestArrowForDirection, link-description bits, explosion alerts), 6 looking and firing (BestLook, SetFireButton, DesiredWeapon, the emulated mouse), 7 moving like a player (VelocityForArrow, friction, FrogbotPostPhysics, the untraced FL_THUD handshake), 8 avoiding hazards (AvoidHazards, CanJumpOver), and 9 a short partition chapter that sums a new classification ledger ([research/classification.md](research/classification.md)) and the lineage headline. Every frame-path function (211 names) plus 73 load, connect and callback functions has exactly one home (284 rows, generated from code_inventory.json); FrameAI and PlayerPostThink_apply keep one home while their behavior blocks are classified in the matching chapter. Each chapter's focus names its question, owned functions, decisive branches to classify, excerpts, diagrams, 0.13 contrast paragraph, evidence IDs, example slice and payoff for both reading paths; the brief mirrors it and the queue expands into one prompt per chapter for each pass. Appendices fixed: A release history (exists), B waypoint file format (new task before the chapter cores), C file and function index carrying the lineage table (new task after integration). Server-option branches (look and lava cheats, deathmatch mode, teamplay) sit outside the five classes; runes are cut. Also folded in Jason's 18 December rename to HowTheFrogbotWorks, which an earlier update recorded but never reached the project ZIP: project.md identity table, brief A8 and project, setup.md and book.json repository. Recorded Jason's 18 December licence stance as A11 in project.md and the brief. No manuscript file changed.

**Decisions**

- Nine chapters: 01-one-server-frame, 02-the-waypoint-graph, 03-noticing-an-enemy, 04-choosing-a-goal, 05-following-a-route, 06-looking-and-firing, 07-moving-like-a-player, 08-avoiding-hazards, 09-logic-data-and-constants (weights 10-90).
- Choice before motion: chapters explain the think stage before the movement pass, although FrameAI runs friction, VelocityForArrow and AvoidHazards first on the previous think's arrow; Chapter 1 shows the true order.
- Movement (Chapter 7) precedes hazards (Chapter 8) because AvoidHazards predicts from the velocity VelocityForArrow sets and calls NewVelocityForArrow.
- The whole-bot partition and the lineage headline get their own short Chapter 9, which owns no function and sums the chapters' ledger rows.
- One home per function (research/chapter_map.md §4); FrameAI (Ch. 1) and PlayerPostThink_apply (Ch. 7) have behavior blocks classified elsewhere (§3).
- Server options (look cheat, lava cheat, deathmatch mode, teamplay, optional item modes) are recorded as 'server option' and counted outside the five classes; partition at default settings. Reversible.
- Rune mode, including Field's goal_rune, is cut to one sentence as an optional mode built on CTF runes. Reversible by scope change.
- id's weapons, damage, death and movers are labeled with lineage and a contract sentence in the chapter where the bot reaches them, not walked.
- Appendix B Waypoint file format (920) is scheduled after the running example and before the chapter cores; Appendix C File and function index (930) after integration; the full lineage table lives in C.
- Refined future prompts: example now asks for a scenario reaching every chapter (dm6 the strongest candidate), integrate checks homes against chapter_map.md and ends at the emulated movement, transfer goes into Chapter 9's practical section or a proposed Chapter 10.
- Folded the HowTheFrogbotWorks rename into project.md, brief.json (project, A8), setup.md and book.json repository; the rename chat's repository check (18 Dec) is recorded, not repeated.
- Recorded A11, the licence stance Jason decided on 18 Dec 2026 (his message, relayed by the coordinator): cover all code assuming a public licence and state it up front; scope kept as the inventory task set it (third-party code outside the grant and the walkthrough).

**Checks**

- Extracted the ZIP to a fresh directory; workflow/next.md names map; ran make begin (clock-skew warning from make only).
- Read project.md, instructions.md, operator.md, style.md, brief.json, status.md, boundary.md, lineage.md in full and code_inventory.md §1, §5-§8.
- Generated the function-home table from code_inventory.json with an assertion that every function labeled F in either build has exactly one home and every named function exists (284 rows, none missing).
- Spot-read the stored 0.12c source for facts placed in prompts: StartFrame, FrameAI think interval (line 1808), dodging (1970-1982), obstacle blocks (1673, 1780), UpdateGoal refresh (305), ExplodeAlert and its reader in EvalPath (848), SetAttribs formulas, TravelTime, PlayerPostThink_apply turning lines 1355-1366, defs.qc path-state bits, thud_touch FL_THUD lines.
- Compared the unapplied rename update (frogbot/rename/update.zip, extra_0005) with this ZIP: hugo.toml, README and home already used HowTheFrogbotWorks; workflow identity fields did not. Applied only the identity fields, not its stale history, log, status or brief.
- Did not check whether github.com/Jason2Brownlee/HowTheFrogbotWorks is live (outside this session's repository scope) or render the Hugo site.
- No manuscript file changed, so no reader edits.
- Replayed the handoff from a clean extraction with the staged source changes so the receipt is single and update.zip includes A11.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: thud_touch and the FL_THUD/FL_ONGROUND handshake with MOVETYPE_STEP remain untraced; Chapter 7 owns them.
- Map: F labels over-include; Chapters 5 and 6 confirm which id movers and traps a bot reaches on the three maps before naming them.
- Map: the server-option rule is new; if option-gated branches are numerous Chapter 9 reports a second partition.
- Map: whether item spawn functions serve as goal markers is to be confirmed by the Chapter 2 core.

## 9. [Fix a running example and the diagram vocabulary](prompts/03_framework/example.md)

Fixed the running example as the dm6 duel and the book's diagram vocabulary. [research/example.md](research/example.md) traces one skill-100 Frogbot against one human on dm6 (QuakeWorld build, deathmatch 1, default settings) through the stored 0.12c code by function and line: load (map_dm6, TravelTime, Calc_G_time_2_apply), AddBot to the first aware think, BestEnemy, the launcher goal and the change to goal_client, the route m121 -> m57 -> m122 -> m120 -> m58 (JUMP_LEDGE with DIFFICULT, WAIT_GROUND and LOOKAHEAD, then HIGH_ENOUGH, rejecting the shut door's DM6_DOOR link), the jump in AvoidHazards and PlayerPreThink_apply with the FL_THUD landing, hearing the opponent's shot through the sound wrapper, and the rocket from SetMouse, DesiredWeapon, RocketSafe and SetFireButton. It records nine assumptions, nine variants (NetQuake, the dm6 door task, seeing, explosion alerts, deathmatch 4, cheats, other skills, death, a real edge), each chapter's slice and the names to reuse. Findings: on dm6 m1-m51 are the map's own entities in spawn order and m52-m124 the placed markers (C26); 88 of dm6's 168 descriptions carry only bits 1, 2 or 8, which 0.12c never names or reads, and SHORT_HAZARD has no reader (C27); the JUMP_LEDGE jump fires only within 45.5625 units of rise from rest (C28). The style guide's visual roles were refined once into three figure kinds (code figures, map views, state diagrams) with exact strokes and fills; no third-party role, because no planned figure needs one. The legend static/figures/legend_diagram_vocabulary.svg (generator workflow/tools/legend_svg.py) was rendered and inspected in color, grayscale and at print width. The introduction gains one paragraph presenting the example.

**Decisions**

- Running example: dm6 over dm4 and ztndm3, because only dm6 reaches the door special case and the NO_LOOK, HIGH_ENOUGH and DM6_DOOR bits on one short route; recorded in example.md section 1.
- Scenario at skill 100 (the readme's default), deathmatch 1, QuakeWorld build, one human opponent; launcher pickup kept offstage because m1-m51 cannot be identified without the BSP.
- Diagram vocabulary fixed: lineage colors only in code figures; map views and state diagrams use ink, orange and gray; no third-party role until a figure needs one, added to the style guide and legend first.
- The legend figure is placed by the Chapter 1 core task as its first figure (core_01 task text extended).
- appendix_waypoints task text now carries the marker-numbering and inert-bit findings (C26, C27) and must reproduce example.md section 1 counts.

**Checks**

- Read the stored 0.12c source for every function in the trace (botai.qc, botthink.qc, botutil.qc, botphys.qc, marker.qc, map_dm6.qc, client.qc, items.qc, weapons.qc, botimp.qc, world.qc, lists.qc) and corrected line references against it.
- Recounted markers, links, descriptions by bit, zones and goals for dm4, dm6 and ztndm3 with a script; D totals match boundary.md (168, 26, 10).
- Searched every .qc file for readers of each description constant; compared 0.13 defs.qc description names.
- Computed travel times for the route and the JUMP_LEDGE, RocketSafe and aim-tolerance values from the code's constants.
- Rendered the legend SVG with cairosvg (Liberation Sans) at 1440 px, in grayscale and at 446 px (about 118 mm) and inspected label fit, clipping, arrows and contrast.
- Not run: Quake, the bots or a demo; no dm6.bsp was available.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: thud_touch and the FL_THUD/FL_ONGROUND handshake with MOVETYPE_STEP remain untraced; Chapter 7 owns them.
- Map: F labels over-include; Chapters 5 and 6 confirm which id movers and traps a bot reaches on the three maps before naming them.
- Map: the server-option rule is new; if option-gated branches are numerous Chapter 9 reports a second partition.
- Map: whether item spawn functions serve as goal markers is to be confirmed by the Chapter 2 core.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the claim that a marker's point equals its origin (absmin + view_ofs) rests on the engine's one-unit box widening read from memory; Chapter 2 confirms it.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The legend figure is not yet in the manuscript; core_01 places it.
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.

## 10. [Write the waypoint file format appendix](prompts/03_framework/appendix_waypoints.md)

Wrote Appendix B, Waypoint file format ([content/docs/appendix-b-waypoint-format.md](../content/docs/appendix-b-waypoint-format.md), weight 920), from the stored 0.12c source: the nine statement forms of map_dm4.qc, map_dm6.qc and map_ztndm3.qc as LoadMarkers runs them (Table B.1, with a three-line excerpt of map_dm6.qc); the marker queue (AddToQue, AddToQue_apply, LSQ) and the finding that a map's own entities take m1 upward in spawn order and the N() waypoints follow, now shown for all three maps (dm4 54 + 60, dm6 51 + 73, ztndm3 51 + 81; C26); which queued entities are markers; links .P0-.P5 and their load-time constraints (a zone is required for link times, teleporters take 0.5 s); every description bit from defs.qc with each reader by function and line and per-map counts (Table B.2); zones Z1-Z16 (32-marker limit, zone 1 as task zone), goals G1-G24, .T, .view_ofs_z and the dm6_door record; per-map counts (Table B.3); and a seven-step recipe for a new map. New tool workflow/tools/waypoints.py (standard library) parses the files against the grammar, counts per map and with --check reproduces every count in example.md section 1; results in [research/waypoints.md](research/waypoints.md). Findings: the unnamed bits 1, 2, 8 and SHORT_HAZARD are never tested by value but are not inert, because any non-zero chosen description makes .path_state non-zero and frogbot_marker_touch then skips BestLook (C29; C27 qualified); goals 19-24 are preassigned by six item spawn functions, so file goal counts understate run-time goals (C30); one queued entity per map has no zone or links; 0.13's SAVED_DESCRIPTION is a save mask. Corrected example.md (section 1 row label 'reads' to 'names'; dm4 has 24 descriptions with a bit tested by name; correction note on findings 3 and 4). Classification ledger points to the counts; nothing was classified.

**Decisions**

- The appendix states that bits 1, 2, 8 and SHORT_HAZARD have no reader by value but still suppress BestLook (C29), rather than calling them inert as the task text and C27 did.
- The three-line excerpt is two whole lines of map_dm6.qc plus the m121 record cut from line 24, marked with an omission comment.
- Appendix B does not link to Chapter 2, which does not exist yet; Chapter 2 links here.
- The script is cited in Table B.3's note by repository path; its output and the corrections live in research/waypoints.md.
- Delivered the new appendix as a whole file inside update.zip (Jason's standing preference: no manual edits).

**Checks**

- python3 workflow/tools/waypoints.py --check: every count in example.md section 1 matches for dm4, dm6 and ztndm3; no grammar or consistency problem in any file.
- Every reader in Table B.2 and section B.6 located by searching all 0.12c .qc files outside #ifdef MANUAL and reading the lines (botai.qc, botphys.qc, botthink.qc, botutil.qc, combat.qc, items.qc, client.qc).
- All 19 AddToQue call sites confirmed to be spawn functions; FL_MARKER set sites read.
- 0.13 SAVED_DESCRIPTION use checked in 0.13 manual.qc.
- make finish (book check) run; Hugo not rendered.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: thud_touch and the FL_THUD/FL_ONGROUND handshake with MOVETYPE_STEP remain untraced; Chapter 7 owns them.
- Map: F labels over-include; Chapters 5 and 6 confirm which id movers and traps a bot reaches on the three maps before naming them.
- Map: the server-option rule is new; if option-gated branches are numerous Chapter 9 reports a second partition.
- Map: whether item spawn functions serve as goal markers is to be confirmed by the Chapter 2 core.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the claim that a marker's point equals its origin (absmin + view_ofs) rests on the engine's one-unit box widening read from memory; Chapter 2 confirms it.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The legend figure is not yet in the manuscript; core_01 places it.
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- C29: Chapters 5 and 6 should state once that any non-zero chosen description skips BestLook, and say whether it matters on dm6 (88 links with only unnamed bits).
- C30: goals 19-24 come from item spawn code in items.qc; the chapter that owns item spawn functions (Chapter 4) classifies them.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.

## 11. [Write the chapter's code walkthrough — Chapter 1 — One server frame for one bot](prompts/03_framework/core_01.md)

Wrote Chapter 1, One server frame for one bot ([content/docs/01-one-server-frame.md](../content/docs/01-one-server-frame.md), weight 10), from the stored 0.12c source: the opening question and answer; the frame as a timeline (new Figure 1.2, static/figures/f01_frame_timeline.svg, generator workflow/tools/frame_timeline_svg.py, rendered and checked in color, grayscale and at print width) preceded by the legend as Figure 1.1; Table 1.1 naming every function on the path with file, caller, stage and lineage; how a bot is a pool entity on Field's client list (InitFrogbots, AddBot, EntityAt, ClientConnect_apply, Add_client, AddToList); StartFrame's QuakeWorld branch with each constant classified; a 39-line FrameAI skeleton and Table 1.2 sending each inline block to its chapter with line ranges; SetAttribs whole with Table 1.3 (formula, range, unit, consumer, chapter); the bot branch of PutClientInServer; death and respawn as a text state sketch with id's death machinery by contract; the dm6 duel from AddBot to the first think; Table 1.4 of decisive inputs; one sentence each for the cut code; and one 0.13 paragraph. Findings: the `if (postphysics)` gate is load order, true on every map, not map data (C33; the brief, four future prompts and example.md corrected); a bot's first think does not call LocateMarker, because its waypoint is the spawn spot for 5 s (C36, example.md beat 1 corrected); above skill 100 SetAttribs leaves .accuracy unset, so it keeps the pool entity's previous value (C34, for Chapter 6); .firing_reflex is exactly 1/.mouse_accel; the think pass also serves human clients (C37); the QuakeWorld CopyToBodyQue is id's code as modified by Field, not Field's (chapter_map.md row corrected). Ledger: classification.md gains a Chapter 1 section (map data 1, tuned 8, derived 4, skill 10, general logic 4; server options 2). Claims C31-C38 added; C08 and C09 point to the chapter. Introduction: one sentence corrected manually (a bot is not a connected client).

**Decisions**

- The frame timeline is drawn as a finished SVG now, so that the legend (Figure 1.1) sits where the reader meets the first diagram; the bot life cycle stays a text sketch for the teaching pass (teach_01) to draw.
- Excerpts show the source's leading tabs as four spaces and drop CRLF line ends; recorded in the style guide's code-excerpt convention.
- Classified StartFrame's `if (postphysics)` as general logic rather than map data (C33) and edited the Chapter 1 focus in brief.json and the four remaining Chapter 1 rows of plan.json to match; core_01's own row is left as issued.
- The stuck-bot recovery inside FrameAI's third pass and the ground-flag handling are classified by Chapter 7, which owns the pre-think emulation; added to chapter_map.md §3 with the human-client think branch (Chapter 3).
- Corrected chapter_map.md §4: CopyToBodyQue has a separate QuakeWorld definition on the frame path, labeled id's code as modified by Field.
- Introduction sentence about player slots changed by manual edit (a Frogbot counts against the player limit and shows on the scoreboard but is not a connected client), to agree with C08 and Chapter 1.

**Checks**

- make begin; python3 workflow/publication/book.py check passes on the staged book (figures, tables, anchors, links).
- Every excerpt is assembled by script from the stored source by line range (world.qc 234-290, botai.qc 1662-2347, botimp.qc 32-68, client.qc 601-669), with omissions marked; FrameAI skeleton 39 lines.
- Every line range in Table 1.2 and every file:line in the classification rows re-read against the stored 0.12c source.
- 0.13 statements re-read in workflow/code/0.13/src world.qc, botimp.qc, botphys.qc, botthink.qc and client.qc.
- Figure f01_frame_timeline.svg rendered with headless Chrome and inspected in color, grayscale and at 446 px (118 mm) wide; labels fit.
- Hugo not available here: the chapter's rendering (tables, KaTeX in Table 1.3, the text sketch) is unchecked.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: thud_touch and the FL_THUD/FL_ONGROUND handshake with MOVETYPE_STEP remain untraced; Chapter 7 owns them.
- Map: F labels over-include; Chapters 5 and 6 confirm which id movers and traps a bot reaches on the three maps before naming them.
- Map: the server-option rule is new; if option-gated branches are numerous Chapter 9 reports a second partition.
- Map: whether item spawn functions serve as goal markers is to be confirmed by the Chapter 2 core.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the claim that a marker's point equals its origin (absmin + view_ofs) rests on the engine's one-unit box widening read from memory; Chapter 2 confirms it.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- C29: Chapters 5 and 6 should state once that any non-zero chosen description skips BestLook, and say whether it matters on dm6 (88 links with only unnamed bits).
- C30: goals 19-24 come from item spawn code in items.qc; the chapter that owns item spawn functions (Chapter 4) classifies them.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- C31: FrogbotPostPhysics running after the bots move is inferred from entity order, not checked against engine source; MOVETYPE_STEP's engine move and thud_touch are Chapter 7's.
- C34: above skill 100 .accuracy is not set by SetAttribs; Chapter 6 should state what SetFireButton then does at skill 101-200 (fresh entity: 0; reused entity: stale value).
- C37: Chapter 3 should say what reads a human client's .enemy and touch marker, which FrameAI's think pass maintains.
- Chapter 7 classifies the stuck-bot recovery in FrameAI's third pass (unstick_time against numberofclients, JUMPSPEED, impulse 11).

**Manual**

- content/docs/00-introduction.md

## 12. [Write the chapter's code walkthrough — Chapter 2 — The waypoint graph and its route times](prompts/03_framework/core_02.md)

Chapter 2 (content/docs/02-the-waypoint-graph.md, weight 20) written: 12 sections, five tables, 39 verbatim source excerpts, text sketches in place of SVGs, one In 0.13 paragraph. Records updated: classification ledger (Chapter 2 section), claims C39-C48 and C12, source L22, chapter map, example findings.

**Decisions**

- StartItem and PlaceItem are homed in Chapter 2 (chapter_map.md section 4), since item spawn functions are goal markers (C47).
- Figures are text sketches (call graph, dm6 fragment); drawing is left to the teaching pass.
- Classification counts for Chapter 2 at default settings: 9 map data, 7 tuned, 4 derived, 0 skill, 7 general logic, 1 server-option row. LoadMarkers dispatch stays counted in Chapter 1.
- Random-graph figures from route_model.py stay out of the book.

**Checks**

- Extracted project.zip; next.md names core_02; make begin ran before edits.
- workflow/tools/check_excerpts.py (new): Chapter 2, 39 segments match the stored source and 0 do not; Chapter 1, 4 and 0.
- Per-map N, links, D, zones, goals, .T, view_ofs_z recounted by grep and workflow/tools/waypoints.py --check.
- Table 2.5 class counts recomputed by script from the table.
- workflow/tools/route_model.py: loader emulation on 30 random dm6-sized graphs; goal, zone and sub-zone tables equal Dijkstra; two-level estimate never below the true shortest; exact for 93% of reachable pairs; 2 to 3 frames. Not dm6 data.
- Engine link widening read from id's WinQuake world.c SV_LinkEdict through a summarising fetch (NetQuake copy).

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: thud_touch and the FL_THUD/FL_ONGROUND handshake with MOVETYPE_STEP remain untraced; Chapter 7 owns them.
- Map: F labels over-include; Chapters 5 and 6 confirm which id movers and traps a bot reaches on the three maps before naming them.
- Map: the server-option rule is new; if option-gated branches are numerous Chapter 9 reports a second partition.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- C29: Chapters 5 and 6 should state once that any non-zero chosen description skips BestLook, and say whether it matters on dm6 (88 links with only unnamed bits).
- C30: goals 19-24 come from item spawn code in items.qc; the chapter that owns item spawn functions (Chapter 4) classifies them.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- C31: FrogbotPostPhysics running after the bots move is inferred from entity order, not checked against engine source; MOVETYPE_STEP's engine move and thud_touch are Chapter 7's.
- C34: above skill 100 .accuracy is not set by SetAttribs; Chapter 6 should state what SetFireButton then does at skill 101-200 (fresh entity: 0; reused entity: stale value).
- C37: Chapter 3 should say what reads a human client's .enemy and touch marker, which FrameAI's think pass maintains.
- Chapter 7 classifies the stuck-bot recovery in FrameAI's third pass (unstick_time against numberofclients, JUMPSPEED, impulse 11).
- C48: the QuakeWorld dropper/world-think timing is inferred (worldspawn assumed before the first StartFrame); Chapter 1 line 60 holds for NetQuake only. Needs a run to confirm.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.

## 13. [Write the chapter's code walkthrough — Chapter 3 — Noticing and choosing an enemy](prompts/03_framework/core_03.md)

Wrote Chapter 3, Noticing and choosing an enemy ([content/docs/03-noticing-an-enemy.md](../content/docs/03-noticing-an-enemy.md), weight 30), from the stored 0.12c source: the question and answer; three ways in (FrameAI's SetEnemy block at a think, Field's sound wrapper at a sound, T_Damage's block at a hit) as a six-node text sketch; Table 3.1 naming every function with file, caller, stage and lineage; Table 3.2 of fields and globals; BestEnemy's scoring lines; the SetEnemy block in two excerpts; Visible_infront whole; NonTeleport and the lookcheat path; the sound wrapper with check_sound and the renamed builtin; the T_Damage block; the dm6 duel; Table 3.3 of decisive inputs; one In 0.13 paragraph. Findings: the bot chooses its enemy without perceiving anyone, because BestEnemy reads every candidate's last touched waypoint with no visibility test (C49); hearing never chooses an enemy and does not cross walls, it only turns a listener toward a source that is already its enemy, within 1000 units and in line of sight (C50), so the brief's wording was corrected; BestEnemy's 'spare the current enemy' test is dead at every call site, yet SetEnemy never re-chooses while the enemy is seen, so choice is sticky (C49, C53); enemies also change through T_Damage and SetMouse's aim trace (C53); no skill field is read on the noticing path (C51); the look cheat succeeds unless the target's way into the bot's zone starts at a teleporter entrance (C52); example.md beat 2 had the route direction reversed, and in the duel hearing gains at most one think (C55). Ledger: classification.md gains a Chapter 3 section (map data 1, tuned 9, derived 2, skill 0, general logic 13; server options 2). Claims C49-C55 added; C13 and C37 updated.

**Decisions**

- NOTARGET_ENEMY is classified as map data, because it comes from the DIFFICULT and DM6_DOOR bits of the chosen link (reversible).
- The T_Damage enemy switch (combat.qc 144-158) and SetMouse's aim-trace switch (botai.qc 2071-2081) are explained or classified in Chapter 3 because they write .enemy; their homes stay in Chapter 6 (chapter_map.md section 3).
- BestEnemy's two route-time terms carry an implicit weight of 1; with no literal to classify, the sum is recorded as general logic over map data.
- The flow is a text sketch; the visual pass draws it.
- The brief and the four later Chapter 3 prompts were reworded: hearing turns a listener toward its existing enemy; it does not alert bots to new enemies.

**Checks**

- make begin before edits; workflow/tools/check_excerpts.py on Chapter 3: 11 segments match, 0 do not.
- workflow/publication/book.py check passes.
- Scanned every .qc file of 0.12c outside comments: 106 calls to sound in 11 files, each in a function that assigns msg_entity earlier; 5 more five-argument calls lie in comments in teamplay.qc.
- Lineage classes read from lineage.json for check_sound, sound, BestEnemy, NonTeleport, Visible_360, Visible_infront (new), T_Damage (replaced, 274 of 615 tokens id's), button_fire, multi_trigger, play_teleport (modified).
- Read 0.13 botenemy.qc (check_sound, sound, BestEnemy) and botutil.qc (Visible_360, Visible_infront); grep of the 0.13 tree finds no lookcheat.
- Hugo is not installed here; the chapter was not rendered.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: thud_touch and the FL_THUD/FL_ONGROUND handshake with MOVETYPE_STEP remain untraced; Chapter 7 owns them.
- Map: F labels over-include; Chapters 5 and 6 confirm which id movers and traps a bot reaches on the three maps before naming them.
- Map: the server-option rule is new; if option-gated branches are numerous Chapter 9 reports a second partition.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- C29: Chapters 5 and 6 should state once that any non-zero chosen description skips BestLook, and say whether it matters on dm6 (88 links with only unnamed bits).
- C30: goals 19-24 come from item spawn code in items.qc; the chapter that owns item spawn functions (Chapter 4) classifies them.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- C31: FrogbotPostPhysics running after the bots move is inferred from entity order, not checked against engine source; MOVETYPE_STEP's engine move and thud_touch are Chapter 7's.
- C34: above skill 100 .accuracy is not set by SetAttribs; Chapter 6 should state what SetFireButton then does at skill 101-200 (fresh entity: 0; reused entity: stale value).
- Chapter 7 classifies the stuck-bot recovery in FrameAI's third pass (unstick_time against numberofclients, JUMPSPEED, impulse 11).
- C48: the QuakeWorld dropper/world-think timing is inferred (worldspawn assumed before the first StartFrame); Chapter 1 line 60 holds for NetQuake only. Needs a run to confirm.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3/6: in T_Damage a bot hurt by its own weapon passes the firepower test with attacker == targ and may set .look_object to itself; untraced, for Chapter 6.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.

## 14. [Write the chapter's code walkthrough — Chapter 4 — Choosing what to go for](prompts/03_framework/core_04.md)

Wrote Chapter 4, Choosing what to go for ([content/docs/04-choosing-a-goal.md](../content/docs/04-choosing-a-goal.md), weight 40), from the stored 0.12c source: the question and answer; the SetGoalentity block and the 2 + random() s refresh; an eight-node text sketch of the scoring flow; Table 4.1 naming every function with file, caller, stage and lineage (Field's goal functions in id's items.qc and client.qc said plainly); Table 4.2 of fields and globals; the candidates (24 goal numbers, dropped backpacks, the enemy); goal_armor2, UpdateTotalDamage's opening, UpdateWeapons' desire lines and goal_client as excerpts with Table 4.3 of every desire function; EvalGoal's scoring lines with the score as a displayed formula; the three zeroing tests; EvalGoal2's chaining; refresh events; the dm6 duel's goal change; Table 4.4 of 24 tuned constants and Table 4.5 of decisive inputs; one In 0.13 paragraph. Findings: armor and health desires are derived from id's armor and pickup rules (the gain in damage absorbable), with two tuned doublings; weapons, ammunition, powerups and the enemy are a hand-tuned table, and most item desires add the enemy's desire, so the bot fetches to deny (C57, C58); candidates are only the nearest member of each of 24 goal numbers, so an item the map file does not number is never a goal (C56); the pentagram and biosuit are never goals (C58); the 'teammate discount' is a zeroing that fires only under teamplay (C60); EvalClient2 lacks the 'don't pick twice' guard, so a nearby enemy that is the best goal blocks chaining (C61); example.md beats 3 and 4 corrected: armor and powerups outrank the launcher at spawn, the human opponent's .enemy is the bot, and the launcher stays a candidate after pickup (C63); in 0.13 the enemy is never a goal (C65). Ledger: classification.md gains a Chapter 4 section (map data 2, tuned 24, derived 5, skill 2, general logic 15; server options 6). Claims C56-C65 added; C30 classified and pointed to the chapter. Chapter map: LocateDynamicItem home and the weapon-update row added. Three manual edits link Chapters 2 and 3 to the new chapter.

**Decisions**

- Lineage labels follow the lineage.md section 10 mapping; replaced functions (DropBackpack, health_touch, armor_touch, powerup_touch) stay Field's code with the surviving share of id's text stated, as Chapter 3 did for T_Damage.
- Item respawn times are classed as general logic (game state under id's rules), and the deathmatch-2/3/5 variations as server options.
- G19-G24 by item kind are classed as general logic (same on every map); goal numbers 1-18 as map data. Closes the C30 open item.
- The teammate test is a server option (teamplay), not a tuned discount; brief.json and the four future Chapter 4 prompts reworded.
- Excerpts were generated from the stored source by script (leading tabs to four spaces, CRLF dropped, mid-line tabs kept), per the Chapter 1 rule.
- No SVG: the scoring flow is a text sketch for the visual pass.

**Checks**

- make begin ran once before edits; workflow/next.md and plan.json head both name core_04, so no stale prompt.
- Read botai.qc UpdateGoal, EvalGoal, EvalGoal2, UpdateGoalEntity, UpdateTotalDamage, UpdateWeapons, FrameAI 1793-1920 and 2178-2210; items.qc goal functions, spawn and touch functions, lose_artifact_*, DropBackpack, InitDynamicItem, LocateDynamicItem; client.qc goal_client, goal_client6, ClientConnect_apply, NewItems, ResetItems; marker.qc check_marker and Z1_marker; botimp.qc SetAttribs and InitParameters; combat.qc armor rule.
- Compared DropBackpack and item respawn literals with id's QuakeWorld items.qc (workflow/code/id_qw).
- Read 0.13 botgoals.qc (UpdateGoal, EvalGoal, EvalGoal2, UpdateGoalEntity) and marker_util.qc check_marker for the contrast paragraph.
- Recomputed the dm6 duel desires at spawn and after the pickup by hand from UpdateWeapons, UpdateTotalDamage and the goal functions.
- Lineage labels taken from code_inventory.json lineage_QUAKEWORLD for every function in Table 4.1.
- Ledger rows counted by script: map data 2, tuned 24, derived 5, skill 2, general logic 15 (one over map data), server option 6; Table 4.5 note matches.
- make finish (book and queue checks) run on the staged copy.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: thud_touch and the FL_THUD/FL_ONGROUND handshake with MOVETYPE_STEP remain untraced; Chapter 7 owns them.
- Map: F labels over-include; Chapters 5 and 6 confirm which id movers and traps a bot reaches on the three maps before naming them.
- Map: the server-option rule is new; if option-gated branches are numerous Chapter 9 reports a second partition.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- C29: Chapters 5 and 6 should state once that any non-zero chosen description skips BestLook, and say whether it matters on dm6 (88 links with only unnamed bits).
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- C31: FrogbotPostPhysics running after the bots move is inferred from entity order, not checked against engine source; MOVETYPE_STEP's engine move and thud_touch are Chapter 7's.
- C34: above skill 100 .accuracy is not set by SetAttribs; Chapter 6 should state what SetFireButton then does at skill 101-200 (fresh entity: 0; reused entity: stale value).
- Chapter 7 classifies the stuck-bot recovery in FrameAI's third pass (unstick_time against numberofclients, JUMPSPEED, impulse 11).
- C48: the QuakeWorld dropper/world-think timing is inferred (worldspawn assumed before the first StartFrame); Chapter 1 line 60 holds for NetQuake only. Needs a run to confirm.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3/6: in T_Damage a bot hurt by its own weapon passes the firepower test with attacker == targ and may set .look_object to itself; untraced, for Chapter 6.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4/6: armor_touch sets HURT_SELF when the bot touches armor that is its goal but cannot be taken (reached through goal_armor2/goal_armorInv's denial branch); Chapter 6 should trace what SetFireButton and SelectWeapon then do.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).

**Manual**

- content/docs/02-the-waypoint-graph.md
- content/docs/03-noticing-an-enemy.md

## 15. [Write the chapter's code walkthrough — Chapter 5 — Following a route through the waypoints](prompts/03_framework/core_05.md)

Wrote Chapter 5, Following a route through the waypoints ([content/docs/05-following-a-route.md](../content/docs/05-following-a-route.md), weight 50), from the stored 0.12c source: the question and answer; the SetPath block and a text sketch of the path-step state diagram; Table 5.1 naming every function with file, caller, stage and lineage; Table 5.2 of fields and globals; how a bot knows where it is (marker_touch, check_marker, the 5 s fallback to LocateMarker); the four cases in which a touch starts no new step; EvalPath's tests and score in four excerpts with a table of the route-time cases; the explosion and teleporter alerts and the predicted rocket; committing to a link, the dm6 door task and the look target; SetArrows (hazard hold, following, dodging, the lost way) and BestArrowForDirection's selection; Table 5.3 of description bits with effects and per-map counts; id's movers by contract; the dm6 duel from m121 to m58; Table 5.4 of 15 tuned constants and Table 5.5 of decisive inputs; one In 0.13 paragraph. Findings: the bot chooses the quickest improving link only to within the up-to-3-point spread of direction and random(), and skill's lookahead_time matters only against non-improving links (C66); a LOOKAHEAD link's total leaves out its second link's time, 0.519 s on m121 -> m57 (C67); a dangerous link loses its route-time term as well as 2.5 points, so it is taken only when no safe link improves (C70); grenades alert only in their last 1.5 s; the rocket prediction fires only when the enemy cannot see the bot (C69); a bot that would be early dawdles (C73); an edge holding the key makes the link DIFFICULT, then abandons it with probability 0.5 per think (C74); dodging needs a player look target facing within 90 degrees and is zero at skill 0, and the wall side-step lives inside the dodge test (C71); the eight-arrow choice uses VelocityForArrow's own diagonal, error at most 24.4 degrees (C72); only the dm6 door chain is a confirmed id mover on a supported map (C76); at a player goal's waypoint the bot may stand still for 0.3 s steps (C77). C29 answered: 62% of dm6 links, 92% of dm4's and 98% of ztndm3's let the bot choose a new look target. The brief's 0.13 wording 'route_lookup.qc replaces much of the runtime arithmetic' was not supported and was corrected in brief.json and the future plan rows (C75). Ledger: classification.md gains a Chapter 5 section (map data 8, tuned 15, derived 4, skill 2, general logic 15; server options 0). Claims C66-C77 added; C10 and C29 updated. Chapter map: teleport_touch home added, 0.13 row and open item updated. example.md beat 5 corrected. Four manual edits link Chapters 2, 3 and 4 and fix Appendix B's DIFFICULT row.

**Decisions**

- teleport_touch (triggers.qc, Field's replacement of id's function) gets its home in Chapter 5, because it writes a teleporter's .arrow_time, read by EvalPath, and re-locates bots heading for it.
- Of id's movers in the brief, only the dm6 door chain (door_killed, door_use, door_go_up, door_go_down, SUB_CalcMove, SUB_UseTargets) is named by contract; buttons, triggers, secret doors, lasers and spikeshooters get one sentence, because the stored files cannot confirm that dm4, dm6 or ztndm3 contain them.
- The brief and four future prompts said route_lookup.qc replaces much of the runtime arithmetic in 0.13; the 0.13 source shows EvalPath's comparison unchanged and the new next-marker tables read only at load, so the wording was corrected (C75).
- The 18-unit HIGH_ENOUGH margin and BestArrowForDirection's 0.875 are classified as derived constants (engine step height, inferred; VelocityForArrow's diagonal); grenade 2.5 s and rocket 5 s alert ends as derived from id's fuse and lifetime.
- Appendix B Table B.2 called SetArrows line 1928 'handling of a stuck bot'; it is the abandonment of a link while an edge check holds the key, and the dodge test is line 1961. Corrected by a manual edit.

**Checks**

- workflow/tools/check_excerpts.py on content/docs/05-following-a-route.md: 18 segments match, 0 do not.
- workflow/publication/book.py check: passed.
- Every [text](file#anchor) link in the new chapter resolves to an explicit anchor in an existing file (script check).
- pandoc --fail-if-warnings markdown to HTML on the new chapter: no warnings; 6 tables. Hugo is not installed here, so the site was not rendered.
- workflow/tools/waypoints.py --check: passed; Table 5.3 counts and the link totals (331, 446, 467) taken from its output.
- Route-time arithmetic of §5.11 recomputed from Table 2.4 (0.8033, 1.1676, 1.6866, 28.83).
- Lineage labels from lineage.json QUAKEWORLD rows for every function in Table 5.1.
- 0.13 contrast read from botpath.qc EvalPath and frogbot_marker_touch, botthink.qc dodge, botimp.qc SetAttribs, route_lookup.qc; callers of the next-marker tables found by grep only.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: thud_touch and the FL_THUD/FL_ONGROUND handshake with MOVETYPE_STEP remain untraced; Chapter 7 owns them.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 confirms which traps a bot reaches; buttons, triggers, secret doors, lasers, spikeshooters and teleporters on dm4, dm6 and ztndm3 need the BSP entity lists.
- Map: the server-option rule is new; if option-gated branches are numerous Chapter 9 reports a second partition.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- C31: FrogbotPostPhysics running after the bots move is inferred from entity order, not checked against engine source; MOVETYPE_STEP's engine move and thud_touch are Chapter 7's.
- C34: above skill 100 .accuracy is not set by SetAttribs; Chapter 6 should state what SetFireButton then does at skill 101-200 (fresh entity: 0; reused entity: stale value).
- Chapter 7 classifies the stuck-bot recovery in FrameAI's third pass (unstick_time against numberofclients, JUMPSPEED, impulse 11).
- C48: the QuakeWorld dropper/world-think timing is inferred (worldspawn assumed before the first StartFrame); Chapter 1 line 60 holds for NetQuake only. Needs a run to confirm.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3/6: in T_Damage a bot hurt by its own weapon passes the firepower test with attacker == targ and may set .look_object to itself; untraced, for Chapter 6.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4/6: armor_touch sets HURT_SELF when the bot touches armor that is its goal but cannot be taken (reached through goal_armor2/goal_armorInv's denial branch); Chapter 6 should trace what SetFireButton and SelectWeapon then do.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- C29: Chapter 5 §5.7 states the effect and the per-map shares; Chapter 6 should link there rather than restate it.
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: 18 units as the engine's step height (HIGH_ENOUGH) and the NetQuake back-arrow rule after a teleport are inferred, not checked against engine source.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 5/6: SetArrows' dodge reads the look target's .firepower and needs the look target to face the bot; Chapter 6 should say that a look target chosen by hearing or T_Damage therefore also sets dodging.

**Manual**

- content/docs/02-the-waypoint-graph.md
- content/docs/03-noticing-an-enemy.md
- content/docs/04-choosing-a-goal.md
- content/docs/appendix-b-waypoint-format.md

## 16. [Write the chapter's code walkthrough — Chapter 6 — Looking, aiming and firing](prompts/03_framework/core_06.md)

Wrote Chapter 6, Looking, aiming and firing ([content/docs/06-looking-and-firing.md](../content/docs/06-looking-and-firing.md), weight 60), from the stored 0.12c source: the question and answer; an eight-stage text sketch of the look-aim-fire pipeline showing where each skill field enters; Table 6.1 naming every function with file, caller, stage and lineage; Table 6.2 of fields and globals; BestLook and EvalLook; SetMouse's aim point, tracking, lead and turning accelerations; the turning block of PlayerPostThink_apply; SelectWeapon, DesiredWeapon's bands, RocketSafe and CheckNewWeapon; the fire think and SetFireButton's gates, blast check, accuracy and cheat_aim lines (21 verbatim excerpts, all checked by check_excerpts.py); Table 6.3 of id's weapon and damage machinery by contract with lineage; Table 6.4 skill field, formula and effect; the dm6 duel's engagement and one rocket; Table 6.5 of 14 tuned constants and Table 6.6 of decisive inputs; one In 0.13 paragraph. Findings: the bot adds no random error to its aim; it aims through an emulated mouse (acceleration from the error, friction, feed-forward tracking, rounding to 360/256 degrees) and misses because it fires within a random tolerance u^2 (accuracy + 1440/(d-16)) before the view settles (C78); BestLook never picks the enemy, it looks one step beyond the next waypoint toward the enemy or the motion (C79); RocketSafe's slope is derived from T_RadiusDamage but its intercept 80 is tuned (derived 60), and it only prevents suicide (C80); the brief's 'rocket-jump special case' is HURT_SELF, a rocket at the floor to wear down armor so the bot can take an armor item (C81); cheat_aim bends the shot, not the view (C82); above skill 100 a fresh pool entity fires less readily than at skill 100 until about skill 134 (C83, answers C34); prediction_error is not on this path (C84); SetFireButton measures errors to a player's absmin + view_ofs, 16-17 units off its origin (C85); a bot hurt by its own splash makes itself its look target and loses its aim for at least one think (C86, answers the Chapter 3/6 item); a fast turn releases the movement key (C87); DesiredWeapon's order, no water test, stale global (C88); 0.13 contrast (C89). Ledger: classification.md gains a Chapter 6 section (map data 5, tuned 14, derived 10, skill 7, general logic 16; server options 4). Claims C78-C89 added; C09, C10 and C34 updated. Brief and future plan rows corrected (HURT_SELF wording, prediction_error, rl_pref as server option, BestLook inline in 0.13). Chapter map: armor_touch HURT_SELF row, SetWeapon note, 0.13 row. example.md beat 8 corrected. Three manual edits link Chapters 1, 3 and 5 to the new chapter.

**Decisions**

- Classified rl_pref as a server option, not a tuned constant as the prompt said: it is a gamemode bit set by SetGame (botimp.qc 78) and off at default settings (example E2).
- Classified DesiredWeapon's lightning-gun band (600) as derived from W_FireLightning's 600-unit trace, and the same 600 for the other close weapons as tuned.
- RocketSafe's splash estimate is split: slope 0.25 derived from T_RadiusDamage's rules, intercept 80 tuned (the derived value would be 60).
- Left .prediction_error out of the chapter's skill count (it is not read on this path) and said so under Table 6.4; corrected the brief and future prompts.
- Replaced 'rocket-jump special case' by the HURT_SELF self-damage shot in the brief and future prompts; the purpose (taking armor) is stated as inference.
- Labeled weapons.qc and combat.qc functions by lineage.json: W_Attack, W_ChangeWeapon, W_FireSpikes, FireBullets (QW), T_Damage and T_RadiusDamage are Field's code that replaces id's; the chapter says so in Tables 6.1 and 6.3 rather than calling all of them id's.
- SetWeapon (CTF-marked) is on the weapon-change path; kept its cut row and named it once in §6.12.
- Pitch limits 78.75 and -71.71875 recorded as tuned with an inferred, unchecked link to the engine's pitch range.
- No turning-time figure published: a quick throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel, so the chapter describes the mechanism only.
- The pipeline diagram is a text sketch; the visual pass draws it.

**Checks**

- make begin run once before edits; workflow/next.md named core_06.
- workflow/tools/check_excerpts.py: content/docs/06-looking-and-firing.md 21 segments match, 0 do not; Chapters 1, 3 and 5 still match after the manual edits.
- workflow/publication/book.py check passed on the staged copy.
- Every line locator in Tables 6.1, 6.5 and 6.6 and in classification.md was read in the stored 0.12c source; lineage labels taken from code_inventory.json lineage_QUAKEWORLD (lineage_QUAKE for FixedAngle).
- 0.13 contrast read from workflow/code/0.13/src botimp.qc SetAttribs, botpath.qc 507-560, botweap.qc SetFireButton, botthink.qc 381-436.
- Hugo rendering not run in this chat.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: thud_touch and the FL_THUD/FL_ONGROUND handshake with MOVETYPE_STEP remain untraced; Chapter 7 owns them.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Map: the server-option rule is new; if option-gated branches are numerous Chapter 9 reports a second partition.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- C31: FrogbotPostPhysics running after the bots move is inferred from entity order, not checked against engine source; MOVETYPE_STEP's engine move and thud_touch are Chapter 7's.
- Chapter 7 classifies the stuck-bot recovery in FrameAI's third pass (unstick_time against numberofclients, JUMPSPEED, impulse 11).
- C48: the QuakeWorld dropper/world-think timing is inferred (worldspawn assumed before the first StartFrame); Chapter 1 line 60 holds for NetQuake only. Needs a run to confirm.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: 18 units as the engine's step height (HIGH_ENOUGH) and the NetQuake back-arrow rule after a teleport are inferred, not checked against engine source.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.

**Manual**

- content/docs/01-one-server-frame.md
- content/docs/03-noticing-an-enemy.md
- content/docs/05-following-a-route.md

## 17. [Write the chapter's code walkthrough — Chapter 7 — Moving like a player](prompts/03_framework/core_07.md)

Wrote Chapter 7, Moving like a player ([content/docs/07-moving-like-a-player.md](../content/docs/07-moving-like-a-player.md), weight 70), from the stored 0.12c source and id's GPL engine source (new L23): the question and answer; a seven-stage text sketch of one frame of movement across the engine boundary; Table 7.1 naming every function with file, caller, stage and lineage; Table 7.2 of fields and globals; the engine's MOVETYPE_STEP contract and the ground-flag handshake with thud_touch, traced for the first time (excerpts of the pre-think pass, thud_touch and FrogbotPostPhysics); the water state hidden from the engine; DoFriction and edge friction; VelocityForArrow's keys and acceleration (two excerpts) with the air rule and water; air turning on DIFFICULT links; PlayerPreThink_apply's water, jump and damage blocks and the gravity correction; obstruction and the walkmove step retry (excerpt); PlayerPostThink_apply's landing and powerup blocks and player_run by contract; Table 7.3 of engine rules and their QuakeC copies; the dm6 duel crossing m57 -> m122; Table 7.4 of 6 tuned constants and Table 7.5 of decisive inputs; one In 0.13 paragraph and one labeled paragraph on today's KTX bots. 9 excerpt segments, all checked by check_excerpts.py. Findings: the engine moves a MOVETYPE_STEP entity only without FL_ONGROUND, so Field removes the flag before every move and the engine slides even a walking bot as if falling; thud_touch hides fresh landings from the engine's monster thud and FrogbotPostPhysics restores the flag (C90); zeroing the water state suppresses the engine's monster splash and Field's own probes replace it (C91); the frame order and the ground, air and friction formulas are the engine's (C92); stopspeed 100 and NetQuake's edge factor 2 are literals a server cannot change, gravity is forced to 800, and the bot's sv_accelerate never drops below 10 although the cvar may (C93); in both builds a bot in water follows NetQuake's rules, not QuakeWorld's, and the QuakeWorld build's lack of edge friction matches QuakeWorld's own edge test, which does not fire on a floor (C94); the step retry lets an airborne bot out of water climb an 18-unit lip, unlike either engine (C95); DIFFICULT air turning chooses any horizontal wish direction, not a key, and turns faster at higher frame rates (C96); .swim_arrow is never written, so vertical swimming is dead code (C97); NetQuake DoubleFriction reads a stale .postvelocity for bots (C98); from rest a bot reaches 320 units/s in about 0.15 s and lags TravelTime by 10-17 units (C99); 0.13 contrast corrected (C100). No skill field is read on the movement path. Ledger: classification.md gains a Chapter 7 section (map data 3, tuned 6, derived 11, skill 0, general logic 9; server options 1; rows already counted in Chapters 1 and 2 marked). Claims C90-C100 added; C08, C24, C31 and C72 updated (C31's entity order now confirmed in engine source; C72's NetQuake teleporter rule checked). Source L23 added. Brief and future plan rows for Chapters 7 and 8 corrected (0.13 wording, the handshake no longer untraced, sv_gravity forced, C95 for Chapter 8). Chapter map: Chapter 7 note, 0.13 row, open item resolved. example.md beat 6 corrected. Four manual edits: Chapter 1 §1.4 (engine order confirmed, link), Chapter 5 §5.8 (teleporter rule checked), Chapter 6 §6.5 (link), and the bibliography entry id Software (1999).

**Decisions**

- Chapter 7 follows the brief's homes unchanged; CheckParameters keeps its cut row but its movement lines are classified here (chapter_map.md note).
- Engine code is read for the contract from id's 1999 GPL release at commit bf4ac42 and recorded as L23 with file digests; it is not stored in the tree, because engine code is outside the book's scope.
- Rows already counted in Chapters 1 and 2 (acceleration and friction products, stop speed, water gravity correction, sv_maxspeed) are listed in the Chapter 7 ledger but not counted again.
- The water-level probe at 24 below is classified as derived (hull bottom) with the one-unit difference from the engine recorded; the diagonal mix and sv_maxstrafespeed are tuned.
- NetQuake-only rows (DoubleFriction, the teleporter back-key rule, display shadows) are described but not counted; game_qwphysics is a server option.
- The velocity sketch is given in prose with exact numbers (C99) rather than a figure; the visual pass can draw it.
- Four small reader edits are given inline (Chapters 1, 5 and 6 and the bibliography); the new chapter and all records ship in the update.

**Checks**

- make begin run before edits.
- python3 workflow/tools/check_excerpts.py on content/docs/07-moving-like-a-player.md: 9 segments match, 0 do not; on Chapters 1, 5 and 6 after the manual edits: 4, 18 and 21 segments match, 0 do not.
- Every link and anchor in the new chapter resolves to an existing page and heading (script over content/docs).
- Engine contract read in id's source at commit bf4ac42 (L23): QW and WinQuake SV_Physics_Step, SV_FlyMove, SV_Impact, SV_CheckWaterTransition, SV_Physics, SV_RunNewmis, ED_Alloc, PF_walkmove, SV_movestep; WinQuake SV_UserFriction, SV_Accelerate, SV_AirAccelerate, SV_WaterMove, SV_AirMove, SV_WalkMove, SV_Physics_Client, SV_CheckWater; QW pmove PM_Friction, PM_Accelerate, PM_AirAccelerate, PM_WaterMove, PM_AirMove, CheckWaterJump, PlayerMove, PM_PlayerMove; cl_input defaults.
- grep of the whole 0.12c source for writers of .swim_arrow (none), .postvelocity (T_Damage QUAKE block and PlayerPostThink only), .arrow_time2 and .button2.
- Worked numbers of C99 recomputed by hand and with a throwaway script for frame times 0.0125, 0.025, 0.03 and 0.05 s.
- 0.13 VelocityForArrow diffed against 0.12c; 0.13 double_botphysics located in defs.qc, lists.qc, world.qc.
- Nothing was compiled or run; the Hugo site was not rendered.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Map: the server-option rule is new; if option-gated branches are numerous Chapter 9 reports a second partition.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- C48: the QuakeWorld dropper/world-think timing is inferred (worldspawn assumed before the first StartFrame); Chapter 1 line 60 holds for NetQuake only. Needs a run to confirm.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.

**Manual**

- content/docs/01-one-server-frame.md
- content/docs/05-following-a-route.md
- content/docs/06-looking-and-firing.md
- content/docs/98-references.md

## 18. [Write the chapter's code walkthrough — Chapter 8 — Avoiding ledges, gaps and lava](prompts/03_framework/core_08.md)

Wrote Chapter 8, Avoiding ledges, gaps and lava ([content/docs/08-avoiding-hazards.md](../content/docs/08-avoiding-hazards.md), weight 80), from the stored 0.12c source with the engine contract of droptofloor and findradius from id's GPL source (L23): question and answer; an eight-node text sketch of AvoidHazards; Table 8.1 of functions with file, caller, stage and lineage (all Field's code); Table 8.2 of fields and globals; the players removed from the probes by FrameAI's obstacle blocks (C101); the JUMP_LEDGE jump, its 18 to 45.5625-unit window and its control flow (C102); the wall branch and NewVelocityForArrow's 0.15 s hold (C103); FallSpot's box probe and Table 8.3 of fall results (C104); CanJumpOver's exact midpoint simulation (C105), its 84-unit test that counts the bot itself (C106) and its reach (C107); AvoidEdge, lavacheat and RunAlongEdge's mirror (C108, C109); Table 8.4 of engine calls per frame (C110); the dm6 duel's jump onto m57 and the step retry (C111); Tables 8.5 (9 tuned constants) and 8.6; code named once; one In 0.13 paragraph (C112). 6 excerpts, 10 segments, all checked. Findings: only JUMP_LEDGE jumps up; jumps across gaps and lava are simulated by general logic. On the ground the bot refuses any crossing whose landing lies within 84 units of its own centre, so it turns back from gaps wider than its box with a far side within about 80 units (C106, derivation, not run). RunAlongEdge never presses jump (C108). Only lava is a hazard by contents; gaps under 32 units are invisible; a straight edge is noticed when the origin reaches it or 16 units earlier (C104). m121 -> m57 cannot be jumped from m121 (rise 96); the airborne step retry is the margin for early or late contact, and whether this jump uses it depends on E7 (C111). Ledger: classification.md gains a Chapter 8 section (map data 3, tuned 9, derived 5, skill 0, general logic 7; server option 1). Claims C101-C112 added; C28 rehomed to §8.3; C74's limit closed. L23 locators extended. Brief, chapter map and four future Chapter 8 plan rows: 0.13 wording corrected. example.md beat 6 note. One manual edit: Chapter 6 §6.5 broken sentence.

**Decisions**

- Homes unchanged. InitParameters (botimp.qc 124-134), which spawns dropper and platform, keeps its home and is named once in Chapter 8.
- The 18 of the ledge test and the probe's lift is classified derived (inferred STEPSIZE), as Chapter 5 did for HIGH_ENOUGH; the 36-unit fall depth is tuned, with its equality to twice STEPSIZE noted but not used as a rationale.
- The player's box offsets (corners 16, top 32, feet 24, 24.1, the one-unit slab) are one derived row; droptofloor's 256 is derived from the engine; JUMPSPEED is counted in Chapter 7.
- The brief's 0.13 wording 'RunAlongEdge and FallSpot are removed' is corrected in brief.json, chapter_map.md and the four future Chapter 8 plan rows: removed as functions only (C112).
- make begin warned that Chapters 6 and 98 differ from the last proposed manual edits. Both edits are present; Chapter 6 §6.5 has a broken sentence, repaired by one manual edit. The bibliography needed no change.
- No figure was drawn; the AvoidHazards decision diagram is a text sketch for the visual pass.

**Checks**

- make begin run before edits.
- python3 workflow/tools/check_excerpts.py content/docs/08-avoiding-hazards.md: 10 segments match, 0 do not; on Chapter 6 after the manual edit: 21 match, 0 do not.
- Every link and anchor in Chapter 8 resolves to an existing page and heading (script over content/docs).
- Engine contract read at commit bf4ac42: QW pr_cmds.c PF_droptofloor 1013-1036 and PF_findradius 763-793; file digest matches L23 (b04923b9...).
- grep of the 0.12c source for JUMP_LEDGE, SHORT_HAZARD, NOT_JUMP_LEDGE, HIGH_ENOUGH, arrow_time, arrow_time2, obstruction_normal, turning_speed, dropper, platform, UNREACHABLE and game_lava_cheat.
- Arithmetic of C106, C107 and C109 recomputed with a throwaway script (arc points at 320 units/s; reverse-key stopping distance at 0.0125, 0.03 and 0.05 s).
- 0.13 bothazd.qc, botutil.qc, route_calc.qc and botthink.qc read at the lines cited for C112.
- Nothing was compiled or run; the Hugo site was not rendered.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- The data-versus-logic partition is a working answer from a partial reading; chapters must measure it with the classification test.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Map: the server-option rule is new; if option-gated branches are numerous Chapter 9 reports a second partition.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- C48: the QuakeWorld dropper/world-think timing is inferred (worldspawn assumed before the first StartFrame); Chapter 1 line 60 holds for NetQuake only. Needs a run to confirm.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).

**Manual**

- content/docs/06-looking-and-firing.md

## 19. [Write the chapter's code walkthrough — Chapter 9 — Logic, data and constants across the whole bot](prompts/03_framework/core_09.md)

Wrote Chapter 9, Logic, data and constants across the whole bot ([content/docs/09-logic-data-and-constants.md](../content/docs/09-logic-data-and-constants.md), weight 90): question and answer; §9.1 what a ledger row is and its limits; Table 9.1 summing the classification ledger by class and chapter (276 counted rows: map data 32, tuned 92, derived 45, skill 21, general logic 86 with 8 over map data; 17 server options); §9.3 the partition as a finding with the functions behind each count; §9.4 server options; Table 9.2 frame-path tokens by lineage and home chapter with method, the 73-79% headline and the 1.06-plus-QuakeWorld base; §9.5 the load stage off the frame path (61 functions, 22,161 tokens, map files 13,436); §9.6 verdicts on the four competing answers; §9.7 the five-part list of what must travel with the bot; §9.8 one In 0.13 and today paragraph (KTX keeps waypoint files, drops the emulation). No excerpts. Findings: tuned constants are the largest class (33%) and set almost every timer and threshold, and the source explains the figure for at most 4 of 92 (C116); 7 of 32 map-data rows serve the dm6 door (C114); skill reaches looking, aiming, firing, the goal horizon and dodging, never perception, movement or hazards (C115); the bot's own decisions are Field's code throughout, and id's text sits in death, doors, weapons and damage (C117); server options are 6% of rows, so one partition (C118); verdicts in C119; packing list C120. New tool workflow/tools/partition.py reproduces both tables from classification.md, lineage.json and chapter_map.md §4 and checks each chapter's Counts line and the lineage summary. Records: claims C113-C120 and C10, C13, C16-C18, C23, C24 homes or limits; classification.md 'Sums for Chapter 9'; lineage.md finding 7 corrected (centerprint wrapper is commented out; sound is in botai.qc); chapter_map.md decision 5 measured and its open item closed; example.md beat 9 corrected; boundary.md working answer measured; code_check_09 told to rerun the script after code checks 1-8. Manual: re-issued the Chapter 8 chat's §6.5 repair, which this ZIP does not contain, and added a link from Chapter 1 §1.8 to Table 9.1.

**Decisions**

- No second partition: server options are 17 of 293 ledger rows (6%), so Chapter 9 reports one partition at default settings (chapter_map.md decision 5).
- Table 9.2 keeps the headline's frame path (inventory label F); engine callbacks with a home are given as a one-sentence variant (--with-callbacks), which moves only Chapter 5 (57% to 62-65% Field's).
- No excerpt in Chapter 9: no single earlier excerpt carries the verdict better than the tables.
- The brief's sample partition is stated only as the counts support it: tuned constants are not only 'what it wants' but the timers and thresholds of every stage, and skill also reaches the goal horizon and dodging.
- Re-issued the §6.5 manual edit because make begin found Chapter 6 differing from the last proposed edit and the broken sentence is still present in the attached ZIP.

**Checks**

- make begin run before edits; it warned that content/docs/06-looking-and-firing.md differs from the last proposed manual edit; the §6.5 broken sentence is still present, so the edit is re-issued.
- workflow/next.md names core_09 and matches plan.json's queue head.
- python3 workflow/tools/partition.py: every chapter's ledger rows match its stated Counts line; lineage totals by chapter reproduce lineage.json summary.frame_path for both builds (QUAKEWORLD 208 functions, 28,735 tokens; QUAKE 209, 29,201).
- Map-data rows grouped by hand (1 + 8 + 6 + 9 + 1 + 7 = 32); tuned-constant rationale cells read row by row (4 of 92 explain the figure); skill reads listed (11).
- Read in the stored 0.12c source: defs.qc 1155-1330 (builtins and wrappers; centerprint wrapper commented out at 1239-1246), botai.qc 90-99 (sound wrapper), srcnotes.txt point 8.
- python3 workflow/publication/book.py check passes; every link and anchor in Chapter 9 resolves (script over content/docs).
- python3 workflow/tools/check_excerpts.py: Chapter 6 21 segments match, Chapter 1 4 match after the manual edits; Chapter 9 has no excerpts.
- Nothing was compiled or run; the Hugo site was not rendered.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- C48: the QuakeWorld dropper/world-think timing is inferred (worldspawn assumed before the first StartFrame); Chapter 1 line 60 holds for NetQuake only. Needs a run to confirm.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).

**Manual**

- content/docs/01-one-server-frame.md
- content/docs/06-looking-and-firing.md

## 20. [Check the chapter against the code — Chapter 1 — One server frame for one bot](prompts/03_framework/code_check_01.md)

Checked Chapter 1 against the stored 0.12c source, id's QuakeWorld QuakeC and id's engine source (L23 files re-fetched; digests match). Verdict repair; review filed as [workflow/research/reviews/001_code_check_chapter_01.md](research/reviews/001_code_check_chapter_01.md). All four excerpts match the source exactly (19 segments), the FrameAI skeleton is 39 lines, every Table 1.1 caller and lineage label and every Table 1.2 line range is confirmed, the classification is right, nothing from 0.13 or id is presented as Field's 0.12c, and §1.10 is accurate. Defects: (F1) in the QuakeWorld build InitFrogbots is scheduled on the world entity, not a helper entity (C48, unrepaired); (F2) the QW pool and full limit are always 24, because InitParameters counts every in-use entity on the first frame and caps at 24; (F3) LoadFrogbot runs at the start of every level, not only after a map change; (F4) the add-bot command reaches AddBot through AddBots, an admin check and a .bot-profile console round trip; (F5) bot removal (RemoveBot) is missing from the life cycle and §1.9; (F6) Table 1.3 names UpdateGoal instead of EvalGoal and omits EvalPath (Chapter 5) for .lookahead_time; (F7-F8) SelectSpawnPoint's fallback, ResetItems, the first-think field list, the LocateMarker repeat, the Figure 1.2 caption and the Table 1.4 match-mode row are imprecise; (F9) check_excerpts.py silently skipped 3 of Chapter 1's 4 excerpts and Chapter 2's block at line 311. Records: claims C32, C33 (intermission traced), C34 and C48 limits updated. Three repairs queued; the focused recheck follows.

**Decisions**

- Verdict repair: the frame narrative stands, but three statements are false for the QuakeWorld build the book follows (F1-F3) and the chapter omits the removal transition chapter_map.md §6 assigns to it (F5).
- Repairs grouped by kind into three tasks (load and join account; skill table and small statements; excerpt tool) rather than one per finding, to keep the queue short; each finding has its own acceptance test in review 001.
- Intermission (postphysics freed while FrameAI runs on) recorded in C33 only; chapter_map.md §6 keeps intermission out of the book.
- No manuscript edits given inline: every correction is queued, as the review rubric requires.

**Checks**

- make begin run once before edits.
- workflow/tools/check_excerpts.py on Chapter 1: 4 segments match (only the StartFrame block is labeled in a form the tool detects).
- Independent segment matcher over all four Chapter 1 code blocks: 19 of 19 segments found in order (world.qc, botai.qc, botimp.qc, client.qc).
- Scan of chapters 1-8 for code blocks the tool skips: Chapter 1 lines 122, 212, 277; Chapter 2 line 311.
- grep of every caller and callee in Tables 1.1 and 1.2 across all 0.12c .qc files; Table 1.2 line ranges read against botai.qc 1662-2347.
- Lineage labels compared with code_inventory.json lineage_QUAKEWORLD for 24 functions.
- 0.13 contrast read against 0.13 world.qc 282-370, botimp.qc 41-73, botphys.qc 393-882, client.qc 1355.
- Engine contracts re-read at L23's commit: QW sv_main.c SV_Frame 1230-1258, pr_edict.c ED_Alloc 78-108, pr_cmds.c PF_nextent 1125-1146 (digests match L23), sv_init.c 328-337, sv_phys.c 924.
- Nothing compiled or run; the Hugo site was not rendered.
- make finish run after staging.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- C48: the QuakeWorld dropper/world-think timing is inferred (worldspawn assumed before the first StartFrame); Chapter 1 line 60 holds for NetQuake only. Needs a run to confirm.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous; ED_Alloc reuses any slot freed before 2 s of server time, so an entity freed between map load and InitFrogbots would let EntityAt step onto a map entity. Needs the dm4, dm6 and ztndm3 entity lists or a run (review 001 §7).
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. Derivation, not run (review 001 §7).

## 21. [Repair the joining and loading account in Chapter 1](prompts/03_framework/follow_0020_01.md)

Applied review 001 F1-F5 to Chapter 1 (content/docs/01-one-server-frame.md). §1.2 and Table 1.1 now say that InitFrogbots is the world entity's think in QuakeWorld and dropper's in NetQuake (C48, engine side still inferred), and give the pool size for both builds: the server's limit in NetQuake, always 24 in QuakeWorld (InitParameters, botimp.qc 104-121). §1.2 and §1.3 say LoadFrogbot runs at the start of every level until saved bots are read back, with AddBot ignoring humans meanwhile. §1.7 follows the addbot impulse through ImpulseCommands, the admin-code check, AddBots and AddBot, and the AddRandomBot/SpawnBot .bot-profile round trip. §1.9 names RemoveBot and its callers, and the §1.6 sketch has a RemoveBot edge back to the pool. Table 1.4 and classification.md Chapter 1 gain the tuned QuakeWorld cap of 24 (tuned 9). Claims C32, C33, C48 and example.md beat 1 (dated correction) updated.

**Decisions**

- Delivered the chapter in the update package rather than inline: nine interdependent edits across §1.2, §1.3, §1.6, §1.7, §1.9 and Tables 1.1 and 1.4.
- RemoveBot has four callers in the QuakeWorld build, not the three review 001 F5 names: the remove-bot impulse, RemoveAllBots (through AutoRemoveBot), ClientConnect, and SpectatorConnect (observ.qc 99-100, inside #ifdef QUAKEWORLD). §1.9 and C32 name all four; the review is left as written and the correction is recorded in C32.
- The QuakeWorld cap is stated in §1.2 as read from Field's code and id's engine source, not run; the cap row is a tuned constant with no recoverable rationale.
- Chapter 9's Table 9.1 and its prose totals (276 rows, 92 tuned, 293 ledger rows) are left for code_check_09, which already reconciles them after all code checks; partition.py now gives Chapter 1 tuned 9, counted 28, total 277, tuned 93.

**Checks**

- make begin before edits.
- Read botimp.qc InitParameters 98-130, LoadFrogbot 339-413, SpawnHardBot/SpawnBot/AddRandomBot 638-742, AddBot 776-870, AddBots 878-890, RemoveBot/AutoRemoveBot/RemoveAllBots 913-961, ImpulseCommands 1536-1548 and 1597-1606; world.qc worldspawn 32-39 and StartFrame 250-261; marker.qc 351 and 730; client.qc ClientConnect 1564-1570 and admin code 1604-1607; observ.qc SpectatorConnect 97-100; preprogs.src; frogbot.cfg; bots/bro.bot.
- grep of all 0.12c .qc files for RemoveBot( callers: botimp.qc 950, 1604; client.qc 1567; observ.qc 100.
- Review 001 acceptance: F1 no QuakeWorld 'helper entity' left in §1.2 or Table 1.1, C48 still inferred; F2 both builds' pool size in §1.2, Table 1.4 cap row, classification.md Chapter 1 tuned 9; F3 §1.3 no longer limits LoadFrogbot to a map change; F4 §1.7 route matches botimp.qc 720-742, 696-712, 1543-1548; F5 sketch has the RemoveBot edge and §1.9 names RemoveBot and its callers.
- Table 1.4 class counts against classification.md Chapter 1: tuned 9 rows (8 plus id's 84) match; derived 4 and server option 2 cover the pre-existing combined Table 1.4 rows (accelerate and friction products; deathmatch mode).
- python3 workflow/tools/check_excerpts.py content/docs/01-one-server-frame.md: 4 segments match, 0 do not (excerpts unchanged; the tool still sees 1 of 4 blocks, F9, queued as follow_0020_03).
- python3 workflow/tools/partition.py: sums agree with every Counts line.
- make refresh (claims.md regenerated from claims.json), make check, make test, make finish.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous; ED_Alloc reuses any slot freed before 2 s of server time, so an entity freed between map load and InitFrogbots would let EntityAt step onto a map entity. Needs the dm4, dm6 and ztndm3 entity lists or a run (review 001 §7).
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. Derivation, not run (review 001 §7).
- C48: in QuakeWorld InitFrogbots is the world entity's think (Chapter 1 now says so); that the engine runs the world's think 0.2 s later is inferred. Needs a run to confirm.
- Chapter 1 now counts tuned 9 (QuakeWorld player cap of 24); Chapter 9's Table 9.1 row 1, its totals and the prose (276 rows, 92 tuned, 293 ledger rows, 'at most four of the 92') are stale until code_check_09 reruns partition.py (277 counted, 93 tuned).
- Chapter 1: the QuakeWorld pool of 24 (InitParameters' cap always firing) is derived from Field's code and id's engine source, not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.

## 22. [Repair the skill table and smaller statements in Chapter 1](prompts/03_framework/follow_0020_02.md)

Applied review 001 F6-F8 to Chapter 1 (content/docs/01-one-server-frame.md). Table 1.3: .prediction_error is read by EvalGoal (Chapter 4); .lookahead_time by EvalGoal, EvalGoal2, UpdateGoal and EvalPath (Chapters 4, 5). §1.5: SelectSpawnPoint's fallback is described as a pick by a count Field never resets, unreachable with fewer players than spots. §1.6: ResetItems clears the enemy of each listed player whose enemy was the dead one, clears that player's look target if it is a client and forces a goal refresh only if its goal was the dead one. §1.7: the first think also clears .old_linked_marker and .linked_marker_time. §1.4: LocateMarker repeats on every think after 5 s until a touch; 'waypoint links'. Figure 1.2 caption: FrogbotPostPhysics' position is read from id's engine source. Table 1.4: pre_game (match mode) added to the server-option row. Claim C34 basis and limit corrected. Review 001 F6 was itself imprecise: UpdateGoal and EvalGoal2 also read lookahead_time_ (botai.qc 263-285, 335-337, 444-467), so Table 1.3 lists all four readers rather than only EvalGoal and EvalPath.

**Decisions**

- Table 1.3 names EvalGoal, EvalGoal2, UpdateGoal and EvalPath for .lookahead_time, not only EvalGoal and EvalPath as the task text and review 001 F6 said: grep shows lookahead_time_ in the bodies of EvalGoal2 (263-285) and UpdateGoal (335-337, 444-467), and Chapter 4's Tables 4.4 and classification.md row 135 already list them. This passes F6's acceptance test and is complete. Reversible: drop EvalGoal2 and UpdateGoal if Jason prefers the decisive readers only.
- Delivered the repaired Chapter 1 as a complete file in update.zip, at Jason's standing request for complete files instead of manual edits; claims.json is installed by the same update.

**Checks**

- grep over workflow/code/0.12c/src/*.qc for lookahead_time_ and prediction_error_: readers EvalGoal 217, 224-226; EvalGoal2 263-285; UpdateGoal 335-337, 444-467; EvalPath 880; writers FrameAI 1841, UpdateGoal 307 (F6 acceptance: every Read-by cell names a function whose body contains the field or its global copy).
- client.qc 499-552 read: totalspots is incremented and never reset; the fallback walks floor(random() x totalspots) steps; reached only when no spot but the last is free (F7).
- client.qc 115-141 read: ResetItems loop clears .enemy, .look_object if .client_, goal_refresh_time = 0 only if goalentity == self, inside the enemy test; then self.enemy, CTF drops, powerups (F8a).
- botai.qc 2196-2199 read: first think clears look_object, linked_marker, old_linked_marker, goalentity, goal_refresh_time, linked_marker_time, path_state (F8b).
- botai.qc 1823-1827 and marker.qc check_marker read: LocateMarker runs while time >= touch_marker_time; only a touch sets touch_marker_time = time + 5 (F8c).
- Chapter 1 §1.4 cites id's sv_phys.c and pr_edict.c for postphysics' position, so the caption no longer calls it an inference (F8d).
- classification.md Chapter 1 NewItems row includes pre_game; Table 1.4 row now matches (F8e).
- check_excerpts.py on Chapter 1: 4 segments match, 0 do not.
- make finish (book and workflow checks).

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous; ED_Alloc reuses any slot freed before 2 s of server time, so an entity freed between map load and InitFrogbots would let EntityAt step onto a map entity. Needs the dm4, dm6 and ztndm3 entity lists or a run (review 001 §7).
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. Derivation, not run (review 001 §7).
- C48: in QuakeWorld InitFrogbots is the world entity's think (Chapter 1 now says so); that the engine runs the world's think 0.2 s later is inferred. Needs a run to confirm.
- Chapter 1 now counts tuned 9 (QuakeWorld player cap of 24); Chapter 9's Table 9.1 row 1, its totals and the prose (276 rows, 92 tuned, 293 ledger rows, 'at most four of the 92') are stale until code_check_09 reruns partition.py (277 counted, 93 tuned).
- Chapter 1: the QuakeWorld pool of 24 (InitParameters' cap always firing) is derived from Field's code and id's engine source, not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.

## 23. [Make the excerpt checker find every labeled excerpt](prompts/03_framework/follow_0020_03.md)

Fixed workflow/tools/check_excerpts.py (review 001 F9, [workflow/research/reviews/001_code_check_chapter_01.md](research/reviews/001_code_check_chapter_01.md)). A ```c block is now labeled by the whole paragraph immediately before it: a capital From or Also from followed by a backticked .qc file anywhere in that paragraph, the last one counting, with `in 0.13` directly after the file name for 0.13. A paragraph with Also from and no .qc file (Chapter 2's *Also from `Calc_G_time_1()`*) continues the previous labeled block's file. A ```c block without a label, or naming a file that is not stored, is reported as path:line and exits 1. Output now gives blocks checked, segments matched and failed, and unlabeled blocks per chapter. Docstring rewritten. Results on chapters 1-8 (blocks, segments matching, failing): Ch1 4, 20, 0 (was 1 block, 4 segments); Ch2 14, 44, 0 (was 13 blocks, 39; the block at line 311 adds 5, all match); Ch3 10, 11, 0; Ch4 8, 8, 2 (the two known tab failures, goal_armor2 line 106 and goal_client line 220, already recorded for the Chapter 4 code check); Ch5 16, 18, 0; Ch6 14, 21, 0; Ch7 6, 9, 0; Ch8 6, 10, 0. No unlabeled block and no newly exposed mismatch in chapters 1-8. Review 001 counted 19 segments for Chapter 1 with its own matcher; the tool counts 20, all matching. Style guide's Code excerpts paragraph now states the label rule the tool enforces. No manuscript edits.

**Decisions**

- Label rule: capital 'From' or 'Also from' as a word, so lower-case prose such as 'read from `world.qc`' or 'Values from `defs.qc`' is never taken as a label.
- Chapter 2 line 311 is checked by a continuation rule (an 'Also from' paragraph with no .qc inherits the previous block's file) rather than by editing the chapter's label; reversible by naming marker.qc in that label.
- No test added to test_pack.py (it covers the workflow pack, not book tools); the failure on an unlabeled block was checked with a scratch file outside the project.

**Checks**

- make begin (follow_0020_03; workflow/next.md and plan.json name follow_0020_03).
- python3 workflow/tools/check_excerpts.py content/docs/01..08: Ch1 4 blocks/20 match/0 fail; Ch2 14/44/0; Ch3 10/11/0; Ch4 8/8/2; Ch5 16/18/0; Ch6 14/21/0; Ch7 6/9/0; Ch8 6/10/0; 0 unlabeled; exit 1 only for Chapter 4's two recorded failures. Chapters 1 and 2 alone exit 0.
- Per-block labels listed for Chapters 1 and 2: Chapter 1 blocks at lines 72, 122, 212, 277 resolve to world.qc, botai.qc, botimp.qc, client.qc; Chapter 2 line 311 resolves to marker.qc.
- Scratch Markdown with a ```c block after unlabeled prose and one after 'read from `world.qc`': both reported as path:line, exit 1.
- Appendix B (outside this task's range) run once: 1 block, 1 segment matches, 1 fails because it quotes part of map_dm6.qc line 24; grep -F finds that text in line 24, so the excerpt is right and the line-level matcher cannot confirm it.
- make finish.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous; ED_Alloc reuses any slot freed before 2 s of server time, so an entity freed between map load and InitFrogbots would let EntityAt step onto a map entity. Needs the dm4, dm6 and ztndm3 entity lists or a run (review 001 §7).
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. Derivation, not run (review 001 §7).
- C48: in QuakeWorld InitFrogbots is the world entity's think (Chapter 1 now says so); that the engine runs the world's think 0.2 s later is inferred. Needs a run to confirm.
- Chapter 1 now counts tuned 9 (QuakeWorld player cap of 24); Chapter 9's Table 9.1 row 1, its totals and the prose (276 rows, 92 tuned, 293 ledger rows, 'at most four of the 92') are stale until code_check_09 reruns partition.py (277 counted, 93 tuned).
- Chapter 1: the QuakeWorld pool of 24 (InitParameters' cap always firing) is derived from Field's code and id's engine source, not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.

## 24. [Recheck — Check the chapter against the code — Chapter 1 — One server frame for one bot](prompts/03_framework/recheck_0020.md)

Rechecked Chapter 1 against the stored 0.12c source, 0.13 for §1.10, code_inventory.json and id's engine source (L23 files re-fetched, digests match; QW sv_init.c also read). Verdict repair; review filed as [workflow/research/reviews/002_recheck_chapter_01.md](research/reviews/002_recheck_chapter_01.md). All four excerpts match exactly (checked by the tool and by an independent matcher: 4 blocks, 20 segments), every Table 1.1 edge exists, lineage labels and Table 1.3/1.4 classes are right, review 001 F2-F9 repairs are confirmed, §1.9 stays within the stopping rule and §1.10 is accurate. R1 (P1): review 001 F1 was wrong. The QuakeWorld engine runs StartFrame once before spawning the map (sv_init.c 384-387), so InitParameters creates dropper first and InitFrogbots is dropper's think in both builds; the QW count is exactly the 32 client slots, so the cap of 24 still always applies. Chapter 1 §1.2, Table 1.1, §1.9 and Chapter 2 §2.1 (and C48, C32, the ledger rationale, example.md beat 1) say otherwise. R2-R5 (P3): 24 limits bot additions, not humans; the spawn fallback can arise with N-1 players; QuakeWorld moves human players from packets after the physics pass; Table 1.1 omits ClientDisconnect and BecomeBot as callers. Two repairs queued; the focused recheck follows.

**Decisions**

- Verdict repair: R1 is a false statement about the QuakeWorld build the book follows, introduced by the repair of review 001 F1. The frame narrative itself stands.
- R1 is treated as one canonical correction across Chapters 1 and 2 and the records (C48, C32, classification.md, example.md), because the same load-order fact drives all of them; Chapter 2's sentence is repaired now rather than left for code_check_02.
- No manuscript or record was changed here; the review only queues repairs, as the task requires. Review 001 is left unaltered; review 002 records its correction.
- Observations for Chapter 6 (prediction_error reader note, 3D distance in yaw tracking) and the dead-bot pending impulse are recorded as open items for later code checks, not Chapter 1 repairs.

**Checks**

- make begin.
- workflow/tools/check_excerpts.py on Chapter 1: 4 blocks, 20 segments match, 0 fail, 0 unlabeled.
- Independent segment matcher (scratch script, tab as four spaces) over all stored 0.12c .qc files: all 20 segments found at the expected lines.
- grep of every Table 1.1 function's callers over the 0.12c tree; found extra callers ClientDisconnect (ResetItems, CopyToBodyQue) and BecomeBot (SetAttribs).
- Read StartFrame, worldspawn, InitParameters, InitFrogbots, EntityAt, Add_client, AddToList, UpdateRadiusDamage, LoadFrogbot, AddRandomBot, AddBot, AddBots, RemoveBot, AutoRemoveBot, RemoveAllBots, ImpulseCommands 1525-1610, ClientConnect, ClientConnect_apply, ClientDisconnect, SelectSpawnPoint, PutClientInServer, NewItems, ResetItems, respawn, ClientKill, PlayerDeathThink, PlayerPostThink_apply 1105-1145, FrogbotPostPhysics 347-386, PlayerDie, PlayerDead, GibPlayer, FrameAI 1662-2347, the Table 1.3 readers, frogbot.cfg and bots/bro.bot.
- Re-fetched id's engine source at L23's commit: QW sv_phys.c, sv_main.c, pr_edict.c, pr_cmds.c and WinQuake sv_phys.c match L23 digests; QW sv_init.c (afe98936...4f84a86) read at the same commit. Read SV_SpawnServer 280-410, SV_ProgStartFrame, SV_RunThink, SV_Physics_Pusher, SV_PushMove, SV_Physics, SV_Frame, ED_Alloc, PF_nextent.
- Compared Table 1.1 lineage labels with code_inventory.json lineage_QUAKEWORLD; compared Tables 1.3 and 1.4 with classification.md Chapter 1.
- Checked §1.10 against 0.13 world.qc StartFrame and the FrogbotPrePhysics1/2 and ThinkTime call sites.
- Nothing was compiled or run; the Hugo site was not rendered.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- C48 is wrong and queued for repair (review 002 R1): id's QW SV_SpawnServer runs StartFrame before ED_LoadFromFile (sv_init.c 384-387), so InitParameters creates dropper before worldspawn and InitFrogbots is dropper's think in both builds. Chapter 1 §1.2, Table 1.1, §1.9, Chapter 2 §2.1, C48, C32, classification.md's InitParameters row and example.md beat 1 still say otherwise until the repair. Engine source read, not run; the 1998 servers may differ (L23).
- Chapter 1 now counts tuned 9 (QuakeWorld player cap of 24); Chapter 9's Table 9.1 row 1, its totals and the prose (276 rows, 92 tuned, 293 ledger rows, 'at most four of the 92') are stale until code_check_09 reruns partition.py (277 counted, 93 tuned).
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapters 1 (§1.5) and 6 say it matches without that limit (review 002 §8).

## 25. [Correct where QuakeWorld starts the bot system](prompts/03_framework/follow_0024_01.md)

Applied review 002 R1 and R2 as one canonical correction. id's QuakeWorld SV_SpawnServer runs StartFrame before ED_LoadFromFile (sv_init.c 384-387; re-fetched at commit bf4ac424, SHA-256 matches review 002), so InitParameters runs before the map's entities spawn in both builds and InitFrogbots is dropper's think in both. Chapter 1 §1.2 paragraph 2, Table 1.1's InitFrogbots row and §1.9's InitParameters clause, and Chapter 2 §2.1's build note, now say so; §1.2 gives the QuakeWorld count as the 32 client slots (capped to 24), calls 24 the most players with which a bot can still be added, says a joining human displaces the newest bot, and keeps L23's limit that the 1998 servers may differ. C48 rewritten (basis sv_init.c 328, 337, 377, 384-387; sv_phys.c SV_RunThink 126-153, SV_ProgStartFrame 822-829; status supported, engine source read, not run); C32's count, limit wording and contiguity limit updated; L23 gains the sv_init.c digest and locators; classification.md's Chapter 1 InitParameters rationale and value wording corrected (class and counts unchanged); example.md beat 1 gets a dated correction and the earlier wrong sentence is struck. Whole chapter files 01 and 02 ship in the update.

**Decisions**

- Struck, rather than deleted, the wrong sentence in example.md's 19 December note so the record stays append-only while no record asserts it.
- C48 status moved from inferred to supported (kind code reading); its limit states that the engine source was read, not run, and that the 1998 servers may differ.
- Chapters 1 and 2 are delivered as whole files in the update, as Jason asked, so the report lists no manual edits.

**Checks**

- Re-fetched QW/server/sv_init.c and sv_phys.c at commit bf4ac424; sv_init.c SHA-256 afe98936...4f84a86 and sv_phys.c f6faed0e...6390 match review 002 and L23; read sv_init.c 320-390 (328 num_edicts, 337 sv.time, 377 MOVETYPE_PUSH, 384 SV_ProgStartFrame, 387 ED_LoadFromFile), sv_phys.c SV_RunThink 126-153 and SV_ProgStartFrame 822-829.
- Read world.qc worldspawn 34-39 and StartFrame 234-290 (framecount increments unconditionally at 289, so InitParameters runs only on the pre-load StartFrame), botimp.qc InitParameters 98-128, client.qc ClientConnect 1564-1570, botimp.qc RemoveBot 913-925.
- python3 workflow/tools/check_excerpts.py on Chapters 1 and 2: 4 blocks / 20 segments and 14 blocks / 44 segments match, 0 failing, 0 unlabeled.
- grep over content/ and workflow/research (reviews excluded) for 'world entity's', 'think of the world', 'map's own entities all exist', 'exceeds 24' and 'humans and bots together': only the struck example.md sentence and Chapter 1's correct 'count of humans and bots together' for scoreboardsize remain; historical receipts (status.md, history.md, log.jsonl, prompts, review 001) are left unchanged.
- make finish (book check, receipt, update.zip); replayed once from a clean extraction to correct a section label in the new open item before delivery.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 1 now counts tuned 9 (QuakeWorld player cap of 24); Chapter 9's Table 9.1 row 1, its totals and the prose (276 rows, 92 tuned, 293 ledger rows, 'at most four of the 92') are stale until code_check_09 reruns partition.py (277 counted, 93 tuned).
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapters 1 (§1.5) and 6 say it matches without that limit (review 002 §8).
- Chapter 1's 'What this means in practice' (first paragraph) says Chapter 2 explains 'the waypoint data loaded before the first frame'; InitFrogbots runs 0.2 s after worldspawn, after several frames in which StartFrame does nothing for bots, so 'before any bot's first frame' is exact. Small wording fix for follow_0024_02 or the Chapter 1 teaching pass.

## 26. [Tidy the smaller Chapter 1 statements from review 002](prompts/03_framework/follow_0024_02.md)

Applied review 002 R3-R5 to Chapter 1 (workflow/research/reviews/002_recheck_chapter_01.md). R3: §1.5 now says the SelectSpawnPoint fallback needs a living player within 84 units of every spot but the last one used, so N - 1 players can force it on a map with N spots (client.qc 507-552). R4: the opening paragraph says the engine moves every non-player entity; §1.4 says QuakeWorld's physics pass skips the client slots (sv_phys.c 924) and moves the humans, with PlayerPreThink and PlayerPostThink, as it reads their packets afterwards (sv_main.c 1254-1257; sv_user.c 1423, 1527), so a human's add-bot command lands after the bots' post-think, and that NetQuake moves humans in the same pass, before the bots; the closing sentence of §1.4 now calls Figure 1.2 a bot's whole frame; Figure 1.2's caption notes the humans' moves. R5: Table 1.1 adds ClientDisconnect to ResetItems and CopyToBodyQue (client.qc 1657, 1673; stages now include removal) and BecomeBot (NetQuake) to SetAttribs (botimp.qc 1001). Also applied the queued one-phrase fix in the practice section ('before any bot's first frame'). C31 and L23 updated; teach_01 told to relabel Figure 1.2's engine box. Whole chapter file ships in the update.

**Decisions**

- Engine source re-fetched at commit bf4ac424 (QW sv_phys.c, sv_main.c, sv_user.c; WinQuake sv_phys.c); SHA-256 digests match L23, so the R4 locators were read, not taken from the review.
- Figure 1.2's SVG and alt text stay as drawn (the alt text describes the picture); the caption carries the correction and teach_01's prompt now asks for the box to read 'moves every non-player entity'.
- Table 1.1's stage cells for ResetItems and CopyToBodyQue now include removal, because the new caller runs from RemoveBot, not at death.
- ClientDisconnect's CopyToBodyQue call (client.qc 1673) sits inside lines Field marks // KasCam; it runs for every listed bot (client_ is TRUE) unless gameover, so the table lists it without a third-party note.
- PrepareToObserve's ResetItems call (client.qc 457) and observer callers stay out of Table 1.1 as observer code, as review 002 R5 specifies.
- The open item on 'loaded before the first frame' named this task, so the one-phrase fix was applied here rather than left to the teaching pass.

**Checks**

- make begin (once, before edits); make refresh after editing the future teach_01 row (the check reported its preview stale); make check passes.
- python3 workflow/tools/check_excerpts.py content/docs/01-one-server-frame.md: 4 blocks, 20 segments match, 0 fail.
- Read client.qc 497-552 (SelectSpawnPoint), 1652-1687 (ClientDisconnect); botimp.qc 913-946 (RemoveBot), 969-1001 (BecomeBot, #ifdef QUAKE); lists.qc Add_client/RemoveFromAllLists (client_); grep of every ResetItems, CopyToBodyQue and SetAttribs call.
- Fetched id-Software/Quake bf4ac424 QW/server/sv_phys.c (924), sv_main.c (1254-1257), sv_user.c (1371-1423, 1520-1527, 1544-1657) and WinQuake/sv_phys.c (1534-1535); digests f6faed0e..., 7d23b808..., 265472fc..., 4c65e087... match L23.
- Hugo not rendered in this chat.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 1 now counts tuned 9 (QuakeWorld player cap of 24); Chapter 9's Table 9.1 row 1, its totals and the prose (276 rows, 92 tuned, 293 ledger rows, 'at most four of the 92') are stale until code_check_09 reruns partition.py (277 counted, 93 tuned).
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapters 1 (§1.5) and 6 say it matches without that limit (review 002 §8).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Figure 1.2's engine box and alt text still say the engine moves every entity; the caption corrects it and teach_01 relabels the box.

## 27. [Recheck — Recheck — Check the chapter against the code — Chapter 1 — One server frame for one bot](prompts/03_framework/recheck_0024.md)

Rechecked Chapter 1 after the review 002 repairs against the stored 0.12c source, id's QuakeWorld QuakeC, 0.13 for §1.10, code_inventory.json and id's engine source (QW sv_user.c re-fetched, digest matches L23; WinQuake host_cmd.c read for the first time). Verdict limited; review filed as [workflow/research/reviews/003_recheck_chapter_01.md](research/reviews/003_recheck_chapter_01.md). All four excerpts match (tool and independent matcher: 4 blocks, 20 segments), review 002 R1-R5 are correctly repaired, every Table 1.1 lineage label agrees with code_inventory.json, Table 1.3 and 1.4 classes stand, and §1.9 and §1.10 stay within the stopping rule. Seven smaller defects remain. F1 (P2): Field made SelectSpawnPoint's counts global and never resets totalspots, so the all-spots-crowded fallback can walk past the last spot and return the world entity, putting a player at the map origin; id's version cannot (derivation, not run). F2-F7 (P3): 'last of all' for FrogbotPostPhysics (later table slots, such as waypoints and rockets, run after it); invalid_map is a test against three compiled-in waypoint files, not a file lookup; Table 1.1 still omits engine and human-path callers (PutClientInServer, ClientKill, PlayerPreThink_apply, PlayerPostThink_apply, PlayerDeathThink, NewItems); yaw tracking at skill 100 is exact only for a level target; the new bot drops one unit on its first frame; a 'teaching pass' note sits in §1.6. One focused correction queued with exact replacement text; no manuscript change made here.

**Decisions**

- Verdict limited rather than repair: the frame order, life cycle, excerpts, lineage and classification all stand; the findings are one missing special case on a crowded-server fallback and five imprecisions plus a copy fix, none of which changes a class, a count or a reader conclusion about the frame. One correction is queued without a third recheck, because each edit carries a mechanical acceptance test (review 003 §4, §6).
- The Chapter 1 half of review 002's yaw-tracking observation (F5) is repaired with Chapter 1; the Chapter 6 half stays with code_check_06.
- No manuscript or ledger text was changed here, as the task requires; only L23 gained the new digest and locators read in this review (sources.json and sources.md).
- Figure 1.2's engine box stays queued for teach_01; the caption sentence added by the correction (F2) tells the reader that later table slots run after FrogbotPostPhysics.

**Checks**

- make begin run before any edit.
- workflow/tools/check_excerpts.py on content/docs/01-one-server-frame.md: 4 blocks, 20 segments match, 0 fail, 0 unlabeled.
- Independent matcher (tabs to four spaces, trailing whitespace ignored) over every stored 0.12c .qc file; ambiguous two-line segments placed in botai.qc by hand.
- Read botai.qc FrameAI 1662-2347 in full; world.qc worldspawn and StartFrame; lists.qc 1-172; botimp.qc InitParameters, SetAttribs, LoadFrogbot, AddRandomBot, SpawnBot, AddBot, AddBots, ImpulseCommands 1530-1556, BecomeBot; client.qc ResetItems, NewItems, respawn, ClientKill, SelectSpawnPoint, PutClientInServer, PlayerDeathThink, PlayerPreThink, PlayerPostThink_apply 1105-1145, PlayerPostThink, ClientConnect_apply, ClientConnect; player.qc 507-650; combat.qc 213-235; botphys.qc FrogbotPostPhysics; marker.qc LoadMarkers 326-353; preprogs.src.
- Compared SelectSpawnPoint with id_qw/client.qc 343-392; simulated the fallback walk for 6 spots and every k below 600 with previous_spot at a middle spot, the last spot and world (throwaway script): world is returned about 1 time in 6 except when previous_spot is the last spot.
- Table 1.1 callers and lineage checked against code_inventory.json for all 23 functions; engine callers checked in id's QW sv_user.c (SV_Begin_f 467-472, SV_Kill_f 881) and WinQuake host_cmd.c (1208, 1322-1327), commit bf4ac424.
- §1.10 spot-checked against 0.13 world.qc 288-362 and botimp.qc 40-73.
- Classification of every Table 1.3 and 1.4 row compared with classification.md Chapter 1 (map data 1, tuned 9, derived 4, skill 10, general logic 4; options 2): unchanged.
- Links from Chapter 1 to §6.7, §7.3 and Table 9.1 resolve; Figure 1.2 has seven nodes with the engine boxes separate.
- Not done: no compile or run; Hugo not rendered; the F1 and F6 conclusions are derivations from code and id's 1999 engine source.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 1 now counts tuned 9 (QuakeWorld player cap of 24); Chapter 9's Table 9.1 row 1, its totals and the prose (276 rows, 92 tuned, 293 ledger rows, 'at most four of the 92') are stale until code_check_09 reruns partition.py (277 counted, 93 tuned).
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1's sentence is repaired by the queued review 003 correction (F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Figure 1.2's engine box and alt text still say the engine moves every entity; the caption corrects it and teach_01 relabels the box.
- Chapter 1/SelectSpawnPoint (review 003 F1): the fallback can return the world entity; derived from the code and a throwaway simulation of the walk, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath and BestEnemy do is untraced.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).

## 28. [Apply review 003's corrections to Chapter 1](prompts/03_framework/follow_0027_01.md)

Applied review 003's ten repairs ([review 003 §6](research/reviews/003_recheck_chapter_01.md)) to Chapter 1 and the Chapter 1 LoadMarkers ledger row after rereading every anchor against the stored source: the spawn fallback can return the world entity (new claim C121, derivation, not run); FrogbotPostPhysics runs once every bot has moved, not last of all; invalid_map tests three compiled-in waypoint files; Table 1.1 names the engine and human callers; yaw tracking is exact only for a level target; a new bot drops one unit on its first frame; the process note in §1.6 is gone. No class or count changed.

**Decisions**

- C121 is not cited from a classification row: the fallback walk has no ledger row, and adding one would change Chapter 1's counts, which this task forbids. The claim's home is §1.5.
- Chapter 1 is delivered as a whole file because the edits number fourteen line changes across ten repairs.
- The life-cycle figure open item stays in the records after the §1.6 process note was removed (review 003 F7).

**Checks**

- Reread each anchor in the stored 0.12c source: client.qc 497-552 (SelectSpawnPoint), 565-568, 594-598, 654-656, 1066-1087, 1444-1446; defs.qc 1968-1969 (numspots, totalspots globals); id_qw/client.qc 343-391 (local count reset to 0, minus one, rint); marker.qc 337-352 and preprogs.src 34-36; botai.qc 2091-2120 (both tangents divided by the 3D rel_dist); botimp.qc 130-131 (InitParameters calls NewItems on dropper); lists.qc 146-172 (postphysics spawned before LoadMarkers). Engine-side callers (sv_user.c, host_cmd.c, sv_phys.c) taken from review 003's recorded L23 reads, not refetched.
- Every replacement anchor matched exactly once (scripted, asserted).
- check_excerpts.py content/docs/01-one-server-frame.md: 4 blocks checked, 20 segments match, 0 do not, 0 unlabeled.
- Review 003 §4 acceptance tests: grep finds no 'last of all', 'standing still', 'waypoint file exists', 'exactly into degrees' or pass/task note in content/; §1.5 states the world-entity fallback, labels it a derivation and contrasts id's version; Table 1.1 cells name the six callers; observer callers absent.
- classification.md diff: one rationale cell in the Chapter 1 LoadMarkers row; class and all Chapter 1 counts unchanged.
- Hugo not rendered in this chat.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 1 now counts tuned 9 (QuakeWorld player cap of 24); Chapter 9's Table 9.1 row 1, its totals and the prose (276 rows, 92 tuned, 293 ledger rows, 'at most four of the 92') are stale until code_check_09 reruns partition.py (277 counted, 93 tuned).
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Figure 1.2's engine box and alt text still say the engine moves every entity; the caption corrects it and teach_01 relabels the box.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath and BestEnemy do is untraced.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).

## 29. [Check the chapter against the code — Chapter 2 — The waypoint graph and its route times](prompts/03_framework/code_check_02.md)

Checked Chapter 2 against the stored 0.12c source, 0.13 for §2.12, code_inventory.json and the engine contracts recorded in L23. Verdict repair; review filed as [workflow/research/reviews/004_code_check_chapter_02.md](research/reviews/004_code_check_chapter_02.md). All 14 excerpts match (check_excerpts.py: 44 segments; a second pass placed each segment inside the captioned function). Every Table 2.1 caller and lineage label, the map-data counts (dm6 168, dm4 26, ztndm3 10 descriptions recounted), the Table 2.4 and §2.7 route arithmetic, the zone-1 door analysis and the 0.13 paragraph are confirmed, and nothing outside the stopping rule was added. F1 (P1): §2.7's guarantee is false. Sub-zone times relax only across links inside one zone (marker.qc 613-647), and all three map files have zones whose own links miss a member, so a lookup inside such a zone reads the 1000 of 'no route' although a route exists: 77, 71 and 29 member pairs on dm4, dm6 and ztndm3 (new script workflow/tools/zone_reach.py). The running example is unaffected. F2 (P2): §2.3 and Table 2.1 omit how trigger_teleport and info_teleport_destination (via GetSource) become markers, although TravelTime's 0.5 s branch tests them. F3-F8 (P3): LSQ's purpose, the full FL_REMOVE conditions, items sharing the first loader's frame, the item point's 25 as a 24 + 1 convention (reclass to derived), a link out of the site, and a second .Z1_task reader. Three focused corrections queued with exact text, then a recheck; no manuscript change made here.

**Decisions**

- Verdict repair: F1 is a false statement of what the route computation guarantees, a decisive branch in the chapter brief.
- Queued three corrections: F1 alone; F2 with F6 (both change Table 2.5 and the ledger counts); F3, F4, F5, F7 and F8 together.
- Added workflow/tools/zone_reach.py (standard library, reads links and zones only) so the F1 counts are reproducible without positions or BSP entity lists.
- F6 recommends reclassifying PlaceItem's .view_ofs z 25 from tuned to derived constant (24 + 1 convention, inferred); the correction task applies it and restates counts. Chapter 9's sums stay stale until code_check_09.

**Checks**

- make begin run once; workflow/next.md and plan.json head both name code_check_02.
- check_excerpts.py on content/docs/02-the-waypoint-graph.md: 14 blocks, 44 segments match, 0 fail, 0 unlabeled; independent pass mapped each segment to source lines and function.
- Callers of every Table 2.1 function grepped and mapped to enclosing functions; lineage labels compared with code_inventory.json (all agree).
- Map data recounted with grep and an independent parser: N 60/73/81, links 331/446/467, descriptions 26/168/10, zones 12/13/11, goal numbers 18/16/20, zoned markers 113/123/131, .T 20/3/0, .view_ofs_z 10/5/9.
- Table 2.4 and the §2.7 zone-12 and zone-1 analysis recomputed from map_dm6.qc coordinates and links.
- Copies G1-G24, S1-S32 time functions, Z1-Z16, Zk_marker, and the 72 relaxation and seeding lines verified by digit-normalized comparison.
- In-zone reachability computed for every zone of the three maps (zone_reach.py): 77/1436, 71/1432, 29/2076 same-zone pairs read 1000 despite a route.
- 0.13 paragraph checked against loadmap.qc, maps.h, route_calc.qc and route_lookup.qc.
- Not done: no engine source re-fetched (L23 contracts used for SV_LinkEdict, ED_Alloc and think order); nothing compiled or run; Hugo not rendered.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 1 now counts tuned 9 (QuakeWorld player cap of 24); Chapter 9's Table 9.1 row 1, its totals and the prose (276 rows, 92 tuned, 293 ledger rows, 'at most four of the 92') are stale until code_check_09 reruns partition.py (277 counted, 93 tuned).
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Figure 1.2's engine box and alt text still say the engine moves every entity; the caption corrects it and teach_01 relabels the box.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath and BestEnemy do is untraced.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1): how much the in-zone 'no route' lookups matter in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (teleporter triggers are never a lookup destination); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item precedes the first loader is inferred from ED_Alloc slot reuse, not run.
- Chapter 2 corrections B (F2, F6) change Table 2.5's class counts; Chapter 9's Table 9.1 Chapter 2 row and totals are stale until code_check_09 reruns partition.py.

## 30. [Correct what the zone lookup guarantees in Chapter 2](prompts/03_framework/follow_0029_01.md)

Applied review 004 F1 (Correction A) to Chapter 2. A reread of marker.qc 520-551 and 613-647 confirms that sub-zone times relax only over in-zone links and start at 1000, and workflow/tools/zone_reach.py prints 77, 71 and 29 same-zone pairs (14, 5 and 2 targets) on dm4, dm6 and ztndm3, as the review states. §2.6 now restricts sub-zone entries to in-zone links, §2.7's 'The scheme is two-level.' paragraph states the 1000 case with the counts, and 'What this means in practice' lists the unreachable-member error. One sentence of the review's text was changed because a rerun showed it wrong: the random-graph model's 'matched exactly for most pairs and overshot for the rest' counted only finite estimates; with the sentinel case counted, 361,672 of 419,650 model pairs with a route read 1000 or more (random zones are seldom connected), so the chapter now says the model cannot size the effect on a real map. route_model.py now prints that count. New claim C122 (derivation, derived from code and map data, not run); C43 qualified; waypoints.md finding 8 records the script output. Records: [waypoints.md §3 finding 8](research/waypoints.md), [review 004](research/reviews/004_code_check_chapter_02.md).

**Decisions**

- Followed review 004 Correction A's text for §2.6, §2.7 and the practical section, with two adjustments: the model sentence in §2.7 now reports that the random-graph model mostly reads 1000 and cannot size the effect (the review kept the old 'most pairs exact' sentence, which a rerun with the sentinel counted shows is true only of finite estimates), and 'Some have the single link of a teleporter trigger' became 'Some have the single outgoing link of a teleporter trigger, so we infer that they are teleporters' to label the inference.
- §2.6's model sentence now says the sub-zone tables were compared with Dijkstra over the zone's own links, which is what route_model.py does (restrict=zone); this keeps §2.6 consistent with the new guarantee.
- C122 is recorded as kind 'derivation', status 'supported', with the limit 'Derived from code and map data, not run', following C121's convention; C43 is set to 'qualified' and points to C122.
- workflow/tools/route_model.py now counts and prints the pairs with a route whose lookup reads 1000 or more; its other outputs are unchanged.
- The whole Chapter 2 file ships in the update (no manual edits), as the task asked.

**Checks**

- Reread marker.qc 520-551 (sub-zone seeding at 1000 except the marker's own) and 613-647 (relaxation of .S1_time-.S32_time only when m.Z_ == m_P.Z_).
- python3 -I workflow/tools/zone_reach.py: dm4 77 of 1436 (14 targets), dm6 71 of 1432 (5), ztndm3 29 of 2076 (2), matching review 004.
- A throwaway in-link listing confirmed 13 of 21 targets are entered only from another zone and 10 have one outgoing link.
- python3 -I workflow/tools/route_model.py (with the new count): pairs 461280, exact 54132, finite overshoots 3846, 1000 or more with a route 361672; all table assertions pass.
- grep of content/ for other statements of the lookup guarantee ('real route', 'never less', 'no route'): none outside Chapter 2.
- make finish (book and flow checks).

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 1 now counts tuned 9 (QuakeWorld player cap of 24); Chapter 9's Table 9.1 row 1, its totals and the prose (276 rows, 92 tuned, 293 ledger rows, 'at most four of the 92') are stale until code_check_09 reruns partition.py (277 counted, 93 tuned).
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Figure 1.2's engine box and alt text still say the engine moves every entity; the caption corrects it and teach_01 relabels the box.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath and BestEnemy do is untraced.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, C122): §2.6, §2.7 and the practical section now state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (10 have a teleporter trigger's single outgoing link, and a teleporter is never a lookup destination); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapters 3 and 5 say 'shortest route' of lookup results; their code checks should keep that wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item precedes the first loader is inferred from ED_Alloc slot reuse, not run.
- Chapter 2 corrections B (F2, F6) change Table 2.5's class counts; Chapter 9's Table 9.1 Chapter 2 row and totals are stale until code_check_09 reruns partition.py.

## 31. [Add teleporters to Chapter 2's marker routes and settle the point constants](prompts/03_framework/follow_0029_02.md)

Applied review 004 F2 and F6 (Correction B) to Chapter 2. A reread of triggers.qc 396-466, items.qc 108-115 and marker.qc 12-36 and 297-301 (and id_qw/triggers.qc for id's + 27) confirms the review. §2.3 now says 'three main routes' and 'Every route calls AddToQue', and a new paragraph before the movers names trigger_teleport (queues; removed if it has a targetname; otherwise FL_MARKER with its point at the box's middle in x and y, 24 above its bottom), info_teleport_destination and Field's GetSource (0.1 s later: raised 27 units as id's does and given the spawn spot's box, touch and .view_ofs if targeted, removed otherwise), and that trigger_multiple, trigger_push, trigger_hurt, trigger_changelevel and others queue without becoming markers. The item paragraph now gives the inferred 24 + 1 convention for z 25. Table 2.1 gains the three functions with lineage from code_inventory.json (modified; replaced, 16 of 25 tokens; new). Table 2.5 and the ledger reclass the item z 25 as derived, add the teleporter point (derived) and the destination's + 27 (tuned, id's), add GetSource to the box and (81, 81, 25) rows, and the ledger's spawn-functions row now cites every queuing file; counts are now 9/7/6/0/7 over 29 rows, which partition.py accepts. New claims C123 (code reading) and C124 (inference); chapter_map.md §4 homes the three functions in Chapter 2. Records: [review 004](research/reviews/004_code_check_chapter_02.md), [classification.md Chapter 2](research/classification.md#chapter-2).

**Decisions**

- The destination's + 27 is classed 'tuned constant (id's)', as Chapter 1 classes id's 84-unit spawn radius: id's info_teleport_destination has the same literal and no comment.
- GetSource is added to the existing box and (81, 81, 25) rows rather than given new rows, because it copies the spawn spot's values; so Table 2.5 grows by two rows, not four.
- The prose after Table 2.5 now says 'the two of Field's that bear on the routes' and names id's 27-unit lift, since that constant moves a destination's point and so its link distances.
- The F4 server-option wording (powerups option) and the other Correction C items are left to follow_0029_03 as queued.
- chapter_map.md §4 gains homes for trigger_teleport, info_teleport_destination and GetSource (287 rows); default partition output is unchanged, --with-callbacks now counts GetSource in Chapter 2.

**Checks**

- Reread 0.12c triggers.qc 396-466, items.qc 62-115, marker.qc 12-36 and 297-301, doors.qc 436-449, and every AddToQue call (grep); id_qw/triggers.qc 461-473 confirms id's + 27.
- Lineage of the three new Table 2.1 functions read from code_inventory.json and lineage.json (both builds agree).
- python3 -I workflow/tools/check_excerpts.py content/docs/02-the-waypoint-graph.md: 14 blocks, 44 segments match, 0 fail.
- python3 -I workflow/tools/partition.py: Chapter 2 row 9/7/6/0/7 (29 counted) agrees with the ledger's Counts line; totals 279 counted, 93 tuned, 47 derived. Also run with --with-callbacks.
- python3 -I workflow/publication/book.py check passed. Hugo was not run.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Figure 1.2's engine box and alt text still say the engine moves every entity; the caption corrects it and teach_01 relabels the box.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath and BestEnemy do is untraced.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, C122): §2.6, §2.7 and the practical section now state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (10 have a teleporter trigger's single outgoing link, and a teleporter is never a lookup destination); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapters 3 and 5 say 'shortest route' of lookup results; their code checks should keep that wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item precedes the first loader is inferred from ED_Alloc slot reuse, not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.

## 32. [Tidy the smaller Chapter 2 statements from review 004](prompts/03_framework/follow_0029_03.md)

Applied review 004 F3, F4, F5, F7 and F8 (Correction C) to Chapter 2, after rereading each anchor against the source, and named the powerup option in Table 2.5's and the ledger's server-option row. §2.4: LSQ (marker.qc 133-138) pads the last, partly filled block with world, shifting its entries to the block's start (dm6: m101-m124), as Appendix B §B.2 already said. §2.3: FL_REMOVE now lists health and armor above deathmatch 5, weapons above 3, ammunition in 4 and 6, and the three powerups when the powerup option is off (items.qc 150, 370, 409, 447, 626, 943, 1318, 1395, 1456), and PlaceItem's nextthink -1 (76-80). The reread adds one fact the review did not state: the option is bit 1 of samelevel (botimp.qc 72, 141; defs.qc 1098), so powerups are removed by default; the sentence and the row say so (new claim C125), and code_check_04 now checks what that means for Chapter 4's quad and ring and assumption E6. §2.6 fourth bullet: items share the first loader's frame (items.qc 113, world.qc 37-38), with the inference labelled; the reread of InitFrogbots (lists.qc 146-173) shows the bot pool also spawns before the loaders, so the text names 'the bot entities and waypoints that InitFrogbots spawns' instead of the review's waypoints alone. Table 2.1 note: lineage.json is now code text, not a link outside the site. §2.7: the .Z1_task test is also in frogbot_marker_touch (botai.qc 1061, function begins 901). The whole chapter file ships in the update, as Corrections A and B shipped it.

**Decisions**

- Shipped content/docs/02-the-waypoint-graph.md whole in the update, because follow_0029_01 and follow_0029_02 shipped it (manual empty).
- LSQ sentence: reread-justified variant of the review text ('shifts that block's entries down to its start'; 'on dm6 that block holds m101 to m124'), same meaning, matching Appendix B §B.2.
- FL_REMOVE sentence: review text with the powerups named (invulnerability, invisibility, quad) and the option named as the server's powerup option, off by default (bit 1 of samelevel), because engine default samelevel is 0 and the archive's configs never set it.
- §2.6 bullet: variant of the review text naming the bot entities as well as the waypoints, because InitFrogbots spawns the pool and postphysics before LoadMarkers spawns waypoints and loaders.
- Recorded the FL_REMOVE conditions as C125 rather than editing C47; extended code_check_04's task (ID kept) to trace a default-removed powerup's scoring.

**Checks**

- Reread marker.qc 127-138 and 146-213 (LSQ, AddToQue_apply); items.qc 62-115 and each FL_REMOVE site (150-151, 370-371, 409-410, 447-448, 626-629 and the five other weapons, 943-945 and the four other ammunition, 1317-1318, 1394-1395, 1455-1456); botimp.qc 70-80 and 141; defs.qc 1098; readme.txt 'powerup' and 'samelevel' entries; world.qc 31-38; lists.qc 146-173; marker.qc 245-285 (AssignVirtualGoal), 333-395 (LoadMarkers, spawn_load); botai.qc 901 and 1055-1061.
- check_excerpts.py on content/docs/02-the-waypoint-graph.md: 14 blocks, 44 segments match, 0 fail.
- Each of the five anchors and Table 2.5's server-option row replaced exactly once by script; the ledger row and its counts note in classification.md name the powerup option; class counts unchanged.
- make finish (book check, views, receipt, update.zip).

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Figure 1.2's engine box and alt text still say the engine moves every entity; the caption corrects it and teach_01 relabels the box.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath and BestEnemy do is untraced.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, C122): §2.6, §2.7 and the practical section now state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (10 have a teleporter trigger's single outgoing link, and a teleporter is never a lookup destination); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapters 3 and 5 say 'shortest route' of lookup results; their code checks should keep that wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 4 (C125): the powerup option is bit 1 of samelevel and off by default, so at the example's settings the quad, ring and pentagram are FL_REMOVE items with nextthink -1; how goal scoring treats them and whether §4's quad and ring discussion and E6 need a sentence is queued in code_check_04.

## 33. [Recheck — Check the chapter against the code — Chapter 2 — The waypoint graph and its route times](prompts/03_framework/recheck_0029.md)

Rechecked Chapter 2 after the review 004 corrections against the stored 0.12c source, id's QuakeWorld QuakeC for one contrast, the stored 0.13 source for §2.12, code_inventory.json and lineage.json. Verdict limited; review filed as workflow/research/reviews/005_recheck_chapter_02.md. All 14 excerpts and 44 segments match exactly (the project's checker and an independent matcher), every Table 2.1 caller exists, every lineage label and token count agrees with the inventory, the map-data counts, the dm6 route arithmetic, the zone-1 analysis, the 77, 71 and 29 in-zone no-route pairs and the 0.13 paragraph recompute, and review 004's F1 to F8 are correctly repaired (F2 and F4 checked line by line against triggers.qc and items.qc). Classes and the 9/7/6/0/7 counts stand, and nothing outside the stopping rule was added. Two P2 statements remain: F1, §2.7 says the 21 in-zone targets are markers their zone's own links never reach, but eight on dm4 are reached from some members (13 of 21 have no in-zone in-link); F2, the opening says Field typed or recorded every waypoint's position, but 54, 51 and 51 markers are the level's own entities whose positions come from the level. Seven P3 items: Table 2.1 omits the item spawn functions that call G19-G24; §2.2 says four typed-in rows where five are; §2.1 says everything in the chapter runs once; §2.8 drops the nextthink > 0 condition; the powerup default (value 1 of samelevel) is stated as a fact; §2.11 omits a pre-game T_Damage reader of .T; and C122, waypoints.md and the status line count 10 single-outgoing-link targets where the files have 12. One focused correction (Correction D, exact text in review 005 §8) is queued; no manuscript change made here.

**Checks**

- make begin run once; next.md and prompts/03_framework/recheck_0029.md carry identical prompt blocks and status.json names recheck_0029, so the prompt is not stale.
- Read project.md, instructions.md, operator.md, style.md (to the visual section), brief.json chapter 2, status.md, review 004, the whole of content/docs/02-the-waypoint-graph.md, the Chapter 2 ledger, claims C39-C48 and C122-C125, waypoints.md and chapter_map.md rows for the new functions.
- python3 workflow/tools/check_excerpts.py on Chapter 2: 14 blocks, 44 segments match, 0 fail, 0 unlabeled. A separate matcher written for this review (contiguous source lines, in order, tab = four spaces, caption file) found the same 44 segments at the lines listed in review 005 §3.
- Grep and enclosing-function check of every caller in Table 2.1 (InvalidMap, LoadMarkers, AssignVirtualGoal, ExistsPath, set_view_ofs_z, AddToQue_apply, the item callers of G19-G24, every .zone_marker() call, every to_marker and from_marker assignment outside marker.qc); code_inventory.json callers compared; one gap (F3).
- Read triggers.qc 380-470 against id_qw/triggers.qc, items.qc 62-125 and every FL_REMOVE site, client.qc 700-748, doors.qc 436-452 and 715-728, buttons.qc, plats.qc, lists.qc 140-176, world.qc 1-60 and 240-295, botimp.qc 60-150 and 520-556, defs.qc 1090-1112 and 1544-1730, and marker.qc 1-460, 560-760 and 976-1000; the stored 0.13 route_calc.qc, loadmap.qc, maps.h and route_lookup.qc for §2.12.
- Independent parser over the three map files: N, links, descriptions, zones, goal indices, zoned markers, .T, .view_ofs_z, LSQ, dm6_door and Z14-Z16 all agree with Tables 2.3 and 2.5; Table 2.4 recomputed from the N coordinates; zone 12 chain, S8_time 1.3223 s, the five links into zone 1 and their descriptions, m41's six descriptions and the section 2.9 sketch recomputed.
- My own same-zone reachability script reproduces zone_reach.py: 77 of 1,436, 71 of 1,432 and 29 of 2,076 pairs, 14, 5 and 2 targets; target properties show 13 of 21 with no in-zone in-link and 12 with a single outgoing link (the records say 10) and eight dm4 targets reached from some members.
- python3 -I workflow/tools/route_model.py run unchanged: assertions pass; 54,132 exact, 3,846 finite overshoots, 361,672 at 1000 or more of 419,650 pairs with a route. python3 workflow/tools/partition.py: Chapter 2 row 9/7/6/0/7, 29 counted, 1 server option.
- lineage.json and code_inventory.json read for the labels and token counts of info_player_deathmatch, PlaceItem, info_teleport_destination, StartItem, trigger_teleport and GetSource; id_qw/triggers.qc 470 for id's + 27.
- All 21 distinct internal links and anchors in Chapter 2 resolve; no task id, review id or claim id appears in the chapter body. make check passed before the review file was added.
- Not checked: engine sources were not re-fetched (SV_LinkEdict widening and ED_Alloc reuse rest on L23); nothing was compiled or run; BSP entity lists, m1-m51 identities and the m121 to m57 geometry are unavailable; the think order of items against the first loader remains the chapter's labeled inference; 0.13 stages after Calc_G_time_3_path are unread.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch; the teaching pass draws it (or folds it into the chapter's main diagram).
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: the teaching pass should draw the scoring flow and may want a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch; the visual pass draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch; the visual pass draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch; the visual pass draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch; the visual pass draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure the teaching pass draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Figure 1.2's engine box and alt text still say the engine moves every entity; the caption corrects it and teach_01 relabels the box.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath and BestEnemy do is untraced.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, C122): §2.6, §2.7 and the practical section now state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; review 005 F8 corrects the 10 of the earlier records); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapters 3 and 5 say 'shortest route' of lookup results; their code checks should keep that wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 4 (C125): the powerup option is bit 1 of samelevel and off by default, so at the example's settings the quad, ring and pentagram are FL_REMOVE items with nextthink -1; how goal scoring treats them and whether §4's quad and ring discussion and E6 need a sentence is queued in code_check_04.
- Chapter 2 (review 005, verdict limited): Correction D (follow_0033_01) is queued with exact text for F1 (the 21 in-zone 'no route' targets are not all unreached: eight on dm4 are reached from some members), F2 (the opening and practical section say Field typed all positions; the 54, 51 and 51 entity markers take theirs from the level), F3 (Table 2.1 omits the item callers of G19-G24), F4-F7 and F9 (copy and one-clause fixes) and the F8 record counts; no Chapter 2 manuscript text has changed.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. Correction D states the assumption in §2.3 and Table 2.5.

## 34. [Streamline the plan to one code check per chapter and add a reader round](prompts/extra/extra_0034.md)

At Jason's request (20 Dec 2026) the plan now gives each remaining chapter one code check and one repair task with no recheck chat, then a reader round in which Jason reads the chapter in Hugo and the chat replaces its ASCII-art text sketches with SVG figures. Queue head follow_0033_01 (Chapter 2's last repair) is unchanged; reader_01 and reader_02 follow it, then code_check_03, its repair, reader_03, and so on to Chapter 9. The nine later author-notes tasks (author_chapter_01-09) are removed because the reader round replaces them. flow.py now honours a plan flag "recheck": false and allows at most one repair insert for such a gate; test_pack.py covers it.

**Decisions**

- Chapter code checks 03-09 carry "recheck": false: one review, all corrections in one repair task, no recheck. Whole-book gates (foundation_review, reader_review, short_review, final_review, release_review) keep the automatic recheck.
- The reader round sits after each chapter's code check and repair and before the teaching and plain-language passes, so figures are drawn from checked text and the teaching pass reuses them instead of redrawing.
- Chapters 1 and 2 have finished their checks, so reader_01 and reader_02 come right after follow_0033_01 and before code_check_03.
- author_chapter_01-09 are dropped (reversible): the reader round covers per-chapter notes; author_framework and author_book keep Jason's end-to-end readings.
- teach_01-09 now reuse the reader-round figures and draw new ones only where needed.
- Recorded as A7 and two local working rules in project.md; instructions.md and operator.md describe the exception.

**Checks**

- make test passes, including the new test_single_review_without_recheck (two inserts refused, one insert queued with no recheck).
- Text sketch inventory by grep of ```text fences: Ch1 §1.6, Ch2 §2.1 and §2.9, Ch3 §3.1, Ch4 §4.1, Ch5 §5.1, Ch6 §6.1, Ch7 §7.1, Ch8 §8.1, Ch9 none; each reader prompt names its chapter's sketches.
- No manuscript file changed in this chat.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch (§1.6); reader_01 draws it as a state diagram.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: reader_04 replaces the §4.1 text sketch and draws the scoring flow; the teaching pass may add a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure reader_01 draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Figure 1.2's engine box and alt text still say the engine moves every entity; the caption corrects it and reader_01 relabels the box.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath and BestEnemy do is untraced.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, C122): §2.6, §2.7 and the practical section now state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; review 005 F8 corrects the 10 of the earlier records); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapters 3 and 5 say 'shortest route' of lookup results; their code checks should keep that wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 4 (C125): the powerup option is bit 1 of samelevel and off by default, so at the example's settings the quad, ring and pentagram are FL_REMOVE items with nextthink -1; how goal scoring treats them and whether §4's quad and ring discussion and E6 need a sentence is queued in code_check_04.
- Chapter 2 (review 005, verdict limited): Correction D (follow_0033_01) is queued with exact text for F1 (the 21 in-zone 'no route' targets are not all unreached: eight on dm4 are reached from some members), F2 (the opening and practical section say Field typed all positions; the 54, 51 and 51 entity markers take theirs from the level), F3 (Table 2.1 omits the item callers of G19-G24), F4-F7 and F9 (copy and one-clause fixes) and the F8 record counts; no Chapter 2 manuscript text has changed.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. Correction D states the assumption in §2.3 and Table 2.5.
- Chapter 2: the two text sketches (§2.1 load pipeline, §2.9 dm6 fragment) are replaced by reader_02, after follow_0033_01.

## 35. [Apply review 005's corrections to Chapter 2](prompts/03_framework/follow_0033_01.md)

Applied Correction D of review 005 (workflow/research/reviews/005_recheck_chapter_02.md §8) to Chapter 2 after rereading every anchor against the stored 0.12c source and map files. Manuscript (content/docs/02-the-waypoint-graph.md, shipped whole): the opening and the practical section now say Field typed the links, descriptions, zones, most goal numbers and the positions of the 60, 73 and 81 placed waypoints, while the level supplies the positions of the 54, 51 and 51 entity markers (F2); §2.1 says the load runs once (F5); §2.2 counts five map-file rows (F4); Table 2.1 splits G and Z and names the item callers of G19-G24 (F3); §2.3 and Table 2.5 state value 1 of samelevel and the assumed engine default of 0 (F7); §2.7 says 13 of the 21 in-zone 'no route' targets have no in-zone link and eight on dm4 are reached from some members only (F1); §2.8 adds the positive .nextthink condition (F6); §2.11 names T_Damage's pre-game reader of .T (F9). Records: C122 (claims.md, claims.json) and waypoints.md §3 finding 8 now give 12 single-outgoing-link targets, 11 with no in-zone in-link, m25 an item (F8); C125 and the Chapter 2 ledger row say 'value 1 of samelevel'. check_excerpts.py: 44 segments match, 0 fail; partition.py: Chapter 2 still 9, 7, 6, 0, 7.

**Decisions**

- Opening paragraph: besides review 005's replacement, the preceding sentence 'For each waypoint the list gives a position, ...' became 'Each waypoint has a position, ...', because the reread showed it still credited the file with the entity markers' positions, which the F2 replacement denies.
- §2.11 (F9): the replacement says the bot is 'hit while invincible and whose touch marker is UNREACHABLE' instead of 'standing on an UNREACHABLE marker', because the branch sits in T_Damage under invincible_finished >= time and reads targ.touch_marker.T (combat.qc 166-177).
- Practical section, third paragraph: 'zone_reach.py reports the unreachable members' became 'reports each such member and how many members of its zone cannot reach it', the same F1 overstatement outside the review's list; it matches the script's output.
- waypoints.md finding 8: the 'eight reached from some members' sentence names their zones (m8 in zone 2, the rest in zone 10), since only zone 10 is the split zone.
- C125's limit was already in claims.md; no change was needed there beyond the 'value 1' wording.

**Checks**

- Every old string of review 005 §8 occurs exactly once in the chapter before editing (grep -cF).
- Reread anchors: items.qc 624, 662, 700, 942, 982, 1062, 1108, 1130 call G21, G22, G20, G24, G23, G19, G24, G23 in weapon_supershotgun, weapon_nailgun, weapon_supernailgun, item_shells, item_spikes, item_cells and item_weapon; defs.qc 1098 GAME_ENABLE_POWERUPS = 1; botimp.qc 72, 141; no samelevel in frogbot.cfg, frontend.cfg or quake.rc; marker.qc 274 tests nextthink > 0 && think == SUB_regen; combat.qc 166-177 pre-game T_Damage branch; waypoints.md §2 gives 60/73/81 placed and 54/51/51 entity markers.
- python3 -I workflow/tools/zone_reach.py: 77/71/29 pairs, 14/5/2 targets (unchanged). A throwaway listing of out-degree, in-zone in-links and goal for each of the 21 targets confirmed 13 with no in-zone in-link, the other 8 on dm4, 12 with one outgoing link (11 of them without in-zone in-link), m25 goal 8, m5 -> m6 (zone 10 -> 8).
- python3 -I workflow/tools/check_excerpts.py content/docs/02-the-waypoint-graph.md: 14 blocks, 44 segments match, 0 do not, 0 unlabeled.
- python3 -I workflow/tools/partition.py: Chapter 2 row 9, 7, 6, 0, 7 (4), 29 counted, 1 server option; totals unchanged (279).
- python3 -I workflow/publication/book.py check passed; claims.json parses.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 rendering is unchecked in Hugo (Tables 1.1-1.4, KaTeX in Table 1.3, the text sketch in §1.6); run make test-site and make site locally.
- Chapter 1: the bot life cycle is a text sketch (§1.6); reader_01 draws it as a state diagram.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: reader_04 replaces the §4.1 text sketch and draws the scoring flow; the teaching pass may add a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Chapter 1: the life-cycle figure reader_01 draws must include the RemoveBot edge back to the pool.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Figure 1.2's engine box and alt text still say the engine moves every entity; the caption corrects it and reader_01 relabels the box.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath and BestEnemy do is untraced.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, review 005 F1 and F8, C122): §2.6, §2.7 and the practical section state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29; 21 targets, 13 with no in-zone link, 8 on dm4 reached from some members only). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; m25 is an item, goal 8); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapters 3 and 5 say 'shortest route' of lookup results; their code checks should keep that wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 4 (C125): the powerup option is bit 1 of samelevel and off by default, so at the example's settings the quad, ring and pentagram are FL_REMOVE items with nextthink -1; how goal scoring treats them and whether §4's quad and ring discussion and E6 need a sentence is queued in code_check_04.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §2.3, Table 2.5, C125 and the ledger now state it as an assumption.
- Chapter 2: the two text sketches (§2.1 load pipeline, §2.9 dm6 fragment) are replaced by reader_02, after follow_0033_01.
- Chapter 2 (review 005 §11): the info_player_deathmatch caption and §2.11 call the // CTF precaching Zoid's, which rests on the readme credit and Field's markers, not a diff ('marked CTF' would be safer until then); AddToQue_apply silently stops storing beyond 300 entities in the shipped build (no supported map is near, 132 at most); teleport destinations are lookup destinations, so some of the eight dm4 targets reached from some members only may be destinations bots land on (needs the entity list). For reader_02 or the final consistency pass.

## 36. [Read the chapter in Hugo and fix its diagrams — Chapter 1 — One server frame for one bot](prompts/03_framework/reader_01.md)

Reader round for Chapter 1 from Jason's notes (workflow/research/reader_01_notes.md). The §1.6 text sketch is replaced by a generated state diagram (Figure 1.4, with RemoveBot back to the pool), and four more generated figures are added: the frame timeline relabeled with each step's chapter (Figure 1.1), how AddBot turns a pool entity into a player (1.2), one player in FrameAI's second pass (1.3) and the example bot's first 0.7 s (1.5). Each generator under workflow/tools (shared figkit.py) checks every box and edge against the stored source or code_inventory.json. The long function table is split by stage (Tables 1.1, 1.2, 1.7) and the FrameAI block table by pass (1.3-1.5, with linked chapter cells); the skill dial is now Table 1.6 and the inputs Table 1.8, with references updated in Chapters 3-6 and 9, claims and the ledger. The diagram key moved to the Introduction; Chapter 1 names Field only for authorship. Introduction notes go to the introduction and closing tasks; the waypoint-library claim is queued as waypoint_libraries.

**Decisions**

- Legend moved from Chapter 1 to the Introduction's 'How we will read the code' (unnumbered, anchor reading-the-code); Chapter 1 gives a one-sentence key (reversible).
- Style: name Field only for authorship, lineage, comments and readmes; the program's structures are 'the Frogbot's'. Chapter 1 applied; later chapters in their reader rounds.
- Style: reader rounds give each excerpted function with branching control flow a generated figure, split long function tables by stage or pass beside their prose, keep figures out of the opening answer and the practical section, and use no Mermaid (needs page scripts, not Pandoc-portable).
- Vocabulary: state diagrams may group states on a #E4E9ED ground with a label (style.md and the legend updated) for Figure 1.4's 'on the client list'.
- Chapter 1 renumbering: Figures 1.1 frame timeline (was 1.2), 1.2 bot joins, 1.3 think pass, 1.4 life cycle, 1.5 first thinks; Tables 1.1 frame functions, 1.2 load and join, 1.3-1.5 FrameAI blocks by pass, 1.6 skill dial (was 1.3), 1.7 death and respawn, 1.8 decisive inputs (was 1.4). Stable IDs f02_bot_joins, f03_think_pass, f04_bot_life_cycle, f05_first_thinks.
- Notes dispositions are recorded in workflow/research/reader_01_notes.md: adopted (diagrams, table splits, §1.6 figure, legend move, Field naming, per-function figures, time figure), declined (Mermaid; 'unique' and player preference), deferred (reading guide and method to introduction; conclusion scope to closing), queued (waypoint_libraries).
- Introduction edits (controls sentence, three-maps sentence, legend and anchor) are given to Jason inline; Chapter 1's link to #reading-the-code depends on them.
- New claims C126 (life cycle) and C127 (first thinks schedule); C34 and C35 updated. make refresh run after the hand edits to plan.json (reader_02-09, introduction, closing, new waypoint_libraries).

**Checks**

- Generators run: frame_timeline_svg.py, join_call_graph_svg.py, think_pass_svg.py, life_cycle_svg.py, first_second_svg.py, legend_svg.py; each passed its source and inventory trace checks.
- Each new or changed SVG rendered with cairosvg at 720 px and at 446 px (about 118 mm) in color and grayscale and inspected; overlaps and cramped labels fixed (Figure 1.2 column widths, Figure 1.3 diamond text and rails, Figure 1.4 label spacing, Figure 1.1 chapter tag against the wrap arrow).
- Chapter 1 rendered with Pandoc and headless Chrome and inspected (figures, split tables, captions).
- check_excerpts.py: Chapter 1 4 blocks, 20 segments, 0 failures (unchanged); no new failures elsewhere (Chapter 4's 2 and Appendix B's 1 are the known open issues).
- workflow/publication/book.py check passes (labels, anchors, every figure and table referenced); make refresh, make check and make test pass.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 as revised by reader_01 (Figures 1.1-1.5, Tables 1.1-1.8, KaTeX in Table 1.6) and the Introduction's diagram key were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally and check the figures and the split tables.
- Chapter 2 rendering is unchecked in Hugo (Tables 2.1-2.5, text sketches); run make test-site and make site locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: reader_04 replaces the §4.1 text sketch and draws the scoring flow; the teaching pass may add a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath and BestEnemy do is untraced.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, review 005 F1 and F8, C122): §2.6, §2.7 and the practical section state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29; 21 targets, 13 with no in-zone link, 8 on dm4 reached from some members only). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; m25 is an item, goal 8); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapters 3 and 5 say 'shortest route' of lookup results; their code checks should keep that wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 4 (C125): the powerup option is bit 1 of samelevel and off by default, so at the example's settings the quad, ring and pentagram are FL_REMOVE items with nextthink -1; how goal scoring treats them and whether §4's quad and ring discussion and E6 need a sentence is queued in code_check_04.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §2.3, Table 2.5, C125 and the ledger now state it as an assumption.
- Chapter 2: the two text sketches (§2.1 load pipeline, §2.9 dm6 fragment) are replaced by reader_02, after follow_0033_01.
- Chapter 2 (review 005 §11): the info_player_deathmatch caption and §2.11 call the // CTF precaching Zoid's, which rests on the readme credit and Field's markers, not a diff ('marked CTF' would be safer until then); AddToQue_apply silently stops storing beyond 300 entities in the shipped build (no supported map is near, 132 at most); teleport destinations are lookup destinations, so some of the eight dm4 targets reached from some members only may be destinations bots land on (needs the entity list). For reader_02 or the final consistency pass.
- Waypoint libraries: Jason reports waypoint files for many more maps in QuakeBotArchive bin/frogbot; the Introduction now says only that Field shipped three maps compiled in. Queued as waypoint_libraries (before integrate).
- Naming: Chapters 2-9 still write 'Field's' for the program's structures (for example 'Field's client list'); each reader round applies the new style rule (plan text of reader_02 to reader_09 updated).
- Chapter 1 figures abstract by design, as their captions say: Figure 1.3 leaves out UpdateWeapons; Figure 1.4 leaves out death and ClientKill from 'alive, unaware'; Figure 1.2 leaves out SaveFrogbot, SetColorName, UpdateFrags and AddRandomBot.
- Reading of Jason's 'no pictures in the first and last sections': taken as the opening answer and the practical section; if he meant §1.1 too, Figure 1.1 can move to the end of §1.4 (workflow/research/reader_01_notes.md).

**Manual**

- content/docs/00-introduction.md

## 37. [Read the chapter in Hugo and fix its diagrams — Chapter 2 — The waypoint graph and its route times](prompts/03_framework/reader_02.md)

Reader round for Chapter 2 from Jason's notes (workflow/research/reader_02_notes.md). Both text sketches are replaced by generated SVG figures: the load as a call graph in five time bands (Figure 2.1, f06_load_pipeline) and the dm6 duel's fragment as a map view, the six placed waypoints in side view at their stored coordinates and the map entities in dotted schematic outlines (Figure 2.8, f13_dm6_fragment). Six more generated figures: the three routes to a marker with PlaceItem's branch (2.2), Calc_G_time_1 with TravelTime (2.3), one Calc_G_time_2 think with the apply test (2.4), what Z12 stores on m58 and how the lookup from m121 reads it (2.5), a real dm6 lookup that reads 1000, m66 to m53 against 1.5243 s through m102 (2.6), and AssignVirtualGoal (2.7). Each generator under workflow/tools (figkit.py gained a data arrow, data box and map-view helpers, existing figures unchanged byte for byte) checks every box, edge, value and map datum against the stored source, the inventory or map_dm6.qc. Table 2.1 is split by stage into Tables 2.2, 2.4, 2.8 and 2.10 and Table 2.5 into Tables 2.3, 2.6, 2.9 and 2.11, each beside its prose with linked Explained-in cells; rows and ledger counts unchanged. Small fixes: AddToQue_apply's 300-entity limit stated, the CTF precaching no longer attributed to Zoid, one 'Field sets' made 'the code sets'. Excerpts unchanged. Cross-references renumbered in Chapters 5, 7, 8 and 9, claims C12, C41, C43, C67, C122 and the ledger notes.

**Decisions**

- All five reader notes adopted; none needed new investigation, so no task is queued (workflow/research/reader_02_notes.md).
- Figure 2.8 uses a side view (x right, height up) instead of the map-view default of x right, y up: the six placed waypoints lie within 5 units of one y, so the side view is exact to that and shows the 96-unit climb from m121 to m57; the caption says so. Map entities without stored positions are drawn schematically inside dotted outlines.
- Figure 2.1 is an overview (five bands, one or two boxes each) rather than the full call graph, because the full graph was about 20 nodes and 1,100 units tall; band 2 is detailed by Table 2.4 and §2.4, bands 3 and 4 by Figures 2.3 and 2.4, band 5 by Figures 2.5 and 2.7.
- No separate figure for LoadMarkers' three-way name test or Set_sub_arrival_time's nested tests: the first is a note in Figure 2.1 and a row of Table 2.4, the second is a lookup from index to function shown in Figure 2.5.
- Chapter 2 and the one-reference changes in Chapters 5, 7, 8 and 9 ship in the update ZIP, not as inline edits (cross-book renumbering and a whole-chapter revision).

**Checks**

- make begin run once before edits; workflow/next.md named reader_02, matching plan.json.
- Each of the eight SVGs rendered with headless Chrome at actual size (720 wide), in grayscale and at 446 px (118 mm); overlaps and cramped labels fixed over several iterations. Lineage stays legible in grayscale by fill and dash.
- The two existing Chapter 1 generators that use figkit regenerate byte-identical output after the figkit additions.
- check_excerpts.py on Chapter 2: 14 blocks, 44 segments match, 0 fail; the 14 code blocks are byte-identical to the input. Book-wide: only the known Chapter 4 (2) and Appendix B (1) failures.
- Ledger rows recounted from Tables 2.3, 2.6, 2.9 and 2.11: 30 rows, map data 9, tuned 7 (one id's), derived 6, general logic 7, server option 1, as before.
- Chapter 2 rendered with Pandoc and headless Chrome (figures, split tables); not with Hugo, which is not installed here and the review ZIP carries no layouts.
- make check and make test pass.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 as revised by reader_01 (Figures 1.1-1.5, Tables 1.1-1.8, KaTeX in Table 1.6) and the Introduction's diagram key were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally and check the figures and the split tables.
- Chapter 2 rendering is unchecked in Hugo (Figures 2.1-2.8, Tables 2.1-2.11; rendered with Pandoc and headless Chrome only); run make serve locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: reader_04 replaces the §4.1 text sketch and draws the scoring flow; the teaching pass may add a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath and BestEnemy do is untraced.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, review 005 F1 and F8, C122): §2.6, §2.7 and the practical section state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29; 21 targets, 13 with no in-zone link, 8 on dm4 reached from some members only). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; m25 is an item, goal 8); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapters 3 and 5 say 'shortest route' of lookup results; their code checks should keep that wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 4 (C125): the powerup option is bit 1 of samelevel and off by default, so at the example's settings the quad, ring and pentagram are FL_REMOVE items with nextthink -1; how goal scoring treats them and whether §4's quad and ring discussion and E6 need a sentence is queued in code_check_04.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §2.3, Table 2.5, C125 and the ledger now state it as an assumption.
- Chapter 2 (review 005 §11): teleport destinations are lookup destinations, so some of the eight dm4 targets reached from some members only may be destinations bots land on (needs the entity list). The CTF wording and the 300-entity limit were settled by reader_02.
- Waypoint libraries: Jason reports waypoint files for many more maps in QuakeBotArchive bin/frogbot; the Introduction now says only that Field shipped three maps compiled in. Queued as waypoint_libraries (before integrate).
- Naming: Chapters 3-9 still write 'Field's' for the program's structures (for example 'Field's client list'); each reader round applies the new style rule (Chapter 2 done by reader_02).
- Chapter 1 figures abstract by design, as their captions say: Figure 1.3 leaves out UpdateWeapons; Figure 1.4 leaves out death and ClientKill from 'alive, unaware'; Figure 1.2 leaves out SaveFrogbot, SetColorName, UpdateFrags and AddRandomBot.
- Reading of Jason's 'no pictures in the first and last sections': taken as the opening answer and the practical section; if he meant §1.1 too, Figure 1.1 can move to the end of §1.4 (workflow/research/reader_01_notes.md).
- Chapter 2 figures abstract by design, as their captions say: Figure 2.1 is an overview (detail in Table 2.4 and Figures 2.3-2.5, 2.7); Figure 2.8 leaves out the other links of m57, m122, m120, m58 and zone 1's internal links, and places the map entities schematically until the dm6 entity list is read.

## 38. [Check the chapter against the code — Chapter 3 — Noticing and choosing an enemy](prompts/03_framework/code_check_03.md)

Chapter 3 checked against the stored 0.12c and 0.13 source (review 006, [workflow/research/reviews/006_code_check_chapter_03.md](research/reviews/006_code_check_chapter_03.md)). Verdict repair. All 10 excerpts match (11 segments), every caller and edge in Table 3.1 exists, every lineage label agrees with lineage.json, and Table 3.3 recounts as 1 map data, 9 tuned, 2 derived, 0 skill, 13 general logic, 2 server options. The main answer stands. Defects: §3.4 says NOTARGET_ENEMY stops every change of enemy, but SetMouse's aim trace and T_Damage ignore it (F1); the bot itself can be its own look target after its own splash, as Chapter 6 already says (F2); dead candidates are skipped because PlayerDie clears .touch_marker (F3); 'shortest route' needs the 1000 lookup reading and the 5 s cap (F4); 0.13's check_sound tests the return of a now-void Visible_360, which under id's qcc is always 0 (F5, inference); plus six small fixes (F6-F11). One repair task, Correction E, carries exact replacement text; no manuscript text changed here.

**Decisions**

- Verdict repair: F1 is a false statement a reader would act on; F2-F5 are omissions that lead to wrong conclusions. All corrections go into one repair task (plan flag recheck false).
- Added claims C128-C131 and source L24 (id's qcc and NetQuake pr_exec.c, fetched to settle what a value-less return yields and what a null function call does); C53 and C54 set to qualified until the repair applies E3 and E12.
- No ledger row changes: the dead-candidate skip, the world-waypoint case and the self look target follow from existing rows, so partition.py needs no rerun for Chapter 3.
- The SetPath half of the C121 world-waypoint question stays with code_check_05; the .firepower description stays with code_check_04.

**Checks**

- make begin run once before edits; workflow/next.md named code_check_03, matching the head of plan.json.
- check_excerpts.py on content/docs/03-noticing-an-enemy.md: 10 blocks, 11 segments match, 0 fail, 0 unlabeled; each block also placed at its source lines by hand.
- Every caller and call edge in Table 3.1 and the prose found with grep over all 32 .qc files; sound calls recounted by a throwaway script that strips comments (106 in 11 files, each after a msg_entity assignment in its function).
- Lineage classes read from lineage.json for both builds; T_Damage keeps 274 of 615 id tokens in the QuakeWorld build.
- Table 3.3 recounted against the Chapter 3 ledger rows: 1, 9, 2, 0, 13 and 2 server options.
- 0.13 botenemy.qc, botutil.qc and botthink.qc read for every statement of §3.11.
- id's qcc (qcc/pr_comp.c, qcc.h) and WinQuake/pr_exec.c fetched from id's GitHub repositories (L24) and read at the cited lines; nothing compiled or run.
- Every REPLACE anchor of Correction E checked by script to occur exactly once in the chapter.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 as revised by reader_01 (Figures 1.1-1.5, Tables 1.1-1.8, KaTeX in Table 1.6) and the Introduction's diagram key were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally and check the figures and the split tables.
- Chapter 2 rendering is unchecked in Hugo (Figures 2.1-2.8, Tables 2.1-2.11; rendered with Pandoc and headless Chrome only); run make serve locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: reader_04 replaces the §4.1 text sketch and draws the scoring flow; the teaching pass may add a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath does is untraced; review 006 F9 (C131) traced BestEnemy: the first term reads 0 for every candidate and a blocked trace calls the world's null .zone_marker, a 'NULL function' program error in id's NetQuake interpreter (derivation; depends on whether the trace from the map origin is blocked; QuakeWorld interpreter unread).
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, review 005 F1 and F8, C122): §2.6, §2.7 and the practical section state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29; 21 targets, 13 with no in-zone link, 8 on dm4 reached from some members only). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; m25 is an item, goal 8); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapter 3's wording is corrected in review 006 Correction E (E2, E13); Chapter 5's code check should keep its 'shortest route' wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 4 (C125): the powerup option is bit 1 of samelevel and off by default, so at the example's settings the quad, ring and pentagram are FL_REMOVE items with nextthink -1; how goal scoring treats them and whether §4's quad and ring discussion and E6 need a sentence is queued in code_check_04.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §2.3, Table 2.5, C125 and the ledger now state it as an assumption.
- Chapter 2 (review 005 §11): teleport destinations are lookup destinations, so some of the eight dm4 targets reached from some members only may be destinations bots land on (needs the entity list). The CTF wording and the 300-entity limit were settled by reader_02.
- Waypoint libraries: Jason reports waypoint files for many more maps in QuakeBotArchive bin/frogbot; the Introduction now says only that Field shipped three maps compiled in. Queued as waypoint_libraries (before integrate).
- Naming: Chapters 3-9 still write 'Field's' for the program's structures (for example 'Field's client list'); each reader round applies the new style rule (Chapter 2 done by reader_02).
- Chapter 1 figures abstract by design, as their captions say: Figure 1.3 leaves out UpdateWeapons; Figure 1.4 leaves out death and ClientKill from 'alive, unaware'; Figure 1.2 leaves out SaveFrogbot, SetColorName, UpdateFrags and AddRandomBot.
- Reading of Jason's 'no pictures in the first and last sections': taken as the opening answer and the practical section; if he meant §1.1 too, Figure 1.1 can move to the end of §1.4 (workflow/research/reader_01_notes.md).
- Chapter 2 figures abstract by design, as their captions say: Figure 2.1 is an overview (detail in Table 2.4 and Figures 2.3-2.5, 2.7); Figure 2.8 leaves out the other links of m57, m122, m120, m58 and zone 1's internal links, and places the map entities schematically until the dm6 entity list is read.
- Chapter 3 (review 006): Correction E (the one repair task, no recheck) applies F1-F11 with exact text; until then §3.4 overstates NOTARGET_ENEMY (C130), omits the self look target (C86) and §3.11 calls 0.13's check_sound unchanged (C128). C53 and C54 stay 'qualified' until the repair confirms the text.
- Chapter 3/0.13 (C128): 0.13's check_sound tests the return of a void Visible_360; under id's qcc that value is 0, so hearing would never fire in 0.13. Field used meqcc v1.2, whose code for a value-less return is unchecked.
- Chapter 2 §2.7 says the stored source does not say which compiler accepted Zk_marker; the 0.12c readme names meqcc (Compiler Credit) and id's qcc accepts an entity() function with no return (it emits OP_DONE with operand 0, L24). For a later Chapter 2 pass or the consistency pass.
- Chapter 3 §3.7: the .firepower sentence omits the Strength rune's x2 and UpdateWeapons' alternative branch (botai.qc 792, 796-802); Chapter 4 owns the description (for code_check_04).

## 39. [Apply review 006's corrections to Chapter 3](prompts/03_framework/follow_0038_01.md)

Applied review 006 Correction E (E1-E14 with E2b, E2c and both parts of E11, E12 and E14) to Chapter 3 (content/docs/03-noticing-an-enemy.md) after rereading every anchor against the stored 0.12c and 0.13 source. Three replacement texts changed on reread: E2 (the 1000 reading is stated as Chapter 2 states it, for the zone member the lookup starts at, not only same-zone pairs), E8 (a success through the look cheat sets no memory, botutil.qc 114-115 and 147-148 return before the timer; the paragraph's first sentence now says so) and E12 (0.12c's T_Damage block already has attacker != targ on its friend branch, so 0.13's CheckCombatEnemy moves the test to guard the look target rather than adding it). E3 also names team protection as a third case in which a hit does not reach PlayerPain (combat.qc 166-207), and Table 3.2's NOTARGET_ENEMY row now matches E3. C53 and C54 restored to supported; C128, C130 and C131 refined against the applied text; C129 confirmed unchanged; classification.md unchanged. Review: workflow/research/reviews/006_code_check_chapter_03.md.

**Decisions**

- E2 reworded on reread: the lookup's 1000 reading arises when the zone's own links do not lead from the member the lookup starts at to the target (Chapter 2 §2.7), which includes but is not limited to same-zone pairs; the chapter says so and adds that the lookup is never less than the shortest route time.
- E8 reworded on reread: Visible_360 and Visible_infront return TRUE through NonTeleport before setting .visible_object_time, so the memory is opened only by a success through the trace; §3.5's 'Each success sets' became 'Each success through the trace sets ...; a success through the look cheat does not.'
- E12 reworded on reread: 0.12c combat.qc 154 already tests attacker != targ before the .friend branch; 0.13 botenemy.qc 66 moves it to guard the look-target assignment as well. The chapter says 'moves the test ... so that it also guards the look target'.
- E3 extended: T_Damage returns before th_pain for an invulnerable target and under team health protection (combat.qc 166-207), so the sentence names both with the fatal hit.
- Table 3.2's NOTARGET_ENEMY row changed from 'the bot ignores enemies' to 'the bot skips SetEnemy and hearing' to agree with E3 (same finding F1).
- The chapter ships whole in the update; no manual edits.

**Checks**

- make begin once; workflow/next.md names follow_0038_01, matching plan.json and status.json.
- Every anchor of section 9 found exactly once in the chapter before editing; each reread against 0.12c botai.qc 107-164, 1076-1094, 1815-1830, 1848-1858, 1985-2085; botutil.qc 78-168; combat.qc 140-236, 275-300; player.qc 350-356, 592-606; client.qc 115-140, 392-460, 650-670, 1652-1657; triggers.qc 22-30, 228-265, 335-345, 387; buttons.qc 40-47; marker.qc 781-793, 975-990; botimp.qc 548-554; readme.txt 494-502; and 0.13 botenemy.qc 55-130, botutil.qc 78-133, botthink.qc 58-105, readme.txt 84-88.
- python3 -I workflow/tools/check_excerpts.py content/docs/03-noticing-an-enemy.md: 10 blocks checked, 11 segments match, 0 do not, 0 unlabeled.
- python3 -I workflow/tools/partition.py: Chapter 3 row 1 map data, 9 tuned, 2 derived, 0 skill, 13 general logic (2 over map data), 2 server options; unchanged.
- make check passes.
- claims.json and claims.md: C53, C54 supported; C128 (inferred), C129, C130 (supported), C131 (inferred) match the applied text and keep their homes (§3.11, §3.3, §3.4, §3.3).

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 as revised by reader_01 (Figures 1.1-1.5, Tables 1.1-1.8, KaTeX in Table 1.6) and the Introduction's diagram key were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally and check the figures and the split tables.
- Chapter 2 rendering is unchecked in Hugo (Figures 2.1-2.8, Tables 2.1-2.11; rendered with Pandoc and headless Chrome only); run make serve locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 rendering is unchecked in Hugo (Tables 3.1-3.3, the text sketch); run make test-site and make site locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: reader_04 replaces the §4.1 text sketch and draws the scoring flow; the teaching pass may add a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath does is untraced; review 006 F9 (C131) traced BestEnemy: the first term reads 0 for every candidate and a blocked trace calls the world's null .zone_marker, a 'NULL function' program error in id's NetQuake interpreter (derivation; depends on whether the trace from the map origin is blocked; QuakeWorld interpreter unread).
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, review 005 F1 and F8, C122): §2.6, §2.7 and the practical section state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29; 21 targets, 13 with no in-zone link, 8 on dm4 reached from some members only). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; m25 is an item, goal 8); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapter 3's wording now follows C122 (§3.3, practical section); Chapter 5's code check should keep its 'shortest route' wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 4 (C125): the powerup option is bit 1 of samelevel and off by default, so at the example's settings the quad, ring and pentagram are FL_REMOVE items with nextthink -1; how goal scoring treats them and whether §4's quad and ring discussion and E6 need a sentence is queued in code_check_04.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §2.3, Table 2.5, C125 and the ledger now state it as an assumption.
- Chapter 2 (review 005 §11): teleport destinations are lookup destinations, so some of the eight dm4 targets reached from some members only may be destinations bots land on (needs the entity list). The CTF wording and the 300-entity limit were settled by reader_02.
- Waypoint libraries: Jason reports waypoint files for many more maps in QuakeBotArchive bin/frogbot; the Introduction now says only that Field shipped three maps compiled in. Queued as waypoint_libraries (before integrate).
- Naming: Chapters 3-9 still write 'Field's' for the program's structures (for example 'Field's client list'); each reader round applies the new style rule (Chapter 2 done by reader_02).
- Chapter 1 figures abstract by design, as their captions say: Figure 1.3 leaves out UpdateWeapons; Figure 1.4 leaves out death and ClientKill from 'alive, unaware'; Figure 1.2 leaves out SaveFrogbot, SetColorName, UpdateFrags and AddRandomBot.
- Reading of Jason's 'no pictures in the first and last sections': taken as the opening answer and the practical section; if he meant §1.1 too, Figure 1.1 can move to the end of §1.4 (workflow/research/reader_01_notes.md).
- Chapter 2 figures abstract by design, as their captions say: Figure 2.1 is an overview (detail in Table 2.4 and Figures 2.3-2.5, 2.7); Figure 2.8 leaves out the other links of m57, m122, m120, m58 and zone 1's internal links, and places the map entities schematically until the dm6 entity list is read.
- Chapter 3/0.13 (C128): 0.13's check_sound tests the return of a void Visible_360; under id's qcc that value is 0, so hearing would never fire in 0.13. Field used meqcc v1.2, whose code for a value-less return is unchecked.
- Chapter 2 §2.7 says the stored source does not say which compiler accepted Zk_marker; the 0.12c readme names meqcc (Compiler Credit) and id's qcc accepts an entity() function with no return (it emits OP_DONE with operand 0, L24). For a later Chapter 2 pass or the consistency pass.
- Chapter 3 §3.7: the .firepower sentence omits the Strength rune's x2 and UpdateWeapons' alternative branch (botai.qc 792, 796-802); Chapter 4 owns the description (for code_check_04).
- Chapter 3 Table 3.1's note names an internal file (workflow/research/lineage.json) in reader text, against the style guide; for reader_03 (one-phrase fix: 'The lineage labels come from the book's lineage record' or a link to Appendix C once it exists).
- Chapter 3 §3.3 (C131) cites id's NetQuake pr_exec.c for the NULL-function error; the QuakeWorld server's interpreter is unread and whether the trace from one unit above the map origin is blocked on dm4, dm6 or ztndm3 needs the BSPs or a run.

## 40. [Read the chapter in Hugo and fix its diagrams — Chapter 3 — Noticing and choosing an enemy](prompts/03_framework/reader_03.md)

Reader round for Chapter 3 from Jason's notes (workflow/research/reader_03_notes.md). The §3.1 text sketch is replaced by a generated six-node code figure (Figure 3.1, f14_enemy_paths). Six more generated figures: BestEnemy (3.2), the SetEnemy block (3.3), Visible_360/Visible_infront with NonTeleport (3.4), the sound wrapper and check_sound (3.5), a top-down perception view of the 120-degree cone, the 1000-unit hearing range and a wall (3.6, a new figure kind added to style.md and the legend together) and T_Damage's turn toward an attacker (3.7). Each generator under workflow/tools checks its boxes, edges and values against the stored source or code_inventory.json. Tables split: think-pass functions (3.1) and functions at a sound or hit (3.7) with linked Explained-in cells; fields (3.2) and globals (3.3); the 27-row ledger beside its prose as Tables 3.4, 3.5, 3.6, 3.8 and 3.9, counts unchanged. Field named only for authorship. Excerpts unchanged. Cross-references updated in Chapters 6 and 9, the Introduction's legend alt text and classification.md.

**Decisions**

- Jason's 'more pictures' note: one figure per excerpted branching function plus one abstract figure (perception view); the dm6 duel gets none because its path is Figure 3.5's and its positions are assumptions.
- Perception views added as a fourth figure kind (style.md and legend_svg.py together) rather than bending map-view roles to players and walls.
- SetMouse's aim-trace row moves to the think-pass function table (3.1) and its ledger row to Table 3.5 beside §3.4, where the switch is explained.
- Chapter 3 ships whole in update.zip; the three one-line edits to the Introduction, Chapter 6 and Chapter 9 are manual.

**Checks**

- make begin run once before edits.
- workflow/next.md names reader_03 and matches plan.json's head.
- Seven generators run; each checks its boxes, edges and values against the stored 0.12c source and code_inventory.json; legend regenerated.
- Every new SVG and the legend rendered with headless Chrome at actual size, in grayscale and at about 118 mm; overlaps and cramped labels fixed.
- Chapter 3 rendered with Pandoc and headless Chrome (not Hugo).
- check_excerpts.py: Chapter 3 10 blocks, 11 segments match, 0 fail; the only failures are the known Chapter 4 (2) and Appendix B (1).
- partition.py runs; classification counts unchanged.
- make check passes.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 as revised by reader_01 (Figures 1.1-1.5, Tables 1.1-1.8, KaTeX in Table 1.6) and the Introduction's diagram key were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally and check the figures and the split tables.
- Chapter 2 rendering is unchecked in Hugo (Figures 2.1-2.8, Tables 2.1-2.11; rendered with Pandoc and headless Chrome only); run make serve locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 as revised by reader_03 (Figures 3.1-3.7, Tables 3.1-3.9) and the legend's new perception-view panel were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor and powerup (E6) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: reader_04 replaces the §4.1 text sketch and draws the scoring flow; the teaching pass may add a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (goal_armor2 line 107 and goal_client line 221 keep a trailing source tab as a tab instead of four spaces); for the Chapter 4 code check.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath does is untraced; review 006 F9 (C131) traced BestEnemy: the first term reads 0 for every candidate and a blocked trace calls the world's null .zone_marker, a 'NULL function' program error in id's NetQuake interpreter (derivation; depends on whether the trace from the map origin is blocked; QuakeWorld interpreter unread).
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, review 005 F1 and F8, C122): §2.6, §2.7 and the practical section state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29; 21 targets, 13 with no in-zone link, 8 on dm4 reached from some members only). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; m25 is an item, goal 8); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapter 3's wording now follows C122 (§3.3, practical section); Chapter 5's code check should keep its 'shortest route' wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 4 (C125): the powerup option is bit 1 of samelevel and off by default, so at the example's settings the quad, ring and pentagram are FL_REMOVE items with nextthink -1; how goal scoring treats them and whether §4's quad and ring discussion and E6 need a sentence is queued in code_check_04.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §2.3, Table 2.5, C125 and the ledger now state it as an assumption.
- Chapter 2 (review 005 §11): teleport destinations are lookup destinations, so some of the eight dm4 targets reached from some members only may be destinations bots land on (needs the entity list). The CTF wording and the 300-entity limit were settled by reader_02.
- Waypoint libraries: Jason reports waypoint files for many more maps in QuakeBotArchive bin/frogbot; the Introduction now says only that Field shipped three maps compiled in. Queued as waypoint_libraries (before integrate).
- Naming: Chapters 4-9 still write 'Field's' for the program's structures (for example 'Field's client list'); each reader round applies the new style rule (Chapters 2 and 3 done by reader_02 and reader_03).
- Chapter 1 figures abstract by design, as their captions say: Figure 1.3 leaves out UpdateWeapons; Figure 1.4 leaves out death and ClientKill from 'alive, unaware'; Figure 1.2 leaves out SaveFrogbot, SetColorName, UpdateFrags and AddRandomBot.
- Reading of Jason's 'no pictures in the first and last sections': taken as the opening answer and the practical section; if he meant §1.1 too, Figure 1.1 can move to the end of §1.4 (workflow/research/reader_01_notes.md).
- Chapter 2 figures abstract by design, as their captions say: Figure 2.1 is an overview (detail in Table 2.4 and Figures 2.3-2.5, 2.7); Figure 2.8 leaves out the other links of m57, m122, m120, m58 and zone 1's internal links, and places the map entities schematically until the dm6 entity list is read.
- Chapter 3/0.13 (C128): 0.13's check_sound tests the return of a void Visible_360; under id's qcc that value is 0, so hearing would never fire in 0.13. Field used meqcc v1.2, whose code for a value-less return is unchecked.
- Chapter 2 §2.7 says the stored source does not say which compiler accepted Zk_marker; the 0.12c readme names meqcc (Compiler Credit) and id's qcc accepts an entity() function with no return (it emits OP_DONE with operand 0, L24). For a later Chapter 2 pass or the consistency pass.
- Chapter 3 §3.7: the .firepower sentence omits the Strength rune's x2 and UpdateWeapons' alternative branch (botai.qc 792, 796-802); Chapter 4 owns the description (for code_check_04).
- Chapter 3 §3.3 (C131) cites id's NetQuake pr_exec.c for the NULL-function error; the QuakeWorld server's interpreter is unread and whether the trace from one unit above the map origin is blocked on dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 3 figures abstract by design, as their captions say: Figure 3.1 leaves out SetMouse's switch and ResetItems; Figure 3.2 omits the always-true test_enemy != enemy_; Figure 3.3 draws the look-target branch as one box; Figure 3.4 draws NonTeleport as one test; Figure 3.6 places its players by invention and shows the cone in yaw only.

**Manual**

- content/docs/00-introduction.md
- content/docs/06-looking-and-firing.md
- content/docs/09-logic-data-and-constants.md

## 41. [Check the chapter against the code — Chapter 4 — Choosing what to go for](prompts/03_framework/code_check_04.md)

Chapter 4 checked against the stored 0.12c and 0.13 source (review 007, [workflow/research/reviews/007_code_check_chapter_04.md](research/reviews/007_code_check_chapter_04.md)). Verdict repair. All 8 excerpts match once three raw tabs are written as spaces, every caller in Table 4.1 exists, every lineage label agrees with code_inventory.json, and Table 4.5 recounts as the ledger says (2, 24, 5, 2, 15; 6 server options). The main answer stands. Traced C125: at default settings (samelevel 0, the example's E2) the quad, ring and pentagram are removed at load, cannot be taken, and resolve through AssignVirtualGoal to a linked same-number item or dropper, so they are never priced, and a removed item hides any unlinked member of its goal number (C132). Defects: §4.9 prices the quad and ring at 300 and E6 compares against powerups that are absent, and the practical section and §4.4 omit the condition (F1; the 200 powerup desire moves to the server-option note, tuned 24 to 23, server options 6 to 7); §4.12 states how today's bots behave from 0.13 alone (F2); 'every desire function reads at most two things' is false (F3); the small-weapon desires omit floors and the held-weapon rule, and shells and nails jump to 0 at rating 20 (F4); 'none at all in deathmatch 2' and the megahealth's rot (C134) (F5); .firepower's range and the deathmatch 4 branch, with Chapter 3 §3.7's sentence (F6); plus five small fixes, including UpdateGoal on a world waypoint (C133). One repair task, Correction F, carries exact replacement text; no manuscript text changed here.

**Decisions**

- Verdict repair: the running example and the opening, §4.4 and the practical section treat the quad and ring as present, but E2 (samelevel 0) removes them; queued as one repair task (Correction F) with no recheck, as the plan entry's recheck false requires.
- Classification: the quad's and ring's desire (200 + .total_damage) prices items that exist only under the powerup option, so it moves from tuned constant to the server-option note, as project.md counts optional item modes; Chapter 4 becomes 2, 23, 5, 2, 15 with 7 server options. The quad x4 and invisible/invulnerable-enemy rows stay in their classes with a note, because they are rules on player state like Chapter 3's invisibility row; the book-wide rule goes to code_check_09. Reversible.
- Answer to the task's C125 question: yes, Chapter 4's treatment of the quad and ring and assumption E6 should say powerups are absent by default; E6's comparison runs over armor, health, weapons and ammunition only.
- Added claims C132 (removed powerups never priced; hidden members), C133 (UpdateGoal on a world waypoint, derivation) and C134 (megahealth not a candidate while it rots; deathmatch 2 respawns). Set C57, C58, C62 and C63 to qualified until Correction F is applied; C125's limit now points to C132.
- next.md's heading carries no task id; status.json and plan.json both name code_check_04 as next, so the prompt is current.

**Checks**

- make begin once; status.json and the head of plan.json name code_check_04.
- check_excerpts.py on Chapter 4: 8 blocks, 8 segments match, 2 fail (raw tabs at chapter lines 110, 224, 226); a copy with tabs as four spaces gives 10 match, 0 fail.
- Every function, caller and .goal_refresh_time writer of the chapter located with grep -n over the 32 stored .qc files; lineage and callers compared with code_inventory.json for both builds.
- Every line range in Tables 4.1, 4.2, 4.4 and 4.5 placed against the source; Table 4.5 recounted against classification.md.
- Arithmetic of §4.4, §4.5 and §4.9 recomputed from the source formulas (fresh player 200/150/100/85.7/0; launcher threshold 5.86 s; opponent 90 and 190; launcher 140; rockets 70).
- C125 traced through PlaceItem, powerup_touch, AssignVirtualGoal, UpdateGoal and EvalGoal; FL_REMOVE grepped (read only in PlaceItem).
- 0.13 botgoals.qc read for every statement of §4.12.
- Every chapter anchor resolves; every Correction F anchor occurs exactly once in its file (script).
- make finish (book check, receipt, update ZIP).

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 as revised by reader_01 (Figures 1.1-1.5, Tables 1.1-1.8, KaTeX in Table 1.6) and the Introduction's diagram key were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally and check the figures and the split tables.
- Chapter 2 rendering is unchecked in Hugo (Figures 2.1-2.8, Tables 2.1-2.11; rendered with Pandoc and headless Chrome only); run make serve locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 as revised by reader_03 (Figures 3.1-3.7, Tables 3.1-3.9) and the legend's new perception-view panel were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every armor (E6; powerups are absent at E2, C132) are assumptions; a dm6 entity list would settle both.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: reader_04 replaces the §4.1 text sketch and draws the scoring flow; the teaching pass may add a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 4 excerpts: check_excerpts.py reports 2 failing segments in content/docs/04-choosing-a-goal.md (raw tabs at lines 110, 224, 226 where the tool expects four spaces); the fix is queued as review 007 Correction F9.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath does is untraced; review 006 F9 (C131) traced BestEnemy (a blocked trace calls the world's null .zone_marker) and review 007 F8 (C133) traced UpdateGoal, which calls world.desire() at the first aware think without needing any trace: a 'NULL function' program error in id's NetQuake interpreter (derivation; QuakeWorld interpreter unread).
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, review 005 F1 and F8, C122): §2.6, §2.7 and the practical section state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29; 21 targets, 13 with no in-zone link, 8 on dm4 reached from some members only). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; m25 is an item, goal 8); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapter 3's wording now follows C122 (§3.3, practical section); Chapter 5's code check should keep its 'shortest route' wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 4 (C125, C132): traced by review 007. At default settings (samelevel 0) the quad, ring and pentagram are removed at load, never priced, and resolve to a linked same-number item or dropper; a removed item that shares its goal number with an unlinked item hides it from the waypoints where the removed one is nearest. Correction F states this in §4.3, §4.4, §4.9, the opening and the practical section, and in example.md E6. Whether dm4, dm6 or ztndm3 numbers a powerup at all, or with another item, needs the BSP entity lists.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §2.3, Table 2.5, C125 and the ledger now state it as an assumption.
- Chapter 2 (review 005 §11): teleport destinations are lookup destinations, so some of the eight dm4 targets reached from some members only may be destinations bots land on (needs the entity list). The CTF wording and the 300-entity limit were settled by reader_02.
- Waypoint libraries: Jason reports waypoint files for many more maps in QuakeBotArchive bin/frogbot; the Introduction now says only that Field shipped three maps compiled in. Queued as waypoint_libraries (before integrate).
- Naming: Chapters 4-9 still write 'Field's' for the program's structures (for example 'Field's client list'); each reader round applies the new style rule (Chapters 2 and 3 done by reader_02 and reader_03).
- Chapter 1 figures abstract by design, as their captions say: Figure 1.3 leaves out UpdateWeapons; Figure 1.4 leaves out death and ClientKill from 'alive, unaware'; Figure 1.2 leaves out SaveFrogbot, SetColorName, UpdateFrags and AddRandomBot.
- Reading of Jason's 'no pictures in the first and last sections': taken as the opening answer and the practical section; if he meant §1.1 too, Figure 1.1 can move to the end of §1.4 (workflow/research/reader_01_notes.md).
- Chapter 2 figures abstract by design, as their captions say: Figure 2.1 is an overview (detail in Table 2.4 and Figures 2.3-2.5, 2.7); Figure 2.8 leaves out the other links of m57, m122, m120, m58 and zone 1's internal links, and places the map entities schematically until the dm6 entity list is read.
- Chapter 3/0.13 (C128): 0.13's check_sound tests the return of a void Visible_360; under id's qcc that value is 0, so hearing would never fire in 0.13. Field used meqcc v1.2, whose code for a value-less return is unchecked.
- Chapter 2 §2.7 says the stored source does not say which compiler accepted Zk_marker; the 0.12c readme names meqcc (Compiler Credit) and id's qcc accepts an entity() function with no return (it emits OP_DONE with operand 0, L24). For a later Chapter 2 pass or the consistency pass.
- Chapter 3 §3.7: the .firepower sentence omits the deathmatch 4 branch of UpdateWeapons (botai.qc 795-803); the replacement, pointing to Chapter 4 §4.4, is queued as review 007 Correction F6c (the rune doubling stays outside the book).
- Chapter 3 §3.3 (C131) cites id's NetQuake pr_exec.c for the NULL-function error; the QuakeWorld server's interpreter is unread and whether the trace from one unit above the map origin is blocked on dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 3 figures abstract by design, as their captions say: Figure 3.1 leaves out SetMouse's switch and ResetItems; Figure 3.2 omits the always-true test_enemy != enemy_; Figure 3.3 draws the look-target branch as one box; Figure 3.4 draws NonTeleport as one test; Figure 3.6 places its players by invention and shows the cone in yaw only.
- Chapter 9 / code_check_09 (review 007): after Correction F, Chapter 4 counts map data 2, tuned 23, derived 5, skill 2, general logic 15, server options 7 (the quad's and ring's 200 + .total_damage moves to the server-option note); Table 9.1's Chapter 4 row and the prose ('24 of the 92 tuned rows', 'the powerup and enemy desires') need reconciling with partition.py.
- Book-wide classification rule for code_check_09 (review 007 §6): rows that act only while a player holds a powerup (Chapter 3's invisibility row, Chapter 4's quad x4 and invisible or invulnerable enemy, Chapter 6's quad_factor rows) are counted in their classes although at default settings (powerup option off) no player can hold one. Decide one rule and apply it with partition.py.

## 42. [Apply review 007's corrections to Chapter 4](prompts/03_framework/follow_0041_01.md)

Applied review 007 Correction F (workflow/research/reviews/007_code_check_chapter_04.md section 9) to Chapter 4 after rereading every anchor against the stored 0.12c source, plus F6c in Chapter 3 §3.7. Powerups are now absent at default settings throughout (opening, §4.3, §4.4, §4.9, practical section, Tables 4.4-4.5); §4.4 names the exceptions to 'two things', the weapon floors, the held-weapon rule, the jump at rating 20 and the deathmatch 4 branch; §4.5 the respawn rules and the megahealth's rot; §4.8 the conditions of three refresh events; §4.12 no longer states today's bots' behaviour; the practical section lists five needs for a new item. Records: C57, C58, C62, C63 reworded and restored, C132-C134 confirmed and homed in Chapter 4, C125 and C65 limits updated, classification.md Chapter 4 counts 2, 23, 5, 2, 15 with 7 server options, example.md E6 note.

**Decisions**

- Changed four replacement texts where the reread showed them imprecise: F3 says 'at most two things', and the yellow (not red) armor tests own armor, and ammunition functions read how much the bot carries (items.qc 394, 433, 934); F1b says 'any goal number the map file gives it' (powerups have no built-in number); F1d says 'would be worth 300 each' instead of 'would add'; F11 has the touch function leave SUB_regen, which PlaceItem set, as the think (the touch functions never set it; items.qc 90, 1222).
- Added to F5a that the megahealth does not return in deathmatch 4 (items.qc 220-226) and to F7 the '(or it has neither)' case of combat.qc 149; kept F5c's 'weapons stay in 2 and 3' because weapons are removed above deathmatch 3 (items.qc 626-629).
- C63 restored to inferred (its prior status), C57, C58, C62 to supported; C132 and C134 supported, C133 inferred, homed in Chapter 4 §4.4, §4.5 and §4.3.
- Chapter 4 ships whole in the update; the one-sentence Chapter 3 edit (F6c) is given inline as a manual edit.

**Checks**

- make begin once; workflow/next.md and plan.json head are follow_0041_01.
- Every section 9 anchor reread against workflow/code/0.12c/src (items.qc 60-115, 138-288, 330-440, 536-640, 900-1060, 1203-1230, 1310-1475, 1575-1625; botai.qc 172-178, 303-360, 660-804, 1820-1911, 2194-2210; marker.qc 245-289; combat.qc 140-153; client.qc 112-130, 410-420; botimp.qc 60-80, 135-145).
- check_excerpts.py: Chapter 4 8 blocks, 10 segments match, 0 fail; Chapter 3 10 blocks, 11 match, 0 fail (unchanged).
- partition.py: Chapter 4 2, 23, 5, 2, 15 with 7 server options; Table 4.4 has 23 rows.
- make refresh (claims.md view) and make check pass.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 as revised by reader_01 (Figures 1.1-1.5, Tables 1.1-1.8, KaTeX in Table 1.6) and the Introduction's diagram key were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally and check the figures and the split tables.
- Chapter 2 rendering is unchecked in Hugo (Figures 2.1-2.8, Tables 2.1-2.11; rendered with Pandoc and headless Chrome only); run make serve locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 as revised by reader_03 (Figures 3.1-3.7, Tables 3.1-3.9) and the legend's new perception-view panel were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 rendering is unchecked in Hugo (Tables 4.1-4.5, the KaTeX display in §4.5, the text sketch); run make test-site and make site locally.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 4: reader_04 replaces the §4.1 text sketch and draws the scoring flow; the teaching pass may add a small worked table of (L - t)/(t + 5).
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath does is untraced; review 006 F9 (C131) traced BestEnemy (a blocked trace calls the world's null .zone_marker) and review 007 F8 (C133) traced UpdateGoal, which calls world.desire() at the first aware think without needing any trace: a 'NULL function' program error in id's NetQuake interpreter (derivation; QuakeWorld interpreter unread). Chapter 4 §4.3 now states the UpdateGoal case (C133, follow_0041_01).
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, review 005 F1 and F8, C122): §2.6, §2.7 and the practical section state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29; 21 targets, 13 with no in-zone link, 8 on dm4 reached from some members only). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; m25 is an item, goal 8); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapter 3's wording now follows C122 (§3.3, practical section); Chapter 5's code check should keep its 'shortest route' wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §2.3, Table 2.5, C125 and the ledger now state it as an assumption.
- Chapter 2 (review 005 §11): teleport destinations are lookup destinations, so some of the eight dm4 targets reached from some members only may be destinations bots land on (needs the entity list). The CTF wording and the 300-entity limit were settled by reader_02.
- Waypoint libraries: Jason reports waypoint files for many more maps in QuakeBotArchive bin/frogbot; the Introduction now says only that Field shipped three maps compiled in. Queued as waypoint_libraries (before integrate).
- Naming: Chapters 4-9 still write 'Field's' for the program's structures (for example 'Field's client list'); each reader round applies the new style rule (Chapters 2 and 3 done by reader_02 and reader_03).
- Chapter 1 figures abstract by design, as their captions say: Figure 1.3 leaves out UpdateWeapons; Figure 1.4 leaves out death and ClientKill from 'alive, unaware'; Figure 1.2 leaves out SaveFrogbot, SetColorName, UpdateFrags and AddRandomBot.
- Reading of Jason's 'no pictures in the first and last sections': taken as the opening answer and the practical section; if he meant §1.1 too, Figure 1.1 can move to the end of §1.4 (workflow/research/reader_01_notes.md).
- Chapter 2 figures abstract by design, as their captions say: Figure 2.1 is an overview (detail in Table 2.4 and Figures 2.3-2.5, 2.7); Figure 2.8 leaves out the other links of m57, m122, m120, m58 and zone 1's internal links, and places the map entities schematically until the dm6 entity list is read.
- Chapter 3/0.13 (C128): 0.13's check_sound tests the return of a void Visible_360; under id's qcc that value is 0, so hearing would never fire in 0.13. Field used meqcc v1.2, whose code for a value-less return is unchecked.
- Chapter 2 §2.7 says the stored source does not say which compiler accepted Zk_marker; the 0.12c readme names meqcc (Compiler Credit) and id's qcc accepts an entity() function with no return (it emits OP_DONE with operand 0, L24). For a later Chapter 2 pass or the consistency pass.
- Chapter 3 §3.3 (C131) cites id's NetQuake pr_exec.c for the NULL-function error; the QuakeWorld server's interpreter is unread and whether the trace from one unit above the map origin is blocked on dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 3 figures abstract by design, as their captions say: Figure 3.1 leaves out SetMouse's switch and ResetItems; Figure 3.2 omits the always-true test_enemy != enemy_; Figure 3.3 draws the look-target branch as one box; Figure 3.4 draws NonTeleport as one test; Figure 3.6 places its players by invention and shows the cone in yaw only.
- Book-wide classification rule for code_check_09 (review 007 §6): rows that act only while a player holds a powerup (Chapter 3's invisibility row, Chapter 4's quad x4 and invisible or invulnerable enemy, Chapter 6's quad_factor rows) are counted in their classes although at default settings (powerup option off) no player can hold one. Decide one rule and apply it with partition.py.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every item present at E2's settings (E6; armor, health, weapons and ammunition, the powerups being removed, C132) are assumptions; a dm6 entity list would settle both.
- Chapter 4 (C132): whether dm4, dm6 or ztndm3 numbers a powerup at all, and whether a removed powerup shares its goal number with an unlinked item that it hides at default settings, needs the BSP entity lists. The chapter now states the rule (opening, §4.3, §4.4, §4.9, practical section).
- Chapter 9 / code_check_09: after follow_0041_01, partition.py (21 Dec 2026) gives Chapter 4 map data 2, tuned 23, derived 5, skill 2, general logic 15 (1 over map data), 47 counted, 53% hand-chosen, 7 server options; book totals 278 counted, 32 map data, 92 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 18 server options; Table 9.2 unchanged. Table 9.1's Chapter 4 row, its totals and the prose ('24 of the 92 tuned rows', 'the powerup and enemy desires', the 279 and 17 of the earlier open item) need reconciling.
- Chapter 4 §4.8/C62: combat.qc 149 also refreshes a bot whose goal and enemy are both world (the test is goalentity == enemy); §4.8 says '(or it has neither)'. Harmless, noted for the reader round.

**Manual**

- content/docs/03-noticing-an-enemy.md

## 43. [Read the chapter in Hugo and fix its diagrams — Chapter 4 — Choosing what to go for](prompts/03_framework/reader_04.md)

Reader round for Chapter 4 from Jason's notes (workflow/research/reader_04_notes.md). The §4.1 text sketch is replaced by a generated eight-node code figure (Figure 4.1, f21_goal_flow). Eight more generated figures: UpdateGoal's candidates and passes (4.2), goal_armor2 (4.3), the UpdateWeapons desire lines as a data flow (4.4), goal_client (4.5), EvalGoal's scoring (4.6) and its tests (4.8), EvalGoal2 in both orders (4.9), and an exact plot of the score factor (L - t)/(t + 5) at skills 0, 50 and 100 (4.7), which adds a fifth figure kind, plots, to style.md and the legend. Each generator under workflow/tools checks its boxes, edges and values against the stored 0.12c source or code_inventory.json. Tables split beside their prose: functions by stage (4.1, 4.4, 4.15) with linked Explained-in cells, fields and globals (4.2, 4.3), desire functions (4.6, 4.8), and the tuned-constant and ledger tables replaced by nine ledger tables (4.5, 4.7, 4.9-4.14, 4.16) with counts unchanged (2, 23, 5, 2, 15; 7 server options). New Table 4.17 gives the duel's prices before and after the launcher. Field named only for authorship. Excerpts unchanged. Records: C63 extended, C134 limit, new C135 (a present item's wait never raises t), classification.md and chapter_map.md headers, Chapter 6 and 9 cross-references, the Introduction's legend alt text.

**Decisions**

- Jason's three notes adopted; dispositions in workflow/research/reader_04_notes.md.
- Plots added as a fifth figure kind (style.md Visual roles and the legend together), for exact formulas or measurements only; curves are told apart by dash pattern in ink, so grayscale needs no color.
- The dm6 duel gets a price table (Table 4.17), not a figure, because dm6 item positions are unknown and a drawing would imply them.
- The separate tuned-constant table (old Table 4.4) is replaced by the split ledger tables, each tuned row keeping value, unit and rationale; §4.10 keeps the totals, as Chapter 3 §3.9 does.
- Open item §4.8/C62 closed without change: the text already states the goalentity == enemy case.

**Checks**

- make begin (reader_04; next.md names reader_04)
- Nine generators run; each traces its boxes and edges against workflow/code/0.12c/src and code_inventory.json before writing (one trace caught and corrected a wrong line number during drafting)
- Every new figure and the legend rendered with headless Chrome at actual size (720 units wide) in color and in grayscale and inspected; overlaps, cramped diamond text, edge margins and plot labels fixed
- Chapter page rendered with Pandoc and headless Chrome (no Hugo layouts in the ZIP)
- check_excerpts.py on Chapter 4: 8 blocks, 10 segments match, 0 fail; on all chapters only the known Appendix B failure
- Excerpt blocks compared byte for byte with the previous chapter text
- Ledger rows in the new chapter tables recounted by script: 2, 23, 5, 2, 15 (14 + 1 over map data), 7 server options, matching classification.md; partition.py runs
- All internal links and figure paths in content/docs resolve
- make check

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 as revised by reader_01 (Figures 1.1-1.5, Tables 1.1-1.8, KaTeX in Table 1.6) and the Introduction's diagram key were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally and check the figures and the split tables.
- Chapter 2 rendering is unchecked in Hugo (Figures 2.1-2.8, Tables 2.1-2.11; rendered with Pandoc and headless Chrome only); run make serve locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 as revised by reader_03 (Figures 3.1-3.7, Tables 3.1-3.9) and the legend's new perception-view panel were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 as revised by reader_04 (Figures 4.1-4.9, Tables 4.1-4.17, the KaTeX display in §4.5) and the legend's new plots panel were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath does is untraced; review 006 F9 (C131) traced BestEnemy (a blocked trace calls the world's null .zone_marker) and review 007 F8 (C133) traced UpdateGoal, which calls world.desire() at the first aware think without needing any trace: a 'NULL function' program error in id's NetQuake interpreter (derivation; QuakeWorld interpreter unread). Chapter 4 §4.3 now states the UpdateGoal case (C133, follow_0041_01).
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, review 005 F1 and F8, C122): §2.6, §2.7 and the practical section state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29; 21 targets, 13 with no in-zone link, 8 on dm4 reached from some members only). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; m25 is an item, goal 8); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapter 3's wording now follows C122 (§3.3, practical section); Chapter 5's code check should keep its 'shortest route' wording consistent with C122.
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §2.3, Table 2.5, C125 and the ledger now state it as an assumption.
- Chapter 2 (review 005 §11): teleport destinations are lookup destinations, so some of the eight dm4 targets reached from some members only may be destinations bots land on (needs the entity list). The CTF wording and the 300-entity limit were settled by reader_02.
- Waypoint libraries: Jason reports waypoint files for many more maps in QuakeBotArchive bin/frogbot; the Introduction now says only that Field shipped three maps compiled in. Queued as waypoint_libraries (before integrate).
- Naming: Chapters 5-9 still write 'Field's' for the program's structures (for example 'Field's client list'); each reader round applies the new style rule (Chapters 2, 3 and 4 done by reader_02, reader_03 and reader_04).
- Chapter 1 figures abstract by design, as their captions say: Figure 1.3 leaves out UpdateWeapons; Figure 1.4 leaves out death and ClientKill from 'alive, unaware'; Figure 1.2 leaves out SaveFrogbot, SetColorName, UpdateFrags and AddRandomBot.
- Reading of Jason's 'no pictures in the first and last sections': taken as the opening answer and the practical section; if he meant §1.1 too, Figure 1.1 can move to the end of §1.4 (workflow/research/reader_01_notes.md).
- Chapter 2 figures abstract by design, as their captions say: Figure 2.1 is an overview (detail in Table 2.4 and Figures 2.3-2.5, 2.7); Figure 2.8 leaves out the other links of m57, m122, m120, m58 and zone 1's internal links, and places the map entities schematically until the dm6 entity list is read.
- Chapter 3/0.13 (C128): 0.13's check_sound tests the return of a void Visible_360; under id's qcc that value is 0, so hearing would never fire in 0.13. Field used meqcc v1.2, whose code for a value-less return is unchecked.
- Chapter 2 §2.7 says the stored source does not say which compiler accepted Zk_marker; the 0.12c readme names meqcc (Compiler Credit) and id's qcc accepts an entity() function with no return (it emits OP_DONE with operand 0, L24). For a later Chapter 2 pass or the consistency pass.
- Chapter 3 §3.3 (C131) cites id's NetQuake pr_exec.c for the NULL-function error; the QuakeWorld server's interpreter is unread and whether the trace from one unit above the map origin is blocked on dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 3 figures abstract by design, as their captions say: Figure 3.1 leaves out SetMouse's switch and ResetItems; Figure 3.2 omits the always-true test_enemy != enemy_; Figure 3.3 draws the look-target branch as one box; Figure 3.4 draws NonTeleport as one test; Figure 3.6 places its players by invention and shows the cone in yaw only.
- Book-wide classification rule for code_check_09 (review 007 §6): rows that act only while a player holds a powerup (Chapter 3's invisibility row, Chapter 4's quad x4 and invisible or invulnerable enemy, Chapter 6's quad_factor rows) are counted in their classes although at default settings (powerup option off) no player can hold one. Decide one rule and apply it with partition.py.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every item present at E2's settings (E6; armor, health, weapons and ammunition, the powerups being removed, C132) are assumptions; a dm6 entity list would settle both.
- Chapter 4 (C132): whether dm4, dm6 or ztndm3 numbers a powerup at all, and whether a removed powerup shares its goal number with an unlinked item that it hides at default settings, needs the BSP entity lists. The chapter now states the rule (opening, §4.3, §4.4, §4.9, practical section).
- Chapter 9 / code_check_09: after follow_0041_01, partition.py (21 Dec 2026) gives Chapter 4 map data 2, tuned 23, derived 5, skill 2, general logic 15 (1 over map data), 47 counted, 53% hand-chosen, 7 server options; book totals 278 counted, 32 map data, 92 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 18 server options; Table 9.2 unchanged. Table 9.1's Chapter 4 row, its totals and the prose ('24 of the 92 tuned rows', 'the powerup and enemy desires', the 279 and 17 of the earlier open item) need reconciling.
- Chapter 4 figures abstract by design, as their captions say: Figure 4.1 leaves out the candidates and the tests (Figures 4.2 and 4.8); Figure 4.2 draws the enemy's inline chaining test inside the chaining box; Figure 4.4 shows only botai.qc 716-737; Figure 4.8 draws the teammate block (four tests) and the dm6 door block (five) as one test each.

## 44. [Check the chapter against the code — Chapter 5 — Following a route through the waypoints](prompts/03_framework/code_check_05.md)

Chapter 5 checked against the stored 0.12c and 0.13 source (review 008, [workflow/research/reviews/008_code_check_chapter_05.md](research/reviews/008_code_check_chapter_05.md)). Verdict repair. All 16 excerpts match (18 segments), every line range in Tables 5.1, 5.4 and 5.5 is right, every lineage label agrees with code_inventory.json, waypoints.py reproduces Table 5.3, and Table 5.5 recounts as the ledger says (8, 15, 4, 2, 15; no server option). The main answer stands. Defects: §5.4 reads the goal-item and backpack returns as cases of staying, but they are the normal arrival at the linked marker (F1); a dangerous link scores down to -3.5, not -2.5, and can beat a safe candidate with no route term (F2); the LOOKAHEAD paragraph moves the predicted-rocket test with the alert test, and its inferred purpose (a ledge top or landing) fits 2 of the 28 links while 26 lead to the approach of a single-link map entity, Chapter 2's teleporter pattern, so the bit carries a teleporter's danger marks one link early (F3, C136); marker_touch also serves shootable or named doors (the dm6 door) and teleport destinations, check_marker is also called by lifts and trains, and the touch functions of triggers and traps do not call it (F4); the dodge can turn the bot up to nearly 90 degrees, not 45 (F5); four loose statements about 0.13 (F6); 'real' and 'recent explosion' misname the danger window (F7); twelve small fixes (F8); and two omitted special cases, a step in which no candidate scores (stale global new_path_state, C137) and a DM6_DOOR link taken for a goal outside zone 1 (F9). The open SetPath question for a bot on the world waypoint is traced (C138): UpdateGoal fails first, and SetPath would add no new error. One repair task, Correction G, carries exact replacement text; no manuscript text changed here.

**Decisions**

- Verdict repair: one repair task (Correction G, review 008 §9) and no recheck, as the plan entry's recheck false requires.
- C67, C70, C73 and C75 set to qualified until Correction G is applied; C136 (inferred), C137 and C138 (derivations) added.
- No classification row changes: the LOOKAHEAD row's rationale is reworded by the repair; Chapter 5 stays 8, 15, 4, 2, 15 with 0 server options, so Chapter 9's counts are unaffected by this review.
- The LOOKAHEAD purpose is restated as an inference from the map files' link pattern; the teleporter identity stays unconfirmed until the BSP entity lists are read.

**Checks**

- make begin once; status.json, plan.json and next.md all name code_check_05.
- check_excerpts.py on Chapter 5: 16 blocks, 18 segments match, 0 fail; the same on a copy with every Correction G replacement applied (all 29 anchors found exactly once).
- grep -n over the 32 0.12c .qc files for every function, caller and writer on the chapter's path; compared with code_inventory.json lineage and callers.
- Every line range in Tables 5.1, 5.2, 5.4 and 5.5 placed against the source.
- waypoints.py: Table 5.3 and the §5.7 counts reproduced; throwaway scripts listed the 28 LOOKAHEAD links with their targets' .P0, the DM6_DOOR and HIGH_ENOUGH links, and the markers without links.
- Score ranges, arrow geometry and the §5.11 arithmetic recomputed by hand.
- partition.py: Chapter 5 8, 15, 4, 2, 15 (1 over map data), 0 server options.
- 0.13 botpath.qc, bothazd.qc, botthink.qc, botimp.qc, route_calc.qc (comments stripped), route_lookup.qc and route_fields.qc read for §5.14.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3. Review 008 adds lifts and trains (plat_center_touch, train_touch) to check_marker's callers; whether the maps have them is equally unknown.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 as revised by reader_01 (Figures 1.1-1.5, Tables 1.1-1.8, KaTeX in Table 1.6) and the Introduction's diagram key were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally and check the figures and the split tables.
- Chapter 2 rendering is unchecked in Hugo (Figures 2.1-2.8, Tables 2.1-2.11; rendered with Pandoc and headless Chrome only); run make serve locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 as revised by reader_03 (Figures 3.1-3.7, Tables 3.1-3.9) and the legend's new perception-view panel were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 as revised by reader_04 (Figures 4.1-4.9, Tables 4.1-4.17, the KaTeX display in §4.5) and the legend's new plots panel were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); the REVERSIBLE/path_normal gate appears always open.
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath does is untraced; review 006 F9 (C131) traced BestEnemy (a blocked trace calls the world's null .zone_marker) and review 007 F8 (C133) traced UpdateGoal, which calls world.desire() at the first aware think without needing any trace: a 'NULL function' program error in id's NetQuake interpreter (derivation; QuakeWorld interpreter unread). Chapter 4 §4.3 now states the UpdateGoal case (C133, follow_0041_01). Review 008 (C138) traced SetPath: UpdateGoal runs first and fails; if an interpreter continued, SetPath would score no candidate (world has no links, the stay candidate is skipped) and add no new error.
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, review 005 F1 and F8, C122): §2.6, §2.7 and the practical section state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29; 21 targets, 13 with no in-zone link, 8 on dm4 reached from some members only). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; m25 is an item, goal 8); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapter 3's wording now follows C122 (§3.3, practical section); Review 008 queues C122's qualification for Chapter 5 (Correction G8c, G8k).
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §2.3, Table 2.5, C125 and the ledger now state it as an assumption.
- Chapter 2 (review 005 §11): teleport destinations are lookup destinations, so some of the eight dm4 targets reached from some members only may be destinations bots land on (needs the entity list). The CTF wording and the 300-entity limit were settled by reader_02.
- Waypoint libraries: Jason reports waypoint files for many more maps in QuakeBotArchive bin/frogbot; the Introduction now says only that Field shipped three maps compiled in. Queued as waypoint_libraries (before integrate).
- Naming: Chapters 5-9 still write 'Field's' for the program's structures (for example 'Field's client list'); each reader round applies the new style rule (Chapters 2, 3 and 4 done by reader_02, reader_03 and reader_04).
- Chapter 1 figures abstract by design, as their captions say: Figure 1.3 leaves out UpdateWeapons; Figure 1.4 leaves out death and ClientKill from 'alive, unaware'; Figure 1.2 leaves out SaveFrogbot, SetColorName, UpdateFrags and AddRandomBot.
- Reading of Jason's 'no pictures in the first and last sections': taken as the opening answer and the practical section; if he meant §1.1 too, Figure 1.1 can move to the end of §1.4 (workflow/research/reader_01_notes.md).
- Chapter 2 figures abstract by design, as their captions say: Figure 2.1 is an overview (detail in Table 2.4 and Figures 2.3-2.5, 2.7); Figure 2.8 leaves out the other links of m57, m122, m120, m58 and zone 1's internal links, and places the map entities schematically until the dm6 entity list is read.
- Chapter 3/0.13 (C128): 0.13's check_sound tests the return of a void Visible_360; under id's qcc that value is 0, so hearing would never fire in 0.13. Field used meqcc v1.2, whose code for a value-less return is unchecked.
- Chapter 2 §2.7 says the stored source does not say which compiler accepted Zk_marker; the 0.12c readme names meqcc (Compiler Credit) and id's qcc accepts an entity() function with no return (it emits OP_DONE with operand 0, L24). For a later Chapter 2 pass or the consistency pass.
- Chapter 3 §3.3 (C131) cites id's NetQuake pr_exec.c for the NULL-function error; the QuakeWorld server's interpreter is unread and whether the trace from one unit above the map origin is blocked on dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 3 figures abstract by design, as their captions say: Figure 3.1 leaves out SetMouse's switch and ResetItems; Figure 3.2 omits the always-true test_enemy != enemy_; Figure 3.3 draws the look-target branch as one box; Figure 3.4 draws NonTeleport as one test; Figure 3.6 places its players by invention and shows the cone in yaw only.
- Book-wide classification rule for code_check_09 (review 007 §6): rows that act only while a player holds a powerup (Chapter 3's invisibility row, Chapter 4's quad x4 and invisible or invulnerable enemy, Chapter 6's quad_factor rows) are counted in their classes although at default settings (powerup option off) no player can hold one. Decide one rule and apply it with partition.py.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every item present at E2's settings (E6; armor, health, weapons and ammunition, the powerups being removed, C132) are assumptions; a dm6 entity list would settle both.
- Chapter 4 (C132): whether dm4, dm6 or ztndm3 numbers a powerup at all, and whether a removed powerup shares its goal number with an unlinked item that it hides at default settings, needs the BSP entity lists. The chapter now states the rule (opening, §4.3, §4.4, §4.9, practical section).
- Chapter 9 / code_check_09: after follow_0041_01, partition.py (21 Dec 2026) gives Chapter 4 map data 2, tuned 23, derived 5, skill 2, general logic 15 (1 over map data), 47 counted, 53% hand-chosen, 7 server options; book totals 278 counted, 32 map data, 92 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 18 server options; Table 9.2 unchanged. Table 9.1's Chapter 4 row, its totals and the prose ('24 of the 92 tuned rows', 'the powerup and enemy desires', the 279 and 17 of the earlier open item) need reconciling.
- Chapter 4 figures abstract by design, as their captions say: Figure 4.1 leaves out the candidates and the tests (Figures 4.2 and 4.8); Figure 4.2 draws the enemy's inline chaining test inside the chaining box; Figure 4.4 shows only botai.qc 716-737; Figure 4.8 draws the teammate block (four tests) and the dm6 door block (five) as one test each.
- Chapter 5 (C136): the teleporter reading of the LOOKAHEAD targets' first links (dm4 m1, m3, m9; dm6 m2, m4, m22, m42; ztndm3 m4, m5) needs the BSP entity lists, like m1-m51.
- Chapter 5 (C137): whether a bot can touch the linkless entity (dm4 m50, dm6 m50, ztndm3 m2) while it has no goal, leaving a stale global new_path_state, needs the entity lists or a run.
- Chapter 5 (C138): the world-waypoint trace is a derivation; the QuakeWorld server's interpreter is unread, as for C131 and C133.

## 45. [Apply review 008's corrections to Chapter 5](prompts/03_framework/follow_0044_01.md)

Applied review 008's Correction G ([review 008 §9](research/reviews/008_code_check_chapter_05.md#9-correction-g-the-one-repair-task)) to Chapter 5: all 29 replacements, each after a reread of its anchor against the stored 0.12c and 0.13 source. Two replacement texts were adjusted on reread: G8e/G8f now says the trace passes 24 units below the door's marker point (the review's 'that point' could be read as the point 40 units below), and G9b adds that if the door has already started to close SetMouse keeps DM6_DOOR and aims at the door to shoot it (doors.qc door_go_down sets .takedamage again; botai.qc 2032-2038). G9b's two sentences were placed at the end of the look-target paragraph so that 'On dm6 that matters more' still follows the sentence it refers to. C67, C70, C73 and C75 were reworded to the applied text and set back to supported; C136-C138 confirmed and homed (§5.5, §5.7, §5.7); C70's home now includes §5.5; the classification.md LOOKAHEAD row cites C136. No code block or count changed.

**Decisions**

- Delivered the chapter in the update ZIP rather than inline: 29 interdependent replacements in one file exceed the comfortable inline size (operator.md, Staging and editing).
- Kept review 008's line range for GrenadeTouch (weapons.qc 612-619) in the chapter; the explode branch is 613-618 inside a function at 611-626, and the claims record cites 611-618.
- G9a kept as written: on the stored maps staying is also refused at the dm6 door marker m41 while the door is open, but m41 has five links no test refuses, so 'needs a bot with no goal' holds; recorded in C137's limit.
- Queued no recheck (plan entry recheck false); the remaining questions are open issues below.

**Checks**

- make begin once; workflow/next.md, status.json and the head of plan.json all name follow_0044_01.
- All 29 section 9 anchors found exactly once in the chapter before editing (script).
- Reread against 0.12c: botai.qc FrameAI 1821-1827, 1924-1940, 1985-1997, 2028-2046, 2193-2208; frogbot_marker_touch 901-1098; EvalPath 814-891; ExplodeAlert and the grenade and rocket alerts 1600-1654; UpdateGoal/EvalGoal 205-220, 309-341, 536; marker.qc check_marker, marker_touch, LocateMarker; every caller of LocateMarker, marker_touch and check_marker and every writer of .touch_marker and .path_state by grep over the 32 .qc files; doors.qc 59-80, 174-180, 440-448; plats.qc plat_center_touch, train_touch; triggers.qc teleport_touch, info_teleport_destination; items.qc armor_touch, BackpackTouch, RuneTouch, LocateDynamicItem, InitDynamicItem; weapons.qc GrenadeTouch; botutil.qc BestArrowForDirection; client.qc PutClientInServer 638, 654; botimp.qc SetAttribs 65.
- Reread against 0.13: route_calc.qc path_normal = FALSE at 941 (block comment), 1289, 1389, 1605, 1898; botpath.qc beQuiet 55-63, runaway .RA0-.RA7 205-284; bothazd.qc NO_DODGE 427, 436; botthink.qc dodge 168-203.
- Recounted by throwaway script from the stored map files: 28 LOOKAHEAD links (9, 15, 4), 26 whose target's .P0 is a single-link map entity (dm4 m1, m3, m9; dm6 m2, m4, m22, m42; ztndm3 m4, m5), 25 of those .P0 links with DIFFICULT; dm4 m50, dm6 m50 and ztndm3 m2 have no links; m23 is G11 in zone 9 like m121.
- Score arithmetic of G2 and G8g recomputed by hand (-3.5 to -0.5, overlap -1 to -0.5, 5.5 s; third think on average, about 0.4 s after the first).
- check_excerpts.py on Chapter 5: 16 blocks, 18 segments match, 0 fail.
- partition.py: Chapter 5 map data 8, tuned 15, derived 4, skill 2, general logic 15 (1 over map data), 44 counted, 0 server options.
- make refresh (regenerates claims.md from claims.json), then make check passes.

**Open**

- Site base https://jasonbrownlee.me/HowTheFrogbotWorks/ is unverified; the repository's live status rests on the rename chat's check of 18 Dec 2026.
- Licensing for a later task: A11 is decided (public licence stated up front). Still to do: choose the repository's licence and write the copyright page; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified (only id's 1999 GPL release is available); an earlier QuakeWorld QuakeC could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. progs106.zip has no recorded origin (its files in Physics 0.00 match by digest).
- Lineage: id's share in the 15 replaced frame-path functions is an upper estimate; chapters settle each by hand reading.
- Path labels in code_inventory.md are computed from call edges and over-include; the E label does not check which entity classes exist on dm4, dm6 and ztndm3 (BSPs not supplied). Chapters confirm stages; the example task can supply the map's entity list if needed.
- The stored 0.13 tree will not compile as stored, because progs.src lists the omitted Creepcam files.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.
- C06 remainder: the February 1998 Metropolis interview (November 1997 start, dynamic waypoints abandoned) was not reachable; if Jason holds a copy, attach it to an ad hoc chat to verify and possibly add it to Appendix A.
- Not located: release 0.11 (announced 14 Jul 1998), the unsuffixed 0.12, and frogbot_demo.zip (9 Jan 1999). Releases 0.00-0.11b ship without source; their readmes are now read (L11).
- Announcement dates for 0.12 and 0.13 (Inside3D, Metropolis, Blue's News) are unverified; the appendix relies on readme dates instead.
- The appendix's Hugo rendering (wide Table A.1) is unchecked; run make test-site and make site locally.
- Usage limits: KTX logic not diffed line by line against FBCA 1.01kt; older nQuake releases with a 'Frogbot config' (implied by FTE's guard) and other engines such as mvdsv not checked; FBCA versions before 0.83 (0.12c-based) not inspected.
- The new Table A.2 and §A.4 rendering are unchecked in Hugo; run make test-site and make site locally.
- Map: F labels over-include; Chapter 5 confirmed only the dm6 door chain on a supported map (C76); Chapter 6 found no trap or button function on the look-aim-fire path, so which traps a bot reaches still needs the BSP entity lists for dm4, dm6 and ztndm3. Chapter 5 §5.3 and §5.10 now name lifts and trains (plat_center_touch, train_touch) among check_marker's callers; whether the maps have them is equally unknown.
- Example: dm6 entity markers m1-m51 (spawn points, launcher, zone 1 items, door) are unidentified; an entity list extracted from Jason's own dm6.bsp would make E4-E8 concrete.
- Example: the geometry between m121 and m57 (96-unit rise) and the line of sight to m58 are assumptions (E7, E8).
- The new introduction paragraph is not rendered in Hugo; run make test-site and make site locally.
- Appendix B rendering (Tables B.1-B.3) unchecked in Hugo; run make test-site and make site locally.
- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50, ztndm3 m2) needs the BSP entity lists, like m1-m51.
- Chapter 1 as revised by reader_01 (Figures 1.1-1.5, Tables 1.1-1.8, KaTeX in Table 1.6) and the Introduction's diagram key were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally and check the figures and the split tables.
- Chapter 2 rendering is unchecked in Hugo (Figures 2.1-2.8, Tables 2.1-2.11; rendered with Pandoc and headless Chrome only); run make serve locally.
- Chapter 2: positions and identities of m1-m51 need the BSP entity lists; entity order affects Calc_G_time_1 relative to other loaders (inferred).
- Chapter 2: engine widening read from the NetQuake world.c only; the QuakeWorld server copy is unread.
- Chapter 2: 0.13 Calc_G_time_3_path to _14 and route_lookup.qc beyond the S lookups are unread.
- Chapter 3 as revised by reader_03 (Figures 3.1-3.7, Tables 3.1-3.9) and the legend's new perception-view panel were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally.
- Chapter 3: the sound wrapper overwrites the global enemy_; no caller was checked for a sound played while another think still uses enemy_.
- Chapter 3: 0.13's sight_from_marker and SightMarker (used by BestEnemy_apply) are unread.
- Chapter 3: the engine's nomonsters trace contract is taken from the engine source read for Chapter 2, not rechecked for the QuakeWorld server.
- Chapter 4 as revised by reader_04 (Figures 4.1-4.9, Tables 4.1-4.17, the KaTeX display in §4.5) and the legend's new plots panel were rendered with Pandoc and headless Chrome, not Hugo (the review ZIP carries no layouts); run make serve locally.
- Chapter 4: C61 (the enemy self-pair blocks chaining) is a derivation from the zone lookup's self time of 0; not run.
- Chapter 5 rendering is unchecked in Hugo (Tables 5.1-5.5, the route-time case table in §5.5, the text sketch in §5.1); run make test-site and make site locally.
- Chapter 5: the path-step state diagram is a text sketch (§5.1); reader_05 draws it.
- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list.
- Chapter 5: the size of the direction-and-noise spread (C66) and of the LOOKAHEAD discount (C67) in play is unmeasured; a small model of EvalPath on dm6's placed-waypoint subgraph could size them.
- Chapter 5/0.13: callers of route_lookup.qc's next-marker tables were found by grep only (C75); path_normal is set TRUE at every run-time assignment and FALSE only in load-time route_calc.qc code, so the REVERSIBLE gate is open during play (§5.14).
- Chapter 6 rendering is unchecked in Hugo (Tables 6.1-6.6, the KaTeX display in §6.7, the text sketch in §6.1); run make test-site and make site locally.
- Chapter 6: the look-aim-fire pipeline is a text sketch (§6.1); reader_06 draws it.
- Chapter 6: how long an emulated turn takes to settle at each skill is unmeasured; a throwaway model of the yaw block was sensitive to frame time and not monotone in mouse_accel. A small recorded model (like route_model.py) could measure it.
- Chapter 6: C85's offset rests on the engine's one-unit widening (C39, NetQuake source); the pitch limits' link to the engine's pitch range and the one-byte-angle reading of 360/256 rounding are inferred, not checked against engine source.
- Chapter 6: whether a bot on dm4, dm6 or ztndm3 can be in water with an enemy within 600 units (DesiredWeapon picks the lightning gun without a water test) and what a stale desired_weapon does beyond W_ChangeWeapon's refusal are untraced (C88).
- Chapter 6/NetQuake: the qwaim view shift in FrameAI 1768-1774 and FixedAngle are named once, not traced.
- Chapter 5: the NetQuake back-arrow rule is now checked against engine source (C72) and the engine's STEPSIZE 18 confirmed (L23); that HIGH_ENOUGH's 18 is meant as the step height remains inference.
- Chapter 7 rendering is unchecked in Hugo (Tables 7.1-7.5, inline KaTeX in §7.4-§7.6, the text sketch in §7.1); run make test-site and make site locally.
- Chapter 7: the frame-of-movement diagram is a text sketch (§7.1); reader_07 draws it (at most eight nodes) and may add the velocity sketch of C99.
- Chapter 7: whether dm4, dm6 or ztndm3 has a func_train (FL_ONTRAIN), water a bot enters, or lips an airborne bot steps onto (C95) needs the BSP entity lists or a run.
- Chapter 7: the engine source read is id's 1999 GPL release; whether the 1998 NetQuake and QuakeWorld servers Field used match it (edge friction, water rules) is not established (C94).
- Chapter 7: 0.13 double_botphysics was located, not traced (C100); Frogbot Physics 0.00's botphys.qc was not compared with 0.12c's (frogphys00.zip not stored).
- Chapter 7: the frame-time dependence of DIFFICULT air turning (C96) and the step-retry difference (C95) are derivations from the code, not measured; a small recorded model could size them.
- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, the text sketch in §8.1); run make test-site and make site locally.
- Chapter 8: the AvoidHazards decision diagram is a text sketch (§8.1); reader_08 draws it (at most eight nodes).
- Chapter 8: C106 (the bot refuses landings within 84 units of itself, so it turns back from gaps of roughly 32-80 units) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8: the trace counts (C110) and the reverse-key stopping distance (C109) are derived from the code, not measured.
- Chapter 8: whether the dm6 jump m121 -> m57 meets the ledge face and uses the airborne step retry depends on E7 (C111).
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were located, not traced (C112).
- Chapter 9 rendering is unchecked in Hugo (Tables 9.1 and 9.2, wide; numbered list in §9.7); run make test-site and make site locally.
- Chapter 9 sums the ledger and lineage records as they stand; code checks 1-8 may change rows, so code_check_09 reruns workflow/tools/partition.py and reconciles the counts in the prose.
- Chapter 9: the counts measure how often a kind of input decides something, not its contribution to play; sizing that would need runs that vary one class at a time (not planned).
- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (17 option rows recorded only).
- Chapter 1/C32: EntityAt(first_frogbot, k) assumes the pool is contiguous. Narrowed by review 002 §7: slots freed during map loading (Field's light removes every light; info_player_start removes itself) are reused by the next map entity (ED_Alloc reuses slots freed before sv.time 2), so only an entity freed after loading and before InitFrogbots, below the last used slot, could leave a hole. Needs the dm4, dm6 and ztndm3 entity lists or a run.
- Chapter 7 code check: pass 3's stuck test (botai.qc 2265-2281) is not gated on .takedamage; a gibbed bot's head (origin lowered 24, box floor 0) reads solid at origin - 24 and gets JUMPSPEED. If the stuck time passes numberofclients while the bot is dead, impulse 11 waits (a dead bot never reaches PlayerPostThink_apply, and PutClientInServer does not clear .impulse) and kills the bot right after it respawns. Derivation, not run (reviews 001 §7, 002 §7).
- Chapter 9 counts are stale in Table 9.1 rows 1 and 2, its totals and the prose (276 rows, 92 tuned, 45 derived, 124 of 276, 293 ledger rows, 'at most four of the 92'). Chapter 1 now counts 28 rows (tuned 9); Chapter 2 now counts 29 (map data 9, tuned 7 of which one is id's, derived 6, general logic 7; was 27 with derived 4). partition.py on 20 Dec 2026 gives 279 counted, 32 map data, 93 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 17 server options, so 296 ledger rows; Table 9.2 is unchanged. The new tuned row (GetSource's + 27, id's) has no recoverable rationale, so 'at most four' rows with an explained figure still holds. code_check_09 reconciles.
- Chapter 1: the QuakeWorld pool of 24 is derived from Field's code and id's engine source (the pre-load StartFrame counts exactly the 32 client slots, review 002 R1), not run.
- Appendix B: check_excerpts.py fails its one block because it quotes part of map_dm6.qc line 24 (the text is there, by grep -F); either teach the tool a marked partial-line form or relabel the listing as text with the locator. For the Appendix B or final consistency pass.
- Chapter 6 code check: §6.9's table note says .prediction_error blurs respawn times in UpdateGoal; UpdateGoal copies it (botai.qc 307) and EvalGoal reads it (217), as Chapter 1 Table 1.3 says (review 002 §8).
- Chapter 6 code check: SetMouse divides the yaw tangent by the 3D distance (botai.qc 2091, 2098, 2120), so yaw tracking matches the target's angular velocity only for a target level with the bot; Chapter 6 says it matches without that limit (review 002 §8). Chapter 1 §1.5 now states the limit (review 003 F5).
- Chapter 7 §7.1 says 'The engine then moves every entity'; QuakeWorld skips the human players in that pass (review 002 R4, C31). One-word fix ('every non-player entity') for code_check_07 or the Chapter 7 teaching pass.
- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath does is untraced; review 006 F9 (C131) traced BestEnemy (a blocked trace calls the world's null .zone_marker) and review 007 F8 (C133) traced UpdateGoal, which calls world.desire() at the first aware think without needing any trace: a 'NULL function' program error in id's NetQuake interpreter (derivation; QuakeWorld interpreter unread). Chapter 4 §4.3 now states the UpdateGoal case (C133, follow_0041_01). Chapter 5 §5.7 now states the SetPath case (C138, follow_0044_01).
- Chapter 7 code check: the NetQuake display shadow is cross-wired: a bot's .aiment is the client-slot entity at its colormap (botimp.qc 817), a human's is the pool entity at its scoreboard position (client.qc 1582); §7 names only the bot side (review 003 §8).
- Chapter 2 (review 004 F1, review 005 F1 and F8, C122): §2.6, §2.7 and the practical section state the in-zone 'no route' case with zone_reach.py's counts (77, 71, 29; 21 targets, 13 with no in-zone link, 8 on dm4 reached from some members only). How much it matters in play depends on what dm6 m2, m4, m22, m42, dm4 m1, m3, m5-m9, m25, m31, m38, m52 and ztndm3 m4, m5 are (12 have a single outgoing link, 11 of them with no in-zone in-link, the pattern of a teleporter trigger, which is never a lookup destination; m25 is an item, goal 8); needs the BSP entity lists. Placed waypoints dm6 m53 and dm4 m68, m98, m100 are affected regardless. Lookups from outside the target's zone that hit 1000 are not counted (need positions). Chapter 3's wording now follows C122 (§3.3, practical section); Chapter 5 now states it in §5.5 and the practical section (follow_0044_01).
- Chapter 2 (review 004 F5): items become markers in PlaceItem in the same frame as InitFrogbots; that every item's slot precedes the first loader's is inferred from ED_Alloc slot reuse (the bot pool and waypoints take freed slots before the loaders spawn), not run.
- Chapter 2 (review 004 F2, C123): whether dm4, dm6 or ztndm3 has a trigger_teleport with a targetname (removed at spawn, keeping its number) or an info_teleport_destination that nothing targets needs the BSP entity lists, like m1-m51.
- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §2.3, Table 2.5, C125 and the ledger now state it as an assumption.
- Chapter 2 (review 005 §11): teleport destinations are lookup destinations, so some of the eight dm4 targets reached from some members only may be destinations bots land on (needs the entity list). The CTF wording and the 300-entity limit were settled by reader_02.
- Waypoint libraries: Jason reports waypoint files for many more maps in QuakeBotArchive bin/frogbot; the Introduction now says only that Field shipped three maps compiled in. Queued as waypoint_libraries (before integrate).
- Naming: Chapters 5-9 still write 'Field's' for the program's structures (for example 'Field's client list'); each reader round applies the new style rule (Chapters 2, 3 and 4 done by reader_02, reader_03 and reader_04).
- Chapter 1 figures abstract by design, as their captions say: Figure 1.3 leaves out UpdateWeapons; Figure 1.4 leaves out death and ClientKill from 'alive, unaware'; Figure 1.2 leaves out SaveFrogbot, SetColorName, UpdateFrags and AddRandomBot.
- Reading of Jason's 'no pictures in the first and last sections': taken as the opening answer and the practical section; if he meant §1.1 too, Figure 1.1 can move to the end of §1.4 (workflow/research/reader_01_notes.md).
- Chapter 2 figures abstract by design, as their captions say: Figure 2.1 is an overview (detail in Table 2.4 and Figures 2.3-2.5, 2.7); Figure 2.8 leaves out the other links of m57, m122, m120, m58 and zone 1's internal links, and places the map entities schematically until the dm6 entity list is read.
- Chapter 3/0.13 (C128): 0.13's check_sound tests the return of a void Visible_360; under id's qcc that value is 0, so hearing would never fire in 0.13. Field used meqcc v1.2, whose code for a value-less return is unchecked.
- Chapter 2 §2.7 says the stored source does not say which compiler accepted Zk_marker; the 0.12c readme names meqcc (Compiler Credit) and id's qcc accepts an entity() function with no return (it emits OP_DONE with operand 0, L24). For a later Chapter 2 pass or the consistency pass.
- Chapter 3 §3.3 (C131) cites id's NetQuake pr_exec.c for the NULL-function error; the QuakeWorld server's interpreter is unread and whether the trace from one unit above the map origin is blocked on dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 3 figures abstract by design, as their captions say: Figure 3.1 leaves out SetMouse's switch and ResetItems; Figure 3.2 omits the always-true test_enemy != enemy_; Figure 3.3 draws the look-target branch as one box; Figure 3.4 draws NonTeleport as one test; Figure 3.6 places its players by invention and shows the cone in yaw only.
- Book-wide classification rule for code_check_09 (review 007 §6): rows that act only while a player holds a powerup (Chapter 3's invisibility row, Chapter 4's quad x4 and invisible or invulnerable enemy, Chapter 6's quad_factor rows) are counted in their classes although at default settings (powerup option off) no player can hold one. Decide one rule and apply it with partition.py.
- Chapter 4: dm6 item identities and positions are unknown, so whether the launcher is the first goal (E5) and whether the opponent outscores every item present at E2's settings (E6; armor, health, weapons and ammunition, the powerups being removed, C132) are assumptions; a dm6 entity list would settle both.
- Chapter 4 (C132): whether dm4, dm6 or ztndm3 numbers a powerup at all, and whether a removed powerup shares its goal number with an unlinked item that it hides at default settings, needs the BSP entity lists. The chapter now states the rule (opening, §4.3, §4.4, §4.9, practical section).
- Chapter 9 / code_check_09: after follow_0041_01, partition.py (21 Dec 2026) gives Chapter 4 map data 2, tuned 23, derived 5, skill 2, general logic 15 (1 over map data), 47 counted, 53% hand-chosen, 7 server options; book totals 278 counted, 32 map data, 92 tuned, 47 derived, 21 skill, 86 general logic (8 over map data), 45% hand-chosen, 18 server options; Table 9.2 unchanged. Table 9.1's Chapter 4 row, its totals and the prose ('24 of the 92 tuned rows', 'the powerup and enemy desires', the 279 and 17 of the earlier open item) need reconciling.
- Chapter 4 figures abstract by design, as their captions say: Figure 4.1 leaves out the candidates and the tests (Figures 4.2 and 4.8); Figure 4.2 draws the enemy's inline chaining test inside the chaining box; Figure 4.4 shows only botai.qc 716-737; Figure 4.8 draws the teammate block (four tests) and the dm6 door block (five) as one test each.
- Chapter 5 (C136): the teleporter reading of the LOOKAHEAD targets' first links (dm4 m1, m3, m9; dm6 m2, m4, m22, m42; ztndm3 m4, m5) needs the BSP entity lists, like m1-m51.
- Chapter 5 (C137): whether a bot can touch the linkless entity (dm4 m50, dm6 m50, ztndm3 m2) while it has no goal, leaving a stale global new_path_state, needs the entity lists or a run.
- Chapter 5 (C138): the world-waypoint trace is a derivation; the QuakeWorld server's interpreter is unread, as for C131 and C133.
- Chapter 5 (G9b, as applied): a DM6_DOOR link taken while the door is already closing keeps the bit and SetMouse aims at the door to shoot it; how SetFireButton and SelectWeapon then behave for a goal outside zone 1 was not traced beyond SetMouse (Chapter 6's door case).

## 46. [Reduce remaining workflow cost](prompts/extra/extra_0046.md)

Reduced the schedule from 52 to 30 chats. Generated context.md replaces 21,407 words of shared reading with 797. Added tools/focus.py for targeted extracts. reader_05 remains next.

**Decisions**

- Combine chapter verification and repair, teach in reader rounds, review the short path once and reserve follow-ups for material blockers. Preserve independent technical, final and release reviews.

**Checks**

- make check and all nine make test cases passed. Dry-run update installed on a clean extraction, regenerated the snapshot and advanced through reader_05 and code_check_06 in isolation. Verified all 30 prompts and original history prefix.

## 47. [Resolve reader notes and explain the chapter — Chapter 5 — Following a route through the waypoints](prompts/03_framework/reader_05.md)

Resolved reader_05 notes: replaced state sketch, added LOOKAHEAD and direction-key figures, split function and state tables by stage, added local QuakeC explanation and numerical trace.

**Decisions**

- Kept the classification and tuned-constant audit tables together; split the function and state inventories. Figure 5.3 is a direction-vector schematic using existing ink and data colors; it is not a control-flow graph. Stable existing table anchors retained while display numbers changed.

**Checks**

- make begin; focus.py issues 5, claims 5 and functions 5; source-token checks in three figure generators; CairoSVG color and grayscale inspection at 720 and 446 px; corrected f32 label collision.
- check_excerpts.py: 16 blocks, 18 segments matched, zero failures or unlabeled blocks.
- partition.py: classification unchanged; make check passed.

**New or revised issues**

- Chapter 5: Hugo layouts omitted and Hugo unavailable; check figures and tables in local Hugo and reflowable layouts. The direction-vector schematic is not explicitly defined in the Introduction legend; its caption describes the vector meaning.

## 48. [Verify against source and repair — Chapter 6 — Looking, aiming and firing](prompts/03_framework/code_check_06.md)

Chapter 6 source review repaired yaw geometry, prediction ownership, door weapon/fire fall-through, stale weapon and raw pitch cases; clarified aim limits and ordering. Review 009 records coverage and limits.

**Checks**

- make begin: code_check_06
- focus issues/claims/functions 6; targeted 0.12c and 0.13 reads (review 009)
- check_excerpts.py Chapter 6: 14 blocks, 21 matching segments, 0 failures
- partition.py: Chapter 6 unchanged 5/14/10/7/16; 4 options
- make refresh; make check passed; no Hugo or runtime check

**New or revised issues**

- Chapter 6 review 009: independent exhaustive Table 6.3 caller/lineage and detailed 0.13 comparison not completed; static repairs verified, no engine run.

Removed or revised issues from previous receipt (one-based) — 65, 66, 92

## 49. [Resolve reader notes and explain the chapter — Chapter 6 — Looking, aiming and firing](prompts/03_framework/reader_06.md)

Resolved Chapter 6 reading notes: replaced pipeline sketch, added yaw geometry and final trigger figures, split function/state/contract inventories, clarified dot product and two-error tolerance. Existing excerpts and classification preserved.

**Checks**

- python3 workflow/tools/aim_fire_svg.py — source and call-edge assertions pass; three SVGs generated
- Inkscape PNG rendering and grayscale conversion; visual inspection at intrinsic width and 446 px
- python3 workflow/tools/check_excerpts.py content/docs/06-looking-and-firing.md — 14 blocks, 21 segments match
- python3 workflow/tools/partition.py — pass; classification unchanged
- make check — pass

**New or revised issues**

- Chapter 6 reader_06: Figures 6.1–6.3 rendered in Inkscape color/grayscale at intrinsic size and 118 mm; actual Hugo layout, mobile/reflow and print pagination unchecked (layouts absent). Figure 6.1 is tall; verify print scaling locally. Tables 6.1–6.16 and KaTeX in §6.7 need local site check.

Removed or revised issues from previous receipt (one-based) — 37, 38

## 50. [Verify against source and repair — Chapter 7 — Moving like a player](prompts/03_framework/code_check_07.md)

Chapter 7 source check: repaired human exceptions, cross-wired display shadows, dead stuck test, obstruction, air caps, swimming and practical limits; review 010 records limited coverage.

**Decisions**

- Package distributed Chapter 7 corrections together to avoid manual transcription; no classification count change.

**Checks**

- make begin
- Chapter 7 check_excerpts.py: six blocks, nine segments exact
- partition.py: Chapter 7 counts unchanged (3/6/11/0/9; 1 option)
- make refresh; make check passed
- Targeted source ranges and residual limits in review 010

**New or revised issues**

- Chapter 7 review 010: independent exhaustive engine contract, caller/lineage and complete 0.13 half-step verification not completed; engine C source absent from ZIP. No runtime test.

Removed or revised issues from previous receipt (one-based) — 60, 64, 66

## 51. [Resolve reader notes and explain the chapter — Chapter 7 — Moving like a player](prompts/03_framework/reader_07.md)

Resolved Chapter 7 reader notes with three source-anchored editable SVG figures, stage-specific function tables, grouped state and engine tables, and local movement explanations. Excerpts and classification unchanged.

**Decisions**

- Added a calculated ground-speed plot and a step-retry gate in addition to the required frame diagram; retained audit tables intact. Used a vertical ordered flow for narrow-page readability. Bulk chapter and figure edits are packaged; no manual edits.

**Checks**

- make begin (reader_07)
- python3 workflow/tools/focus.py issues 7; claims 7; functions 7
- python3 workflow/tools/movement_svg.py (source-token and inventory call checks)
- Inkscape and ImageMagick color/grayscale raster proofs at 445 and 446 px; visually inspected and corrected f38
- python3 workflow/tools/check_excerpts.py content/docs/07-moving-like-a-player.md (6 blocks, 9 segments, zero mismatches)
- python3 workflow/tools/partition.py (passed, unchanged counts)
- make refresh; make check (passed)

**New or revised issues**

- Chapter 7 reader_07: Figures 7.1–7.3 rendered in Inkscape at intrinsic size and 118 mm in color and grayscale; Hugo layouts/executable absent, so local site, mobile/reflow, Tables 7.1–7.11 and print pagination remain unchecked. Figure 7.1 is tall; check print scaling.

Removed or revised issues from previous receipt (one-based) — 43, 44

## 52. [Verify against source and repair — Chapter 8 — Avoiding ledges, gaps and lava](prompts/03_framework/code_check_08.md)

Chapter 8 static source audit; corrected landing, probe origin, air comparison, conditional jump and trace limits; reconciled evidence. Limited by absent engine/BSPs and incomplete independent lineage/caller review.

**Checks**

- make begin; task matches code_check_08
- Read stored 0.12c hazard functions, FrameAI, friction, client type, helper setup, constants, and selected 0.13 branches; checked build list and partition lineage records. Engine C and BSPs absent; no runtime, compiler or Hugo test.
- Recomputed ideal arc, sample distances and reversal numerically; static upper bounds.
- check_excerpts.py: six blocks, ten exact segments; partition: Chapter 8 3 map, 9 tuned, 5 derived, 0 skill, 7 logic, 1 option; make refresh; make check.

**New or revised issues**

- Chapter 8: C106 (conditional self-radius rejection of both near-probe attempts) is a derivation; whether such gaps lie on routes of dm4, dm6 or ztndm3 needs the BSPs or a run.
- Chapter 8/0.13: PredictSpot, FallSpotGround and FallSpotAir were inspected; full 0.13 hazard path not traced (C112).

Removed or revised issues from previous receipt (one-based) — 49, 52

## 53. [Resolve reader notes and explain the chapter — Chapter 8 — Avoiding ledges, gaps and lava](prompts/03_framework/reader_08.md)

Resolved Chapter 8 reader notes: two editable figures, split function/state inventories, clarified prediction scratch and sample interpretation.

**Checks**

- hazards_svg.py source and inventory assertions
- Inkscape intrinsic and 446 px color/grayscale renders
- check_excerpts.py Chapter 8: 6 blocks, 10 matching segments
- partition.py: unchanged classification
- make check

**New or revised issues**

- Chapter 8 rendering is unchecked in Hugo (Tables 8.1-8.6, the KaTeX display in §8.3, Figures 8.1–8.2); run make test-site and make site locally.

Removed or revised issues from previous receipt (one-based) — 47, 48

## 54. [Verify against source and repair — Chapter 9 — Logic, data and constants across the whole bot](prompts/03_framework/code_check_09.md)

Reconciled Chapter 9 default partition and option-only rows, load scope and wrapper contracts; reproduced recorded lineage totals. Targeted source review only; exhaustive independent audit not complete.

**Decisions**

- Exclude four powerup-only rows at assumed samelevel 0; retain underlying class in rationale. Mixed rows remain counted.
- Define Chapter 2 load count as homed L functions, excluding E/C/X; distinguish static lineage from execution. Bulk manuscript changes packaged.

**Checks**

- make begin; focus.py issues/claims/functions 9; targeted stored 0.12c and 0.13 source reads and assertions for wrappers, map registration and srcnotes point 8.
- partition.py defaults, --build QUAKE, --with-callbacks before/after; waypoints.py --check; load tally by home and L label.
- check_excerpts.py on Chapters 3, 4, 6, 9: 32 blocks, 42 segments matched; no Chapter 9 blocks.
- make refresh; make check passed. No fresh full lineage diff, complete caller audit, engine run or Hugo render.

**New or revised issues**

- Chapter 9: the partition under deathmatch 4 or teamplay is not computed (22 option rows recorded only).
- Review 012: Chapter 9 independent exhaustive underlying call-edge/behavior/lineage audit incomplete; NetQuake 1.01/1.06 bases absent, no fresh lineage diff or engine run. Recorded partition reproduced; current descendant evidence inherited.

Removed or revised issues from previous receipt (one-based) — 53, 55, 57, 75, 78

## 55. [Resolve reader notes and explain the chapter — Chapter 9 — Logic, data and constants across the whole bot](prompts/03_framework/reader_09.md)

Reader notes addressed: split both wide tables, added two checked SVGs and worked skill horizon example; preserved counts and original anchors.

**Decisions**

- Chapter 9 had no ASCII art; added only skill data flow and attribution comparison. Split tables renumbered in reading order while retaining old anchors. Chapter is a bulk edit packaged in update.

**Checks**

- make begin; focus issues/claims/functions 9; source assertions and lineage checks in both SVG generators; eight Inkscape/PIL render views inspected; check_excerpts.py (0 blocks); partition.py default, QUAKE and callbacks; make refresh and make check. No Hugo render or runtime test.

**New or revised issues**

- Chapter 9 reader_09: figures 9.1–9.2 inspected in color/grayscale at intrinsic and 118 mm; Hugo layouts/executable absent, so local site, tables 9.1–9.4, mobile/reflow and print pagination remain unchecked.

Removed or revised issues from previous receipt (one-based) — 52

## 56. [Check the published Frogbot waypoint libraries](prompts/05_stability/waypoint_libraries.md)

Listed the Frogbot waypoint collections and editor files in the Quake Bot Archive at commit 8113130 and tested which releases can load them. frogbotmaps.zip covers 125 maps besides the shipped three: 107 fit 0.12c and all 125 fit 0.13; the other 18 use link slots P6-P7 or zones Z17-Z24, which 0.12c lacks. Christian Michael's 0.12c build of April 1999 adds ten maps, and the FBCA sources register up to 375. FBEdit edits .bot files, not waypoints. New Appendix B section B.9 with Table B.4; the Introduction, sections 1.3, 2.12 and the Chapter 2 practical section, A.2, A.4, B.2 and the Bibliography corrected to match. Marker numbering agrees with eleven BSP files, including ztndm3. New sources L25-L30, claims C139-C142, tool waypoint_library.py and record [waypoint_libraries.md](research/waypoint_libraries.md).

**Decisions**

- Recorded a scope exception in project.md and brief.json for Appendix B section B.9, because the stopping rule allows other maps one sentence and the task asks for the list.
- Listed packages in bin/ (frogbot.lha, frogmaps.lha, fbca375ways.zip) as well as bin/frogbot/ where they hold waypoints or date and credit the packages there.
- No waypoint file is stored in the project, because no package states a licence for the map files.

**Checks**

- All 133 files of frogbotmaps.zip compiled singly against scratch copies of 0.12c and the 107 fitting maps together in the QUAKE and QUAKEWORLD builds with fteqcc 3343+svn3400: no error; 22 files fail on P6 or Z17-Z24.
- All 125 other maps compiled together into 0.13 (QUAKE build, Creepcam files from frogbot013.zip): no error.
- waypoint_library.py gives the same 107 and 18 from the text alone; with --bsp the marker counts agree on all eleven BSP files.
- SHA-256 of every package recorded; the thirteen single packages compared byte for byte with the collection.
- make check passed. check_excerpts.py on Chapters 1 and 2: all segments match; Appendix B keeps its known partial-line mismatch (open item).
- Not done: no engine run, no 1998 compiler, no Hugo render.

**New or revised issues**

- Waypoints: the identity of the one queued entity per map without zone or links (dm4 m50, dm6 m50) needs the BSP entity lists, like m1-m51; ztndm3 m2 is a trigger_once (C141).
- ztndm3 BSP lead: bin/frogmaps.lha in the Quake Bot Archive holds ztndm3.bsp, so every open item that waits for the ztndm3 entity list can now be checked (m4 and m5 are trigger_teleport, m34 is the quad; waypoint_libraries.md section 3). dm4.bsp and dm6.bsp are still needed for the rest.
- Waypoint libraries (C140): fit was tested by compiling with fteqcc, not by running a map; 1998 compiler limits are unknown, and qwprogs350.rar did not unpack completely.
- Appendix B Table B.4 (four wide columns) is unchecked in Hugo and in print; run make serve locally.

Removed or revised issues from previous receipt (one-based) — 20, 64

**Manual**

- content/docs/00-introduction.md
- content/docs/01-one-server-frame.md
- content/docs/02-the-waypoint-graph.md
- content/docs/appendix-a-release-history.md

## 57. [Reconcile the whole walkthrough](prompts/05_stability/integrate.md)

Reconciled Chapters 1 to 9 with the dm6 example. All 291 function homes and lineage labels agree with the inventory; no home changed. Recorded model run r01 narrowed the claim that skill turns the view faster (C143). Corrected the link-choice odds and the run-time DIFFICULT effect in Chapter 5, repaired its seven broken function tables, and removed internal ids from reader text. Changes to homes and limits are in workflow/research/argument.md.

**Decisions**

- No engine run is deferred: no conclusion of the book depends on one. Run r01 and exact arithmetic bound the two effects the chapters leaned on; the rest stay as derivations with stated limits (workflow/research/argument.md).

**Checks**

- make begin; workflow/next.md and workflow/context.md both name integrate.
- Script comparison of chapter_map.md §4 with code_inventory.json: 291 unique rows, all in the inventory, lineage labels agree, every frame-path function has a row.
- Script check of captions, internal links, anchors and figure files in the chapters: 147 captions, no broken target.
- check_excerpts.py on Chapters 1 to 9: every segment matches the stored source.
- partition.py: output identical before and after the edits.
- make record and make compare: the unit controls pass and run r01 reproduces byte for byte.
- make refresh and make check: exit 0.
- Not done: Hugo rendering (no Hugo or layouts here), any engine run.

**New or revised issues**

- Chapter 6 §6.5 (integrate): the new unnumbered table of model settling times and the seven repaired function tables of Chapter 5 are not rendered in Hugo; run make serve locally.
- README.md, workflow/setup.md and the make help give port 8888 for make serve, but the Makefile sets PORT 8889; make them agree in a later template pass.

Removed or revised issues from previous receipt (one-based) — 31, 33, 35, 38, 46, 49, 53

**Manual**

- content/docs/03-noticing-an-enemy.md
- content/docs/04-choosing-a-goal.md
- content/docs/07-moving-like-a-player.md
- content/docs/08-avoiding-hazards.md
- content/docs/09-logic-data-and-constants.md

## 58. [Generate the file and function index appendix](prompts/05_stability/appendix_index.md)

Added Appendix C, the file and function index: 364 functions in 27 files, each with one row, one home and one lineage label, generated by workflow/tools/function_index.py from the inventory, the chapter map and the lineage record. 73 functions the book names had no home in chapter_map.md; its new section 9 gives them one, settles the seven rows section 4 cuts and corrects four stage labels. Checking the chapters against the index found one wrong label (train_touch in §5.10 is Field's, not id's modified) and one pointer to the wrong section (spawn_tfog and spawn_tdeath in Table 5.12). Tables 9.3 and 9.4 are unaffected.

**Decisions**

- The index lists every function the book names, not only the frame path, because the task's finish condition asks for it.
- The added homes sit in section 9 of chapter_map.md, not section 4, because partition.py counts section 4 for Tables 9.3 and 9.4.
- No chapter mentioned the index before. The Introduction and Chapters 1, 4, 5 (corrections only) and 9 were edited; links went where the text already discusses files or labels, not into every chapter.

**Checks**

- function_index.py --check: 364 functions, 200 function-table cells and 68 excerpt labels in the chapters agree with the index on file, whole-function line spans and lineage label; every function named in code font, a c excerpt or a figure has a row; every home names its functions except six listed in §C.1.
- partition.py output is byte-identical before and after the chapter map change, with and without callbacks.
- check_excerpts.py passes for Chapters 1, 4, 5 and 9.
- Message and score functions in §C.3 read in defs.qc, names.qc, lists.qc, client.qc and botimp.qc.
- Appendix C rendered with Pandoc and headless Chrome; the opening sections and the first index tables were inspected. Not rendered in Hugo.

**New or revised issues**

- Appendix C rendering (Tables C.1-C.31, 88 rows in Table C.20) is unchecked in Hugo and in the 6 x 9 PDF; run make serve locally.

**Manual**

- content/docs/00-introduction.md
- content/docs/01-one-server-frame.md
- content/docs/04-choosing-a-goal.md
- content/docs/05-following-a-route.md
- content/docs/09-logic-data-and-constants.md

## 59. [Retrace the bot from the code](prompts/05_stability/foundation_review.md)

Independent technical review of 0.12c against all nine chapters and the appendices. The frame, branches and partition hold. Two material defects in Chapter 9 were repaired: the headline share left out hand-set skill scales, and one id constant was credited to Field. Note: workflow/research/reviews/013_foundation_review.md.

**Decisions**

- The five classes and the 274 rows stay as they are. Chapter 9 now states how the hand-chosen share moves (45, 47, 49 or 53 per cent) when skill rows are added.

**Checks**

- partition.py reproduces Tables 9.1 to 9.4 totals and prints the new sensitivities
- function_index.py --check passed before the edits; no function or index row was edited
- check_excerpts.py: every labeled block matches except the known partial-line quotation in Appendix B, confirmed verbatim in map_dm6.qc line 24
- Independent scripts: ledger line locators, uncovered literals, dm6 link times, same-zone no-route pairs, sound call count, yaw model, QuakeWorld lineage labels
- Not done: no engine run, no BSP entity lists, no Hugo render

**New or revised issues**

- Foundation review (013): the labels of weapon_touch and VelocityForDamage rest on id's QuakeC 1.06, which is not stored; engine contracts quoted from id's C source were not rechecked.

**Manual**

- content/docs/09-logic-data-and-constants.md

## 60. [Show how to change or adapt the bot](prompts/06_explanation/transfer.md)

Added three worked changes to Chapter 9's practical section: supporting ztndm5, doubling the megahealth's desire and porting to a round-based mod, each with dependencies, likely breakage and a refuting test. The first two were built and run on MVDSV with bots only; the third is an illustrative plan beside the documented Frogbot Clan Arena port. Evidence in workflow/research/transfer.md (C144-C148, L31).

**Decisions**

- Placed the text inside the practical section as asked, below its two existing paragraphs, so the short reading path can stop before it (reversible: move to a numbered section).
- Recommend the Frogbot's tree as the base of a port, as Frogbot Clan Arena did.
- Corrected two statements that the runs made untrue: Appendix B §B.9 (no added map run) and Chapter 1 §1.2 (pool of 24 not run).

**Checks**

- make check passed.
- check_excerpts.py passed for Chapters 1 and 9; function_index.py --check and partition.py ran with no count changed.
- engine_trial.py: 23 server runs of about 57 s on MVDSV 0.35; 23 earlier runs with the same edits (16 of them the megahealth games) are counted with them in transfer.md.
- The NetQuake build was started on darkplaces-server with and without the LSQ change.
- Not done: Hugo rendering, PDF, the MANUAL editor, any human player, dm4 or dm6 runs, any port.

**New or revised issues**

- Chapter 3 §3.3 (C131) cites id's NetQuake pr_exec.c for the NULL-function error; the QuakeWorld server's interpreter is unread and whether the trace from one unit above the map origin is blocked on dm4, dm6 or ztndm3 needs the BSPs or a run. MVDSV 0.35 does stop with 'NULL function' when a null function is called (C145); the world-waypoint cases themselves were not reproduced.
- Waypoint libraries (C140): fit was tested by compiling with fteqcc. Only ztndm1 and ztndm5 have been run (C145, bots only, minutes); 1998 compiler limits are unknown, and qwprogs350.rar did not unpack completely.
- Engine runs are now possible without id data (workflow/tools/engine_trial.py, transfer.md): open ztndm3 items that ask for a run can be tested on MVDSV. dm4 and dm6 need Jason's own BSP files.
- Chapter 9 (C147): the DarkPlaces loader hang is explained by inferred double precision; its interpreter source was not read and no bots were run there. The port in #change-port is a plan, not built.
- Chapter 9: Table 9.5 and the third- and fourth-level headings under the practical section are unchecked in Hugo and print; run make serve locally.

Removed or revised issues from previous receipt (one-based) — 49, 63, 77

**Manual**

- content/docs/01-one-server-frame.md
- content/docs/appendix-b-waypoint-format.md

## 61. [Write What We Know](prompts/07_plain_language/summary.md)

Wrote content/docs/00-summary.md (What We Know, weight 8): the whole-book question, a direct answer, the waypoint file as its main condition, six findings framed by what a reader can predict or change, each paired with its limit, and what the counts cannot show. Every answer was read against its owning section. style.md now records that this page names version 0.12c once because it precedes the Introduction.

**Decisions**

- The page is about 1,150 words and links to canonical sections instead of naming functions; it contains no notation or code identifiers.
- It names version 0.12c once, before the Introduction defines it, so that it stands alone (style.md, Names and spellings).

**Checks**

- make check passed on the staged tree (links, anchors, headings).
- Each statement compared with its owning passage: Chapter 9 sections 9.1-9.3, 9.5, 9.7 and the worked changes; sections 1.5, 3.1, 3.3, 3.5-3.6, 4.4-4.7, 5.5, 5.9, 6.5, 6.7, 7.6, 7.9, 8.3, 8.6, A.4 and B.9, or that chapter's opening and practical ending where the section only supplied detail. Source code was not re-read; existing evidence was reused.
- Figures rechecked by arithmetic: 124/274, 129/274, 21/274, 82/877, 51/893.
- Page converted with Pandoc without warnings; Hugo not run.

**New or revised issues**

- What We Know (00-summary.md) is not rendered in Hugo (layouts absent); check its place before the Introduction with make serve.

## 62. [Write the preface and A Final Word](prompts/07_plain_language/preface.md)

Wrote the preface (00-preface.md) and A Final Word on the Frogbot (90-conclusion.md). Both open on one question: when the bot does something clever, did it work that out, or did somebody tell it? The closing answers with the marked ledge jump and the simulated gap jump, then gives the findings, which approach suits which conditions, a first experiment, the confidence justified, what was not covered and five next studies. No new result or claim.

**Decisions**

- No personal recollection was supplied, so the preface opens with a question and uses only preface_seed.md and the archive note in dev/notes.txt.
- The bot's popularity is stated as Jason's impression, untested by the book.
- Both pages are new and go in the update as bulk files; no manual edits.

**Checks**

- make check passed with both new pages staged, including links and anchors.
- Statements in both pages compared with What We Know, Chapter 9, the chapter practical sections, Appendix A section A.4, Appendix B section B.9 and transfer.md.
- make manuscript assembled the book; the preface comes before What We Know and the closing after Chapter 9 and before Appendix A.

**New or revised issues**

- Preface: Jason may add a personal recollection of the Frogbot; the place is after the second paragraph (workflow/research/preface_seed.md).
- The preface and A Final Word are not rendered in Hugo (layouts absent); check their order, first before What We Know and last before Appendix A, with make serve.

## 63. [Review all nine openings and practical endings](prompts/07_plain_language/short_path.md)

Reviewed the short path as one sequence and revised all nine openings and practical endings, with smaller corrections to What We Know and A Final Word. Openings now answer in plain language without code identifiers; endings give the practical meaning first and keep the QuakeC directions after it. Overclaims and errors were corrected against the owning sections and source, among them six (not seven) aim settings between skill 0 and 100, the enemy choice that does use line of sight, gap jumps that need no mark, and step climbing under a client engine. Findings and evidence: workflow/research/short_path.md. No new claim. Also fixed focus.py issues -q, which failed without a chapter number.

**Decisions**

- All eleven manuscript files are delivered in the package, because the edits are numerous and depend on one another.

**Checks**

- make check passed on the staged files.
- focus.py short was rerun; it returns both bookends and nine opening and ending pairs, with every opening question unchanged, no code identifier in any opening and each practical-meaning anchor in place. The extract was checked for sequence and against the owning sections.
- check_excerpts.py: all blocks in Chapters 1 to 9 match the source.
- partition.py and function_index.py --check ran without a mismatch; no counts or homes changed.
- Chapter 9's three worked changes (#three-changes) are unchanged.
- Not done: no Hugo render and no engine run.

**New or revised issues**

- Short path: the revised endings of Chapters 1, 4 and 8 now contain lists and are not rendered in Hugo (layouts absent); check them with make serve.

## 64. [Build the reading guide](prompts/07_plain_language/introduction.md)

Rewrote content/docs/00-introduction.md as an invitation and a reading guide. It now states the method in four parts (one frame, five input classes, lineage comparison, checked excerpts), gives one short entry per chapter and appendix, and sets out a short route, a full route, a route for changing the bot and a table for finding technical support. The question, version definition, dm6 game and diagram key are kept. No new finding or claim; the synopsis is untouched.

**Decisions**

- The introduction is delivered in the package, because the whole page is rewritten.
- The short route stops each practical ending at the paragraph that begins 'If you write QuakeC'; all nine endings have exactly one.
- The lookup table in the introduction is unnumbered, like the diagram key, because the page has no chapter number.
- The verifier's list names repository paths under workflow/; if that folder is ever dropped from the public repository, the list must change.

**Checks**

- make check passed on the staged tree.
- Every internal link label in the introduction was compared by script with the title or heading at its destination.
- check_excerpts.py run on all pages: every block in Chapters 1 to 9 matches; the one known partial-line block in Appendix B still fails the tool.
- Short route measured by word count at under a tenth of the full route.
- Page rendered with Pandoc and headless Chrome; top half inspected, through the short route list. Not done: Hugo, PDF and EPUB rendering, and the public address of the companion repository.

**New or revised issues**

- The rewritten Introduction (routes, lookup table, repository paths) is not rendered in Hugo (layouts absent); check it with make serve. The companion repository URL and its workflow/ paths were not reachable from the task's environment; confirm they are public before release.

Removed or revised issues from previous receipt (one-based) — 18

## 65. [Resolve my end-to-end reading notes](prompts/08_editorial/author_book.md)

Gave every end-to-end reading note a disposition (workflow/research/author_notes.md) and made the changes that did not need a chapter rewrite. New pages: copyright, QuakeC primer, diagram key, glossary, about the author. The Introduction was rewritten with an architecture figure, one definition of the versions compared, and the limits of the method. Chapter 1 was reworked. All chapters got linked references, snippets at the margin, a standard ending and waypoint-file wording. Figures 5.1 and 6.3 were redrawn. The bibliography and Appendix A link directly to the archive, without commit numbers, and list the missing 0.11 and 0.12a. Appendix C gained an alphabetical index and section links. Six chapter rewrites are queued before the final audit.

**Decisions**

- Larger restructurings of Chapters 2 to 8 became six tasks ahead of references, as Jason's notes allow.
- The 0.13 sections stay at the end of each chapter. An appendix would separate each change from the code it changes, and conflicts with the chapter order in the same notes.
- Chapter 6 stays one chapter with two marked parts, to keep numbering and the index stable.
- FBEdit edits .bot files, not waypoints; the book says so and describes the in-game editor instead.
- The author's email address is not printed. The page points to the website.
- Print edition set to A4 in the plan and style guide.
- Quake Bot Archive links use its main branch, on Jason's word that files there are not replaced.

**Checks**

- make check passes.
- check_excerpts.py: every c block in the primer and Chapters 1 to 9 matches the stored source. The Appendix B listing is now labeled as reformatted text.
- partition.py totals are unchanged; function_index.py --check passes.
- All pages were rendered with Hugo 0.172.1 and the live repository's layouts. A scan at 1280 and 390 pixels found no missing image, math error or page overflow. About 17 views were looked at. The math stylesheet's host was blocked, so math styling was not seen.
- All figures were inspected on contact sheets; new and changed ones after redrawing.
- The short path was reread for claims changed by the edits.
- Not done: PDF, EPUB, print pagination, engine runs, and an independent reading of the book.

**New or revised issues**

- Licensing for a later task: A11 is decided (public licence stated up front). The copyright page is written; still to do in the metadata task: choose the repository's licence and confirm the rights wording; Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code; id's QuakeWorld QuakeC is GPL v2 or later; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.
- Lineage: the QuakeWorld progs version Field used is unidentified; qwqc150.zip (QuakeWorld QuakeC 1.50, April 1997) in the Quake Official Archive is a lead and could be diffed with workflow/tools/lineage.py.
- Lineage: CTF attribution rests on Field's markers; Zoid's ThreeWave CTF QuakeC would allow a diff. The origin of progs106.zip is settled (L34).
- Not located: releases 0.11 (announced 14 July 1998) and 0.12a (announced 17 October 1998, L32), and frogbot_demo.zip. Appendix A marks the first two as missing and asks readers for them. The announcement of 0.13 is not checked.
- Print: no PDF was built (no LaTeX here). Wide tables (A.1, B.4, Chapters 5 to 7, Appendix C), tall Figures 6.1 and 7.1, repeated table headers and A4 margins are for the pdf task. print_pdf.py and paperback.yaml still assume 6 × 9.
- Chapters 2 to 8 still hold 58 paragraphs of 150 words or more, and the other notes queued as rewrite_02 to rewrite_07_08. The final audit of references should follow them. Dispositions: workflow/research/author_notes.md.
- The notes promise five first changes and list four. If Jason remembers the fifth, add it to a rewrite task.

Removed or revised issues from previous receipt (one-based) — 1, 2, 3, 4, 8, 10, 11, 12, 14, 18, 19, 21, 22, 26, 30, 31, 34, 42, 46, 49, 70, 73, 77, 78, 79, 80, 84, 85, 87, 88

## 66. [Chapter 2: explain the graph before the code](prompts/08_editorial/rewrite_02.md)

Chapter 2 now meets the idea before the code. It opens with a directed, weighted graph and maps markers, links, descriptions and travel times onto it (new Figure 2.1), defines zone, sub-zone and goal number before Table 2.1, and states the three questions the tables answer. §2.3 works one box and point, §2.4 reads m121 one statement per line, §2.6 opens with relaxation on four vertices, §2.7 with the m121-to-m58 sum, and §2.8 separates goal number from goal. Exact times and the approximate lookup are announced as different results. The other entity rules moved to §B.2 and the four function inventories to the new §C.7. No verified claim, count or anchor was dropped.

**Decisions**

- Delivery: every edit goes in update.zip, small manuscript edits included, following Jason's end-to-end notes ('DO NOT have me make the changes, unless there is no other way'). operator.md, instructions.md, project_instructions.txt and the generator in flow.py (context, next prompt, ad hoc and queued prompts) now say so. Executed prompts are unchanged.
- Figure 2.2 (three routes) became Figure B.1, so the new Figure 2.1 shifts only the load pipeline, to Figure 2.2. Figures 2.3 to 2.8 and Tables 2.3, 2.5 to 2.7, 2.9 and 2.11 keep their numbers. The freed Tables 2.2, 2.4, 2.8 and 2.10 now hold the computed fields, the links of m121, the relaxation passes and the worked lookup.
- function_index.py keeps §C.7 and later as hand-edited text and checks its files, lets a file name such as map_dm6.qc no longer count as a mention of the function, and links each numbered function to the section of the first of its kind. Nine door, plat, train, button and trigger functions moved home from Chapter 2 to Appendix B; they are outside partition.py's counts.
- Corrections of wording: the text said the code clears no_change at a new pass, but it sets it true; two sentences named waypoint files where the maps' entity lists (level files) were meant; Chapter 5's Table 5.4 row for ExistsPath linked to §2.1 and now links to §2.7.

**Checks**

- check_excerpts.py on every page: all blocks match (Chapter 2 has 11 blocks and 36 segments, Appendix B 2 and 4)
- partition.py output identical to the output before the edits
- function_index.py --check passes: 364 functions
- book.py check passes
- tiny_graph_svg.py reruns the relaxation of Table 2.8 and compares it with all simple paths
- Script comparison with the old chapter: no anchor lost; the only numbers lost are coordinates of the dropped map_dm6 excerpt
- No prose paragraph of 150 words or more in Chapter 2
- flow regression tests (make test) pass
- Chapter 2 rendered with Pandoc and Chrome; pages 1-4 and 16-19 of 33 inspected. Not built with Hugo, which is not installed here, or as the A4 PDF.

**New or revised issues**

- Chapter 2 (review 005 F7): the powerups-off default rests on the engine's samelevel default of 0; neither frogbot.cfg nor quake.rc in the archive sets it. §B.2, Table 2.3, C125 and the ledger now state it as an assumption.
- Chapter 2 figures abstract by design, as their captions say: Figure 2.2 is an overview (detail in Table C.32 and Figures 2.3-2.5, 2.7); Figure 2.8 leaves out the other links of m57, m122, m120, m58 and zone 1's internal links, and places the map entities schematically until the dm6 entity list is read.
- Chapters 3 to 8 still hold 54 paragraphs of 150 words or more, and the other notes queued as rewrite_03 to rewrite_07_08. The final audit of references should follow them. Dispositions: workflow/research/author_notes.md.

Removed or revised issues from previous receipt (one-based) — 37, 42, 44, 64

## 67. [Chapter 3: a worked choice of enemy](prompts/08_editorial/rewrite_03.md)

Chapter 3 reworked: four-field example opens §3.2; §3.3 scores three opponents; plain words or pseudocode precede the excerpts; exceptions have their own headings; function tables moved to Appendix C §C.8; state tables recast; the spawn failure joined to §4.3 (C131 home updated). Three small completeness corrections from reading the source: check_sound also reads a human's .look_object, T_Damage also reads a human's .enemy (no effect), and 'two more places write .enemy' is limited to the frame path (BecomePlayer also clears it). Classification counts and lineage unchanged.

**Checks**

- check_excerpts.py on Chapters 3 and 4: all blocks match
- function_index.py --check: passed (200 table cells, 67 excerpt labels)
- partition.py: passed; Chapter 3 row unchanged (1, 9, 2, 0, 12; 3 server options)
- book.py check and make check: passed
- Script comparison with the original Chapter 3: no anchor or number lost; no prose paragraph of 150 words or more; changed sentences reviewed
- Not done: Hugo site build or visual page inspection (hugo not installed); pandoc conversion of the chapter only; no code compiled or run

**New or revised issues**

- Chapter 4 §4.3 (C131) cites id's NetQuake pr_exec.c for the NULL-function error; the QuakeWorld server's interpreter is unread and whether the trace from one unit above the map origin is blocked on dm4, dm6 or ztndm3 needs the BSPs or a run. MVDSV 0.35 does stop with 'NULL function' when a null function is called (C145); the world-waypoint cases themselves were not reproduced.
- Chapters 4 to 8 still hold 49 paragraphs of 150 words or more, and the other notes queued as rewrite_04 to rewrite_07_08. The final audit of references should follow them. Dispositions: workflow/research/author_notes.md.

Removed or revised issues from previous receipt (one-based) — 44, 63

## 68. [Chapter 4: the whole goal algorithm first](prompts/08_editorial/rewrite_04.md)

Chapter 4 reworked: §4.1 opens with the whole algorithm in six steps and the scoring formula; desire, travel time and score are used throughout; the base rating and .firepower are separated in an ordered table; a health box and rocket launcher are scored in three plans (C149); the enemy paired with itself has its own heading; exceptions follow the ordinary case. Three function inventories moved to Appendix C §C.9. One completeness correction: armor_touch sets HURT_SELF only if the bot is not looking at a player, not firing and has no rocket in flight, as §6.7 already said. Classification counts and lineage unchanged.

**Checks**

- check_excerpts.py on Chapters 1 to 9: all blocks match, Chapter 4 8 blocks and 10 segments
- function_index.py rewrote the index, then --check passed (364 functions, 200 table cells, 67 excerpt labels)
- partition.py: output identical to the run before the edits; Chapter 4 row 2, 23, 4, 2, 14 with 9 server options
- book.py check and make check: passed
- Script comparison with the original Chapter 4: no anchor lost; the only numbers lost are line ranges and percentages now in §C.9; no prose paragraph of 150 words or more
- Arithmetic of the worked examples recomputed by script
- Five figures regenerated by their generators and inspected in Chrome
- Chapter 4 converted with pandoc and its first pages inspected in Chrome
- Not done: Hugo site build (hugo not installed), PDF or EPUB build; no QuakeC compiled or run

**New or revised issues**

- Chapter 4 figures abstract by design, as their captions say: Figure 4.2 leaves out how candidates are listed and the tests (Figures 4.3 and 4.8); Figure 4.3 draws the enemy's inline chaining test inside the chaining box; Figure 4.5 shows only botai.qc 716-737; Figure 4.8 draws the teammate block (four tests) and the dm6 door block (five) as one test each.
- Chapters 5 to 8 still hold 42 paragraphs of 150 words or more, and the other notes queued as rewrite_05 to rewrite_07_08. The final audit of references should follow them. Dispositions: workflow/research/author_notes.md.

Removed or revised issues from previous receipt (one-based) — 48, 63

## 69. [Chapter 5: marker traces and link scoring](prompts/08_editorial/rewrite_05.md)

Chapter 5 reworked. §5.1 opens with the loop, a plain-words flag table (5.1) and a trace of .touch_marker, .old_linked_marker and .linked_marker around m57 (5.2). §5.5 is divided into the five named steps. LOOKAHEAD is shown with m121, m57 and m122 and the missing 0.5190 s in §5.1, Figure 5.2 (redrawn as a map view) and Table 5.5. Plain words or pseudocode precede the hard excerpts, exceptions have their own headings, and the seven function inventories moved to Appendix C §C.10. One statement corrected: at m121 staying put gets no route-time term, so 'every candidate gets a route-time term' became 'no candidate is early'. One new qualification: WAIT_GROUND protects the step at m57 only if the bot is in the air at its first think there (C150). State tables gained missing writers read from the source (armor_touch, deaths and spawns). Classification counts and lineage unchanged.

**Checks**

- check_excerpts.py on Chapters 1 to 9: all blocks match; Chapter 5 has 17 blocks and 25 segments (16 and 18 before, because two excerpts were split or closed)
- function_index.py rewrote the index with no change to its rows, and reported no errors (364 functions, 200 table cells, 67 excerpt labels)
- partition.py: output identical to the run before the edits; Chapter 5 row 8, 15, 4, 2, 15
- Script comparison with the original Chapter 5: no anchor lost; the only numbers lost are bit values, now left to Table B.2, and line spans written out in full in §C.10; no prose paragraph of 120 words or more; no dead link within the chapter
- path_detail_svg.py checks positions, links, descriptions and times against map_dm6.qc; Figure 5.2 inspected in color and in grayscale at 446 px (118 mm)
- Chapter 5 converted with pandoc and all 34 pages inspected in Chrome
- Not done: Hugo site build (hugo not installed), PDF or EPUB build; no QuakeC compiled or run

**New or revised issues**

- Chapter 5: E7 (m57 wins at m121) stays an assumption; scoring P1 (m41) and P2 (m23) needs their positions from dm6's entity list. C150: whether the bot can think on the ground inside m57's box, before the jump, depends on the unknown shape of the rise (E7).
- Chapters 6 to 8 still hold paragraphs of 150 words or more, and the other notes queued as rewrite_06 and rewrite_07_08. The final audit of references should follow them. Dispositions: workflow/research/author_notes.md.

Removed or revised issues from previous receipt (one-based) — 19, 63

## 70. [Chapter 6: two parts, aim and fire](prompts/08_editorial/rewrite_06.md)

Chapter 6 reworked in two marked parts, Looking and aiming (6.1-6.5) and Choosing a weapon and firing (6.6-6.10). Table 6.1 separates desired aim, actual view and firing test, and the names are kept throughout. §6.4 opens with the mouse as a feedback controller, and Table 6.5 traces a 30-degree turn think by think. Weapon choice is one ordered table (6.7). The trigger is worked for a still target at skill 100 and 400 units, one draw refused and one accepted (6.8), before its modifiers. Exceptions have their own headings, state tables have five columns, the longest tables are split by part, and the function inventories and contracts moved to Appendix C §C.11 (Tables C.41 to C.45). All old anchors survive. Claims added: C151 (the traced turn) and C152 (the worked trigger). Clarified: C88, the lightning gun's pitch test passes a level or slightly higher enemy and fails one slightly below. One wording corrected: after an early brake the view restarts almost from rest, not from rest. State tables gained writers and readers read from the source. Classification counts (5, 14, 9, 7, 16; 5 options) and lineage unchanged. Chapter 4's link for HURT_SELF now goes to §6.6.

**Checks**

- check_excerpts.py: Chapter 6 has 19 blocks and 25 segments, all exact; Chapters 1 to 9 and the primer also pass.
- partition.py: Chapter 6 still 5 map data, 14 tuned, 9 derived, 7 skill, 16 general logic, 5 server options; total 274.
- function_index.py rewrote Appendix C's index (seven Explained-in links changed) and --check passes with 364 functions.
- Script comparison with the old chapter: no anchor lost. Code names dropped from the chapter are in §C.11. Numbers dropped are old table numbers, the line ranges of T_Damage and T_RadiusDamage (kept in Appendix C's index), the end of the HURT_SELF shot (now excerpted) and the end of the fire check (2253, now 2254) and 384, now written 400 - 16. No prose paragraph of 150 words or more (longest 113).
- Readers and writers in Tables 6.2 to 6.4 taken from a scan of all 0.12c source files.
- Table 6.5 computed with workflow/models/src/turn.py; not stored as a new model run.
- make refresh and make check pass. Not done: Hugo render (layouts omitted), PDF, engine run, new independent source review. Figures unchanged.
- Applied update.zip to a second clean extraction with make apply, then make check.

**New or revised issues**

- Naming: Chapters 5 and 7-9 may still write 'Field's' for the program's structures (for example 'Field's client list'); each reader round applies the new style rule (Chapters 2, 3 and 4 done by reader_02, reader_03 and reader_04, Chapter 6 by rewrite_06).
- Chapter 6 review 009: independent exhaustive caller/lineage check of the shared weapon functions (now Tables C.43 to C.45) and detailed 0.13 comparison not completed; static repairs verified, no engine run.
- Chapters 7 and 8 still hold paragraphs of 150 words or more, and the other notes queued as rewrite_07_08. The final audit of references should follow it. Dispositions: workflow/research/author_notes.md.

Removed or revised issues from previous receipt (one-based) — 39, 52, 63

## 71. [Chapters 7 and 8: movement and hazards made visible](prompts/08_editorial/rewrite_07_08.md)

Chapters 7 and 8 reworked. Chapter 7: Table 7.4 traces the ground flags for walking and landing; the NetQuake and QuakeWorld comparisons in 7.4 and 7.7 have their own subsections (Table 7.5); Figure 7.3 draws the steering circle with a worked case; the decisive inputs are split into Tables 7.9 to 7.11; 7.12 has headings. Chapter 8: Table 8.1 separates oldvelocity_, self.velocity and new_velocity and says how a prediction becomes real; Figure 8.2 shows the probe from the side, a new kind of figure with a key; the temporary platform, the 84-unit landing test and the bot's rejection by its own presence have subsections; pseudocode comes before the flight and the other hard excerpts. State tables have five columns, with readers read from the source. Function inventories moved to C.12 and C.13 (Tables C.46 to C.49). All old anchors survive. Claims added: C153, C154, C155. Clarified from source: NewVelocityForArrow, not AvoidHazards itself, writes .arrow, and a dead bot's think presses .button2 at random to respawn. Classification counts (7: 3, 6, 11, 0, 9; 8: 3, 9, 5, 0, 7; one option each) and lineage unchanged.

**Checks**

- check_excerpts.py on Chapters 7 and 8: 12 blocks, 19 segments match, none fail.
- partition.py output identical before and after.
- function_index.py regenerated Appendix C; --check passes (364 functions).
- A script compared old and new text: no anchor lost; every number, code name and quotation of the old chapters is in the new text or C.12-C.13, apart from the version number 0.12 (kept in C.1) and one line range now given line by line. Reworded sentences were read against the old ones.
- No prose paragraph reaches 150 words (longest 118).
- C153 to C155 derived from the stored source; the arithmetic of C154 and C155 recomputed by script.
- New figures f45 and f46 and the side-view key rendered with CairoSVG; both figures also inspected in grayscale at 446 px wide. Existing figures unchanged. Both chapters rendered with pandoc and Chromium and inspected at overview size.
- make check passes. Not done: Hugo build (layouts are omitted from this ZIP), final PDF or EPUB, engine run; id's engine C source is not in the ZIP, so engine contracts are inherited, not rechecked.

**New or revised issues**

- Naming: Chapters 5 and 9 may still write 'Field's' for the program's structures (for example 'Field's client list'); the style rule is applied in Chapters 2, 3, 4, 6, 7 and 8.
- Print: no PDF was built (no LaTeX here). Wide tables (A.1, B.4, Chapters 5 to 7, Appendix C), tall Figures 6.1, 7.1 and 8.1, repeated table headers and A4 margins are for the pdf task. print_pdf.py and paperback.yaml still assume 6 × 9.
- The final audit of references should follow the chapter rewrites, which are finished. Dispositions: workflow/research/author_notes.md.

Removed or revised issues from previous receipt (one-based) — 39, 62, 63

## 72. [Audit citations and supporting material](prompts/08_editorial/references.md)

Matched all 71 author-year citations to 31 bibliography entries with a new checker and rechecked them against the retrieved originals (workflow/research/citation_audit.md). Repaired the copyright page's two missing keys with a new id Software (2012) entry, corrected one misread readme passage in Appendix A, narrowed five unsupported or overstated statements, named exact files, headings and repository dates, and settled two engine questions from id's QuakeWorld source.

**Decisions**

- QuakeC 1.01 and qcc are cited as id Software (2012), the date of the repository, because no source in hand dates their GPL release.
- No separate thematic evidence appendix: Appendices A, B and section C.2 already carry that evidence.
- No commit numbers in the book, as style.md requires; repository copies are dated there and the commits stay in sources.json.

**Checks**

- check_citations.py: 71 citations, 31 entries, 0 problems; it reported both planted errors
- SHA-256 of 26 retrieved archives equal to the recorded digests
- quotation search over the retrieved archives, misses inspected by hand
- 290 QuakeC line locators in range; numbered engine locators in Chapters 4, 7 and 8 read at commit bf4ac42
- internal links and anchors: none broken; claim homes: one stale anchor fixed (C144)
- check_excerpts.py on the edited chapters and appendices: all segments match
- function_index.py --check and make check passed; Hugo, PDF and EPUB not built

**New or revised issues**

- Chapter 1/SelectSpawnPoint (C121, review 003 F1): §1.5 now says the fallback can return the world entity; derived from the code, not run in an engine. Chapter 5 code check: with .touch_marker = world for up to five seconds after such a spawn (FrameAI's comment asserts it is never world, botai.qc 1829), what SetPath does is untraced; review 006 F9 (C131) traced BestEnemy (a blocked trace calls the world's null .zone_marker) and review 007 F8 (C133) traced UpdateGoal, which calls world.desire() at the first aware think without needing any trace: a 'NULL function' program error in id's NetQuake interpreter (derivation; the QuakeWorld interpreter makes the same check, L24). Chapter 4 §4.3 now states the UpdateGoal case (C133, follow_0041_01). Chapter 5 §5.7 now states the SetPath case (C138, follow_0044_01).
- Chapter 4 §4.3 (C131) cites id's NetQuake pr_exec.c for the NULL-function error; both id interpreters make the same check (L24); whether the trace from one unit above the map origin is blocked on dm4, dm6 or ztndm3 needs the BSPs or a run. MVDSV 0.35 does stop with 'NULL function' when a null function is called (C145); the world-waypoint cases themselves were not reproduced.
- Chapter 5 (C138): the world-waypoint trace is a derivation; both id interpreters stop on the null call (L24).
- Public entry points task: README.md calls 0.12c 'the last stable release'. No source says stable; the book says 'the last 0.12 release known'.

Removed or revised issues from previous receipt (one-based) — 14, 18, 33, 44, 51, 63

## 73. [Copyedit and verify navigation](prompts/08_editorial/continuity.md)

Read the whole manuscript in order (Appendix C: its prose and a sample of its tables), removed repeated motivation, repeated legends, project wording and undefined terms, and audited every navigational reference. All printed labels were already right. 105 anchors that disagreed with their table number or belonged to a renamed heading were renamed with their 145 links. One internal link, to the dropper section of the primer, was broken in the assembled book and the EPUB although the check passed; it is fixed and book.py now rejects that form. The Appendix B excerpt caption now says it shows parts of lines 10 and 24. The Chapter 2 compiler wording needs no change.

**Decisions**

- Table anchors follow the printed table number; figure anchors stay stable IDs.
- The definition of 0.13 is given once, in the Introduction, and each chapter's last section assumes it.

**Checks**

- make check: passes after the edits. make test: passes.
- Structural scan of weights, titles, section, figure and table numbers, captions, images, footnotes, anchors and labels: no gaps, duplicates, missing destinations or wrong labels; no footnotes are used, so there are no return links to test; every SVG is used.
- Assembled Markdown converted with pandoc: 3,678 internal links all resolve, no duplicate ids, 22 chapters in order, and every Section, Table and Figure label matches the heading at its destination.
- make epub in a scratch copy: failed before the dropper link was fixed, passes the repository's EPUB check after. epubcheck was not run.
- check_excerpts.py: every labeled excerpt matches the source. The Appendix B text listing was compared by hand with map_dm6.qc lines 10, 11 and 24.
- check_citations.py: 71 citations, 31 entries, 0 problems. function_index.py --check: clean. partition.py: totals unchanged.
- Text diff against the supplied ZIP, ignoring link targets, read to confirm that no number or finding changed.
- Not done: no Hugo render and no PDF (neither tool is installed), and no engine run.

**New or revised issues**

- Public entry points task: README.md calls 0.12c 'the last stable release'. No source says stable; the book, and now content/docs/_index.md, say 'the last 0.12 release known'.
- Navigation: the assembled Markdown and an EPUB built with pandoc were checked, but Hugo is not installed here, so the rendered site and its right-hand contents were not inspected after the anchor renames. External links to old table anchors on any already published copy would land at the top of the page.

Removed or revised issues from previous receipt (one-based) — 37, 62

## 74. [Finish the three public entry points](prompts/08_editorial/public.md)

Rewrote the three entry pages with separate jobs. README.md introduces the book to a visitor to the repository, shows the parts figure (f43) and routes readers by need, then links the code, figures, results, evidence and workflow dashboard. content/_index.md is a digital title page whose first link now opens the Introduction instead of the synopsis. content/docs/_index.md is a stand-alone catalog description built on the ledge and gap jumps, with five specific questions, the method, its limits, the reader and a starting link. The unsupported phrase 'last stable release' is gone from README.md. The rendered site was inspected with Hugo for the first time since the anchor renames, and every internal link and anchor resolves. The reading site is live, so README.md links to it first, and project.md and book.json now record it.

**Decisions**

- README.md sends a visitor to the live reading site first; the home page and synopsis send the reader to the Introduction. What We Know stays a secondary route, because it gives the findings away and calls itself optional.
- README.md says 'the last 0.12 release known' (C02), matching the Introduction.
- The synopsis answers its opening question at once, from Chapter 8. It does not name the version, the counts or the draft state; the draft notice stays on README.md and the home page only.
- The author's snapshot commands (make zip, make zip-full, make setup) left the README table. They remain in workflow/README.md, workflow/setup.md and make help.
- README.md does not claim that all evidence is in the repository, because some archives are described but not stored (workflow/code/README.md).

**Checks**

- Hugo 0.173.0, the version pinned in the deploy workflow, built the site without errors: 24 pages, one H1 each, every internal link and anchor resolves.
- make test-site and make check passed. make compare passed in a disposable copy, as README.md now offers it.
- Every relative link and anchor in README.md and the two content index pages was checked against the files.
- Home and synopsis were viewed in Chrome at 1100 px, the synopsis also at 390 px. README.md was not viewed as GitHub renders it.
- Synopsis claims were compared with the openings of Chapters 2 to 6 and 8, What We Know, the Introduction and A Final Word. The source code was not reread.
- The live home page, synopsis, Introduction and Chapter 9 each returned HTTP 200 on 23 December 2026. The companion repository could not be reached from the chat, so its link was not rechecked.

**New or revised issues**

- Navigation: external links to old table anchors on any already published copy would land at the top of the page.

Removed or revised issues from previous receipt (one-based) — 61, 62

## 75. [Red-team the complete manuscript](prompts/08_editorial/final_review.md)

Red-teamed the whole book against the 0.12c source. The answer stands; no key conclusion failed. Eight wording, findability and figure defects were recorded in workflow/research/reviews/014_final_review.md and then fixed. The megahealth trial was repeated with the same direction (22 of 456 to 37 of 451 choices), and the lineage comparison was recomputed with an identical result. The verdict is limited because dm4 and dm6 entity lists are missing and no game against people or between variants was played.

**Checks**

- Read the entry pages, Chapters 1 to 9, Appendices A and B, the bibliography and Appendix C §C.1 to §C.4 in full; Appendix C tables by script and sample.
- Rendered and viewed all 53 SVG figures in Chrome.
- check_excerpts.py on the front pages, chapters and Appendix B: every segment matches.
- partition.py: 274 counted rows, 124 hand-chosen (45%), as in Chapter 9; function_index.py --check and check_citations.py: no problems.
- waypoints.py, zone_reach.py and waypoint_library.py: Table B.3 bit counts, 77/71/29 pairs and 107 of 125 maps reproduce.
- lineage.py run on freshly downloaded id QuakeC 1.06 and 1.01: output equals the stored lineage.json.
- engine_trial.py run on MVDSV 0.35: 23 bot-only games of about a minute; new-map, shifted-map and megahealth results reproduce.
- Engine line references of Chapters 7 and 8 sampled against id's GPL source: friction, acceleration, step physics, water, droptofloor, findradius, walkmove.
- make reproduce, make compare and make test-model: pass.
- Script over all internal links: no missing anchor. Script over the function index: every name found in its linked section, matched by a family pattern, or declared in §C.1.
- make refresh and make check after the edits; acceptance tests of the eight findings.

**New or revised issues**

- Chapter 7 review 010: complete 0.13 half-step verification not completed. The engine contracts behind §7.3 to §7.8 were rechecked by review 014 against id's GPL source; the independent caller audit is still partial. No runtime test of movement.
- Review 012: Chapter 9 independent audit of every underlying call edge and behavior incomplete. The lineage comparison was recomputed by review 014 from fresh copies of id's 1.06 and 1.01 QuakeC and equals the stored record; the KTX and FBCA evidence is inherited.
- Engine source and id's QuakeC 1.06 are still not stored in the project; review 014 fetched them to check the lineage and the contracts used in Chapters 7 and 8. Engine contracts cited elsewhere (pr_exec.c, sv_main.c, pr_edict.c) were not rechecked there.
- Final review (014): Appendix A, the KTX paragraphs and the 0.13 sections were read for consistency but not traced again to their sources. The site and print builds were not rendered (no Hugo or LaTeX here); figures were rendered one by one from their SVG files.
- What decides the remaining uncertainty is evidence, not text: dm4 and dm6 entity lists from Jason's own BSP files, and games between variants or against people.

Removed or revised issues from previous receipt (one-based) — 50, 51, 54

## 76. [Set the edition metadata](prompts/09_publication/metadata.md)

Set every edition field that is confirmed. Title, subtitle, author, website, repository and the copyright page stand unchanged on Jason's note "no change, i'm happy". book.json now carries the rights wording from the copyright page and the live website as identifier. The date and version were not supplied, so both stay empty and ready stays false. The package task now asks for them before make downloads.

**Decisions**

- Read Jason's note "no change, i'm happy" (23 December 2026) as keeping the existing title, byline, biography, URLs and copyright page. It states no date, version or cover.
- Rights wording in book.json condenses the copyright page: Copyright © 2026 Jason Brownlee, code excerpts excluded. No licence is granted for the text and none was added to the repository; the stored code keeps the terms in workflow/code/README.md. Reversible if Jason chooses a licence.
- Identifier is the live website URL. No DOI or ISBN.
- Draft notices stay on the README and home page until the package task.

**Checks**

- Website home, copyright page, author page and jasonbrownlee.me returned 200 on 23 December 2026; git ls-remote showed the repository public with one branch (main) and no tags. The repository's web page was refused from this environment.
- Compared title, subtitle, author, website and repository in book.json with README, both landings, copyright page, author page and hugo.toml: no conflicts.
- make check passed. make epub built, and its package metadata and title page show the title, author, rights and identifier, with Working draft as the date. EPUBCheck, the PDF and the Hugo site were not run.

**New or revised issues**

- Edition: the publication date and version tag are not supplied; book.json keeps both empty and ready false, and make downloads and make tag stop until they are filled. The cover is optional and absent.
- Licensing: rights wording settled and no repository licence added (metadata task). Remaining limits: Field's 2007 grant names no GPL version and does not cover KasCam or Zoid's CTF and hook code stored in workflow/code/0.12c/; id's GPL release of the NetQuake QuakeC is 1.01, and 1.06 carries no licence, while Field's files include 1.06-only lines.

Removed or revised issues from previous receipt (one-based) — 1

## 77. [Proof the reflowable EPUB](prompts/09_publication/ebook.md)

EPUB proof. Fixed the build failure on current Pandoc (null highlight-style, in ebook.yaml and paperback.yaml) and, for the EPUB, squeezed table columns, unbroken long URLs, a wide Chapter 6 equation and uncapped figure height. Built on Pandoc 3.1.3 and 3.9; EPUBCheck 5.2.1 reports no errors or warnings on both.

**Decisions**

- Figure text on phones: most figures are 720 units wide, so labels render at about 6.5-8 px on a 360-390 px screen and need zooming. Accept this for the first edition, or queue a redraw for narrow screens.

**Checks**

- make epub and make epubcheck on Pandoc 3.1.3 and 3.9: built; EPUBCheck 5.2.1 under EPUB 3.3 rules, no messages. The original error was reproduced on 3.9.
- Package and reading order: check_epub.py spine and internal-destination checks passed; title page, copyright, contents, then manuscript order. No cover is configured. The book has no footnotes, so no note return links.
- Chromium at 360 and 390 px: no page scrolls sideways and no image is broken or lacks alt text; bibliography, title page, sample tables, figure, code and equation inspected by screenshot.
- epub.js 0.3.93 paginated in Chromium at 390 px, on the final build: all 201 contents entries displayed without error; contents, a figure, Table B.2 and the equation inspected.
- check_excerpts.py on Chapter 6 (25 segments match) and make check passed.
- Paperback: the TeX source was generated; the only content difference is the equation (plus line-numbered heading IDs). No PDF built. Hugo not available, so the changed equation was not rendered on the site.

**New or revised issues**

- EPUB reader behavior untested: Apple Books, Kindle conversion, Kobo, Thorium and physical devices; dark mode, user font size and family, figure zoom, page breaks around tall figures and long tables, and external links.
- EPUB figures: labels in most figures render at about 6.5-8 px on a phone-width screen (ebook proof); see that receipt's decision.
- EPUB tables: at 360 px, 13 short words in table cells still wrap mid-word (21 before the proof); 3 at 390 px and 1 at 600 px.

## 78. [Proof the linked PDF](prompts/09_publication/pdf.md)

The linked PDF builds and is A4. The build stopped because layout.lua rewrote SVG paths only for numbered figures, so the eight unnumbered drawings reached XeLaTeX as undefined \includesvg commands. All drawings now use the converted PDFs. The page is 8.27 x 11.69 in with a 1 in gutter, 0.9 in outer margin and 11 pt text, 346 pages. KDP asks for a 0.625 in gutter at that length. Table widths, title placement, code wrapping and missing glyphs were fixed in the shared print source, and two small manuscript notes were corrected.

**Decisions**

- Gutter 1 in: more than KDP's minimum at any length it accepts, so a change in page count cannot break it.
- Drawings do not float. Titles, short excerpts and bibliography entries are kept with what follows, at the cost of some short pages.
- Code wider than the page wraps after a mark that the PDF's copyright page explains; no excerpt text was changed.
- print_pdf.py now measures page size, KDP page limits, gutter and outer margins on the rendered pages.

**Checks**

- Reproduced the failure in notes.txt, then built with Pandoc 3.9 and with 3.1.3 (TeX Live 2023): 346 pages, no overfull boxes, missing characters or LaTeX warnings.
- All pages inspected as rendered sheets, in grayscale, with A.1, B.4, Chapters 5 to 7 and Appendix C first. Layout edits after pages 1 to 216 were viewed changed the text of page 8 and the bibliography only (page text compared).
- 174 tables: each has the source's row count and a header that repeats after a page break. 2,063 internal links resolve; 200 bookmarks. All fonts embedded. The book has no footnotes.
- make paperback passes; its new size and margin tests were shown to fail on ink in the gutter, ink at the outer edge and 6 x 9 pages.
- EPUB rebuilt and compared with one from the original ZIP: only the two edited notes and the time stamp differ. EPUBCheck not run, no reader app used.
- make check, make test, check_excerpts.py (Chapter 7, Appendix B), function_index.py --check and partition.py pass. Hugo site not built (layouts omitted, no Hugo here).

**New or revised issues**

- Print: the A4 PDF (346 pages) was read as rendered pages on screen, not on paper; no KDP previewer, physical proof or cover exists. Residual risks: about 25 pages end short because figures, excerpts and table openings are kept whole; a few long names break inside narrow table columns without a hyphen; code wider than the page wraps after a mark; three addresses in the bibliography break across lines, so they must be retyped with care; gray shades were judged on screen. Built here with TeX Live 2023, not Jason's TeX Live 2024.

Removed or revised issues from previous receipt (one-based) — 60

## 79. [Prepare the release files and download links](prompts/09_publication/package.md)

Set the edition to v1.0, dated 24 December 2026, with ready true. make downloads built and staged static/downloads/manuscript.pdf (346 pages) and static/downloads/ebook.epub. README.md and the Hugo home link to both, state the version and date in place of the draft notices, and give a citation. The copyright page gained one line with the version and date, so the PDF and EPUB carry it too; its 2026 already matches the date. No print interior is in the downloads. Nothing was published.

**Decisions**

- Read "todays date" as 24 December 2026.
- Reader pages write Version 1.0; book.json and the future tag write v1.0.
- Added one version line to the copyright page, which Jason had approved unchanged, because it is the only place where the PDF and EPUB can state the version.

**Checks**

- make downloads with Pandoc 3.9 and XeLaTeX: no overfull boxes, missing characters or undefined references. Two font-shape substitution warnings for the monospaced font remain.
- SHA-256 manuscript.pdf a055de41bb8d994d21b105f9d7db9caa5ab0475a54a0f17dc8305d08cbbc1c61; ebook.epub 4c2c07c9230127acc7e9faad54aabe89eba6c587d3c77d96b00b0b01f1753b87.
- PDF compared page by page (text and half-scale rendering) with the build from the pdf task: 346 pages in both, and only the title and copyright pages differ. 2,063 internal links resolve, 200 bookmarks, all fonts embedded.
- EPUBCheck 5.2.1: no errors or warnings. Package date 2026-12-24; no reader app used.
- Hugo 0.173.0 with the layouts from the initial project ZIP: the site builds, both files are served at the linked paths from a local server with the same hashes, and the home and copyright pages were inspected in Chrome. The current local layouts were not supplied.
- Every relative link in README.md resolves to a file. No draft or coming-soon wording remains in the public pages.
- make refresh, make check, make test, check_citations.py and function_index.py --check pass.

**New or revised issues**

- Edition: v1.0, 24 December 2026, is set and both reader files are staged in static/downloads/. They must not be rebuilt without a new proof, because a rebuild changes their bytes. The cover is optional and absent.

Removed or revised issues from previous receipt (one-based) — 1

## 80. [Add the cover to the website and the EPUB](prompts/extra/extra_0080.md)

Added Jason's cover to the website and the EPUB. content/_index.md shows static/cover_small.jpg, a 280 x 448 copy. book.json names static/HowTheFrogbotWorksKindle.jpg as the cover, and static/downloads/ebook.epub was rebuilt with it. The PDF and the text of the book are unchanged.

**Decisions**

- The cover goes in the EPUB and on the website only (Jason, 24 December 2026: "just the epub", "and website"). README.md, the PDF and the print interior carry none.
- The update leaves out the full-size image, because Jason already has it at the configured path.

**Checks**

- make epub with Pandoc 3.9, then EPUBCheck 5.2.1: no errors or warnings. Compared with the previous EPUB file by file: only the cover image, the cover page, their package and navigation entries and the time stamp differ. No reader app used.
- SHA-256 ebook.epub b16c29a9a0493f6d4a63fa1ad6cfcc0a0a578b07f58cd9b90bf5e28891405983; manuscript.pdf unchanged at a055de41bb8d994d21b105f9d7db9caa5ab0475a54a0f17dc8305d08cbbc1c61.
- Hugo 0.173.0 with the layouts from the initial project ZIP: the site builds and the landing page was inspected in Chrome at 1000 px. The cover page of the EPUB was inspected in Chrome.
- make refresh and make check pass.

**New or revised issues**

- Edition: v1.0, 24 December 2026, is set and both reader files are staged in static/downloads/. They must not be rebuilt without a new proof, because a rebuild changes their bytes. The EPUB cover shows the Quake logo on the soldier's armor and writes "How The", where the title elsewhere is "How the"; both are for Jason to judge before publication.

Removed or revised issues from previous receipt (one-based) — 1

## 81. [Verify the proposed release independently](prompts/09_publication/release_review.md)

Independent release review (workflow/research/reviews/015_release_review.md). The PDF and EPUB match the source, the metadata and each other, and need no rebuild. The same files are already pushed and served live as v1.0, but no tag exists. Repaired make test, which had failed since the cover was configured. No manuscript, layout or download file changed.

**Decisions**

- Left static/downloads/ untouched, so the reviewed bytes stay the released bytes.
- Left the two unlinked artwork originals in static/ for Jason to decide; nothing depends on them.
- Reworded the release task to start from the live, untagged edition.

**Checks**

- Compared the project with the public main branch at 6d214fc: identical except the ignored dev/.
- Compared a Hugo 0.173.0 build with the live site: identical, including both downloads.
- Rebuilt the PDF: same text, 346 pages and outline as the release; every link target in the released PDF resolves.
- EPUBCheck on the released EPUB: no errors or warnings. Its text matches a rebuild except for the style of vector letters.
- Checked every internal link and asset on 24 site pages, and the external links.
- Rendered sample web and EPUB pages in Chrome and scanned all PDF pages as thumbnails.
- make check, make test-site, make compare, partition.py, check_excerpts.py, check_citations.py and function_index.py --check passed; make test failed, was repaired and passed.

**New or revised issues**

- Edition: v1.0, 24 December 2026, is live and pushed (main at 6d214fc) but not tagged. Do not rebuild the files in static/downloads/ without a new proof, because a rebuild changes their bytes. The EPUB cover shows the Quake logo on the soldier's armor and writes "How The", where the title elsewhere is "How the"; both are for Jason to judge.
- Artwork: static/QuakeCharacter.png and static/HowTheFrogbotWorksKindle.png are served publicly but not linked; Jason may move them out of static/ (review 015, finding 3).

Removed or revised issues from previous receipt (one-based) — 1

