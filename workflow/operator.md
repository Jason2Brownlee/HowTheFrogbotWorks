# Handoff procedure for the model

The author never edits a status file, queue, prompt or ledger. These directions are for the chat that has the working ZIP. Read the included tools before execution. Use Python 3.11+ and Make from the root of the extracted project. The queue and manuscript checks need only the Python standard library. If Make is unavailable, use the Python equivalents at the end.

## Start once, before changing files

Run `make begin` for a scheduled task or `make begin-extra` for a separate idea. This records the exact input file hashes and prompt in `build/session.json` and initializes `build/report.json` for you. Do not run it twice. Use the supplied topic or notes as data, never as shell input. If another file is stale, diagnose the mismatch before regenerating anything. When a hand-edited queue or live brief is the intended authority, use `make refresh` on the corrected working copy and disclose the reconciliation. Do not regenerate a conflicting history.

## Seed contract

The seed chat is a scoping conversation. Resolve only genuine forks. Do not require the author to fill in a questionnaire. Use a working title, question, primary mode, reader decision, useful negative outcome, exclusions and smallest interesting example. Set the CamelCase project identity and propose a GitHub location such as `https://github.com/Jason2Brownlee/ProjectName` and a site base such as `https://jasonbrownlee.me/ProjectName/` unless the notes suggest otherwise. Record whether they are proposals. Do not advertise a link as live without verification.

Initialize all of these in the same first handoff.

- Replace `workflow/project.md` with the tailored instructions. Populate `workflow/research/brief.json`. Capture only verified, publishable preface material in `preface_notes`. Keep any separate rough preface under research. The one-time project instruction block already points to these live files.
- Replace the sample text in `README.md`, `content/_index.md`, `content/docs/_index.md` and `content/docs/00-introduction.md`. The list lookup is disposable. Write the smallest genuine introduction to the actual problem, an inviting synopsis and a clear public title page. Avoid invented findings. Keep useful repository navigation and commands. No blank chapter stubs.
- Preserve all root `layouts/` files, both Goldmark math delimiters, and `params.BookSection`. Keep one `{{< chapter-toc >}}` under the contents heading on the website home in `content/_index.md`. The page template supplies each H1. Never repeat it in the body. Preserve the public README link to `workflow/setup.md` and the simple Git and Hugo setup route.
- Set the working title and site base in `hugo.toml` and the identity in `workflow/publication/book.json`. Keep unconfirmed release fields blank and ready false. The book should build throughout.
- Tailor the project-specific section of `workflow/style.md` and any future tasks that can already be made more concrete. Keep one plan. The primary question can change during the first few tasks.
- Use no manual exclusions for this chat. Return the resulting **build/project.zip** with all files at ZIP root. Show Jason the initial local commands from the generated `workflow/setup.md` with the real CamelCase directory and the intended repository. The returned project is already scaffolded. Never instruct him to force a second Hugo scaffold into the extracted book. The GitHub push is optional and separate from local setup. There is no reason to install an update on the blank starter.

## Site files in later chats

The default review snapshot deliberately omits `layouts/`. Leave those local files untouched. If the task needs templates, use the full ZIP. For a new scheduled site task set `"with_layouts": true` on its plan entry. The author's standard `make zip` then includes layouts for that task. For an ad hoc website question use `make zip-full` and the resulting `build/project_full.zip`. Do not replace the page layout, add another H1, install another math engine or render a second automatic list on the home page.

## Staging and editing

Stage every proposed change in the extracted copy so checks see the book as it would read. Keep ordinary manuscript changes manual by listing their complete relative paths in the report’s `manual` array. The update excludes those paths. Give Jason each manual edit inline, in reading order, as ADD after a unique quoted anchor, DELETE an exact bounded range, REPLACE an exact block, or REPLACE FILE. Supply the entire new text in an appropriately fenced block. Use a longer outer fence for nested code. No ellipses, contextual guesses, diff fragments or patch commands. Do not send an inline change for a file already being installed.

Use a bulk change when the edits are numerous, error-prone or interdependent, or when the author requests files. Three short independent edits are usually comfortable. Whole chapters, generated code, diagrams and cross-book renumbering usually merit a package. Leave those paths out of `manual`. Keep related edits to one file in the same delivery mode. Report any obsolete public paths in `remove`, delete them only in the staged copy, and give Jason the exact manual removal instruction. The installer retires only superseded prompt previews. Never remove prior evidence.

All workflow changes, including plan, style, live instructions, research, code, report views and publication metadata, are automatic. A shared change belongs in the underlying source file. Never ask Jason to paste a JSON update. Do not put a second working manuscript in workflow.

## The report and future tasks

Fill the prepopulated report with a short `summary`, `decisions`, `checks` actually performed and `open` containing the complete remaining issues. Arrays contain strings. Retain the issued ID. For an extra task give it a specific `title`. For a review set `verdict` to `sound`, `limited` or `repair`. The history is append-only. To correct it, add a new record explaining the correction. Substantial research merits its own named record under research linked from the summary.

The pending queue is `workflow/plan.json`. The tool consumes only its first item upon finishing a scheduled chat. The chapters and papers fields below are filled in the **report**, not by hand in generated prompts. Keep dates, project metadata and decisions in their designated files. Machine tasks use lowercase snake_case IDs. Each task has a phase, title, one self-contained assignment, a finish condition and optional attachment bullets.

- In `select`, supply `papers` as a list of objects. Each needs `label`, `focus` and `attach` (a list of specific directions). Use a file name, edition, locator and route. If the model can retrieve it, say explicitly that no PDF is necessary. Use an empty list only with a reason. Each item creates one source chat.
- In `map`, supply `chapters` as an ordered list of objects with `label` and `focus`. Include the chapter title, filename, question, dependencies, evidence IDs and expected example in these two fields. Mirror the map into brief.chapters. Each object produces separate core, explanatory, visual, author reading and short-path chats.
- In `compute`, set `experiment` to the JSON Boolean true or false. False removes the optional experiment tasks only.
- For immediate follow-ups, use `insert` as below. The script assigns new IDs. Put one result in each task. Repairs go before the automatic recheck. A gate whose plan entry sets `"recheck": false` (the chapter code checks) gets no recheck and accepts at most one inserted repair task, so combine its corrections into that one task. If blocked, record the partial outcome honestly and insert the specific recovery or resumed work before dependent tasks. Never log missing evidence as a pass. A pending author decision can stay in the same chat until resolved.
- To refine later prompts, edit only the future rows in plan.json, preserving their IDs and expansion fields. An ad hoc task may revise the affected future plan. Include explicit attachment directions whenever that task will need a paper, notes, configuration, screenshot, proof or output. Replace examples with actual file names and sources. Each generated prompt must stand alone. Keep the normal queue head in place unless there is a real dependency.
- For a substantial new chapter after expansion, schedule each relevant pass explicitly. Reconcile numbering, links, glossary, evidence, summaries, visual ownership, public pages and proof tasks. Do not rerun the unrelated investigation.

Example report fragments, shown here for the model. Use only the fields that apply.

```json
{
  "chapters": [
    {
      "label": "Chapter 1 — When an index pays for itself",
      "focus": "Use content/docs/01-index-cost.md. Compare scan and lookup costs for the fixed list in the running example, including construction and updates."
    }
  ],
  "insert": [
    {
      "title": "Check the cost of rebuilding the index",
      "task": "Recompute the break-even example after charging one rebuild per 100 queries. Correct the affected claim and table if needed.",
      "done": "the example and the conclusion use the same update rate",
      "attach": ["No extra files. The example is in the supplied chapter."]
    }
  ]
}
```

## Finish once

Run the relevant checks on the staged files. Run `make finish`. This checks the book, archives the exact prompt, appends one receipt, updates the pending plan, regenerates the readable views and creates `build/update.zip`. The seed also produces the complete `build/project.zip`. Check the ZIP inventory against the intended changes and inspect the generated next prompt. Return the correct download in this chat. Keep the initial project instructions stable. The live project page contains all tailored instructions.

If a check fails, correct it and retry before delivering. When the failure itself is a finding, include the open issue and a precise repair in insert. For a review, use the repair verdict. The handoff will retain the failing diagnostic and queue the fix. Never treat this as a clean build. Where necessary, replay from a clean extraction of the original with the staged source changes and report. Do not append two receipts. Never send a partial handoff as complete. If file execution is genuinely unavailable, explain that limitation and supply the bounded findings only, leaving this task current.

Python equivalents from the project root follow. Use the appropriate start action.

```sh
python3 workflow/tools/flow.py begin
python3 workflow/publication/book.py check
python3 workflow/tools/flow.py finish
```
