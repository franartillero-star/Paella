class_name Special
## Ataque especial propio de cada amigo.
static func go(f:Fighter)->void:
	var s=f.st;f.inv=1.2;f.set_state("cast");s.cut(f);Snd.sfx("charge",f.position.x);var k:String=f.d.get("sp","bronca");await s.wait(.35 if f.lead else .15)
	if not is_instance_valid(f) or not f.alive():return
	Snd.voice(f,"kiai")
	match k:
		"bronca":
			f.play("shout",1.5,true);f.mt=1.
			for i in 3:
				if not _ok(f):return
				s.fx.wave(f.position,1.+i*.35);s.shake(9.);Snd.sfx("bossroar" if i==0 else "slam",f.position.x);_area(f,300.+i*70.,{d=11.,k="k" if i==2 else "m",f=300.,s="hit3",unb=true});s.fx.txt(f.head()+Vector2(0,-30*i),["¡SILENCIO!","¡A CENAR!","¡Y SIN POSTRE!"][i],Color(1,.5,.3));await s.wait(.24)
			for a in s.team(0):a.buff=6.
		"riff":
			f.play("shout",1.3,true);f.mt=1.25;Snd.sfx("riff",f.position.x)
			for i in 5:
				if not _ok(f):return
				for o in s.foes(0):
					if o.alive() and absf(o.position.x-f.position.x)<760. and randf()<.75:s.fx.bolt(o.position);f.hits={};f.hit(o,{d=11.,k="k" if i==4 else "m",f=200.,s="zap",arc=true,unb=true},o.mid())
				for j in 3:s.fx.fly("nota",f.head()+Vector2(randf_range(-60,60),0),Vector2(randf_range(-260,260),-randf_range(200,420)),.9)
				s.shake(7.);Snd.sfx("zap",f.position.x,-4.);await s.wait(.21)
		"examen":
			f.play("leap",1.,true);f.vz=300.;f.z=1.;f.mt=1.2
			var L:Array=s.foes(0).filter(func(o):return o.alive() and absf(o.position.x-f.position.x)<1100.);L.sort_custom(func(a,b):return a.d.n<b.d.n)
			for i in 7:
				if not _ok(f):return
				if L.size()>0:
					var o:Fighter=L[i%L.size()]
					if is_instance_valid(o) and o.alive():s.fx.txt(o.head(),["0","0,5","1","1,2","INSUFICIENTE","REPITE","¡A SEPTIEMBRE!"][i],Color(1,.25,.2));f.hit(o,{d=13.,k="k" if i%2==1 else "m",f=240.,s="hit3",arc=true,unb=true},o.mid());s.fx.burst(o.mid(),"papel",5)
				Snd.sfx("whoosh",f.position.x);await s.wait(.15)
		"terremoto":
			f.play("smash",1.15,true);f.mt=1.;await s.wait(.38)
			if not _ok(f):return
			s.shake(20.);Snd.sfx("quake",f.position.x);Snd.sfx("slam",f.position.x)
			for i in 4:s.fx.dust(f.position+Vector2((i-1.5)*150,0),1.6)
			s.fx.wave(f.position,2.);_area(f,620.,{d=30.,k="u",f=200.,s="hit3",unb=true});f.hp=minf(f.mhp,f.hp+f.mhp*.18);s.fx.txt(f.head(),"¡ÑAM!",Color(.5,1,.5));Snd.sfx("eat",f.position.x)
		"tornado":
			f.mt=1.45;var t:=0.;var n:=0.
			while t<1.35:
				if not _ok(f):return
				var dt:float=s.get_process_delta_time();t+=dt;n-=dt;f.play("spin",2.2);if f.done:f.ft=4.;f.done=false
				f.position.x+=(f.move.x if absf(f.move.x)>.2 else float(f.face))*430.*dt;f.position.y+=f.move.y*200.*dt
				for o in s.foes(0):
					if o.alive() and absf(o.position.x-f.position.x)<330. and absf(o.position.y-f.position.y)<150. and not o.boss:o.position=o.position.lerp(f.position+Vector2(signf(o.position.x-f.position.x)*80,0),dt*4.)
				if n<=0.:n=.2;_area(f,190.,{d=8.5,k="k" if t>1.1 else "m",f=300.,s="hit2",unb=true});s.fx.arc(f,Data.MV.spin);Snd.sfx("whoosh",f.position.x)
				await s.get_tree().process_frame
static func _ok(f)->bool: return is_instance_valid(f) and f.state in["cast","atk"] and f.hp>0.
static func _area(f:Fighter,r:float,m:Dictionary)->void:
	m["arc"]=true
	for o in f.st.foes(f.team):
		if o.alive() and absf(o.position.x-f.position.x)<r and absf(o.position.y-f.position.y)<r*.55 and o.state!="down":f.hit(o,m,o.mid())
	for p in f.st.props.duplicate():
		if is_instance_valid(p) and absf(p.position.x-f.position.x)<r*.7:p.hurt(f,40.)
