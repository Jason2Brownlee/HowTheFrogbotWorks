# How the Frogbot Works

**[Next chat — Write the waypoint file format appendix](next.md)** · [New idea](ad_hoc.md) · [Project guide](README.md)

How does the Frogbot decide, on each server frame, which movement keys, jump, fire and aim a player would use, and how does its QuakeC then play out those inputs as the engine would? How much of that skill is general logic rather than hand-placed map data and tuned numbers, and which parts are Field's own rather than id Software's QuakeC?

**9 finished** · 70 queued before further expansion · synthesis

## Route to publication

Frame the question → inspect evidence → build and test the argument → explain it → provide a short reading path → proof and publish. The number of sources and chapters sets the actual length.

[Past tasks](history.md) · [Machine queue](plan.json) · [Open issues](status.md)


### 03 Framework

- [Write the waypoint file format appendix](prompts/03_framework/appendix_waypoints.md)
- [Write the chapter's code walkthrough — Chapter 1 — One server frame for one bot](prompts/03_framework/core_01.md)
- [Write the chapter's code walkthrough — Chapter 2 — The waypoint graph and its route times](prompts/03_framework/core_02.md)
- [Write the chapter's code walkthrough — Chapter 3 — Noticing and choosing an enemy](prompts/03_framework/core_03.md)
- [Write the chapter's code walkthrough — Chapter 4 — Choosing what to go for](prompts/03_framework/core_04.md)
- [Write the chapter's code walkthrough — Chapter 5 — Following a route through the waypoints](prompts/03_framework/core_05.md)
- [Write the chapter's code walkthrough — Chapter 6 — Looking, aiming and firing](prompts/03_framework/core_06.md)
- [Write the chapter's code walkthrough — Chapter 7 — Moving like a player](prompts/03_framework/core_07.md)
- [Write the chapter's code walkthrough — Chapter 8 — Avoiding ledges, gaps and lava](prompts/03_framework/core_08.md)
- [Write the chapter's code walkthrough — Chapter 9 — Logic, data and constants across the whole bot](prompts/03_framework/core_09.md)
- Review · [Check the chapter against the code — Chapter 1 — One server frame for one bot](prompts/03_framework/code_check_01.md)
- Review · [Check the chapter against the code — Chapter 2 — The waypoint graph and its route times](prompts/03_framework/code_check_02.md)
- Review · [Check the chapter against the code — Chapter 3 — Noticing and choosing an enemy](prompts/03_framework/code_check_03.md)
- Review · [Check the chapter against the code — Chapter 4 — Choosing what to go for](prompts/03_framework/code_check_04.md)
- Review · [Check the chapter against the code — Chapter 5 — Following a route through the waypoints](prompts/03_framework/code_check_05.md)
- Review · [Check the chapter against the code — Chapter 6 — Looking, aiming and firing](prompts/03_framework/code_check_06.md)
- Review · [Check the chapter against the code — Chapter 7 — Moving like a player](prompts/03_framework/code_check_07.md)
- Review · [Check the chapter against the code — Chapter 8 — Avoiding ledges, gaps and lava](prompts/03_framework/code_check_08.md)
- Review · [Check the chapter against the code — Chapter 9 — Logic, data and constants across the whole bot](prompts/03_framework/code_check_09.md)
- [Decide whether running the bot would change the explanation](prompts/03_framework/compute.md)

### 05 Stability

- [Reconcile the whole walkthrough](prompts/05_stability/integrate.md)
- [Generate the file and function index appendix](prompts/05_stability/appendix_index.md)
- Review · [Retrace the bot from the code](prompts/05_stability/foundation_review.md)
- [Reconcile my reading of the argument](prompts/05_stability/author_framework.md)

### 06 Explanation

- [Explain this chapter to a programmer — Chapter 1 — One server frame for one bot](prompts/06_explanation/teach_01.md)
- [Explain this chapter to a programmer — Chapter 2 — The waypoint graph and its route times](prompts/06_explanation/teach_02.md)
- [Explain this chapter to a programmer — Chapter 3 — Noticing and choosing an enemy](prompts/06_explanation/teach_03.md)
- [Explain this chapter to a programmer — Chapter 4 — Choosing what to go for](prompts/06_explanation/teach_04.md)
- [Explain this chapter to a programmer — Chapter 5 — Following a route through the waypoints](prompts/06_explanation/teach_05.md)
- [Explain this chapter to a programmer — Chapter 6 — Looking, aiming and firing](prompts/06_explanation/teach_06.md)
- [Explain this chapter to a programmer — Chapter 7 — Moving like a player](prompts/06_explanation/teach_07.md)
- [Explain this chapter to a programmer — Chapter 8 — Avoiding ledges, gaps and lava](prompts/06_explanation/teach_08.md)
- [Explain this chapter to a programmer — Chapter 9 — Logic, data and constants across the whole bot](prompts/06_explanation/teach_09.md)
- [Work through my chapter notes — Chapter 1 — One server frame for one bot](prompts/06_explanation/author_chapter_01.md)
- [Work through my chapter notes — Chapter 2 — The waypoint graph and its route times](prompts/06_explanation/author_chapter_02.md)
- [Work through my chapter notes — Chapter 3 — Noticing and choosing an enemy](prompts/06_explanation/author_chapter_03.md)
- [Work through my chapter notes — Chapter 4 — Choosing what to go for](prompts/06_explanation/author_chapter_04.md)
- [Work through my chapter notes — Chapter 5 — Following a route through the waypoints](prompts/06_explanation/author_chapter_05.md)
- [Work through my chapter notes — Chapter 6 — Looking, aiming and firing](prompts/06_explanation/author_chapter_06.md)
- [Work through my chapter notes — Chapter 7 — Moving like a player](prompts/06_explanation/author_chapter_07.md)
- [Work through my chapter notes — Chapter 8 — Avoiding ledges, gaps and lava](prompts/06_explanation/author_chapter_08.md)
- [Work through my chapter notes — Chapter 9 — Logic, data and constants across the whole bot](prompts/06_explanation/author_chapter_09.md)
- [Show how to change or adapt the bot](prompts/06_explanation/transfer.md)
- Review · [Read as a programmer new to the code](prompts/06_explanation/reader_review.md)

### 07 Plain Language

- [Write the short route through this chapter — Chapter 1 — One server frame for one bot](prompts/07_plain_language/plain_01.md)
- [Write the short route through this chapter — Chapter 2 — The waypoint graph and its route times](prompts/07_plain_language/plain_02.md)
- [Write the short route through this chapter — Chapter 3 — Noticing and choosing an enemy](prompts/07_plain_language/plain_03.md)
- [Write the short route through this chapter — Chapter 4 — Choosing what to go for](prompts/07_plain_language/plain_04.md)
- [Write the short route through this chapter — Chapter 5 — Following a route through the waypoints](prompts/07_plain_language/plain_05.md)
- [Write the short route through this chapter — Chapter 6 — Looking, aiming and firing](prompts/07_plain_language/plain_06.md)
- [Write the short route through this chapter — Chapter 7 — Moving like a player](prompts/07_plain_language/plain_07.md)
- [Write the short route through this chapter — Chapter 8 — Avoiding ledges, gaps and lava](prompts/07_plain_language/plain_08.md)
- [Write the short route through this chapter — Chapter 9 — Logic, data and constants across the whole bot](prompts/07_plain_language/plain_09.md)
- [Write What We Know](prompts/07_plain_language/summary.md)
- [Write the personal preface](prompts/07_plain_language/preface.md)
- [Write A Final Word](prompts/07_plain_language/closing.md)
- [Build the reading guide](prompts/07_plain_language/introduction.md)
- Review · [Read only the short path, then verify it](prompts/07_plain_language/short_review.md)

### 08 Editorial

- [Resolve my end-to-end reading notes](prompts/08_editorial/author_book.md)
- [Audit citations and supporting material](prompts/08_editorial/references.md)
- [Copyedit and verify navigation](prompts/08_editorial/continuity.md)
- [Finish the three public entry points](prompts/08_editorial/public.md)
- Review · [Red-team the complete manuscript](prompts/08_editorial/final_review.md)

### 09 Publication

- [Set the edition metadata](prompts/09_publication/metadata.md)
- [Proof the reflowable EPUB](prompts/09_publication/ebook.md)
- [Proof the linked PDF](prompts/09_publication/pdf.md)
- [Prepare the release files and download links](prompts/09_publication/package.md)
- Review · [Verify the proposed release independently](prompts/09_publication/release_review.md)
- [Prepare the edition commit and tag](prompts/09_publication/release.md)
- [Verify the published edition](prompts/09_publication/verify_release.md)
