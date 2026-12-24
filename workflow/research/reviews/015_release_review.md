# Review 015: verify the proposed v1.0 release (release_review)

Scope: the project ZIP, a Hugo build, `static/downloads/manuscript.pdf`, `static/downloads/ebook.epub`, the edition metadata, the public repository's `main` branch and the live site. Checks were run and findings formed before review 014 and the package receipts were opened. The inherited open-issue list was seen earlier, because `make begin` copies it into the report; it already named the cover questions.

Verdict: `sound`. The two reader files need no rebuild and were not changed.

## The files verified

| File | Bytes | SHA-256 |
|---|---:|---|
| `static/downloads/manuscript.pdf` | 4902993 | `b7837f91762cbeaf6ca0bc533469d8b8b118daea41edd86a1641e3348e5f8fcd` |
| `static/downloads/ebook.epub` | 641982 | `b0b6c236e84356172709cdb936b5edbb469359745616447c9314c01a4a9a2e8a` |

## Findings

1. **The edition is already online, and it is untagged.**
   - Location: branch `main` at `6d214fca2b45e0ac31d61b1b6f42490eb19ff50a`; <https://jasonbrownlee.me/HowTheFrogbotWorks/>.
   - Consequence: the plan treats publication as still to come, and project.md records the earlier state. Any later change to a reader file would alter a public v1.0.
   - Source: every file in the `main` archive equals the project ZIP, except the ignored `dev/`. A local minified Hugo 0.173.0 build equals the served pages and assets byte for byte (the empty `.gitkeep` is not served). `git ls-remote` lists no tag.
   - Correction: record the state in project.md, and point the `release` task at tagging what is there.
   - Acceptance test: project.md and the `release` task state the commit, the live files and the missing tag.
2. **`make test` failed since the cover was configured.**
   - Location: `workflow/tools/test_pack.py`, `setUp`.
   - Consequence: the regression suite stopped with "Configured cover missing". The fixture copies book.json but not the cover. The book build is unaffected.
   - Correction: clear the cover field in the fixture's own copy.
   - Acceptance test: `make test` exits 0.
3. **Two artwork originals are public, though nothing links to them.**
   - Location: `static/QuakeCharacter.png` (2.7 MB) and `static/HowTheFrogbotWorksKindle.png` (2.3 MB).
   - Consequence: Hugo serves everything in `static/`. The first file carries embedded provenance data naming ChatGPT's image generator and a creation time. No personal data was found in it. This is housekeeping and does not block the release.
   - Correction: Jason's choice, since he supplied the files and the installer cannot delete. Nothing in the book or its builds uses them.
   - Acceptance test: if moved out of `static/`, `make site` and `make check` still pass.

## Matched-set checks

- **PDF.** Rebuilt from this source with XeLaTeX and Inkscape. The extracted text is identical over 346 pages, and so is the outline of 200 entries. Rendered at 36 dpi, 49 pages differ; the one compared closely (xxvi) differs only in the substitute for Arial in its figures. All 2,115 links resolve inside the file or lead to 38 web addresses. The rebuild printed no overfull boxes, missing characters or reference warnings. All pages were scanned as thumbnails, not read.
- **EPUB.** EPUBCheck reported no errors or warnings. The text equals a rebuild, except that the vectors in Chapters 7 and 8 are bold italic in the release and bold upright in the rebuild (different Pandoc versions). All 53 figures and the cover equal the source files.
- **Site.** 24 pages, one H1 each, alt text on every image, and no broken internal link, fragment or asset.
- **Metadata.** Title, subtitle, author, date, version, rights and identifier agree wherever the site home, README, copyright page, PDF and EPUB state them.
- **Content.** No placeholder, draft notice, credential, email address or local path was found by pattern search outside the stored source trees. `dev/` is ignored and is not in the public repository.
- **Qualifiers.** The entry pages, closing chapter, Appendix A and the start of Chapter 9 agree on the counts (274 rows; 45, 47 and 8 per cent), the 107 maps, the two maps run, the unplayed duel and the untested play against people. `partition.py`, `check_excerpts.py`, `check_citations.py`, `function_index.py --check` and `make compare` pass.
- **External links.** The 25 other addresses that answered directly returned content. The repositories outside this project answered `git ls-remote`. The three news pages were read through a fetch service, two of them from stored copies, and support the citations.

## Not tested

Apple Books, Kindle, Kobo and other readers; a paper proof or KDP upload; browsers other than Chrome; a repeat of the chapter-level source review.
