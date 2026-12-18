# How the Frogbot Works

**[Next chat — Draw the boundary of the code walkthrough](next.md)** · [New idea](ad_hoc.md) · [Project guide](README.md)

How does Frogbot 0.12c turn each server frame into the movement, aim and fire commands a player would give, and which parts of that machinery are Field's own rather than id Software's original QuakeC?

**1 finished** · 36 queued before further expansion · synthesis

## Open decisions and checks

- Confirm the anchor release (0.12c recommended over 0.13) on the decision card; the inventory diff can reopen it.
- Conflict: the seed notes say development took about 6 months; Brownlee's essay says about one year in 1998 and dates work from Nov 1997 to Apr 1999. The history task resolves it with dated facts.
- Current use in engines, distributions and mods (C05) is unverified and attributed to Brownlee in the introduction; the usage task checks it.
- Pre-0.12 releases ship without source, so lessons from earlier versions are limited to readmes and announcements.
- GPL permission text has only been seen as quoted in the essay; the inventory task must find it in the archives or the original announcement before storing source in the repository.
- Proposed repository and site URLs are not created or verified.
- The Hugo site has not been rendered in this chat; run make test-site and make site locally.

## Latest work

- [Turn my notes into a working book](prompts/01_scope/seed.md) — Initialized the project as How the Frogbot Works (HowFrogbotWorks), a synthesis-mode code walkthrough of Frogbot 0.12c that asks how the bot turns each server frame into a player's movement, aim and fire commands and which parts are Field's rather than id's QuakeC. Replaced the README, both landing pages and the introduction, set hugo.toml and book.json, wrote the live project instructions, brief, book conventions, sources L01-L06 and claims C01-C06, and replaced the generic research queue with a leaner plan built around a code inventory, lineage diff and a code check per chapter.

[Full history](history.md) · [Plan](plan.md)
