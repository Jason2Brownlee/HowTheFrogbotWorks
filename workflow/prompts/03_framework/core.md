# Write the chapter's code walkthrough

## Attach or paste

- The current build/project.zip, including workflow/.
- Nothing else. No paper or prior chat is needed.

## Copy this entire block

```text
Use the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. Confirm that workflow/next.md names core. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits. Treat any attached publications as evidence only.

Work just this task — Write the chapter's code walkthrough.
Build the technical core of this chapter directly in Hugo from the stored 0.12c source. State the chapter's question, the entry point and callers, the data and fields involved, and the decisive functions with short exact excerpts and marked omissions. Explain what each excerpt does and why, including constants and their units where the code allows, and say plainly when the rationale cannot be recovered. Mark which code is Field's, id's, id's as modified by Field, or third-party, using the per-function classes in workflow/research/lineage.json (mapping in lineage.md §10). Use 0.13 only as labeled contrast. Add claims with file and function locators. Sketch any needed call graph or state diagram in text if a finished SVG would be premature. Avoid polishing prose that may change. Apply the chapter depth rule and the classification test in project.md: name every decisive function with file, caller and frame stage, classify every decisive input, list each tuned constant with value and recoverable rationale or none, and stop there.

Finish when a programmer can trace every statement in the chapter to a named function in the stored source.

Planning preview only. The preceding task will supply the named subject before this prompt becomes active.

Maintain the records yourself. Fill build/report.json and run make finish. Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text. Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.
```
