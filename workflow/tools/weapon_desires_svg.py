# Generates static/figures/f24_weapon_desires.svg (Chapter 4, how UpdateWeapons
# derives the rocket, cell, launcher and lightning gun desires).
# Usage: python3 workflow/tools/weapon_desires_svg.py static/figures/f24_weapon_desires.svg
# A data-flow figure of botai.qc 716-737, the excerpt in §4.4: three inputs on
# the left, the desires they set, and the two desires derived from those. Every
# formula, floor and copy is checked against the stored source first.
import sys
import figkit as k

B = 'botai.qc'
k.source(B, 713, 'if (firepower_ > 100)')
k.source(B, 716, 'if (self.ammo_rockets >= 15)')
k.source(B, 717, 'self.desire_rockets = 5;')
k.source(B, 719, 'self.desire_rockets = 20 - self.ammo_rockets;')
k.source(B, 721, 'if (self.ammo_cells >= 37.5)')
k.source(B, 722, 'self.desire_cells = 2.5;')
k.source(B, 724, 'self.desire_cells = (50 - self.ammo_cells) * 0.2;')
k.source(B, 726, 'self.desire_rocketlauncher = 100 - firepower_;')
k.source(B, 728, 'if (self.desire_rocketlauncher < self.desire_rockets)')
k.source(B, 729, 'self.desire_rocketlauncher = self.desire_rockets;')
k.source(B, 731, 'if (self.desire_rocketlauncher >= self.desire_cells)')
k.source(B, 732, 'self.desire_lightning = self.desire_rocketlauncher;')
k.source(B, 734, 'self.desire_lightning = self.desire_cells;')
k.source(B, 736, 'if (items_ & IT_ROCKET_LAUNCHER)')
k.source(B, 737, 'self.desire_rockets = self.desire_grenadelauncher = self.desire_rocketlauncher;')
# the bonus is added only after the desires (785), so the rating here excludes it
k.source(B, 785, 'firepower_ = firepower_ + attackbonus;')
if k.lineage('UpdateWeapons') != 'field':
    k.fail('UpdateWeapons is drawn as Field\'s code')

fig = k.Figure(720, 392, 'UpdateWeapons: the rocket, cell, launcher and lightning gun desires',
               'Data-flow figure. The rockets carried set .desire_rockets to 20 minus the '
               'rockets, at least 5. The rating before the attack bonus sets '
               '.desire_rocketlauncher to 100 minus the rating, at least the rocket desire. The '
               'cells carried set .desire_cells to 50 minus the cells, times 0.2, at least 2.5. '
               '.desire_lightning is the larger of the launcher and cell desires. If the player '
               'holds the rocket launcher, .desire_rockets and .desire_grenadelauncher are set '
               'to the launcher desire. UpdateWeapons is Field\'s code.', data=True)

L1, W1 = 28, 134           # inputs
L2, W2 = 196, 248          # desires set from the inputs
L3, W3 = 500, 192          # desires derived from desires
H = 64
r = [40, 170, 300]
inputs = [['.ammo_rockets', 'rockets carried'], ['base rating', 'before the bonus'],
          ['.ammo_cells', 'cells carried']]
sets = [['.desire_rockets', '20 − rockets, at least 5'],
        ['.desire_rocketlauncher', '100 − base rating'],
        ['.desire_cells', '(50 − cells) × 0.2, at least 2.5']]
for y, a, b in zip(r, inputs, sets):
    fig.box(L1, y, W1, H, 'data', a, bold_first=False)
    fig.box(L2, y, W2, H, 'data', b, bold_first=False)
    fig.data_arrow([(L1 + W1, y + H / 2), (L2 - 2, y + H / 2)])
# the launcher desire is at least the rocket desire
cx2 = L2 + W2 / 2
fig.data_arrow([(cx2, r[0] + H), (cx2, r[1] - 2)])
fig.text(cx2 + 8, (r[0] + H + r[1]) / 2 + 5, 'at least', 15, 'normal', 'start')
# lightning gun: the larger of the launcher and cell desires
lt = ((r[1] + r[2]) / 2 + H / 2) - 32
fig.box(L3, lt, W3, H, 'data', ['.desire_lightning', 'the larger of the two'], bold_first=False)
fig.data_arrow([(L2 + W2, r[1] + H / 2 + 8), (L3 - 2, lt + 18)])
fig.data_arrow([(L2 + W2, r[2] + H / 2 - 8), (L3 - 2, lt + H - 18)])
# with the launcher held, rockets and the grenade launcher take its desire
cp = (L3, r[0] - 16, W3, 100)
fig.box(*cp, 'data', ['if the launcher is held:', '.desire_rockets and', '.desire_grenadelauncher',
                      '= launcher desire'], bold_first=False)
fig.data_arrow([(L2 + W2, r[1] + H / 2 - 8), (L3 - 2, cp[1] + cp[3] - 18)])
fig.write(sys.argv[1])
