# The short reading path: claims corrected

[Research record](README.md) · [Claims](claims.md)

Scope: What We Know, the nine chapter openings and practical endings, and A Final Word, read in order and checked against their owning sections, claims.json and, where the two were not decisive, workflow/code/0.12c/src. No engine run and no new claim. Openings now use no code identifiers. Practical endings start in plain language and keep the QuakeC paragraphs after it.

| Place | Earlier wording | Correction | Evidence |
|---|---|---|---|
| Ch. 1 opening | every later chapter sits inside one step of the frame | Chapter 2's load runs before any bot joins | §2.1 |
| Ch. 1 ending | a port carries the pool, list and three passes | the post-physics think goes too | §1.4, §9.7 |
| Ch. 2 ending | a new map needs a branch in LoadMarkers and the name in InvalidMap | also a declaration and an entry in preprogs.src | §B.8 step 7 |
| Ch. 3 opening | picks an enemy without seeing or hearing anyone | a blocked line of sight adds to the score, and a hit or a blocked aim also switches the enemy | C49, C53 |
| Ch. 3 ending | counts the route twice when out of sight | adds the route back, which can differ | C49 |
| Ch. 4 opening | armor and health desires are exact arithmetic | two are doubled without a reason, and the yellow and red armor add the enemy's gain | C57, C58, §4.4 |
| Ch. 4 ending | a fresh bot wants armor more than the launcher | true of red (400) and yellow (300) against 180, not of green (85.7) | C63, Table 4.18 |
| Ch. 4 ending | passes up items a stronger enemy would reach first | marks them down; they are dropped only if the desire falls to 0 or less | C60 |
| Ch. 4 ending | a new item needs five things (four were listed) | respawn recognition is now its own item | items.qc, C46 |
| Ch. 5 ending | without a label the bot does not know a jump exists | true of ledge jumps; gaps are tested without a mark | C102, C105 |
| Ch. 6 ending | seven numbers change between skill 0 and 100 | six; the seventh, .cheat_aim, is 0 until skill passes 100 | SetAttribs, botimp.qc 44-67 |
| Ch. 6 ending | aiming at the floor given as a skill 100 trait | removed; SHOOT_GROUND reads no skill | §6.4 |
| Ch. 6 ending | RocketSafe prevents suicide | it screens an estimate | C80 |
| Ch. 7 ending | an engine client must climb steps through its keys | the server's player code climbs steps itself | §7.8 |
| Ch. 8 opening | the flight is simulated every frame | only when a probe finds a fall or lava | §8.5 |
| Ch. 9 ending | everything between is computed, much of it by copying the engine | removed; the computed stages also read tuned numbers | Table 9.1 |
| What We Know | hunts only when stronger; prices never explained | mainly when stronger, because looking at the enemy adds 100; almost never explained | goal_client, client.qc 1513-1523; §4.4 |
| A Final Word | Which approach wins, and when | Which approach suits which bot; no approaches were compared in play | C113, C119 |
