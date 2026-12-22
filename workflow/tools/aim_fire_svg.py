import figkit as k
B='botai.qc'; C='client.qc'
for file,n,t in [(B,2005,'!look_object_'),(B,2006,'BestLook()'),(B,2159,'self.pitchaccel'),(B,2178,'random() < 0.4'),(B,2245,'SetFireButton()'),(B,2253,'self.button0 = self.button0_'),(C,1130,'W_ChangeWeapon'),(C,1148,'W_Attack'),(C,1361,'self.track_yawspeed'),(C,1364,'self.arrow = 0'),(C,1378,'self.v_angle_y'),(B,1354,'risk * risk'),(B,1385,'self.button0_ = TRUE'),(B,1379,'angle_error_x > risk'),(B,1381,'angle_error_y > risk'),(B,1333,'predict_desired_yaw'),(B,1345,'predict_yaw_error < angle_error_y')]:
    lines=(k.SRC/file).read_text(encoding='latin-1').splitlines(); hits=[i+1 for i in range(n-4,n+5) if t in lines[i]]
    if not hits:k.fail(f'{file}:{n} {t}')
    k.source(file,hits[0],t)
for n,t in [(1109,'self.look_anywhere'),(2098,'self.mouse_vel / rel_dist'),(2114,'0 - rel_hor_dir_y'),(2115,'rel_hor_dir_x'),(2120,'yaw_tangent_ * mouse_vel_'),(2126,'velocity * self.yaw_tangent')]:
    lines=(k.SRC/B).read_text(encoding='latin-1').splitlines(); hits=[i+1 for i in range(n-3,n+4) if t in lines[i]]
    if not hits:k.fail(f'{B}:{n} {t}')
    k.source(B,hits[0],t)
for a,b in [('BestLook','EvalLook'),('FrameAI','BestLook'),('FrameAI','SelectWeapon'),('FrameAI','SetFireButton'),('SelectWeapon','DesiredWeapon'),('PlayerPostThink_apply','W_Attack')]:k.calls(a,b)
f=k.Figure(540,920,'Look, aim and fire','Eight stages in frame order; arrows indicate order, not unconditional calls.',data=True)
rows=[('BestLook / EvalLook','if look target is absent','.look_anywhere','.look_object'),('SetMouse: target and lead','tracking estimate','.mouse_vel','.yaw_tangent, .track_yawspeed'),('SetMouse: acceleration','pitch and yaw','.mouse_accel','.pitchaccel, .yawaccel'),('SelectWeapon / DesiredWeapon','40% of eligible thinks',None,'.impulse'),('Fire think','when clock is due','.firing_reflex',None),('SetFireButton','test or correct shot','.accuracy, .cheat_aim','.button0'),('W_Attack','if button down; after impulse',None,None),('Turning block','PlayerPostThink_apply','.stop_turn_speed','.v_angle; .arrow = 0 on fast turn')]
for i,(a,b,s,o) in enumerate(rows):
    y=34+i*106
    f.box(18,y,275,56,'field',[a,b]);
    if s:
        f.box(320,y+7,205,42,'data',[s],False); f.data_arrow([(320,y+28),(294,y+28)])
    if i<7:
        f.arrow([(155,y+56),(155,y+104)])
        if o:f.text(165,y+76,o,14,anchor='start')
        if i==1:f.text(165,y+93,'and matching pitch fields',14,anchor='start')
    elif o:f.text(155,y+80,o,15)
f.text(18,20,'Think pass (conditional stages)',15,'bold','start'); f.text(310,650,'Post-physics below',15,'bold','start')
f.write(k.ROOT/'static/figures/f33_aim_pipeline.svg')
f=k.Figure(520,320,'Yaw tracking geometry','Plan view of perpendicular sideways velocity; the code uses three-dimensional distance.')
f.arrow([(70,230),(290,230)]); f.arrow([(290,230),(290,70)]); f.add('<circle cx="70" cy="230" r="6" fill="#182532"/><circle cx="290" cy="230" r="7" fill="white" stroke="#182532" stroke-width="2"/>')
f.text(70,254,'Bot'); f.text(290,254,'Target projection'); f.text(180,216,'Horizontal distance'); f.lines(304,100,['Positive yaw','tangent'],16,'start')
f.arrow([(290,230),(410,145)]); f.lines(412,115,['Target','velocity'],15,'start'); f.add('<path d="M290 145 H410" stroke="#9CA8B3" stroke-dasharray="5 4" fill="none"/>')
f.text(300,285,'Sideways speed = velocity · unit tangent',15); f.text(260,305,'Code divides by 3D distance, not horizontal distance.',15)
f.write(k.ROOT/'static/figures/f34_yaw_geometry.svg')
f=k.Figure(520,440,'Trigger tolerance','Illustrative values for a clear ordinary shot; both absolute errors must fit.')
f.box(135,18,250,58,'field',['Measure angular errors','pitch and yaw']); f.arrow([(260,76),(260,102)])
f.box(135,104,250,58,'field',['For a projectile','keep smaller yaw error']); f.arrow([(260,162),(260,188)])
f.box(135,190,250,58,'field',['Compute risk','u² × ceiling × risk factor']); f.arrow([(260,248),(260,274)])
f.diamond(260,320,230,88,['Both errors','≤ risk?']); f.arrow([(145,320),(62,320),(62,382)]); f.arrow([(260,364),(260,382)]); f.text(101,310,'no',15); f.text(273,380,'yes',15,anchor='start'); f.text(62,404,'no shot now',15); f.box(180,384,160,42,'data',['.button0_ = TRUE'],bold_first=False); f.write(k.ROOT/'static/figures/f35_fire_gate.svg')
