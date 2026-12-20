# Generates static/figures/f08_first_pass.svg (Chapter 2, Calc_G_time_1 and TravelTime).
# Usage: python3 workflow/tools/first_pass_svg.py static/figures/f08_first_pass.svg
# A flow of the first loader's think. Every test, value and call drawn is
# checked against the stored marker.qc and the function inventory.
import sys
import figkit as k

M = 'marker.qc'
k.calls('Calc_G_time_1', 'TravelTime')
k.source(M, 429, 'if (m.flags & FL_MARKER)')
k.source(M, 433, 'if (m.Z_)')
k.source(M, 435, 'if (m.P0)')
k.source(M, 438, 'TravelTime();')
k.source(M, 439, 'm.P0_time = traveltime;')
k.source(M, 478, 'if (!m.G1_) {m.G1_time = 1000; m.G1_ = dropper;}')
k.source(M, 520, 'if (m.S_ != 1) m.S1_time = 1000;')
k.source(M, 553, 'm.touch_marker = m;')
k.source(M, 558, 'm = nextent(m);')
k.source(M, 560, 'if (!m)')
k.source(M, 562, 'm = first_ent;')
k.source(M, 564, 'load_position1.think = Calc_G_time_2;')
k.source(M, 405, 'if (m.classname == "trigger_teleport")')
k.source(M, 406, 'traveltime = 0.5;')
k.source(M, 408, 'vlen((to_marker.absmin + to_marker.view_ofs) - m_pos) / sv_maxspeed')
for name in ('Calc_G_time_1', 'TravelTime'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')

fig = k.Figure(720, 650, 'The first loader\'s think: Calc_G_time_1 and TravelTime',
               'Flow. Calc_G_time_1 walks every entity once. For an entity without '
               'FL_MARKER it only moves on. For a marker in a zone it calls TravelTime for '
               'each link that is set and stores the result in .P0_time to .P5_time; '
               'TravelTime gives 0.5 seconds if the link starts at a trigger_teleport and '
               'otherwise the straight-line distance between the two points divided by '
               'sv_maxspeed. Every marker, zoned or not, then gets its starting values: 0 for '
               'its own goal, zone and sub-zone, 1000 and the entity dropper for every other, '
               'and itself as its touch marker. At the end of the entity list the first loader '
               'is switched to Calc_G_time_2 and the cursor goes back to the first entity. '
               'Both functions are Field\'s code.', data=True)

CX = 208
L, R = 76, 340
fig.text(28, 24, 'the first loader’s think, after LoadMarkers()', 15, 'normal', 'start', k.SOFT)
fig.arrow([(CX, 32), (CX, 48)])
d1 = (CX, 84); fig.diamond(*d1, 196, 68, ['FL_MARKER?'])
d2 = (CX, 186); fig.diamond(*d2, 196, 68, ['in a zone?', '.Z_'])
b1 = (L, 250, R - L, 56); fig.box(*b1, 'field', ['each link that is set:', 'TravelTime(), then .Pn_time'], bold_first=False)
b2 = (L, 338, R - L, 76); fig.box(*b2, 'field', ['start values: own goal, zone,', 'sub-zone 0; others 1000 and', 'dropper; itself as touch marker'], bold_first=False)
b3 = (L, 444, R - L, 44); fig.box(*b3, 'field', ['m = nextent(m)'], bold_first=False)
d3 = (CX, 536); fig.diamond(*d3, 200, 68, ['end of the list?'])
b4 = (L, 590, R - L, 52); fig.box(*b4, 'field', ['first loader to Calc_G_time_2()'], bold_first=False)


def label(x, y, s, anchor='start'):
    fig.text(x, y, s, 15, 'bold', anchor)


fig.arrow([(CX, d1[1] + 34), (CX, d2[1] - 36)]); label(CX + 8, d1[1] + 52, 'yes')
fig.arrow([(CX + 98, d1[1]), (370, d1[1]), (370, b3[1] + 22), (R + 2, b3[1] + 22)])
label(CX + 106, d1[1] - 8, 'no')
fig.arrow([(CX, d2[1] + 34), (CX, b1[1] - 2)]); label(CX + 8, d2[1] + 52, 'yes')
fig.arrow([(CX - 98, d2[1]), (56, d2[1]), (56, b2[1] + 38), (L - 2, b2[1] + 38)])
label(CX - 106, d2[1] - 8, 'no', 'end')
fig.arrow([(CX, b1[1] + 56), (CX, b2[1] - 2)])
fig.arrow([(CX, b2[1] + 76), (CX, b3[1] - 2)])
fig.arrow([(CX, b3[1] + 44), (CX, d3[1] - 36)])
fig.arrow([(CX, d3[1] + 34), (CX, b4[1] - 2)]); label(CX + 8, d3[1] + 50, 'yes')
fig.arrow([(CX - 100, d3[1]), (34, d3[1]), (34, 44), (CX, 44)], head=False)
label(CX - 108, d3[1] - 8, 'no', 'end')

# TravelTime, called from b1
tx, tw = 430, 262
tb = (tx, 250, tw, 56); fig.box(*tb, 'field', ['TravelTime()', 'one link, m to to_marker'], bold_first=False)
fig.arrow([(R, 278), (tx - 2, 278)])
td = (tx + tw / 2, 372); fig.diamond(*td, 230, 84, ['link starts at a', 'trigger_teleport?'])
fig.arrow([(td[0], 306), (td[0], td[1] - 44)])
y0 = 456
yes = (tx, y0, 112, 56); fig.box(*yes, 'data', ['0.5 s'], bold_first=False)
no = (tx + 130, y0, tw - 130, 76); fig.box(*no, 'data', ['distance', '÷ sv_maxspeed', '(320 to 400)'], bold_first=False)
fig.arrow([(tx + 56, td[1] + 42 * (1 - (td[0] - tx - 56) / 115)), (tx + 56, y0 - 2)])
label(tx + 48, td[1] + 44, 'yes', 'end')
fig.arrow([(td[0] + 65, td[1] + 42 * (1 - 65 / 115)), (td[0] + 65, y0 - 2)])
label(td[0] + 73, td[1] + 44, 'no')
fig.write(sys.argv[1])
