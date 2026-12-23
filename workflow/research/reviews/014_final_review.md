# Review 014: red-team the complete manuscript (final_review)

Scope: every entry page, Chapters 1 to 9, Appendices A to C, the bibliography and all 53 figures, read in book order against the stored 0.12c source. The index tables of Appendix C were tested by script and sampled, not read row by row. The findings and the verdict were formed before earlier reviews were opened. This note was written after reviews 001 and 009 to 013 had been looked at, and before any manuscript file was edited. The other reviews were not opened.

Verdict: `limited`. The book's answer stands. No finding is a material failure of a key conclusion.

## The answer, reconstructed

Each frame the mod walks its client list three times. It moves the bot on the last chosen key, thinks if due and prepares the move. The engine then moves the bot as a falling monster, and a last function settles walls, view and shot. Enemy and goal come from travel times computed over a hand-made graph and from mostly unexplained prices. The route is chosen one link at a time. The view is an emulated mouse with a partly random trigger limit. Movement copies the player's rules. About half of the recorded inputs are hand-chosen or map data, and about half are computed or follow from the engine. The decision code is Field's.

## Findings

1. **"Explained in one chapter" overstates how separable the stages are.**
   - Location: Chapter 9 §9.6, "Clean layers"; §9.5, Table 9.4.
   - Consequence: the sentence supports the verdict that stages can be separated, but the longest decision function is divided between chapters. Table 9.4 also counts it whole under Chapter 1, so its per-chapter sizes look like sizes of behaviors. The totals and the verdict do not change.
   - Source: `FrameAI`, `botai.qc` 1662–2347, 2,448 tokens in `lineage.json`, home Chapter 1 in `chapter_map.md`; §C.1 lists the seven chapters that explain its blocks.
   - Correction: say so in §9.6 and under Table 9.4.
   - Acceptance test: neither place claims one chapter per function without the exception, and the token figure matches `lineage.json`.
2. **The dodge is placed in the wrong chapter.**
   - Location: Chapter 9 §9.2, "Skill reads occur in …".
   - Consequence: a reader following the count looks for the dodge row in Chapter 6.
   - Source: Table 5.10, row "dodge size"; SetArrows, `botai.qc` 1971–1978.
   - Correction: attach the dodge to Chapter 5.
   - Acceptance test: the sentence agrees with Table 5.10.
3. **The short path misstates who takes over by hitting the bot.**
   - Location: Chapter 3, opening and practical ending; Chapter 4 §4.8, label of the hit event.
   - Consequence: "better-armed" reads as better armed than the bot. The code compares the attacker with whatever the bot is looking at. A waypoint rates 0, so any opponent with a rating above 0 takes over while the bot looks at one.
   - Source: `combat.qc` 144, `targ.look_object.firepower < attacker.firepower`. §3.7 is right.
   - Correction: state the comparison in both places.
   - Acceptance test: the opening, the ending and §4.8 agree with §3.7.
4. **"Never" is too strong for an unmarked ledge.**
   - Location: Chapter 8 practical ending ("it will not climb a ledge that needs a jump"); Chapter 9 §9.8 ("an unmarked ledge is never jumped").
   - Consequence: both contradict §8.3, which says a predicted fall can still trigger a jump there.
   - Source: `AvoidHazards`, `botthink.qc` 40–60 and 144–164.
   - Correction: say that the bot has no test that would make it jump up.
   - Acceptance test: no absolute claim remains, and the three places agree.
5. **Figure B.1 draws `remove()` as an engine step.**
   - Location: `f07_marker_routes.svg`.
   - Consequence: it breaks the diagram key and contradicts the figure's own note and Appendix C.
   - Source: `defs.qc` 1167–1170, Field's wrapper; the builtin is `remove_apply`.
   - Correction: draw it as Field's code, in the generator.
   - Acceptance test: the regenerated figure shows a teal rounded box.
6. **Thirteen index entries lead to a chapter that does not contain their names.**
   - Location: Appendix C §C.1, which warns about only six such functions.
   - Consequence: searching the linked chapter for `player_diea1`, `goal_lightning2` or `lose_artifact_envirosuit` finds nothing.
   - Source: a script looked for each indexed name in the section its row links to. The `G`, `S` and `Z` families in §2.7 are named by example there and need no note.
   - Correction: name the three patterns and their sections in §C.1.
   - Acceptance test: each of the 13 names matches a pattern given in §C.1, and each pattern occurs in the section named.
7. **Three terms have no glossary entry.**
   - Location: glossary; used from Chapters 3 to 5 on.
   - Consequence: a reader new to Quake meets a weapon rating (`.firepower`) in §3.7 before §4.4 explains it, and *yaw*, *pitch* and *telefrag* without a definition.
   - Correction: add entries.
   - Acceptance test: all are in the glossary, in order.
8. **The architecture figure shows skill reaching only the aim.**
   - Location: Introduction, caption of the parts diagram.
   - Consequence: it can be read against Chapter 9, where skill also sets the goal horizon and the dodge.
   - Correction: name that omission in the caption.
   - Acceptance test: the caption agrees with §9.3.

## Repairs and verification

All eight findings are repaired and their acceptance tests pass. No count, classification or conclusion changed. Chapter 9 §9.8 also gains one sentence with the repeated trial.

## What was tested

- **Key conclusions.** `partition.py` reproduces every total in Tables 9.1 and 9.2 and the 45 to 53 per cent range. `lineage.py`, run on fresh copies of id's 1.06 and 1.01 QuakeC, gives output equal to the stored `lineage.json`. "About half" and "about three quarters" hold as the text qualifies them.
- **Rival answers.** A reader could still say that the hand-chosen side wins, because a map without a waypoint file has no bot. The book says this itself. A count cannot settle it.
- **Trials.** `engine_trial.py` ran 23 bot-only games on MVDSV 0.35. The megahealth was the goal in 22 of 456 choices with Field's code and 37 of 451 with twice the desire. The marker counts were 35, 37 and 51. The shifted builds stopped with `NULL function` in `EvalGoal`, and ztndm5 without its file made no goal choice.
- **Engine contracts.** Passages cited in Chapters 7 and 8 were read in id's GPL source: `SV_Physics_Step`, `SV_FlyMove`, `SV_Impact`, `SV_CheckWaterTransition`, `SV_CheckWater`, `SV_WalkMove`'s airborne test, `SV_UserFriction`, `SV_Accelerate`, `SV_AirAccelerate`, `PM_Friction`, `PM_AirAccelerate`, `CheckWaterJump`, `PF_findradius`, `PF_droptofloor` and `SV_movestep`. They say what the chapters say.
- **Calculations.** Rebuilt by hand or script: ground acceleration, stopping distance, the steering circle, flight samples, the 84-unit distances, water drag and the megahealth break-even times.
- **Function homes.** A script followed all indexed rows to their sections. Only the names in finding 6 and the six already declared were absent without a family example in the linked section.
- **Short path.** About 5,800 words, 5 per cent of the book, which fits "less than a tenth".

## Compared with earlier reviews

Review 013 also reached `limited`. Its repair of the headline count holds. Its two untested points, id's 1.06 and the engine contracts, are now partly closed. Findings 1 to 8 do not appear in the reviews that were opened.

## Limits

- The dm4 and dm6 levels were not available, so what the example's map entities are stays unknown.
- Nobody played the bot, and no variants were played against each other.
- The release history, KTX and 0.13 passages were not traced again.
- The site and print editions were not built.
