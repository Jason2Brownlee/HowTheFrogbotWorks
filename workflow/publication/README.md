# From Hugo to a released edition

[Workflow](../README.md) · [Edition metadata](book.json) · [All commands](../commands.txt)

The same files under `content/docs/` drive the web, linked PDF, reflowable EPUB and optional print-only interior. The starter has a small disposable introduction. Neither a fixed chapter count, an equation nor a cover is required for a preview. Only the download and tag stages require completed release fields.

## Tools

| Job | Tools |
|---|---|
| Handoffs, checks, models and assembly | Make and Python 3.11+ with the standard library. |
| Web | A recent Hugo with the current layout system. Target Hugo 0.158 or newer. The [bundled layouts](../../layouts/) include Hugo’s passthrough math hook, the chapter title partial and the contents shortcode. The head partial loads the KaTeX stylesheet from jsDelivr only on pages with math. No theme checkout is needed. |
| EPUB | Pandoc 3.1.11.1 or a compatible newer version with Lua and EPUB 3. Use EPUBCheck for a separate standards check. |
| PDF | Pandoc, XeLaTeX, latexmk, Latin Modern and the packages in [paperback.tex](paperback.tex), typically a full MacTeX or TeX Live install. Inkscape 1.x for SVGs. |
| Print derivative | PyMuPDF in the Python environment selected for Make. |

Use `make help` for targets. Example overrides are `make books INKSCAPE=/Applications/Inkscape.app/Contents/MacOS/inkscape` and `make paperback PYTHON=.venv/bin/python`. On macOS an existing Python 3.12 environment is suitable. Use a dedicated environment for optional dependencies.

## Hugo and Git

See [the one-time setup procedure](../setup.md) or run `make setup`. The first project ZIP is ready to build. Use the included root layouts and keep them under version control. For a site-specific chat, attach the output of `make zip-full` if the normal task prompt does not already include them.

- The page template renders content before looking for the math flag. The [passthrough hook](../../layouts/_markup/render-passthrough.html) converts inline and block math to HTML and MathML. The [head partial](../../layouts/_partials/docs/inject/head.html) uses the flag to load the KaTeX stylesheet only where required. See [Hugo’s math reference](https://gohugo.io/functions/transform/tomath/).
- The [chapter title partial](../../layouts/_partials/docs/inject/content-before.html) supplies the H1 from the page title. The home template supplies its own title. Keep both out of the Markdown body.
- The [contents shortcode](../../layouts/_shortcodes/chapter-toc.html) is used once on `content/_index.md`. It follows the weights of pages under the configured book section. Keep the separate synopsis in `content/docs/_index.md` focused on the reader.
- `make test-site` renders a small disposable site with your Hugo executable. It checks a single H1, weighted contents, inline and display math, and the presence or absence of the stylesheet. `make site` builds the actual manuscript.

## While writing

Run `make serve` and open <http://localhost:8889/>. The preview uses the local root even if the deployed URL includes a project name. `make site` renders into `build/site/`. Set `baseURL` with a trailing slash. Use a root-relative `/figures/f01_name.svg` in book Markdown. The image hook resolves it beneath the configured base. Use ordinary relative Markdown filenames for chapter links. See the Hugo references for [template lookup](https://gohugo.io/templates/lookup-order/), [link hooks](https://gohugo.io/render-hooks/links/) and [configuration](https://gohugo.io/configuration/all/). Put companion assets in static. Never publish workflow as Hugo content.

Run `make check` throughout. It checks the queue and archived prompts, generated records, TOML syntax, page order, numbered headings, chapter-local footnotes, explicitly anchored links, figure references, file existence and basic SVG structure. It checks the Markdown conventions in the style guide, not every legal Markdown construct. It cannot judge scientific support, visual geometry or external link availability. `make test` runs isolated fixtures including manual and bulk edits, an ad hoc task, repair, stale update, source and chapter expansion, note handling and seeded reproduction.

Use `make manuscript` for a combined `build/manuscript.md` without the two landing pages. Each book file is included in numeric weight order. The assembler makes local anchors and footnotes unique across the book, rewrites destinations and inserts print-only matter transitions. Keep example code in fences. Keep all reader links to headings explicit. Source paths, figures and linked text must stay synchronized.

## Reader and print proofs

- `make epub` creates `build/ebook.epub`. The local check inspects archive integrity, spine order, packaged content, resources and internal XHTML destinations. It places the copyright before the visible navigation page. Use `make epubcheck` separately. Inspect reflow, table widths, math, links and note returns in an actual reader such as Apple Books. Reimport the new file if a reader caches the previous one. For Kindle, separately inspect conversion and navigation.
- `make pdf` creates `build/manuscript.pdf`. Figures are converted to vector PDFs with text outlined. Look for overfull boxes, missing characters, broken references and bad page breaks. The page is A4 (8.27 × 11.69 in) with a 1 in gutter, set in [paperback.yaml](paperback.yaml). A code line wider than the page wraps after a ↪ mark, which the copyright page of the PDF explains. If the build stops, the reason is the first line that starts with a file name and a line number near the end of `build/manuscript.log`. Check the PDF at actual trim size and in grayscale. Preserve the full visible URLs needed on paper.
- `make books` builds both reader files. Builds do not perform research runs. Normal build output is quiet. See `build/latexmk.log`, `build/manuscript.log` and `build/figures/*.log` for details.
- `make paperback` derives a noninteractive `build/paperback.pdf` from the linked reading copy. It checks embedded fonts, even page count, A4 page size, KDP's page limits, gutter and outer margins, text and rendered equivalence after stripping links and annotations. It does not certify a vendor submission. Verify current platform specifications, gutter, physical proof and cover separately. No wraparound cover is produced.

Configuration is centralized in [book.json](book.json), the two Pandoc defaults files [ebook.yaml](ebook.yaml) and [paperback.yaml](paperback.yaml), [ebook.css](ebook.css), [layout.lua](layout.lua) and [paperback.tex](paperback.tex). The date is ISO YYYY-MM-DD. Supply an optional short running title, an edition identifier, rights wording, the canonical website, repository, a version such as v1.0 and optionally a project-relative JPEG or PNG cover path. Leave unconfirmed fields empty and `ready` false during development. Do not add a fictitious identifier or date to make a preview work.

## Prepare the edition

After confirming the metadata, set ready true and synchronize the copyright, byline, synopsis and public pages. Run `make downloads`. This deliberately refreshes `static/downloads/manuscript.pdf` and `static/downloads/ebook.epub`. Keep those binaries in the release commit. Build output and the private working ZIP stay ignored. Link the homepage to `downloads/manuscript.pdf` and `downloads/ebook.epub`. Use `static/downloads/…` from the repository README. Replace draft notices with confirmed publication information. Inspect the staged binaries themselves before tagging. A PDF or EPUB rebuild can change container metadata. Do not rebuild the already reviewed release by accident.

## Publish deliberately

The release chat prepares commands for the author. Install its update and complete all manual edits first. Review `git status` for extra files or private notes. Use the correct branch and verify that origin points at the intended repository. Stage only the intended files. Include other deliberate project assets if any.

```sh
make check
make site
git status --short
git remote -v
git add README.md .gitignore Makefile hugo.toml content layouts static workflow
git diff --cached --stat
git diff --cached --check
git commit -m "Publish the reviewed edition"
make tag
git push origin HEAD
make push-tag
```

The two tag targets read the confirmed version in book.json. They require a clean tree, tracked downloads and both sets of public links. The push target checks that the local tag points at HEAD and sends only that tag. Neither command runs during a build. Do not move an existing public tag. Issue a new patch version for a corrected publication. Your hosting setup must serve the rendered Hugo site. A Git tag alone does not deploy it.

Check the live book and download both files. Compare their SHA-256 digests to the exact tracked binaries. Use this local evidence in the final verification chat.

```sh
git rev-parse HEAD
git describe --tags --exact-match
git ls-remote --tags origin
shasum -a 256 static/downloads/*
```

Record the public URLs, tag, commit, file hashes, verification scope and any remaining limitations. The final verification receipt can live in a later administrative commit without moving the edition tag.
