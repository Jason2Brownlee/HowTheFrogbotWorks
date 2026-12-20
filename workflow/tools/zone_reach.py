#!/usr/bin/env python3
"""Find zone members that a lookup from inside their own zone reads as "no route".

Usage: python3 -I workflow/tools/zone_reach.py [--src workflow/code/0.12c/src]

Why. Calc_G_time_2_apply (marker.qc 613-647) relaxes the sub-zone times .S1_time to
.S32_time only across a link whose two ends share a zone (m.Z_ == m_P.Z_). A lookup
Zz_marker + Sk_time_ from a marker A to a marker B of zone z adds A's time to the nearest
member of z and that member's in-zone time to B. If A is itself in zone z, the nearest member
is A (time 0), so the lookup is exactly A's in-zone time to B, which stays at the 1000 of
Calc_G_time_1 when the zone's own links do not lead from A to B, even if the full link graph
does. This script lists, per map, the ordered pairs (A, B) of one zone where the full graph
has a route from A to B and the zone's own links do not.

It reads only links (mK.Pn=mJ) and zones (Zn(mK)) from the map files, so it needs neither
the waypoint positions nor the BSP entity list. It does not say which entities the markers
are (teleporter, spawn spot, item) or how often play reaches such a lookup.
"""
import re, sys, pathlib, collections, argparse

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAPS = ('dm4', 'dm6', 'ztndm3')


def load(path):
    s = path.read_bytes().decode('latin-1')
    links = collections.defaultdict(list)
    for a, _, b in re.findall(r'\bm(\d+)\.P([0-5])=m(\d+)', s):
        links[int(a)].append(int(b))
    zone, members = {}, collections.defaultdict(list)
    for z, a in re.findall(r'\bZ(\d+)\(m(\d+)\)', s):
        zone[int(a)] = int(z)
        members[int(z)].append(int(a))
    return links, zone, members


def reach(links, a, allowed=None):
    seen, stack = {a}, [a]
    while stack:
        x = stack.pop()
        for y in links[x]:
            if y not in seen and (allowed is None or y in allowed):
                seen.add(y)
                stack.append(y)
    return seen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(ROOT / 'workflow/code/0.12c/src'))
    args = ap.parse_args()
    for name in MAPS:
        links, zone, members = load(pathlib.Path(args.src) / f'map_{name}.qc')
        pairs, targets = 0, collections.defaultdict(set)
        total = sum(len(v) * (len(v) - 1) for v in members.values())
        for z, ms in members.items():
            inside = set(ms)
            for a in ms:
                local, full = reach(links, a, inside), reach(links, a)
                for b in ms:
                    if b != a and b not in local and b in full:
                        pairs += 1
                        targets[b].add(a)
        print(f'{name}: {pairs} of {total} ordered same-zone pairs read 1000 '
              f'although the link graph has a route; {len(targets)} target markers')
        for b in sorted(targets):
            print(f'  m{b} (zone {zone[b]}): from {len(targets[b])} members of its zone')


if __name__ == '__main__':
    main()
