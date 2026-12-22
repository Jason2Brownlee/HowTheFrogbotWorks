from figkit import *
P=ROOT/'static/figures'
for n,s in [(40,'JUMP_LEDGE'),(57,'button2'),(63,'else if'),(98,'waterlevel'),(104,'!hor_speed'),(124,'FallSpot'),(144,'FALL_LAND'),(149,'new_fall > fall'),(155,'CanJumpOver'),(158,'CanJumpOver'),(165,'AvoidEdge'),(179,'RunAlongEdge')]:
    source('botthink.qc',n,s)
for c in ['FallSpot','CanJumpOver','AvoidEdge','RunAlongEdge']: calls('AvoidHazards',c)
f=Figure(720,810,'Grounded hazard decisions','Grounded overview; wall handling precedes floor probes. Each worse-floor test compares with the current spot.')
f.box(200,24,320,52,lineage('AvoidHazards'),['AvoidHazards(): predict from velocity'])
f.arrow([(360,76),(360,100)])
f.diamond(360,160,350,120,['Ledge jump ready?','JUMP_LEDGE, hold expired,','rise > 18 and within apex'])
f.arrow([(535,160),(565,160)]); f.text(550,148,'yes',14); f.box(565,130,125,60,'data',['Press jump','return'])
f.arrow([(360,220),(360,250)]); f.text(376,240,'no',14,'normal','start')
f.box(155,250,410,75,'field',['If no JUMP_LEDGE: wall handling','may change key; clip predicted velocity','water jump may return'])
f.arrow([(360,325),(360,350)])
f.diamond(360,398,300,96,['In water or','no horizontal speed?']); f.arrow([(510,398),(565,398)]); f.text(537,386,'yes',14); f.text(575,403,'return',16,anchor='start')
f.arrow([(360,446),(360,475)]); f.text(376,466,'no',14,anchor='start')
f.diamond(360,527,330,104,['16 ahead: fall or lava?'])
f.arrow([(195,527),(110,527),(110,626)]); f.text(145,515,'yes',14)
f.box(28,626,320,100,'field',['If no worse: return','If hold expired: CanJumpOver()','Run-off safe: return; jump safe: jump','Otherwise AvoidEdge(); return'])
f.arrow([(525,527),(610,527),(610,555),(525,555),(525,579)]); f.text(567,515,'no',14)
f.diamond(525,637,330,116,['32 ahead: fall or lava','and worse than here?']); f.arrow([(525,695),(525,738)]); f.text(541,723,'yes',14,anchor='start'); f.box(400,738,250,44,'field',['RunAlongEdge()']); f.arrow([(690,637),(704,637),(704,715)]); f.text(696,734,'return',14,anchor='end'); f.text(688,622,'no',14)
f.write(P/'f39_hazard_flow.svg')
# Exact ideal samples, not collision-corrected trajectories.
source('botutil.qc',345,'CanJumpOver'); source('botutil.qc',352,'12800')
f=Figure(720,390,'Ideal flight samples','At 320 units per second, gravity 800, jump speed 270; points at 32 unit intervals.')
x=lambda d: 90+2.15*d
y=lambda z: 200-1.85*z
for z in [-36,0,45.6]:
 f.add(f'<path d="M90 {y(z)} H675" stroke="{GUIDE}"/>'); f.text(80,y(z)+5,f'{z:g}',15,anchor='end')
f.add(f'<path d="M90 65 V330 H675" stroke="{INK}" fill="none"/>')
f.text(30,35,'Height relative to origin (units)',16,anchor='start')
for d in range(0,257,32):
 f.text(x(d),350,str(d),14)
f.text(380,376,'Horizontal distance (units)',16)
for speed,limit,dash in [(0,128,'9 6'),(270,256,'')]:
 pts=[(x(d),y(speed*d/320-400*(d/320)**2)) for d in range(0,limit+1)]
 f.add('<polyline points="'+' '.join(f'{a:.2f},{b:.2f}' for a,b in pts)+f'" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="{dash}"/>')
 for d in range(32,limit+1,32):
  f.add(f'<circle cx="{x(d)}" cy="{y(speed*d/320-400*(d/320)**2)}" r="4.5" fill="{INK}"/>')
f.text(380,75,'Jump: solid',16); f.text(175,290,'Run off: dashed',16); f.text(480,y(-36)-8,'fallheight',15)
f.write(P/'f40_flight_samples.svg')
