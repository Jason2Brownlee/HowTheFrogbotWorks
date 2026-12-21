# Generates static/figures/legend_diagram_vocabulary.svg. Usage: python3 workflow/tools/legend_svg.py static/figures/legend_diagram_vocabulary.svg
import sys
INK='#182532'; FIELD='#087F83'; FIELD_T='#E0F0F0'; ID='#52677A'; DATA='#B75A1B'; DATA_T='#F8EAE0'
GRAY='#9CA8B3'; GUIDE='#E4E9ED'; FONT='Arial, Helvetica, sans-serif'
W=720; L=28; SW=200; TX=252
out=[]; a=out.append
def text(x,y,s,size=16,weight='normal',fill=INK,anchor='start',style=''):
    a(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{style}>{s}</text>')
def desc(y,name,detail):
    text(TX,y+18,name,16,'bold'); text(TX,y+39,detail,15)
y=0
def header(yy,s):
    text(L,yy,s,17,'bold')
    a(f'<line x1="{L}" y1="{yy+9}" x2="{W-L}" y2="{yy+9}" stroke="{GUIDE}" stroke-width="1"/>')
rows=[]
# --- Panel A
y=40; header(y,'Code figures: call graphs, flows and timelines')
y+=24; RH=62
# Field's code
a(f'<rect x="{L}" y="{y}" width="{SW}" height="44" rx="10" fill="{FIELD_T}" stroke="{FIELD}" stroke-width="2.5"/>')
text(L+SW/2,y+28,'FrameAI()',16,anchor='middle'); desc(y,"Field's code","Rounded box, teal outline, tinted fill")
y+=RH
a(f'<rect x="{L}" y="{y}" width="{SW}" height="44" rx="10" fill="#FFFFFF" stroke="{ID}" stroke-width="2.5"/>')
text(L+SW/2,y+28,'crandom()',16,anchor='middle'); desc(y,"id's code, unchanged","Rounded box, slate outline, white fill")
y+=RH
a(f'<rect x="{L}" y="{y}" width="{SW}" height="44" rx="10" fill="#FFFFFF" stroke="{ID}" stroke-width="2.5" stroke-dasharray="7 5"/>')
text(L+SW/2,y+28,'door_killed()',16,anchor='middle'); desc(y,"id's code as modified by Field","Rounded box, slate dashed outline, white fill")
y+=RH
a(f'<rect x="{L}" y="{y}" width="{SW}" height="44" fill="{GUIDE}" stroke="{INK}" stroke-width="1"/>')
a(f'<rect x="{L}" y="{y}" width="{SW}" height="6" fill="{INK}"/>')
text(L+SW/2,y+31,'traceline (builtin)',16,anchor='middle'); desc(y,"Engine boundary","Square box, heavy top rule: builtin or engine step")
y+=RH
a(f'<rect x="{L}" y="{y}" width="{SW}" height="44" fill="{DATA_T}" stroke="{DATA}" stroke-width="2.5"/>')
text(L+SW/2,y+28,'.path_state',16,anchor='middle'); desc(y,"Data or state","Square box, orange: field, global or waypoint record")
y+=RH
cx=L+SW/2; cy=y+26
a(f'<polygon points="{cx},{cy-26} {cx+86},{cy} {cx},{cy+26} {cx-86},{cy}" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
text(cx,cy+6,'on ground?',16,anchor='middle'); desc(y,"Decision","Diamond; branches leave labeled yes and no")
y+=RH
a(f'<rect x="{L}" y="{y}" width="{SW}" height="44" rx="10" fill="#FFFFFF" stroke="{GRAY}" stroke-width="2" stroke-dasharray="3 4"/>')
text(L+SW/2,y+28,'BestLook() · 0.13: gone',16,fill='#5F6B76',anchor='middle'); desc(y,"Not used, removed or 0.13 only","Gray dotted outline, always with a text label")
y+=RH
a(f'<line x1="{L}" y1="{y+22}" x2="{L+SW-4}" y2="{y+22}" stroke="{INK}" stroke-width="2" marker-end="url(#ah-ink)"/>')
desc(y,"Call or control flow","Solid ink arrow, from caller to callee")
y+=RH
a(f'<line x1="{L}" y1="{y+22}" x2="{L+SW-4}" y2="{y+22}" stroke="{DATA}" stroke-width="2" stroke-dasharray="8 5" marker-end="url(#ah-data)"/>')
desc(y,"Data read or write","Dashed orange arrow, toward the reader of the value")
y+=RH+10
# --- Panel B and C
header(y,'Map views')
text(392,y,'State diagrams',17,'bold')
y+=34; top=y
# zone background
a(f'<rect x="{L+105}" y="{y}" width="231" height="110" rx="0" fill="{GUIDE}"/>')
text(L+326,y+22,'zone 12',15,fill='#3B4C5C',anchor='end')
# markers
pts={'m121':(L+40,y+140),'m57':(L+150,y+70),'m122':(L+300,y+70),'m112':(L+130,y+160)}
def mk(n,lx,ly,anchor='middle'):
    x,yy=pts[n]; a(f'<circle cx="{x}" cy="{yy}" r="7" fill="{DATA}"/>'); text(x+lx,yy+ly,n,15,anchor=anchor)
# chosen link m121->m57
x1,y1=pts['m121']; x2,y2=pts['m57']
a(f'<line x1="{x1+6}" y1="{y1-6}" x2="{x2-9}" y2="{y2+8}" stroke="{INK}" stroke-width="4" marker-end="url(#ah-ink)"/>')
# ordinary link m57->m122
x1,y1=pts['m57']; x2,y2=pts['m122']
a(f'<line x1="{x1+9}" y1="{y1}" x2="{x2-12}" y2="{y2}" stroke="{INK}" stroke-width="1.5" marker-end="url(#ah-ink)"/>')
# rejected link m121->m112
x1,y1=pts['m121']; x2,y2=pts['m112']
a(f'<line x1="{x1+8}" y1="{y1+3}" x2="{x2-12}" y2="{y2-2}" stroke="{GRAY}" stroke-width="2" stroke-dasharray="6 4"/>')
mx,my=(x1+x2)/2+2,(y1+y2)/2+2
a(f'<path d="M{mx-6},{my-6} L{mx+6},{my+6} M{mx-6},{my+6} L{mx+6},{my-6}" stroke="#5F6B76" stroke-width="2"/>')
for n,lx,ly,an in [('m121',-4,-14,'end'),('m57',0,-14,'middle'),('m122',0,-14,'middle'),('m112',14,5,'start')]:
    mk(n,lx,ly,an)
# tag on chosen link
text(L+60,y+92,'JUMP_LEDGE',14,fill=DATA,weight='bold',anchor='middle')
text(L+228,y+95,'HIGH_ENOUGH',14,fill=DATA,weight='bold',anchor='middle')
# map key below
y2k=top+190
items=[('circle','Marker (waypoint): orange dot, m number'),('heavy','Link the bot chose: heavy ink arrow'),('thin','Other link: thin ink arrow'),('rej','Link refused this time: gray dashed, crossed'),('tag','Description bit: orange caps beside its link'),('zone','Zone: light gray ground with its label')]
for i,(k,s) in enumerate(items):
    yy=y2k+i*26
    if k=='circle': a(f'<circle cx="{L+14}" cy="{yy}" r="6" fill="{DATA}"/>')
    elif k=='heavy': a(f'<line x1="{L}" y1="{yy}" x2="{L+28}" y2="{yy}" stroke="{INK}" stroke-width="4"/>')
    elif k=='thin': a(f'<line x1="{L}" y1="{yy}" x2="{L+28}" y2="{yy}" stroke="{INK}" stroke-width="1.5"/>')
    elif k=='rej': a(f'<line x1="{L}" y1="{yy}" x2="{L+28}" y2="{yy}" stroke="{GRAY}" stroke-width="2" stroke-dasharray="6 4"/>')
    elif k=='tag': text(L+14,yy+5,'BIT',13,fill=DATA,weight='bold',anchor='middle')
    elif k=='zone': a(f'<rect x="{L}" y="{yy-8}" width="28" height="16" fill="{GUIDE}"/>')
    text(L+40,yy+5,s,15)
# state diagram panel C (right column)
X0=392
a(f'<rect x="{X0}" y="{top+10}" width="120" height="44" rx="10" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
text(X0+60,top+38,'alive',16,anchor='middle')
a(f'<rect x="{X0+180}" y="{top+10}" width="120" height="44" rx="10" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
text(X0+240,top+38,'dead',16,anchor='middle')
a(f'<line x1="{X0+122}" y1="{top+24}" x2="{X0+174}" y2="{top+24}" stroke="{INK}" stroke-width="2" marker-end="url(#ah-ink)"/>')
text(X0+150,top+4,'killed',15,anchor='middle')
a(f'<path d="M{X0+180},{top+44} C{X0+160},{top+80} {X0+140},{top+80} {X0+124},{top+48}" fill="none" stroke="{INK}" stroke-width="2" marker-end="url(#ah-ink)"/>')
text(X0+150,top+92,'respawn()',15,anchor='middle')
text(X0,top+130,'State: rounded box, ink outline,',15)
text(X0,top+150,'white fill. Transition: ink arrow',15)
text(X0,top+170,'labeled with its event or function.',15)
text(X0,top+196,'Group of states: light gray ground',15)
text(X0,top+216,'with its label.',15)
text(X0,top+252,'Lineage colors appear only in',15)
text(X0,top+272,'code figures; map views, perception',15)
text(X0,top+292,'views and state diagrams use ink,',15)
text(X0,top+312,'orange and gray.',15)
# --- Panel D: perception views (added by reader_03, 20 December 2026)
y=int(y2k+5*26+34)
header(y,'Perception views')
y+=30; ptop=y
bx,by=L+62,ptop+96
a(f'<clipPath id="pv"><rect x="{L}" y="{ptop}" width="200" height="192"/></clipPath>')
a(f'<polygon clip-path="url(#pv)" points="{bx},{by} {bx+120},{by-208} {bx+120},{by+208}" fill="{GUIDE}"/>')
for ry in (-208,208): a(f'<line clip-path="url(#pv)" x1="{bx}" y1="{by}" x2="{bx+120}" y2="{by+ry}" stroke="{INK}" stroke-width="1"/>')
a(f'<path d="M{bx-17.1},{by+47} A50 50 0 0 1 {bx-17.1},{by-47}" fill="none" stroke="{INK}" stroke-width="1" stroke-dasharray="5 4"/>')
a(f'<line x1="{bx+75}" y1="{by-62}" x2="{bx+75}" y2="{by-8}" stroke="{INK}" stroke-width="6"/>')
a(f'<line x1="{bx+12}" y1="{by+4}" x2="{bx+101}" y2="{by+36}" stroke="{INK}" stroke-width="1.5"/>')
a(f'<line x1="{bx+11}" y1="{by-4}" x2="{bx+109}" y2="{by-41}" stroke="{GRAY}" stroke-width="2" stroke-dasharray="6 4"/>')
cxx,cyy=bx+75,by-28
a(f'<path d="M{cxx-6},{cyy-6} L{cxx+6},{cyy+6} M{cxx-6},{cyy+6} L{cxx+6},{cyy-6}" stroke="#5F6B76" stroke-width="2"/>')
a(f'<circle cx="{bx+110}" cy="{by+40}" r="9" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
text(bx+110,by+45,'A',13,'bold',anchor='middle')
a(f'<circle cx="{bx+120}" cy="{by-45}" r="9" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
text(bx+120,by-40,'C',13,'bold',anchor='middle')
a(f'<circle cx="{bx}" cy="{by}" r="9" fill="{INK}"/>')
a(f'<line x1="{bx+10}" y1="{by}" x2="{bx+46}" y2="{by}" stroke="{INK}" stroke-width="2" marker-end="url(#ah-ink)"/>')
pitems=['The bot: ink dot, its view direction an ink arrow','Another player: white circle with a letter',
'Field of view: light gray wedge between ink rays','Hearing range: thin dashed ink circle',
'Wall: heavy ink bar','Clear line of sight: thin ink line',
'Blocked line of sight: gray dashed, crossed','Drawn to one scale, with a scale bar']
for i,s2 in enumerate(pitems):
    text(TX,ptop+22+i*21,s2,15)
# --- Panel E: plots (added by reader_04, 21 December 2026, for Figure 4.7)
y=int(ptop+226)
header(y,'Plots')
y+=30; qtop=y
gx0,gy0,gx1,gy1=L+30,qtop+150,L+190,qtop+10
for i in range(5):
    xx=gx0+(gx1-gx0)*i/4; a(f'<line x1="{xx}" y1="{gy1}" x2="{xx}" y2="{gy0}" stroke="{GUIDE}" stroke-width="1"/>')
    yy=gy0-(gy0-gy1)*i/4; a(f'<line x1="{gx0}" y1="{yy}" x2="{gx1}" y2="{yy}" stroke="{GUIDE}" stroke-width="1"/>')
a(f'<polyline points="{gx0},{gy1} {gx0},{gy0} {gx1},{gy0}" fill="none" stroke="{INK}" stroke-width="1"/>')
a(f'<path d="M{gx0},{gy1+8} Q{gx0+30},{gy0-30} {gx1},{gy0-6}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
a(f'<path d="M{gx0},{gy1+60} Q{gx0+30},{gy0-10} {gx0+110},{gy0}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="9 6"/>')
a(f'<circle cx="{gx0+46}" cy="{gy0-62}" r="4.5" fill="{INK}"/>')
qitems=['Axes: thin ink lines with numbered ticks and units','Grid: light gray rules',
'Curves: ink, told apart by dash pattern, named in a key','Exact values: ink dots with their numbers',
'Exact formula or measurement: the caption says which']
for i,s2 in enumerate(qitems):
    text(TX,qtop+22+i*21,s2,15)
H=int(qtop+176)
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">',
'<title>Diagram vocabulary used in every figure of the book</title>',
"<desc>Legend. Code figures: Field's code is a teal rounded box with tinted fill; id's unchanged code a slate rounded box; id's code as modified by Field a slate dashed rounded box; the engine boundary a square gray box with a heavy top rule; data a square orange box; a decision a diamond; code that is unused or only in 0.13 a gray dotted box with a label; calls are solid ink arrows and data reads or writes dashed orange arrows. Map views: markers are orange dots, the chosen link a heavy ink arrow, other links thin ink arrows, a refused link gray, dashed and crossed, description bits orange capitals, zones light gray ground. State diagrams: states are white rounded boxes with ink outlines, transitions labeled ink arrows, and a group of states a light gray ground with its label. Perception views: the bot is an ink dot with an arrow for its view direction, another player a white circle with a letter, the field of view a light gray wedge between ink rays, the hearing range a thin dashed ink circle, a wall a heavy ink bar, a clear line of sight a thin ink line and a blocked one a gray dashed line with a cross; they are drawn to one scale. Plots: thin ink axes with numbered ticks and units, a light gray grid, ink curves told apart by dash pattern and named in a key, and exact values as ink dots with their numbers.</desc>",
'<defs>',
f'<marker id="ah-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>',
f'<marker id="ah-data" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{DATA}"/></marker>',
'</defs>',
f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>']+out+['</svg>']
open(sys.argv[1],'w').write('\n'.join(svg)+'\n')
print(H)
