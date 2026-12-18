# How the Frogbot Works

[Working agreement](instructions.md) · [House style](style.md) · [Brief](research/brief.json) · [Handoff procedure](operator.md) · [Status](status.md)

These are the live, book-specific instructions. They take precedence over the generic defaults in the working agreement where the two differ. The seed chat set them on 18 December 2026. Every item marked **assumption** is reversible. Change it here and in [brief.json](research/brief.json) together.

## Identity

| Field | Value | State |
|---|---|---|
| Working title | How the Frogbot Works | Working |
| Subtitle | A Code Walkthrough of the Classic Quake Bot | Working |
| Project name | `HowFrogbotWorks` | Set by the seed. Keep it fixed even if the subtitle changes. |
| Repository | <https://github.com/Jason2Brownlee/HowFrogbotWorks> | **Proposed.** Not created or verified. |
| Site base | <https://jasonbrownlee.me/HowFrogbotWorks/> | **Proposed.** Not verified. Used as `baseURL` in hugo.toml. |
| Author | Jason Brownlee | From the notes |

`book.json` leaves repository and website blank until Jason confirms them.

## The question

*How does Frogbot 0.12c turn each server frame into the movement, aim and fire commands a player would give, and which parts of that machinery are Field's own rather than id Software's original QuakeC?*

This is a code walkthrough. No new method, invention or experiment is needed. The primary evidence is the GPL source code itself.

## Primary mode

`synthesis`. The answer is an explanation that no single file, readme or essay makes easy to see. It reconciles the 0.12c source, id's base QuakeC, Field's readmes and Brownlee's release history. A catalog of releases supports it, as an appendix, but is not the goal.

## Why Jason cares

Jason is a programmer with a working knowledge of algorithms who wants to know how the Frogbot works. He has collected almost all released versions and reconstructed the release history in his own essay. He understands the bot to be very popular and an important foundation for the Quake bots that serious QuakeWorld players use today, and wants to know why the community still prefers it. The book should explain the code to people like him.

## Readers and their decision

- **The cover-to-cover reader.** A programmer interested in Quake. Afterward they can explain how the bot works in their own words.
- **The QuakeC programmer.** Afterward they can decide where to change the bot to alter a behavior, and what they must carry with them to adapt it for a mod.

The reader's decision is therefore *where in the code a given behavior lives, and what changing or porting it would involve*.

## Success, including a negative answer

The book succeeds if a reader can follow the bot from the engine's per-frame entry points to the commands it issues, with each step tied to a named function in 0.12c, and can tell Field's code from id's.

It still succeeds if some parts resist explanation. A precise statement such as "this constant is tuned by hand and the code gives no rationale" or "this behavior depends on waypoint data rather than logic" is a useful finding. If a subsystem is too tangled for excerpts to help, explain it in prose that names the functions involved, and say so.

## Scope

In scope:

- The QuakeC source of Frogbot 0.12c, read as the canonical text.
- Comparison with id Software's QuakeC (NetQuake 1.06 or QuakeWorld, to be determined) to separate reused, modified and new code.
- The 0.13 test source, and the readmes of earlier releases, only where they explain a design choice in 0.12c.
- The Frogbot Physics patch (0.00 and 0.01) as the origin of the movement code.
- A compact release history appendix derived from Brownlee's essay.
- A short, bounded account of where the Frogbot is used today, if primary evidence supports one.

Out of scope:

- Line-by-line diffs of every release as book content.
- Decompiling the binary-only releases (0.00 to 0.11b).
- The later modifications built on the Frogbot, other Quake bots and modern ports' own changes, beyond the bounded usage note.
- The FBEdit waypoint editor, except where its output format matters to 0.12c.
- Quake engine C code, except where QuakeC hands control to it.
- New bot features, benchmarks or AI experiments.

## Named assumptions

- **A1. Anchor release.** 0.12c is the canonical text. 0.13 appears only as contrast. Jason was asked to confirm. The inventory task diffs the two and can reopen this.
- **A2. Mode.** Synthesis, as above.
- **A3. Base code.** Jason's notes suggest id's QuakeC 1.06. The 0.12 series also targets QuakeWorld, so the QuakeWorld QuakeC source is a second candidate base. The lineage task decides by diff, not by assumption.
- **A4. Community use.** "Why the community still prefers it" is answered only as far as primary evidence allows, in one short section or appendix. A partial or negative answer is acceptable.
- **A5. Structure.** Chapters follow the code's subsystems as found in the inventory. The map task fixes them. No chapter list is assumed now.
- **A6. Diagrams.** One visual vocabulary for the whole book, fixed in the running-example task and recorded in the style guide.
- **A7. Lean plan.** Literature search, the computation branch and several generic reviews were removed at Jason's request for fewer steps. Each chapter instead gets an explicit check against the code.

## Conflicts noted at seed

- The notes say the bot was developed "over about 6 months". Brownlee's essay says "about one year in 1998", and its own timeline runs from the physics work in November 1997 to 0.13 in April 1999. The book states release dates and avoids a duration until the history task settles it.
- The notes say Frogbot is built into current engines, distributions and mods. The essay reports inclusion by default in modern QuakeWorld ports. Neither has been checked against a primary source. The book attributes it to Brownlee until the usage task verifies it.
- Source code exists only for the Physics patch, the 0.12 series and 0.13. "Learning from changes across prior versions" is limited to readmes, announcements and observed behavior for 0.00 to 0.11b.

## Local working rules

- **Code is the evidence.** Every behavioral claim names the file and function in 0.12c that supports it. Distinguish what the code does, what a comment or readme says and what we infer.
- **Excerpts.** Quote short QuakeC excerpts, usually one function or under about 25 lines. Mark every omission explicitly inside the excerpt. Copy text exactly, including Field's spelling. Never paraphrase code inside a code block.
- **Keep the source in the ZIP.** Once the inventory task verifies the GPL permission and the archive contents, store the plain-text source of the anchor release under `workflow/code/` so that every later chat can read it without new attachments. Do the same for the base QuakeC only if its license allows. Binary files stay out.
- **Version labels.** Write 0.12c, 0.13 and so on. Mark any excerpt that is not from 0.12c.
- **Check each chapter against the code.** Each chapter has an explicit code check after its technical pass. The check confirms every excerpt, call-graph edge and claim against the stored source.
- **Diagrams over listings.** Prefer call graphs, state diagrams and abstracted flow diagrams that fit 720 units wide without wrapping. Split or abstract rather than shrink.
- **Private notes.** Jason's raw seed notes stay out of the repository. A paraphrase of his motivation is in [research/preface_seed.md](research/preface_seed.md).
