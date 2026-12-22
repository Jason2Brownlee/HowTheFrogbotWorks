import sys
import figkit as k
B='botai.qc'
for n,s in [(1917,'old_linked_marker != touch_marker_'),(1918,'frogbot_marker_touch()'),(903,'WAIT_GROUND'),(935,'return;'),(989,'EvalPath()'),(1045,'self.linked_marker = linked_marker_'),(1046,'self.path_state = new_path_state'),(1049,'time + 0.3'),(1051,'time + 5'),(1986,'BestArrowForDirection()'),(1994,'LocateMarker(origin_)')]:
    # check exact source tokens within the relevant local block
    lines=(k.SRC/B).read_text(encoding='latin-1').splitlines()
    hits=[i+1 for i in range(n-5,n+5) if s in lines[i]]
    if not hits:k.fail(f'{n}: {s}')
    k.source(B,hits[0],s)
f=k.Figure(720,350,'One path step','State diagram with four states: following a link, at a new waypoint, link chosen and lost. '
 'Touching a new waypoint starts a step. A WAIT_GROUND link in the air, or a waypoint on the way, defers it. '
 'Otherwise a link is scored, chosen and committed. An expired timer leads through lost and LocateMarker back to following.')
f.box(40,36,200,88,'state',['Following a link'])
f.box(480,36,200,88,'state',['At a new waypoint'])
f.box(480,248,200,64,'state',['Link chosen'])
f.box(40,248,200,64,'state',['Lost'])
f.arrow([(240,54),(478,54)]); f.text(360,46,'touches a new waypoint',15)
f.arrow([(480,80),(242,80)])
f.lines(360,97,['in the air (WAIT_GROUND),','or only passing by'],15)
f.arrow([(580,124),(580,246)])
f.lines(572,166,['frogbot_marker_touch():','EvalPath() scores the links'],15,'end')
f.arrow([(480,280),(296,280),(296,110),(242,110)])
f.lines(306,232,['.linked_marker, .path_state','and a timer are set'],15,'start')
f.arrow([(66,124),(66,246)]); f.text(74,190,'timer expires',15,'normal','start')
f.arrow([(180,248),(180,126)]); f.text(188,190,'LocateMarker()',15,'normal','start')
f.write(sys.argv[1])
