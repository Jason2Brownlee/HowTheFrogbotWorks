# Generates static/figures/f07_marker_routes.svg (Chapter 2, how an entity becomes a marker).
# Usage: python3 workflow/tools/marker_routes_svg.py static/figures/f07_marker_routes.svg
# The three main routes: a placed waypoint, a deathmatch spawn spot and an item.
# Boxes take their lineage from research/code_inventory.json (QuakeWorld build);
# calls are checked against the inventory and every value drawn against the source.
import sys
import figkit as k

for a, b in [('N', 'spawn_marker'), ('N', 'AddToQue'), ('info_player_deathmatch', 'AddToQue'),
             ('StartItem', 'AddToQue'), ('PlaceItem', 'AssignVirtualGoal'),
             ('PlaceItem', 'remove')]:
    k.calls(a, b)
M, C, I = 'marker.qc', 'client.qc', 'items.qc'
k.source(M, 16, 'marker_.flags = FL_MARKER;')
k.source(M, 34, "marker_.view_ofs = '81 81 25';")
k.source(M, 35, "setsize (marker_, '-80 -80 -24', '80 80 32');")
k.source(C, 710, 'AddToQue();')
k.source(C, 716, "self.view_ofs = '81 81 25';")
k.source(C, 717, 'self.flags = FL_MARKER;')
k.source(I, 114, 'self.think = PlaceItem;')
k.source(I, 70, 'if (droptofloor())')
k.source(I, 72, "self.view_ofs = '31 31 25';")
k.source(I, 74, 'self.flags = self.flags | FL_MARKER;')
k.source(I, 93, 'AssignVirtualGoal();')
k.source(I, 97, 'remove();')

fig = k.Figure(720, 404, 'Three routes by which an entity becomes a marker',
               'Call graph and flow. A placed waypoint: the map file\'s N calls spawn_marker, '
               'which sets FL_MARKER and a .view_ofs of 81 81 25, so its point is its origin, '
               'and then AddToQue. A deathmatch spawn spot: info_player_deathmatch calls '
               'AddToQue and sets the same flag and .view_ofs itself. An item: StartItem calls '
               'AddToQue and schedules PlaceItem 0.2 seconds later; if droptofloor finds the '
               'floor, PlaceItem sets FL_MARKER and a .view_ofs of 31 31 25, a point 25 units '
               'above the floor in the middle of the box, and calls AssignVirtualGoal; if not, '
               'it removes the item. StartItem is id\'s code as modified by Field; the other '
               'functions are Field\'s code.', data=True)

BH = 56


def place(x, y, w, kind, rows, h=BH):
    fig.box(x, y, w, h, kind, rows, bold_first=False)
    return dict(l=x, r=x + w, t=y, b=y + h, cy=y + h / 2, cx=x + w / 2)


nb = place(28, 28, 250, k.lineage('N'), ['N()', 'spawn_marker(), AddToQue()'])
dm = place(28, 108, 250, k.lineage('info_player_deathmatch'),
           ['info_player_deathmatch()', 'AddToQue(), then sets fields'])
si = place(28, 216, 250, k.lineage('StartItem'), ['StartItem()', 'AddToQue()'])
pi = place(28, 316, 250, k.lineage('PlaceItem'), ['PlaceItem()', '0.2 s later, as its think'])
fig.arrow([(si['cx'], si['b']), (pi['cx'], pi['t'] - 2)])
mk = place(452, 52, 240, 'data', ['FL_MARKER, .view_ofs', '(81, 81, 25): point = origin'])
it = place(452, 216, 240, 'data', ['FL_MARKER, .view_ofs', '(31, 31, 25): 25 above floor'])
fig.data_arrow([(nb['r'], nb['cy']), (420, nb['cy']), (420, mk['cy']), (mk['l'] - 2, mk['cy'])])
fig.add(f'<polyline points="{dm["r"]},{dm["cy"]} 420,{dm["cy"]} 420,{mk["cy"]}" fill="none" '
        f'stroke="{k.DATA}" stroke-width="2" stroke-dasharray="8 5"/>')
dx, dy = 384, pi['cy']
fig.diamond(dx, dy, 160, 76, ['droptofloor()', 'finds floor?'])
fig.arrow([(pi['r'], dy), (dx - 80 - 2, dy)])
fig.data_arrow([(dx, dy - 38), (dx, it['cy']), (it['l'] - 2, it['cy'])])
fig.text(dx + 8, dy - 46, 'yes', 15, 'bold', 'start')
rm = place(540, dy - 24, 152, k.lineage('remove'), ['remove()'], 48)
fig.arrow([(dx + 80, dy), (rm['l'] - 2, dy)])
fig.text(dx + 90, dy - 8, 'no', 15, 'bold', 'start')
fig.text(it['cx'], it['b'] + 22, 'then AssignVirtualGoal()', 15, 'normal', 'middle', k.SOFT)
fig.write(sys.argv[1])
