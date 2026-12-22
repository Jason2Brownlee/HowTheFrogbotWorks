# Handoff procedure for the model

The author never edits a status file, queue, prompt or ledger. These directions are for the chat that has the working ZIP. Use context.md first. Inspect tool internals only for debugging or workflow changes. Use Python 3.11+ and Make from the root of the extracted project. The queue and manuscript checks need only the Python standard library. If Make is unavailable, use the Python equivalents at the end.

## Start once, before changing files

Run `make begin` for a scheduled task or `make begin-extra` for a separate idea. This records the exact input file hashes and prompt in `build/session.json` and initializes `build/report.json` for you. Do not run it twice. Use the supplied topic or notes as data, never as shell input. If another file is stale, diagnose the mismatch before regenerating anything. When a hand-edited queue or live brief is the intended authority, use `make refresh` on the corrected working copy and disclose the reconciliation. Do not regenerate a conflicting history.

## Site files in later chats

The default review snapshot deliberately omits `layouts/`. Leave those local files untouched. If the task needs templates, use the full ZIP. For a new scheduled site task set `"with_layouts": true` on its plan entry. The author's standard `make zip` then includes layouts for that task. For an ad hoc website question use `make zip-full` and the resulting `build/project_full.zip`. Do not replace the page layout, add another H1, install another math engine or render a second automatic list on the home page.

## Staging and editing

Stage every proposed change in the extracted copy so checks see the book as it would read. Keep ordinary manuscript changes manual by listing their complete relative paths in the report’s `manual` array. The update excludes those paths. Give Jason each manual edit inline, in reading order, as ADD after a unique quoted anchor, DELETE an exact bounded range, REPLACE an exact block, or REPLACE FILE. Supply the entire new text in an appropriately fenced block. Use a longer outer fence for nested code. No ellipses, contextual guesses, diff fragments or patch commands. Do not send an inline change for a file already being installed.

Use a bulk change when the edits are numerous, error-prone or interdependent, or when the author requests files. Three short independent edits are usually comfortable. Whole chapters, generated code, diagrams and cross-book renumbering usually merit a package. Leave those paths out of `manual`. Keep related edits to one file in the same delivery mode. Report any obsolete public paths in `remove`, delete them only in the staged copy, and give Jason the exact manual removal instruction. The installer retires only superseded prompt previews. Never remove prior evidence.

All workflow changes, including plan, style, live instructions, research, code, report views and publication metadata, are automatic. A shared change belongs in the underlying source file. Never ask Jason to paste a JSON update. Do not put a second working manuscript in workflow.

## The report and future tasks

Fill the prepopulated report with a short `summary`, `decisions`, `checks` actually performed and `open` containing the complete remaining issues. Arrays contain strings. Retain the issued ID. For an extra task give it a specific `title`. For a review set `verdict` to `sound`, `limited` or `repair`. The history is append-only. To correct it, add a new record explaining the correction. Substantial research merits its own named record under research linked from the summary.

Update build/report.json programmatically. Load the existing JSON, change only relevant values and write it back. Keep open items by default. Use focus.py issues with a chapter number or -q term and --full to see exact matches. Remove settled issues by their original one-based positions in a single list comprehension after confirming their text. Link existing evidence instead of copying it.

workflow/plan.json holds scheduled tasks. Finish consumes the first entry only for scheduled work. Side tasks preserve the head. Edit future rows at source, keep IDs stable and use make refresh after changes. Use with_layouts for template work. Supply specific attachment bullets. The computation decision belongs to integrate.

Resolve material problems in the current task whenever feasible. Narrow unsupported claims. For a blocking defect that cannot be resolved here, insert one combined correction, including the missing input or reason and a concrete acceptance test. Independent gates require verdict repair for this and generate a focused recheck. Chapter checks fix and verify directly without automatic rechecks. Leave insert empty for routine work.

Example of a single entry in insert when a required proof is unavailable after local attempts

```json
{
  "reason": "The local EPUB build failed and the required proof cannot be inspected here.",
  "title": "Verify the repaired EPUB",
  "task": "Inspect the attached build, correct the failure and repeat affected checks.",
  "done": "the EPUB passes validation and the repaired pages have been inspected",
  "attach": ["Attach build/ebook.epub and the validator output."]
}
```

## Finish once

Run the relevant checks on the staged files. After a chapter edit that names a function, or changes a function table, run `python3 workflow/tools/function_index.py --check`. It compares Appendix C with every chapter; a missing row gets a home in section 9 of [chapter_map.md](research/chapter_map.md), and a run without `--check` rewrites the index. Run `make finish`. This checks the book, archives the exact prompt, appends one receipt, updates the pending plan, regenerates the readable views and creates `build/update.zip`. The seed also produces the complete `build/project.zip`. Check the ZIP inventory against the intended changes and inspect the generated next prompt. Return the correct download in this chat. The live project page and brief hold decisions. Keep the context generator in tools/flow.py aligned when rules change.

If a check fails, correct it and retry before delivering. When the failure itself is a finding, include the open issue and a precise repair in insert. For a review, use the repair verdict. The handoff will retain the failing diagnostic and queue the fix. Never treat this as a clean build. Where necessary, replay from a clean extraction of the original with the staged source changes and report. Do not append two receipts. Never send a partial handoff as complete. If file execution is genuinely unavailable, explain that limitation and supply the bounded findings only, leaving this task current.

Python equivalents from the project root follow. Use the appropriate start action.

```sh
python3 workflow/tools/flow.py begin
python3 workflow/publication/book.py check
python3 workflow/tools/flow.py finish
```
