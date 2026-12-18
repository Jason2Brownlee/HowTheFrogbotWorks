# Verify the published edition

## Attach or paste

- The current build/project.zip, including workflow/.
- Supply the live book URL and tag or commit link, or paste the local and remote verification output from the release procedure. Include deployment errors if any.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names verify_release. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Verify the published edition.
Verify the live edition, tag target, download URLs, file hashes and correct version against the supplied evidence or accessible public pages. Record the exact released commit and residual limitations. If publication is incomplete, queue the smallest remaining check. Later administrative receipts may follow the edition commit. Never move the tag to include them.

Finish when the evidence supports a published edition or a specific follow-up remains queued.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
