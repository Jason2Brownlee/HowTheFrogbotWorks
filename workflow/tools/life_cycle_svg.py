# Generates static/figures/f04_bot_life_cycle.svg (Chapter 1, the bot life cycle).
# Usage: python3 workflow/tools/life_cycle_svg.py static/figures/f04_bot_life_cycle.svg
# A state diagram in the book's vocabulary. Every transition is checked against
# the stored 0.12c source or the function inventory before the figure is written.
import sys
import figkit as k

# pool entity -> added: AddBot takes a pool entity and connects it
k.source('botimp.qc', 812, 'EntityAt(first_frogbot, maxplayers - numberofbots)')
k.calls('AddBot', 'ClientConnect_apply')
k.calls('ClientConnect_apply', 'Add_client')
k.calls('AddBot', 'SetAttribs')
# added -> alive, unaware: PutClientInServer clears .state (AWARE_SURROUNDINGS)
k.calls('AddBot', 'PutClientInServer')
k.source('client.qc', 638, 'self.state = 0;')
k.source('client.qc', 650, 'self.th_die = PlayerDie;')
# alive, unaware -> alive, aware: the first think sets the flag
k.source('botai.qc', 2200, 'self.state = self.state | AWARE_SURROUNDINGS;')
# alive -> dying: T_Damage calls .th_die, which is PlayerDie; PlayerDie sets DEAD_DYING
k.calls('PlayerDie', 'ResetItems')
k.source('player.qc', 600, 'self.deadflag = DEAD_DYING;')
# dying -> dead: PlayerDead sets DEAD_DEAD at the end of the death frames
# (player_diea11 and the others) or one second after GibPlayer
k.source('player.qc', 511, 'self.deadflag = DEAD_DEAD;')
k.source('player.qc', 663, 'PlayerDead();')
# dead -> alive, unaware: FrameAI's third pass runs PlayerDeathThink, which
# waits for all buttons up, then any button down, and calls respawn
k.source('botai.qc', 2337, 'if (self.deadflag >= DEAD_DEAD)')
k.source('botai.qc', 2338, 'PlayerDeathThink ();')
k.source('client.qc', 803, 'respawn();')
k.calls('respawn', 'CopyToBodyQue')
k.calls('respawn', 'PutClientInServer')
# alive -> alive, unaware: impulse 11 runs ClientKill, which respawns at once
k.calls('PlayerPostThink_apply', 'ClientKill')
k.calls('ClientKill', 'respawn')
# any state on the list -> pool entity: RemoveBot, through ClientDisconnect,
# which takes the entity off every list
k.calls('RemoveBot', 'ClientDisconnect')
k.calls('ClientDisconnect', 'RemoveFromAllLists')

fig = k.Figure(720, 582, 'The life cycle of a Frogbot entity',
               'State diagram. A pool entity becomes an added bot when AddBot takes it '
               'with EntityAt and runs ClientConnect_apply and SetAttribs. '
               'PutClientInServer clears its state, so it is alive and unaware. Its first '
               'think sets AWARE_SURROUNDINGS, making it alive and aware. When killed, '
               'PlayerDie makes it dying; PlayerDead makes it dead. PlayerDeathThink waits '
               'for its buttons to be released and pressed again and calls respawn, which '
               'returns it to alive and unaware. ClientKill, on impulse 11, respawns an '
               'alive bot at once. From any state on the client list, RemoveBot returns it '
               'to the pool through ClientDisconnect.')

SW, SH = 200, 52
C1, C2 = 56, 464
POOL_Y, ADD_Y, ALIVE_Y, DEAD_Y = 28, 190, 318, 486
GROUND_T = 146

fig.ground(28, GROUND_T, 664, 582 - GROUND_T - 20)
fig.text(676, GROUND_T + 26, 'on the client list', 15, 'bold', 'end', k.SOFT)


def state(x, y, label):
    fig.box(x, y, SW, SH, 'state', [label], bold_first=False)
    return dict(l=x, r=x + SW, t=y, b=y + SH, cx=x + SW / 2, cy=y + SH / 2)


pool = state(C1, POOL_Y, 'pool entity')
added = state(C1, ADD_Y, 'added')
unaware = state(C1, ALIVE_Y, 'alive, unaware')
aware = state(C2, ALIVE_Y, 'alive, aware')
dead = state(C1, DEAD_Y, 'dead')
dying = state(C2, DEAD_Y, 'dying')

# pool -> added
x = pool['cx']
fig.arrow([(x, pool['b']), (x, added['t'] - 2)])
fig.lines(x + 12, 102, ['AddBot(): EntityAt(),', 'ClientConnect_apply(),', 'SetAttribs()'],
          15, 'start', 'bold')
# added -> unaware
fig.arrow([(added['cx'], added['b']), (unaware['cx'], unaware['t'] - 2)])
fig.lines(added['cx'] + 12, 266, ['PutClientInServer():', '.state = 0'], 15, 'start', 'bold')
# unaware -> aware (upper) and aware -> unaware (lower)
up, low = unaware['cy'] - 12, unaware['cy'] + 12
fig.arrow([(unaware['r'], up), (aware['l'] - 2, up)])
fig.lines(376, 294, ['first think sets', 'AWARE_SURROUNDINGS'], 15, 'middle', 'bold')
fig.arrow([(aware['l'], low), (unaware['r'] + 2, low)])
fig.lines(360, 374, ['ClientKill(), impulse 11:', 'respawn()'], 15, 'middle', 'bold')
# aware -> dying
fig.arrow([(aware['cx'], aware['b']), (dying['cx'], dying['t'] - 2)])
fig.lines(aware['cx'] + 12, 414, ['killed:', 'PlayerDie()'], 15, 'start', 'bold')
# dying -> dead
fig.arrow([(dying['l'], dying['cy']), (dead['r'] + 2, dead['cy'])])
fig.lines(360, dead['cy'] - 26, ['PlayerDead()'], 15, 'middle', 'bold')
fig.lines(360, dead['cy'] + 24, ['deadflag DEAD_DEAD'], 15, 'middle')
# dead -> unaware
x = dead['cx'] - 40
fig.arrow([(x, dead['t']), (x, unaware['b'] + 2)])
fig.lines(x + 10, 406, ['PlayerDeathThink():', 'buttons up, then one', 'down: respawn()'],
          15, 'start', 'bold')
# any state on the list -> pool
fig.arrow([(420, GROUND_T), (420, pool['cy']), (pool['r'] + 2, pool['cy'])])
fig.lines(432, 50, ['RemoveBot(), newest first,', 'through ClientDisconnect()'], 15,
          'start', 'bold')

fig.write(sys.argv[1])
