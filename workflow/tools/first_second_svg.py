# Generates static/figures/f05_first_thinks.svg (Chapter 1, the running example's
# bot in its first 0.7 seconds). Usage:
#   python3 workflow/tools/first_second_svg.py static/figures/f05_first_thinks.svg
# The times are computed from FrameAI's schedules (checked below) for a bot at
# skill 100 on a fresh pool entity, so .frogbot_nextthink and .fire_nextthink
# start at 0. Time 0 is the bot's first frame. Each event runs on the first
# frame at or after the time drawn; frame length is not drawn.
import sys
import figkit as k

B = 'botai.qc'
k.source(B, 1808, 'self.frogbot_nextthink = self.frogbot_nextthink + 0.19 + (0.02 * random());')
k.source(B, 1810, 'self.frogbot_nextthink = time + 0.2;')
k.source(B, 2242, 'self.fire_nextthink = self.fire_nextthink + self.firing_reflex;')
k.source(B, 2244, 'self.fire_nextthink = time + self.firing_reflex;')
k.source('botimp.qc', 67, 'self.firing_reflex = 1 / (2 + (skill_ * 0.08));')
k.source(B, 2200, 'self.state = self.state | AWARE_SURROUNDINGS;')

SPAN = 0.7
FIRING_REFLEX = 1 / (2 + 100 * 0.08)          # skill 100: 0.1 s


def thinks(n):
    """Earliest and latest scheduled time of each of the first n thinks."""
    out = [(0.0, 0.0)]
    # First think at the first frame: 0 + 0.19..0.21 is in the past, so time + 0.2.
    lo = hi = 0.2
    out.append((lo, hi))
    for _ in range(n - 2):
        lo, hi = lo + 0.19, hi + 0.21
        out.append((round(lo, 2), round(hi, 2)))
    return out


def fires():
    t, out = 0.0, [0.0]
    t = 0.0 + FIRING_REFLEX                    # 0 + reflex <= time, so time + reflex
    while t <= SPAN + 1e-9:
        out.append(round(t, 2))
        t += FIRING_REFLEX
    return out


T = thinks(4)
F = fires()
assert T == [(0.0, 0.0), (0.2, 0.2), (0.39, 0.41), (0.58, 0.62)], T

fig = k.Figure(720, 330, "The running example's bot in its first 0.7 seconds",
               "Time line from the bot's first frame, 0 to 0.7 seconds, at skill 100. "
               "Every frame runs FrameAI's first and third passes, the engine's physics and "
               "the post-think. The bot thinks at 0, where its first think only sets "
               "AWARE_SURROUNDINGS, and at 0.2, its first aware think. Later thinks fall "
               "between 0.39 and 0.41 and between 0.58 and 0.62 seconds. The fire think "
               "runs every 0.1 seconds from 0. Each event runs on the first frame at or "
               "after the time drawn. Fixed times are solid marks; a think that falls "
               "somewhere in an interval is a tinted block spanning it.")

X0, X1 = 196, 680
def X(t):
    return X0 + (X1 - X0) * t / SPAN

AXIS = 292
# guides and axis
for i in range(8):
    t = i / 10
    fig.add(f'<line x1="{X(t):g}" y1="40" x2="{X(t):g}" y2="{AXIS}" stroke="{k.GUIDE}" '
            'stroke-width="1"/>')
    fig.add(f'<line x1="{X(t):g}" y1="{AXIS}" x2="{X(t):g}" y2="{AXIS + 6}" '
            f'stroke="{k.INK}" stroke-width="1"/>')
    fig.text(X(t), AXIS + 22, f'{t:g}', 15)
fig.add(f'<line x1="{X0:g}" y1="{AXIS}" x2="{X1:g}" y2="{AXIS}" stroke="{k.INK}" '
        'stroke-width="1"/>')
fig.text(28, AXIS + 22, 'seconds', 15, 'normal', 'start', k.SOFT)

# Row labels
rows = {'frame': 64, 'think': 150, 'fire': 236}
fig.lines(28, rows['frame'] - 4, ['Every frame', 'passes 1 and 3,', 'physics, post-think'],
          16, 'start', 'bold', step=19)
fig.lines(28, rows['think'] - 4, ['Think', 'pass 2, when due'], 16, 'start', 'bold', step=19)
fig.lines(28, rows['fire'] - 4, ['Fire think', 'every .firing_reflex,', '0.1 s at skill 100'],
          16, 'start', 'bold', step=19)

# Every frame: a continuous band
fig.add(f'<rect x="{X0:g}" y="{rows["frame"] - 14}" width="{X1 - X0:g}" height="28" rx="10" '
        f'fill="{k.FIELD_T}" stroke="{k.FIELD}" stroke-width="2.5"/>')


def mark(t, y):
    fig.add(f'<rect x="{X(t) - 5:g}" y="{y - 14:g}" width="10" height="28" rx="3" '
            f'fill="{k.FIELD}" stroke="{k.FIELD}" stroke-width="1"/>')


def span(lo, hi, y):
    fig.add(f'<rect x="{X(lo) - 2:g}" y="{y - 14:g}" width="{X(hi) - X(lo) + 4:g}" '
            f'height="28" rx="3" fill="{k.FIELD_T}" stroke="{k.FIELD}" stroke-width="2"/>')


labels = [['1st: sets', 'the flag'], ['2nd: first', 'aware think'], ['3rd, in', '0.39–0.41'],
          ['4th, in', '0.58–0.62']]
for (lo, hi), lab in zip(T, labels):
    if lo == hi:
        mark(lo, rows['think'])
    else:
        span(lo, hi, rows['think'])
    x = X(lo) + 10 if lo == 0 else X((lo + hi) / 2)
    fig.lines(x, rows['think'] + 34, lab, 15, 'start' if lo == 0 else 'middle', 'normal',
              step=18)
for t in F:
    mark(t, rows['fire'])

fig.write(sys.argv[1])
