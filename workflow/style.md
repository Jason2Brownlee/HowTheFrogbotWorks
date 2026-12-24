# House style for a technical monograph

[Working agreement](instructions.md) · [Research record](research/README.md) · [Publication](publication/README.md)

## Reader and promise

Write in US English for a curious computer scientist, software engineer or researcher. Assume the reader can follow an algorithm, inspect a data structure and reason about a small example. Introduce specialist vocabulary and unfamiliar mathematics locally. A reader should leave able to recognize the problem, explain the mechanism, judge the evidence, compare alternatives and decide what to try. The most useful answer may be a boundary, a classification or a reason to choose a simpler method.

Use direct, interested, precise prose. Favor short paragraphs, usually one substantive idea each. Allow a one-sentence paragraph when the point deserves to land. Vary sentence length. Use “we” to work through a problem together and “you” to make a decision concrete. Reserve the author’s personal voice mainly for the preface and closing reflection. Write complete sentences. Keep warmth and curiosity without enthusiasm substituting for evidence. Avoid chapter bookkeeping, repeated promises, defensive disclaimers, bloated definitions and conclusions that merely list topics covered.

**A useful opening**

> *When will building an index save us work?*
>
> An index costs time to build. Each lookup can recover a little of that cost. If the data changes before we make enough requests, scanning the list can still be the cheaper choice.

Use a concrete situation before a general assertion. When explaining an abstraction, name what a familiar analogy preserves and where it fails. A test suite samples behavior. It gives no guarantee about inputs it never exercises. Avoid a new story for every equation.

## The book is always the working manuscript

Keep the single current text in Hugo. Every edit must read as material meant for a reader of the book. Publish what can presently be supported. A small honest section is enough while the theory evolves. Keep uncertainties that change the scientific conclusion visible in the narrative. Leave blank stubs, TODOs, editorial rationale, old versions, milestones, review statuses, task codes, internal filenames and planning language outside the manuscript. Git holds earlier versions.

Use reader rounds to explain the problem, mechanism and worked examples and to repair gaps in the existing text. Review openings and practical endings together once across the book. Remove redundant introductions and conclusions.

## Architecture

| Reading order | File and weight | Job |
|---|---|---|
| Copyright | `00-copyright.md`, 2 | Confirmed title, authorship, date, rights, visible companion links and any actual terms. |
| Preface | `00-preface.md`, 5 | The real question, a known personal motivation, what the author hopes to understand. Never fabricate recollections. |
| What We Know | `00-summary.md`, 7 | Optional, and says so. Direct whole-book answer in ordinary language. Organize by findings and opportunities. Give limits and precise onward links. |
| Introduction | `00-introduction.md`, 6 | Motivate the problem. Define the subject and the code it is compared with once, draw the parts of the bot, state the method and its limits. Give prerequisites and routes for the practical reader, the full reader and the verifier. |
| QuakeC primer | `00-quakec-primer.md`, 8 | Everything about QuakeC and Field's naming that the chapters assume. |
| Diagram key | `00-diagram-key.md`, 9 | The only place where the shapes are explained in full. |
| Numbered chapters | `01-useful-slug.md`, `02-…`, weights 10, 20, … | One question, one canonical treatment and a practical consequence per chapter. |
| A Final Word on … | `90-conclusion.md`, 900 | Return to the preface, explain what remains exciting and give the reader a first discriminating test. |
| Supporting appendices | `appendix-a-foundations.md`, weights 910, 920, … | Full reasoning, reproducible methods, thematic evidence or detailed case work as needed. Use consecutive letters. |
| Glossary and notation | `97-glossary.md`, 970 | Canonical definitions, symbols, units and disambiguation. |
| Bibliography | `98-references.md`, 980 | One alphabetical list of works cited anywhere in the book. |
| About the Author | `99-about-the-author.md`, 990 | Relevant verified facts and visible links. |

Use distinct integer weights. The table gives a compact default, not a chapter quota. Add optional pages when there is real material for them. Keep the closing synthesis before any appendices. The home and synopsis are outside the assembled manuscript. The publication build supplies the book title page and contents.

### The short reading path is required

Give every numbered chapter an italic opening question in its own paragraph. Follow immediately with a short answer in ordinary language. State the principal finding and the condition that makes it useful. Avoid announcing what the chapter will cover. The opening already performs the job of “What we will learn.” Use no redundant heading there.

Close every numbered chapter in this order (decided from Jason's end-to-end notes, December 2026): the dm6 duel, what the behavior depends on, *What this means in practice*, *Other implementation details*, *What changed in Frogbot 0.13*. The last two are optional reference and come after the practical section. Use exactly this heading for it.

```markdown
## What this means in practice {#practical-meaning}
```

Explain what follows, what an engineer can do with it, what would change the choice and, when useful, what to measure. Aim for a few natural paragraphs. Give a concrete favorable case as well as a failure boundary when the evidence permits. Do not end with a review checklist. After a dense sequence, add a short grounding paragraph if it lets a reader rejoin the argument.

Read *What We Know*, the chapter openings and endings in order, and *A Final Word* as a second, shorter book. This path should work without notation, unexplained jargon or a specialist background. Check every sentence against the full treatment. Leave no stronger causal, empirical or comparative claim in the summary than the evidence permits.

## Explaining the technical core

Begin where a competent reader would get stuck. A good sequence is the decision, an example, the mechanism, the precise relationship, its interpretation, a failure case and a practical choice. These are ingredients. Use headings that say something about the problem.

Keep essential definitions, assumptions, one short line of reasoning, central results, consequential counterexamples, effect sizes, uncertainty and limitations close to the claim. An attentive engineer should follow the argument while skipping the long mathematics. Move theorem statements of secondary interest, extended derivations, proof chains, counting details, complete parameter grids, sensitivity tables and detailed source criticism to finished appendices. Keep an essential theorem’s content and conditions in the chapter, even when its formal statement and proof are elsewhere. Link precisely in both directions. A private ledger cannot carry a scientific argument for the reader.

A catalog needs a stable inclusion rule, comparison axes and ambiguous cases. A synthesis needs a question connecting the sources and an explanation of apparent disagreements. A replication needs a fidelity statement and an account of deviations. An extension needs an established baseline, precise change, discriminating test and an honest limit on priority. Avoid manufacturing equations for a descriptive chapter.

### Mathematics and algorithms

Use the smallest model that exposes the mechanism. Define each symbol before use. Explain units, domains, input access, sampling law, conditioning, independence, duplicates and boundary cases when applicable. Declare what is fixed and what varies. Distinguish average over samples from conditional performance on one realized sample. Identify numerator and denominator in ordinary words. For inequalities say when a condition is necessary, sufficient or both. Keep exact values before approximations and state rounding.

The website renders math at build time with Hugo’s KaTeX engine. Keep the same source portable to Pandoc. Use `$...$` inline and `$$` on separate lines for display math, with blank lines outside. Prefer standard LaTeX such as `\Pr`, `\mathbb{E}`, `\operatorname{Var}`, `\mathbf{1}`, `\subseteq`, `\setminus` and `\ell`. Avoid custom macros, screenshots of equations and renderer-specific tags. Keep displays narrow enough for A4 print. Give only referenced equations a durable visible label and explicit heading anchor. Translate central equations into words and apply them to the example immediately.

**Worked treatment**

> Suppose building an index takes 300 units of work. Scanning the list costs 12 units per request. Looking up an item in the index costs 2. We will count work in the same units throughout and hold the list fixed.
>
> Each lookup saves 10 units. We recover the construction cost after 30 requests. At 30 the two choices cost the same. The first strict saving occurs on request 31.
>
> If we have to rebuild the index every 20 requests, we never reach that point.

A proof appendix can generalize the threshold, treat zero and negative savings, and vary the update schedule. The reader should already understand the decision before turning to it.

For an algorithm, show inputs, output, available information, invariants, the decisive operation, failure behavior and costs. Trace one complete small case. Say when mathematical indices begin at one and Python indices at zero. Count time, memory, communication, preparation, maintenance and decision loss in their own units. Specify omitted costs. Compare the strongest feasible alternative with the same information, decision requirement, resource budget and opportunity to prepare. Treat extra labels or oracle access as explicit controls.

## Evidence and references

Distinguish a source’s finding, an independent derivation, an analogy, an exact example, a measurement, a conjecture and a recommendation in ordinary prose. Prefer “The authors measured…”, “Under these assumptions…”, “In this example…” and “We conjecture…”. Describe what a verification establishes. A simulation can check predictions of its model. Application evidence must support transfer. Name negative results and uncertainty without turning every paragraph into a disclaimer.

Use author–year citations in prose. Write `Smith (2021, p. 18)`, `(Smith and Lee, 2021, §3.2)` or `Smith et al. (2021, Theorem 2, pp. 18–19)`. These are formatting examples only. Use “and” for two authors and “et al.” for three or more. Disambiguate matching author–year pairs with a/b when required. Separate multiple works unambiguously. Preserve the author’s original section, equation, figure and theorem numbers. State whether page numbers refer to a manuscript, report or final typeset edition. Verify quotations word for word and retain their locators. Summarize in your own words wherever quotation adds little.

After changing a citation run `python3 workflow/tools/check_citations.py`. Keep one ordinary Markdown bibliography. No BibTeX database or citation processor is required. The example below shows field placement. Substitute verified data and remove empty fields.

```markdown
**Surname, A., and Surname, B. (Year).**

Title of the work. *Venue*, volume(issue), page range.

DOI: <https://doi.org/verified-identifier>\
Author manuscript: <https://example.org/actual-copy>

*Inspected edition:* Identify the specific version and explain which pagination the citations use.

---
```

Use a bold author-and-year line, complete venue details, visible clickable URLs, an italic edition label where needed and a horizontal rule between works. Prefer stable DOI URLs and a retrievable inspected copy. Distinguish fresh inspection, inherited verification and metadata checks internally. Do not promote an abstract or search result into evidence for a technical claim. Organize detailed critical assessments by scientific question, finding, assumptions, limitation and relevance. Do not reproduce a reading diary.

### Footnotes and links

Use ordinary Markdown footnotes sparingly for a useful aside that would interrupt the argument. Keep all conditions needed to interpret a result in the main sentence. Put the marker after punctuation. Start at one in each chapter, keep one definition per note at the end of that file, and leave a blank line between definitions. The assembler namespaces local labels. Use author–year citations directly in prose.

```markdown
The comparison assumes a fixed list.[^1]

[^1]: A continuously updated list requires a separate accounting of maintenance work.
```

For a link that must work on paper, print the entire URL in angle brackets on its own line. Keep descriptive text links for navigation and natural prose. Prefer a stable edition URL in reproducibility material. Avoid “click here”, raw HTML, local machine paths and bare link shorteners. Use portable Markdown links to source files and explicit anchors for book references.

## Markdown and numbering

Use one source line per paragraph or prose list item. Separate paragraphs with blank lines. Preserve meaningful indentation, line breaks and whitespace in structured content. Use plain UTF-8, a final newline and no forced prose wrapping. Do not reformat unrelated sections. Prefer standard Markdown over custom shortcodes, HTML boxes and theme-specific callouts. The Hugo template supplies the page title from front matter. Never repeat it as a body H1. The single site-only exception to the shortcode convention is `{{< chapter-toc >}}` on `content/_index.md`. Place it once under `## Table of Contents`. It lists pages in Hugo weight order. Keep the synopsis and all manuscript files free of that shortcode.

```markdown
---
title: "Chapter 3: When an index earns its cost"
weight: 30
---

*How often do we need to use an index to justify building it?*

A lookup can save enough work to repay construction, provided the list stays useful long enough.

## 3.1 The cost of a lookup {#sec-3-1}

[Table 3.1](#table-3-1) shows why the first strict saving comes after the tie.

###### Table 3.1 — Cumulative work in the fixed-list example {#table-3-1}

| Requests | Scan | Build and look up |
|---:|---:|---:|
| 30 | 360 | 360 |
| 31 | 372 | 362 |

*Work is measured in the same arbitrary units. The list is unchanged.*
```

Use a quoted title and numeric weight in every book page. Appendix titles follow `Appendix A — Extended analysis`. Number substantive sections consecutively, including `## A.1 … {#sec-a-1}` and `### A.1.1 … {#sec-a-1-1}`. Use unnumbered lower headings for local explanations. Reference only explicit anchors. Link chapters, appendices, internal sections, figures and tables by their full visible labels, for example `[Chapter 3](03-index-cost.md)`, `[§3.1](03-index-cost.md#sec-3-1)`, `[§A.1](appendix-a-foundations.md#sec-a-1)` and `[Table 3.1](#table-3-1)`. Include a useful sentence explaining why to follow the link. Keep code out of the label of an internal link, because the print and EPUB assembler rewrites links only outside code; `make check` rejects one. When a table changes number, change its anchor and every link to it in the same edit. Never change an external locator while renumbering this book.

Number tables and figures independently in order of appearance within the chapter. Use appendix letters and G for glossary tables. Reserve H6 for object titles. Introduce each with a meaningful linked reference, name the feature to notice and explain what it shows. Use an italic note under a table for assumptions, provenance, uncertainty or qualifications when needed. Do not repeat the title below. Keep columns narrow. Split unwieldy tables before shrinking type. When moving material update numbers, anchors, cross-references, the reading guide and the claim map together. Preserve stable figure IDs across chapter moves.

## Visual explanations

Use an additional visual only when it reduces the effort of understanding the concept. Favor an annotated worked example, a trace, a state transition, a comparison at fixed input, or two panels varying one assumption. Reuse a shared diagram when it lowers the cost of learning. Abstract relationships often benefit most from a diagram. Prefer a table where geometry would imply a false metric. Avoid decorative images and a separate diagram for each equation.

```markdown
[Figure 3.1](#f04) shows where the two costs meet.

###### Figure 3.1 — Work before and after the crossover {#f04}

![Two cost lines meet at 30 requests and 360 units of work](/figures/f04_lookup_cost.svg)

*Exact illustration for an unchanged list. The fixed cost is 300 units and each indexed lookup saves 10 units of work.*
```

Use editable SVGs under `static/figures/` with stable lowercase IDs in filenames and anchors, independent of display numbers. Declare a viewBox 720 units wide, variable height, white background, 24–32 unit margins and generous separation. Start with 16–18 unit Arial, Helvetica, sans-serif labels. Use 2-unit primary strokes and 1-unit guides. Use dark text, consistent arrowheads and rounded corners only for processes. Omit gradients, remote fonts, shadows and 3D. Name axes, units, sample sizes and the meaning of error bands. Keep long titles and captions outside the image. Include SVG title and desc elements and meaningful Markdown alt text.

| Role | Color | Redundant encoding |
|---|---|---|
| Text and axes | `#182532` | Dark labels |
| Reference or direct method | `#52677A` | Solid line or square |
| Alternative or target | `#B75A1B` | Diamond, hatch or distinct dash |
| Selected state or constructed object | `#087F83` | Bracket or labeled outline |
| Unavailable or excluded | `#9CA8B3` | Cross and explicit label |
| Guides and background | `#E4E9ED`, `#FFFFFF` | Light rules and whitespace |

Declare project-specific roles once. Hold an example’s layout fixed across panels. Separate the underlying state from what an algorithm observes. Never imply that distance, area, overlap or color has a quantitative meaning unless the model defines it. Prefer discrete points for counts. Identify changed assumptions, hidden data and nonuniform weights. Captions identify conceptual schematic, exact example, analytical prediction or measurement. Give assumptions and provenance. A measurement requires its result, configuration and generator. Do not edit generator-owned output alone.

Inspect actual rendering, label fit, clipping, arrow direction, contrast, grayscale and legibility at the final print text width (162 mm on A4; 118 mm remains a safe test width). Check mobile and reflowable layouts. XML validity alone cannot establish visual correctness.

## Entry pages and housekeeping

The repository README leads with the available reading path, a clear subject and audience, links to manuscript, figures, code, evidence, downloads and one workflow index. Keep a short list of common commands. The website home is a digital title page with byline, publication information, reading link, table of contents, companion repository and confirmed citation. A small BibTeX snippet for citing the finished book is optional. The synopsis in `content/docs/_index.md` opens with the question or hook, presents the opportunity, tangible questions, method, realistic payoff, intended reader and starting link. It should work as a stand-alone catalog description. Avoid unearned claims about findings or availability.

Use a single restrained draft notice on the home and README while developing. Use “coming soon” text until downloads exist. Remove draft wording only in the release candidate. Keep publication metadata placeholders in the build record, never in scientific claims. Prefer CamelCase repository names, snake_case file and directory names and numbered, lowercase hyphenated Hugo slugs. Retain standard README.md, Makefile and Hugo names. Keep Makefile source lines under 80 columns and one Pandoc flag per line.

## Conventions for this book

**Subject and reader.** The book explains the QuakeC source of Frogbot 0.12c by Robert Field. Assume a reader who reads C-like code and has played Quake, but has not written QuakeC. Introduce QuakeC conventions (entities, `self`, fields, `think` functions, builtins) locally where first needed. A QuakeC programmer should also find exact function names and files.

**Names and spellings.** Write *Frogbot* in prose, *QuakeC*, *QuakeWorld*, *NetQuake* only where the distinction from QuakeWorld matters, and *id Software* (lowercase id). Refer to Robert Field as *Field* after first mention. Write release names as 0.12c, 0.13, Frogbot Physics 0.00. Use the code's own identifiers in code font, exactly as spelled in the source, for files (`botphys.qc`), functions (`FunctionName()`) and fields (`.fieldname`). Do not invent friendlier names for code identifiers. A descriptive English phrase may accompany the identifier on first use. The book studies one release, Frogbot 0.12c. The introduction defines it once (What We Know names the version once so that the page stands alone); everywhere else write *the Frogbot* (or *a Frogbot* for one bot) without a version, and give a version only for another release or a comparison.

**Field and the Frogbot.** Decided from Jason's Chapter 1 reading notes (20 December 2026). Write *Field* only where authorship matters: the lineage labels (*Field's code*, *id's code as modified by Field*), his comments and readmes, and a design choice the text attributes to him. For the program's own structures and behavior write *the Frogbot's* or *the bot's* (the Frogbot's client list, the bot's movement code), not *Field's*. Chapter 1 follows this rule; each later chapter adopts it in its reader round.

**Code excerpts.** Use fenced blocks with the language tag `c` for QuakeC, so both Hugo and Pandoc highlight them. Name the file in the paragraph immediately before the block, as in *From `botphys.qc`.* or at the end of a sentence ("... From `botai.qc`:"), with a capital F so that `workflow/tools/check_excerpts.py` finds it; a following block from the same file may say *Also from `FunctionName()`* instead. Add the release only for code from another version, directly after the file name, as in *From `botgoals.qc` in 0.13.* Every `c` block must carry such a label; listings that are not source use `text`. Keep an excerpt to one function or the lines that make one decision, usually under 25 lines and never more than about 40. Mark omitted lines inside the block with a comment on its own line, `// [lines omitted]`. Leading tabs in the source are shown as four spaces each, an excerpt that is indented as a whole is moved left to the margin with its relative indentation kept (`check_excerpts.py` accepts one uniform shift), and the source's CRLF line ends are dropped; nothing else changes (decided by the Chapter 1 core, 19 December 2026). Never edit code silently. Explain what to notice after the excerpt rather than before.

**Evidence wording.** Say "the code does…" only for behavior traced in the source. Say "Field's readme says…" for documentation, and "we infer…" for interpretation. Brownlee's Quake Bot Archive essay is Jason's notes, not a source: never cite it. Cite the release archive, readme, announcement or code it points to, or leave the fact out.

**Where a behavior comes from.** Use one fixed vocabulary for the classification test in [research/boundary.md](research/boundary.md): *map data* (waypoint fields or a named map), *tuned constant* (a literal with no recoverable derivation), *derived constant* (a literal tied to engine rules), *skill setting* (a field set from the bot's skill in `SetAttribs`) and *general logic* (computed from game state). For lineage write *Field's code*, *id's code*, *id's code as modified by Field* and *third-party code*. Call the bot's per-frame inputs its *inputs* or *controls*, not network commands: a Frogbot sets fields, and its own QuakeC emulates the movement.

**Running example.** *The dm6 duel*, fixed on 19 December 2026 and traced in [research/example.md](research/example.md): on dm6, in the QuakeWorld build at default settings and `deathmatch 1`, one Frogbot at skill 100 (*the bot*) plays one human (*the opponent*). The bot spawns, picks the opponent as its enemy, goes for the rocket launcher, then changes its goal to the opponent, takes the route m121 → m57 → m122 → m120 → m58 (a `JUMP_LEDGE` link, then a `HIGH_ENOUGH` link, rejecting the closed door's `DM6_DOOR` link at m121), hears the opponent's shot, and fires one rocket. Each chapter uses its slice in example.md §5 and the names in §7. A chapter that needs another case uses a numbered variant from §6 and says it is a variant. Never present the example as a recorded game: it is a hand trace under stated assumptions, and the marker identities m1–m51 are unknown until a dm6 entity list is read.

**Visual roles.** Fixed on 19 December 2026 by the running-example task and drawn in the legend figure `static/figures/legend_diagram_vocabulary.svg` (generator `workflow/tools/legend_svg.py`). They override the general color table above wherever the two differ, and no figure adds a role, color or line style without first changing this table and the legend together.

There are seven kinds of figure, each with its own legend SVG on the diagram key page. Lineage colors appear only in code figures.

*Code figures* (call graphs, flows, timelines):

| Role | Shape | Stroke | Fill |
|---|---|---|---|
| Field's code (new or replacing id's) | Rounded rectangle, corner radius 10 | `#087F83`, 2.5 | `#E0F0F0` |
| id's code, unchanged | Rounded rectangle, corner radius 10 | `#52677A`, 2.5 | white |
| id's code as modified by Field | Rounded rectangle, corner radius 10 | `#52677A`, 2.5, dashed 7 5 | white |
| Engine boundary (a builtin such as `traceline`, or an engine step such as the `MOVETYPE_STEP` move or a think dispatch) | Square rectangle with a 6-unit top rule | `#182532`, 1 | `#E4E9ED` |
| Data or state (field, global, waypoint record) | Square rectangle | `#B75A1B`, 2.5 | `#F8EAE0` |
| Decision | Diamond, test in words inside, exits labeled *yes* and *no* | `#182532`, 2 | white |
| Call or control flow | Arrow, caller to callee | `#182532`, 2, solid | filled triangular head |
| Data read or write | Arrow, toward the reader of the value | `#B75A1B`, 2, dashed 8 5 | filled triangular head in `#B75A1B` |

A box takes the lineage label of its function from research/lineage.json (mapping in research/lineage.md §10). A function that only contains lines Field marks as CTF or KasCam code keeps its own label; say so in the caption if it matters. No planned figure draws a wholly third-party function, so there is no third-party role; a task that needs one adds it here and to the legend first. Name functions with parentheses (`FrameAI()`), fields with a leading dot (`.arrow`) and markers by number (`m121`). Draw call graphs and timelines left to right.

*Map views* (waypoint graphs): a marker is a filled `#B75A1B` dot of radius 7 labeled with its m number; an ordinary link is a 1.5-unit `#182532` arrow; the link the bot chose is a 4-unit `#182532` arrow; a description bit is its `defs.qc` name in bold `#B75A1B` capitals beside its link; a zone is a `#E4E9ED` ground with its label. Positions follow the waypoint coordinates (x to the right, y up the page) unless the caption says the layout is schematic; distance on the page has no other meaning.

*Perception views* (added by reader_03, 20 December 2026, for Figure 3.6): a top-down schematic of what a bot can see and hear. The bot is a filled `#182532` dot of radius 9 with a 2-unit `#182532` arrow for its view direction; another player is a white circle of radius 9 with a 2-unit `#182532` outline and a letter; the field of view is a `#E4E9ED` wedge between 1-unit `#182532` rays; the hearing range is a 1-unit `#182532` circle dashed 5 4; a wall is a 6-unit `#182532` bar; a clear line of sight is a 1.5-unit `#182532` line; a blocked one is a 2-unit `#9CA8B3` line dashed 6 4 with a cross where it is blocked. Angles and distances are to one scale with a scale bar; the players' places are illustrative unless the caption says otherwise.

*Plots* (added by reader_04, 21 December 2026, for Figure 4.7): a graph of an exact formula or a recorded measurement, never of a guess. Axes are 1-unit `#182532` lines with numbered ticks, axis names and units; the grid is 1-unit `#E4E9ED` rules; curves are 2.5-unit `#182532` lines told apart by dash pattern alone (solid, dashed 9 6, dotted 2 5 with round caps) and named in a key inside the plot area; an exact value the prose cites is a `#182532` dot of radius 4.5 with its number. The caption says whether the plot is an exact formula or a measurement and gives its source.

*State diagrams*: a state is a white rounded rectangle with a 2-unit `#182532` outline; a transition is a solid `#182532` arrow labeled with its event or function; a group of states that a transition leaves or enters as a whole is a `#E4E9ED` ground with its label (added by reader_01, 20 December 2026, for Figure 1.4).

*Direction diagrams* (Figures 5.3, 6.2 and 7.3; the last also uses the map view's waypoint dot): a direction or velocity is a solid ink arrow, the direction the code is given a dashed orange arrow, a construction line thin, gray and dashed.

*Side views* (added by rewrite_07_08, 22 December 2026, for Figure 8.2): the bot is a white box with a 2-unit `#182532` outline and a dot at its origin; a place the code tests is a box with a 2-unit `#B75A1B` outline dashed 8 5 and a dot of that color; solid floor is a `#E4E9ED` ground with a 2-unit `#182532` edge; a drop or a measured distance is a `#182532` arrow; a level or construction line is thin, `#9CA8B3` and dashed. Heights and distances share one scale.

*Where the key lives.* `00-diagram-key.md` shows one legend SVG for each kind, unnumbered (moved from the Introduction at Jason's request, December 2026). `workflow/tools/legend_svg.py` writes all seven. A chapter's first code figure links to that page.

*Figures and tables in the reader round* (Jason's Chapter 1 reading notes, 20 December 2026). Every function the book excerpts gets prose on why, what and how, then the excerpt. As revised on 22 December 2026, replace every ASCII diagram, draw diagrams requested in the notes and fix figures flagged as unclear. Add other figures only when they clarify a specific difficulty. Branch or call counts alone never require a diagram. Split a long function table by stage or pass and place each part beside the prose it serves; link each "explained in" cell to the chapter or section. Keep the opening answer and *What this means in practice* free of figures; a summary figure goes in the last numbered section that fits, such as the running example. Figures are editable SVGs written by small generators under `workflow/tools/` (shared helpers in `figkit.py`) that check every box and edge against the stored source or `code_inventory.json` before writing; no Mermaid or other renderer that needs scripts in the page, because the book must build the same in Hugo and Pandoc.

Use 16-unit Arial, Helvetica, sans-serif labels (15 for secondary text, never below 14). A flow diagram should usually show no more than about eight nodes. Abstract rather than wrap; split a larger one into an overview and a detail figure. Check every figure in color, in grayscale and at 118 mm wide: lineage must stay legible from fill and dash alone.

**After the end-to-end notes** (December 2026).

- *Algorithm before code.* Before a complicated excerpt, say in plain English or a few lines of pseudocode what problem it solves and how. Then show Field's implementation. Describe the ordinary case first and put unusual settings, missing data and defects under their own short heading.
- *Paragraphs.* One idea each. Split any prose paragraph of 150 words or more.
- *Tables.* A table in a chapter must teach something. Function inventories belong in Appendix C: a table of callers goes in §C.7 or a section after it, which `function_index.py` leaves alone and checks. When every row is Field's code, say so in the caption and drop the lineage column. State tables use the columns name, storage, meaning, writer and reader. Do not introduce a table by repeating its title.
- *Unexplained numbers.* The Introduction says that a tuned constant has no stated reason. Do not repeat it. Give a reason only when there is evidence or a useful inference.
- *Named blocks.* Write `FrameAI` → SetMouse for a block that Field only names in a comment, and `SetFireButton()` for a function.
- *Files.* A *level file* is the `.bsp`. A *waypoint file* is `map_dm6.qc` or its like. Do not write *map file* for either.
- *Words.* Desire is the raw value, score is what is maximized, price is an informal synonym for desire. A goal number is a group of items and a goal is one entity. Choosing a look target is not turning the view. The fire check runs every frame and the fire decision when it is due.
- *Links and versions.* Link to files in the Quake Bot Archive on its main branch. Give no commit numbers in the book.
- *Page size.* The print edition is A4 (8.27 × 11.69 in), not 6 × 9. The gutter is 1 in, the outer margin 0.9 in and the text 11 pt. Tables that cross a page repeat their header. Drawings do not float: each stays where the text introduces it. `layout.lua` chooses column widths and keeps titles with their tables, so leave the Markdown separator dashes plain.
