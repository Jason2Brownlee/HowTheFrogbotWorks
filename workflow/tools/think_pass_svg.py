# Generates static/figures/f03_think_pass.svg (Chapter 1, FrameAI's second pass).
# Usage: python3 workflow/tools/think_pass_svg.py static/figures/f03_think_pass.svg
# A flow for one player on one frame. Every test and block is checked against
# the stored botai.qc before the figure is written.
import sys
import figkit as k

B = 'botai.qc'
k.source(B, 1796, 'if (time >= self.frogbot_nextthink)')              # think due?
k.source(B, 1808, 'self.frogbot_nextthink + 0.19 + (0.02 * random())')  # schedule
k.source(B, 1810, 'self.frogbot_nextthink = time + 0.2;')
k.source(B, 1821, 'if (self.takedamage)')                              # alive?
k.source(B, 1823, 'if (time >= self.touch_marker_time)')               # LocateMarker
k.source(B, 1825, 'LocateMarker(self.origin)')
k.source(B, 1833, 'if (self.state & AWARE_SURROUNDINGS)')              # aware?
k.source(B, 1835, 'if (self.flags & FL_FROGBOT)')                      # bot blocks
k.source(B, 2179, 'SelectWeapon();')
k.source(B, 2183, 'if (time >= self.enemy_time)')                      # human
k.source(B, 2189, 'BestEnemy();')
k.source(B, 2200, 'self.state = self.state | AWARE_SURROUNDINGS;')     # first think
k.source(B, 2218, 'if (random() < 0.5)')                               # dead bot
k.source(B, 2217, 'self.button0_ = FALSE;')
k.source(B, 2238, 'if (time >= self.fire_nextthink)')                  # fire think
k.source(B, 2242, 'self.fire_nextthink + self.firing_reflex')
k.source(B, 2245, 'SetFireButton();')
k.source(B, 2253, 'self.button0 = self.button0_;')
for name in ('FrameAI', 'LocateMarker', 'SetFireButton', 'BestEnemy', 'SelectWeapon'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')

fig = k.Figure(720, 704, "One player in FrameAI's second pass",
               "Flow for one player on the client list on one frame. If its think is "
               "due, the next think is scheduled 0.19 to 0.21 seconds after this one. "
               "A dead bot then releases fire and presses jump with probability one "
               "half. A living player relocates its waypoint with LocateMarker after five "
               "seconds without a touch. If AWARE_SURROUNDINGS is clear, the think resets "
               "and sets it. If it is set, a bot runs SetEnemy, SetGoalentity, SetPath, "
               "SetArrows, SetMouse and SelectWeapon, and a human gets BestEnemy when its "
               "enemy time runs out. On every frame, due or not, a living bot runs its "
               "fire think every .firing_reflex seconds and copies .button0_ to .button0. "
               "All of it is Field's code.")

MX = 214                         # main column centre
RX, RW = 434, 228                # right column
fig.text(28, 26, 'each player on the client list, every frame', 15, 'normal', 'start', k.SOFT)
fig.arrow([(MX, 34), (MX, 50)])

d1 = (MX, 94); fig.diamond(*d1, 252, 84, ['think due?', '.frogbot_nextthink'])
b1 = (MX - 150, 162, 300, 56)
fig.box(*b1, 'field', ['schedule next think', '0.19–0.21 s after this one'])
d2 = (MX, 284); fig.diamond(*d2, 200, 76, ['alive?', '.takedamage'])
b2 = (RX, 256, RW, 56)
fig.box(*b2, 'field', ['dead bot: release fire,', 'jump with p = 0.5'])
b3 = (MX - 150, 350, 300, 56)
fig.box(*b3, 'field', ['LocateMarker()', 'after 5 s without a touch'])
d3 = (MX, 474); fig.diamond(*d3, 284, 92, ['AWARE_SURROUNDINGS?'])
b4 = (RX, 446, RW, 56)
fig.box(*b4, 'field', ['first think: reset', 'look, route, goal; set flag'])
b5 = (64, 548, 360, 68)
fig.box(*b5, 'field', ['bot: SetEnemy, SetGoalentity, SetPath,',
                       'SetArrows, SetMouse, SelectWeapon;', 'human: BestEnemy() when due'],
        bold_first=False)
fig.box(28, 640, 664, 52, 'field',
        ['living bot: fire think every .firing_reflex s (SetFireButton)',
         'then .button0 = .button0_'], bold_first=False)


def label(x, y, s, anchor='start'):
    fig.text(x, y, s, 15, 'bold', anchor)


# D1 yes -> B1; no -> left rail to B6
fig.arrow([(MX, d1[1] + 42), (MX, b1[1] - 2)]); label(MX + 8, d1[1] + 60, 'yes')
fig.arrow([(MX - 126, d1[1]), (40, d1[1]), (40, 638)])
label(84, d1[1] - 8, 'no', 'middle')
# B1 -> D2
fig.arrow([(MX, b1[1] + 56), (MX, d2[1] - 40)])
# D2 no -> B2; yes -> B3
fig.arrow([(MX + 100, d2[1]), (RX - 2, d2[1])]); label(MX + 112, d2[1] - 8, 'no')
fig.arrow([(MX, d2[1] + 38), (MX, b3[1] - 2)]); label(MX + 8, d2[1] + 56, 'yes')
# B3 -> D3
fig.arrow([(MX, b3[1] + 56), (MX, d3[1] - 48)])
# D3 no -> B4; yes -> B5
fig.arrow([(MX + 142, d3[1]), (RX - 2, d3[1])]); label(MX + 152, d3[1] - 8, 'no')
fig.arrow([(MX, d3[1] + 46), (MX, b5[1] - 2)]); label(MX + 8, d3[1] + 64, 'yes')
# B2, B4 -> right rail -> B6; B5 -> B6
fig.arrow([(RX + RW, d2[1]), (680, d2[1]), (680, 638)])
fig.arrow([(RX + RW, d3[1]), (680, d3[1])], head=False)
fig.arrow([(MX, b5[1] + 68), (MX, 638)])

fig.write(sys.argv[1])
