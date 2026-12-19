# id Software's QuakeWorld QuakeC (base for the QUAKEWORLD build)

[Lineage record](../../research/lineage.md) · [Sources](../../research/sources.md)

The 17 `.qc` files and `progs.src` here are copied unchanged from the `qw-qc/` folder of id Software's GPL source release on GitHub, <https://github.com/id-Software/Quake>, commit `bf4ac424ce754894ac8f1dae6a3981954bc9852d` (31 January 2012), retrieved 18 December 2026 by the lineage task (source L09). The binaries `qwprogs.dat` and `files.dat` and the C header `progdefs.h` are left out.

Each file carries id's header: "Copyright (C) 1996-1997 Id Software, Inc." under the GNU General Public License, version 2 or (at your option) any later version. That licence permits storing and redistributing them here.

Three copies were compared after removing comments and whitespace: this one, the same repository's `QW/progs/`, and the `quakeworld/` folder of `qw-qc.tar.gz` that Jason attached (SHA-256 `726a3ef6eede6b6f095d6523e5f09360195384100979ae58ec53e8e574f72459`, files re-dated 4 May 2000 by a QuakeForge maintainer). All three are token-identical in every file. They differ only in comments, layout and line endings.

The release carries no version number. Whether Field worked from this text or from an earlier QuakeWorld progs of 1997 or 1998 cannot be settled from what is held; see [lineage.md](../../research/lineage.md#3-which-id-code-each-build-starts-from).

id's QuakeC 1.06 (the base for the QUAKE build) is not stored: `progs106.zip` carries no licence, and id's 1999 GPL release covers QuakeC 1.01, not 1.06.

Do not edit these files.
