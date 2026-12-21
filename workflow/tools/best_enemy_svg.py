# Generates static/figures/f15_best_enemy.svg (Chapter 3, BestEnemy).
# Usage: python3 workflow/tools/best_enemy_svg.py static/figures/f15_best_enemy.svg
# A flow over the client list. Every test and assignment is checked against
# the stored botai.qc and botimp.qc before the figure is written. The test
# test_enemy != enemy_ (line 130) is left out because it is always true
# (Chapter 3, §3.3); the caption says so.
import sys
import figkit as k

B = 'botai.qc'
k.source(B, 110, 'predict_time = best_score = 10000000;')
k.source(B, 112, 'test_enemy = first_client;')
k.source(B, 115, 'if (realteam_ != test_enemy.realteam)')
k.source(B, 117, 'to_marker = test_enemy.touch_marker;')
k.source(B, 118, 'if (to_marker)')
k.source(B, 120, 'from_marker = touch_marker_;')
k.source(B, 123, 'if (traveltime > 5)')
k.source(B, 124, 'enemy_score = 5 + random();')
k.source(B, 126, 'enemy_score = traveltime;')
k.source(B, 130, 'if (test_enemy != enemy_)')
k.source(B, 132, "traceline(origin_ + '0 0 22', test_enemy.origin + '0 0 22', TRUE, self);")
k.source(B, 133, 'if (trace_fraction != 1)')
k.source(B, 135, 'from_marker = test_enemy.touch_marker;')
k.source(B, 136, 'touch_marker_.zone_marker();')
k.source(B, 139, 'traveltime = 5 + random();')
k.source(B, 142, 'enemy_score = enemy_score + traveltime;')
k.source(B, 146, 'if (enemy_score < best_score)')
k.source(B, 149, 'enemy_ = test_enemy;')
k.source(B, 154, 'test_enemy = test_enemy.next;')
k.source(B, 157, 'self.visible_object_time = 0;')
k.source(B, 158, 'self.enemy_time = time + 1;')
k.source(B, 159, 'self.enemy = enemy_;')
k.source(B, 161, 'self.enemy_dist = predict_time * half_sv_maxspeed;')
k.source(B, 163, 'self.enemy_dist = 600;')
k.source('botimp.qc', 553, 'half_sv_maxspeed = sv_maxspeed * 0.5;')
if k.lineage('BestEnemy') != 'field':
    k.fail('BestEnemy is drawn as Field\'s code')

fig = k.Figure(720, 828, 'BestEnemy: scoring every player on another team',
               'Flow chart over the list of players, from first_client along .next. A player on '
               'the same team, or with no waypoint, is passed over. Otherwise its score starts '
               'as the route time from the bot\'s waypoint to the player\'s, with any time over '
               '5 seconds replaced by 5 plus a random number below 1. If the line from 22 units '
               'above the bot\'s origin to 22 units above the player\'s is blocked, the route '
               'time back, capped the same way, is added. A score lower than the best so far '
               'makes the player the choice. After the last player the bot\'s .enemy is the '
               'choice, .enemy_time is one second ahead, the sighting memory is cleared and '
               '.enemy_dist is the smallest route time seen times half sv_maxspeed, or 600 '
               'with no enemy. BestEnemy is Field\'s code.')

CX = 222                 # main column
SL, SW = 440, 252        # side boxes
BUS = 706                # 'next player' bus on the right
LOOP = 28                # exit line on the left


def label(x, y, s):
    fig.text(x, y, s, 15, 'bold', 'start')


fig.add('<g transform="translate(0 10)">')
d0 = 64; fig.diamond(CX, d0, 280, 76, ['another player?', 'first_client, then .next'])
d1 = 178; fig.diamond(CX, d1, 250, 76, ['on another team?', '.realteam differs'])
d2 = 292; fig.diamond(CX, d2, 270, 80, ['has a waypoint?', '.touch_marker set'])
b1 = (CX - 165, 362, 330, 60)
fig.box(*b1, 'field', ['score = route time to it', 'over 5 s: 5 + random()'], bold_first=False)
d3 = 494; fig.diamond(CX, d3, 250, 80, ['line eye to eye', 'blocked?'])
b2 = (SL, d3 - 30, SW, 60)
fig.box(*b2, 'field', ['add route time back', 'with the same cap'], bold_first=False)
d4 = 626; fig.diamond(CX, d4, 250, 80, ['score below', 'the best so far?'])
b3 = (SL, d4 - 30, SW, 60)
fig.box(*b3, 'field', ['this player is', 'the choice so far'], bold_first=False)
res = (LOOP + 36, 724, 692 - LOOP - 36, 76)
fig.box(*res, 'data', ['.enemy = the choice;  .enemy_time = time + 1;  memory cleared',
                        '.enemy_dist = smallest route time × sv_maxspeed / 2,',
                        'or 600 units with no enemy'], bold_first=False)

fig.arrow([(CX, d0 + 38), (CX, d1 - 38 - 2)]); label(CX + 8, d0 + 56, 'yes')
fig.arrow([(CX - 140, d0), (LOOP, d0), (LOOP, res[1] + 38), (res[0] - 2, res[1] + 38)])
label(CX - 168, d0 - 8, 'no')
fig.arrow([(CX + 125, d1), (BUS, d1)], head=False); label(CX + 131, d1 - 8, 'no')
fig.arrow([(CX + 135, d2), (BUS, d2)], head=False); label(CX + 141, d2 - 8, 'no')
fig.arrow([(CX, d1 + 38), (CX, d2 - 40 - 2)]); label(CX + 8, d1 + 56, 'yes')
fig.arrow([(CX, d2 + 40), (CX, b1[1] - 2)]); label(CX + 8, d2 + 56, 'yes')
fig.arrow([(CX, b1[1] + b1[3]), (CX, d3 - 40 - 2)])
fig.arrow([(CX + 125, d3), (SL - 2, d3)]); label(CX + 131, d3 - 8, 'yes')
fig.arrow([(SL + SW / 2, b2[1] + b2[3]), (SL + SW / 2, 566), (CX + 2, 566)])
fig.arrow([(CX, d3 + 40), (CX, d4 - 40 - 2)]); label(CX + 8, d3 + 58, 'no')
fig.arrow([(CX + 125, d4), (SL - 2, d4)]); label(CX + 131, d4 - 8, 'yes')
fig.arrow([(SL + SW, d4), (BUS, d4)], head=False)
fig.arrow([(CX, d4 + 40), (CX, 694), (BUS, 694)], head=False); label(CX + 8, d4 + 58, 'no')
fig.arrow([(BUS, 694), (BUS, 22), (CX, 22), (CX, d0 - 38 - 2)])
fig.text(BUS - 8, 40, 'next player', 15, 'normal', 'end', k.SOFT)
fig.add('</g>')
fig.write(sys.argv[1])
