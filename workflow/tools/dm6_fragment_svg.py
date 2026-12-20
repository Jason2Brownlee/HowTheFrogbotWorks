# Generates static/figures/f13_dm6_fragment.svg (Chapter 2, the dm6 duel's part of the graph).
# Usage: python3 workflow/tools/dm6_fragment_svg.py static/figures/f13_dm6_fragment.svg
# Map view. The six placed waypoints are drawn in side view at their map_dm6.qc
# coordinates (x to the right, height up, one scale); they lie within 5 units of
# one another in y, so the view loses almost nothing. The map's own entities
# have no stored position and sit in a schematic strip on the right. Every
# marker, zone, goal, link, description and time is read from map_dm6.qc and
# checked before the figure is written; times use TravelTime's formula at 320.
import math
import re
import sys
import figkit as k

text = (k.SRC / 'map_dm6.qc').read_text(encoding='latin-1')
pos = {52 + i: tuple(float(v) for v in p)
       for i, p in enumerate(re.findall(r"N\('(-?[\d.]+) (-?[\d.]+) (-?[\d.]+)'\)", text))}
links, desc, zone, goal = {}, {}, {}, {}
for a, n, b in re.findall(r'\bm(\d+)\.P([0-5])=m(\d+)', text):
    links.setdefault(int(a), {})[int(n)] = int(b)
for a, n, v in re.findall(r'\bm(\d+)\.D([0-5])=(\d+)', text):
    desc.setdefault(int(a), {})[int(n)] = int(v)
for z, a in re.findall(r'\bZ(\d+)\(m(\d+)\)', text):
    zone[int(a)] = int(z)
for g, a in re.findall(r'\bG(\d+)\(m(\d+)\)', text):
    goal[int(a)] = int(g)
door = int(re.search(r'dm6_door=m(\d+)', text).group(1))
BITS = {4: 'DIFFICULT', 128: 'WAIT_GROUND', 1024: 'JUMP_LEDGE', 2048: 'LOOKAHEAD',
        256: 'DM6_DOOR', 8192: 'HIGH_ENOUGH'}
for v, name in BITS.items():
    k.source('defs.qc', {4: 1578, 32: 1579, 128: 1580, 256: 1581, 512: 1582, 1024: 1583,
                         2048: 1584, 8192: 1585}[v], f'{name}\t')

# What the figure draws, each checked against the file.
LINKS = [(121, 0, 57), (121, 1, 41), (121, 2, 23), (121, 3, 112), (57, 0, 122),
         (122, 1, 120), (120, 1, 58), (112, 0, 44)]
for a, n, b in LINKS:
    if links[a].get(n) != b:
        k.fail(f'm{a}.P{n} is not m{b}')
if set(links[121]) != {0, 1, 2, 3}:
    k.fail('m121 has links not drawn')
DESC = {(121, 0): 3204, (121, 3): 256, (57, 0): 8192}
for (a, n), v in DESC.items():
    if desc.get(a, {}).get(n) != v:
        k.fail(f'm{a}.D{n} is not {v}')
for a, n, b in LINKS:
    if (a, n) not in DESC and desc.get(a, {}).get(n):
        k.fail(f'm{a}.D{n} has a description not drawn')
ZONES = {121: 9, 41: 9, 23: 9, 57: 12, 122: 12, 120: 12, 58: 12, 112: 1, 44: 1, 45: 1,
         46: 1, 47: 1}
for m, z in ZONES.items():
    if zone[m] != z:
        k.fail(f'm{m} is not in zone {z}')
if sorted(m for m, z in zone.items() if z == 1) != [44, 45, 46, 47, 112]:
    k.fail('zone 1 is not m44-m47 and m112')
if goal.get(23) != 11 or goal.get(44) != 5 or goal.get(47) != 6 or door != 41:
    k.fail('goal numbers or dm6_door differ')
for m in (121, 57, 122, 120, 58, 112):
    if abs(pos[m][1] + 1088) > 5:
        k.fail(f'm{m} is not within 5 units of y = -1088')


def t(a, b):
    return math.dist(pos[a], pos[b]) / 320


S = 0.9
def px(m): return 60 + (pos[m][0] - 299) * S
def py(m): return 96 + (128 - pos[m][2]) * S


P = {m: (px(m), py(m)) for m in (121, 57, 122, 120, 58, 112)}
P.update({41: (440, 316), 23: (340, 316), 44: (530, 494), 45: (440, 494), 46: (440, 548),
          47: (530, 548)})

fig = k.Figure(720, 660, 'The dm6 duel\'s part of the waypoint graph, as the loader leaves it',
               'Map view. Six placed waypoints in side view at their stored coordinates: m58, '
               'm120, m122 and m57 in zone 12 on a raised walkway, m121 in zone 9 below and to '
               'the right, and m112 in zone 1 far below. m121 links to m57 with description '
               '3204 (DIFFICULT, WAIT_GROUND, JUMP_LEDGE, LOOKAHEAD), to the door entity m41 '
               'and the item m23 (goal 11) in zone 9, and to m112 with DM6_DOOR. The route '
               'm121, m57, m122, m120, m58 is drawn heavy, with link times 0.3643, 0.5190 '
               '(HIGH_ENOUGH), 0.4991 and 0.3042 seconds; the link to m112 takes 0.8278 '
               'seconds. Zone 1 holds m112 and the map entities m44 (goal 5), m45, m46 and m47 '
               '(goal 6), entered from m112. Map entities have no stored position and are '
               'placed schematically on the right.')

# zones, and dotted outlines around the entities placed schematically
fig.ground(36, 52, 420, 118)
fig.text(48, 74, 'zone 12', 15, 'normal', 'start', k.SOFT)
fig.ground(290, 196, 290, 176)
fig.text(302, 218, 'zone 9', 15, 'normal', 'start', k.SOFT)
fig.ground(396, 440, 296, 150)
fig.text(680, 578, 'zone 1', 15, 'normal', 'end', k.SOFT)
for x, y, w, h in ((300, 290, 190, 72), (410, 466, 160, 128)):
    fig.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{k.SOFT}" '
            'stroke-width="1" stroke-dasharray="2 4"/>')

# links
route = [(121, 57), (57, 122), (122, 120), (120, 58)]
for a, b in route:
    fig.link([P[a], P[b]], 4)
for b in (41, 23):
    fig.link([P[121], P[b]])
fig.link([P[121], P[112]])
fig.link([P[112], P[44]])
for m in P:
    fig.dot(*P[m])

# labels
fig.text(P[58][0], P[58][1] + 26, 'm58', 15)
fig.text(P[120][0], P[120][1] + 26, 'm120', 15)
fig.text(P[122][0], P[122][1] - 14, 'm122', 15)
fig.text(P[57][0] - 4, P[57][1] + 28, 'm57', 15, anchor='end')
fig.text(P[121][0] + 14, P[121][1] + 22, 'm121', 15, anchor='start')
fig.text(P[112][0] + 14, P[112][1] + 5, 'm112', 15, anchor='start')
fig.text(P[41][0], P[41][1] + 24, 'm41 door', 15, anchor='middle')
fig.text(P[23][0], P[23][1] + 24, 'm23 goal 11', 15, anchor='middle')
fig.text(P[44][0], P[44][1] + 24, 'm44 goal 5', 15, anchor='middle')
fig.text(P[45][0], P[45][1] + 24, 'm45', 15, anchor='middle')
fig.text(P[46][0], P[46][1] + 24, 'm46', 15, anchor='middle')
fig.text(P[47][0], P[47][1] + 24, 'm47 goal 6', 15, anchor='middle')


def mid(a, b, dy=0, dx=0):
    return (P[a][0] + P[b][0]) / 2 + dx, (P[a][1] + P[b][1]) / 2 + dy


for a, b in route[1:]:
    x, y = mid(a, b, -14)
    fig.text(x, y, f'{t(a, b):.4f}', 15, 'bold')
x, y = mid(57, 122, 30)
fig.tag(x - 4, y + 4, 'HIGH_ENOUGH')
x, y = mid(121, 57)
fig.text(x - 14, y + 10, f'{t(121, 57):.4f}', 15, 'bold', 'end')
for i, name in enumerate(['DIFFICULT', 'WAIT_GROUND', 'JUMP_LEDGE', 'LOOKAHEAD']):
    fig.tag(x + 40, y - 34 + 18 * i, name, 'start')
x, y = mid(121, 112)
fig.tag(x + 16, y - 4, 'DM6_DOOR', 'start')
fig.text(x + 16, y + 16, f'{t(121, 112):.4f}', 15, 'bold', 'start')

# scale bar: 100 units
fig.add(f'<line x1="60" y1="600" x2="{60 + 100 * S:g}" y2="600" stroke="{k.INK}" stroke-width="2"/>')
fig.text(60 + 50 * S, 622, '100 units', 15)
fig.text(28, 648, 'Side view: x to the right, height up. Heavy: the duel’s route. Dotted '
         'outline: position unknown.', 15, 'normal', 'start', k.SOFT)
fig.write(sys.argv[1])
