# Generates static/figures/f18_hearing.svg (Chapter 3, the sound wrapper and
# check_sound).
# Usage: python3 workflow/tools/hearing_svg.py static/figures/f18_hearing.svg
# Two parts: how a sound reaches check_sound (a call graph), and what
# check_sound does for each listener (a flow). Calls are checked against
# research/code_inventory.json and every value against the stored source.
import sys
import figkit as k

for a, b in [('sound', 'check_sound'), ('check_sound', 'Visible_360'),
             ('button_fire', 'check_sound'), ('multi_trigger', 'check_sound'),
             ('play_teleport', 'check_sound')]:
    k.calls(a, b)
B = 'botai.qc'
k.source('defs.qc', 1160, 'sound_apply = #8;')
k.source(B, 96, 'sound_apply(msg_entity, chan, samp, vol, atten);')
k.source(B, 97, 'enemy_ = msg_entity;')
k.source(B, 98, 'check_sound();')
k.source(B, 67, 'if (enemy_.client_)')
k.source(B, 70, 'self = first_client;')
k.source(B, 73, 'if (!(self.state & NOTARGET_ENEMY))')
k.source(B, 74, 'if (enemy_ == self.enemy)')
k.source(B, 75, 'if (enemy_ != self.look_object)')
k.source(B, 76, 'if (vlen(enemy_.origin - self.origin) < 1000)')
k.source(B, 79, 'if (Visible_360())')
k.source(B, 80, 'self.look_object = enemy_;')
k.source(B, 82, 'self = self.next;')
for f, line in [('buttons.qc', 45), ('triggers.qc', 28), ('triggers.qc', 234)]:
    k.source(f, line, 'enemy_ = self.enemy;')
    k.source(f, line + 1, 'check_sound();')
for name in ('sound', 'check_sound'):
    if k.lineage(name) != 'field':
        k.fail(f'{name} is drawn as Field\'s code')
for name in ('button_fire', 'multi_trigger', 'play_teleport'):
    if k.lineage(name) != 'idmod':
        k.fail(f'{name} is drawn as id\'s code as modified by Field')

fig = k.Figure(720, 762, 'Hearing: the sound wrapper and check_sound',
               'Code figure in two parts. Above: each of the 106 sound calls first sets '
               'msg_entity to the source. Field\'s sound plays the sound through the renamed '
               'builtin sound_apply, number 8, copies msg_entity into enemy_ and calls '
               'check_sound. button_fire, multi_trigger and play_teleport, id\'s code as '
               'modified by Field, also set enemy_ to the player who caused the sound and call '
               'check_sound again. Below: check_sound does nothing unless the source is a '
               'player. Otherwise, for each player on the list as listener, if the listener is '
               'not ignoring enemies, the source is already its enemy and not yet its look '
               'target, and the two are less than 1000 units apart, and Visible_360 succeeds, '
               'the listener\'s .look_object becomes the source.', data=True)

# --- part 1: the wiring
fig.lines(28, 62, ['each of 106 calls,', 'after msg_entity', '= source'], 15, 'start',
          'normal', k.SOFT, step=19)
snd = (196, 36, 236, 64)
fig.box(*snd, k.lineage('sound'), ['sound()', 'enemy_ = msg_entity'], bold_first=False)
app = (500, 36, 192, 64)
fig.box(*app, 'engine', ['sound_apply()', 'builtin #8: plays it'], bold_first=False)
chk = (500, 146, 192, 56)
fig.box(*chk, k.lineage('check_sound'), ['check_sound()'], bold_first=False)
ids = (28, 136, 300, 76)
fig.box(*ids, 'idmod', ['button_fire(), multi_trigger(),', 'play_teleport():',
                        'enemy_ = self.enemy'], bold_first=False)
fig.arrow([(158, 68), (snd[0] - 2, 68)])
fig.arrow([(snd[0] + snd[2], 68), (app[0] - 2, 68)])
fig.arrow([(380, snd[1] + snd[3]), (380, 160), (chk[0] - 2, 160)])
fig.arrow([(ids[0] + ids[2], 190), (chk[0] - 2, 190)])
fig.add(f'<line x1="28" y1="240" x2="692" y2="240" stroke="{k.GUIDE}" stroke-width="1"/>')
fig.text(28, 266, 'inside check_sound(): enemy_ is the source', 15, 'normal', 'start', k.SOFT)

# --- part 2: check_sound's loop
CX, RL, RW, BUS = 250, 470, 222, 708


def label(x, y, s, anchor='start'):
    fig.text(x, y, s, 15, 'bold', anchor)


d1 = 320; fig.diamond(CX, d1, 260, 76, ['source a player?', 'enemy_.client_'])
fig.arrow([(CX + 130, d1), (RL - 12, d1)]); label(CX + 136, d1 - 8, 'no')
fig.text(RL, d1 + 5, 'nothing to do', 15, 'normal', 'start', k.SOFT)
d2 = 486; fig.diamond(CX, d2, 400, 164, ['listener not ignoring enemies,',
                                          'source already its enemy',
                                          'and not its look target,',
                                          'under 1000 units apart?'])
fig.text(28, 376, 'each player on the list', 15, 'normal', 'start', k.SOFT)
fig.text(28, 395, 'as listener, from first_client', 15, 'normal', 'start', k.SOFT)
fig.arrow([(CX, d1 + 38), (CX, d2 - 82 - 2)]); label(CX - 8, d1 + 52, 'yes', 'end')
d3 = 646; fig.diamond(CX, d3, 240, 76, ['Visible_360()?'])
fig.arrow([(CX, d2 + 82), (CX, d3 - 38 - 2)]); label(CX + 8, d2 + 100, 'yes')
lk = (RL, d3 - 30, RW, 60)
fig.box(*lk, 'data', ['listener\'s .look_object', '= source'], bold_first=False)
fig.arrow([(CX + 120, d3), (RL - 2, d3)]); label(CX + 126, d3 - 8, 'yes')
# next listener: every other exit joins the bus on the right
fig.arrow([(CX + 200, d2), (BUS, d2)], head=False); label(CX + 206, d2 - 8, 'no')
fig.arrow([(CX, d3 + 38), (CX, 712), (BUS, 712)], head=False); label(CX + 8, d3 + 56, 'no')
fig.arrow([(RL + RW, d3), (BUS, d3)], head=False)
fig.arrow([(BUS, 712), (BUS, 384), (CX, 384), (CX, d2 - 82 - 2)])
fig.text(BUS - 8, 402, 'next listener: .next', 15, 'normal', 'end', k.SOFT)
fig.text(BUS - 8, 738, 'after the last listener, check_sound returns', 15, 'normal', 'end', k.SOFT)
fig.write(sys.argv[1])
