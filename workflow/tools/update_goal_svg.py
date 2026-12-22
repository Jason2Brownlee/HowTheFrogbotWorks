# Generates static/figures/f22_update_goal.svg (Chapter 4, UpdateGoal: the
# candidates and the two passes over them).
# Usage: python3 workflow/tools/update_goal_svg.py static/figures/f22_update_goal.svg
# A flow of UpdateGoal (botai.qc 303-540). Every test, call and assignment is
# checked against the stored source and the inventory before the figure is written.
import sys
import figkit as k

k.calls('UpdateGoal', 'EvalGoal')
k.calls('UpdateGoal', 'EvalGoal2')
B = 'botai.qc'
k.source(B, 305, 'self.goal_refresh_time = time + 2 + random();')
k.source(B, 317, 'if (enemy_touch_marker)')
k.source(B, 319, 'virtual_enemy = enemy_;')
k.source(B, 325, 'enemy_.desire();')
k.source(B, 326, 'if (enemy_desire > 0)')
k.source(B, 337, 'goal_score = enemy_desire * (lookahead_time_ - traveltime) / (traveltime + 5);')
k.source(B, 349, 'if (enemy_.enemy == self)')
k.source(B, 350, 'enemy_repel = enemy_desire;')
k.source(B, 354, 'virtual_enemy = dropper;')
k.source(B, 356, 'goal_entity = touch_marker_.G1_.virtual_goal;')
k.source(B, 357, 'EvalGoal();')
k.source(B, 402, 'goal_entity = touch_marker_.G24_.virtual_goal;')
k.source(B, 405, 'goal_entity = find(world, classname, "dynamic_item");')
k.source(B, 408, 'if (goal_entity.touch_marker)')
k.source(B, 409, 'EvalGoal();')
k.source(B, 413, 'if (best_goal)')
k.source(B, 416, 'best_goal.saved_goal_desire = 0;')
k.source(B, 424, 'if (enemy_desire > 0)')
k.source(B, 478, 'goal_entity = touch_marker_.G1_.virtual_goal;')
k.source(B, 479, 'EvalGoal2();')
k.source(B, 524, 'goal_entity = touch_marker_.G24_.virtual_goal;')
k.source(B, 531, 'EvalGoal2();')
k.source(B, 535, 'goalentity_ = self.goalentity = best_goal2;')
k.source(B, 536, 'self.goal_respawn_time = time + best_goal2.saved_respawn_time;')
k.source(B, 539, 'goalentity_ = self.goalentity = world;')
if k.lineage('UpdateGoal') != 'field':
    k.fail('UpdateGoal is drawn as Field\'s code')

fig = k.Figure(720, 742, 'UpdateGoal: the candidates and the two passes over them',
               'Flow chart. UpdateGoal first sets the next refresh 2 seconds plus a random '
               'fraction ahead. If the bot\'s enemy has a waypoint, its desire is found with its '
               'own desire function and becomes virtual_enemy: a positive desire is scored like '
               'an item with no wait, and a desire of zero or less becomes the repulsion if the '
               'enemy\'s own enemy is the bot. Without such an enemy, virtual_enemy is the '
               'dropper helper. EvalGoal then scores the stand-in of each goal number 1 to 24 '
               'from the bot\'s waypoint, and each dropped backpack that has a waypoint. If no '
               'goal scored, .goalentity becomes the world entity. Otherwise the best goal\'s '
               'saved desire is set to zero, the enemy is tested inline as a goal to fetch '
               'first, then EvalGoal2 tests every item candidate again, and the winner becomes '
               '.goalentity, with its wait as .goal_respawn_time. UpdateGoal is Field\'s code.',
               data=True)

CX = 236                 # main column
MW = 376                 # main box width
RL, RW = 468, 224        # right column
ML = CX - MW / 2


def label(x, y, s):
    fig.text(x, y, s, 15, 'bold', 'start')


top = (ML, 24, MW, 56)
fig.box(*top, 'field', ['UpdateGoal()', 'next refresh in 2 + random() s'], bold_first=True)
d1 = 156; fig.diamond(CX, d1, 270, 80, ['enemy has', 'a waypoint?'])
side1 = (RL, d1 - 26, RW, 52)
fig.box(*side1, 'data', ['virtual_enemy = dropper'], bold_first=False)
b1 = (ML, 236, MW, 82)
fig.box(*b1, 'field', ['virtual_enemy = enemy; desire for it:',
                       'desire > 0: score it, no wait',
                       'else, if it hunts the bot: repulsion'], bold_first=False)
b2 = (ML, 358, MW, 60)
fig.box(*b2, 'field', ['EvalGoal() on each goal number',
                       'touch_marker_.Gk_.virtual_goal, k = 1 … 24'], bold_first=False)
b3 = (ML, 444, MW, 60)
fig.box(*b3, 'field', ['EvalGoal() on each dropped backpack',
                       'dynamic_item with a waypoint'], bold_first=False)
d2 = 574; fig.diamond(CX, d2, 250, 76, ['a goal', 'scored?'])
side2 = (RL, d2 - 26, RW, 52)
fig.box(*side2, 'data', ['.goalentity = world'], bold_first=False)
b4 = (ML, 648, MW, 70)
fig.box(*b4, 'field', ['chaining: best goal\'s desire set 0,',
                       'enemy inline, then EvalGoal2() on',
                       'every candidate again'], bold_first=False)
res = (RL, b4[1] + 3, RW, 64)
fig.box(*res, 'data', ['.goalentity,', '.goal_respawn_time'], bold_first=False)

fig.arrow([(CX, top[1] + top[3]), (CX, d1 - 40 - 2)])
fig.arrow([(CX, d1 + 40), (CX, b1[1] - 2)]); label(CX + 8, d1 + 58, 'yes')
fig.arrow([(CX + 135, d1), (RL - 2, d1)]); label(CX + 141, d1 - 8, 'no')
# dropper joins the main column above the goal numbers
jy = b2[1] - 20
fig.arrow([(RL + RW / 2, side1[1] + side1[3]), (RL + RW / 2, jy), (CX + 2, jy)], head=False)
fig.arrow([(CX, b1[1] + b1[3]), (CX, b2[1] - 2)])
fig.arrow([(CX, b2[1] + b2[3]), (CX, b3[1] - 2)])
fig.arrow([(CX, b3[1] + b3[3]), (CX, d2 - 38 - 2)])
fig.arrow([(CX + 125, d2), (RL - 2, d2)]); label(CX + 131, d2 - 8, 'no')
fig.arrow([(CX, d2 + 38), (CX, b4[1] - 2)]); label(CX + 8, d2 + 56, 'yes')
fig.data_arrow([(ML + MW, res[1] + res[3] / 2), (RL - 2, res[1] + res[3] / 2)])
fig.write(sys.argv[1])
