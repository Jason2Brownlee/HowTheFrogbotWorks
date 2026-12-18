# Book workshop

**[Next chat](next.md)** · [Where we are](status.md) · [A new idea](ad_hoc.md) · [First use](start_here.md) · [Hugo and Git setup](setup.md)

Open **Next chat**. Read the attachment bullets. Copy the single block into a fresh chat with the current ZIP. There is no task number to type.

| Open | What you get |
|---|---|
| [Status](status.md) | Current question, open issues and most recent work. |
| [Plan](plan.md) | The route to publication, with a link to every remaining prompt. |
| [New idea](ad_hoc.md) | A separate investigation that preserves the current task. |
| [History](history.md) | Findings, decisions, checks and exact completed prompts. |
| [Project](project.md) | Live instructions and scope for this book. |
| [Project instructions](project_instructions.txt) | One-time instructions for the chat project. |
| [Working agreement](instructions.md) | How to review, challenge and edit the book. |
| [Style](style.md) | Voice, mathematical argument, illustrations, notes, references and numbering. |
| [Research](research/README.md) | Project type, admission rules and provenance. |
| [Sources](research/sources.md) · [Claims](research/claims.md) | The evidence and where it appears. |
| [Models](models/README.md) | Code, configuration, recorded evidence and reproduction. |
| [Publication](publication/README.md) | Hugo, EPUB, PDF, print and release procedure. |
| [Commands](commands.txt) | Quiet Make targets from the repository root. |
| [Handoff procedure](operator.md) | Instructions for the model maintaining this repository. |

## First project ZIP

Open [Hugo and Git setup](setup.md) or run `make setup`. The instructions use this book’s project name and proposed remote. The ZIP includes a working site structure. No extra theme installation or Hugo scaffolding is required.

## Ordinary use

1. Download the returned update. With the file in your Downloads folder, run `make apply`. Use `make inspect` first for an inventory. Pass `UPDATE="/path/to/file.zip"` if your browser changed the name.
2. Apply only the small public edits shown in the answer. Bulk replacements and project records are already in the update. Read the result with `make serve`. Adjust the text freely.
3. Run `make zip`. Attach the freshly made `build/project.zip` to a new chat. Copy [the current block](next.md). On a Mac, `make prompt | pbcopy` copies only the prompt. Use `make next` to see the attachment list.

No workflow files need to be edited by the author. The next chat assumes you accepted or adjusted the preceding edits. A warning about a different manual edit is informational. Trust the actual file. If an update conflicts with a changed local file, keep the newer work and use [a separate task](ad_hoc.md) to reconcile against a fresh snapshot. Include the conflicting update as a separate attachment clearly identified as a proposed change. Never unpack an update on top of the working tree.

## Machine files

The [pending queue](plan.json), [brief](research/brief.json), [claims](research/claims.json), [sources](research/sources.json), [edition metadata](publication/book.json) and [append-only receipts](log.jsonl) are data. The [current state](status.json) and readable pages are generated. A completed task’s prompt stays at its original path. The same file can be reached from history. Only future prompts can change. The [tools](tools/) live here so the ZIP can carry its own handoff procedure.

`make zip` prepares `build/project.zip` for the current task. The initial project includes all Hugo files. Routine reviews omit `layouts/` and retain `hugo.toml`, the manuscript, evidence, code, optional covers and staged reader downloads. The public entry page task and the release review automatically include layouts. For a separate site question use `make zip-full` and attach `build/project_full.zip`. Update packs made from routine reviews leave the local layouts untouched.

Both archive targets include untracked work and hidden configuration. They exclude build output, Hugo caches and public output, Git internals, virtual environments, editor debris, .env files and `workflow/private/`. Keep private material outside the project or in that excluded directory. Do not keep unrelated downloads inside the project. The working ZIP is intended for your chat. If a source check fails, the snapshot is still written so a new chat can investigate the defect. Use `make check` for a strict check.
