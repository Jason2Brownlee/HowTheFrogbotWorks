# Generates static/figures/f31_path_detail.svg (Chapter 5, what LOOKAHEAD changes).
# Usage: python3 workflow/tools/path_detail_svg.py static/figures/f31_path_detail.svg
# Map view. m121, m57 and m122 in side view at their map_dm6.qc coordinates (x to
# the right, height up, one scale), the link the bot walks drawn heavy, and the
# sums with and without the link time that EvalPath leaves out. Positions, links,
# descriptions and times are read from map_dm6.qc; times use TravelTime's 320.
import math
import re
import sys
import figkit as k

text = (k.SRC / 'map_dm6.qc').read_text(encoding='latin-1')
pos = {52 + i: tuple(float(v) for v in p)
       for i, p in enumerate(re.findall(r"N\('(-?[\d.]+) (-?[\d.]+) (-?[\d.]+)'\)", text))}


def link(a, n, b, bits=0):
    """Travel time of link a.Pn, after checking its target and description."""
    if not re.search(rf'\bm{a}\.P{n}=m{b};', text):
        k.fail(f'm{a}.P{n} is not m{b}')
    found = re.search(rf'\bm{a}\.D{n}=(\d+)', text)
    if (int(found[1]) if found else 0) != bits:
        k.fail(f'm{a}.D{n} is not {bits}')
    return math.dist(pos[a], pos[b]) / 320


for line, part in ((820, 'test_marker = from_marker'), (838, 'LOOKAHEAD'),
                   (841, 'from_marker = from_marker.P0'),
                   (876, 'total_goal_time = path_time + traveltime'),
                   (890, 'linked_marker_ = test_marker')):
    k.source('botai.qc', line, part)

# The sums add the times as printed, so that a reader can check them. Unrounded,
# the shorter sum is 1.1675.
first = round(link(121, 0, 57, 3204), 4)
second = round(link(57, 0, 122, 8192), 4)
rest = round(link(122, 1, 120), 4) + round(link(120, 1, 58), 4)
want = ('0.3643', '0.5190', '0.8033', '1.6866', '1.1676')
got = tuple(f'{v:.4f}' for v in (first, second, rest, first + second + rest, first + rest))
if got != want:
    k.fail(f'times are {got}, the chapter says {want}')

S = 1.15
P = {m: (420 + (pos[m][0] - pos[57][0]) * S, 126 - (pos[m][2] - pos[57][2]) * S)
     for m in (121, 57, 122)}

fig = k.Figure(720, 384, 'What LOOKAHEAD leaves out on the link from m121 to m57',
               'Side view of m121, m57 and m122. The bot walks the heavy link from m121 to m57 '
               'in 0.3643 seconds. The link from m57 to m122, 0.5190 seconds, is not counted. '
               'The route on from m122, 0.8033 seconds, is. The full route takes 1.6866 seconds '
               'and the score uses 1.1676.')
fig.link([P[121], P[57]], 4)
fig.link([P[57], P[122]])
x, y = P[122]
fig.link([(x, y), (x - 150, y)])
for m in P:
    fig.dot(*P[m])

x, y = P[121]
fig.text(x + 16, y + 6, 'm121', 16, 'bold', 'start')
fig.text(x + 16, y + 26, 'the bot is here', 15, 'normal', 'start')
x, y = P[57]
fig.text(x + 16, y - 24, 'm57', 16, 'bold', 'start')
fig.text(x + 16, y - 4, 'the bot walks here', 15, 'normal', 'start')
x, y = P[122]
fig.text(x, y - 36, 'm122', 16, 'bold')
fig.text(x, y - 16, 'the link is scored from here', 15)
fig.text(x - 85, y + 24, f'{rest:.4f} s', 15, 'bold')
fig.text(x - 85, y + 43, 'on to m58, counted', 15)


def middle(a, b):
    return (P[a][0] + P[b][0]) / 2, (P[a][1] + P[b][1]) / 2


x, y = middle(121, 57)
fig.text(x + 20, y - 2, f'{first:.4f} s, counted', 15, 'bold', 'start')
fig.tag(x + 26, y + 17, 'LOOKAHEAD', 'start')
x, y = middle(57, 122)
fig.text(x + 8, y + 40, f'{second:.4f} s', 15, 'bold', 'end')
fig.text(x + 8, y + 59, 'not counted', 15, 'normal', 'end')

fig.add(f'<line x1="28" y1="282" x2="692" y2="282" stroke="{k.GUIDE}" stroke-width="1"/>')
cols = (250, 370, 490, 620)
for row, (name, parts, total) in enumerate((
        ('whole route', (first, second, rest), first + second + rest),
        ('time in the score', (first, None, rest), first + rest))):
    base = 312 + 28 * row
    fig.text(28, base, name, 16, 'normal', 'start')
    for i, part in enumerate(parts):
        fig.text(cols[i], base, 'left out' if part is None else f'{part:.4f}', 16)
        if i:
            fig.text((cols[i - 1] + cols[i]) / 2, base, '+', 16)
    fig.text((cols[2] + cols[3]) / 2, base, '=', 16)
    fig.text(cols[3], base, f'{total:.4f} s', 16, 'bold')
fig.text(28, 370, 'Side view: x to the right, height up. Heavy: the link the bot walks.', 15,
         'normal', 'start', k.SOFT)
fig.write(sys.argv[1])
