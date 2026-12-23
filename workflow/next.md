# Set the edition metadata

## Attach or paste

- The current build/project.zip, including workflow/.
- Confirm the publication date, rights wording, release tag and any changed byline or URLs. A short note is enough.
- Optional cover JPEG or PNG, confirmed identifiers and approved author bio if absent.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/context.md and only the task-specific material below. Confirm that workflow/next.md names metadata. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Set the edition metadata.
Confirm exact title, subtitle, author, ISO date, rights wording, identifier, website, repository, release version and optional cover. Use workflow/publication/book.json as the edition record. Reconcile front matter, byline, copyright, author biography, citations, URLs, Hugo and both landings. Use a confirmed stable website as identifier if appropriate. Never invent a date, DOI, ISBN, permission or biography. Keep ready false for missing items and obtain missing confirmations in this chat where possible. The copyright page (00-copyright.md) and author page exist; settle the final rights wording for the text and the repository's licence there.

Finish when the edition is internally consistent and ready is true only with confirmed values.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip with every edit in it, small reader edits included. Ask for a manual change only when make apply cannot make it, and say why. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
