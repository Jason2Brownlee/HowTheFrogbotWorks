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
