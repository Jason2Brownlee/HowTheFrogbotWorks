# Generates static/figures/f20_perception.svg (Chapter 3, what a bot perceives).
# Usage: python3 workflow/tools/perception_svg.py static/figures/f20_perception.svg
# A perception view (style guide, Visual roles): a top-down schematic with the
# bot, four other players A-D, one wall, the 120-degree field of view and the
# 1000-unit hearing radius, drawn to one scale. The players' places are
# invented for the illustration; the cone, the radius and every statement
# beside a player are checked against the stored source before writing.
import math
import sys
import figkit as k

U, B = 'botutil.qc', 'botai.qc'
k.source(U, 155, '> 0.5)')                    # cosine 0.5: 60 degrees each side
k.source(U, 160, 'if (time < self.visible_object_time)')
k.source(U, 118, "traceline(self.origin + '0 0 22', visible_object.origin + '0 0 22', TRUE, self);")
k.source(B, 76, '< 1000)')                    # hearing radius
k.source(B, 79, 'if (Visible_360())')         # a sound needs a clear line too
k.source(B, 117, 'to_marker = test_enemy.touch_marker;')   # BestEnemy needs no sight
HALF = math.degrees(math.acos(0.5))
if abs(HALF - 60) > 1e-9:
    k.fail('field of view is not 120 degrees')

W, H = 720, 560
S = 0.2                      # pixels per unit
BX, BY = 268, 288            # the bot
R = 1000 * S                 # hearing radius in pixels

fig = k.Figure(W, H, 'What a bot can see and hear, seen from above',
               'Perception view, schematic placement drawn to one scale. The bot faces right. '
               'Its field of view for Visible_infront is a 120-degree cone, 60 degrees either '
               'side of the view direction, with no limit on range. A dashed circle of radius '
               '1000 units is the hearing range. Player A is in the cone with a clear line: '
               'both tests see it. Player B is behind the bot with a clear line, within 1000 '
               'units: Visible_360 sees it, Visible_infront only while the 3-second memory '
               'runs, and a sound by B, if B is the bot\'s enemy, turns the bot toward it. '
               'Player C is in the cone behind a wall: no test sees it and its sounds are not '
               'heard, but BestEnemy still knows its last waypoint. Player D has a clear line '
               'but is beyond 1000 units and outside the cone: like B, Visible_360 sees it and '
               'Visible_infront only while the memory runs, but its sounds are too far away.')

# field of view: a ground wedge clipped to the frame
far = 900
pts = [(BX, BY)]
for a in (-HALF, HALF):
    r = math.radians(a)
    pts.append((BX + far * math.cos(r), BY + far * math.sin(r)))
fig.add('<clipPath id="frame"><rect x="20" y="20" width="680" height="430"/></clipPath>')
fig.add(f'<polygon clip-path="url(#frame)" points="{pts[0][0]},{pts[0][1]} {pts[1][0]:.1f},'
        f'{pts[1][1]:.1f} {pts[2][0]:.1f},{pts[2][1]:.1f}" fill="{k.GUIDE}"/>')
for p in pts[1:]:
    fig.add(f'<line clip-path="url(#frame)" x1="{BX}" y1="{BY}" x2="{p[0]:.1f}" y2="{p[1]:.1f}" '
            f'stroke="{k.INK}" stroke-width="1"/>')
fig.text(612, 64, '120° field of view', 15, 'bold', 'middle')
fig.text(612, 83, 'Visible_infront()', 15, 'normal', 'middle')
# hearing radius
fig.add(f'<circle cx="{BX}" cy="{BY}" r="{R:g}" fill="none" stroke="{k.INK}" '
        'stroke-width="1" stroke-dasharray="5 4"/>')
fig.text(28, 100, '1000 units: hearing', 15, 'bold', 'start')

# a wall
WX = BX + 110
fig.add(f'<line x1="{WX}" y1="{BY - 150}" x2="{WX}" y2="{BY - 40}" stroke="{k.INK}" '
        'stroke-width="6"/>')
fig.text(WX + 10, BY - 132, 'wall', 15, 'normal', 'start', k.SOFT)


def player(name, ux, uy):
    x, y = BX + ux * S, BY + uy * S
    fig.add(f'<circle cx="{x:g}" cy="{y:g}" r="9" fill="#FFFFFF" stroke="{k.INK}" '
            'stroke-width="2"/>')
    fig.text(x, y + 5, name, 13, 'bold', 'middle')
    return x, y


def sight(p, clear=True):
    (x, y) = p
    d = math.hypot(x - BX, y - BY)
    x1, y1 = BX + (x - BX) * 12 / d, BY + (y - BY) * 12 / d
    x2, y2 = x - (x - BX) * 12 / d, y - (y - BY) * 12 / d
    if clear:
        fig.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                f'stroke="{k.INK}" stroke-width="1.5"/>')
    else:
        fig.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                f'stroke="{k.GRAY}" stroke-width="2" stroke-dasharray="6 4"/>')


A = player('A', 700, 120)
Bp = player('B', -560, 260)
C = player('C', 820, -480)
D = player('D', -450, -1250)
sight(A); sight(Bp); sight(D); sight(C, clear=False)
# cross where the line to C meets the wall
t = (WX - BX) / (C[0] - BX)
cx, cy = WX, BY + t * (C[1] - BY)
fig.add(f'<path d="M{cx - 6:.1f},{cy - 6:.1f} L{cx + 6:.1f},{cy + 6:.1f} M{cx - 6:.1f},'
        f'{cy + 6:.1f} L{cx + 6:.1f},{cy - 6:.1f}" stroke="#5F6B76" stroke-width="2"/>')
for name, (x, y) in (('A', A), ('B', Bp), ('C', C), ('D', D)):
    if name == 'D':
        if math.hypot(x - BX, y - BY) / S <= 1000:
            k.fail(f'{name} should lie beyond 1000 units')
    elif math.hypot(x - BX, y - BY) / S >= 1000:
        k.fail(f'{name} should lie within 1000 units')
for name, (x, y), inside in (('A', A, True), ('B', Bp, False), ('C', C, True), ('D', D, False)):
    ang = abs(math.degrees(math.atan2(y - BY, x - BX)))
    if (ang < HALF) != inside:
        k.fail(f'{name} is on the wrong side of the cone')

# the bot and its view direction
fig.add(f'<circle cx="{BX}" cy="{BY}" r="9" fill="{k.INK}"/>')
fig.arrow([(BX + 10, BY), (BX + 58, BY)])
fig.text(BX - 14, BY + 26, 'bot', 15, 'bold', 'middle')

note = [(A, 314 - A[0], 34, ['A: seen by both tests;', 'heard']),
        (Bp, 114 - Bp[0], 30, ['B: Visible_360() only, or', 'Visible_infront() within 3 s;', 'heard']),
        (C, 470 - C[0], -2, ['C: behind a wall: unseen,', 'unheard; BestEnemy still', 'knows its waypoint']),
        (D, 16, -4, ['D: Visible_360() only, or', 'Visible_infront() within 3 s;', 'too far to hear'])]
for (x, y), dx, dy, rows in note:
    anchor = 'start'
    for i, row in enumerate(rows):
        fig.text(x + dx, y + dy + i * 18, row, 14, 'normal', anchor)

# scale bar
fig.add(f'<line x1="28" y1="{H - 74}" x2="{28 + 500 * S:g}" y2="{H - 74}" stroke="{k.INK}" '
        'stroke-width="2"/>')
for x in (28, 28 + 500 * S):
    fig.add(f'<line x1="{x:g}" y1="{H - 80}" x2="{x:g}" y2="{H - 68}" stroke="{k.INK}" '
            'stroke-width="2"/>')
fig.text(28 + 500 * S + 10, H - 69, '500 units', 15, 'normal', 'start')
fig.lines(28, H - 38, ['Clear line: thin ink. Blocked line: gray dashed, crossed at the wall.',
                       'Every line runs eye to eye; players and items never block it.'],
          14, 'start', 'normal', k.SOFT, step=18)
fig.write(sys.argv[1])
