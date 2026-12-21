# Generates static/figures/f28_eval_goal_tests.svg (Chapter 4, the tests that rule
# a candidate out before EvalGoal scores it).
# Usage: python3 workflow/tools/eval_goal_tests_svg.py static/figures/f28_eval_goal_tests.svg
# A flow of EvalGoal from the desire call to the scoring lines (botai.qc
# 174-215), the excerpt of §4.6. Every test and assignment is checked against
# the stored source first; the four tests of the teammate block and the five of
# the door block are drawn as one test each, as the caption says.
import sys
import figkit as k

B = 'botai.qc'
k.source(B, 174, 'goal_entity.desire();')
k.source(B, 175, 'goal_entity.saved_goal_desire = goal_desire;')
k.source(B, 176, 'if (goal_desire > 0)')
k.source(B, 178, 'if (time < goal_entity.touchPlayerTime)')
k.source(B, 179, 'if (goal_entity.nextthink > 0)')
k.source(B, 180, 'if (goal_entity.touchPlayer.realteam == realteam_)')
k.source(B, 181, 'if (goal_entity.touchPlayer != self)')
k.source(B, 183, 'goal_entity.saved_goal_desire = 0;')
k.source(B, 191, 'goal_time = traveltime;')
k.source(B, 193, 'if (enemy_repel)')
k.source(B, 195, 'from_marker = enemy_touch_marker;')
k.source(B, 198, 'if (traveltime <= (goal_time - 1.25))')
k.source(B, 200, 'goal_desire = goal_desire + enemy_repel;')
k.source(B, 202, 'if (goal_desire <= 0)')
k.source(B, 207, 'if (goal_entity.Z_ == 1)')
k.source(B, 208, 'if (touch_marker_.Z1_task & DM6_DOOR)')
k.source(B, 209, 'if (dm6_door.takedamage)')
k.source(B, 210, 'if (enemy_ == look_object_)')
k.source(B, 211, 'if (enemy_.firepower >= 50)')
k.source(B, 213, 'goal_entity.saved_goal_desire = 0;')
k.source(B, 217, 'goal_entity.saved_respawn_time')
# the repulsion is set only from a desire of zero or less (UpdateGoal 347-350)
k.source(B, 349, 'if (enemy_.enemy == self)')
k.source(B, 350, 'enemy_repel = enemy_desire;')
if k.lineage('EvalGoal') != 'field':
    k.fail('EvalGoal is drawn as Field\'s code')

fig = k.Figure(720, 884, 'EvalGoal: the tests that rule a candidate out',
               'Flow chart. EvalGoal calls the candidate\'s desire function and saves the '
               'result. A desire of 0 or less is not scored. A respawning item that a teammate '
               'touched in the last 2.5 seconds is not scored. Otherwise the route time t from '
               'the bot\'s waypoint is looked up. If a stronger enemy is hunting the bot and '
               'reaches the item at least 1.25 seconds sooner, its negative desire is added, '
               'and the item is not scored unless the desire stays above 0. An item in dm6\'s '
               'zone 1 is not scored while the door on the route is shut and the bot is '
               'looking at an enemy with a rating of 50 or more. Every other candidate goes on '
               'to the wait and the score. EvalGoal is Field\'s code.')

CX = 236
MW = 340
ML = CX - MW / 2
RL, RW = 492, 200
BUS = 464


def label(x, y, s):
    fig.text(x, y, s, 15, 'bold', 'start')


def exit_right(y, half, word='no'):
    fig.arrow([(CX + half, y), (BUS, y)], head=False)
    label(CX + half + 6, y - 8, word)


d1 = 58; fig.diamond(CX, d1, 260, 80, ['its .desire()', 'above 0?'])
d2 = 184; fig.diamond(CX, d2, 330, 92, ['a teammate touched it', 'while it respawns?'])
b1 = (ML, 268, MW, 56)
fig.box(*b1, 'field', ['t = route time from the bot\'s waypoint'], bold_first=False)
d3 = 404; fig.diamond(CX, d3, 360, 112, ['stronger enemy', 'hunting the bot gets there',
                                         '≥ 1.25 s sooner?'])
r = (ML + 30, 496, MW - 60, 56)
fig.box(*r, 'field', ['desire + its negative desire'], bold_first=False)
d4 = 618; fig.diamond(CX, d4, 230, 72, ['still above 0?'])
d5 = 764; fig.diamond(CX, d5, 360, 112, ['dm6 door', 'shut on the route, bot looking', 'at an armed enemy?'])
out = (RL, d3 - 34, RW, 68)
fig.box(*out, 'data', ['not scored:', 'saved desire 0 or less'], bold_first=False)

exit_right(d1, 130)
exit_right(d2, 165, 'yes')
exit_right(d4, 115)
exit_right(d5, 180, 'yes')
fig.arrow([(BUS, d1), (BUS, d5)], head=False)
fig.arrow([(BUS, out[1] + out[3] / 2), (RL - 2, out[1] + out[3] / 2)])

fig.arrow([(CX, d1 + 40), (CX, d2 - 46 - 2)]); label(CX + 8, d1 + 58, 'yes')
fig.arrow([(CX, d2 + 46), (CX, b1[1] - 2)]); label(CX + 8, d2 + 64, 'no')
fig.arrow([(CX, b1[1] + b1[3]), (CX, d3 - 56 - 2)])
fig.arrow([(CX, d3 + 56), (CX, r[1] - 2)]); label(CX + 8, d3 + 74, 'yes')
fig.arrow([(CX, r[1] + r[3]), (CX, d4 - 36 - 2)])
fig.arrow([(CX, d4 + 36), (CX, d5 - 56 - 2)]); label(CX + 8, d4 + 54, 'yes')
# no repulsion: bypass on the left, joining above the door test
LX = 30
jy = (d4 + 36 + d5 - 56) / 2 + 6
fig.arrow([(CX - 180, d3), (LX, d3), (LX, jy), (CX - 2, jy)], head=False)
label(LX + 6, d3 - 8, 'no')
fig.arrow([(CX, d5 + 56), (CX, 850)]); label(CX + 8, d5 + 74, 'no')
fig.text(CX + 14, 868, 'on to the wait and the score', 15, 'normal', 'start', k.SOFT)
fig.write(sys.argv[1])
