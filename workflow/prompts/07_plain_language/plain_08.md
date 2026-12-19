# Write the short route through this chapter — Chapter 8 — Avoiding ledges, gaps and lava

## Attach or paste

- The current build/project.zip, including workflow/.
- Nothing else. No paper or prior chat is needed.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names plain_08. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Write the short route through this chapter — Chapter 8 — Avoiding ledges, gaps and lava.
Give the chapter an italic opening question followed immediately by one plain paragraph that previews the actual answer and its key condition. Finish with exactly “## What this means in practice {#practical-meaning}”. Explain what the reader can now decide, where it breaks and what to try. Use no notation in this short route. Add a brief grounding passage only at a real conceptual jump.
Subject — Chapter 8 — Avoiding ledges, gaps and lava. Use content/docs/08-avoiding-hazards.md, weight 80. Question: *How does the bot avoid falling, and when does it decide to jump?* Depends on: Chapters 5 and 7. Runs inside FrameAI's pre-physics pass, after VelocityForArrow and before the engine moves the bot, so this chapter settles the inputs the engine finally receives this frame. Owns: botthink.qc AvoidHazards, NewVelocityForArrow (arrow change plus a 0.15 s hold), AvoidEdge, RunAlongEdge; botutil.qc CanJumpOver (jump arc in 32-unit steps), TestTopBlock, TestBottomBlock, FallSpot (droptofloor on a helper entity); FrameAI's Remove_Obstacles and Restore_Obstacles blocks (other clients made non-solid for the prediction, botai.qc from lines 1673 and 1780). Decisive branches: the JUMP_LEDGE link flag that presses jump (map data), the predicted landing from velocity and 0.000625 = 0.5 / sv_gravity (derived; CheckParameters forces sv_gravity to 800, C93), fall-depth and step thresholds (classify each), the arrow_time and arrow_time2 holds (tuned), the lava-cheat path in AvoidEdge (server option), SHORT_HAZARD and HIGH_ENOUGH descriptions if read here (map data). Excerpts: AvoidHazards's JUMP_LEDGE branch and prediction lines, CanJumpOver's step loop, AvoidEdge. Diagram: AvoidHazards as a decision diagram (predict, fall?, jump ledge, avoid edge, run along edge, jump over), at most eight nodes. 0.13 contrast paragraph: AvoidHazards doubles in bothazd.qc with new hazard prediction, RunAlongEdge and FallSpot are removed, and JUMP_LEDGE implies NO_DODGE. Evidence: boundary.md §2 (JUMP_LEDGE example), C12. Example: the running example's jump. Payoff, full path: the reader can tell which jumps are written into the map and which the bot works out by simulating a jump arc. Payoff, QuakeC reader: where to fix a bot that falls off a ledge, and the cost of the traces in a frame. Shared chapter rules: follow workflow/research/chapter_map.md §2 (function homes in §4, classification ledger in workflow/research/classification.md, lineage labels from code_inventory.json lineage_QUAKE/lineage_QUAKEWORLD mapped as lineage.md §10, server options outside the five classes, one labeled 0.13 paragraph, cuts in §6). Use the running example in workflow/research/example.md and the diagram vocabulary in workflow/style.md. Link only to pages that exist.

Finish when the opening and ending read alone as a useful, accurate explanation.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
