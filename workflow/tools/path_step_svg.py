import sys
import figkit as k
B='botai.qc'
for n,s in [(1917,'old_linked_marker != touch_marker_'),(1918,'frogbot_marker_touch()'),(903,'WAIT_GROUND'),(935,'return;'),(989,'EvalPath()'),(1045,'self.linked_marker = linked_marker_'),(1046,'self.path_state = new_path_state'),(1049,'time + 0.3'),(1051,'time + 5'),(1986,'BestArrowForDirection()'),(1994,'LocateMarker(origin_)')]:
    # check exact source tokens within the relevant local block
    lines=(k.SRC/B).read_text(encoding='latin-1').splitlines()
    hits=[i+1 for i in range(n-5,n+5) if s in lines[i]]
    if not hits:k.fail(f'{n}: {s}')
    k.source(B,hits[0],s)
f=k.Figure(720,620,'One path step','Four states with transitions for new touches, deferred choices, committing a link, key selection and recovery.')
f.box(210,30,300,64,'state',['Following a link'])
f.box(210,176,300,64,'state',['At a new marker'])
f.box(210,340,300,64,'state',['Link chosen'])
f.box(35,480,180,64,'state',['Lost'])
f.arrow([(360,94),(360,174)])
f.lines(375,119,['Think finds a','new touch marker'],16,'start')
f.arrow([(210,208),(80,208),(80,62),(208,62)])
f.lines(91,126,['WAIT_GROUND','in air, or','intermediate touch'],16,'start')
f.arrow([(360,240),(360,338)])
f.lines(375,263,['frogbot_marker_touch():','EvalPath() on stay, P0–P5'],16,'start')
f.arrow([(510,372),(686,372),(686,62),(512,62)])
f.lines(672,421,['Commit .linked_marker, .path_state','5 s or 0.3 s; door task; look target'],16,'end')
f.arrow([(210,46),(32,46),(32,512),(33,512)])
f.text(44,455,'Timer expires',16,'normal','start')
f.arrow([(125,544),(125,583),(706,583),(706,78),(512,78)])
f.text(360,572,'LocateMarker(); clear path state',16)
f.lines(360,462,['Each think while following: SetArrows, dodge,','BestArrowForDirection() → .arrow'],16)
f.write(sys.argv[1])
