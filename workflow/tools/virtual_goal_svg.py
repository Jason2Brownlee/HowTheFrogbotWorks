# Generates static/figures/f12_virtual_goal.svg (Chapter 2, AssignVirtualGoal).
# Usage: python3 workflow/tools/virtual_goal_svg.py static/figures/f12_virtual_goal.svg
# A flow over the members of the item's zone. Every test is checked against
# the stored marker.qc before the figure is written.
import sys
import figkit as k

M = 'marker.qc'
k.source(M, 247, 'marker_ = self.Z_head;')
k.source(M, 249, 'while (marker_)')
k.source(M, 251, 'test_goal = marker_;')
k.source(M, 252, 'if (test_goal.nextthink)')
k.source(M, 256, 'test_goal = marker_.P0;')
k.source(M, 257, 'if ((test_goal.G_ != goal_number) || (test_goal.nextthink))')
k.source(M, 271, 'test_goal = marker_.P5;')
k.source(M, 274, 'if ((marker_.nextthink > 0) && (marker_.think == SUB_regen))')
k.source(M, 275, 'test_goal = marker_;')
k.source(M, 277, 'test_goal = dropper;')
k.source(M, 285, 'marker_.virtual_goal = test_goal;')
k.source(M, 287, 'marker_ = marker_.Z_next;')
if k.lineage('AssignVirtualGoal') != 'field':
    k.fail('AssignVirtualGoal is drawn as Field\'s code')

fig = k.Figure(720, 600, 'AssignVirtualGoal: a stand-in for each member of the item\'s zone',
               'Flow. Starting from the item that was just taken or respawned, the function '
               'walks every marker of that item\'s zone through .Z_head and .Z_next. A marker '
               'with no pending think is its own virtual goal. For a marker that is waiting, '
               'the first of its links P0 to P5, in slot order, with the same goal number and '
               'no pending think becomes the stand-in. If there is none, a marker whose think '
               'is SUB_regen with a positive .nextthink stays its own virtual goal, and '
               'anything else gets dropper, which is worth nothing. AssignVirtualGoal is '
               'Field\'s code.', data=True)

CX, L, R = 196, 60, 332


def label(x, y, s, anchor='start'):
    fig.text(x, y, s, 15, 'bold', anchor)


fig.text(28, 24, 'self: the item just taken or respawned', 15, 'normal', 'start', k.SOFT)
b0 = (L, 36, R - L, 44); fig.box(*b0, 'field', ['first member: self.Z_head'], bold_first=False)
d1 = (CX, 140); fig.diamond(*d1, 212, 76, ['member waiting?', '.nextthink set'])
d2 = (CX, 262); fig.diamond(*d2, 264, 100, ['a link .P0 to .P5,', 'same goal number,', 'not waiting?'])
d3 = (CX, 392); fig.diamond(*d3, 236, 84, ['think SUB_regen,', '.nextthink > 0?'])
o1 = (430, 112, 262, 56); fig.box(*o1, 'data', ['itself'], bold_first=False)
o2 = (430, 234, 262, 56); fig.box(*o2, 'data', ['the first such link,', 'in slot order'], bold_first=False)
o3 = (430, 364, 262, 56); fig.box(*o3, 'data', ['itself: a bot may wait'], bold_first=False)
o4 = (L, 460, R - L, 56); fig.box(*o4, 'data', ['dropper: worth nothing'], bold_first=False)
b5 = (430, 460, 262, 56); fig.box(*b5, 'field', ['.virtual_goal set;', 'next member: .Z_next'], bold_first=False)

fig.arrow([(CX, 80), (CX, d1[1] - 40)])
fig.arrow([(CX + 106, d1[1]), (o1[0] - 2, d1[1])]); label(CX + 112, d1[1] - 8, 'no')
fig.arrow([(CX, d1[1] + 38), (CX, d2[1] - 50)]); label(CX + 8, d1[1] + 56, 'yes')
fig.arrow([(CX + 132, d2[1]), (o2[0] - 2, d2[1])]); label(CX + 138, d2[1] - 8, 'yes')
fig.arrow([(CX, d2[1] + 50), (CX, d3[1] - 44)]); label(CX + 8, d2[1] + 68, 'no')
fig.arrow([(CX + 118, d3[1]), (o3[0] - 2, d3[1])]); label(CX + 124, d3[1] - 8, 'yes')
fig.arrow([(CX, d3[1] + 42), (CX, o4[1] - 2)]); label(CX + 8, d3[1] + 60, 'no')
# every outcome sets .virtual_goal, then the next member
for o in (o1, o2, o3):
    fig.arrow([(o[0] + o[2], o[1] + o[3] / 2), (704, o[1] + o[3] / 2)], head=False)
fig.arrow([(704, o1[1] + 28), (704, b5[1] + 28), (b5[0] + b5[2] + 2, b5[1] + 28)], head=False)
fig.arrow([(R, o4[1] + 28), (b5[0] - 2, o4[1] + 28)])
fig.arrow([(b5[0] + b5[2] / 2, b5[1] + 56), (b5[0] + b5[2] / 2, 548), (40, 548), (40, 100),
           (CX, 100)], head=False)
fig.arrow([(40, 100), (CX - 2, 100)], head=False)
fig.text(52, 576, 'loop while a member remains; an item in no zone updates nothing', 15,
         'normal', 'start', k.SOFT)
fig.write(sys.argv[1])
