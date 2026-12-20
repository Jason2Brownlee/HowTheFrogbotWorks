# Generates static/figures/f09_relax_think.svg (Chapter 2, Calc_G_time_2 and its apply).
# Usage: python3 workflow/tools/relax_pass_svg.py static/figures/f09_relax_think.svg
# A flow of one loader think in the later frames, with the test that
# Calc_G_time_2_apply repeats for each destination. Every test drawn is checked
# against the stored marker.qc and the function inventory.
import sys
import figkit as k

M = 'marker.qc'
k.calls('Calc_G_time_2', 'Calc_G_time_2_apply')
k.source(M, 684, 'if (m.flags & FL_MARKER)')
k.source(M, 689, 'Calc_G_time_2_apply();')
k.source(M, 714, 'Calc_G_time_2_apply();')
k.source(M, 716, 'count_ = count_ + 1;')
k.source(M, 719, 'm = nextent(m);')
k.source(M, 721, 'if (!m)')
k.source(M, 725, 'if (no_change)')
k.source(M, 730, 'markers_loaded = load_frogbots = TRUE;')
k.source(M, 739, 'no_change = TRUE;')
k.source(M, 743, 'if (count_ == 40)')
k.source(M, 586, 'if (m_P)')
k.source(M, 588, 'if (m.G1_time > (P_time + m_P.G1_time)) { no_change = FALSE; m.G1_ = m_P.G1_;')
k.source(M, 613, 'if (m.Z_ == m_P.Z_)')
for name in ('Calc_G_time_2', 'Calc_G_time_2_apply'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')

fig = k.Figure(720, 700, 'One loader think in the later frames: Calc_G_time_2',
               'Flow. Each loader thinks once a frame and continues from the shared cursor '
               'm. For a marker it calls Calc_G_time_2_apply once for each of its six link '
               'slots and counts the marker. It then moves the cursor on. At the end of the '
               'entity list the cursor wraps to the first entity; if no_change is still true, '
               'the tables are final, markers_loaded and load_frogbots are set and the loaders '
               'are removed; otherwise no_change is set true and a new pass begins. After 40 '
               'markers the think returns. Calc_G_time_2_apply does nothing for an empty slot; '
               'otherwise, for each of 24 goals and 16 zones, and for 32 sub-zones only when '
               'the link stays inside one zone, it asks whether the time through this link is '
               'strictly shorter than the stored one and, if so, stores the new time and, for '
               'goals and zones, the member it leads to, and sets no_change false. Both '
               'functions are Field\'s code.', data=True)

CX, L, R = 208, 76, 340


def label(x, y, s, anchor='start'):
    fig.text(x, y, s, 15, 'bold', anchor)


fig.text(28, 24, 'each loader’s think, once a frame, from the shared cursor m', 15,
         'normal', 'start', k.SOFT)
fig.arrow([(CX, 32), (CX, 48)])
d1 = (CX, 84); fig.diamond(*d1, 196, 68, ['FL_MARKER?'])
b1 = (L, 140, R - L, 56); fig.box(*b1, 'field', ['Calc_G_time_2_apply() for', 'each of six slots; count_ + 1'], bold_first=False)
b2 = (L, 224, R - L, 44); fig.box(*b2, 'field', ['m = nextent(m)'], bold_first=False)
d2 = (CX, 320); fig.diamond(*d2, 200, 68, ['end of the list?'])
d3 = (CX, 424); fig.diamond(*d3, 200, 68, ['no_change?'])
b3 = (L, 484, R - L, 56); fig.box(*b3, 'data', ['markers_loaded = TRUE', 'loaders removed'], bold_first=False)
b4 = (440, 396, 252, 56); fig.box(*b4, 'field', ['no_change = TRUE', 'a new pass begins'], bold_first=False)
d4 = (CX, 616); fig.diamond(*d4, 200, 68, ['40 markers?'])

fig.arrow([(CX, d1[1] + 34), (CX, b1[1] - 2)]); label(CX + 8, d1[1] + 52, 'yes')
fig.arrow([(CX + 98, d1[1]), (370, d1[1]), (370, b2[1] + 22), (R + 2, b2[1] + 22)])
label(CX + 106, d1[1] - 8, 'no')
fig.arrow([(CX, b1[1] + 56), (CX, b2[1] - 2)])
fig.arrow([(CX, b2[1] + 44), (CX, d2[1] - 36)])
fig.arrow([(CX, d2[1] + 34), (CX, d3[1] - 36)]); label(CX + 8, d2[1] + 52, 'yes')
fig.arrow([(CX - 100, d2[1]), (56, d2[1]), (56, d4[1] - 52), (CX, d4[1] - 52), (CX, d4[1] - 36)])
label(CX - 108, d2[1] - 8, 'no', 'end')
fig.arrow([(CX, d3[1] + 34), (CX, b3[1] - 2)]); label(CX + 8, d3[1] + 52, 'yes')
fig.arrow([(CX + 100, d3[1]), (b4[0] - 2, d3[1])]); label(CX + 108, d3[1] - 8, 'no')
fig.arrow([(b4[0] + 126, b4[1] + 56), (b4[0] + 126, d4[1] - 52), (CX, d4[1] - 52)], head=False)
fig.arrow([(CX + 100, d4[1]), (b4[0] + 40, d4[1])])
label(CX + 108, d4[1] - 8, 'yes')
fig.text(b4[0] + 44, d4[1] + 6, 'return: next think', 15, 'normal', 'start')
fig.arrow([(CX - 100, d4[1]), (34, d4[1]), (34, 44), (CX - 2, 44)])
label(CX - 108, d4[1] - 8, 'no', 'end')

# The test Calc_G_time_2_apply repeats
ax, aw = 440, 252
fig.box(ax, 132, aw, 72, 'field', ['each destination: 24 goals,', '16 zones and, inside one', 'zone, 32 sub-zones'],
        bold_first=False)
fig.arrow([(R, b1[1] + 28), (ax - 2, b1[1] + 28)])
fig.box(ax, 228, aw, 76, 'data', ['if P_time + m_P’s time is less', 'than m’s: store it and the', 'member; no_change = FALSE'],
        bold_first=False)
fig.arrow([(ax + aw / 2, 204), (ax + aw / 2, 226)])
fig.write(sys.argv[1])
