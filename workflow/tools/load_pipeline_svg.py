# Generates static/figures/f06_load_pipeline.svg (Chapter 2, the load across frames).
# Usage: python3 workflow/tools/load_pipeline_svg.py static/figures/f06_load_pipeline.svg
# A call graph in time bands. Every box takes its lineage from
# research/code_inventory.json (QuakeWorld build); every call edge is checked
# against the inventory, and every think or flag that links two bands is
# checked against the stored source.
import sys
import figkit as k

EDGES = [('InitFrogbots', 'LoadMarkers'), ('LoadMarkers', 'map_dm6'),
         ('LoadMarkers', 'map_dm4'), ('LoadMarkers', 'map_ztndm3'),
         ('LoadMarkers', 'spawn_load'), ('N', 'spawn_marker'), ('N', 'AddToQue'),
         ('LSQ', 'AddToQue_apply'), ('AddToQue', 'AddToQue_apply'),
         ('Calc_G_time_1', 'TravelTime'), ('Calc_G_time_2', 'Calc_G_time_2_apply'),
         ('frogbot_marker_touch', 'ExistsPath'), ('PlaceItem', 'AssignVirtualGoal'),
         ('SUB_regen', 'AssignVirtualGoal'), ('StartItem', 'AddToQue'),
         ('info_player_deathmatch', 'AddToQue'), ('trigger_teleport', 'AddToQue')]
for a, b in EDGES:
    k.calls(a, b)
for name in ('map_dm6', 'map_dm4', 'map_ztndm3'):
    for c in ('N', 'LSQ'):
        k.calls(name, c)
# Thinks and flags that carry the load from one band to the next.
k.source('world.qc', 38, 'dropper.nextthink = time + 0.2;')
k.source('world.qc', 39, 'dropper.think = InitFrogbots;')
k.source('lists.qc', 172, 'LoadMarkers();')
k.source('marker.qc', 337, 'if (mapname == "dm6")')
k.source('marker.qc', 339, 'else if (mapname == "dm4")')
k.source('marker.qc', 341, 'else if (mapname == "ztndm3")')
k.source('marker.qc', 351, 'load_frogbots = invalid_map = TRUE;')
k.source('marker.qc', 376, 'load_position20 = spawn_load();')
k.source('marker.qc', 378, 'load_position1.think = Calc_G_time_1;')
k.source('marker.qc', 390, 'load_position.nextthink = 0.001;')
k.source('marker.qc', 391, 'load_position.think = Calc_G_time_2;')
k.source('marker.qc', 564, 'load_position1.think = Calc_G_time_2;')
k.source('marker.qc', 725, 'if (no_change)')
k.source('marker.qc', 730, 'markers_loaded = load_frogbots = TRUE;')
k.source('marker.qc', 743, 'if (count_ == 40)')
# The readers reach the lookup through the marker's function fields.
k.source('botai.qc', 189, 'to_marker.zone_marker();')
k.source('botai.qc', 190, 'to_marker.sub_arrival_time();')
k.source('marker.qc', 986, 'marker.zone_marker = Z1_marker;')
for name in ('InitFrogbots', 'LoadMarkers', 'map_dm6', 'N', 'spawn_load', 'Calc_G_time_1',
             'TravelTime', 'Calc_G_time_2', 'Calc_G_time_2_apply', 'AddToQue',
             'AddToQue_apply', 'Z12_marker', 'S8_time_', 'ExistsPath', 'AssignVirtualGoal',
             'BestEnemy', 'EvalGoal', 'UpdateGoal', 'EvalPath', 'frogbot_marker_touch'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')
if k.lineage('worldspawn') != 'idmod':
    k.fail('worldspawn is drawn as id\'s code as modified by Field')

W, H = 720, 750
fig = k.Figure(W, H, 'The waypoint load across frames',
               'Call graph in five time bands, read top to bottom; within a band calls run '
               'left to right. At map load, worldspawn sets dropper to think 0.2 seconds '
               'ahead, and the spawn function of each map entity that can be a marker calls '
               'AddToQue, which numbers it. When dropper thinks, InitFrogbots calls '
               'LoadMarkers, which first runs the map function for dm6, dm4 or ztndm3 (any '
               'other map sets invalid_map and the load stops) and then spawns twenty loader '
               'entities with spawn_load. On the next pass of the engine the first loader '
               'runs Calc_G_time_1, which visits every marker once and calls TravelTime for '
               'each link. On each later frame each of the twenty loaders runs '
               'Calc_G_time_2, which visits up to 40 markers and calls Calc_G_time_2_apply '
               'for each link; a whole pass with no change sets markers_loaded and removes '
               'the loaders. Afterwards the think-pass readers call the zone and sub-zone '
               'lookups and ExistsPath, and an item calls AssignVirtualGoal when it is taken '
               'or respawns. All functions drawn are Field\'s code except worldspawn, id\'s '
               'code as modified by Field.', data=True)

BH = 56


def band(y, title):
    fig.add(f'<line x1="28" y1="{y}" x2="{W - 28}" y2="{y}" stroke="{k.GUIDE}" '
            'stroke-width="1"/>')
    fig.text(28, y + 22, title, 15, 'bold', 'start', k.SOFT)


def place(x, y, w, kind, rows, h=BH):
    fig.box(x, y, w, h, kind, rows, bold_first=False)
    return dict(l=x, r=x + w, t=y, b=y + h, cy=y + h / 2, cx=x + w / 2)


def right(a, b):
    fig.arrow([(a['r'], a['cy']), (b['l'] - 2, a['cy'])])


# Band 1: map load
band(8, '1  Map load: the engine runs every entity’s spawn function')
ws = place(28, 40, 170, 'idmod', ['worldspawn()'])
dt = place(250, 40, 300, 'data', ['dropper.think = InitFrogbots', 'nextthink 0.2 s ahead'])
fig.data_arrow([(ws['r'], ws['cy']), (dt['l'] - 2, dt['cy'])])
sp = place(28, 112, 170, 'engine', ['spawn function', 'of a map entity'])
aq = place(250, 112, 300, 'field', ['AddToQue()', 'numbers it m1, m2, …'])
right(sp, aq)

# Band 2: dropper's think
y2 = 184
band(y2, '2  0.2 s later: dropper thinks')
ini = place(28, y2 + 32, 150, 'field', ['InitFrogbots()'], 44)
lm = place(214, y2 + 32, 150, 'field', ['LoadMarkers()'], 44)
right(ini, lm)
mf = place(420, y2 + 32, 272, 'field', ['map_dm6(), map_dm4()', 'or map_ztndm3()'])
sl = place(420, y2 + 100, 272, 'field', ['spawn_load() × 20', 'first loader to Calc_G_time_1()'])
bus = 392
fig.arrow([(lm['r'], lm['cy']), (bus, lm['cy']), (bus, mf['t'] + 22), (mf['l'] - 2, mf['t'] + 22)])
fig.arrow([(bus, mf['t'] + 22), (bus, sl['cy']), (sl['l'] - 2, sl['cy'])])
fig.text(bus + 8, mf['t'] + 14, '1', 15, 'bold', 'start')
fig.text(bus + 8, sl['cy'] - 8, '2', 15, 'bold', 'start')
fig.text(28, y2 + 118, 'any other map: invalid_map,', 15, 'normal', 'start', k.SOFT)
fig.text(28, y2 + 138, 'and the load stops', 15, 'normal', 'start', k.SOFT)

# Band 3: the first loader's think
y3 = y2 + 176
band(y3, '3  Next pass of the engine: the first loader thinks')
c1 = place(28, y3 + 32, 330, 'field', ['Calc_G_time_1()', 'every marker once: link times, start values'])
tt = place(410, y3 + 32, 282, 'field', ['TravelTime()', 'once per link'])
right(c1, tt)

# Band 4: later frames
y4 = y3 + 104
band(y4, '4  Each later frame: each of the 20 loaders thinks once')
c2 = place(28, y4 + 32, 330, 'field', ['Calc_G_time_2()', 'up to 40 markers, one shared cursor'])
ap = place(410, y4 + 32, 282, 'field', ['Calc_G_time_2_apply()', 'once per link'])
right(c2, ap)
fig.text(28, y4 + 112, 'a whole pass with no change sets markers_loaded and removes the loaders',
         15, 'normal', 'start', k.SOFT)

# Band 5: afterwards
y5 = y4 + 128
band(y5, '5  Afterwards, in the think pass')
rd = place(28, y5 + 32, 330, 'field', ['BestEnemy(), EvalGoal(), UpdateGoal(),',
                                       'EvalPath(), frogbot_marker_touch()'])
lk = place(410, y5 + 32, 282, 'field', ['Zk_marker(), Sk_time_()', 'ExistsPath()'])
right(rd, lk)
fig.text(28, y5 + 128, 'an item is taken or respawns', 15, 'normal', 'start', k.SOFT)
av = place(410, y5 + 102, 282, 'field', ['AssignVirtualGoal()'], 44)
fig.arrow([(240, av['cy']), (av['l'] - 2, av['cy'])])

fig.write(sys.argv[1])
