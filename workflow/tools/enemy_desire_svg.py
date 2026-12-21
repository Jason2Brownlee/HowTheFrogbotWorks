# Generates static/figures/f25_enemy_desire.svg (Chapter 4, goal_client: the
# desire to chase the enemy).
# Usage: python3 workflow/tools/enemy_desire_svg.py static/figures/f25_enemy_desire.svg
# A flow of goal_client (client.qc 1513-1523). Each test and formula is checked
# against the stored source before the figure is written.
import sys
import figkit as k

C = 'client.qc'
k.source(C, 1515, 'if (time < virtual_enemy.invisible_finished)')
k.source(C, 1516, 'enemy_desire = 0;')
k.source(C, 1517, 'else if (time < virtual_enemy.invincible_finished)')
k.source(C, 1518, 'enemy_desire = 0;')
k.source(C, 1519, 'else if (enemy_ == look_object_)')
k.source(C, 1520, 'enemy_desire = ((self.total_damage + 100) * self.firepower - '
         'virtual_enemy.total_damage * virtual_enemy.firepower) * 0.01;')
k.source(C, 1522, 'enemy_desire = (self.total_damage * self.firepower - '
         'virtual_enemy.total_damage * virtual_enemy.firepower) * 0.01;')
if k.lineage('goal_client') != 'field':
    k.fail('goal_client is drawn as Field\'s code')

fig = k.Figure(720, 486, 'goal_client: the desire to chase the enemy',
               'Flow chart. If the enemy is invisible, or else invulnerable, enemy_desire is 0. '
               'Otherwise, if the bot is looking at its enemy, enemy_desire is the bot\'s '
               '.total_damage plus 100, times its .firepower, minus the enemy\'s .total_damage '
               'times the enemy\'s .firepower, all times 0.01; if it is not looking at it, the '
               'same without the 100. goal_client is Field\'s code.')

CX = 190
RL, RW = 456, 236


def label(x, y, s):
    fig.text(x, y, s, 15, 'bold', 'start')


fig.add('<g transform="translate(0 10)">')
d1 = 50; fig.diamond(CX, d1, 250, 64, ['enemy invisible?'])
d2 = 146; fig.diamond(CX, d2, 270, 64, ['enemy invulnerable?'])
d3 = 252; fig.diamond(CX, d3, 280, 76, ['looking at', 'the enemy?'])
zero = (RL, (d1 + d2) / 2 - 28, RW, 56)
fig.box(*zero, 'data', ['enemy_desire = 0'], bold_first=False)
bus = RL - 34
fig.arrow([(CX + 125, d1), (bus, d1)], head=False); label(CX + 131, d1 - 8, 'yes')
fig.arrow([(CX + 135, d2), (bus, d2)], head=False); label(CX + 141, d2 - 8, 'yes')
fig.arrow([(bus, d1), (bus, d2)], head=False)
fig.arrow([(bus, zero[1] + 28), (RL - 2, zero[1] + 28)])
fig.arrow([(CX, d1 + 32), (CX, d2 - 32 - 2)]); label(CX + 8, d1 + 50, 'no')
fig.arrow([(CX, d2 + 32), (CX, d3 - 38 - 2)]); label(CX + 8, d2 + 50, 'no')
look = (28, 330, 324, 120)
fig.box(*look, 'data', ['enemy_desire =', '((own .total_damage + 100)', '× own .firepower',
                        '− enemy\'s .total_damage', '× enemy\'s .firepower) × 0.01'],
        bold_first=False)
nolook = (368, 330, 324, 120)
fig.box(*nolook, 'data', ['enemy_desire =', '(own .total_damage', '× own .firepower',
                          '− enemy\'s .total_damage', '× enemy\'s .firepower) × 0.01'],
        bold_first=False)
fig.arrow([(CX, d3 + 38), (CX, look[1] - 2)]); label(CX + 8, d3 + 56, 'yes')
fig.arrow([(CX + 140, d3), (nolook[0] + nolook[2] / 2, d3),
           (nolook[0] + nolook[2] / 2, nolook[1] - 2)])
label(CX + 146, d3 - 8, 'no')
fig.add('</g>')
fig.write(sys.argv[1])
