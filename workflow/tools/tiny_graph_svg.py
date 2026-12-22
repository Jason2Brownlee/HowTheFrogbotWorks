# Generates static/figures/f44_tiny_graph.svg (Chapter 2, the graph used to explain relaxation).
# Usage: python3 workflow/tools/tiny_graph_svg.py static/figures/f44_tiny_graph.svg
# An invented four-vertex graph drawn as a map view. The script runs the
# relaxation of Calc_G_time_2_apply on it (in place, in marker and slot order,
# strict test, stop after a pass with no change) and fails unless the passes are
# those of Table 2.8 and the final times are the shortest ones.
import itertools
import sys
import figkit as k

NAMES = 'ABCD'
LINKS = {'A': [('B', 1), ('D', 3)], 'B': [('D', 1)], 'C': [('A', 1)], 'D': []}
NONE = 1000
# Table 2.8: times to D for A, B, C and D before the first pass and after each one.
TABLE = [(1000, 1000, 1000, 0), (3, 1, 4, 0), (2, 1, 3, 0), (2, 1, 3, 0)]

k.source('marker.qc', 588, 'if (m.G1_time > (P_time + m_P.G1_time))')
time = {n: NONE for n in NAMES}
time['D'] = 0
rows = [tuple(time.values())]
while True:
    changed = False
    for m in NAMES:
        for other, seconds in LINKS[m]:
            if time[m] > seconds + time[other]:
                time[m] = seconds + time[other]
                changed = True
    rows.append(tuple(time.values()))
    if not changed:
        break
if rows != TABLE:
    k.fail(f'the passes are {rows}, Table 2.8 has {TABLE}')


def length(path):
    steps = [dict(LINKS[a]).get(b) for a, b in zip(path, path[1:])]
    return None if None in steps else sum(steps)


for start in 'ABC':
    routes = [length((start, *mid, 'D')) for n in range(3)
              for mid in itertools.permutations(set('ABC') - {start}, n)]
    if min(r for r in routes if r is not None) != time[start]:
        k.fail(f'{start} does not end at its shortest time')

fig = k.Figure(720, 236, 'A small directed, weighted graph as the Frogbot stores it',
               'Four markers in a row, C, A, B and D. One-way links run from C to A, from A to B '
               'and from B to D, each taking 1 second, and a fourth runs from A over B to D and '
               'takes 3 seconds. Below, the same links are written as a waypoint file would: '
               'A.P0=B, A.P1=D, B.P0=D and C.P0=A.')
P = {'C': (90, 128), 'A': (270, 128), 'B': (450, 128), 'D': (630, 128)}
for a, b in (('C', 'A'), ('A', 'B'), ('B', 'D')):
    fig.link([P[a], P[b]])
    fig.text((P[a][0] + P[b][0]) / 2, 118, '1 s', 16, 'bold')
fig.link([P['A'], (330, 62), (570, 62), P['D']])
fig.text(450, 52, '3 s', 16, 'bold')
for n, (x, y) in P.items():
    fig.dot(x, y)
    fig.text(x, y + 30, n, 16, 'bold')
fig.text(630, 178, 'the destination', 15, 'normal', 'middle', k.SOFT)
fig.text(28, 214, 'As links: A.P0=B, A.P1=D, B.P0=D, C.P0=A', 16, 'normal', 'start')
fig.write(sys.argv[1])
