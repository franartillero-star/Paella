class_name Proj extends Node3D
## Proyectiles: petardos, especias, babuchas, estrellas, hielo, carbon, canonazos.
const T:={"especias":{d=7.,k="s",r=.9,g=9.,life=2.,boom=1.3,c=Color(1,.55,.1)},"babucha":{d=9.,k="m",r=.7,g=0.,life=1.8,ret=true},"estrella":{d=8.,k="l",r=.6,g=0.,life=1.6},"petardo":{d=15.,k="k",r=.5,g=12.,life=1.5,boom=1.9,fuse=true,c=Color(1,.6,.2)},"bola":{d=22.,k="k",r=.6,g=7.,life=2.2,boom=1.9,home=7.,c=Color(.35,.75,1)},
"tableta":{d=13.,k="m",r=.8,g=0.,life=1.7},"carambano":{d=12.,k="m",r=.65,g=0.,life=1.7,c=Color(.5,.85,1)},"carbon":{d=15.,k="k",r=.6,g=11.,life=2.,boom=1.9,c=Color(1,.35,.08)},"canon":{d=24.,k="k",r=.8,g=0.,life=3.,boom=2.3,c=Color(1,.55,.15)}}
var t:String;var by:Fighter;var v:=Vector3.ZERO;var tgt:Fighter;var life:=2.;var D:Dictionary;var stage;var hit:={};var age:=0.;var mesh:Node3D
static func shoot(s,kind:String,f:Fighter,p:Vector3,vel:Vector3,target:Fighter=null)->Proj:
	var o:=Proj.new();o.t=kind;o.by=f;o.v=vel;o.tgt=target;o.D=T[kind];o.life=o.D.life;o.stage=s;s.add_child(o);o.global_position=p;o.mesh=Prop.proj_mesh(kind);o.add_child(o.mesh);return o
static func lob(a:Vector3,b:Vector3,g:float,tm:float)->Vector3: var d:=b-a;return Vector3(d.x/tm,d.y/tm+g*tm*.5,d.z/tm)
func _physics_process(dt:float)->void:
	age+=dt;life-=dt;v.y-=float(D.g)*dt
	if D.has("home") and tgt and is_instance_valid(tgt) and tgt.alive() and age>.15:var w:=(tgt.center()-global_position).normalized()*13.;v=v.lerp(w,1.-exp(-float(D.home)*dt))
	if D.has("ret") and age>.7 and is_instance_valid(by):v=v.lerp((by.center()-global_position).normalized()*11.,1.-exp(-5.*dt));if global_position.distance_to(by.center())<.8:queue_free();return
	global_position+=v*dt;mesh.rotation+=Vector3(7,11,3)*dt if t not in["carambano","canon"] else Vector3.ZERO
	if t=="carambano" and v.length()>.1:look_at(global_position+v)
	if Engine.get_physics_frames()%3==0 and D.has("c"):Fx.spark(stage,global_position,D.c,1,.6)
	for e:Fighter in stage.fighters:
		if by==null or not is_instance_valid(by) or e.team==by.team or not e.hittable() or hit.has(e):continue
		if e.center().distance_to(global_position)<float(D.r)+e.rad:
			hit[e]=1
			if D.has("boom"):_boom();return
			var dir:=Vector3(v.x,0,v.z).normalized();e.take(float(D.d)*float(by.def.pw),D.k,dir,by,3.5,global_position)
			if t!="babucha":_end();return
	if global_position.y<.12:
		if D.has("fuse") and life>.1:global_position.y=.12;v=Vector3(v.x*.55,absf(v.y)*.25,v.z*.55)
		elif D.has("boom"):_boom();return
		else:_end();return
	if life<=0.:
		if D.has("boom"):_boom()
		else:_end()
func _end()->void: Fx.shards(stage,global_position,D.get("c",Color(.8,.7,.5)),5,3.);queue_free()
func _boom()->void:
	var p:=global_position;p.y=maxf(p.y,.3)
	if t=="especias":Fx.poof(stage,p,D.c);Fx.dust(stage,p,8,1.5);Snd.sfx("poof",p)
	else:Fx.boom(stage,p,D.boom,D.c)
	if is_instance_valid(by):
		for e:Fighter in stage.fighters.duplicate():
			if e.team!=by.team and e.hittable():
				var d:=e.global_position-Vector3(p.x,0,p.z)
				if d.length()<float(D.boom)+e.rad*.5:
					e.take(float(D.d)*float(by.def.pw),"m" if t=="especias" else D.k,d.normalized() if d.length()>.1 else -e.fwd(),by,4.5)
					if t=="especias" and e.alive() and e.team==0 and randf()<.4 and e.st==Fighter.S.HIT:e.set_st(Fighter.S.STUN)
		for o in stage.breakables():
			if o.global_position.distance_to(p)<float(D.boom)+.4:o.smash((o.global_position-p).normalized(),by)
	queue_free()
