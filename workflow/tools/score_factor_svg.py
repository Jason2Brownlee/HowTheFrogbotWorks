# Generates static/figures/f27_score_factor.svg (Chapter 4, the factor that turns
# a desire into a score, at three skills).
# Usage: python3 workflow/tools/score_factor_svg.py static/figures/f27_score_factor.svg
# An exact plot of (L - t) / (t + 5) for 0 <= t < L, with L = 5 + 0.25 x skill
# from SetAttribs. The formula and the skill rule are checked against the stored
# source, and the marked points against the values the chapter's prose gives.
import sys
import figkit as k

k.source('botai.qc', 224, 'if (goal_time < lookahead_time_)')
k.source('botai.qc', 226, 'goal_score = goal_desire * (lookahead_time_ - goal_time) / (goal_time + 5);')
k.source('botimp.qc', 64, 'self.lookahead_time = 5 + (skill_ * 0.25);')


def factor(L, t):
    return (L - t) / (t + 5)


def lookahead(skill):
    return 5 + skill * 0.25


# values stated in §4.1 for L = 30
for t, want in [(0, 6), (5, 2.5), (10, 4 / 3), (20, 0.4)]:
    if abs(factor(30, t) - want) > 1e-9:
        k.fail(f'factor at t={t} is {factor(30, t)}, not {want}')

fig = k.Figure(720, 452, 'The score factor (L - t) / (t + 5) at three skills',
               'Plot. The horizontal axis is the travel time t to a candidate, wait included, '
               'from 0 to 30 seconds; the vertical axis is the factor (L - t) / (t + 5) that '
               'multiplies the desire, from 0 to 6. Three curves: skill 100, lookahead L = 30 '
               's, starts at 6 and falls to 2.5 at 5 seconds, 1.33 at 10, 0.4 at 20 and 0 at '
               '30; skill 50, L = 17.5 s, starts at 3.5 and reaches 0 at 17.5 seconds; skill '
               '0, L = 5 s, starts at 1 and reaches 0 at 5 seconds. A candidate at or beyond L '
               'is not scored. Exact values of the formula.')

X0, X1, Y0, Y1 = 92, 676, 372, 36      # plot box: t 0..30, factor 0..6
TMAX, FMAX = 30, 6


def px(t):
    return X0 + (X1 - X0) * t / TMAX


def py(f):
    return Y0 - (Y0 - Y1) * f / FMAX


for t in range(0, 31, 5):
    fig.add(f'<line x1="{px(t):g}" y1="{Y1}" x2="{px(t):g}" y2="{Y0}" stroke="{k.GUIDE}" '
            'stroke-width="1"/>')
    fig.text(px(t), Y0 + 22, str(t), 15)
for f in range(0, 7):
    fig.add(f'<line x1="{X0}" y1="{py(f):g}" x2="{X1}" y2="{py(f):g}" stroke="{k.GUIDE}" '
            'stroke-width="1"/>')
    fig.text(X0 - 10, py(f) + 5, str(f), 15, anchor='end')
fig.add(f'<polyline points="{X0},{Y1} {X0},{Y0} {X1},{Y0}" fill="none" stroke="{k.INK}" '
        'stroke-width="1"/>')
fig.text((X0 + X1) / 2, Y0 + 50, 'travel time t to the candidate, wait included (s)', 16)
fig.add(f'<text x="30" y="{(Y0 + Y1) / 2:g}" font-size="16" fill="{k.INK}" text-anchor="middle" '
        f'transform="rotate(-90 30 {(Y0 + Y1) / 2:g})">factor (L − t) / (t + 5)</text>')

styles = {100: '', 50: ' stroke-dasharray="9 6"', 0: ' stroke-dasharray="2 5" stroke-linecap="round"'}
width = {100: 2.5, 50: 2.5, 0: 3}
for skill in (100, 50, 0):
    L = lookahead(skill)
    n = 240
    pts = [(px(L * i / n), py(factor(L, L * i / n))) for i in range(n + 1)]
    d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    fig.add(f'<polyline points="{d}" fill="none" stroke="{k.INK}" '
            f'stroke-width="{width[skill]}"{styles[skill]}/>')
# key in the empty upper right of the plot: a sample of each line and its label
for i, skill in enumerate((100, 50, 0)):
    y = py(5.4) + i * 28
    fig.add(f'<line x1="{px(16):g}" y1="{y:g}" x2="{px(19):g}" y2="{y:g}" stroke="{k.INK}" '
            f'stroke-width="{width[skill]}"{styles[skill]}/>')
    fig.text(px(19.8), y + 5, f'skill {skill}, L = {lookahead(skill):g} s', 15, 'normal', 'start')
# exact points of the prose on the skill 100 curve
for t, s in [(0, '6'), (5, '2.5'), (10, '1.33'), (20, '0.4')]:
    x, y = px(t), py(factor(30, t))
    fig.add(f'<circle cx="{x:g}" cy="{y:g}" r="4.5" fill="{k.INK}"/>')
    if t:
        fig.text(x + 8, y - 9, s, 15, 'normal', 'start')
    else:
        fig.text(x + 10, y + 5, s, 15, 'normal', 'start')
fig.write(sys.argv[1])
