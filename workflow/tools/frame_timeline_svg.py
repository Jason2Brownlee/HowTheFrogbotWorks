# Generates static/figures/f01_frame_timeline.svg (Chapter 1, one server frame).
# Usage: python3 workflow/tools/frame_timeline_svg.py static/figures/f01_frame_timeline.svg
# Vocabulary and colors follow workflow/style.md (Visual roles) and the legend figure.
import sys
INK = '#182532'; FIELD = '#087F83'; FIELD_T = '#E0F0F0'; GUIDE = '#E4E9ED'
FONT = 'Arial, Helvetica, sans-serif'
W, H = 720, 340
out = []
a = out.append


def text(x, y, s, size=16, weight='normal'):
    a(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
      f'fill="{INK}" text-anchor="middle">{s}</text>')


def box(x, y, w, h, kind, line1, line2):
    if kind == 'field':
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" '
          f'fill="{FIELD_T}" stroke="{FIELD}" stroke-width="2.5"/>')
    else:  # engine boundary
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{GUIDE}" '
          f'stroke="{INK}" stroke-width="1"/>')
        a(f'<rect x="{x}" y="{y}" width="{w}" height="6" fill="{INK}"/>')
    text(x + w / 2, y + 29, line1, 16, 'bold')
    text(x + w / 2, y + 50, line2, 15)


def tag(x, y, s):
    if s:
        a(f'<text x="{x}" y="{y}" font-size="15" fill="#3B4C5C" '
          f'text-anchor="middle">{s}</text>')


def arrow(points):
    d = ' '.join(f'{x},{y}' for x, y in points)
    a(f'<polyline points="{d}" fill="none" stroke="{INK}" stroke-width="2" '
      f'marker-end="url(#ah)"/>')


a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
  f'height="{H}" font-family="{FONT}">')
a('<title>One server frame for a Frogbot, in order</title>')
a('<desc>Timeline of one server frame in the QuakeWorld build, left to right in two rows. '
  'The engine starts the frame and calls StartFrame, Field\'s code, which sets the frame\'s '
  'timers and products and calls FrameAI. FrameAI makes three passes over the Frogbot\'s client list: '
  'pass 1 steers bots and checks hazards, pass 2 runs the think of each client that is due, '
  'pass 3 runs the bots\' pre-think emulation. The engine then moves every entity except the '
  'human players, a Frogbot included. Last, '
  'the postphysics entity\'s think, FrogbotPostPhysics, runs the bots\' post-think. Engine '
  'steps are gray boxes with a heavy top rule; Field\'s code is teal rounded boxes. Under '
  'each box is the chapter that explains it: StartFrame Chapter 1, pass 1 Chapters 7 and 8, '
  'pass 2 Chapters 3 to 6, pass 3 Chapter 7, the engine\'s move and FrogbotPostPhysics '
  'Chapters 6 and 7.</desc>')
a('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" '
  'markerHeight="10" markerUnits="userSpaceOnUse" orient="auto">'
  f'<path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>')
a(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>')

BH = 64
# Row 1: four boxes, width 148, gap 24, from x = 28
y1 = 40
r1 = [('engine', 'Engine', 'starts the frame', ''),
      ('field', 'StartFrame()', 'timers, products', 'Chapter 1'),
      ('field', 'FrameAI() 1', 'bots: steer', 'Chapters 7, 8'),
      ('field', 'FrameAI() 2', 'think when due', 'Chapters 3\u20136')]
w1, g1 = 148, 24
for i, (k, l1, l2, ch) in enumerate(r1):
    x = 28 + i * (w1 + g1)
    box(x, y1, w1, BH, k, l1, l2)
    tag(x + w1 / 2 - (14 if i == 3 else 0), y1 + BH + 22, ch)
    if i:
        arrow([(x - g1, y1 + BH / 2), (x - 2, y1 + BH / 2)])

# Row 2: three boxes, width 200, gap 32
y2 = 216
r2 = [('field', 'FrameAI() 3', 'bots: pre-think', 'Chapter 7'),
      ('engine', 'Engine', 'moves non-players', 'Chapter 7'),
      ('field', 'FrogbotPostPhysics()', 'bots: post-think', 'Chapters 6, 7')]
w2, g2 = 200, 32
for i, (k, l1, l2, ch) in enumerate(r2):
    x = 28 + i * (w2 + g2)
    box(x, y2, w2, BH, k, l1, l2)
    tag(x + w2 / 2, y2 + BH + 22, ch)
    if i:
        arrow([(x - g2, y2 + BH / 2), (x - 2, y2 + BH / 2)])

# Wrap from the end of row 1 to the start of row 2
xe = 28 + 3 * (w1 + g1) + w1 - 16
xs = 28 + w2 / 2
ym = y1 + BH + 44
arrow([(xe, y1 + BH), (xe, ym), (xs, ym), (xs, y2 - 2)])

# Note: FrameAI's passes run inside the call to StartFrame
a(f'<text x="{W - 28}" y="{H - 14}" font-size="15" fill="{INK}" text-anchor="end">'
  'FrameAI() runs inside StartFrame(); its three passes are numbered</text>')
a('</svg>')

open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
