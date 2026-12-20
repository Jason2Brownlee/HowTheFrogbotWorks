# Generates static/figures/f11_zone_gap.svg (Chapter 2, a lookup that reads 1000 on dm6).
# Usage: python3 workflow/tools/zone_gap_svg.py static/figures/f11_zone_gap.svg
# Map view, schematic layout. Every marker, zone, link, description and time is
# read from map_dm6.qc and checked before the figure is written; the times use
# TravelTime's formula at sv_maxspeed 320.
import math
import re
import sys
import figkit as k

text = (k.SRC / 'map_dm6.qc').read_text(encoding='latin-1')
pos = {52 + i: tuple(float(v) for v in p)
       for i, p in enumerate(re.findall(r"N\('(-?[\d.]+) (-?[\d.]+) (-?[\d.]+)'\)", text))}
links, desc, zone, calls = {}, {}, {}, {}
for a, n, b in re.findall(r'\bm(\d+)\.P([0-5])=m(\d+)', text):
    links.setdefault(int(a), {})[int(n)] = int(b)
for a, n, v in re.findall(r'\bm(\d+)\.D([0-5])=(\d+)', text):
    desc.setdefault(int(a), {})[int(n)] = int(v)
for z, a in re.findall(r'\bZ(\d+)\(m(\d+)\)', text):
    zone[int(a)] = int(z)
    calls.setdefault(int(z), []).append(int(a))

if calls[13] != [13, 53, 66] or zone[102] != 9:
    k.fail('zone 13 is not m13, m53, m66, or m102 is not in zone 9')
DRAWN = {(53, 102), (53, 66), (53, 13), (66, 102), (66, 13), (13, 66), (102, 53)}
for a, b in DRAWN:
    if b not in links[a].values():
        k.fail(f'm{a} has no link to m{b}')
# Every in-zone link of zone 13 is drawn, and none of them reaches m53.
for a in calls[13]:
    for b in links[a].values():
        if zone.get(b) == 13 and (a, b) not in DRAWN:
            k.fail(f'in-zone link m{a} -> m{b} not drawn')
if [a for a, l in links.items() if 53 in l.values()] != [102]:
    k.fail('m102 is not the only marker that links to m53')
if desc[53][2] != 33 or desc[66][2] != 33 or links[53][2] != 13 or links[66][2] != 13:
    k.fail('the NO_LOOK descriptions are not where drawn')
k.source('defs.qc', 1579, 'NO_LOOK')


def t(a, b):
    return math.dist(pos[a], pos[b]) / 320


t1, t2 = t(66, 102), t(102, 53)
sub = calls[13].index(53) + 1

fig = k.Figure(720, 440, 'A lookup that reads 1000 on dm6: from m66 to m53',
               f'Map view, schematic layout. Zone 13 holds m13, m53 and m66; m102 is in zone 9. '
               f'Inside zone 13, m66 and m13 link to each other and m53 links to both, but no '
               f'link inside the zone leads to m53: its only incoming link comes from m102. A '
               f'lookup from m66 to m53 takes the nearest zone-13 member, m66 itself at 0 seconds, '
               f'and adds m66\'s sub-zone time to m53, S{sub}_time, which stays at 1000. The '
               f'route through m102 takes {t1:.4f} + {t2:.4f} = {t1 + t2:.4f} seconds.')

P = {102: (126, 170), 53: (352, 170), 66: (590, 110), 13: (590, 270)}
fig.ground(40, 52, 176, 276)
fig.text(52, 76, 'zone 9', 15, 'normal', 'start', k.SOFT)
fig.ground(252, 52, 440, 276)
fig.text(680, 76, 'zone 13', 15, 'normal', 'end', k.SOFT)


def off(a, b, d):
    (x1, y1), (x2, y2) = P[a], P[b]
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy)
    nx, ny = -dy / n * d, dx / n * d
    return [(x1 + nx, y1 + ny), (x2 + nx, y2 + ny)]


fig.link(off(102, 53, -6)); fig.link(off(53, 102, -6))
fig.link(off(66, 13, -6)); fig.link(off(13, 66, -6))
fig.link([P[53], P[66]])
fig.link([P[53], P[13]])
fig.link([P[66], (360, 84), P[102]])
for m, (x, y) in P.items():
    fig.dot(x, y)
fig.text(P[102][0], P[102][1] + 30, 'm102', 15)
fig.text(P[53][0] - 10, P[53][1] + 30, f'm53 (sub-zone {sub})', 15)
fig.text(P[66][0] + 16, P[66][1] - 12, 'm66', 15, anchor='start')
fig.text(P[13][0] + 16, P[13][1] + 22, 'm13', 15, anchor='start')
fig.tag(470, 262, 'NO_LOOK', 'middle')
fig.tag(606, 196, 'NO_LOOK', 'start')
fig.text(240, 160, f'{t2:.4f} s', 15, 'bold', 'middle')
fig.text(360, 72, f'{t1:.4f} s', 15, 'bold', 'middle')

y = 362
fig.text(28, y, f'Lookup m66 → m53: Z13_marker() gives m66 itself, 0 s; S{sub}_time at m66 is 1000.',
         15, 'normal', 'start')
fig.text(28, y + 24, f'Route through zone 9: {t1:.4f} + {t2:.4f} = {t1 + t2:.4f} s. '
         'The zone’s own links never reach m53.', 15, 'normal', 'start')
fig.text(28, y + 54, 'Layout schematic; m13 is a map entity whose position is unknown.', 15,
         'normal', 'start', k.SOFT)
fig.write(sys.argv[1])
