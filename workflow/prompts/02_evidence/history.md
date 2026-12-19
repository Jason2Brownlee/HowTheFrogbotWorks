# Write the release history appendix

## Attach or paste

- The current build/project.zip, including workflow/.
- No attachment is needed: the chat can retrieve the archives and .txt files from raw.githubusercontent.com/Jason2Brownlee/QuakeBotArchive (commit 8113130 or later). Attach any readme or announcement you hold that is not in the archive.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names history. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Write the release history appendix.
Write a finished appendix with a compact table of releases (version, archive file, date, source included, headline changes) and short notes on design changes that Field's readmes describe. Base every entry on primary files: the release archives and readme .txt files listed in Jason's Quake Bot Archive bin/ and bin/frogbot/ (https://github.com/Jason2Brownlee/QuakeBotArchive, the definitive listing of available Frogbot files; the lineage task recorded the listing at commit 8113130 in sources L10), the stored 0.12c and 0.13 readmes, and dated announcements. Use Brownlee's essay (L01) only as Jason's notes on what is known and where to look; never cite it or attribute a fact to it. Where a fact rests only on the essay, find its primary source or leave it out. Resolve the duration conflict (seed notes 'about 6 months', essay 'about one year') by stating dated primary facts. Do not diff releases. Re-base claims C01, C02, C03 and C06 on primary sources or narrow them. Add the bibliography entries the appendix needs.

Finish when the appendix gives a reader a correct, sourced timeline and the duration conflict is resolved in the records.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
