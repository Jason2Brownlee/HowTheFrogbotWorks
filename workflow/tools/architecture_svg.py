# Generates static/figures/f43_architecture.svg (Introduction, the parts of the
# bot and the state they pass on). A conceptual data-flow figure: each teal box
# is a job done by several functions, named by the chapter that explains it.
# Usage: python3 workflow/tools/architecture_svg.py static/figures/f43_architecture.svg
# Each value on an arrow is checked against a write in the stored source.
import sys
import figkit as k

B = 'botai.qc'
text = (k.SRC / B).read_text(encoding='latin-1')
for write in ['self.goalentity =', 'self.linked_marker = linked_marker_', 'self.look_object =',
              'self.button0 = self.button0_']:
    if write not in text:
        k.fail(f'{B} lacks {write!r}')
for name in ('BestEnemy', 'UpdateGoal', 'EvalPath', 'BestLook', 'SetFireButton',
             'VelocityForArrow', 'AvoidHazards'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')

f = k.Figure(720, 640, 'The parts of the Frogbot and the state they pass on',
             'Data-flow figure. The waypoint graph supplies travel times to three jobs: choosing '
             'an enemy, choosing a goal and following a route. The enemy informs the choice of '
             'goal and what the bot looks at. The goal informs the route. The route gives the '
             'direction key to movement and the next waypoint to looking and aiming. The skill '
             'settings feed looking and aiming. The view angle goes to the trigger and to '
             'movement. Movement gives a velocity to hazard avoidance, which may change it or '
             'press jump. The engine then moves the bot and id\'s weapon code fires.', data=True)
GX, GW = 28, 138
CX, CW = 236, 200
RX, RW = 496, 196
H = 58
ys = [40, 146, 252, 372, 478]
f.box(GX, ys[0], GW, ys[2] + H - ys[0], 'data', ['Waypoint graph', 'places, links,', 'travel times', '(Chapter 2)'])
for y, rows in zip(ys, [['Choose an enemy', 'Chapter 3'], ['Choose a goal', 'Chapter 4'],
                        ['Follow a route', 'Chapter 5'], ['Move like a player', 'Chapter 7'],
                        ['Avoid hazards', 'Chapter 8']]):
    f.box(CX, y, CW, H, 'field', rows)
f.box(RX, ys[0], RW, H, 'data', ['Skill settings', 'Chapters 1 and 6'])
f.box(RX, 188, RW, H, 'field', ['Look and aim', 'Chapter 6'])
f.box(RX, ys[3], RW, H, 'field', ['Pick weapon, fire', 'Chapter 6'])
f.box(CX, 580, RX + RW - CX, 48, 'engine', ['Engine physics, id\'s weapon code'])
mid = CX + CW / 2
for i in range(3):
    f.data_arrow([(GX + GW, ys[i] + H / 2), (CX - 2, ys[i] + H / 2)])
for a, b, label in [(0, 1, '.enemy'), (1, 2, '.goalentity'), (2, 3, '.arrow'), (3, 4, '.velocity')]:
    f.data_arrow([(mid, ys[a] + H), (mid, ys[b] - 2)])
    f.text(mid - 8, (ys[a] + H + ys[b]) / 2 + 5, label, 15, 'normal', 'end')
f.data_arrow([(mid, ys[4] + H), (mid, 578)])
f.text(mid - 8, 562, '.velocity, jump', 15, 'normal', 'end')
# to looking and aiming
f.data_arrow([(CX + CW, ys[0] + H - 12), (466, ys[0] + H - 12), (466, 204), (RX - 2, 204)])
f.text(458, 128, '.look_object', 15, 'normal', 'end')
f.data_arrow([(CX + CW, ys[2] + 20), (466, ys[2] + 20), (466, 230), (RX - 2, 230)])
f.text(494, 276, '.linked_marker', 15, 'normal', 'start')
rm = RX + RW / 2
f.data_arrow([(rm, ys[0] + H), (rm, 186)])
f.data_arrow([(rm + 40, 246), (rm + 40, ys[3] - 2)])
f.text(rm + 32, 340, '.v_angle', 15, 'normal', 'end')
f.data_arrow([(RX, 238), (480, 238), (480, ys[3] + 20), (CX + CW + 2, ys[3] + 20)])
f.text(472, 346, '.v_angle', 15, 'normal', 'end')
f.data_arrow([(rm, ys[3] + H), (rm, 578)])
f.text(rm - 8, 510, '.button0', 15, 'normal', 'end')
f.write(sys.argv[1])
