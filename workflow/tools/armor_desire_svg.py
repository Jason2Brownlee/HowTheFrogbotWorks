# Generates static/figures/f23_armor_desire.svg (Chapter 4, goal_armor2: the
# yellow armor's desire).
# Usage: python3 workflow/tools/armor_desire_svg.py static/figures/f23_armor_desire.svg
# A flow of goal_armor2 (items.qc 388-405). Each test and assignment is checked
# against the stored source before the figure is written; the clamp that keeps
# .desire_armor2 at 0 or above is checked too, so "above 0" is exact.
import sys
import figkit as k

I, B = 'items.qc', 'botai.qc'
k.source(I, 390, 'if (self.desire_armor2)')
k.source(I, 391, 'goal_desire = (self.desire_armor2 + virtual_enemy.desire_armor2);')
k.source(I, 394, 'if (self.total_armor <= 100)')
k.source(I, 395, 'if (items_ & IT_ROCKET_LAUNCHER)')
k.source(I, 396, 'if (self.ammo_rockets)')
k.source(I, 397, 'if (self.health >= 50)')
k.source(I, 398, 'if (self.super_damage_finished <= time)')
k.source(I, 400, 'goal_desire = virtual_enemy.desire_armor2;')
k.source(I, 403, 'goal_desire = 0;')
k.source(B, 590, 'client.desire_armor1 = client.desire_armor2 = 0;')
k.source(B, 601, 'if (client.desire_armor2 < 0)')
k.source(B, 602, 'client.desire_armor2 = 0;')
# goal_armorInv is the same without the test on the bot's own armor
k.source(I, 429, 'if (self.desire_armorInv)')
k.source(I, 433, 'if (items_ & IT_ROCKET_LAUNCHER)')
for name in ('goal_armor2', 'goal_armorInv'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')

fig = k.Figure(720, 752, 'goal_armor2: the yellow armor\'s desire',
               'Flow chart. If the bot\'s own .desire_armor2 is above 0, the desire is the '
               'bot\'s own plus the enemy\'s .desire_armor2. Otherwise five tests follow in '
               'turn: the bot\'s own .total_armor is 100 or less, it holds the rocket launcher, '
               'it has rockets, its health is at least 50, and no quad damage is running. If '
               'all pass, the desire is the enemy\'s .desire_armor2 alone; if any fails, it is '
               '0. goal_armor2 is Field\'s code; the red armor\'s goal_armorInv is the same '
               'without the first of the five tests.')

CX = 214
RL, RW = 456, 236
BUS = 424


def label(x, y, s):
    fig.text(x, y, s, 15, 'bold', 'start')


d0 = 66; fig.diamond(CX, d0, 300, 84, ['own .desire_armor2', 'above 0?'])
own = (RL, d0 - 30, RW, 60)
fig.box(*own, 'data', ['goal_desire =', 'own + enemy\'s .desire_armor2'], bold_first=False)
fig.arrow([(CX + 150, d0), (RL - 2, d0)]); label(CX + 156, d0 - 8, 'yes')

tests = [['own .total_armor', '≤ 100?'], ['holds the', 'rocket launcher?'],
         ['has rockets?'], ['health ≥ 50?'], ['no quad', 'damage running?']]
ys = [d0 + 124 + i * 100 for i in range(len(tests))]
fig.arrow([(CX, d0 + 42), (CX, ys[0] - 36 - 2)]); label(CX + 8, d0 + 60, 'no')
for i, (y, rows) in enumerate(zip(ys, tests)):
    fig.diamond(CX, y, 250, 72, rows)
    fig.arrow([(CX + 125, y), (BUS, y)], head=False)
    label(CX + 131, y - 8, 'no')
    if i + 1 < len(ys):
        fig.arrow([(CX, y + 36), (CX, ys[i + 1] - 36 - 2)])
        label(CX + 8, y + 54, 'yes')
zero = (RL, (ys[1] + ys[3]) / 2 - 30, RW, 60)
fig.box(*zero, 'data', ['goal_desire = 0'], bold_first=False)
fig.arrow([(BUS, ys[0]), (BUS, ys[-1])], head=False)
fig.arrow([(BUS, zero[1] + 30), (RL - 2, zero[1] + 30)])
alone = (CX - 150, ys[-1] + 76, 300, 60)
fig.arrow([(CX, ys[-1] + 36), (CX, alone[1] - 2)]); label(CX + 8, ys[-1] + 56, 'yes')
fig.box(*alone, 'data', ['goal_desire =', 'enemy\'s .desire_armor2 alone'], bold_first=False)
fig.write(sys.argv[1])
