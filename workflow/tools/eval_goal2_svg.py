# Generates static/figures/f29_eval_goal2.svg (Chapter 4, EvalGoal2: a goal on
# the way, in both orders).
# Usage: python3 workflow/tools/eval_goal2_svg.py static/figures/f29_eval_goal2.svg
# A flow of EvalGoal2 (botai.qc 243-295) with the starting values UpdateGoal
# gives it (413-422). Each order's time, score and comparison is checked against
# the stored source first. f(x) stands for (L - x) / (x + 5), as in the caption.
import sys
import figkit as k

k.calls('UpdateGoal', 'EvalGoal2')
B = 'botai.qc'
k.source(B, 421, 'best_score2 = best_score;')
k.source(B, 422, 'best_goal2 = best_goal;')
k.source(B, 245, 'goal_desire = goal_entity.saved_goal_desire;')
k.source(B, 246, 'if (goal_desire > 0)')
k.source(B, 248, 'goal_time2 = goal_entity.saved_goal_time;')
k.source(B, 250, 'if (goal_time2 <= 5)')
# first the candidate, then the best goal
k.source(B, 256, 'from_marker = goal_marker2;')
k.source(B, 259, 'traveltime2 = goal_time2 + traveltime;')
k.source(B, 260, 'if (traveltime2 < best_respawn_time)')
k.source(B, 263, 'if (traveltime2 < lookahead_time_)')
k.source(B, 265, 'goal_score2 = (goal_desire * (lookahead_time_ - goal_time2) / (goal_time2 + 5))')
k.source(B, 266, '+ (best_goal_desire * (lookahead_time_ - traveltime2) / (traveltime2 + 5));')
k.source(B, 267, 'if (goal_score2 > best_score2)')
k.source(B, 270, 'best_goal2 = goal_entity;')
# first the best goal, then the candidate
k.source(B, 276, 'from_marker = best_goal_marker;')
k.source(B, 279, 'traveltime2 = best_goal_time + traveltime;')
k.source(B, 280, 'if (traveltime2 < goal_entity.saved_respawn_time)')
k.source(B, 283, 'if (traveltime2 < lookahead_time_)')
k.source(B, 285, 'goal_score2 = best_score + (goal_desire * (lookahead_time_ - traveltime2) / (traveltime2 + 5));')
k.source(B, 287, 'if (goal_score2 > best_score2)')
k.source(B, 290, 'best_goal2 = best_goal;')
if k.lineage('EvalGoal2') != 'field':
    k.fail('EvalGoal2 is drawn as Field\'s code')

fig = k.Figure(720, 800, 'EvalGoal2: a goal on the way, in both orders',
               'Flow chart. UpdateGoal starts with best_goal2 the best goal and best_score2 its '
               'score. For each candidate with a saved desire above 0 and a time t of at most 5 '
               'seconds, wait included, EvalGoal2 scores two orders. Candidate first: the time '
               'T to the best goal is t plus the route time from the candidate to the best '
               'goal, at least the best goal\'s wait, and the score is the candidate\'s desire '
               'times f(t) plus the best goal\'s desire times f(T). Best goal first: T is the '
               'best goal\'s time plus the route time from it to the candidate, at least the '
               'candidate\'s wait, and the score is the best goal\'s score plus the candidate\'s '
               'desire times f(T). In each order, if T is below L and the score beats '
               'best_score2, best_goal2 becomes the candidate in the first order and the best '
               'goal in the second. f(x) is (L - x) / (x + 5). EvalGoal2 is Field\'s code.')

CX = 236
MW = 360
ML = CX - MW / 2
RL, RW = 480, 212


def label(x, y, s):
    fig.text(x, y, s, 15, 'bold', 'start')


start = (ML, 24, MW, 56)
fig.box(*start, 'data', ['best_goal2 = best goal,', 'best_score2 = its score'], bold_first=False)
d1 = 162; fig.diamond(CX, d1, 340, 100, ['for each candidate:', 'saved desire > 0', 'and t ≤ 5 s?'])
fig.arrow([(CX, start[1] + start[3]), (CX, d1 - 50 - 2)])
fig.arrow([(CX + 170, d1), (RL - 2, d1)]); label(CX + 176, d1 - 8, 'no')
fig.text(RL + 4, d1 + 5, 'not tried', 15, 'normal', 'start', k.SOFT)

A = (ML, 246, MW, 104)
fig.box(*A, 'field', ['candidate first:', 'T = t + route time to the best goal,',
                      'at least the best goal\'s wait;',
                      'score = D × f(t) + D_best × f(T)'], bold_first=True)
fig.arrow([(CX, d1 + 50), (CX, A[1] - 2)]); label(CX + 8, d1 + 68, 'yes')
dA = 424; fig.diamond(CX, dA, 300, 88, ['T < L and score', 'above best_score2?'])
fig.arrow([(CX, A[1] + A[3]), (CX, dA - 44 - 2)])
rA = (RL, dA - 30, RW, 60)
fig.box(*rA, 'data', ['best_goal2 =', 'the candidate'], bold_first=False)
fig.arrow([(CX + 150, dA), (RL - 2, dA)]); label(CX + 156, dA - 8, 'yes')

Bx = (ML, 520, MW, 104)
fig.box(*Bx, 'field', ['best goal first:', 'T = its time + route time to the',
                       'candidate, at least the candidate\'s',
                       'wait; score = its score + D × f(T)'], bold_first=True)
jy = Bx[1] - 22
fig.arrow([(CX, dA + 44), (CX, Bx[1] - 2)]); label(CX + 8, dA + 62, 'no')
fig.arrow([(RL + RW / 2, rA[1] + rA[3]), (RL + RW / 2, jy), (CX + 2, jy)], head=False)
dB = 698; fig.diamond(CX, dB, 300, 88, ['T < L and score', 'above best_score2?'])
fig.arrow([(CX, Bx[1] + Bx[3]), (CX, dB - 44 - 2)])
rB = (RL, dB - 30, RW, 60)
fig.box(*rB, 'data', ['best_goal2 =', 'the best goal'], bold_first=False)
fig.arrow([(CX + 150, dB), (RL - 2, dB)]); label(CX + 156, dB - 8, 'yes')
fig.arrow([(CX, dB + 44), (CX, 764)]); label(CX + 8, dB + 62, 'no')
fig.text(CX + 14, 778, 'next candidate', 15, 'normal', 'start', k.SOFT)
fig.write(sys.argv[1])
