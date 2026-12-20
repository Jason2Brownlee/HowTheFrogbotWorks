# Generates static/figures/f10_zone_lookup.svg (Chapter 2, what Zn() stores and how a lookup reads it).
# Usage: python3 workflow/tools/zone_lookup_svg.py static/figures/f10_zone_lookup.svg
# Code figure for the dm6 duel's lookup from m121 to m58. The function fields,
# the sub-zone index and the times are checked against marker.qc, botai.qc
# and map_dm6.qc before the figure is written.
import re
import sys
import figkit as k

M = 'marker.qc'
k.calls('Z12', 'Set_sub_arrival_time')
k.source(M, 1279, 'void(entity marker) Z12 =')
k.source(M, 1283, 'marker.zone_marker = Z12_marker;')
k.source(M, 1284, 'Z12_S_index = Z12_S_index + 1;')
k.source(M, 817, 'marker.S_ = S_index;')
k.source(M, 853, 'marker.sub_arrival_time = S8_time_;')
k.source(M, 1275, 'middle_marker = from_marker.Z12_;')
k.source(M, 1276, 'zone_time = from_marker.Z12_time;')
k.source(M, 788, 'traveltime = zone_time + middle_marker.S8_time;')
k.source('botai.qc', 187, 'from_marker = touch_marker_;')
k.source('botai.qc', 189, 'to_marker.zone_marker();')
k.source('botai.qc', 190, 'to_marker.sub_arrival_time();')
for name in ('Z12', 'Set_sub_arrival_time', 'Z12_marker', 'S8_time_', 'EvalGoal'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')
# m58 is the eighth Z12 call in map_dm6.qc, so its sub-zone is 8.
text = (k.SRC / 'map_dm6.qc').read_text(encoding='latin-1')
z12 = [int(m) for z, m in re.findall(r'\bZ(\d+)\(m(\d+)\)', text) if z == '12']
if z12.index(58) != 7:
    k.fail('m58 is not the eighth Z12 call')

fig = k.Figure(720, 520, 'What Z12 stores on m58, and how a lookup from m121 reads it',
               'Code figure in two parts. At load, the map file\'s Z12(m58), the eighth Z12 '
               'call on dm6, runs Z12, which stores on m58 zone 12, itself as its zone\'s '
               'member and the lookup function Z12_marker, and calls Set_sub_arrival_time, '
               'which stores sub-zone 8 and the function S8_time_. In the think pass, '
               'EvalGoal, with from_marker m121, calls m58\'s two function fields. Z12_marker '
               'reads m121\'s .Z12_ and .Z12_time into the globals middle_marker and zone_time; '
               'S8_time_ adds middle_marker\'s .S8_time and leaves the sum in traveltime. All '
               'four functions are Field\'s code.', data=True)

BH = 56


def place(x, y, w, kind, rows, h=BH):
    fig.box(x, y, w, h, kind, rows, bold_first=False)
    return dict(l=x, r=x + w, t=y, b=y + h, cy=y + h / 2, cx=x + w / 2)


def right(a, b):
    fig.arrow([(a['r'], a['cy']), (b['l'] - 2, a['cy'])])


fig.text(28, 24, 'At load: the map file’s Z12(m58), the eighth Z12 call', 15, 'bold', 'start', k.SOFT)
z = place(28, 40, 150, 'field', ['Z12()'])
ss = place(28, 124, 220, 'field', ['Set_sub_arrival_time()', 'nested tests on S_index'])
fig.arrow([(z['cx'], z['b']), (z['cx'], ss['t'] - 2)])
mf = place(330, 40, 362, 'data', ['m58: .Z_ = 12, .Z12_ = m58,', '.S_ = 8, .zone_marker = Z12_marker,',
                                  '.sub_arrival_time = S8_time_'], h=84)
fig.data_arrow([(z['r'], z['cy']), (mf['l'] - 2, z['cy'])])
fig.data_arrow([(ss['r'], ss['cy']), (300, ss['cy']), (300, mf['b'] - 14), (mf['l'] - 2, mf['b'] - 14)])

y = 208
fig.add(f'<line x1="28" y1="{y}" x2="692" y2="{y}" stroke="{k.GUIDE}" stroke-width="1"/>')
fig.text(28, y + 26, 'In the think pass: EvalGoal() prices m58 from m121', 15, 'bold', 'start', k.SOFT)
ev = place(28, y + 48, 172, 'field', ['EvalGoal()', 'from_marker = m121'])
zm = place(240, y + 48, 220, 'field', ['Z12_marker()', 'via m58.zone_marker'])
s8 = place(240, y + 144, 220, 'field', ['S8_time_()', 'via m58.sub_arrival_time'])
fig.arrow([(ev['r'], ev['cy']), (216, ev['cy']), (216, s8['cy']), (s8['l'] - 2, s8['cy'])])
fig.arrow([(216, zm['cy']), (zm['l'] - 2, zm['cy'])])
fig.text(224, zm['cy'] - 8, '1', 15, 'bold', 'start')
fig.text(224, s8['cy'] - 8, '2', 15, 'bold', 'start')
m121 = place(488, y + 48, 204, 'data', ['m121: .Z12_, .Z12_time', 'm57; at most 0.3643 s'])
fig.data_arrow([(m121['l'], m121['cy']), (zm['r'] + 2, zm['cy'])])
m57 = place(488, y + 144, 204, 'data', ['m57: .S8_time', '1.3223 s'])
fig.data_arrow([(m57['l'], m57['cy']), (s8['r'] + 2, s8['cy'])])
out = place(240, y + 236, 452, 'data', ['traveltime = zone_time + middle_marker.S8_time',
                                        'at most 0.3643 + 1.3223 = 1.6866 s'])
fig.data_arrow([(s8['cx'], s8['b']), (s8['cx'], out['t'] - 2)])
fig.write(sys.argv[1])
