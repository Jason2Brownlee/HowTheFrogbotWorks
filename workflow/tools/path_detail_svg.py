import sys
import figkit as k
B='botai.qc'
lines=(k.SRC/B).read_text(encoding='latin-1').splitlines()
def check(a,b,s):
    for i in range(a-1,b):
        if s in lines[i]: k.source(B,i+1,s); return
    k.fail(s)
for s in ['test_marker = from_marker','marker_pos = from_marker.absmin','from_marker = from_marker.P0','from_marker.arrow_time','marker_pos - rocket_endpos','goalentity_marker.sub_arrival_time()','total_goal_time = path_time + traveltime','linked_marker_ = test_marker']:
    check(812,893,s)
f=k.Figure(720,390,'LOOKAHEAD separates target and scoring marker','The original target supplies the movement point and predicted rocket test; its P0 supplies alert and route time when LOOKAHEAD applies.',data=True)
f.box(230,30,260,58,'data',['Link target','test_marker, marker_pos'])
f.box(30,145,290,70,'field',['Keep original target','direction and predicted rocket'])
f.box(400,145,290,70,'field',['LOOKAHEAD, not goal','from_marker = from_marker.P0'])
f.data_arrow([(300,88),(300,113),(175,113),(175,143)])
f.data_arrow([(420,88),(420,113),(545,113),(545,143)])
f.box(400,270,290,70,'data',['.arrow_time; route time','total = path_time + traveltime'])
f.data_arrow([(545,215),(545,268)])
f.box(30,270,290,70,'data',['Winning target','linked_marker_ = test_marker'])
f.data_arrow([(175,215),(175,268)])
f.text(360,372,'The movement target does not advance to P0.',16)
f.write(sys.argv[1])
