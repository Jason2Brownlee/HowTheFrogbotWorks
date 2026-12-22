# Review 013: retrace the bot from the code (foundation_review)

Scope: the stored 0.12c source, all nine chapters, the Introduction and Appendices A to C. Findings 1 to 3 were written before reviews 001 to 012 were opened and before any file was edited. The reconstruction was made from the source before the chapters were read. One exception: [boundary.md](../boundary.md) was read for the class definitions, and it also states Chapter 9's row counts, so those counts were known early.

## Material findings

1. **The headline of Chapter 9 depends on where the skill rows go.**
   - Location: Chapter 9, opening answer; §9.2 below Table 9.2; §9.6 "Data and constants".
   - Consequence: "Less than half of what the bot decides rests on things Field chose by hand" turns a count of rows into a share of decisions, which the same paragraph says the count cannot give. It also leaves out the skill rows although Field set some of their scales by hand. If those rows are counted, the share reaches 47, 49 or 53 per cent, so "less than half" does not survive every fair reading.
   - Source: `SetAttribs`, `botimp.qc` 47, 55, 62, 64, 67. Chapter 1 §1.5 already calls these end points tuned. The ledger's rows for them say "tuned" in the rationale.
   - Correction: describe a share of counted inputs, and state the three sensitivities beside Table 9.2 and in §9.6. The classification and the totals do not change.
   - Acceptance test: `partition.py` prints 129, 135 and 145 of 274 (47, 49 and 53 per cent), and the chapter gives the same figures.

2. **Two tuned rows are id's numbers.**
   - Location: Chapter 9 §9.3, "Tuned numbers decide", which names only one of them.
   - Consequence: the opening credits every tuned constant to Field. The teleport destination's 27-unit lift is also id's.
   - Source: `SelectSpawnPoint`, `client.qc` 516; `GetSource`, `triggers.qc` 404, against `id_qw/triggers.qc` 470. Both ledger rows are marked "tuned constant (id's)".
   - Correction: name both in §9.3 and stop crediting the whole class to Field in the opening.
   - Acceptance test: §9.3 names both numbers, and the ledger still has exactly two "(id's)" rows.

## Not material

3. `check_excerpts.py` fails one block, `appendix-b-waypoint-format.md:38`. The quoted text is a verbatim part of `map_dm6.qc` line 24. The tool only compares whole lines.

## Repairs and verification

- Findings 1 and 2 are repaired in Chapter 9 (opening, §9.2, §9.3, §9.6). `partition.py` now prints the sensitivities. C113, C116, C119 and the ledger's sums carry them. All acceptance tests pass, and no row or total changed.
- Finding 3 needs no change to the text. The inherited open item on the tool stays.

## What was tested

- **Frame reconstruction.** Stage order, passes, think order, view integration after the shot, the ground-flag handshake, step retry, hazard probes and fire gates agree with Chapters 1 to 8. The awkward cases found in the source were already in the text: the stale `desired_weapon`, the dead `.swim_arrow`, the self-hit look target, the `CanJumpOver` test that counts the bot itself, and the shared stuck allowance that can end in a suicide impulse.
- **Partition.** The sums reproduce. A script compared the line references that ledger rows give as `file.qc`:line with the extent of the function they name. It scanned 254 table rows and flagged 25 references. All 25 were read: 12 lie inside `SetAttribs` or `worldspawn`, which the quick parser missed, and 13 are assignment or launch sites in another function that the row means to cite. No wrong locator was found. References written without a file name were read, not scripted. A separate scan for numeric literals in the bot files found none missing from the ledger that decides behavior. What it listed was angle wraps, sentinels, dead swim code, the NetQuake branch and lines whose value another cited line already covers.
- **Rival reading.** Finding 1 is the strongest one found. It changes the wording, not the classes.
- **Numbers rebuilt separately.** Link times of the dm6 example; same-zone "no route" pairs 77, 71 and 29 with 14, 5 and 2 targets; 106 `sound` calls. A second yaw model written from the source shows the same pattern as the table in §6.5, including skill 100 settling later than skill 50. Its times are up to 0.10 s lower at some entries, and its largest overshoot is 68 degrees.
- **Lineage.** A second token comparison, using only the stored QuakeWorld QuakeC, gave the recorded label for 335 of 358 QuakeWorld functions. Eight of the other 23 are third-party by Field's marks or file. The rest come from renamed or moved bodies, from limits of the quick parser, or from the 1.06 base.
- **0.13.** `SetAttribs`, the tolerance formula, the air-turning factor, `SAVED_DESCRIPTION` and the removal of `BestLook` and `RunAlongEdge` match the stored 0.13 source. No 0.13 behavior was found presented as 0.12c.

## Limits

- Nothing was compiled or run in an engine. No BSP entity list was available, so what the example's map entities are, and how often edge cases occur in play, stays unknown.
- Engine contracts quoted from id's C source were not rechecked, because that source is not stored.
- id's QuakeC 1.06 is not stored. The labels of `weapon_touch` and `VelocityForDamage` rest on it and could not be recomputed.
- The release history and the published waypoint collections (Appendix A, §B.9) were read but not checked against their sources.
- Compared afterward with review 012: that review confirmed the same totals and did not raise findings 1 or 2. Reviews 001 to 011 were not reread.

Verdict: `limited`. The technical account stands; the limits above bound it.
