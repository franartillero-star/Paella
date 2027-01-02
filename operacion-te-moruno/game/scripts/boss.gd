class_name BossBrain extends Brain
## Jefes: ataques anunciados, fases, burlas y refuerzos.
var ph:=0;var act:="";var next:=2.2;var bag:=[];var sayt:=6.
func tick(dt:float)->void:
	if act!="":return
	var n:int=f.d.ph;var p:=clampi(int((1.-f.hp/f.mhp)*n),0,n-1)
	if p>ph:ph=p;_run("fase");return
	next-=dt;sayt-=dt
	if sayt<=0. and f.id=="hassan":sayt=randf_range(9,14);st.balloon(f,Data.HSAY.pick_random(),2.8)
	if next<=0. and t!=null and f.state=="free":
		if bag.is_empty():bag=f.d.moves[ph].duplicate();bag.shuffle()
		_run(bag.pop_back());next=randf_range(2.6,4.4)/st.agr*(1.-ph*.12);return
	super.tick(dt)
func ok()->bool: return is_instance_valid(f) and f.hp>0. and f.state in["cast","atk","dodge"] and not st.over
func w(t_:float)->bool:
	await st.wait(t_);return ok()
func cast(a:String,v:=1.,tm:=4.)->void: f.set_state("cast");f.mt=tm;f.play(a,v,true);f.move=Vector2.ZERO
func tel(s:String)->void: st.fx.txt(f.head()+Vector2(0,-10),s,Color(1,.85,.25));Snd.sfx("warn",f.position.x)
func aim()->void:
	if t and is_instance_valid(t):f.face=1 if t.position.x>f.position.x else -1;f.look=f.face
func _run(m:String)->void:
	act=m;f.inv=0.;aim();await call("m_"+m)
	if is_instance_valid(f):
		if f.state=="cast":f.set_state("free")
	act=""
func dash(tx:float,ty:float,time:float,a:String,v:=1.)->bool:
	f.play(a,v,true);var s:=f.position;var e:=0.
	while e<time:
		if not ok():return false
		e+=st.get_process_delta_time();var k:=minf(e/time,1.);f.position=Vector2(lerpf(s.x,tx,k),lerpf(s.y,ty,k));await st.get_tree().process_frame
	return true
func m_fase()->void:
	cast("roar" if f.has("roar") else("shout" if f.has("shout") else "laugh"),1.1);f.inv=1.6;st.slowmo(.35,.4);Snd.sfx("bossroar",f.position.x);st.fx.wave(f.position,2.2);st.shake(16.);Special._area(f,430.,{d=5.,k="k",f=420.,s="hit3",unb=true});st.boss_phase(f,ph)
	if f.id=="hassan":st.balloon(f,["","¡Se acabó el señor simpático!","¡AHORA SÍ QUE ME HE DESPEINADO!"][ph],3.)
	await w(1.3);f.d=f.d.duplicate();f.d.spd=float(f.d.spd)*1.10;f.d.asp=float(f.d.asp)*1.06
func fan(n:String,k:int,sp_:float,m:Dictionary)->void:
	for i in k:var q:=m.duplicate();q["vy"]=(i-(k-1)*.5)*sp_;st.shoot(f,n,q)
func m_churros()->void:
	cast("throw",1.,3.);tel("¡CHURROS VAN!")
	for i in 2+ph:
		if not await w(.42):return
		aim();f.play("throw",1.6,true);if not await w(.2):return
		fan("churro",3+ph,120.,{d=9.,k="m",f=150.,s="hit2",v=640.,spin=10.})
func m_teteras()->void:
	cast("throw",1.);tel("¡CALIENTE, CALIENTE!")
	for i in 2+ph:
		aim();f.play("throw",1.7,true);if not await w(.24):return
		if t and is_instance_valid(t):st.lob(f,"tetera",t.position+t.move*90.,14.)
		if not await w(.34):return
func m_aplaste()->void:
	tel("¡BOMBA VA!");cast("roar" if f.has("roar") else "laugh",2.);if not await w(.5):return
	if t==null or not is_instance_valid(t):return
	var g:=t.position;st.mark(g,.95);cast("smash",.9);f.vz=980.;f.z=1.;f.inv=.75;if not await dash(g.x-f.face*70.,g.y,.9,"smash",.62):return
	st.shake(18.);Snd.sfx("quake",f.position.x);st.fx.wave(f.position,1.6);st.fx.dust(f.position,2.);Special._area(f,230.,{d=20.,k="u",f=260.,s="hit3",unb=true});await w(.7)
func m_aceite()->void:
	cast("swing2",.8);tel("¡CUIDADO QUE RESBALA!");if not await w(.5):return
	for i in 3+ph:st.puddle(Vector2(st.cam.x+randf_range(-560,560),randf_range(Data.Y0+30,Data.Y1-20)))
	Snd.sfx("splash",f.position.x);await w(.4)
func m_carga()->void:
	cast("stun" if f.id=="hassan" else("roar" if f.has("roar") else "laugh"),1.6);tel("¡QUE VOY!");Snd.sfx("charge",f.position.x);if not await w(.7):return
	for i in 1+int(ph>0):
		aim();var tx:=clampf(f.position.x+f.face*900.,st.cam.x-720.,st.cam.x+720.);f.attack("lariat" if f.has("lariat") else("side" if f.has("side") else "round"),.6);f.mv=f.mv.duplicate();f.mv.h=[0.,9.];f.mv.e=9.;f.mv.adv=0.;f.mv.d=14.;f.mv.multi=9.
		var ty:=t.position.y if t and is_instance_valid(t) else f.position.y
		if not await dash(tx,ty,.75,"run",1.6):return
		st.shake(6.);f.set_state("cast");f.mt=2.;f.play("idle");if not await w(.35):return
func m_refuerzos()->void:
	cast("shout" if f.has("shout") else "roar",1.);st.balloon(f,["¡Muchachos, a cobrar!","¡Refuerzos! ¡Y rápido!","¡Venid, que son cinco y feos!"].pick_random(),2.);if not await w(.7):return
	if st.team(1).filter(func(o):return o.alive()).size()<5:
		for i in 2:st.spawn_enemy(f.d.ref.pick_random(),-1 if i==0 else 1)
	await w(.3)
func m_estocada()->void:
	for i in 2+ph:
		aim();cast("swing",.5);tel("¡EN GUARDIA!" if i==0 else "¡TOCADO!");if not await w(.34):return
		f.attack("swing",1.1);f.mv=f.mv.duplicate();f.mv.adv=520.;f.mv.r=1.45;f.mv.d=12.;if not await w(.5):return
		f.set_state("cast");f.mt=2.
func m_banderines()->void:
	cast("throw",.9);tel("¡SIGAN EL BANDERÍN!");if not await w(.4):return
	for i in 6+ph*3:
		var v:Fighter=st.vic();var c:Vector2=v.position if i%3==0 else st.cam+Vector2(randf_range(-650,650),0);st.rain("banderin",Vector2(c.x+randf_range(-60,60),v.position.y if i%3==0 else randf_range(Data.Y0+10,Data.Y1)),.75,11.,f);if not await w(.13):return
	await w(.4)
func m_discurso()->void:
	cast("shout",.8);st.balloon(f,"En 1497, un día cualquiera, tal que martes…",2.6);tel("¡QUÉ ROLLO!")
	for i in 4:
		if not await w(.38):return
		st.fx.wave(f.position,1.+i*.3,Color(.7,.85,1))
		for o:Fighter in st.team(0):
			if o.alive() and absf(o.position.x-f.position.x)<330.+i*90. and o.state!="dodge":o.slow=2.4;if i==3 and randf()<.6:o.stun(1.);st.fx.txt(o.head(),"Zzz…",Color(.8,.9,1))
func m_ancla()->void:
	cast("throw",.8);tel("¡PICA, PICA!");if not await w(.5):return
	aim();st.shoot(f,"anzuelo",{d=8.,k="m",f=60.,s="metal",v=1000.,spin=0.,pull=true});if not await w(.75):return
	f.attack("smash",1.1);await st.wait(.8);if is_instance_valid(f) and f.hp>0. and f.state=="free":f.set_state("cast")
func m_atunes()->void:
	cast("roar",1.);tel("¡LLUEVE PESCADO!");if not await w(.5):return
	for i in 7+ph*3:
		var v:Fighter=st.vic();var pl:bool=i%3==0;st.rain("atun",Vector2((v.position.x if pl else st.cam.x+randf_range(-680,680)),v.position.y if pl else randf_range(Data.Y0+10,Data.Y1)),.8,13.,f);if not await w(.14):return
	await w(.4)
func m_remolino()->void:
	cast("spin",1.);tel("¡QUE ME MAREO!");if not await w(.35):return
	var e:=0.;var h:=0.
	while e<2.2+ph*.4:
		if not ok():return
		var dt:float=st.get_process_delta_time();e+=dt;h-=dt;f.play("spin",1.9);if f.done:f.ft=4.;f.done=false
		if t and is_instance_valid(t):f.position+=(t.position-f.position).normalized()*330.*dt
		if h<=0.:h=.32;Special._area(f,180.,{d=9.,k="k",f=340.,s="hit3"});Snd.sfx("whoosh",f.position.x);st.fx.arc(f,Data.MV.spin)
		await st.get_tree().process_frame
	f.stun(1.6);st.balloon(f,"Uf… todo da vueltas…",1.6)
func m_molinillo()->void: await m_remolino()
func m_facturas()->void:
	cast("throw",1.);tel("¡AGUA, LUZ Y BASURA!")
	for i in 3+ph:
		aim();f.play("throw",1.7,true);if not await w(.22):return
		fan("factura",3+(i%2),130.,{d=8.,k="m",f=110.,s="slash",v=700.,spin=4.});if not await w(.32):return
func m_desahucio()->void:
	cast("laugh",1.4);tel("¡DESAHUCIO!");if not await w(.45):return
	aim();if t==null:return
	if not await dash(t.position.x-f.face*80.,t.position.y,.38,"run",2.):return
	f.set_state("free")
	for o:Fighter in st.team(0):
		if o.alive() and o.state in["free","atk","hit"] and o.z<=0. and o.inv<=0. and absf(o.position.x-f.position.x)<150. and absf(o.position.y-f.position.y)<54.:f.face=1 if o.position.x>f.position.x else -1;f.grab_it(o);await st.wait(.3);if is_instance_valid(f) and f.hold:f.throw_it(-f.face);await st.wait(.4);break
func m_subida()->void:
	cast("shout",1.);st.balloon(f,"¡Este año sube el treinta por ciento!",2.2);if not await w(.5):return
	f.buff=7.;for i in 3:
		st.fx.wave(f.position,1.+i*.5,Color(1,.85,.3));Special._area(f,230.+i*110.,{d=8.,k="k" if i==2 else "m",f=260.,s="hit2"});Snd.sfx("slam",f.position.x);st.shake(8.);if not await w(.3):return
func m_pesas()->void:
	cast("throw",.9);tel("¡SERIE DE DIEZ!")
	for i in 3+ph:
		aim();f.play("throw",1.4,true);if not await w(.3):return
		st.shoot(f,"pesa",{d=13.,k="k",f=260.,s="metal",v=560.,spin=6.,low=true,vy=0.});if not await w(.35):return
func m_pose()->void:
	cast("laugh",1.);st.balloon(f,"¡BÍCEPS! ¡TRÍCEPS! ¡PRIMO!",2.4);var h0:=f.hp
	for i in 8:
		if not await w(.25):return
		f.hp=minf(f.mhp,f.hp+f.mhp*.008);st.fx.txt(f.head(),"+",Color(.5,1,.5))
		if h0-f.hp>f.mhp*.05:f.stun(1.6);st.balloon(f,"¡El pectoral bueno no!",1.6);return
func m_combo()->void:
	cast("idle",1.);tel("¡ARTE!");if not await w(.25):return
	aim();if t==null:return
	if not await dash(t.position.x-f.face*110.,t.position.y,.28,"run",2.2):return
	for n in["jab","cross","hook","kick","spin"].slice(0,3+ph):
		aim();f.attack(n,1.15);if not await w(.30 if n!="spin" else .7):return
	f.set_state("cast");f.mt=1.
func m_burla()->void:
	cast("laugh",1.);st.balloon(f,Data.HSAY.pick_random(),2.2);Snd.voice(f,"laugh");var h0:=f.hp
	for i in 7:
		if not await w(.25):return
		if h0-f.hp>f.mhp*.022:f.stun(1.8);st.fx.txt(f.head(),"¡EN MITAD DE LA FRASE!",Color(1,.6,.2));return
	if randf()<.5:_heal_none()
func _heal_none()->void: st.balloon(f,"¿Lo veis? Intocable.",1.4)
func m_sillas()->void:
	cast("throw",1.);tel("¡SILLA DE PISTA!")
	for i in 3:
		aim();f.play("throw",1.5,true);if not await w(.26):return
		st.shoot(f,"silla",{d=13.,k="k",f=280.,s="wood",v=760.,spin=11.});if not await w(.34):return
func m_rabieta()->void:
	cast("smash",1.);st.balloon(f,"¡NO! ¡NO! ¡Y NO!",2.4)
	for i in 5:
		f.play("smash",1.7,true);if not await w(.36):return
		st.shake(13.);Snd.sfx("slam",f.position.x);st.fx.wave(f.position,1.2+i*.2);Special._area(f,250.+i*45.,{d=9.,k="k" if i%2==1 else "m",f=300.,s="hit3",unb=i==4})
		for j in 2:st.rain("tetera",st.cam+Vector2(randf_range(-650,650),randf_range(Data.Y0+20,Data.Y1)-st.cam.y),.8,12.,f)
	f.stun(2.);st.balloon(f,"Un momento… que me ahogo…",1.8)
