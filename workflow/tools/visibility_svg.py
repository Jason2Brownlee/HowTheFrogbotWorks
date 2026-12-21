# Generates static/figures/f17_visibility.svg (Chapter 3, Visible_360,
# Visible_infront and NonTeleport).
# Usage: python3 workflow/tools/visibility_svg.py static/figures/f17_visibility.svg
# One flow for both visibility tests, which share every line but the field-of-
# view test; NonTeleport is drawn as one test with its condition as a note.
# Every test is checked against the stored botutil.qc before writing.
import sys
import figkit as k

U = 'botutil.qc'
for base in (102, 135):            # Visible_360, Visible_infront
    k.source(U, base + 2, 'if (visible_object.takedamage)')
    k.source(U, base + 4, 'if (time < visible_object.invisible_finished)')
    k.source(U, base + 6, 'if (time >= visible_object.attack_finished)')
    k.source(U, base + 7, 'return FALSE;')
    k.source(U, base + 10, 'if (game_look_cheat)')
    k.source(U, base + 12, 'if (NonTeleport())')
    k.source(U, base + 13, 'return TRUE;')
    k.source(U, base + 16, "traceline(self.origin + '0 0 22', visible_object.origin + '0 0 22', TRUE, self);")
    k.source(U, base + 17, 'if (trace_fraction == 1)')
k.source(U, 121, 'self.visible_object_time = time + 3;')
k.source(U, 154, 'makevectors(self.v_angle);')
k.source(U, 155, 'if ((v_forward * normalize(visible_object.origin - self.origin)) > 0.5)')
k.source(U, 157, 'self.visible_object_time = time + 3;')
k.source(U, 160, 'if (time < self.visible_object_time)')
k.source(U, 162, 'self.visible_object_time = time + 3;')
k.source(U, 167, 'return FALSE;')
k.source(U, 84, 'from_marker = visible_object.touch_marker;')
k.source(U, 85, 'if (from_marker)')
k.source(U, 87, 'if (self.touch_marker)')
k.source(U, 89, 'self.touch_marker.zone_marker();')
k.source(U, 90, 'return(middle_marker.touch != teleport_touch);')
for name in ('Visible_360', 'Visible_infront'):
    k.calls(name, 'NonTeleport')
for name in ('Visible_360', 'Visible_infront', 'NonTeleport'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')

fig = k.Figure(720, 790, 'Visible_360 and Visible_infront: when a bot sees a target',
               'Flow chart for both functions. A target that cannot take damage is unseen. A '
               'target with the Ring of Shadows is unseen unless it is still within the refire '
               'delay of its last shot. With the lookcheat option on, NonTeleport can make the '
               'target seen without a trace and without starting the memory; it succeeds when '
               'both players have waypoints and the member of the bot\'s zone that the target '
               'reaches first is not a teleporter. Otherwise the line from 22 units above the '
               'bot\'s origin to 22 units above the target\'s must be clear of the world and '
               'brush entities. Visible_360 then returns true. Visible_infront also needs the '
               'target within 60 degrees of the view direction, a 120-degree cone, or a '
               'sighting memory still running. Every true result through the trace sets the '
               'memory to 3 seconds ahead. All three functions are Field\'s code.')

CX = 236
RL, RW = 452, 240
BUS = 30


def label(x, y, s, anchor='start'):
    fig.text(x, y, s, 15, 'bold', anchor)


d1 = 64; fig.diamond(CX, d1, 260, 76, ['can take damage?', '.takedamage'])
d2 = 186; fig.diamond(CX, d2, 300, 96, ['invisible, and', 'not within the refire', 'of its last shot?'])
d3 = 324; fig.diamond(CX, d3, 300, 92, ['lookcheat on, and', 'NonTeleport() true?'])
d4 = 466; fig.diamond(CX, d4, 300, 96, ['clear line eye to eye?', 'trace at +22 units'])
d5 = 620; fig.diamond(CX, d5, 340, 110, ['within 60° of the view,', 'or memory running?'])
t1 = (RL, d3 - 30, RW, 60)
fig.box(*t1, 'data', ['seen, through walls;', 'memory not set'], bold_first=False)
t2 = (RL, d5 - 30, RW, 60)
fig.box(*t2, 'data', ['seen; memory set', 'to time + 3 s'], bold_first=False)
f0 = (BUS + 30, 712, 300, 56)
fig.box(*f0, 'data', ['unseen'], bold_first=False)
fig.lines(RL, d3 + 54, ['NonTeleport(): both players have', 'waypoints, and the target\'s way',
                        'into the bot\'s zone does not', 'start at a teleporter'],
          14, 'start', 'normal', k.SOFT, step=18)

fig.arrow([(CX, d1 + 38), (CX, d2 - 48 - 2)]); label(CX + 8, d1 + 56, 'yes')
fig.arrow([(CX, d2 + 48), (CX, d3 - 46 - 2)]); label(CX + 8, d2 + 66, 'no')
fig.arrow([(CX + 150, d3), (RL - 2, d3)]); label(CX + 156, d3 - 8, 'yes')
fig.arrow([(CX, d3 + 46), (CX, d4 - 48 - 2)]); label(CX + 8, d3 + 64, 'no')
# d4 yes: Visible_360 returns true; Visible_infront goes on to the cone
fig.arrow([(CX + 150, d4), (RL + RW / 2, d4), (RL + RW / 2, t2[1] - 2)])
label(CX + 156, d4 - 8, 'yes, in Visible_360()')
fig.arrow([(CX, d4 + 48), (CX, d5 - 55 - 2)]); label(CX + 8, d4 + 66, 'yes, in Visible_infront()')
fig.arrow([(CX + 170, d5), (RL - 2, d5)]); label(CX + 176, d5 - 8, 'yes')
# every 'unseen' exit runs down the left bus
fig.arrow([(CX - 130, d1), (BUS, d1), (BUS, f0[1] + 28), (f0[0] - 2, f0[1] + 28)])
label(CX - 136, d1 - 8, 'no', 'end')
fig.arrow([(CX - 150, d2), (BUS, d2)], head=False); label(CX - 156, d2 - 8, 'yes', 'end')
fig.arrow([(CX - 150, d4), (BUS, d4)], head=False); label(CX - 156, d4 - 8, 'no', 'end')
fig.arrow([(CX - 170, d5), (BUS, d5)], head=False); label(CX - 176, d5 - 8, 'no', 'end')
fig.write(sys.argv[1])
