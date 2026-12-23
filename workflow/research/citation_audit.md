# Citation audit, 22 December 2026

Every author-year citation was matched to the bibliography by `workflow/tools/check_citations.py` (71 citations, 31 entries, none unmatched or uncited; a planted bad key and a planted unknown author were both reported). The originals were retrieved again and compared by script.

## Rechecked against originals

- 27 archives: 26 match the recorded SHA-256; `fbca092kt.txt` had no digest and now does (L35). All 24 archive links printed in the book exist at Quake Bot Archive commit 8113130 or Quake Official Archive commit 4722852.
- Quotations in Appendix A, the Introduction, Preface and Chapters 1 to 9 were searched for in the retrieved files. Misses were figure labels, our own words or lines split by the search, and each remaining quotation was found by hand in its source.
- 290 `file.qc` line locators lie inside the stored source files; where a function is named directly before its locator, the lines fall in it.
- The first and last line of each numbered engine locator in Chapters 4, 7 and 8 were read at id-Software/Quake commit bf4ac42. All point where the book says.
- The two Blue's News items and the GPL notice were read through a fetch tool from stored copies, not the raw pages.

## Corrections

| Finding | Repair |
|---|---|
| Copyright page cited id Software 1999a and 1999b; neither had an entry | 1999 (engines and QuakeWorld QuakeC) and a new entry, 2012 (Quake-Tools: qcc and QuakeC 1.01). The repository dates from 2012 and says only that the code was "updated long ago to be GPL", so L08's "in 1999" had no support |
| §A.2 blamed the jump bug's severity in QuakeWorld on lack of testing | The readme blames 18.2 server frames a second; untested is a separate remark. Reworded and quoted |
| §A.4 called 1.01kt final ParboiL's last release | The latest of his builds in the archive |
| §A.4 "only a few lines each" | A whitespace-insensitive diff gives 6, 13, 44 and 46 changed lines (`route_calc.qc` 451): "fewer than fifty" |
| §A.4 "the converted files keep the copyright lines" and "46 functions" | At aca79c32, 25 files carry the conversion line and 16 name Field. Two simple name matches gave 45 and 44, so the text says "more than forty" |
| FBEdit entry said the author is unknown | Its help file names none, but Field's 0.12c readme credits Tony Browneller. Date marked as a file date |
| Introduction called 1.06 "the last one for the original game" | No source in hand; replaced by its date |
| §2.3 and §4.3 rested on the NetQuake engine only | QuakeWorld's `SV_LinkEdict` (`world.c` 383-399) and `pr_exec.c` 621-622 do the same; both now cited |
| Bibliography's list of engine files omitted `world.c`, `pr_exec.c` and `sv_main.c`, and listed an uncited WinQuake `pr_cmds.c` | List matches the text |
| Field 1998d cited only inside a range | Each readme cited by its own key |

The glossary gained NetQuake and QuakeWorld and names the five classes under *Decisive input*. The book has no separate thematic evidence appendix: release evidence is in Appendix A, the format and package evidence in Appendix B, and the comparison method and its limits in §C.2.

The book gives no commit numbers (style.md, Jason's end-to-end notes). The bibliography identifies repository copies by date, and the exact commits are in sources.json: archive L10, id's engines L22 and L23, Quake-Tools L08, KTX L15, nQuake L16, ezQuake L17, FTEQW L18.

## Not available

No copy of 0.11, 0.12a or `frogbot_demo.zip`; the February 1998 Metropolis interview; the announcement of 0.13. None is cited as read.
