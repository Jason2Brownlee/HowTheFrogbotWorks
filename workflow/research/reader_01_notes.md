# Reader round 1: Jason's notes on the Introduction and Chapter 1

[Research guide](README.md) · [Style guide](../style.md) · [Plan](../plan.md)

Jason read the Introduction and Chapter 1 in the local Hugo site and sent informal notes on 20 December 2026 (reader_01). They are paraphrased here with the disposition of each. The notes file itself stays out of the repository.

## Chapter 1

| Note (paraphrase) | Disposition |
|---|---|
| The chapter defines a diagram vocabulary, then the book has almost no diagrams; he wants many. | **Adopted for Chapter 1**: five generated figures (frame timeline, how a bot joins, the second pass of `FrameAI`, the life cycle, the example bot's first 0.7 s). Later chapters: reader_02 to reader_09 (task text extended) and the style rule *Figures and tables in the reader round*. |
| Long tables of functions are boring; split them and show each where needed; perhaps flow diagrams; Tables 1.2 and 1.3 look important. | **Adopted**: the function table is split by stage into Tables 1.1 (every frame), 1.2 (load and join) and 1.7 (death and respawn); the `FrameAI` block table is split by pass into Tables 1.3 to 1.5 with linked chapter cells; the skill dial (now Table 1.6) is kept whole. Style rule added for later chapters. |
| The §1.6 sketch is not good enough; it must be a diagram in the vocabulary, as must every similar sketch in the book; Mermaid would do. | **Adopted** for §1.6 (Figure 1.4, with the `RemoveBot` edge). Other chapters' sketches: reader_02 to reader_09, already planned. **Mermaid declined**: it needs a script in the page and does not build in Pandoc; figures are editable SVGs from generators that check each edge against the source. |
| Should the diagram vocabulary move to an appendix or front matter, or go? It does not help him now. | **Adopted, moved**: the legend now sits, unnumbered, in the Introduction's section on reading the code (`#reading-the-code`); Chapter 1 gives a one-sentence key at its first figure and links there. |
| Do we need "Field's this and that"? Talk about the Frogbot instead, book-wide or only here. | **Adopted in part**: *Field* stays where authorship is the point (lineage labels, his comments and readmes); the program's own structures are *the Frogbot's*. Chapter 1 follows the rule; later chapters in their reader rounds. |
| Every function presented should get why, what and how in prose, the code, and a diagram abstraction. | **Adopted as a rule** (style guide). In Chapter 1, `FrameAI`, `AddBot` and the life-cycle functions now have figures; `StartFrame` has the frame timeline and `SetAttribs` its table. Later chapters: reader rounds; teaching passes refine. |
| Can Table 1.2 be split, with cross-references or a natural division? | **Adopted**: split by pass, each beside its pass, with links to the chapter or section that explains the block. |
| A picture of when things happen in time, as a summary near the end; no pictures in the first and last sections. | **Adopted**: Figure 1.5 in §1.7, the running example. Read "first and last sections" as the opening answer and *What this means in practice*, which stay figure-free; §1.1 keeps the frame timeline. If he meant §1.1 too, the timeline can move to the end of §1.4. |

## Introduction

| Note (paraphrase) | Disposition |
|---|---|
| Say how the book is laid out and how to read it, with a breakdown of the chapters; add a concluding chapter on what was learned, what was not covered and what could be. | **Deferred** to `introduction` (Build the reading guide). The concluding chapter is **done**: `90-conclusion.md` (task `preface`, 22 December 2026) says what was found, what was not covered and what could be studied next. |
| Give the methodology, how we look at the bot. | **Deferred** to `introduction`. |
| "Do all of it through the same controls a person would use" is wrong: other bots cheat and never use controls; the Frogbot is unique in emulating a player, which is why pro players prefer it. | **Adopted in part**: the sentence now presents player controls as the harder of two courses a bot program can take, without describing other bots. "Unique" and the reason for players' preference are **declined**: no recorded source tests either, and preference is outside the book's scope (project.md; C05 withdrawn). |
| "Only plays on maps annotated by hand": many waypoint libraries were released, the three shipped maps are an example (QuakeBotArchive `bin/frogbot`). | **Narrowed now, investigation queued**: the sentence now says Field shipped three maps compiled into the code and the bot needs compiled waypoints for any other. Which published waypoint files exist and which release can load them is the new task `waypoint_libraries`. |
