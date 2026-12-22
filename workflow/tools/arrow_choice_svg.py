import sys, math
import figkit as k
for n,s in [(13,'v_forward * dir_move'),(20,'v_forward - (v_right * 0.875)'),(27,'v_forward + (v_right * 0.875)'),(34,'v_right * dir_move'),(41,'0 - test_right'),(51,'0 - test_forward'),(58,'0 - test_forward_right'),(65,'0 - test_forward_left')]:
    lines=(k.SRC/'botutil.qc').read_text(encoding='latin-1').splitlines()
    hit=next((i+1 for i in range(n-4,n+4) if s in lines[i]),None)
    if not hit:k.fail(s)
    k.source('botutil.qc',hit,s)
f=k.Figure(720,500,'Choosing an arrow','Illustrative horizontal desired direction 30 degrees right of forward; forward-right has the largest dot product.')
cx,cy=360,222
alpha=math.degrees(math.atan(.875))
for a,name in [(0,'FORWARD'),(alpha,'FORWARD_RIGHT'),(90,'RIGHT'),(180-alpha,'BACK_RIGHT'),(180,'BACK'),(180+alpha,'BACK_LEFT'),(270,'LEFT'),(360-alpha,'FORWARD_LEFT')]:
    r=math.radians(a); x=math.sin(r); y=-math.cos(r)
    f.arrow([(cx,cy),(cx+146*x,cy+146*y)])
    f.text(cx+185*x,cy+185*y+5,name,16)
# selected desired direction shown as a labeled data value, not a new arrow style
r=math.radians(30); x=cx+100*math.sin(r); y=cy-100*math.cos(r)
f.box(510,135,184,52,'data',['dir_move','30° right of forward'])

f.add(f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="{k.DATA}" stroke-width="2" stroke-dasharray="8 5"/>')
f.add(f'<circle cx="{x}" cy="{y}" r="5" fill="{k.DATA}"/>')
f.text(360,473,'Dot products: forward 0.866; forward-right 0.981; right 0.500.',16)
f.write(sys.argv[1])
