# Inventory the releases and source code

## Attach or paste

- The current build/project.zip, including workflow/.
- frogbot012c.zip (0.12c, Oct 1998) exactly as you hold it, with a one-line note on where the copy came from.
- frogbot013.zip (0.13 test, Apr 1999) and, if you have them, frogbot012b.zip, frogphys00.zip and frogphys001.zip, each with its origin.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names search. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Inventory the releases and source code.
Inspect the supplied Frogbot archives. For each, record the file list, sizes, SHA-256 digests, readme and srcnotes.txt contents relevant to building and licensing, and any GPL or permission text, in sources.json and a new workflow/research/code_inventory.md. If redistribution is permitted, copy the plain-text QuakeC source and build files of 0.12c (and 0.13 if supplied) into workflow/code/<release>/ unchanged, excluding binaries. For 0.12c, count lines per .qc file and list every function with a one-line provisional role read from its body. Identify the entry points the engine calls each frame and on connect or spawn, and how control reaches the bot's thinking and movement. Diff 0.12c against 0.13 at file and function level and either confirm the anchor release or queue the decision. Record which releases have no source. Write no chapters. Apply the boundary in workflow/research/boundary.md: for each 0.12c function also record whether it is on the per-frame path of a bot on dm4, dm6 or ztndm3, whether it is compiled only under QUAKE, QUAKEWORLD or MANUAL, and whether it belongs to the third-party code (KasCam, CTF, hook, observer). Run the A1 test: diff the frame-path functions named in project.md A1 between 0.12c and 0.13 and record whether they differ materially. Record the provenance of each archive.

Finish when every 0.12c source file and function has an inventory row with path, build and third-party flags, the source is stored in the ZIP or the reason it cannot be is recorded, and the A1 diff result is recorded.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
