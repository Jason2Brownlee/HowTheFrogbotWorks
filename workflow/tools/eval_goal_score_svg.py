# Generates static/figures/f26_eval_goal_score.svg (Chapter 4, how EvalGoal turns
# a desire into a score).
# Usage: python3 workflow/tools/eval_goal_score_svg.py static/figures/f26_eval_goal_score.svg
# A flow of the scoring lines of EvalGoal (botai.qc 187-191 and 217-233), the
# excerpt of §4.5. The tests between them (176-215) are Figure 4.8. Every test
# and assignment is checked against the stored source first.
import sys
import figkit as k

B = 'botai.qc'
k.source(B, 187, 'from_marker = touch_marker_;')
k.source(B, 188, 'to_marker = goal_entity.touch_marker;')
k.source(B, 191, 'goal_time = traveltime;')
k.source(B, 217, 'goal_entity.saved_respawn_time = goal_entity.goal_respawn_time + '
         '(goal_time * prediction_error_ * random()) - time;')
k.source(B, 219, 'if (goal_time < goal_entity.saved_respawn_time)')
k.source(B, 220, 'goal_time = goal_entity.saved_respawn_time;')
k.source(B, 222, 'goal_entity.saved_goal_time = goal_time;')
k.source(B, 224, 'if (goal_time < lookahead_time_)')
k.source(B, 226, 'goal_score = goal_desire * (lookahead_time_ - goal_time) / (goal_time + 5);')
k.source(B, 228, 'if (goal_score > best_score)')
k.source(B, 230, 'best_score = goal_score;')
k.source(B, 231, 'best_goal = goal_entity;')
if k.lineage('EvalGoal') != 'field':
    k.fail('EvalGoal is drawn as Field\'s code')

fig = k.Figure(720, 664, 'EvalGoal: from desire to score',
               'Flow chart. The route time t is looked up from the bot\'s waypoint to the '
               'candidate\'s. The wait is the candidate\'s .goal_respawn_time minus now, plus t '
               'times the bot\'s prediction error times a random number below 1. If t is below '
               'the wait, t becomes the wait. If t is not below the lookahead time L, the '
               'candidate is not scored. Otherwise its score is the desire times (L - t) / '
               '(t + 5), and a score above the best so far makes it the best goal. EvalGoal is '
               'Field\'s code.', data=True)

CX = 236
MW = 380
ML = CX - MW / 2
RL, RW = 476, 216


def label(x, y, s):
    fig.text(x, y, s, 15, 'bold', 'start')


b1 = (ML, 26, MW, 60)
fig.box(*b1, 'field', ['t = route time', 'from the bot\'s waypoint to the candidate\'s'],
        bold_first=False)
b2 = (ML, 116, MW, 82)
fig.box(*b2, 'field', ['wait = .goal_respawn_time − now', '+ t × prediction error × random()',
                       '(below t for an item that is there)'], bold_first=False)
d1 = 270; fig.diamond(CX, d1, 250, 76, ['t below', 'the wait?'])
s1 = (RL, d1 - 26, RW, 52)
fig.box(*s1, 'field', ['t = the wait'], bold_first=False)
d2 = 392; fig.diamond(CX, d2, 230, 72, ['t < L?'])
b3 = (ML, 466, MW, 60)
fig.box(*b3, 'field', ['score = desire × (L − t) / (t + 5)'], bold_first=False)
d3 = 596; fig.diamond(CX, d3, 280, 76, ['score above', 'the best so far?'])
best = (RL, d3 - 30, RW, 60)
fig.box(*best, 'data', ['best_goal = it,', 'best_score = score'], bold_first=False)

fig.arrow([(CX, b1[1] + b1[3]), (CX, b2[1] - 2)])
fig.arrow([(CX, b2[1] + b2[3]), (CX, d1 - 38 - 2)])
fig.arrow([(CX + 125, d1), (RL - 2, d1)]); label(CX + 131, d1 - 8, 'yes')
jy = d2 - 56
fig.arrow([(RL + RW / 2, s1[1] + s1[3]), (RL + RW / 2, jy), (CX + 2, jy)], head=False)
fig.arrow([(CX, d1 + 38), (CX, d2 - 36 - 2)]); label(CX + 8, d1 + 56, 'no')
fig.arrow([(CX + 115, d2), (RL - 2, d2)]); label(CX + 121, d2 - 8, 'no')
fig.text(RL, d2 + 5, 'not scored', 15, 'normal', 'start', k.SOFT)
fig.arrow([(CX, d2 + 36), (CX, b3[1] - 2)]); label(CX + 8, d2 + 54, 'yes')
fig.arrow([(CX, b3[1] + b3[3]), (CX, d3 - 38 - 2)])
fig.arrow([(CX + 140, d3), (RL - 2, d3)]); label(CX + 146, d3 - 8, 'yes')
fig.write(sys.argv[1])
