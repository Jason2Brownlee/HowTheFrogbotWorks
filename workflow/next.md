# Repair the joining and loading account in Chapter 1

## Attach or paste

- The current build/project.zip, including workflow/.
- No extra files. The source, the review and the chapter are in the project ZIP.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names follow_0020_01. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Repair the joining and loading account in Chapter 1.
Apply findings F1-F5 of workflow/research/reviews/001_code_check_chapter_01.md to content/docs/01-one-server-frame.md and its records. F1: §1.2 and Table 1.1 say that in QuakeWorld worldspawn schedules InitFrogbots on the world entity (dropper does not exist until the first StartFrame); NetQuake uses the helper entity dropper (C48 stays inferred for the engine side). F2: §1.2 gives the pool size for both builds (NetQuake: the server's player limit, counted at worldspawn; QuakeWorld: always 24, because InitParameters counts every in-use entity on the first frame and caps at 24, botimp.qc 104-121), and Table 1.4 plus classification.md Chapter 1 gain a tuned-constant row for the cap (counts become tuned 9). F3: §1.3 says LoadFrogbot runs at the start of every level until it has read back any saved bots, and that AddBot refuses humans meanwhile. F4: §1.7 (and §1.2 if needed) names the route ImpulseCommands -> AddBots -> AddBot, the admin check and, for an unnamed bot, the AddRandomBot/SpawnBot .bot-profile console round trip, in one or two sentences. F5: §1.9 gets one sentence on RemoveBot and its three callers, and the §1.6 life-cycle sketch gets a RemoveBot edge back to the pool. Keep each addition within the stopping rule; update claims C32, C33 and C48 and example.md beat 1 if wording changes.

Finish when F1-F5 acceptance tests in review 001 pass, check_excerpts.py and make finish pass, and classification.md Chapter 1 counts match Table 1.4.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
