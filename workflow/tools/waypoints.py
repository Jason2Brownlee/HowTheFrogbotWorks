#!/usr/bin/env python3
"""Count the waypoint data in the Frogbot 0.12c map files.

Usage, from the project root:

    python3 workflow/tools/waypoints.py            # Markdown tables
    python3 workflow/tools/waypoints.py --json     # the same counts as JSON
    python3 workflow/tools/waypoints.py --check    # also compare with example.md section 1

Reads map_dm4.qc, map_dm6.qc and map_ztndm3.qc from workflow/code/0.12c/src
(or the directory given with --src). Standard library only. Every statement
between LSQ() and the closing brace must match one of the forms that
LoadMarkers can execute (see Appendix B); anything else is reported and makes
the run fail, so the script is also a grammar check for a new map file.
"""
import argparse
import json
import pathlib
import re
import sys

MAPS = ("dm4", "dm6", "ztndm3")

# Description bits named in defs.qc (lines 1578-1585).
NAMED = {4: "DIFFICULT", 32: "NO_LOOK", 128: "WAIT_GROUND", 256: "DM6_DOOR",
         512: "SHORT_HAZARD", 1024: "JUMP_LEDGE", 2048: "LOOKAHEAD", 8192: "HIGH_ENOUGH"}
# Bits that some runtime code tests by name (SHORT_HAZARD has no such test).
TESTED = {4, 32, 128, 256, 1024, 2048, 8192}

FORMS = [
    ("N", re.compile(r"N\('(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)'\)")),
    ("LSQ", re.compile(r"LSQ\(\)")),
    ("view", re.compile(r"m(\d+)\.view_ofs_z=(-?\d+(?:\.\d+)?)")),
    ("T", re.compile(r"m(\d+)\.T=(\d+)")),
    ("G", re.compile(r"G(\d+)\(m(\d+)\)")),
    ("Z", re.compile(r"Z(\d+)\(m(\d+)\)")),
    ("P", re.compile(r"m(\d+)\.P([0-5])=m(\d+)")),
    ("D", re.compile(r"m(\d+)\.D([0-5])=(\d+)")),
    ("door", re.compile(r"dm6_door=m(\d+)")),
]

# The counts printed in workflow/research/example.md section 1.
EXPECTED = {
    "dm4": {"placed": 60, "entity": 54, "links": 331, "described": 26, "named": 26,
            "unnamed_only": 0, "JUMP_LEDGE": 4, "zones": 12, "goals": 18},
    "dm6": {"placed": 73, "entity": 51, "links": 446, "described": 168, "named": 80,
            "unnamed_only": 88, "JUMP_LEDGE": 6, "zones": 13, "goals": 16},
    "ztndm3": {"placed": 81, "entity": 51, "links": 467, "described": 10, "named": 10,
               "unnamed_only": 0, "JUMP_LEDGE": 3, "zones": 11, "goals": 20},
}


def parse(path):
    text = path.read_text(encoding="latin-1")
    head, _, body = text.partition("{")
    name = re.search(r"void\(\)\s*(map_\w+)\s*=", head)
    body = body.rsplit("}", 1)[0]
    rec = {k: [] for k, _ in FORMS}
    bad = []
    lsq_seen = False
    for raw in body.split(";"):
        s = raw.strip()
        if not s:
            continue
        for kind, rx in FORMS:
            m = rx.fullmatch(s)
            if m:
                if kind == "N" and lsq_seen:
                    bad.append(s + "  (N after LSQ)")
                if kind == "LSQ":
                    lsq_seen = True
                rec[kind].append(m.groups())
                break
        else:
            bad.append(s)
    return (name.group(1) if name else None), rec, bad


def count(mapname, rec, bad):
    placed = len(rec["N"])
    refs = set()
    for k, v in rec["view"] + rec["T"]:
        refs.add(int(k))
    for g, k in rec["G"] + rec["Z"]:
        refs.add(int(k))
    for k, _, j in rec["P"]:
        refs.update((int(k), int(j)))
    for k, _, _ in rec["D"]:
        refs.add(int(k))
    for (k,) in rec["door"]:
        refs.add(int(k))
    top = max(refs)
    entity = top - placed  # placed markers fill the last `placed` queue slots
    first_placed = entity + 1
    problems = list(bad)

    links = {(int(k), int(n)): int(j) for k, n, j in rec["P"]}
    if len(links) != len(rec["P"]):
        problems.append("a link slot is assigned twice")
    descs = {(int(k), int(n)): int(v) for k, n, v in rec["D"]}
    if len(descs) != len(rec["D"]):
        problems.append("a description slot is assigned twice")
    orphan = [f"m{k}.D{n}" for (k, n) in descs if (k, n) not in links]
    if orphan:
        problems.append("descriptions without a link: " + ", ".join(orphan))
    zone_of = {}
    for z, k in rec["Z"]:
        if int(k) in zone_of:
            problems.append(f"m{k} has two zones")
        zone_of[int(k)] = int(z)
        if not 1 <= int(z) <= 16:
            problems.append(f"zone Z{z} outside Z1-Z16")
    unzoned = sorted({k for (k, _) in links if k not in zone_of})
    if unzoned:
        problems.append("markers with links but no zone (their link times stay 0): "
                        + ", ".join(f"m{k}" for k in unzoned))
    per_zone = {}
    for k, z in zone_of.items():
        per_zone[z] = per_zone.get(z, 0) + 1
    if per_zone and max(per_zone.values()) > 32:
        problems.append("a zone has more than 32 markers (S1-S32)")
    goals = sorted({int(g) for g, _ in rec["G"]})
    if goals and (goals[0] < 1 or goals[-1] > 24):
        problems.append("goal index outside G1-G24")
    if top > 300:
        problems.append("marker index above m300")
    if not rec["LSQ"]:
        problems.append("no LSQ()")

    bits = {}
    named = unnamed_only = 0
    unnamed_values = {}
    for v in descs.values():
        for b in range(0, 15):
            if v & (1 << b):
                bits[1 << b] = bits.get(1 << b, 0) + 1
        if v & sum(NAMED):
            named += 1
        else:
            unnamed_only += 1
        rest = v & ~sum(NAMED)
        if rest:
            unnamed_values[v] = unnamed_values.get(v, 0) + 1
    unknown = sorted(b for b in bits if b not in NAMED and b not in (1, 2, 8))
    if unknown:
        problems.append(f"bits outside defs.qc and 1, 2, 8: {unknown}")

    on_entity = lambda ks: sum(1 for k in ks if k <= entity)
    return {
        "map": mapname,
        "placed": placed,
        "entity": entity,
        "first_placed": f"m{first_placed}",
        "last_marker": f"m{top}",
        "links": len(links),
        "links_by_slot": {f"P{n}": sum(1 for (_, s) in links if s == n) for n in range(6)},
        "described": len(descs),
        "named": named,
        "unnamed_only": unnamed_only,
        "tested_bit": sum(1 for v in descs.values() if v & sum(TESTED)),
        "with_unnamed_bit": sum(unnamed_values.values()),
        "by_bit": {str(b): bits[b] for b in sorted(bits)},
        "JUMP_LEDGE": bits.get(1024, 0),
        "distinct_values": len(set(descs.values())),
        "zones": len(set(zone_of.values())),
        "zone_list": sorted(set(zone_of.values())),
        "zoned_markers": len(zone_of),
        "largest_zone": max(per_zone.values()) if per_zone else 0,
        "goals": len(goals),
        "goal_list": goals,
        "goal_calls": len(rec["G"]),
        "goal_calls_on_entity_markers": on_entity(int(k) for _, k in rec["G"]),
        "view_ofs_z": len(rec["view"]),
        "view_ofs_z_on_entity_markers": on_entity(int(k) for k, _ in rec["view"]),
        "T": len(rec["T"]),
        "T_values": sorted({int(v) for _, v in rec["T"]}),
        "dm6_door": [f"m{k}" for (k,) in rec["door"]],
        "problems": problems,
    }


def bitname(b):
    return NAMED.get(b, f"unnamed {b}")


def markdown(rows):
    out = []
    cols = [r["map"] for r in rows]
    def line(label, key, fmt=str):
        out.append(f"| {label} | " + " | ".join(fmt(r[key]) for r in rows) + " |")
    out.append("| | " + " | ".join(cols) + " |")
    out.append("|---|" + "---:|" * len(cols))
    line("Placed markers (`N`)", "placed")
    line("Entity markers before them", "entity")
    line("First placed marker", "first_placed")
    line("Last marker", "last_marker")
    line("Links (`.P0`–`.P5`)", "links")
    line("Described links (`.D0`–`.D5`)", "described")
    line("… with a named bit", "named")
    line("… with a bit some code tests by name", "tested_bit")
    line("… with only unnamed bits (1, 2, 8)", "unnamed_only")
    line("… with an unnamed bit at all", "with_unnamed_bit")
    line("Distinct description values", "distinct_values")
    line("Zones", "zones")
    line("Zoned markers", "zoned_markers")
    line("Largest zone (markers)", "largest_zone")
    line("Goal indices", "goals")
    line("`G` calls", "goal_calls")
    line("`.view_ofs_z` overrides", "view_ofs_z")
    line("`.T` assignments", "T")
    out.append("")
    allbits = sorted({int(b) for r in rows for b in r["by_bit"]})
    out.append("| Bit | Name | " + " | ".join(cols) + " |")
    out.append("|---:|---|" + "---:|" * len(cols))
    for b in allbits:
        out.append(f"| {b} | {bitname(b)} | " + " | ".join(str(r["by_bit"].get(str(b), 0)) for r in rows) + " |")
    out.append("")
    for r in rows:
        out.append(f"- {r['map']}: zones {r['zone_list']}; goals {r['goal_list']}; "
                   f"links by slot {r['links_by_slot']}; .T values {r['T_values']}; "
                   f"dm6_door {r['dm6_door'] or 'none'}; problems {r['problems'] or 'none'}")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--src", default="workflow/code/0.12c/src")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    rows = []
    for m in MAPS:
        name, rec, bad = parse(pathlib.Path(a.src) / f"map_{m}.qc")
        if name != f"map_{m}":
            bad.append(f"function name {name!r}")
        rows.append(count(m, rec, bad))
    print(json.dumps(rows, indent=1) if a.json else markdown(rows))
    failed = [f"{r['map']}: {p}" for r in rows for p in r["problems"]]
    if a.check:
        for r in rows:
            for k, v in EXPECTED[r["map"]].items():
                if r[k] != v:
                    failed.append(f"{r['map']}: {k} is {r[k]}, example.md says {v}")
        print("\ncheck: " + ("all counts match example.md section 1" if not failed else "FAILED"),
              file=sys.stderr)
    for f in failed:
        print("  " + f, file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
