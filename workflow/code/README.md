# Stored source

[Code inventory](../research/code_inventory.md) · [Lineage](../research/lineage.md) · [Sources](../research/sources.md)

The `0.12c/` and `0.13/` folders hold plain-text files copied unchanged, byte for byte, from Robert Field's release archives, so that every later chat can read the code without new attachments. Binaries (`progs.dat`, `qwprogs.dat`, `Pak0.pak`) are left out. Line endings are the original CRLF.

| Folder | Archive | Archive SHA-256 | What is stored | Left out |
|---|---|---|---|---|
| `0.12c/` | `frogbot012c.zip` (L02) | `f2cc4c5a8ed8eccfa04d5a7e55f03c7d7c03d6bdfe181821cdf44dcdc54a8325` | `readme.txt`, `srcnotes.txt`, `quake.rc`, `frogbot.cfg`, `frontend.cfg`, `src/` (32 `.qc` files and `preprogs.src`), `bots/` (17 `.bot` profiles); paths as under the archive's `frogbot/` folder | `progs.dat`, `qwprogs.dat` |
| `id_qw/` | id Software GPL release, `github.com/id-Software/Quake` `qw-qc/` at commit `bf4ac424` (L09) | not an archive; see `id_qw/README.md` | 17 `.qc` files and `progs.src` of id's QuakeWorld QuakeC, the base of the QUAKEWORLD build | `qwprogs.dat`, `files.dat`, `progdefs.h` |
| `0.13/` | `frogbot013.zip` (L03) | `3ab7a6ef1b1bfb6faded7da662f7a29b1549692941cc5bee2ec55c32033e6ed4` | `readme.txt`, five `.cfg` files, `quake.rc`, `src/` from the nested `src.zip`, `bots/` from the nested `bots.zip` | `progs.dat`, `qwprogs.dat`; `readme012c.txt` (identical to `0.12c/readme.txt`); `Creephks.qc`, `Creepmov.qc`, `Creepswc.qc` |

The 0.12c tree is the canonical text of the book. The 0.13 tree is contrast only: Field released it as a test build that does not replace 0.12c, and its `progs.src` still names the three Creepcam files, so it will not compile as stored.

## Licence

- Field's code: on 4 October 2007 Field gave permission "to release all versions of the Frogbot under the GPL (GNU General Public License)" (quakeworld.nu news item 177; source L06). No GPL version is named. The archives themselves carry only his 1998 notice, which permits distribution of the intact archive.
- id Software's QuakeC, from which Field's tree is derived: "Copyright 1996, id software" per the readme. The lineage task found that both builds start from id's QuakeC 1.06 with QuakeWorld code merged in ([lineage.md](../research/lineage.md)). id's QuakeWorld QuakeC is GPL version 2 or later and is stored in `id_qw/`. id's QuakeC 1.06 carries no licence and is not stored; id's 1999 GPL release covers QuakeC 1.01 only (`github.com/id-Software/Quake-Tools`, `qcc/v101qc/`). The id-derived parts of Field's files therefore rest on Field's 2007 grant plus id's GPL release of 1.01 and QuakeWorld; whether that covers the lines that exist only in 1.06 is a question for the licensing task.
- Third-party code credited in the readme and kept here because it is woven into id-named files: Karel "Kasuha" Suhajda's KasCam (`src/kascam.qc`), Dave "Zoid" Kirsch's CTF code and grappling hook (`src/hook.qc`, `src/teamplay.qc` and lines marked `// CTF ->` in other files). No licence for these was found. The book quotes none of it.
- The 0.13 Creepcam files are not stored, because the 0.13 readme says: "You must seek the permission of the authors of Creepcam before using any of the included Creepcam code."

Do not edit these files. Corrections and annotations belong in the research records.
