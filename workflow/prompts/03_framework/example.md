# Fix a running example and the diagram vocabulary

## Attach or paste

- The current build/project.zip, including workflow/.
- Nothing else. No paper or prior chat is needed.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names example. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Fix a running example and the diagram vocabulary.
Choose one of the three supported maps (dm4, dm6 or ztndm3) and one short scenario, such as a bot spawning, noticing an enemy, changing goal, routing over at least one JUMP_LEDGE or other described link, choosing a weapon and firing, that reaches the decisive branch of every chapter in workflow/research/chapter_map.md §5. dm6 has the most link descriptions and the special-cased door, so it is the strongest candidate, but justify the choice against dm4 and ztndm3. Give each chapter its slice of the trace. Trace it through the stored 0.12c code by function and record the trace, the assumptions and any variants in workflow/research/example.md. Refine the visual roles in the style guide once and draw a legend SVG under static/figures/ showing function, id code, engine boundary, data, decision, call and data-flow arrows. Render and inspect it. Later chapters must reuse these shapes and colors without drift. Add a visual role for third-party code if any figure will need it.

Finish when later chapters can reuse the same scenario, names and diagram vocabulary without silent drift.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
