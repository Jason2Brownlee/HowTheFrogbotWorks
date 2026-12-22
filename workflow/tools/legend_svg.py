# Generates the seven figures of the diagram key (content/docs/00-diagram-key.md),
# one for each kind of figure in the book. Colors, shapes and line styles follow
# workflow/style.md (Visual roles); change that section and this file together.
# Usage: python3 workflow/tools/legend_svg.py static/figures
import sys
from pathlib import Path
import figkit as k

OUT = Path(sys.argv[1])
L, SW, TX = 28, 200, 252      # sample column and text column
INK, DATA, GUIDE, GRAY = k.INK, k.DATA, k.GUIDE, k.GRAY


def entry(f, y, name, detail):
    f.text(TX, y + 18, name, 16, 'bold', 'start')
    f.text(TX, y + 39, detail, 15, 'normal', 'start')


def line(f, x1, y1, x2, y2, width=1.5, color=INK, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    f.add(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" '
          f'stroke="{color}" stroke-width="{width:g}"{d}/>')


def key(f, x, y, rows, step=24):
    for i, row in enumerate(rows):
        f.text(x, y + i * step, row, 15, 'normal', 'start')


def code():
    rows = [('field', ['FrameAI()'], "Field's code", 'Rounded box, teal outline, tinted fill'),
            ('id', ['crandom()'], "id's code, unchanged", 'Rounded box, slate outline, white fill'),
            ('idmod', ['door_killed()'], "id's code as modified by Field",
             'Rounded box, slate dashed outline, white fill'),
            ('engine', ['traceline (builtin)'], 'Engine boundary',
             'Square box, heavy top rule: a builtin or an engine step'),
            ('data', ['.path_state'], 'Data or state',
             'Square box, orange: a field, a global or a waypoint record')]
    f = k.Figure(720, 548, 'Key to code figures', 'Samples of the five kinds of box, the decision '
                 'diamond and the two kinds of arrow used in call graphs, flows and timelines.',
                 data=True)
    y = 24
    for kind, label, name, detail in rows:
        f.box(L, y, SW, 44, kind, label, bold_first=False)
        entry(f, y, name, detail)
        y += 64
    f.diamond(L + SW / 2, y + 24, 172, 56, ['on ground?'])
    entry(f, y, 'Decision', 'Diamond; its exits are labeled yes and no')
    y += 72
    f.arrow([(L, y + 22), (L + SW, y + 22)])
    entry(f, y, 'Call or control flow', 'Solid ink arrow, from caller to callee or step to step')
    y += 64
    f.data_arrow([(L, y + 22), (L + SW, y + 22)])
    entry(f, y, 'Data read or write', 'Dashed orange arrow, toward the reader of the value')
    f.write(OUT / 'legend_diagram_vocabulary.svg')


def map_view():
    f = k.Figure(720, 232, 'Key to map views', 'A sample of five waypoints in a zone and outside '
                 'it, with a heavy chosen link, thin other links and a description bit.')
    f.ground(140, 24, 190, 104)
    f.text(320, 44, 'zone 12', 15, 'normal', 'end', k.SOFT)
    f.link([(64, 160), (180, 84)], 4); f.link([(180, 84), (300, 84)]); f.link([(64, 160), (190, 190)])
    for x, y, n, dx, dy in [(64, 160, 'm121', -6, 26), (180, 84, 'm57', 0, -14),
                            (300, 84, 'm122', 0, 26), (190, 190, 'm112', 34, 5)]:
        f.dot(x, y); f.text(x + dx, y + dy, n, 15)
    f.tag(74, 108, 'JUMP_LEDGE')
    y = 44
    for sample, words in [('dot', 'Waypoint (marker), with its m number'),
                          ('heavy', 'Link on the route the bot takes'), ('thin', 'Any other link'),
                          ('tag', 'Description bit, beside its link'),
                          ('zone', 'Zone, with its label'),
                          ('dotted', 'Dotted outline: position unknown')]:
        if sample == 'dot': f.dot(384, y - 5)
        elif sample == 'heavy': line(f, 370, y - 5, 398, y - 5, 4)
        elif sample == 'thin': line(f, 370, y - 5, 398, y - 5)
        elif sample == 'tag': f.tag(384, y, 'BIT')
        elif sample == 'zone': f.ground(370, y - 14, 28, 17)
        else: f.add(f'<rect x="370" y="{y - 14}" width="28" height="17" fill="none" '
                    f'stroke="{INK}" stroke-width="1" stroke-dasharray="2 4"/>')
        f.text(412, y, words, 15, 'normal', 'start')
        y += 30
    f.write(OUT / 'legend_map_views.svg')


def states():
    f = k.Figure(720, 190, 'Key to state diagrams', 'Two states on a gray ground that groups '
                 'them, joined by two labeled transitions.')
    f.ground(L, 24, 330, 142)
    f.text(L + 10, 46, 'a group of states', 15, 'normal', 'start', k.SOFT)
    f.box(44, 84, 96, 48, 'state', ['alive'], bold_first=False)
    f.box(246, 84, 96, 48, 'state', ['dead'], bold_first=False)
    f.arrow([(140, 98), (244, 98)]); f.arrow([(246, 120), (142, 120)])
    f.text(192, 90, 'killed', 15); f.text(192, 142, 'respawn()', 15)
    key(f, 384, 56, ['State: white rounded box, ink outline.',
                     'It is a condition, not a piece of code.', '',
                     'Transition: ink arrow, labeled with the',
                     'event or function that causes it.'])
    f.write(OUT / 'legend_state_diagrams.svg')


def perception():
    f = k.Figure(720, 252, 'Key to perception views', 'The bot seen from above, with its field of '
                 'view, hearing range, a wall and lines of sight to two places.')
    x, y = 110, 126
    f.add(f'<polygon points="{x},{y} 170,22 250,22 250,230 170,230" fill="{GUIDE}"/>')
    line(f, x, y, 170, 22, 1); line(f, x, y, 170, 230, 1)
    f.add(f'<circle cx="{x}" cy="{y}" r="84" fill="none" stroke="{INK}" stroke-width="1" '
          'stroke-dasharray="5 4"/>')
    line(f, 178, 62, 178, 122, 6)
    line(f, x + 9, y + 3, 206, 160); line(f, x + 9, y - 4, 222, 77, 2, GRAY, '6 4')
    f.add('<path d="M172,90 L184,102 M172,102 L184,90" stroke="#5F6B76" stroke-width="2"/>')
    for cx, cy, s in [(214, 163, 'A'), (231, 74, 'C')]:
        f.add(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
        f.text(cx, cy + 5, s, 13, 'bold')
    f.add(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/>')
    f.arrow([(x + 9, y), (x + 46, y)])
    key(f, 290, 44, ['Solid ink dot and arrow: the bot, and where it looks',
                     'White circle with a letter: a place another player stands',
                     'Gray wedge: the field of view', 'Thin dashed circle: the hearing range',
                     'Heavy ink bar: a wall', 'Thin ink line: a clear line of sight',
                     'Gray dashed line with a cross: a blocked one'], 27)
    f.write(OUT / 'legend_perception_views.svg')


def direction():
    f = k.Figure(720, 200, 'Key to direction diagrams', 'Two ink arrows from one origin and a '
                 'dashed orange arrow for a given direction, with a named label.', data=True)
    x, y = 110, 150
    f.arrow([(x, y), (x, 40)]); f.arrow([(x, y), (230, y)])
    f.data_arrow([(x, y), (178, 62)])
    f.text(x, 30, 'forward', 15); f.text(240, y + 5, 'right', 15, 'normal', 'start')
    f.text(188, 60, 'wanted', 15, 'normal', 'start')
    key(f, 320, 60, ['Ink arrow: a direction or velocity, from a common origin',
                     'Dashed orange arrow: the direction the code is given',
                     'Thin gray dashed line: a construction line', '',
                     'Angles are true. Lengths mean nothing unless labeled.'], 25)
    f.write(OUT / 'legend_direction_diagrams.svg')


def plot():
    f = k.Figure(720, 216, 'Key to plots', 'Small axes with a gray grid, a solid and a dashed ink '
                 'curve and one marked value.')
    x0, y0, x1, y1 = 58, 176, 228, 26
    for i in range(5):
        x = x0 + (x1 - x0) * i / 4; y = y0 - (y0 - y1) * i / 4
        line(f, x, y1, x, y0, 1, GUIDE); line(f, x0, y, x1, y, 1, GUIDE)
    line(f, x0, y0, x1, y0, 1); line(f, x0, y0, x0, y1, 1)
    f.add(f'<path d="M{x0},{y1} C{x0+30},{y0-50} {x0+80},{y0-24} {x1},{y0-8}" fill="none" '
          f'stroke="{INK}" stroke-width="2.5"/>')
    f.add(f'<path d="M{x0},{y1+56} C{x0+30},{y0-26} {x0+60},{y0-10} {x1-40},{y0}" fill="none" '
          f'stroke="{INK}" stroke-width="2.5" stroke-dasharray="9 6"/>')
    f.add(f'<circle cx="{x0}" cy="{y1}" r="4.5" fill="{INK}"/>')
    f.text(x0 + 12, y1 + 6, '6', 15, 'normal', 'start'); f.text((x0 + x1) / 2, 200, 'seconds', 15)
    key(f, 290, 50, ['Axes: named, with units and numbered ticks',
                     'Curves: ink, told apart by dash pattern and labeled',
                     'Dot: an exact value, usually with its number', '',
                     'The caption says whether the curve is an exact',
                     'formula or a measurement.'], 25)
    f.write(OUT / 'legend_plots.svg')


def side():
    f = k.Figure(720, 214, 'Key to side views', 'A player box on a floor that ends at an edge, a '
                 'dashed test box beyond the edge, an arrow for its drop and a gray level line.',
                 data=True)
    f.add(f'<path d="M{L},126 H130 V192 H{L} z" fill="{GUIDE}"/>')
    f.add(f'<path d="M{L},126 H130 V192" fill="none" stroke="{INK}" stroke-width="2"/>')
    f.add(f'<rect x="74" y="42" width="48" height="84" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    f.add(f'<rect x="138" y="24" width="48" height="84" fill="none" stroke="{DATA}" stroke-width="2" '
          'stroke-dasharray="8 5"/>')
    f.add(f'<circle cx="98" cy="90" r="4.5" fill="{INK}"/><circle cx="162" cy="72" r="4.5" fill="{DATA}"/>')
    f.arrow([(162, 110), (162, 190)]); line(f, 130, 170, 232, 170, 1.5, GRAY, '6 4')
    key(f, 280, 40, ['Ink box: the bot, a player\'s box; the dot is its origin',
                     'Dashed orange box: a place the code tests, with its origin',
                     'Gray ground with an ink edge: solid floor',
                     'Ink arrow: the drop, or a measured distance',
                     'Gray dashed line: a level or a construction line', '',
                     'Heights and distances share one scale.'], 25)
    f.write(OUT / 'legend_side_views.svg')


for draw in (code, map_view, states, perception, direction, side, plot):
    draw()
