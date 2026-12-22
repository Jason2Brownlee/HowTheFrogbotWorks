# Argument: changed homes and limits

[Chapter map](chapter_map.md) · [Claims](claims.md) · [Example](example.md) · [Model run r01](../models/protocol.md)

Task `integrate`, 22 December 2026. This file records only what the reconciliation changed.

## Homes

No function changed its home. All 291 rows of chapter_map.md §4 are unique, exist in code_inventory.json, and carry its lineage label. Every function on the frame path has a row.

| Item | Change |
|---|---|
| chapter_map.md §4 | The stated row count was 287; it is 291. |
| chapter_map.md §3 | New row: Chapter 2 quotes the route-time lookup of `EvalGoal`, whose home stays Chapter 4. |
| Other functions listed outside their home | Contract rows only: Tables 1.1, 3.7, 4.4, 5.4, 6.7 and 8.1. They link to the home. |
| Homed in Chapter 1, named there only as a group | `player_diea1` to `player_diee1` and `player_die_ax1` (as `player_die*`). `DeathBubbles` belongs to the same death group and is not named; Appendix C will list it. |

## Limits

| Claim | Old state | New limit |
|---|---|---|
| Skill gives a view that turns faster (Ch. 6) | asserted | Narrowed by run r01 (C143): skill turns the view harder; skill 100 settles a still turn later than skill 50. |
| Links within a second are nearly a coin toss (Ch. 5) | wrong | Replaced by the exact probability 1 − (1 − *d*)²/2 (C66). |
| `LOOKAHEAD` discount on m121 → m57 (Ch. 5) | size unstated | Worth 88% against 50% in an equal direction (C67). |
| An edge that holds the key makes the bot look at its next marker (Ch. 5) | wrong | It stops the dodge and allows air turning only (C74). |
| The first pass moves the bots (Ch. 1) | loose | It sets their velocity; the engine moves them (Chs. 7 and 8). |

## Computation decision

One recorded run, r01, was enough. No engine run is deferred, because no conclusion of the book depends on one. The remaining unmeasured effects stay as derivations with these limits.

| Effect | Why no run |
|---|---|
| Enemy paired with itself in chaining (C61) | Follows from a lookup of 0; stated as a property of the code. |
| Air turning and frame time, step retry (C95, C96) | Chapter 7 states the binding caps and claims no size in play. |
| Rejected near probes, trace counts, reverse-key distance (C106, C109, C110) | Conditional derivations with their conditions in the text. Whether such gaps lie on the maps needs the map files. |
| Counts of inputs as shares of skill (C113 to C115) | Chapter 9 says the counts are not contributions to play. |
| Route choice at m121 (example, E7) | Stated as an assumption in the chapters. Needs dm6's entity list. |
