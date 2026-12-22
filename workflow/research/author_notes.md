# End-to-end reading notes: what happened to each one

[Research record](README.md) · [Style](../style.md) · [Plan](../plan.md)

Source: Jason's notes file end-to-end-notes.txt, two parts (his own notes, then "more suggestions from a fresh read"). Dispositions: **done**, **part** (the rest is queued or declined, with the reason), **queued** (task id in plan.json), **no** (not adopted, with the reason). Jason allowed larger notes to become tasks, so chapter rewrites are queued ahead of the final editorial audit instead of being rushed here.

## Jason's own notes

| Note | Disposition |
|---|---|
| About the author page | done: 99-about-the-author.md, from jasonbrownlee.me. Written in the first person. |
| Copyright page (GPL code, QuakeC 1.06, LLM line, online link and repository) | done: 00-copyright.md. Final rights wording stays with the metadata task. QuakeC 1.06 carries no license text, and the page says so. |
| Ask readers for corrections | done: 99-about-the-author.md#feedback, with pointers in the Introduction and §A.1. The email address is not printed; the page sends readers to the website for it. |
| Bibliography: each release on its own, direct links, no commits, add the archive | done: links use the archive's main branch. Physics 0.00 and 0.01 share a readme and an entry but have separate links. |
| PDF: A4, table headers repeated, images where intended | queued: pdf. KDP accepts 8.27 × 11.69 in, 24 to 780 pages in black on white (KDP help G201834560, read December 2026). print_pdf.py and paperback.yaml still assume 6 × 9. |
| Limits of the method in the Introduction | done: #limits. The premise is narrowed: short bots-only trials and a small turning model were run, so "just reading" would be untrue. |
| Name the QuakeC compared with | done: once, in 00-introduction.md#versions. It is 1.06 and id's QuakeWorld QuakeC of 1999, whichever is closer for each function. |
| Diagram vocabulary to its own page; confirm use | done: 00-diagram-key.md, six kinds. Side views made it seven in rewrite_07_08. Removed two unused roles (0.13-only box, refused link). Added direction diagrams and the "position unknown" outline. |
| All figures follow the vocabulary | done: all 43 inspected. Figure 6.3 had state boxes in a code figure and was fixed. |
| Short route list redundant | done: three steps and a three-chapter version. |
| Look-up table without the repository | done: repository named on the copyright page only (and where §2.6 and §9.1 name a script). |
| Reader assumptions | done: 00-introduction.md#readers. |
| QuakeWorld source: define once, use official GPL engine source, not MVDSV | done: the book already read only id's engine source. MVDSV appears only in Chapter 9, as the server the trials ran on, and is now in the bibliography. |
| Figure 1.4 does not follow the vocabulary | no change to the figure: it is a state diagram, one of the declared kinds. The old key hid that kind; the new page gives it its own section. |
| Mention the Frogbot editor that makes waypoints | done with a correction, §2.11: *Frogbot Editor* (FBEdit, 1998) edits .bot name and color files, not waypoints. Waypoints were made in the game by the MANUAL build's editor. |
| Figure 5.1 does not follow the vocabulary | done: it is a state diagram, redrawn more cleanly. |
| Indented snippets to the margin, all chapters | done: 42 excerpts. check_excerpts.py accepts one uniform shift. |
| Chapter 6 long tables; Table 7.11 (still 7.11) long | Chapter 6 done: the longest tables are split by part (Tables 6.11 to 6.15). Table 7.11 done: split by part into Tables 7.9 to 7.11, rewrite_07_08. |
| Appendix A: 0.11 file name, 0.12a missing, archive links | done: both rows marked missing. New date for 0.12 from Blue's News, 17 October 1998. |
| Chapter references are links | done: 166 plain mentions linked. |
| "In 0.13" headings | done: "What changed in Frogbot 0.13". |
| Code snippets not on black | done: hugo.toml, light highlight style. |
| No commit numbers | done throughout. |

## Highest priority

| Note | Disposition |
|---|---|
| QuakeC primer | done: 00-quakec-primer.md. |
| Architecture before the trace | done: 00-introduction.md#architecture and f43. |
| Algorithm before implementation | done: §1.4; Chapters 2 to 8 in rewrite_02 to rewrite_07_08. |
| Fewer reference tables | part: Chapter 2's four function inventories are now §C.7, Chapter 3's two are §C.8, Chapter 4's three are §C.9 Chapter 5's seven are §C.10 and Chapter 6's are §C.11, with its contract tables. Chapter 7's four are §C.12 and Chapter 8's four §C.13. |
| Break up long paragraphs | done: Chapters 1 to 9 have none of 150 words or more left. |
| Exceptional cases out of the normal account | done: §1.2 and Chapters 3 to 8. |

## Introduction and terminology

| Note | Disposition |
|---|---|
| Shorten the Introduction; summary optional and after it; release history out; NetQuake and QuakeWorld explained | done. |
| Glossary | done: 97-glossary.md. |
| Three meanings of think | done: §1.1. |
| world as a sentinel; dropper; naming convention | done: primer. §1.2 links to it. Chapters' own repeats of the naming rule go in the rewrite tasks. |

## Chapter 1

All done: two collections and pool (§1.2), 24-player limit in its own subsection, pass subheads and pseudocode (§1.4), clocks (Table 1.6), fire check against fire decision, angular velocity moved to §6.9, §1.7 simplified.

## Chapters 2 to 8

| Note | Disposition |
|---|---|
| Ch. 2: all nine notes | done: rewrite_02. §2.1 opens with the graph (Figure 2.1), §2.2 defines zone, sub-zone and goal number and states the three questions, §2.3 works one box and point (the other entity rules are in §B.2), §2.4 shows m121 one statement per line, §2.6 opens with relaxation on four vertices (Table 2.8), §§2.6 and 2.7 separate exact times from the lookup, §2.7 opens with the m121-to-m58 sum (Table 2.10), §2.8 separates goal number from goal. |
| Ch. 3: four pieces of state together | done: 00-introduction.md#architecture, and worked at the start of §3.2 (rewrite_03). |
| Ch. 3: numerical enemy choice; invalid spawn moved | done: rewrite_03. Table 3.3 scores three opponents; the spawn case is in §4.3. |
| Ch. 3: look target against turning; Figure 3.6 setup | done. |
| Ch. 4: all seven notes | done: rewrite_04. §4.1 opens with six steps, then the score formula and its plot (moved from §4.5); desire, travel time and score are used throughout and *price* is introduced once; Table 4.7 replaces the rating paragraph and Table 4.8 follows the base rating to `.firepower`; Table 4.15 scores a health box and a rocket launcher in three plans; the enemy paired with itself has its own heading in §4.7. |
| Ch. 5: marker_touch against frogbot_marker_touch; symbols; two meanings of .arrow_time; numbered cases (now Table 5.6) | done. |
| Ch. 5: three-marker trace; early flag table; §5.5 subsections; LOOKAHEAD demonstration | done: rewrite_05. Table 5.1 gives the flags without bit values, Table 5.2 the trace, §5.5 has the five named subsections, and LOOKAHEAD is shown in §5.1 in words and in Figure 5.2 and Table 5.5 with the missing 0.5190 s. |
| Ch. 6: split in two | done as two marked parts, *Looking and aiming* (§§6.1 to 6.5) and *Choosing a weapon and firing* (§§6.6 to 6.10): rewrite_06. Not two chapters, because Chapters 7 to 9, Appendix C and every figure number would move for no gain in what the reader learns. |
| Ch. 6: seventh skill setting; numbered settling table (Table 6.8) | done. |
| Ch. 6: other notes | done: rewrite_06. Table 6.1 separates desired aim, actual view and firing test; §6.4 opens with the mouse as a feedback controller and Table 6.5 traces one turn; Table 6.7 is the ordered weapon choice; Table 6.8 works one refused and one fired shot. |
| Ch. 7 and 8: chronology of the duel | done. |
| Ch. 7: flag trace; engine comparisons; steering drawing | done: rewrite_07_08. Table 7.4; subsections in §§7.4 and 7.7 with Table 7.5; Figure 7.3. |
| Ch. 8: three velocities; probe drawing; platform; flight pseudocode; landing test | done: rewrite_07_08. Table 8.1 and #commit; Figure 8.2, a new kind of figure (side view) with its own key; #platform-trick; §8.6 opens with pseudocode; #landing-clearance and #self-rejection with Table 8.6. |

## Chapter 9 and appendices

| Note | Disposition |
|---|---|
| Unit of counting earlier; no "how often"; door table (Table 9.3); three changes promoted (§9.8) | done. |
| Level file against waypoint file | done: 88 places. |
| Alphabetical function index; exact links | done: §C.6 and an *Explained in* column, chosen by function_index.py from the text. 21 functions link to a chapter because no one section covers them. |

## Consistency

| Note | Disposition |
|---|---|
| Standard chapter ending | done, Chapters 1 to 8. |
| "Code named once" | done: "Other implementation details", with subheads or a list in Chapters 1, 2, 7 and 8. |
| 0.13 sections into one appendix | no: each is now the last, skippable section of its chapter, which is the order the same notes ask for. An appendix would separate each change from the code it changes. |
| Repeated "no reason given" | part: the Introduction makes it the default. The remaining sentences go in the rewrites. |
| Table introductions and Chapter 5 titles | done for Chapters 5 and 6. |
| State table columns; lineage columns; named blocks | rule in style.md; applied in the rewrites. |
| Closing braces in abbreviated listings | done for §1.4; the rest in the rewrites. |
| §C.5.18 sentence | done, in the generator. |
| Repeated "hand trace" sentence | done: prominent once in the Introduction. |

"Where I would start" promises five changes and lists four. The fifth is missing from the file.

## Numbering changes

Table 1.6→1.7, 1.7→1.8, 1.8→1.9; 5.7→5.8 and so on to 5.14→5.15; 6.8→6.9 and so on to 6.16→6.17; 9.3→9.4, 9.4→9.5, 9.5→9.6. Anchors did not change. Older notes and receipts use the old numbers. In rewrite_04, by anchor: Tables 4.1, 4.4 and 4.15 became C.35, C.36 and C.37; 4.2→4.1, 4.3→4.2, 4.5→4.3, 4.6→4.5, 4.7→4.6, 4.8→4.9, 4.9→4.10, 4.10→4.11, 4.11→4.12, 4.12→4.13, 4.13→4.14, 4.14→4.16, 4.16→4.17, 4.17→4.18; new 4.4, 4.7, 4.8, 4.15. Figures 4.1→4.2, 4.2→4.3, 4.3→4.4, 4.4→4.5, 4.5→4.6, 4.6→4.7, 4.7→4.1. In rewrite_05, by anchor: Tables 5.1, 5.3, 5.4, 5.6, 5.8, 5.10 and 5.13 became C.38 to C.40, and the one row of 5.12 joined 5.4; 5.2→5.3, 5.5→5.4, 5.7→5.6, 5.9→5.7, 5.11→5.8, 5.14→5.9, 5.15→5.10; new 5.1, 5.2, 5.5. Figures 5.1 to 5.3 keep their numbers, and 5.2 is redrawn as a map view. In rewrite_06, by anchor: Tables 6.1, 6.6, 6.7, 6.9, 6.10 and 6.11 became C.41 to C.43 and C.45, 6.13 became C.44 and 6.14 became C.45; 6.2 to 6.4 keep their places, 6.5 is prose, 6.8→6.6, 6.12→6.9 (what the bot relies on; the contracts themselves are C.43), 6.15→6.10, 6.16→6.11 and 6.12, 6.17→6.13 to 6.15; new 6.1, 6.5, 6.7, 6.8. Figures 6.1 to 6.3 keep their numbers. All old anchors survive, on headings where the table moved. The three worked changes moved from the practical section to §9.8, and the 0.13 section of Chapter 9 from §9.8 to §9.9. In rewrite_07_08, by anchor: Tables 7.1, 7.5, 7.6 and 7.7 became C.46 and C.47, and 8.1, 8.3, 8.5 and 8.6 became C.48 and C.49; 7.2 to 7.4→7.1 to 7.3, 7.8→7.6, 7.9→7.7, 7.10→7.8, 7.11→7.9 to 7.11; new 7.4, 7.5. 8.2→8.2 to 8.4, 8.4→8.5; 8.7 to 8.9 keep their numbers; new 8.1, 8.6. Figures 7.3→7.4 and 8.2→8.3; new 7.3 (f45) and 8.2 (f46). All old anchors survive.

## Short path

Reread after the edits: What We Know, nine openings, nine endings, A Final Word. Only one claim changed: "how often" became a share of the recorded inputs in all three places. The order of the endings changed, so focus.py stops at the next heading.
