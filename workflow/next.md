# Repair the skill table and smaller statements in Chapter 1

## Attach or paste

- The current build/project.zip, including workflow/.
- No extra files. The source, the review and the chapter are in the project ZIP.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names follow_0020_02. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Repair the skill table and smaller statements in Chapter 1.
Apply findings F6-F8 of workflow/research/reviews/001_code_check_chapter_01.md to content/docs/01-one-server-frame.md. F6: in Table 1.3, .lookahead_time is read by EvalGoal and EvalPath (chapters 4 and 5) and .prediction_error by EvalGoal (chapter 4); correct C34's basis. F7: replace the SelectSpawnPoint fallback parenthesis in §1.5 with an accurate clause (Field never resets the global totalspots; unreachable with fewer players than spots). F8: correct ResetItems in §1.6 (clears .enemy, clears a client .look_object, forces a goal refresh only for members whose enemy was the dead player), add .old_linked_marker and .linked_marker_time to the first-think reset in §1.7, say LocateMarker repeats on each think until a touch in §1.4, change the Figure 1.2 caption to say the position of FrogbotPostPhysics is read from id's engine source in §1.4, and add pre_game (match mode) to Table 1.4's server-option row.

Finish when F6-F8 acceptance tests in review 001 pass and make finish passes.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
