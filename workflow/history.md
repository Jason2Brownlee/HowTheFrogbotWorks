# Completed work

[Machine log](log.jsonl) · [Current status](status.md)

## 1. [Turn my notes into a working book](prompts/01_scope/seed.md)

Initialized the project as How the Frogbot Works (HowFrogbotWorks), a synthesis-mode code walkthrough of Frogbot 0.12c that asks how the bot turns each server frame into a player's movement, aim and fire commands and which parts are Field's rather than id's QuakeC. Replaced the README, both landing pages and the introduction, set hugo.toml and book.json, wrote the live project instructions, brief, book conventions, sources L01-L06 and claims C01-C06, and replaced the generic research queue with a leaner plan built around a code inventory, lineage diff and a code check per chapter.

**Decisions**

- Mode synthesis: the answer reconciles source, base QuakeC, readmes and the release history; no extension or experiment is needed.
- Anchor release 0.12c, with 0.13 as labeled contrast (assumption A1). Asked Jason on a decision card; the inventory task's diff can reopen it.
- Base QuakeC is left open between id's 1.06 and the QuakeWorld QuakeC because the 0.12 series also targets QuakeWorld; the lineage task decides by diff.
- Proposed identity HowFrogbotWorks, https://github.com/Jason2Brownlee/HowFrogbotWorks and https://jasonbrownlee.me/HowFrogbotWorks/; not verified, so book.json repository and website stay blank.
- Lean plan at Jason's request: removed scope_review, select, source, evidence_map, evidence_review, adversary, the six computation tasks, visual (merged into teach) and title_review; added lineage, history, usage and a per-chapter code_check gate; retitled search as the code inventory.
- Later chats store the GPL 0.12c source under workflow/code/ once the license text is verified, so chapter chats need no new attachments.
- Added a one-entry References page so the introduction's author-year citations resolve.

**Checks**

- make begin succeeded; workflow/next.md and plan.json both named seed.
- Read Brownlee's Frogbot essay in full from raw.githubusercontent.com (main branch, 18 Dec 2026, sha256 recorded in L01) to check every factual statement in the landing pages and introduction. No Frogbot archive or base QuakeC was inspected.
- python3 workflow/publication/book.py check passed.
- python3 workflow/tools/web.py check passed (layouts present, one chapter-toc, math delimiters intact).
- python3 workflow/tools/test_pack.py exited 0.
- Hugo is not installed in this environment, so make test-site and make site were not run; the rendered site is unverified.

**Open**

- Confirm the anchor release (0.12c recommended over 0.13) on the decision card; the inventory diff can reopen it.
- Conflict: the seed notes say development took about 6 months; Brownlee's essay says about one year in 1998 and dates work from Nov 1997 to Apr 1999. The history task resolves it with dated facts.
- Current use in engines, distributions and mods (C05) is unverified and attributed to Brownlee in the introduction; the usage task checks it.
- Pre-0.12 releases ship without source, so lessons from earlier versions are limited to readmes and announcements.
- GPL permission text has only been seen as quoted in the essay; the inventory task must find it in the archives or the original announcement before storing source in the repository.
- Proposed repository and site URLs are not created or verified.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.

