# Generates static/figures/f16_set_enemy.svg (Chapter 3, FrameAI's SetEnemy block).
# Usage: python3 workflow/tools/set_enemy_svg.py static/figures/f16_set_enemy.svg
# A flow of botai.qc 1850-1904. The first branch (a player as look target) is
# drawn as one box, as the caption says. Every test and assignment is checked
# against the stored source before the figure is written.
import sys
import figkit as k

B = 'botai.qc'
k.source(B, 1850, 'if (!(self.state & NOTARGET_ENEMY))')
k.source(B, 1852, 'if (look_object_.client_)')
k.source(B, 1855, 'if (Visible_360())')
k.source(B, 1857, 'if (look_object_ == enemy_)')
k.source(B, 1859, 'self.enemy_dist = vlen(look_object_.origin - origin_);')
k.source(B, 1863, 'if (time >= self.enemy_time)')
k.source(B, 1864, 'look_object_ = world;')
k.source(B, 1868, 'look_object_ = world;')
k.source(B, 1870, 'else if (enemy_)')
k.source(B, 1873, 'if (goalentity_ == enemy_)')
k.source(B, 1875, 'if (Visible_360())')
k.source(B, 1876, 'look_object_ = self.look_object = enemy_;')
k.source(B, 1879, 'if (time >= self.enemy_time)')
k.source(B, 1882, 'BestEnemy();')
k.source(B, 1883, 'if (enemy_ != goalentity_)')
k.source(B, 1884, 'self.goal_refresh_time = 0;')
k.source(B, 1890, 'if (Visible_infront())')
k.source(B, 1891, 'look_object_ = self.look_object = enemy_;')
k.source(B, 1894, 'if (time >= self.enemy_time)')
k.source(B, 1897, 'BestEnemy();')
k.source(B, 1903, 'BestEnemy();')
for callee in ('BestEnemy', 'Visible_360', 'Visible_infront'):
    k.calls('FrameAI', callee)
for name in ('FrameAI', 'BestEnemy'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')

fig = k.Figure(720, 676, 'The SetEnemy block at an aware think',
               'Flow chart. If the bot\'s NOTARGET_ENEMY bit is set the block is skipped. If '
               'the bot is looking at a player, it keeps that look target while Visible_360 '
               'succeeds: for the enemy it records the true distance, a friend is dropped once '
               '.enemy_time has passed, and a player out of sight is dropped. Otherwise, with '
               'no enemy, it calls BestEnemy. With an enemy, it tests Visible_360 if the enemy '
               'is its goal and Visible_infront if not; a success makes the enemy the look '
               'target. A failure keeps the enemy until .enemy_time has passed and then calls '
               'BestEnemy, which in the goal branch also refreshes the goal when the new '
               'choice differs. The block is Field\'s code inside FrameAI.')

CX = 214
SL, SW = 440, 252
BUS = 708


def label(x, y, s, anchor='start'):
    fig.text(x, y, s, 15, 'bold', anchor)


d0 = 64; fig.diamond(CX, d0, 300, 80, ['ignoring enemies?', 'NOTARGET_ENEMY set'])
fig.arrow([(CX + 150, d0), (SL - 12, d0)]); label(CX + 156, d0 - 8, 'yes')
fig.text(SL, d0 + 5, 'skip the block', 15, 'normal', 'start', k.SOFT)

d1 = 184; fig.diamond(CX, d1, 260, 80, ['looking at a player?', '.look_object.client_'])
b1 = (SL, d1 - 52, SW, 104)
fig.box(*b1, 'field', ['keep it while Visible_360():', 'the enemy: true distance', 'a friend: until .enemy_time',
                       'out of sight: dropped'], bold_first=False)
fig.arrow([(CX, d0 + 40), (CX, d1 - 40 - 2)]); label(CX + 8, d0 + 58, 'no')
fig.arrow([(CX + 130, d1), (SL - 2, d1)]); label(CX + 136, d1 - 8, 'yes')

d2 = 304; fig.diamond(CX, d2, 220, 72, ['has an enemy?'])
fig.arrow([(CX, d1 + 40), (CX, d2 - 36 - 2)]); label(CX + 8, d1 + 58, 'no')

d3 = 446; fig.diamond(CX, d3, 340, 120, ['enemy seen?', 'Visible_360() if it is the goal,',
                                          'else Visible_infront()'])
fig.arrow([(CX, d2 + 36), (CX, d3 - 60 - 2)]); label(CX + 8, d2 + 54, 'yes')
lk = (SL + 40, d3 - 28, SW - 40, 56)
fig.box(*lk, 'data', ['.look_object = enemy'], bold_first=False)
fig.arrow([(CX + 170, d3), (lk[0] - 2, d3)]); label(CX + 176, d3 - 8, 'yes')

d4 = 584; fig.diamond(CX, d4, 260, 76, ['unseen past', '.enemy_time?'])
fig.arrow([(CX, d3 + 60), (CX, d4 - 38 - 2)]); label(CX + 8, d3 + 78, 'no')
fig.text(CX, d4 + 66, 'no: keep the enemy for now', 15, 'normal', 'middle', k.SOFT)
fig.arrow([(CX, d4 + 38), (CX, d4 + 50)], head=False)
be = (SL, d4 - 30, SW, 60)
fig.box(*be, 'field', ['BestEnemy()', 'chooses again'], bold_first=False)
fig.arrow([(CX + 130, d4), (SL - 2, d4)]); label(CX + 136, d4 - 8, 'yes')
fig.text(SL + SW / 2, be[1] + be[3] + 22, 'goal branch: a new choice refreshes the goal', 14,
         'normal', 'middle', k.SOFT)

# no enemy: straight to BestEnemy
fig.arrow([(CX + 110, d2), (BUS, d2), (BUS, d4), (SL + SW + 2, d4)])
label(CX + 116, d2 - 8, 'no')
fig.write(sys.argv[1])
