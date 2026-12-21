# Generates static/figures/f21_goal_flow.svg (Chapter 4, how a bot prices and
# chooses its goal). Replaces the text sketch of §4.1 with the same eight nodes:
# four groups of Field's functions on the left and the four results they write
# on the right, each result read by the next group.
# Usage: python3 workflow/tools/goal_flow_svg.py static/figures/f21_goal_flow.svg
# Every call is checked against research/code_inventory.json, and every box
# label and formula against the stored 0.12c source, before the figure is written.
import sys
import figkit as k

for a, b in [('FrameAI', 'UpdateGoal'), ('FrameAI', 'UpdateWeapons'),
             ('UpdateGoal', 'EvalGoal'), ('UpdateGoal', 'EvalGoal2'),
             ('armor_touch', 'UpdateTotalDamage'), ('T_Damage', 'UpdateTotalDamage')]:
    k.calls(a, b)
B, I, C = 'botai.qc', 'items.qc', 'client.qc'
# row 1: UpdateTotalDamage and UpdateWeapons write the desires and ratings
k.source(B, 571, 'client.total_damage = min_first;')
k.source(B, 584, 'client.desire_armorInv = min_first - client.total_damage;')
k.source(B, 726, 'self.desire_rocketlauncher = 100 - firepower_;')
k.source(B, 793, 'self.firepower = firepower_;')
# a pickup sets UPDATE_WEAPONS, a shot DELAY_UPDATE_WEAPONS; the think updates
k.source(B, 1812, 'if (self.state & DELAY_UPDATE_WEAPONS)')
k.source(B, 1814, 'if (random() < 0.2)')
k.source(B, 1818, 'if (self.state & UPDATE_WEAPONS)')
k.source(B, 1819, 'UpdateWeapons();')
# row 2: the desire functions read the bot's and the enemy's .desire_* fields
k.source(B, 174, 'goal_entity.desire();')
k.source(B, 325, 'enemy_.desire();')
k.source(I, 391, 'goal_desire = (self.desire_armor2 + virtual_enemy.desire_armor2);')
k.source(C, 1522, 'enemy_desire = (self.total_damage * self.firepower - '
         'virtual_enemy.total_damage * virtual_enemy.firepower) * 0.01;')
# row 3: EvalGoal scores desire x (L - t) / (t + 5) and keeps the best
k.source(B, 226, 'goal_score = goal_desire * (lookahead_time_ - goal_time) / (goal_time + 5);')
k.source(B, 231, 'best_goal = goal_entity;')
# row 4: EvalGoal2 tries a goal within 5 s first; UpdateGoal writes .goalentity
k.source(B, 250, 'if (goal_time2 <= 5)')
k.source(B, 535, 'goalentity_ = self.goalentity = best_goal2;')
k.source(B, 305, 'self.goal_refresh_time = time + 2 + random();')
for name in ('UpdateTotalDamage', 'UpdateWeapons', 'goal_armor2', 'goal_client',
             'EvalGoal', 'EvalGoal2', 'UpdateGoal'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')

fig = k.Figure(720, 478, 'How a bot prices and chooses its goal',
               'Code figure with eight nodes in four rows. UpdateTotalDamage and UpdateWeapons, '
               'run at a pickup, a hit or a shot, write every player\'s .desire_* fields, '
               '.total_damage and .firepower. The desire functions goal_* and goal_client, one '
               'call per candidate, read those fields of the bot and of its enemy and write a '
               'desire, the bot\'s own plus the enemy\'s. EvalGoal reads the desire and scores '
               'it as desire times (L - t) / (t + 5), keeping the best goal. EvalGoal2 reads the '
               'best goal and asks whether a goal within 5 seconds should come first; the result '
               'is written to .goalentity. Rows two to four run inside UpdateGoal every 2 to 3 '
               'seconds. All of it is Field\'s code.', data=True)

FL, FW = 64, 270            # function column
DL, DW = 452, 240           # result column
H, STEP, TOP = 64, 116, 38  # box height, row pitch, first row


def row(i, frows, drows):
    y = TOP + i * STEP
    fig.box(FL, y, FW, H, 'field', frows, bold_first=False)
    fig.box(DL, y, DW, H, 'data', drows, bold_first=False)
    fig.data_arrow([(FL + FW, y + H / 2), (DL - 2, y + H / 2)])
    return y


ys = [row(0, ['UpdateTotalDamage(),', 'UpdateWeapons()'],
          ['.desire_*, .total_damage,', '.firepower of every player']),
      row(1, ['goal_*(), goal_client()', 'one call per candidate'],
          ['desire', 'own + enemy\'s']),
      row(2, ['EvalGoal()', 'desire × (L − t) / (t + 5)'],
          ['best goal', 'highest score']),
      row(3, ['EvalGoal2()', 'a goal within 5 s first?'],
          ['.goalentity', 'the bot\'s goal'])]
# each result is read by the next group: from the result's lower edge back to
# the next function box
for i in range(3):
    y0, y1 = ys[i] + H, ys[i + 1]
    mid = (y0 + y1) / 2
    fig.data_arrow([(DL + DW / 2, y0), (DL + DW / 2, mid), (FL + FW / 2, mid),
                    (FL + FW / 2, y1 - 2)])
# when each row runs
fig.text(FL, ys[0] - 12, 'at a pickup, a hit or a shot', 15, 'normal', 'start', k.SOFT)
# rows 2-4 run inside UpdateGoal: a 1-unit guide bracket on the left
gx, g0, g1 = 40, ys[1], ys[3] + H
fig.add(f'<polyline points="{FL - 6},{g0} {gx},{g0} {gx},{g1} {FL - 6},{g1}" fill="none" '
        f'stroke="{k.INK}" stroke-width="1"/>')
fig.add(f'<text x="{gx - 10}" y="{(g0 + g1) / 2}" font-size="15" fill="{k.SOFT}" '
        f'text-anchor="middle" transform="rotate(-90 {gx - 10} {(g0 + g1) / 2})">'
        'UpdateGoal(), every 2 to 3 s</text>')
fig.write(sys.argv[1])
