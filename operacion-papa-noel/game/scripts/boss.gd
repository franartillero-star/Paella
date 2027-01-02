class_name Boss
## Ataques especiales y cambios de fase de los jefes. Todos avisan antes de golpear.
static func w(f:Fighter,t:float)->void: await f.get_tree().create_timer(t,false,true).timeout
static func ok(f:Fighter,s:int)->bool: return is_instance_valid(f) and f.is_inside_tree() and f.sid==s and f.hp>0.
static func area(f:Fighter,p:Vector3,r:float,d:float,k:="k",force:=5.)->void: Special.area(f,p,r,d,k,force)
static func col(f:Fighter)->Color: return {"escarcha":Color(.4,.8,1),"percebe":Color(.3,1,.75),"carbonilla":Color(1,.4,.1),"rodolfo":Color(1,.15,.08),"krampus":Color(1,.25,.05)}.get(f.id,Color(1,.7,.25))
static func begin(f:Fighter,c:String,v:=1.,e:="furia")->int: f.set_st(Fighter.S.SPEC);f.ch.play(c,.12,v);f.ch.expr(e);f.wish=Vector3.ZERO;return f.sid
static func fin(f:Fighter,s:int)->void:
	if ok(f,s):f.set_st(Fighter.S.MOVE);f.ch.expr("calma")
static func phase(f:Fighter)->void:
	var st=f.stage;var s:=begin(f,"roar",.8,"grito");f.invuln=1.9;f.ch.talk=1.2;Snd.sfx("bossroar",f.global_position,4);st.shake(.8);st.rumble(1.);st.slow(.4,.5);Fx.wave(st,f.global_position,col(f),6.,.7);area(f,f.global_position,4.,6.,"k",7.);f.def.spd*=1.12;f.def.asp*=1.08;Snd.intensity(1.+.02*f.phase)
	st.hud.banner(["","¡SE ENFURECE!","¡ÚLTIMO ALIENTO!"][mini(f.phase,2)],col(f),1.4)
	if f.id=="krampus" and f.phase==2:
		var t:=f.create_tween();t.tween_property(f.ch,"scale",Vector3.ONE*1.28,1.2).set_trans(Tween.TRANS_ELASTIC);RenderingServer.global_shader_parameter_set("tint",Vector3(1.15,.8,.75))
	for i in 5:
		if not ok(f,s):return
		Fx.light(st,f.center(),col(f),6.,.3,9.);await w(f,.28)
	fin(f,s)
static func run(f:Fighter,m:String)->void:
	var st=f.stage;var c:=col(f);var T:=f.tgt;var s:=0
	match m:
		"martillo","pisoton":
			s=begin(f,"smash",.72);var p:=T.global_position if m=="martillo" and f.tgt_dist()<6. else f.global_position+f.fwd()*1.2;p.y=0;Fx.warn(st,p,2.7,.72);f.velocity=(p-f.global_position)*1.3+Vector3(0,5.5,0);await w(f,.74)
			if not ok(f,s):return
			area(f,p,2.7,22.,"k",6.);Fx.boom(st,p+Vector3(0,.2,0),2.2,c);Fx.wave(st,p,c,3.2);Snd.sfx("quake",p,2);st.shake(.8)
			if f.phase>0:
				for i in 3:
					await w(f,.2)
					if not ok(f,s):return
					var r:=3.6+i*1.5;Fx.wave(st,p,c,r,.4)
					for e in Special.foes(f,30.):
						if absf(e.global_position.distance_to(p)-r+.4)<.75 and e.global_position.y<.45:e.take(11.*float(f.def.pw),"k",(e.global_position-p).normalized(),f,4.)
			await w(f,.45)
		"tabletas","carbones":
			s=begin(f,"swing2",.9)
			for i in 3+f.phase*2:
				if not ok(f,s):return
				f.turn(T.global_position-f.global_position);f.ch.play("swing2",.05,1.5);await w(f,.2)
				if not ok(f,s) or not is_instance_valid(T):break
				var p:=f.ch.bone("handR")
				if m=="tabletas":
					for a in([0.] if i%2==0 else[-.22,.22]):Proj.shoot(st,"tableta",f,p,((T.center()-p).normalized()*11.).rotated(Vector3.UP,a))
				else:Proj.shoot(st,"carbon",f,p,Proj.lob(p,T.global_position+T.velocity*.5,11.,.7))
				Snd.sfx("throw",p);await w(f,.2)
			await w(f,.35)
		"carga":
			for n in 1+f.phase:
				s=begin(f,"beast",1.6);f.turn(T.global_position-f.global_position);Snd.sfx("bossroar",f.global_position,-3)
				for i in 5:Fx.warn(st,f.global_position+f.fwd()*(1.6+i*1.7),.85,.6)
				await w(f,.62)
				if not ok(f,s):return
				f.ch.play("run",.08,1.7);var t:=0.;var hit:={};var d:=f.fwd();f.invuln=0.
				while t<.8:
					if not ok(f,s):return
					f.velocity=d*13.;Fx.dust(st,f.global_position,3,1.3);st.shake(.15)
					for e in Special.foes(f,1.9):
						if not hit.has(e):hit[e]=1;e.take(20.*float(f.def.pw),"k",d,f,8.)
					for o in st.breakables():
						if o.global_position.distance_to(f.global_position)<1.6:o.smash(d,f)
					if f.is_on_wall() and t>.2:st.shake(.7);Snd.sfx("wall",f.global_position,3);f.set_st(Fighter.S.STUN);Fx.text(st,f.center(),"¡SE HA ESTAMPADO!",Color(1,.9,.3));return
					await w(f,.05);t+=.05
				if not is_instance_valid(T):break
			await w(f,.3)
		"carambanos":
			s=begin(f,"swing",.8);await w(f,.22)
			for k in 1+f.phase:
				if not ok(f,s):return
				f.turn(T.global_position-f.global_position);var n:=5+f.phase*2
				for i in n:var p:=f.ch.bone("handR");Proj.shoot(st,"carambano",f,p,f.fwd().rotated(Vector3.UP,(i-(n-1)/2.)*.2)*12.+Vector3(0,-.4,0))
				Snd.sfx("ice",f.global_position);f.ch.play("swing2",.1,1.);await w(f,.5)
		"espinas":
			s=begin(f,"smash",.9);f.turn(T.global_position-f.global_position);var d:=f.fwd();var o:=f.global_position;var rays:=[0.] if f.phase==0 else([-.4,0.,.4] if f.phase==1 else[-.8,-.4,0.,.4,.8])
			for a in rays:
				for i in 6:Fx.warn(st,o+d.rotated(Vector3.UP,a)*(1.8+i*1.35),.7,.5+i*.07)
			await w(f,.5)
			for i in 6:
				if not ok(f,s):return
				for a in rays:
					var p:=o+d.rotated(Vector3.UP,a)*(1.8+i*1.35);st.spike(p,c);area(f,p,.85,15.,"u",2.)
				Snd.sfx("ice",o+d*i*1.3,-2);await w(f,.075)
			await w(f,.5)
		"ventisca":
			s=begin(f,"roar",.7,"grito");Snd.sfx("wind",f.global_position,3);Fx.warn(st,f.global_position,5.2,1.1,Color(.4,.7,1,.8));f.ch.talk=1.
			await w(f,1.1)
			if not ok(f,s):return
			Fx.wave(st,f.global_position,c,6.);Fx.boom(st,f.center(),3.2,c);Snd.sfx("ice",f.global_position,4)
			for e in Special.foes(f,5.2):e.take(12.*float(f.def.pw),"l",(e.global_position-f.global_position).normalized(),f,1.);if e.alive() and e.freeze<=0. and not(e.st==Fighter.S.DODGE):e.freeze=1.3;e.ch.glow(Color(.25,.5,.9),.8)
			await w(f,.5)
		"teleport","humo":
			s=begin(f,"laugh",1.2,"rie");Snd.voice(f,"laugh");await w(f,.35)
			if not ok(f,s):return
			for k in 1+f.phase:
				Fx.poof(st,f.center(),c if m=="teleport" else Color(.25,.22,.24));Fx.dust(st,f.global_position,10,2.);Snd.sfx("poof",f.global_position);f.ch.visible=false;f.invuln=.6;await w(f,.38)
				if not is_instance_valid(f):return
				f.ch.visible=true
				if not ok(f,s) or not is_instance_valid(T):return
				var p:=T.global_position-T.fwd()*1.35;p.x=clampf(p.x,st.lock[0]+1.,st.lock[1]-1.) if st.lock.size()==2 else p.x;p.z=clampf(p.z,-st.W+.6,st.W-.6);p.y=.02;f.global_position=p;f.reset_physics_interpolation();f.turn(T.global_position-p);Fx.poof(st,f.center(),c);f.ch.play("claw" if f.id=="krampus" else "round",.05,1.1);await w(f,.26)
				if not ok(f,s):return
				area(f,f.global_position+f.fwd()*.9,1.25,16.,"k",5.);await w(f,.3)
		"gancho","cadenas":
			s=begin(f,"swing",.7);f.turn(T.global_position-f.global_position);for i in 6:Fx.warn(st,f.global_position+f.fwd()*(1.4+i*1.3),.45,.5)
			await w(f,.5)
			if not ok(f,s):return
			Snd.sfx("chain",f.global_position,2);var n:=1 if m=="gancho" else 1+f.phase;var dirs:=[]
			for i in n:dirs.append(f.fwd().rotated(Vector3.UP,(i-(n-1)/2.)*.45))
			for d in dirs:
				st.chain(f,d,9.,c)
				for e in Special.foes(f,9.5):
					var v:Vector3=e.global_position-f.global_position;var l:=v.dot(d)
					if l>0. and(v-d*l).length()<.8:
						e.take(12.*float(f.def.pw),"l",-d,f,0.)
						if e.alive() and e.st!=Fighter.S.BLOCK:e.set_st(Fighter.S.HIT);e.mv={t=.6};var tw=e.create_tween();tw.tween_property(e,"global_position",f.global_position+d*1.3,.25)
			await w(f,.34)
			if not ok(f,s):return
			f.ch.play("claw" if f.id=="krampus" else "bash",.08,1.1);await w(f,.3)
			if not ok(f,s):return
			area(f,f.global_position+f.fwd()*1.2,1.5,16.,"k",6.);await w(f,.4)
		"canon","meteoro":
			s=begin(f,"shout",.8,"grito");f.ch.talk=.8;Snd.sfx("bossroar" if m=="meteoro" else "horn",f.global_position,1);await w(f,.3)
			for i in 4+f.phase*3:
				if not ok(f,s):return
				var L:=Special.foes(f,30.);var p:Vector3=L[i%L.size()].global_position if L.size()>0 and i%2==0 else f.global_position+Vector3(randf()*12-6,0,randf()*10-5);p.y=0;p.z=clampf(p.z,-st.W,st.W);Fx.warn(st,p,2.,.85,c);var q:=Proj.shoot(st,"canon",f,p+Vector3(2.,12.,-1.),Vector3(-2.,-12.,1.)/.85);Snd.sfx("fallbomb",p,-6);q.life=1.2;await w(f,.2)
			await w(f,.5)
		"remolino":
			s=begin(f,"lariat",.9,"grito");var t:=0.;var hit:={}
			while t<1.9:
				if not ok(f,s) or not is_instance_valid(T):return
				var d:=(T.global_position-f.global_position).normalized();f.velocity=Vector3(d.x*4.6,f.velocity.y,d.z*4.6);Fx.ring(st,f.center(),c,2.2,.3)
				if f.ch.done():f.ch.play("lariat",.05,1.)
				for e in Special.foes(f,2.4):
					if t-float(hit.get(e,-1.))>.5:hit[e]=t;e.take(14.*float(f.def.pw),"k",(e.global_position-f.global_position).normalized(),f,6.)
				if int(t*10)%3==0:Snd.sfx("whoosh",f.global_position)
				await w(f,.1);t+=.1
			if ok(f,s):f.set_st(Fighter.S.STUN);return
		"rayo":
			s=begin(f,"beast",.8,"furia");f.turn(T.global_position-f.global_position);Snd.sfx("charge",f.global_position,2);var a0:=-.8
			for i in 8:Fx.warn(st,f.global_position+f.fwd()*(1.5+i*1.2),.4,.8)
			for i in 4:Fx.flash(st,f.ch.bone("head")+f.fwd()*.25,.4+i*.2,c,.2);await w(f,.2)
			for i in 12:
				if not ok(f,s):return
				var d:=f.fwd().rotated(Vector3.UP,a0+i*.145);var o:=f.ch.bone("head")+f.fwd()*.25;var e2:=f.global_position+d*11.;e2.y=.3;Fx.bolt(st,o,e2,c,.14);Fx.spark(st,e2,c,3,3.);Snd.sfx("zap",o,-4)
				for e in Special.foes(f,11.):
					var v:Vector3=e.global_position-f.global_position;var l:=v.dot(d)
					if l>0. and(v-d*l).length()<.6 and e.global_position.y<1.1:e.take(15.*float(f.def.pw),"k",d,f,5.)
				await w(f,.07)
			await w(f,.4)
		"refuerzos":
			s=begin(f,"shout",.9,"grito");f.ch.talk=.8;Snd.sfx("horn",f.global_position,2);await w(f,.6)
			if ok(f,s) and st.fighters.filter(func(e):return e.team==1).size()<4:
				var P:Array={"turronero":["pingo","chandal"],"percebe":["currante","petardos"],"carbonilla":["patines","pingo"],"krampus":["reno_ninja","karateka","petardos"]}.get(f.id,["chandal"])
				for i in 2:st.spawn(P[(i+f.phase)%P.size()],1 if i else -1)
			await w(f,.3)
	fin(f,s)
