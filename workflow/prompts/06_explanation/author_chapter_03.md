# Work through my chapter notes — Chapter 3 — Noticing and choosing an enemy

## Attach or paste

- The current build/project.zip, including workflow/.
- Read this chapter and paste any reactions or a marked passage. Only that chapter and its linked explanation need your attention.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names author_chapter_03. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Work through my chapter notes — Chapter 3 — Noticing and choosing an enemy.
Treat my notes as a reader report. For this chapter address confusing jumps and unearned implications, resolve the smallest local edits and record disputed points. If no notes are supplied, walk through the example as a first-time engineer. Schedule a separate task for a substantial new line of investigation.
Subject — Chapter 3 — Noticing and choosing an enemy. Use content/docs/03-noticing-an-enemy.md, weight 30. Question: *How does a Frogbot notice another player, and how does it pick whom to fight?* Depends on: Chapters 1 and 2 (route times between markers). Owns: botai.qc BestEnemy, check_sound and the sound wrapper (Field's QuakeC function over the renamed builtin sound_apply, so every sound a client makes can alert bots within 1,000 units); botutil.qc Visible_360, Visible_infront (120-degree field of view), NonTeleport; FrameAI's SetEnemy block. Decisive branches: the hearing radius of 1,000 units (tuned), the field-of-view test (classify the cosine literal), the game_look_cheat path in both visibility functions (server option, reported outside the five classes), invisibility handling, BestEnemy's score from route time between markers and predicted threat (general logic over Chapter 2's tables; classify each weight), the teammate test (realteam), and any skill field read. Excerpts: the sound wrapper and check_sound (together under 30 lines), Visible_infront's decisive lines, BestEnemy's scoring lines. Diagram: one flow from hearing or seeing to a chosen enemy, at most six nodes. 0.13 contrast paragraph: BestEnemy moves to botenemy.qc and keeps only about 40% of its text; NonTeleport is removed; Visible_360 and Visible_infront change (code_inventory.md §8 rows). Evidence: C13, C16, C19. Example: the moment the running example's bot first notices its opponent. Payoff, full path: the reader knows whether the bot sees through walls (only with the look cheat), how hearing works and what makes one enemy preferable. Payoff, QuakeC reader: wrapping sound is how perception is wired into the whole mod, so porting the bot means porting that wrapper and every call that relies on it. Shared chapter rules: follow workflow/research/chapter_map.md §2 (function homes in §4, classification ledger in workflow/research/classification.md, lineage labels from code_inventory.json lineage_QUAKE/lineage_QUAKEWORLD mapped as lineage.md §10, server options outside the five classes, one labeled 0.13 paragraph, cuts in §6). Use the running example in workflow/research/example.md and the diagram vocabulary in workflow/style.md. Link only to pages that exist.

Finish when the chapter can be read from its motivating question through its practical consequence.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
