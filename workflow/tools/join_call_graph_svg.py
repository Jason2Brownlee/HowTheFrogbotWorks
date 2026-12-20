# Generates static/figures/f02_bot_joins.svg (Chapter 1, how a bot joins).
# Usage: python3 workflow/tools/join_call_graph_svg.py static/figures/f02_bot_joins.svg
# Every box takes its lineage from research/code_inventory.json (QuakeWorld
# build) and every edge is checked against the inventory's call lists. The
# order numbers on AddBot's calls are checked against botimp.qc.
import sys
import figkit as k

# Call edges drawn, each checked.
EDGES = [('ImpulseCommands', 'AddBots'), ('ImpulseCommands', 'AddBot'),
         ('AddBots', 'AddBot'), ('LoadFrogbot', 'AddBot'),
         ('AddBot', 'EntityAt'), ('AddBot', 'ClientConnect_apply'),
         ('AddBot', 'SetAttribs'), ('AddBot', 'PutClientInServer'),
         ('ClientConnect_apply', 'Add_client'), ('Add_client', 'AddToList'),
         ('PutClientInServer', 'SelectSpawnPoint'), ('PutClientInServer', 'NewItems')]
for a, b in EDGES:
    k.calls(a, b)
# The order in which AddBot makes the four calls (botimp.qc 812, 862-864).
k.source('botimp.qc', 812, 'EntityAt(first_frogbot, maxplayers - numberofbots)')
k.source('botimp.qc', 862, 'ClientConnect_apply();')
k.source('botimp.qc', 863, 'SetAttribs();')
k.source('botimp.qc', 864, 'PutClientInServer();')

fig = k.Figure(720, 484, 'How AddBot turns a pool entity into a player',
               'Call graph, left to right. ImpulseCommands, run for a human, calls '
               'AddBots or AddBot; LoadFrogbot calls AddBot when saved bots are read '
               'back. AddBot calls, in order, EntityAt to take a pool entity, '
               'ClientConnect_apply, which calls Add_client and then AddToList to put '
               'the bot on the client list, SetAttribs to turn skill into settings, and '
               'PutClientInServer, which calls SelectSpawnPoint and NewItems. '
               'SelectSpawnPoint is id\'s code as modified by Field (dashed outline); '
               'every other function shown is Field\'s code (teal).')

BH = 56


def place(name, x, y, w, note=None):
    rows = [name + '()'] + ([note] if note else [])
    fig.box(x, y, w, BH, k.lineage(name), rows, bold_first=False)
    return dict(l=x, r=x + w, t=y, b=y + BH, cy=y + BH / 2, cx=x + w / 2)


A, AW = 28, 168
B, BW = 222, 80
C, CW = 344, 178
D, DW = 540, 156
imp = place('ImpulseCommands', A, 88, AW, "a human's command")
bots = place('AddBots', A, 184, AW, 'one or more bots')
load = place('LoadFrogbot', A, 304, AW, 'saved bots, new level')
add = place('AddBot', B, 196, BW)
ent = place('EntityAt', C, 40, CW, 'takes a pool entity')
conn = place('ClientConnect_apply', C, 112, CW, 'joins the client list')
attr = place('SetAttribs', C, 232, CW, 'skill to ten settings')
put = place('PutClientInServer', C, 304, CW, 'places the bot')
cli = place('Add_client', D, 112, DW)
lst = place('AddToList', D, 184, DW)
sel = place('SelectSpawnPoint', D, 304, DW)
new = place('NewItems', D, 376, DW)


def elbow(a, b, mid):
    fig.arrow([(a['r'], a['cy']), (mid, a['cy']), (mid, b['cy']), (b['l'] - 2, b['cy'])])


# Callers into AddBot
fig.arrow([(imp['cx'], imp['b']), (imp['cx'], bots['t'] - 2)])
for caller in (imp, bots, load):
    elbow(caller, add, 210)

# AddBot's four calls, in order, from a shared bus
bus = 316
fig.arrow([(add['r'], add['cy']), (bus, add['cy'])], head=False)
fig.arrow([(bus, ent['cy']), (bus, put['cy'])], head=False)
for n, target in enumerate([ent, conn, attr, put], 1):
    fig.arrow([(bus, target['cy']), (target['l'] - 2, target['cy'])])
    fig.text(bus + 9, target["cy"] - 8, str(n), 15, 'bold', 'start')

fig.arrow([(conn['r'], conn['cy']), (cli['l'] - 2, cli['cy'])])
fig.arrow([(cli['cx'], cli['b']), (lst['cx'], lst['t'] - 2)])
fig.arrow([(put['r'], put['cy']), (sel['l'] - 2, sel['cy'])])
fig.arrow([(put['r'] + 10, put['cy']), (put['r'] + 10, new['cy']), (new['l'] - 2, new['cy'])])

fig.text(28, 466, 'Numbers give the order of the calls AddBot() makes.', 15,
         anchor='start', fill=k.SOFT)

fig.write(sys.argv[1])
