#!/usr/bin/env python3
"""Say which published map_*.qc waypoint files keep to Frogbot 0.12c's limits.

Usage, from the project root (standard library only, reads and never writes):

    python3 -I workflow/tools/waypoint_library.py DIR            # one line per file, then totals
    python3 -I workflow/tools/waypoint_library.py DIR --bsp DIR2 # also check marker numbers

0.12c declares link slots P0-P5 and D0-D5, zones Z1-Z16, goals G1-G24 and
markers m1-m300. 0.13 adds P6, P7, D6, D7 and Z17-Z24. A file that uses more
than its loader declares does not compile. --bsp counts, for each map found in
DIR2, the entities whose spawn functions call AddToQue and compares the count
with the number of markers the file leaves before its first N() waypoint.
"""
import argparse
import pathlib
import re
import struct

QUEUED = set("""func_door func_door_secret func_button func_plat func_train
info_teleport_destination trigger_teleport trigger_changelevel trigger_multiple
trigger_once trigger_secret trigger_counter trigger_setskill
trigger_onlyregistered trigger_hurt trigger_push info_player_deathmatch""".split())


def read_map(path):
    text = path.read_text(encoding="latin-1")
    guarded = "#ifdef MAP_" in text
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"//[^\n]*|(?m:^\s*#.*$)", "", text)
    name = re.search(r"void\(\)\s*map_(\w+)\s*=", text)
    if not name:
        return None
    high = lambda rx: max([int(x) for x in re.findall(rx, text)] or [0])
    bits = 0
    for value in re.findall(r"\.D\d+\s*=\s*(\d+)", text):
        bits |= int(value)
    slot, zone, goal = high(r"\.[PD](\d+)\s*="), high(r"\bZ(\d+)\("), high(r"\bG(\d+)\(")
    marker, placed = high(r"\bm(\d+)\b"), len(re.findall(r"\bN\(", text))
    return {"map": name[1], "guarded": guarded, "slot": slot, "zone": zone,
            "marker": marker, "placed": placed, "bits": bits,
            "0.12c": slot <= 5 and zone <= 16 and goal <= 24 and marker <= 300,
            "0.13": slot <= 7 and zone <= 24 and goal <= 24 and marker <= 300}


def queued(path):
    data = path.read_bytes()
    _, start, size = struct.unpack("<iii", data[:12])
    count = 0
    for block in re.findall(r"\{(.*?)\}", data[start:start + size].decode("latin-1"), re.S):
        ent = dict(re.findall(r'"([^"]*)"\s+"([^"]*)"', block))
        kind = ent.get("classname", "")
        if int(float(ent.get("spawnflags", "0"))) & 2048:   # not in deathmatch
            continue
        count += kind in QUEUED or kind.startswith(("item_", "weapon_"))
    return count


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("dir", type=pathlib.Path)
    ap.add_argument("--bsp", type=pathlib.Path)
    args = ap.parse_args()
    files = sorted(p for p in args.dir.rglob("*") if re.fullmatch(r"(?i)map_.*\.qc", p.name))
    best, empty = {}, []
    for path in files:
        rec = read_map(path)
        if rec is None:
            empty.append(path.name)
            continue
        line = f"{path.name:22} {rec['map']:12} 0.12c {'yes' if rec['0.12c'] else 'no ':3} 0.13 {'yes' if rec['0.13'] else 'no ':3}"
        line += f" slot P{rec['slot']} zone Z{rec['zone']} last m{rec['marker']} N {rec['placed']} bits {rec['bits']}"
        line += " guarded" if rec["guarded"] else ""
        if args.bsp:
            hit = [p for p in args.bsp.rglob("*") if p.name.lower() == rec["map"].lower() + ".bsp"]
            if hit:
                found = queued(hit[0])
                left = rec["marker"] - rec["placed"]
                line += f" BSP queues {found}, file leaves {left}: {'agree' if found == left else 'DIFFER'}"
        print(line)
        old = best.setdefault(rec["map"], [False, False])
        best[rec["map"]] = [old[0] or rec["0.12c"], old[1] or rec["0.13"]]
    shipped = {"dm4", "dm6", "ztndm3"}
    other = {k: v for k, v in best.items() if k not in shipped}
    print(f"\n{len(files)} files, {len(best)} maps, {len(other)} besides dm4, dm6 and ztndm3; "
          f"of those {sum(v[0] for v in other.values())} within 0.12c's limits, "
          f"{sum(v[1] for v in other.values())} within 0.13's")
    print("beyond 0.12c:", " ".join(sorted(k for k, v in other.items() if not v[0])) or "none")
    if empty:
        print("no live map function:", " ".join(empty))


if __name__ == "__main__":
    main()
