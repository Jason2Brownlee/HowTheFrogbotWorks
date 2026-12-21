# Generates static/figures/f14_enemy_paths.svg (Chapter 3, the ways a player's
# .look_object and .enemy are set).
# Usage: python3 workflow/tools/enemy_paths_svg.py static/figures/f14_enemy_paths.svg
# Six nodes: four pieces of code and the two fields they write. Every call is
# checked against research/code_inventory.json and every edge label against
# the stored 0.12c source before the figure is written.
import sys
import figkit as k

for a, b in [('sound', 'check_sound'), ('check_sound', 'Visible_360'),
             ('FrameAI', 'Visible_360'), ('FrameAI', 'Visible_infront'),
             ('FrameAI', 'BestEnemy')]:
    k.calls(a, b)
B, C = 'botai.qc', 'combat.qc'
# hearing: the source must already be the listener's enemy, < 1000, Visible_360
k.source(B, 74, 'if (enemy_ == self.enemy)')
k.source(B, 76, 'if (vlen(enemy_.origin - self.origin) < 1000)')
k.source(B, 79, 'if (Visible_360())')
k.source(B, 80, 'self.look_object = enemy_;')
# SetEnemy: Visible_360 when the enemy is the goal, else Visible_infront
k.source(B, 1873, 'if (goalentity_ == enemy_)')
k.source(B, 1875, 'if (Visible_360())')
k.source(B, 1876, 'look_object_ = self.look_object = enemy_;')
k.source(B, 1890, 'if (Visible_infront())')
k.source(B, 1891, 'look_object_ = self.look_object = enemy_;')
# SetEnemy calls BestEnemy with no enemy, or an enemy unseen past .enemy_time
k.source(B, 1879, 'if (time >= self.enemy_time)')
k.source(B, 1882, 'BestEnemy();')
k.source(B, 1894, 'if (time >= self.enemy_time)')
k.source(B, 1897, 'BestEnemy();')
k.source(B, 1903, 'BestEnemy();')
# BestEnemy: other teams only, lowest score, writes .enemy
k.source(B, 115, 'if (realteam_ != test_enemy.realteam)')
k.source(B, 146, 'if (enemy_score < best_score)')
k.source(B, 159, 'self.enemy = enemy_;')
# T_Damage: higher .firepower turns the victim; another team makes the enemy
k.source(C, 144, 'if (targ.look_object.firepower < attacker.firepower)')
k.source(C, 146, 'targ.look_object = attacker;')
k.source(C, 147, 'if (attacker.realteam != targ.realteam)')
k.source(C, 152, 'targ.enemy = attacker;')
for name in ('check_sound', 'FrameAI', 'T_Damage', 'BestEnemy'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')

fig = k.Figure(720, 488, 'How a player\'s look target and enemy are set',
               'Code figure with six nodes. Three pieces of Field\'s code write a player\'s '
               '.look_object: check_sound, which sound calls for every sound a player makes, '
               'when the source is already the listener\'s enemy, less than 1000 units away '
               'and passes Visible_360; the SetEnemy block of FrameAI at an aware think, when '
               'the enemy passes Visible_360 if it is the goal and Visible_infront otherwise; '
               'and T_Damage at a hit, when the attacker\'s .firepower is higher than the look '
               'target\'s. SetEnemy calls BestEnemy when there is no enemy, or the enemy has '
               'been unseen past .enemy_time. BestEnemy writes .enemy with the lowest-scoring '
               'player on another team, and T_Damage writes .enemy with an attacker on another '
               'team.', data=True)

FL, FW = 48, 222            # function column
DL, DW = 516, 176           # field column
MX = 28                     # margin route for the call to BestEnemy
LX = FL + FW + 10           # left edge of the edge labels


def node(y, h, kind, rows):
    fig.box(FL, y, FW, h, kind, rows, bold_first=False)
    return y, y + h


def label(y, rows):
    for i, row in enumerate(rows):
        fig.text(LX, y + i * 19, row, 15, 'normal', 'start')


a_top, a_bot = node(28, 60, 'field', ['sound() → check_sound()', 'at a sound by a player'])
s_top, s_bot = node(138, 60, 'field', ['FrameAI(): SetEnemy', 'at an aware think'])
t_top, t_bot = node(254, 92, 'field', ['T_Damage()', 'at a hit by a player'])
b_top, b_bot = node(408, 60, 'field', ['BestEnemy()', 'scores every player'])

look = (DL, 28, DW, 274)
enemy = (DL, 316, DW, 152)
fig.box(*look, 'data', ['.look_object', 'whom it aims at'])
fig.box(*enemy, 'data', ['.enemy', 'whom it fights'])

ya = (a_top + a_bot) / 2
fig.data_arrow([(FL + FW, ya), (DL - 2, ya)])
label(ya - 9, ['already its enemy,'])
label(ya + 20, ['< 1000 units, Visible_360()'])

ys = (s_top + s_bot) / 2
fig.data_arrow([(FL + FW, ys), (DL - 2, ys)])
label(ys - 28, ['enemy seen: Visible_360()', 'if goal, else Visible_infront()'])

yt1, yt2 = t_top + 26, t_bot - 20
fig.data_arrow([(FL + FW, yt1), (DL - 2, yt1)])
label(yt1 - 9, ['attacker\'s .firepower higher'])
fig.data_arrow([(FL + FW, yt2), (DL - 2, yt2)])
label(yt2 + 20, ['and on another team'])

yb = (b_top + b_bot) / 2
fig.data_arrow([(FL + FW, yb), (DL - 2, yb)])
label(yb - 9, ['lowest score,'])
label(yb + 20, ['players on other teams'])

# SetEnemy calls BestEnemy: down the left margin
fig.arrow([(FL, ys), (MX, ys), (MX, yb), (FL - 2, yb)])
fig.text(MX + 26, t_bot + 26, 'no enemy, or enemy unseen', 15, 'normal', 'start')
fig.text(MX + 26, t_bot + 45, 'past .enemy_time', 15, 'normal', 'start')
fig.write(sys.argv[1])
