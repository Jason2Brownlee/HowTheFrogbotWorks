# Shared drawing and tracing helpers for the book's figure generators.
# Vocabulary and colors follow workflow/style.md (Visual roles) and the legend
# figure. Each generator checks every box and edge it draws against the stored
# source (workflow/code/0.12c/src) or the function inventory before writing.
import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'workflow' / 'code' / '0.12c' / 'src'
INVENTORY = ROOT / 'workflow' / 'research' / 'code_inventory.json'

INK = '#182532'; FIELD = '#087F83'; FIELD_T = '#E0F0F0'; ID = '#52677A'
DATA = '#B75A1B'; DATA_T = '#F8EAE0'; GRAY = '#9CA8B3'; GUIDE = '#E4E9ED'
SOFT = '#3B4C5C'
FONT = 'Arial, Helvetica, sans-serif'

# Lineage words of lineage.md §10 mapped to the code-figure box kinds.
LINEAGE_KIND = {'new': 'field', 'replaced': 'field', 'modified': 'idmod',
                'unchanged': 'id'}

_inventory = None
_lines = {}


def fail(message):
    sys.exit('figure trace failed: ' + message)


def functions():
    global _inventory
    if _inventory is None:
        data = json.loads(INVENTORY.read_text(encoding='utf-8'))['functions']
        _inventory = {}
        for item in data:
            if item['build'] in ('both', 'QUAKEWORLD'):
                _inventory[item['function']] = item
    return _inventory


def lineage(name):
    """Box kind for a function from its QuakeWorld lineage label."""
    item = functions().get(name) or fail(f'{name} not in the inventory')
    word = item['lineage_QUAKEWORLD'].split(' ')[0]
    return LINEAGE_KIND.get(word) or fail(f'{name}: lineage {word!r}')


def calls(caller, callee):
    """Fail unless the inventory records caller -> callee."""
    item = functions().get(caller) or fail(f'{caller} not in the inventory')
    if callee not in item['calls']:
        fail(f'{caller} does not call {callee}')


def source(file, line, text):
    """Fail unless the stored source has text on the given line."""
    if file not in _lines:
        raw = (SRC / file).read_text(encoding='latin-1')
        _lines[file] = [x.rstrip('\r') for x in raw.split('\n')]
    got = _lines[file][line - 1]
    if text not in got:
        fail(f'{file}:{line} lacks {text!r}: {got.strip()!r}')


class Figure:
    def __init__(self, width, height, title, desc):
        self.w, self.h = width, height
        self.out = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" font-family="{FONT}">',
            f'<title>{escape(title)}</title>',
            f'<desc>{escape(desc)}</desc>',
            '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" '
            'markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" '
            f'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>',
            f'<rect x="0" y="0" width="{width}" height="{height}" fill="#FFFFFF"/>']

    def add(self, element):
        self.out.append(element)

    def text(self, x, y, s, size=16, weight='normal', anchor='middle', fill=INK):
        self.add(f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" '
                 f'fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')

    def lines(self, x, y, rows, size=16, anchor='middle', weight='normal',
              fill=INK, step=None):
        """Draw rows of text with the first baseline at y."""
        step = step or size + 5
        for i, row in enumerate(rows):
            w = weight if i == 0 else 'normal'
            s = size if i == 0 else min(size, 15)
            self.text(x, y + i * step, row, s, w, anchor, fill)

    def box(self, x, y, w, h, kind, rows, bold_first=True):
        if kind == 'field':
            self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="10" '
                     f'fill="{FIELD_T}" stroke="{FIELD}" stroke-width="2.5"/>')
        elif kind == 'id':
            self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="10" '
                     f'fill="#FFFFFF" stroke="{ID}" stroke-width="2.5"/>')
        elif kind == 'idmod':
            self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="10" '
                     f'fill="#FFFFFF" stroke="{ID}" stroke-width="2.5" '
                     'stroke-dasharray="7 5"/>')
        elif kind == 'engine':
            self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
                     f'fill="{GUIDE}" stroke="{INK}" stroke-width="1"/>')
            self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="6" fill="{INK}"/>')
        elif kind == 'state':
            self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="10" '
                     f'fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
        else:
            fail(f'unknown box kind {kind}')
        n = len(rows)
        top = y + h / 2 - (n - 1) * 10.5 + 5.5 + (3 if kind == 'engine' else 0)
        weight = 'bold' if bold_first else 'normal'
        self.lines(x + w / 2, top, rows, 16, 'middle', weight)

    def diamond(self, cx, cy, w, h, rows):
        self.add(f'<polygon points="{cx:g},{cy - h / 2:g} {cx + w / 2:g},{cy:g} '
                 f'{cx:g},{cy + h / 2:g} {cx - w / 2:g},{cy:g}" fill="#FFFFFF" '
                 f'stroke="{INK}" stroke-width="2"/>')
        n = len(rows)
        top = cy - (n - 1) * 10 + 5.5
        self.lines(cx, top, rows, 16, 'middle', 'normal', step=20)

    def arrow(self, points, head=True):
        d = ' '.join(f'{x:g},{y:g}' for x, y in points)
        end = ' marker-end="url(#ah)"' if head else ''
        self.add(f'<polyline points="{d}" fill="none" stroke="{INK}" '
                 f'stroke-width="2"{end}/>')

    def ground(self, x, y, w, h):
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
                 f'fill="{GUIDE}"/>')

    def write(self, path):
        Path(path).write_text('\n'.join(self.out + ['</svg>']) + '\n',
                              encoding='utf-8')
