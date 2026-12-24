# How the Frogbot Works

*Reading the Source Code of a 1998 Quake Bot*, by Jason Brownlee

**[Read the book online](https://jasonbrownlee.me/HowTheFrogbotWorks/)** · [Introduction](content/docs/00-introduction.md) · [About the book](content/docs/_index.md) · [All chapters](content/docs/)

Version 1.0, 24 December 2026. Download the [PDF](static/downloads/manuscript.pdf) or the [EPUB](static/downloads/ebook.epub).

You fire a shot in Quake. Somewhere on the map a Frogbot hears it, turns toward you and sends a rocket back. This book opens up the program behind that and shows how it works.

Robert Field wrote the Frogbot in 1998, in QuakeC, the language of Quake's game rules. The book reads version 0.12c, the last 0.12 release known, and follows one bot through one frame of the game at a time.

![The parts of the bot and the values they pass to each other, from the waypoint graph through choosing an enemy and a goal, following a route, looking, moving, avoiding hazards and firing](static/figures/f43_architecture.svg)

*The parts of the bot, with the chapter that explains each one.*

It is written for programmers who are curious about Quake or about how game bots work. You should be able to read a C-like language. You do not need to know QuakeC, because a [short primer](content/docs/00-quakec-primer.md) covers it.

## Choose a way in

| If you want… | Open |
|---|---|
| the findings in a few minutes | [What We Know](content/docs/00-summary.md) |
| the whole explanation | [Introduction](content/docs/00-introduction.md), then [Chapter 1](content/docs/01-one-server-frame.md) |
| to change the bot or move it into a mod | [Three worked changes, §9.8](content/docs/09-logic-data-and-constants.md#sec-9-8) |
| to find a function by name | [Function index, Appendix C](content/docs/appendix-c-function-index.md) |
| to run bots on another map | [Published waypoint files, §B.9](content/docs/appendix-b-waypoint-format.md#sec-b-9) |

## Check the work

Most of what the book rests on is in this repository, so you can test its claims for yourself.

- **[Code](workflow/code/README.md)**: the Frogbot source the book reads, with the later 0.13 test release and id Software's QuakeWorld QuakeC for comparison.
- **[Figures](static/figures/)**: every diagram as an SVG. [How to Read the Diagrams](content/docs/00-diagram-key.md) explains the shapes.
- **[Results](workflow/models/results/r01/)**: the recorded run of a small model of the bot's turning code. [Methods](workflow/models/README.md) says how to repeat it.
- **[Evidence](workflow/research/README.md)**: the [sources](workflow/research/sources.md) and the [claims](workflow/research/claims.md) that rest on them.
- **[Workflow dashboard](workflow/README.md)**: how the book is made, its [status](workflow/status.md) and the [current task](workflow/next.md).

Found a mistake, or know something about the Frogbot that is missing? [Please tell the author](content/docs/99-about-the-author.md#feedback).

## Run it locally

You need Make and Python 3.11 or later. The reading site also needs Hugo ([setup guide](workflow/setup.md)), and the PDF and EPUB need the tools in the [publication guide](workflow/publication/README.md).

| Command | Purpose |
|---|---|
| `make serve` | Read the book at <http://localhost:8889/>. |
| `make check` | Check the manuscript and the research records. |
| `make compare` | Repeat the model run and compare it with the recorded one. |
| `make books` | Build the PDF and EPUB. |
| `make help` | List every command. |

## Cite this book

Brownlee, J. (2026). *How the Frogbot Works: Reading the Source Code of a 1998 Quake Bot* (Version 1.0). <https://jasonbrownlee.me/HowTheFrogbotWorks/>

The [copyright page](content/docs/00-copyright.md) explains the rights in the text and in the code excerpts.
