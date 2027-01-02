class_name Brain extends RefCounted
## IA: aliados que ayudan de verdad, enemigos por rol y jefes por fases.
var f:Fighter;var cd:=0.;var th:=0.;var side:=1.;var token:=false;var scd:=3.;var goal:=Vector3.ZERO;var chain:=0;var foe:Fighter;var enter:=true;var blk:=0.;var auto:=false;var stuck:=0.
func aggro(o:Fighter)->void: foe=o
func tick(dt:float)->void:
	if f.is_player and not auto:return
	cd-=dt;th-=dt;scd-=dt;blk-=dt
	if f.boss:_boss(dt)
	elif f.team==0:_ally(dt)
	else:_enemy(dt)
func _near(team:int,r:=99.)->Fighter:
	var b:Fighter=null;var m:=r
	for e:Fighter in f.stage.fighters:
		if e.team==team and e.alive() and e.st!=Fighter.S.HELD:
			var d:=e.global_position.distance_to(f.global_position)+(2. if e.st==Fighter.S.DOWN else 0.)
			if f.team==0 and not f.is_player:
				for a:Fighter in f.stage.heroes:
					if a!=f and a.tgt==e and a.alive():d+=1.6
			if d<m:m=d;b=e
	return b
func _to(p:Vector3,stopr:=.3,k:=1.)->bool:
	var d:=p-f.global_position;d.y=0
	if d.length()<stopr:f.wish=Vector3.ZERO;return true
	var w:=d.normalized();var s=f.stage # esquiva de obstaculos con dos rayos
	if Engine.get_physics_frames()%3==f.get_instance_id()%3 or goal==Vector3.ZERO:
		goal=w;var sp:=f.get_world_3d().direct_space_state;var o:=f.global_position+Vector3(0,.5,0)
		var clear:=func(v:Vector3)->bool:return sp.intersect_ray(PhysicsRayQueryParameters3D.create(o,o+v*1.3,1|8)).is_empty()
		if not clear.call(w):
			for a in[.6,-.6,1.2,-1.2,1.9,-1.9]:
				var v:=w.rotated(Vector3.UP,a*side)
				if clear.call(v):goal=v;break
			stuck+=.05
			if stuck>1.:side=-side;stuck=0.
	f.wish=goal*k;return false
func _ally(dt:float)->void:
	var s=f.stage;var p:Fighter=s.player
	if f.st in[Fighter.S.HELD]:
		if randf()<dt*5.:f.want("atk")
		return
	if f.st==Fighter.S.GRAB:
		if cd<=0.:cd=.35;f.want("atk" if f.knees<2 else "str")
		return
	if f.st==Fighter.S.BLOCK:
		if blk<=0.:f.block(false)
		return
	if f.st==Fighter.S.ATK:
		if randf()<dt*9.:f.want("atk")
		return
	if f.st!=Fighter.S.MOVE:return
	if th<=0.:
		th=.22;var e:=_near(1,13. if not f.is_player else 40.)
		if e and not f.is_player and e.global_position.distance_to(p.global_position)>12.:e=null
		f.tgt=e
		if f.hp<f.hpm*.45 or f.is_player:
			var it:Node3D=s.nearest_item(f.global_position,9. if f.hp<f.hpm*.6 else 3.5)
			if it:foe=null;f.run=true;_to(it.global_position,.1);th=.1;return
	var e2:=f.tgt
	if e2 and is_instance_valid(e2) and not f.is_player: # turnos: como mucho dos aliados a la vez sobre el mismo rival
		var n:=0;var me:=e2.global_position.distance_to(f.global_position)
		for a:Fighter in s.heroes:
			if a!=f and a.tgt==e2 and a.alive() and(a.is_player or a.st==Fighter.S.ATK or a.global_position.distance_to(e2.global_position)<me):n+=1
		if n>=2 and f.st==Fighter.S.MOVE:
			var an:float=float(s.heroes.find(f))*1.3+s.tme*.25;f.run=me>5.;_to(e2.global_position+Vector3(cos(an),0,sin(an))*3.1,.4,.8);return
	if e2==null or not is_instance_valid(e2) or not e2.alive():
		f.tgt=null
		if f.is_player:
			var gx:float=s.goal_x();f.run=true
			if absf(gx-f.global_position.x)>1.:_to(Vector3(gx,0,clampf(f.global_position.z,-3.,3.)),.5)
			else:f.wish=Vector3.ZERO
			return
		var i:int=s.heroes.find(f);var o:Vector3=p.global_position-Vector3(p.velocity.x,0,p.velocity.z)*.1+Basis(Vector3.UP,.5+i*1.35)*Vector3(0,0,-2.1-.25*i);var d:=o.distance_to(f.global_position);f.run=d>2.6 or f.wish.length()>.9
		if d>1.1 or(f.wish.length()>.1 and d>.5):_to(o,.5,clampf(d*.5,.45,1.))
		else:f.wish=Vector3.ZERO
		return
	for e:Fighter in s.fighters: # reaccion defensiva
		if e.team==1 and e.st==Fighter.S.ATK and e.tgt==f and e.tm<.12 and e.global_position.distance_to(f.global_position)<2.4 and randf()<.30:
			if randf()<.55:f.block(true);blk=.6
			else:f.wish=(f.global_position-e.global_position).normalized().rotated(Vector3.UP,side);f.want("dodge")
			return
	var dd:=f.tgt_dist();f.run=true
	if scd<=0. and f.en>=50. and dd<5. and(e2.boss or Special.foes(f,5.).size()>=2):scd=randf_range(6.,11.);f.want("spec");return
	if f.is_player and s.team_e>=100. and s.combat and Special.foes(f,7.).size()>=2:s.team_attack();return
	if dd>1.5+e2.rad:_to(e2.global_position+(f.global_position-e2.global_position).normalized()*1.,.3)
	else:
		f.wish=Vector3.ZERO
		if cd<=0.:cd=randf_range(.12,.4) if f.is_player else randf_range(.3,.9);f.want(["atk","atk","atk","str"][randi()%4]);if e2.st==Fighter.S.STUN and not e2.boss and randf()<.6:f.want("str")
func _drop()->void:
	if token:token=false;f.stage.tokens-=1
func _enemy(dt:float)->void:
	var s=f.stage
	if f.st in[Fighter.S.HIT,Fighter.S.DOWN,Fighter.S.DEAD,Fighter.S.STUN]:_drop();return
	if f.st==Fighter.S.GRAB:
		if f.hold_t>.75 and f.ch.clip!="throw":f.wish=f.fwd().rotated(Vector3.UP,1.2);f.want("str")
		return
	if f.st==Fighter.S.BLOCK:
		if blk<=0.:f.block(false)
		return
	if f.st!=Fighter.S.MOVE:return
	if th<=0.:
		th=randf_range(.3,.6)
		if foe==null or not is_instance_valid(foe) or not foe.alive() or randf()<.12:foe=_near(0) if randf()<.45 else(s.player if s.player.alive() else _near(0))
		if randf()<.25:side=-side
	if foe==null or not is_instance_valid(foe):f.wish=Vector3.ZERO;return
	f.tgt=foe;var d:=f.tgt_dist();var ai:String=f.def.ai;var hard:float=s.hard
	if s.lock.size()==2 and(f.global_position.x<s.lock[0] or f.global_position.x>s.lock[1]):f.run=true;_to(Vector3(clampf(f.global_position.x,s.lock[0]+1.5,s.lock[1]-1.5),0,clampf(f.global_position.z,-3,3)));return
	if foe.st==Fighter.S.ATK and d<2. and foe.tgt==f and foe.tm<.1:
		var r:=randf()
		if r<float(f.def.get("dodge",0.))*.6:f.wish=(f.global_position-foe.global_position).normalized().rotated(Vector3.UP,side*.9);f.want("dodge");f.buf="";f._dodge();return
		elif r<.10+.06*hard and ai!="heavy":f.block(true);blk=.7;return
	if f.def.has("pj") and scd<=0. and d>2.6 and d<11.:
		scd=randf_range(2.6,4.6)/(.8+.2*hard);_shoot();return
	if f.def.get("buff",false) and scd<=0.:
		scd=9.;f.ch.play("shout",.1);f.set_st(Fighter.S.HIT);f.mv={t=.9};Snd.voice(f,"kiai");Fx.wave(s,f.global_position,Color(1,.4,.9),3.5)
		for e:Fighter in s.fighters:
			if e.team==1 and e.global_position.distance_to(f.global_position)<7.:e.buff=5.
		return
	if f.def.get("charge",false) and scd<=0. and d>4. and d<10.:scd=randf_range(3.,5.);f.start("side",.8);f.magnet=(foe.global_position-f.global_position).normalized()*13.;f.ch.play("side",.1,.7);return
	if cd<=0. and not token and s.tokens<s.max_tokens:token=true;s.tokens+=1;chain=1+randi()%(2 if ai!="fast" else 3)
	if token and d>9.:_drop()
	if token:
		f.run=true;var reach:=1.35+foe.rad+(.35 if f.wp.size()>0 else 0.)
		if d>reach:
			if ai=="team":_to(foe.global_position-foe.fwd()*1.1+foe.fwd().rotated(Vector3.UP,1.5*side)*.4,.3)
			else:_to(foe.global_position,.4)
		else:
			f.wish=Vector3.ZERO;var a:String=f.def.at[randi()%f.def.at.size()]
			if a=="grabthrow":
				if foe.st==Fighter.S.MOVE and foe.invuln<=0. and foe.team==0:foe.esc=0;f.grab_start(foe)
				a="cross"
			if f.st==Fighter.S.MOVE:f.start(a,.86+.07*hard)
			chain-=1
			if chain<=0:_drop();cd=randf_range(1.1,2.4)/(.75+.25*hard)
	else:
		var keep:=5.8 if ai=="range" else(3.8 if ai=="fast" else 3.)
		var v:=f.global_position-foe.global_position;v.y=0;var a:=v.normalized().rotated(Vector3.UP,side*.35)*keep;f.run=d>keep+2.5;_to(foe.global_position+a,.35,.9)
func _shoot()->void:
	var pj:String=f.def.pj;f.start("swing2" if pj!="babucha" else "kick",1.1);f.mv.h=[9.,9.];f.magnet=Vector3.ZERO;var sid:=f.sid;await f.get_tree().create_timer(.24,false,true).timeout
	if not is_instance_valid(f) or f.sid!=sid or foe==null or not is_instance_valid(foe):return
	var p:=f.ch.bone("handR");var t:=foe.center()+foe.velocity*.25;var g:float=Proj.T[pj].g
	if g>0.:Proj.shoot(f.stage,pj,f,p,Proj.lob(p,Vector3(t.x,.2,t.z),g,.75))
	else:Proj.shoot(f.stage,pj,f,p,(t-p).normalized()*10.5)
	Snd.sfx("throw",p)
# ------------------------------------------------------------------ jefes
func next_phase()->void: Boss.phase(f)
func _boss(_dt:float)->void:
	if f.st!=Fighter.S.MOVE:return
	var s=f.stage
	if th<=0.:th=.8;foe=s.player if s.player.alive() and randf()<.6 else _near(0)
	if foe==null or not is_instance_valid(foe) or not foe.alive():f.wish=Vector3.ZERO;foe=_near(0);return
	f.tgt=foe;var d:=f.tgt_dist()
	if scd<=0.:
		var M:Array=f.def.moves[mini(f.phase,f.def.moves.size()-1)];scd=randf_range(3.4,5.4)-.7*f.phase;Boss.run(f,M[randi()%M.size()]);return
	f.run=d>4.
	if d>1.5+f.rad+foe.rad*.5:_to(foe.global_position,.4)
	elif cd<=0.:
		f.wish=Vector3.ZERO;f.start(f.def.at[randi()%f.def.at.size()],.95+.08*f.phase);chain+=1;cd=.15 if chain%3!=0 else randf_range(.7,1.3)
	else:f.wish=Vector3.ZERO
