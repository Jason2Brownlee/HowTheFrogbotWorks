# How the Frogbot Works

**[Read the introduction](content/docs/00-introduction.md)** · [Synopsis](content/docs/_index.md) · [Workflow](workflow/README.md)

*Working draft. The book is in active development.*

*Reading the Source Code of a 1998 Quake Bot.* The Frogbot is Robert Field's QuakeC bot for Quake and QuakeWorld, written to move and fight like a human player. Its source code is available under the GPL. This book reads the last stable release, version 0.12c, and explains how it works, using short code excerpts, call graphs, state diagrams and plain prose.

It is written for programmers with an interest in Quake who want to understand the bot, and for QuakeC programmers who want to change it or adapt it to a mod.

## Read and explore

- [Book home](content/_index.md) and [synopsis](content/docs/_index.md)
- [Companion repository on GitHub](https://github.com/Jason2Brownlee/HowTheFrogbotWorks)
- [Manuscript](content/docs/) and [figures](static/figures/)
- [Research and evidence](workflow/research/README.md), including [sources](workflow/research/sources.md) and [claims](workflow/research/claims.md)
- [Computational methods and results](workflow/models/README.md)
- [Publication guide](workflow/publication/README.md)
- [Editorial workflow](workflow/README.md) with the [current task](workflow/next.md)

## Working locally

Use Python 3.11 or later and Make. The reading site uses Hugo with the included [layouts](layouts/). See the [one-time setup guide](workflow/setup.md) for the first local commit and preview. The [publication guide](workflow/publication/README.md) lists the additional tools for PDF and EPUB.

| Command | Purpose |
|---|---|
| `make setup` | Show the local Hugo and Git setup instructions. |
| `make serve` | Read the book at <http://localhost:8888/>. |
| `make check` | Check the manuscript and research records. |
| `make zip` | Create the next chat’s snapshot in `build/project.zip`. |
| `make zip-full` | Include all Hugo layouts in `build/project_full.zip`. |
| `make books` | Generate the linked PDF and EPUB locally. |
| `make help` | List all author commands. |

PDF and EPUB downloads are coming soon.
