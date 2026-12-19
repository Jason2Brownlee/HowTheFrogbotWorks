# Separate Field's code from id's QuakeC

## Attach or paste

- The current build/project.zip, including workflow/.
- The id Software QuakeC 1.06 source you hold, with its file name and where it came from (your QuakeCGPL repository on GitHub, if that is where it lives).
- The QuakeWorld QuakeC (qwprogs) source if you hold it, with its origin. If you do not, say so and the chat will use the copy in id Software's GPL QuakeWorld release if it can retrieve it.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names lineage. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Separate Field's code from id's QuakeC.
Resolve the preprocessor for each shipped build of the stored 0.12c source (QUAKE and QUAKEWORLD; ignore MANUAL). Diff the QUAKE build against id Software's QuakeC 1.06 progs and the QUAKEWORLD build against id's QuakeWorld progs. Classify each file and each function on the frame path as unchanged, modified, replaced, new or third-party (KasCam, Zoid's CTF and hook, observer code, or other credited sources in readme.txt), and summarize in workflow/research/lineage.md with the method and tool used. Start from the function rows and third-party markers in workflow/research/code_inventory.json, and treat Field's builtin wrappers (sound, remove, sprint, bprint, stuffcmd) as his code. Measure, rather than infer from filenames, how much of the frame path is Field's. Store the base source under workflow/code/ only if its license permits. Record claims with exact file and function locators. Do not write chapters; note where the lineage table should live.

Finish when every frame-path function in both builds has a lineage class backed by a diff, and the base of each build is identified or the ambiguity is stated precisely.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
