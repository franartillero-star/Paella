class_name Special
## Tecnicas especiales de los heroes y ataque combinado de los cinco.
static func use(f:Fighter)->bool:
	if f.en<50.:
		if f.is_player:Snd.ui("no")
		return false
	f.en-=50.;f.set_st(Fighter.S.SPEC);f.invuln=1.4;run(f,f.def.sp,f.sid);if f.is_player:f.stage.hud.banner(f.def.sn,f.def.col,1.1)
	Snd.sfx("charge",f.global_position);Fx.light(f.stage,f.center(),f.def.col,5.,.7,6.);return true
static func _w(f:Fighter,t:float)->void: await f.get_tree().create_timer(t,false,true).timeout
static func ok(f:Fighter,s:int)->bool: return is_instance_valid(f) and f.is_inside_tree() and f.sid==s and f.st==Fighter.S.SPEC
static func foes(f:Fighter,r:float)->Array: return f.stage.fighters.filter(func(e):return e.team!=f.team and e.hittable() and e.global_position.distance_to(f.global_position)<r)
static func area(f:Fighter,p:Vector3,r:float,d:float,k:String,force:=5.)->void:
	for e:Fighter in f.stage.fighters.duplicate():
		if e.team!=f.team and e.hittable():
			var v:=e.global_position-p;v.y=0
			if v.length()<r+e.rad:e.take(d*float(f.def.pw),k,v.normalized() if v.length()>.1 else f.fwd(),f,force)
	for o in f.stage.breakables():
		if o.global_position.distance_to(p)<r:o.smash((o.global_position-p).normalized(),f)
static func run(f:Fighter,sp:String,s:int)->void:
	var st=f.stage;var c:Color=f.def.col
	match sp:
		"rugido":
			f.ch.play("shout",.08,.95);f.ch.expr("grito");f.ch.talk=1.;await _w(f,.25)
			if not ok(f,s):return
			Snd.sfx("roar",f.global_position,2)
			for i in 3:
				if not ok(f,s):return
				Fx.wave(st,f.global_position,c,4.6,.45);Fx.ring(st,f.ch.bone("head"),c,2.4,.4);area(f,f.global_position,4.4,13.,"k" if i==2 else "l",2. if i<2 else 7.);st.shake(.3);await _w(f,.2)
			for a in st.fighters:
				if a.team==f.team and a.alive():a.buff=7.;a.hp=minf(a.hpm,a.hp+12.)
			await _w(f,.35)
		"riff":
			f.ch.play("shout",.08,1.);f.ch.expr("grito");Snd.sfx("riff",f.global_position,3);await _w(f,.3)
			for i in 3:
				if not ok(f,s):return
				var L:=foes(f,8.);L.sort_custom(func(a,b):return a.global_position.distance_squared_to(f.global_position)<b.global_position.distance_squared_to(f.global_position))
				for e in L.slice(0,6):
					Fx.bolt(st,f.ch.bone("handR")+Vector3(0,.2,0),e.center(),c);Fx.bolt(st,e.center()+Vector3(0,7,0),e.center(),c);e.take(12.*float(f.def.pw),"l" if i<2 else "u",(e.global_position-f.global_position).normalized(),f,3.)
				Fx.light(st,f.center(),c,8.,.2,9.);st.shake(.28);Snd.sfx("zap",f.global_position);await _w(f,.24)
			await _w(f,.3)
		"bolas":
			f.ch.play("swing2",.08,1.1);f.ch.expr("furia");await _w(f,.18)
			for i in 5:
				if not ok(f,s):return
				var L:=foes(f,14.);var t:Fighter=L[i%L.size()] if L.size()>0 else null;Proj.shoot(st,"bola",f,f.ch.bone("handR"),(f.fwd()+Vector3(randf()-.5,0,randf()-.5)*.6)*9.+Vector3(0,3.5,0),t);Snd.sfx("throw",f.global_position);await _w(f,.11)
			await _w(f,.35)
		"terremoto":
			f.ch.play("smash",.08,1.);f.ch.expr("grito");f.velocity.y=4.;await _w(f,.50)
			if not ok(f,s):return
			var p:=f.global_position+f.fwd()*.8;Snd.sfx("quake",p,3);st.shake(.9);st.rumble(1.);area(f,p,5.2,34.,"u",4.)
			for i in 3:Fx.wave(st,p,c,3.+i*1.6,.45+i*.1)
			for i in 14:var a:=i*TAU/14.;Fx.dust(st,p+Vector3(cos(a),0,sin(a))*2.6,3,1.4);if i%2==0:Fx.shards(st,p+Vector3(cos(a),.1,sin(a))*2.,Color(.45,.42,.4),4,7.)
			await _w(f,.45)
		"tornado":
			f.ch.play("lariat",.08,1.);f.ch.expr("grito");var t0:=0.;var hit:={}
			while t0<1.25:
				if not ok(f,s):return
				var L:=foes(f,7.);var d:=f.fwd()
				if f.wish.length()>.2:d=f.wish.normalized()
				elif L.size()>0:d=(L[0].global_position-f.global_position).normalized()
				f.velocity=Vector3(d.x*6.5,f.velocity.y,d.z*6.5)
				for e in L:
					var v:Vector3=f.global_position-e.global_position
					if v.length()<4.5 and e.st!=Fighter.S.DOWN and not e.boss:e.velocity+=v.normalized()*2.2
					if v.length()<2.1 and t0-float(hit.get(e,-1.))>.28:hit[e]=t0;e.take(9.*float(f.def.pw),"m" if t0<.95 else "k",-v.normalized(),f,2.5 if t0<.95 else 7.)
				Fx.ring(st,f.global_position+Vector3(0,.3+t0*1.2,0),c,1.7,.3);Fx.dust(st,f.global_position,2,1.2);if int(t0*10)%3==0:Snd.sfx("whoosh",f.global_position,-2)
				if f.ch.done():f.ch.play("lariat",.05,1.2)
				await _w(f,.08);t0+=.08
	if ok(f,s):f.set_st(Fighter.S.MOVE);f.ch.expr("calma")
## Ataque combinado: los cinco saltan a la vez y rematan juntos.
static func team(st)->void:
	var H:Array=st.heroes.filter(func(h):return h.alive());var f:Fighter=st.player;var c:Vector3=f.global_position;var L:=foes(f,14.);if L.size()>0:c=c.lerp(L[0].global_position,.7)
	c.y=0;st.team_e=0.;st.cam.focus_cine(c,5.2,2.3);st.hud.banner("¡TODOS A UNA!",Color(1,.8,.3),1.6);Snd.sfx("charge",c,4);st.slow(.35,1.0)
	for i in H.size():
		var h:Fighter=H[i];var a:=i*TAU/H.size()+.6;h.set_st(Fighter.S.SPEC);h.invuln=3.;h.global_position=c+Vector3(cos(a),0,sin(a))*3.1;h.turn(c-h.global_position);h.ch.play("shout",.1,1.2);h.ch.expr("grito");Fx.flash(st,h.center(),1.2,h.def.col);Fx.light(st,h.center(),h.def.col,4.,.5)
	await _w(f,.65)
	for h in H:
		if is_instance_valid(h) and h.alive():h.turn(c-h.global_position);h.ch.play("leap",.06,1.1);h.velocity=(c-h.global_position)*1.2+Vector3(0,5.,0)
	await _w(f,.5);st.shake(1.);st.rumble(1.);Snd.sfx("quake",c,4);Fx.boom(st,c+Vector3(0,.8,0),4.,Color(1,.7,.25))
	area(f,c,8.,70.,"u",6.)
	for i in 5:Fx.wave(st,c,(H[i%H.size()].def.col),4.+i*1.3,.5+i*.12)
	for i in 6:st.firework(c+Vector3(randf()*8-4,4+randf()*3,randf()*6-3),(H[i%H.size()].def.col))
	await _w(f,.55)
	for h in H:
		if is_instance_valid(h) and h.st==Fighter.S.SPEC:h.set_st(Fighter.S.MOVE);h.ch.expr("feliz")
	if is_instance_valid(st):st.cam.end_cine()
