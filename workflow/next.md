# Prepare the release files and download links

## Attach or paste

- The current build/project.zip, including workflow/.
- State the publication date and the version tag, such as v1.0, unless workflow/publication/book.json already has them. make downloads stops until both are filled and ready is true.
- If built on your machine, run make downloads before make zip. Both editions then travel inside the project ZIP.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/context.md and only the task-specific material below. Confirm that workflow/next.md names package. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Prepare the release files and download links.
First fill the date and version in workflow/publication/book.json from my note, set ready true and check the year on the copyright page against the date. Use make downloads to stage the two final reader files. Link the actual artifacts from the README and Hugo home. Replace draft notices with confirmed edition and citation details. Leave an optional print interior out of the reader downloads. Do not publish anything externally. If building locally, keep the generated files in my working copy and include them in make zip.

Finish when both downloads exist at the linked paths and the public pages identify the correct edition.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip with every edit in it, small reader edits included. Ask for a manual change only when make apply cannot make it, and say why. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
