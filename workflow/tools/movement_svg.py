import figkit as k
for file,n,t in [('botai.qc',1699,'DoFriction()'),('botai.qc',1737,'VelocityForArrow()'),('botai.qc',1738,'AvoidHazards()'),('botai.qc',2308,'PlayerPreThink_apply()'),('botai.qc',2318,'- FL_ONGROUND'),('botai.qc',2329,'800 * real_frametime'),('botphys.qc',338,'FL_THUD'),('botphys.qc',355,'FL_ONGROUND'),('botphys.qc',357,'oldwaterlevel'),('botphys.qc',359,'obstruction()'),('botphys.qc',374,'walkmove(yaw, dist)'),('botphys.qc',385,'PlayerPostThink_apply()'),('botphys.qc',378,'obstruction_normal')]: k.source(file,n,t)
for a,b in [('FrameAI','DoFriction'),('FrameAI','VelocityForArrow'),('FrameAI','AvoidHazards'),('FrameAI','PlayerPreThink_apply'),('FrogbotPostPhysics','obstruction'),('FrogbotPostPhysics','PlayerPostThink_apply')]: k.calls(a,b)
f=k.Figure(445,710,'Movement across the engine boundary','Ordered conditional stages for a living bot; engine slide and touch separate pre- and post-physics.')
rows=[('field',['Pre-physics','DoFriction / VelocityForArrow','Read .arrow, .v_angle, .flags']),('field',['AvoidHazards','May set .arrow and .button2']),('field',['Pre-think / PlayerPreThink_apply','Read .button2 and water level','Jump; clear FL_ONGROUND if needed']),('engine',['MOVETYPE_STEP','Gravity, slide, touches','thud_touch(): ground → FL_THUD']),('field',['FrogbotPostPhysics','FL_THUD → FL_ONGROUND; restore water']),('field',['obstruction / walkmove retry','Set or clear .obstruction_normal']),('field',['PlayerPostThink_apply','Landing sound, damage, weapon, view'])]
for i,(kind,lines) in enumerate(rows):
 y=10+i*100; f.box(25,y,395,75,kind,lines)
 if i<6:f.arrow([(222,y+75),(222,y+99)])
 if i==0:f.text(235,y+92,".velocity",14,anchor="start")
 if i==2:f.text(235,y+92,"water gravity offset",14,anchor="start")
f.write(k.ROOT/'static/figures/f36_movement_frame.svg')
# Numeric worked trace: the same ground friction and acceleration branches as C99.
for n,t in [(283,'hor_speed'),(311,'hor_speed <= 100'),(226,'accel_forward'),(228,'velocity_forward'),(242,'self.velocity')]:
 lines=(k.SRC/'botphys.qc').read_text(encoding='latin-1').splitlines(); hits=[i+1 for i in range(n-6,n+7) if t in lines[i]]
 if not hits:k.fail(t)
 k.source('botphys.qc',hits[0],t)
f=k.Figure(445,285,'Acceleration from rest','Calculated ground speed at the end of each frame, not a recorded run.')
f.arrow([(55,220),(55,25)]); f.arrow([(55,220),(420,220)])
for v in (100,200,320):
 y=220-v*.55; f.add(f'<path d="M55 {y} H410" stroke="{k.GUIDE}" stroke-width="1"/>'); f.text(47,y+5,str(v),14,anchor='end')
s=0; pts=[(55,220)]
for i in range(1,6):
 s=min(320,max(0,s-.12*max(100,s))+96); x=55+i*68; y=220-s*.55; pts.append((x,y)); f.text(x,241,str(i),15); f.add(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{k.INK}"/>')
f.add('<polyline points="'+' '.join(f'{x},{y}' for x,y in pts)+'" fill="none" stroke="'+k.INK+'" stroke-width="2.5"/>'); f.text(12,16,'Speed (units/s)',15,anchor='start'); f.text(235,265,'Frame (0.03 s each)',15); f.text(325,27,'319.9',14); f.text(395,27,'320',14); f.text(123,145,'96',14); f.text(191,99,'180',14); f.text(259,58,'254.4',14); f.write(k.ROOT/'static/figures/f37_ground_speed.svg')

# Conditional step retry, after obstruction() has run.
for n,t in [(365,"self.obstruction_normal != '0 0 0'"),(367,'FL_WASONGROUND'),(367,'self.waterlevel <= 1'),(369,'self.velocity + self.velocity_normal'),(371,'self.origin - self.oldorigin'),(373,'FL_ONGROUND_PARTIALGROUND'),(374,'walkmove(yaw, dist)'),(376,'self.velocity = new_velocity'),(377,'self.velocity_z = 0'),(378,"self.obstruction_normal = '0 0 0'"),(381,'self.flags = oldflags'),(385,'PlayerPostThink_apply()')]: k.source('botphys.qc',n,t)
f=k.Figure(445,510,'Step retry gate','The normal must be nonzero and either the bot was grounded before the move or water level is at most 1. Success restores velocity; failure restores flags.')
f.diamond(170,64,310,104,['Wall detected and','(was grounded or','water level ≤ 1)?'])
f.arrow([(170,116),(170,142)]); f.text(180,134,'yes',14,anchor='start')
f.box(35,144,270,68,'field',['Compute retry distance','Set ground / partial-ground flags'])
f.arrow([(170,212),(170,237)]); f.box(35,239,270,48,'engine',['walkmove(yaw, dist)']); f.arrow([(170,287),(170,306)])
f.diamond(170,341,176,66,['Success?']); f.arrow([(82,341),(60,341),(60,389)]); f.text(63,330,'no',14); f.arrow([(258,341),(330,341),(330,389)]); f.text(291,330,'yes',14)
f.box(5,391,145,57,'field',['Restore flags']); f.box(197,391,224,57,'field',['Restore velocity; z = 0','Clear obstruction normal'])
f.arrow([(325,64),(435,64),(435,475),(336,475)]); f.text(365,54,'no',14)
f.arrow([(77,448),(77,475),(106,475)]); f.arrow([(318,448),(318,456)]); f.box(108,458,226,39,'field',['PlayerPostThink_apply()']); f.write(k.ROOT/'static/figures/f38_step_retry.svg')

# Steering circle of the DIFFICULT branch (Chapter 7, C154): an invented marker 160 ahead and 80 left.
for n,t in [(91,'0 - self.velocity_y'),(92,'self.velocity_x'),(96,'self.linked_marker.absmin'),(97,'rel_pos_z = 0'),(103,'2 * hor_speed * (rel_pos * hor_normal_vec) / (rel_pos * rel_pos)'),(105,'57.29578 * radian_turning_speed'),(109,'turning_speed * real_frametime')]: k.source('botphys.qc',n,t)
v=320; ahead,left=160,80; rr=ahead*ahead+left*left; radius=rr/(2*left); omega=2*v*left/rr
if (radius,omega)!=(200,1.6): k.fail('steering example')
f=k.Figure(720,320,'Steering onto a circle through the marker','Seen from above. The bot moves up the page at 320 units per second. The marker is 160 units ahead and 80 to the left. The circle that touches the velocity at the bot and passes through the marker has radius 200.',data=True)
bx,by=420,275; cx=bx-radius; mx,my=bx-left,by-ahead
gray=f'fill="none" stroke="{k.GRAY}" stroke-width="1.5" stroke-dasharray="6 4"'
f.add(f'<path d="M{cx-radius:g},{by} A{radius:g},{radius:g} 0 0 1 {bx},{by}" {gray}/>')
f.add(f'<path d="M{cx:g},{by} H{bx}" {gray}/>'); f.add(f'<path d="M{cx:g},{by} L{mx},{my}" {gray}/>')
f.add(f'<circle cx="{cx:g}" cy="{by}" r="3" fill="{k.GRAY}"/>')
f.add(f'<path d="M{bx-14},{by} V{by-14} H{bx}" fill="none" stroke="{k.INK}" stroke-width="1"/>')
f.data_arrow([(bx,by),(mx+5,my+10)]); f.arrow([(bx,by),(bx,by-112)]); f.arrow([(bx,by),(bx-66,by)]); f.dot(mx,my)
f.add(f'<circle cx="{bx}" cy="{by}" r="5" fill="{k.INK}"/>')
f.text(cx,by+24,'center of the circle',15); f.text(cx+88,by-8,'radius 200',15); f.text(bx-46,by+24,'n',16,'bold'); f.text(bx+14,by+6,'bot',16,anchor='start')
f.text(bx+12,by-92,'v, 320 units/s',16,anchor='start'); f.text(mx+22,my+84,'r',16,'bold',fill=k.DATA)
f.text(mx+14,my-12,'linked marker,',15,anchor='start'); f.text(mx+14,my+7,'160 ahead and 80 left',15,anchor='start')
f.text(cx,by-radius-12,'path if the turn is held',15)
f.lines(545,160,['r · r = 32,000','r · n = 80','ω = 2v (r · n) / (r · r)','ω = 1.6 rad/s','ω = 91.7°/s'],15,anchor='start',step=24)
f.write(k.ROOT/'static/figures/f45_steering_circle.svg')
