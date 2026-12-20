# Correct where QuakeWorld starts the bot system

## Attach or paste

- The current build/project.zip, including workflow/.
- No extra files. The chapters, records and review 002 are in the project ZIP; the engine files are at raw.githubusercontent.com/id-Software/Quake/bf4ac424ce754894ac8f1dae6a3981954bc9852d/QW/server/sv_init.c and sv_phys.c, which the model can fetch.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names follow_0024_01. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Correct where QuakeWorld starts the bot system.
Apply review 002 R1 and R2 (workflow/research/reviews/002_recheck_chapter_01.md). id's QuakeWorld SV_SpawnServer runs StartFrame before ED_LoadFromFile (sv_init.c 384-387), so in QuakeWorld InitParameters runs before the map's entities spawn, counts exactly the 32 client slots (capped to 24) and creates dropper, and worldspawn's dropper.think = InitFrogbots works as in NetQuake. Correct, as one canonical treatment: Chapter 1 §1.2 paragraph 2 (InitFrogbots is dropper's think in both builds, 0.2 s after worldspawn; the QW count is the 32 client slots before the map exists; 24 is the most players with which a bot can still be added, and a human joining a full server displaces the newest bot), Table 1.1's InitFrogbots row, §1.9's InitParameters clause ('before the map's entities spawn' in both builds), Chapter 2 §2.1's sentence that assumes the map spawns before the first frame, claims C48 (basis sv_init.c 337-387, sv_phys.c SV_RunThink; status code reading of engine source, not run) and C32, classification.md's Chapter 1 InitParameters rationale and value wording (class and counts unchanged), and a new dated correction note in example.md for beat 1. Keep L23's limit that the 1998 servers may differ. Deliver whole changed chapter files in the update package.

Finish when no page or record says the world entity carries InitFrogbots or that the QW count includes map entities; C48 cites sv_init.c 384-387; check_excerpts.py still passes for chapters 1 and 2.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
