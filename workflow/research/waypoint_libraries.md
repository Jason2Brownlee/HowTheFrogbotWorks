# Published Frogbot waypoint libraries

[Appendix B §B.9](../../content/docs/appendix-b-waypoint-format.md#sec-b-9) · [Waypoint counts](waypoints.md) · [Sources](sources.md) L25–L30 · [Claims](claims.md) C139–C142

Task `waypoint_libraries`, 21 December 2026. Evidence: the Quake Bot Archive (github.com/Jason2Brownlee/QuakeBotArchive) at commit 8113130, folders `bin/frogbot/` and, where a package belongs with them, `bin/`. Everything was unpacked to a scratch directory. No program from the archive was run. Copies are not stored here, because none of the packages states a licence for the map files.

## 1. Result

- `frogbotmaps.zip`: 133 files, 128 distinct map functions, 125 maps besides dm4, dm6 and ztndm3. 107 of the 125 have a file that compiles into 0.12c; all 125 compile into 0.13.
- The other 18 use `.P6`/`.P7` or `Z17`–`Z24`: aerowalk, airar, amphi2, argonaut, blizz2, condemn, ctf1, ctf2, ctf5, ctf8, e1m5duel, marena2, pkeg1, povdmm4, q1arena, ravage, ravage2, spinev2. The collection's own dm4, dm6 and ztndm3 also use `.P6`.
- Christian Michael's build of April 1999 (L26) shows that 0.12c was recompiled with other people's waypoints at the time: ten more maps, four credited authors.
- FBCA (L27) shares 0.13's limits. `src375.rar` registers 375 maps and holds 413 map functions, 288 of which compile into 0.12c. In FBCA bit 512 is `ROCKET_JUMP`; in the collection, two files that fit 0.12c carry it (amphi, pak8).

Package list with authors, dates, digests and limits: sources.json L25 to L30.

## 2. How the fit was tested

1. Text check, reproducible with the package unpacked anywhere: `python3 -I workflow/tools/waypoint_library.py DIR`. It reads the highest link slot, zone, goal and marker each file names. Output for `frogbotmaps.zip`: `133 files, 128 maps, 125 besides dm4, dm6 and ztndm3; of those 107 within 0.12c's limits, 125 within 0.13's`
2. Compile, each file alone: a scratch copy of `workflow/code/0.12c/src`, the file with its `#` lines removed added before `#endlist` in `preprogs.src` (replacing the shipped file for dm4, dm6 and ztndm3), then `fteqcc -src . -srcfile preprogs.src` (Ubuntu package 3343+svn3400-4). The unmodified tree compiles. 111 of 133 files compile: 107 other maps, second versions of three of them, and MAP_DM2.QC, which is wholly commented out. The 22 failures all report an unknown `P6` or `Z17`–`Z24`.
3. Compile, all 107 together: a declaration and an `else if (mapname == ...)` branch per map in `LoadMarkers`, one line per map in `preprogs.src`. Both `#define QUAKE` and `#define QUAKEWORLD` compile. `InvalidMap`'s printed list was not changed, which affects only the message.
4. 0.13: source from `frogbot013.zip` (L03) with its three Creepcam files, which the project does not store. All 125 other maps, with `MAP_` definitions, `progs.src` entries and a branch in `LoadMap` where none exists, compile in the QUAKE build.
5. The two methods agree on all 107 maps.

Not tested: a 1998 compiler (qcc, preqcc or meqcc) and its limits; loading or playing any added map in an engine.

## 3. Marker numbers against BSP files

`frogmaps.lha` holds eleven BSP files. `waypoint_library.py DIR --bsp DIR2` counts the entities whose spawn functions call `AddToQue`, leaving out those with the not-in-deathmatch spawnflag (2048), and compares the count with the markers a file leaves before its first `N`.

| Map | BSP queues | File leaves |
|---|---:|---:|
| ztndm1 | 35 | 35 |
| ztndm2 | 42 | 42 |
| ztndm3 (0.12c's own file, and the collection's) | 51 | 51 |
| ztndm4 | 50 | 50 |
| ztndm5 | 37 | 37 |
| ztndm6 | 60 | 60 |
| bless | 48 | 48 |
| rapture1 | 45 | 45 |
| fribdev1, fribdev1_2, fribdev1_3 (one file) | 40 | 40 |

ztndm3's queue in order: m1 is a deathmatch spawn point, m2 a `trigger_once` (the marker without zone or links), m4 and m5 `trigger_teleport`, m6 and m50 `info_teleport_destination`, m34 the quad. This is a lead for the open items on ztndm3 (C122, C132, C136, C137). The chapters were not changed for it.

## 4. The collection, file by file

"Fits" means the file compiles into 0.12c. "Guard" marks files wrapped in `maps.h` and `#ifdef MAP_` lines. Dates are the ZIP's stored file dates.

| File | Map | Date | Guard | Fits 0.12c |
|---|---|---|---|---|
| MAP_BLIZ.QC | blizz2 | 2002-03-03 | yes | no |
| MAP_COND.QC | condemn | 2000-03-19 | yes | no |
| MAP_DM2.QC | none | 1999-11-04 |  | empty |
| MAP_FBDM.QC | fbdm1 | 1998-12-20 |  | yes |
| MAP_RAVA.QC | ravage | 2000-03-15 | yes | no |
| map_23ar_a.qc | 23ar_a | 1999-05-31 | yes | yes |
| map_2pyramid.qc | 2pyramid | 1999-05-31 | yes | yes |
| map_2towers.qc | 2towers | 1999-05-30 | yes | yes |
| map_aerowalk.qc | aerowalk | 2002-03-02 | yes | no |
| map_agenda.qc | agenda | 1999-05-26 |  | yes |
| map_aggressr.qc | aggressr | 1999-02-10 |  | yes |
| map_airar.qc | airar | 2002-10-06 | yes | no |
| map_amphi.qc | amphi | 2001-02-05 |  | yes |
| map_amphi2.qc | amphi2 | 2002-09-21 | yes | no |
| map_and9.qc | androm9 | 1999-03-03 |  | yes |
| map_arenarg2.qc | arenarg2 | 1999-05-30 | yes | yes |
| map_arenax.qc | arenax | 1999-05-30 | yes | yes |
| map_arenazap.qc | arenazap | 1999-05-30 | yes | yes |
| map_arendm1a.qc | arendm1a | 1999-05-31 | yes | yes |
| map_argonaut.qc | argonaut | 2000-03-07 | yes | no |
| map_arma4.qc | arma4 | 1999-05-30 | yes | yes |
| map_atarena1.qc | atarena1 | 1999-05-31 | yes | yes |
| map_avarena5.qc | avarena5 | 1999-05-31 | yes | yes |
| map_b2s.qc | b2s | 1999-07-10 |  | yes |
| map_baldm6.qc | baldm6 | 1999-06-21 |  | yes |
| map_barena1.qc | barena1 | 1999-05-30 | yes | yes |
| map_bbarena2.qc | bbarena2 | 1999-05-30 | yes | yes |
| map_bless.qc | bless | 1999-03-26 |  | yes |
| map_blizz2.qc | blizz2 | 2002-03-03 | yes | no |
| map_bunski.qc | bunski | 1999-05-30 | yes | yes |
| map_cbadm2v2.qc | cbadm2v2 | 1998-12-29 |  | yes |
| map_chamber1.qc | chamber1 | 1999-05-31 | yes | yes |
| map_crandome.qc | crandome | 1999-05-30 | yes | yes |
| map_ctf1.qc | ctf1 | 2001-11-30 | yes | no |
| map_ctf2.qc | ctf2 | 2001-11-30 | yes | no |
| map_ctf5.qc | ctf5 | 2001-02-05 | yes | no |
| map_ctf8.qc | ctf8 | 2001-11-30 | yes | no |
| map_dapak9.qc | dapak9 | 1999-02-07 |  | yes |
| map_dead.qc | dead | 1999-02-10 |  | yes |
| map_debello.qc | debello | 1999-05-26 |  | yes |
| map_dm1.qc | dm1 | 1999-02-04 |  | yes |
| map_dm2arena.qc | dm2arena | 1999-05-30 | yes | yes |
| map_dm3.qc | dm3 | 1999-05-10 |  | yes |
| map_dm4.qc | dm4 | 2003-09-11 | yes | no |
| map_dm6.qc | dm6 | 2002-01-02 |  | no |
| map_dom2_1ra.qc | dom2_1ra | 1999-06-11 | yes | yes |
| map_duel1.qc | duel1 | 1999-05-26 |  | yes |
| map_e1m1.qc | e1m1 | 1999-02-05 |  | yes |
| map_e1m2.qc | e1m2 | 1998-11-16 |  | yes |
| map_e1m3.qc | e1m3 | 1999-01-29 |  | yes |
| map_e1m5duel.qc | e1m5duel | 2000-09-18 |  | no |
| map_e1m7.qc | e1m7 | 1999-01-29 |  | yes |
| map_e2m2.qc | e2m2 | 1999-01-29 |  | yes |
| map_edc.qc | edc | 1999-05-26 |  | yes |
| map_efdm10.qc | efdm10 | 1999-05-22 |  | yes |
| map_efdm5.qc | efdm5 | 1998-11-22 |  | yes |
| map_efdm6.qc | efdm6 | 1998-12-19 |  | yes |
| map_efdm8.qc | efdm8 | 1998-12-16 |  | yes |
| map_effigy.qc | effigy | 1999-05-26 |  | yes |
| map_egyptra.qc | egyptra | 1999-05-30 | yes | yes |
| map_fbarenax.qc | fbarenax | 1999-03-21 |  | yes |
| map_fbdm2.qc | fbdm2 | 1999-06-20 | yes | yes |
| map_fbe3m7.qc | fbe3m7 | 1999-02-07 |  | yes |
| map_football.qc | football | 1999-05-31 | yes | yes |
| map_fragtwn1.qc | fragtwn1 | 1999-01-18 |  | yes |
| map_fribdev1.qc | fribdev1 | 1998-11-28 |  | yes |
| map_fribweb1.qc | fribweb1 | 1998-11-05 |  | yes |
| map_fribweb1_2.qc | fribweb1 | 1998-12-18 |  | yes |
| map_frobodm2.qc | frobodm2 | 1999-02-01 |  | yes |
| map_gear8.qc | gear8 | 1999-05-30 | yes | yes |
| map_gnurena.qc | gnurena | 1999-05-30 | yes | yes |
| map_hill20.qc | hill20 | 1999-06-21 | yes | yes |
| map_id3.qc | id3 | 1999-06-21 | yes | yes |
| map_jndm6.qc | jndm6 | 1998-12-29 |  | yes |
| map_jrdm2.qc | jrdm2 | 1999-05-26 |  | yes |
| map_marena2.qc | marena2 | 1999-05-30 | yes | no |
| map_marena3.qc | marena3 | 1999-05-30 | yes | yes |
| map_marena4.qc | marena4 | 1999-05-30 | yes | yes |
| map_mayan1.qc | mayan1 | 1999-05-30 | yes | yes |
| map_mayhem.qc | mayhem | 1999-06-16 |  | yes |
| map_messy.qc | messy | 1999-06-07 |  | yes |
| map_newdm_2.qc | newdm | 1998-12-13 |  | yes |
| map_pak1.qc | ukpak1 | 1999-03-05 |  | yes |
| map_pak2.qc | ukpak2 | 1999-03-05 |  | yes |
| map_pak6.qc | ukpak6 | 1999-03-08 |  | yes |
| map_pak8.qc | ukpak8 | 1999-03-08 |  | yes |
| map_pen2.qc | pen2 | 1999-05-30 | yes | yes |
| map_pinion1.qc | pinion1 | 1999-01-02 |  | yes |
| map_pitarena.qc | pitarena | 1999-06-23 | yes | yes |
| map_pkeg1.qc | pkeg1 | 2002-05-05 | yes | no |
| map_pli.qc | pli | 1999-04-14 |  | yes |
| map_povdmm4.qc | povdmm4 | 2002-09-15 | yes | no |
| map_ptucket.qc | ptucket | 1999-05-31 | yes | yes |
| map_q1_q2dm1.qc | q1_q2dm1 | 1999-01-04 |  | yes |
| map_q1arena.qc | q1arena | 2001-11-30 |  | no |
| map_rapture1.qc | rapture1 | 1998-11-21 |  | yes |
| map_rarena3.qc | rarena3 | 1999-05-30 | yes | yes |
| map_ravage2.qc | ravage2 | 2002-01-10 | yes | no |
| map_rgarden.qc | rgarden | 1999-05-30 | yes | yes |
| map_rip.qc | rip | 1999-06-13 |  | yes |
| map_shroud.qc | shroud | 1998-12-23 |  | yes |
| map_soyarena.qc | soyarena | 1999-05-30 | yes | yes |
| map_spine.qc | spine | 1998-11-15 |  | yes |
| map_spine_2.qc | spine | 1998-12-12 |  | yes |
| map_spinev2.qc | spinev2 | 2002-03-02 | yes | no |
| map_start.qc | start | 1999-01-14 |  | yes |
| map_strafin3.qc | strafin3 | 1999-03-11 |  | yes |
| map_strafin4.qc | strafin4 | 1998-12-06 |  | yes |
| map_strafin5.qc | strafin5 | 1999-04-17 |  | yes |
| map_strafin6.qc | strafin6 | 1999-05-06 |  | yes |
| map_terrain2.qc | terrain2 | 1999-05-30 | yes | yes |
| map_titan2.qc | titan2 | 1999-02-03 |  | yes |
| map_uarena1.qc | uarena1 | 1999-05-30 | yes | yes |
| map_uk2.qc | ukcldm2 | 1999-03-03 |  | yes |
| map_ukooldm2.qc | ukooldm2 | 1998-10-25 |  | yes |
| map_ukooldm2_2.qc | ukooldm2 | 1998-12-04 |  | yes |
| map_ukooldm3.qc | ukooldm3 | 1998-11-21 |  | yes |
| map_ukooldm6.qc | ukooldm6 | 1998-11-15 |  | yes |
| map_ukooldm8.qc | ukooldm8 | 1998-11-15 |  | yes |
| map_ultrav.qc | ultrav | 1999-05-26 |  | yes |
| map_unddm2.qc | unddm2 | 1998-12-12 |  | yes |
| map_unholy.qc | unholy | 1999-05-31 | yes | yes |
| map_warfare.qc | warfare | 1999-01-18 |  | yes |
| map_warfare2.qc | warfare2 | 1999-05-26 |  | yes |
| map_xl1dm2.qc | xl1dm2 | 1998-12-25 |  | yes |
| map_xmas1.qc | xmas1 | 1998-12-26 |  | yes |
| map_yard1.qc | yard1 | 1999-05-30 | yes | yes |
| map_ztndm1.qc | ztndm1 | 1998-11-21 |  | yes |
| map_ztndm2.qc | ztndm2 | 1998-11-21 |  | yes |
| map_ztndm3.qc | ztndm3 | 1999-09-11 | yes | no |
| map_ztndm4.qc | ztndm4 | 1998-11-21 |  | yes |
| map_ztndm5.qc | ztndm5 | 1998-11-21 |  | yes |
| map_ztndm6.qc | ztndm6 | 1998-11-15 |  | yes |
