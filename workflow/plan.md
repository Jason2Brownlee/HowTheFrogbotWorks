# How the Frogbot Works

**[Next chat — Draw the boundary of the code walkthrough](next.md)** · [New idea](ad_hoc.md) · [Project guide](README.md)

How does Frogbot 0.12c turn each server frame into the movement, aim and fire commands a player would give, and which parts of that machinery are Field's own rather than id Software's original QuakeC?

**1 finished** · 36 queued before further expansion · synthesis

## Route to publication

Frame the question → inspect evidence → build and test the argument → explain it → provide a short reading path → proof and publish. The number of sources and chapters sets the actual length.

[Past tasks](history.md) · [Machine queue](plan.json) · [Open issues](status.md)


### 01 Scope

- [Draw the boundary of the code walkthrough](prompts/01_scope/boundary.md)
- [Settle the title and repository identity](prompts/01_scope/identity.md)

### 02 Evidence

- [Inventory the releases and source code](prompts/02_evidence/search.md)
- [Separate Field's code from id's QuakeC](prompts/02_evidence/lineage.md)
- [Write the release history appendix](prompts/02_evidence/history.md)
- [Check where the Frogbot is used today](prompts/02_evidence/usage.md)

### 03 Framework

- [Map the code onto chapters](prompts/03_framework/map.md)
- [Fix a running example and the diagram vocabulary](prompts/03_framework/example.md)
- [Write the chapter's code walkthrough](prompts/03_framework/core.md) (expands later)
- Review · [Check the chapter against the code](prompts/03_framework/code_check.md) (expands later)
- [Decide whether running the bot would change the explanation](prompts/03_framework/compute.md)

### 05 Stability

- [Reconcile the whole walkthrough](prompts/05_stability/integrate.md)
- Review · [Retrace the bot from the code](prompts/05_stability/foundation_review.md)
- [Reconcile my reading of the argument](prompts/05_stability/author_framework.md)

### 06 Explanation

- [Explain this chapter to a programmer](prompts/06_explanation/teach.md) (expands later)
- [Work through my chapter notes](prompts/06_explanation/author_chapter.md) (expands later)
- [Show how to change or adapt the bot](prompts/06_explanation/transfer.md)
- Review · [Read as a programmer new to the code](prompts/06_explanation/reader_review.md)

### 07 Plain Language

- [Write the short route through this chapter](prompts/07_plain_language/plain.md) (expands later)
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
