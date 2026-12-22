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

# Side view of the two ground probes at the moment each first loses the floor (Chapter 8, C104).
for n,s in [(108,'self.origin_z - 36'),(122,"'0 0 18'"),(123,'16 / hor_speed'),(170,'16 / hor_speed')]: source('botthink.qc',n,s)
source('defs.qc',771,'VEC_HULL_MIN'); source('defs.qc',772,'VEC_HULL_MAX')
f=Figure(720,424,'The probe box at an edge, from the side','Two panels. Left: the bot is 16 units before the edge and the far probe, 32 units ahead, has just cleared it. Right: the bot is at the edge and the near probe, 16 units ahead, has just cleared it. Both probe boxes are lifted 18 units.',data=True)
s=2.6; top=280
def side(edge,left,before,ahead,title,note):
    f.text((left+left+324)/2,20,title,16,'bold'); f.text((left+left+324)/2,40,note,15)
    f.add(f'<path d="M{left},{top} H{edge} V402 H{left} z" fill="{GUIDE}"/>')
    f.add(f'<path d="M{left},{top} H{edge} V402" fill="none" stroke="{INK}" stroke-width="2"/>')
    bot=edge-before*s; probe=bot+ahead*s; base=top-18*s
    f.add(f'<rect x="{bot-16*s:g}" y="{top-56*s:g}" width="{32*s:g}" height="{56*s:g}" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    f.add(f'<rect x="{probe-16*s:g}" y="{base-56*s:g}" width="{32*s:g}" height="{56*s:g}" fill="none" stroke="{DATA}" stroke-width="2" stroke-dasharray="8 5"/>')
    f.add(f'<circle cx="{bot:g}" cy="{top-24*s:g}" r="4.5" fill="{INK}"/>'); f.add(f'<circle cx="{probe:g}" cy="{base-24*s:g}" r="4.5" fill="{DATA}"/>')
    f.add(f'<path d="M{bot:g},{top-24*s:g} V62 M{probe:g},{base-24*s:g} V62" stroke="{GRAY}" stroke-width="1" stroke-dasharray="4 3"/>')
    f.arrow([(bot,66),(probe,66)]); f.text(probe+8,71,f'{ahead} units ahead',15,anchor='start')
    x=probe+16*s+8
    f.add(f'<path d="M{x-6:g},{base:g} h12 M{x:g},{base:g} V{top} M{x-6:g},{top} h12" stroke="{INK}" stroke-width="1" fill="none"/>')
    f.text(x+8,(base+top)/2+5,'18 lift',15,anchor='start')
    f.arrow([(probe,base+4),(probe,top+36*s+20)])
    f.add(f'<path d="M{edge},{top+36*s:g} H{left+324}" stroke="{GRAY}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    f.text(probe+8,top+36*s-8,'36 below the floor',14,anchor='start')
    f.text(bot-16*s-8,top-28*s,'bot',16,anchor='end'); f.text(left+10,top+24,'floor',15,anchor='start')
side(170,20,16,32,'The far probe loses the floor','16 units before the edge')
side(520,376,0,16,'The near probe loses the floor','when the bot’s origin is at the edge')
f.write(P/'f46_probe_side_view.svg')
