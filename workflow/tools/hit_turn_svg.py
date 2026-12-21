# Generates static/figures/f19_hit_turn.svg (Chapter 3, the block of T_Damage
# that turns a victim toward its attacker).
# Usage: python3 workflow/tools/hit_turn_svg.py static/figures/f19_hit_turn.svg
# A flow of combat.qc 144-158, checked line by line against the stored source.
import sys
import figkit as k

C = 'combat.qc'
k.source(C, 144, 'if (targ.look_object.firepower < attacker.firepower)')
k.source(C, 146, 'targ.look_object = attacker;')
k.source(C, 147, 'if (attacker.realteam != targ.realteam)')
k.source(C, 149, 'if (targ.goalentity == targ.enemy)')
k.source(C, 150, 'targ.goal_refresh_time = 0;')
k.source(C, 151, 'targ.enemy_time = time + 1;')
k.source(C, 152, 'targ.enemy = attacker;')
k.source(C, 154, 'else if (attacker != targ)')
k.source(C, 156, 'targ.enemy_time = time + 2.5;')
k.source(C, 157, 'targ.friend = attacker;')
if k.lineage('T_Damage') != 'field':
    k.fail('T_Damage is drawn as Field\'s code')

fig = k.Figure(720, 486, 'T_Damage turns a victim toward its attacker',
               'Flow chart of one block of T_Damage, which runs for every player that takes '
               'damage. If the attacker\'s .firepower is not higher than that of the victim\'s '
               'look target, nothing changes. Otherwise the attacker becomes the look target. '
               'An attacker on another team also becomes the enemy, held for 1 second, and the '
               'goal is refreshed if the victim was hunting its old enemy. A teammate who is '
               'not the victim itself is recorded as .friend and holds the look for 2.5 '
               'seconds. If the attacker is the victim itself, as with its own rocket\'s '
               'splash, only the look target changes. T_Damage is Field\'s code.', data=True)

CX, RL, RW = 230, 446, 246


def label(x, y, s, anchor='start'):
    fig.text(x, y, s, 15, 'bold', anchor)


fig.text(28, 28, 'targ: the player hurt;  attacker: who hurt it', 15, 'normal', 'start', k.SOFT)
d1 = 92; fig.diamond(CX, d1, 340, 92, ['attacker\'s .firepower above', 'the look target\'s?'])
fig.arrow([(CX + 170, d1), (RL - 12, d1)]); label(CX + 176, d1 - 8, 'no')
fig.text(RL, d1 + 5, 'nothing changes', 15, 'normal', 'start', k.SOFT)
lk = (CX - 130, 172, 260, 48)
fig.box(*lk, 'data', ['.look_object = attacker'], bold_first=False)
fig.arrow([(CX, d1 + 46), (CX, lk[1] - 2)]); label(CX + 8, d1 + 62, 'yes')
d2 = 290; fig.diamond(CX, d2, 300, 84, ['on another team?', '.realteam differs'])
fig.arrow([(CX, lk[1] + lk[3]), (CX, d2 - 42 - 2)])
en = (RL, d2 - 46, RW, 92)
fig.box(*en, 'data', ['.enemy = attacker,', '.enemy_time = time + 1;', 'goal refreshed if the',
                      'goal was the old enemy'], bold_first=False)
fig.arrow([(CX + 150, d2), (RL - 2, d2)]); label(CX + 156, d2 - 8, 'yes')
d3 = 404; fig.diamond(CX, d3, 300, 84, ['attacker is not', 'the victim itself?'])
fig.arrow([(CX, d2 + 42), (CX, d3 - 42 - 2)]); label(CX + 8, d2 + 60, 'no')
fr = (RL, d3 - 30, RW, 60)
fig.box(*fr, 'data', ['.friend = attacker,', '.enemy_time = time + 2.5'], bold_first=False)
fig.arrow([(CX + 150, d3), (RL - 2, d3)]); label(CX + 156, d3 - 8, 'yes')
fig.text(CX, d3 + 62, 'no (its own splash): only the look target changed', 15, 'normal',
         'middle', k.SOFT)
fig.arrow([(CX, d3 + 42), (CX, d3 + 46)], head=False)
fig.write(sys.argv[1])
