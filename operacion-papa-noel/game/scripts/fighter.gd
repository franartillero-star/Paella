class_name Fighter extends CharacterBody3D
## Luchador: estados, golpes, fisicas de impacto, agarres, armas. Lo usan heroes, enemigos y jefes.
signal died(f)
enum S{MOVE,ATK,AIR,HIT,DOWN,UP,GRAB,HELD,BLOCK,DODGE,SPEC,WIN,DEAD,CINE,STUN}
const GRAV:=17.
var id:="";var def:Dictionary;var team:=0;var hp:=100.;var hpm:=100.;var en:=30.;var ch:Chara;var stage;var brain:Brain
var st:=S.MOVE;var tm:=0.;var yaw:=0.;var wish:=Vector3.ZERO;var run:=true;var tgt:Fighter;var is_player:=false;var boss:=false;var elite:=false
var mv:={};var mvn:="";var hits:={};var combo:=0;var combo_t:=0.;var buf:="";var buf_t:=0.;var stop:=0.;var invuln:=0.;var posture:=0.;var post_t:=0.;var holding:Fighter;var holder:Fighter;var hold_t:=0.;var knees:=0
var thrower:Fighter;var thit:={};var bounced:=false;var sid:=0;var landed:=false;var ko_t:=0.;var guard:=1.;var wp:={};var wpn:Node3D;var steps:=0.;var rad:=.36;var act_dir:=Vector3.RIGHT;var magnet:=Vector3.ZERO;var phase:=0;var freeze:=0.;var buff:=0.;var dead_done:=false;var air_hit:=false;var streak:=0;var streak_t:=0.;var perfect:=0.;var esc:=0
var stats:={dealt=0.,kos=0,throws=0}
func setup(s,cid:String,t:int,d:Dictionary,q:int,sc:=1.)->void:
	stage=s;id=cid;team=t;def=d.duplicate(true);hpm=d.hp;hp=hpm;ch=Chara.new();add_child(ch);ch.setup(cid,q if t==0 else maxi(q-1,0),sc)
	rad=.36*sc*(1.25 if d.get("ai","") in["heavy","boss"] else 1.);collision_layer=2;collision_mask=1|4|8;floor_snap_length=.25;floor_max_angle=.8
	var c:=CollisionShape3D.new();var k:=CapsuleShape3D.new();k.radius=rad*.85;k.height=maxf(ch.height,rad*2.1);c.shape=k;c.position.y=k.height/2.;add_child(c)
	brain=Brain.new();brain.f=self
	if def.has("wp"):give(def.wp)
func fwd()->Vector3: return Vector3(sin(yaw),0,cos(yaw))
func alive()->bool: return st!=S.DEAD and hp>0.
func hittable()->bool: return st!=S.DEAD and invuln<=0. and st not in[S.UP,S.CINE,S.WIN] and not(st==S.DOWN and landed)
func busy()->bool: return st not in[S.MOVE,S.BLOCK]
func center()->Vector3: return global_position+Vector3(0,ch.height*.6,0)
func set_st(s:int)->void:
	if st==S.GRAB and s!=S.GRAB and holding and s!=S.ATK:_release()
	st=s;tm=0.;sid+=1
	if s!=S.ATK:mv={};ch.pose.ik.clear()
func turn(d:Vector3,dt:=1.,k:=60.)->void:
	d.y=0
	if d.length_squared()>.0005:yaw=lerp_angle(yaw,atan2(d.x,d.z),1.-exp(-k*dt))
func want(a:String)->void: buf=a;buf_t=.28
# ---------------------------------------------------------------- bucle
func _physics_process(dt:float)->void:
	if stage==null:return
	if stop>0.:
		stop-=dt/maxf(Engine.time_scale,.05);ch.ap.speed_scale=0.
		if stop<=0.:ch.ap.speed_scale=mv.get("sp",1.) if st==S.ATK else 1.
		return
	if is_on_floor():ch.ground=global_position.y
	tm+=dt;buf_t-=dt;invuln-=dt;combo_t-=dt;post_t-=dt;buff-=dt;streak_t-=dt;perfect-=dt
	if buf_t<=0.:buf=""
	if post_t<=0.:posture=0.
	if combo_t<=0. and st!=S.ATK:combo=0
	if streak_t<=0.:streak=0
	if freeze>0.:
		freeze-=dt;ch.ap.speed_scale=0.;velocity=Vector3(0,velocity.y-GRAV*dt,0);move_and_slide()
		if freeze<=0.:ch.ap.speed_scale=1.;ch.glow(Color.BLACK,0.);Fx.shards(stage,center(),Color(.6,.85,1),10)
		return
	if st!=S.DEAD and st!=S.CINE and st!=S.WIN:brain.tick(dt)
	match st:
		S.MOVE:_move(dt)
		S.BLOCK:_block(dt)
		S.ATK:_attack(dt)
		S.AIR:_air(dt)
		S.HIT:
			_slow(dt,7.)
			if tm>mv.get("t",.36):set_st(S.MOVE)
		S.STUN:
			_slow(dt,8.);ch.play("stun",.15)
			if tm>1.7:posture=0.;set_st(S.MOVE)
		S.DOWN:_down(dt)
		S.UP:
			_root(dt)
			if ch.done():invuln=.45;set_st(S.MOVE)
		S.GRAB:_grab(dt)
		S.HELD:
			velocity=Vector3.ZERO
			if holder==null or not is_instance_valid(holder) or holder.holding!=self:holder=null;set_st(S.MOVE)
			elif team==0 and buf!="":
				buf="";esc+=1;ch.pose.hit(Vector3(randf()-.5,0,1),3.)
				if esc>5:esc=0;var h:=holder;h._release(false);h.set_st(S.STUN);h.velocity=h.global_position-global_position;invuln=.6;Fx.text(stage,center(),"¡ZAFADO!",Color(.5,1,.6))
		S.DODGE:
			var k:=clampf(1.-tm/.62,0,1);velocity.x=act_dir.x*(9.5*k+1.);velocity.z=act_dir.z*(9.5*k+1.);velocity.y-=GRAV*dt
			if tm>.56:set_st(S.MOVE)
		S.SPEC:_slow(dt,9.)
		S.DEAD:_dead(dt)
		S.WIN,S.CINE:_slow(dt,8.)
	if st!=S.HELD:
		_separate(dt);var v0:=velocity;move_and_slide();_props(v0)
		if stage.lock.size()==2 and (team==0 or st!=S.MOVE):global_position.x=clampf(global_position.x,stage.lock[0]+.3,stage.lock[1]-.3)
	if global_position.y<-2.:global_position.y=.1;velocity.y=0
	ch.rotation.y=yaw;_look();_steps(dt)
	if buff>0. and Engine.get_physics_frames()%12==0:Fx.spark(stage,center()+Vector3(randf()-.5,randf()-.5,randf()-.5),Color(1,.7,.2),2,1.)
func _slow(dt:float,k:float)->void:
	velocity.x=lerpf(velocity.x,0.,1.-exp(-k*dt));velocity.z=lerpf(velocity.z,0.,1.-exp(-k*dt));velocity.y-=GRAV*dt
func _root(dt:float,k:=1.)->void:
	var r:=ch.rootstep();var b:=Basis(Vector3.UP,yaw);var d:=b*Vector3(r.x,0,r.y)*k/maxf(dt,.001);velocity.x=d.x;velocity.z=d.z;velocity.y-=GRAV*dt
func _look()->void:
	var t:=tgt if tgt and is_instance_valid(tgt) and tgt.alive() else null;var ok:=t!=null and st in[S.MOVE,S.BLOCK,S.ATK,S.GRAB] and global_position.distance_to(t.global_position)<8.
	ch.pose.look_w=1. if ok else 0.
	if ok:ch.pose.look=t.global_position+Vector3(0,t.ch.height*.9,0)
func _steps(dt:float)->void:
	if st==S.MOVE and is_on_floor():
		steps+=Vector2(velocity.x,velocity.z).length()*dt
		if steps>(1.35 if ch.clip=="run" else .72):steps=0.;Snd.sfx("step",global_position,-14. if team==1 else -9.,.12);if ch.clip=="run":Fx.dust(stage,global_position,1,.35)
func _separate(dt:float)->void:
	if st in[S.DOWN,S.DEAD,S.AIR]:return
	for o:Fighter in stage.fighters:
		if o==self or o.st in[S.DOWN,S.DEAD,S.HELD] or o==holding:continue
		var d:=global_position-o.global_position;d.y=0;var m:=rad+o.rad+.06;var l:=d.length()
		if l<m:velocity+=(d/l if l>.01 else Vector3(randf()-.5,0,randf()-.5))*(m-l)*9.*(1.6 if o.boss else 1.)
func _props(v0:Vector3)->void:
	for i in get_slide_collision_count():
		var c:=get_slide_collision(i);var o:=c.get_collider()
		if o is RigidBody3D:
			var p:=-c.get_normal();p.y=0;o.apply_impulse(p*clampf(v0.length(),0.,6.)*.35*minf(o.mass,8.)*.2,c.get_position()-o.global_position)
			if st==S.DOWN and v0.length()>4. and o.has_method("smash"):o.smash(p,thrower)
		elif st==S.DOWN and thrower and not bounced and absf(c.get_normal().y)<.4 and v0.length()>4.:
			bounced=true;var n:=c.get_normal();velocity=n*2.8+Vector3(0,3.,0);hp-=10.;Fx.ring(stage,c.get_position(),Color(1,.9,.6),1.2);Snd.sfx("wall",global_position);stage.shake(.35);Fx.num(stage,center(),10,Color(1,.6,.2));Fx.dust(stage,c.get_position(),8,1.)
			if hp<=0.:_die(n)
# ---------------------------------------------------------------- movimiento
func _speed()->float: return float(def.spd)*(1.25 if buff>0. else 1.)
func _move(dt:float)->void:
	if is_player or team==0:
		if _consume():return
	var sp:=_speed()*(1. if run else .42);var v:=wish.limit_length(1.)*sp;var a:=1.-exp(-(13. if wish.length()>.1 else 16.)*dt)
	var pv:=velocity;velocity.x=lerpf(velocity.x,v.x,a);velocity.z=lerpf(velocity.z,v.z,a);velocity.y-=GRAV*dt
	var acc:=(velocity-pv)/maxf(dt,.001);var l:=Basis(Vector3.UP,-yaw)*Vector3(acc.x,0,acc.z);ch.pose.lean=ch.pose.lean.lerp(Vector3(clampf(-l.x*.012,-.2,.2),0,clampf(l.z*.010,-.12,.18)),1.-exp(-8.*dt))
	var s:=Vector2(velocity.x,velocity.z).length();var bk:=false
	if tgt and is_instance_valid(tgt) and not run and wish.length()>.1:turn(tgt.global_position-global_position,dt,10.);bk=velocity.dot(fwd())<-.2
	elif wish.length()>.12:turn(wish,dt,13.)
	elif tgt and is_instance_valid(tgt) and not is_player and tgt.alive() and team==1:turn(tgt.global_position-global_position,dt,8.)
	var h:=ch.hip
	if s<.35:ch.play("idle" if stage.combat or team==1 else "calm",.2)
	elif bk:ch.play("back",.18,clampf(s/(1.47*h),.6,2.))
	elif s<2.3:ch.play("sneak" if def.get("ai","")=="fast" and team==1 and not run else "walk",.18,clampf(s/(1.25*h if ch.clip!="sneak" else .65*h),.5,2.2))
	else:ch.play("run",.16,clampf(s/(4.4*h),.6,1.6))
	if not is_on_floor() and velocity.y<-3.:set_st(S.AIR);ch.play("fall",.2);air_hit=false
func _consume()->bool:
	var b:=buf
	if b=="":return false
	buf=""
	match b:
		"atk":
			if not wp.is_empty():start(["swing","swing2","wsmash"][combo%3])
			elif is_player and _can_grab(true):grab_start(tgt)
			elif velocity.length()>_speed()*.85 and tgt_dist()>2.2 and combo==0:start(def.dash)
			else:start(def.combo[combo%def.combo.size()])
		"str":
			if not wp.is_empty():start("wsmash")
			elif _can_grab(true):grab_start(tgt)
			else:start(def.strong)
		"jump":velocity.y=6.6;set_st(S.AIR);ch.play("jump",.06,1.3);Snd.sfx("jump",global_position,-6);air_hit=false;Fx.dust(stage,global_position,3,.5)
		"dodge":_dodge()
		"spec":return Special.use(self)
		"grab":
			if stage.pick(self):pass
			elif _can_grab(false):grab_start(tgt)
		_:return false
	return st!=S.MOVE
func tgt_dist()->float:
	if tgt==null or not is_instance_valid(tgt):return 99.
	var d:=tgt.global_position-global_position;d.y=0;return d.length()
func _dodge()->void:
	act_dir=wish.normalized() if wish.length()>.2 else -fwd();yaw=atan2(act_dir.x,act_dir.z);set_st(S.DODGE);invuln=.42;perfect=.22;ch.play("roll",.06,1.25);Snd.sfx("whoosh",global_position,-6);Fx.dust(stage,global_position,4,.6)
func _block(dt:float)->void:
	_slow(dt,12.);ch.play("block",.1)
	if tgt and is_instance_valid(tgt):turn(tgt.global_position-global_position,dt,14.)
	guard=minf(1.,guard+dt*.08)
	if buf=="atk" and _can_grab(false):buf="";set_st(S.MOVE);grab_start(tgt)
	elif buf in["dodge","str","spec"]:set_st(S.MOVE)
func block(on:bool)->void:
	if on and st==S.MOVE and is_on_floor():set_st(S.BLOCK);ch.expr("esfuerzo")
	elif not on and st==S.BLOCK:set_st(S.MOVE);ch.expr("calma")
func _air(dt:float)->void:
	velocity.y-=GRAV*dt
	if mv.is_empty():
		var v:=wish.limit_length(1.)*_speed();velocity.x=lerpf(velocity.x,v.x,1.-exp(-3.*dt));velocity.z=lerpf(velocity.z,v.z,1.-exp(-3.*dt))
		if wish.length()>.2:turn(wish,dt,8.)
		if velocity.y<0. and ch.clip=="jump":ch.play("fall",.2)
		if buf in["atk","str"] and not air_hit:
			buf="";air_hit=true;_target(3.6);if tgt and tgt_dist()<3.6:turn(tgt.global_position-global_position)
			mv=Data.MV.jumpkick.duplicate();mv.sp=.85;mvn="jumpkick";hits.clear();ch.play("jumpkick",.05,.85);ch.expr("grito");var f:=fwd();velocity.x=f.x*6.5;velocity.z=f.z*6.5;velocity.y=maxf(velocity.y,1.2);tm=0.;Snd.sfx("whoosh",global_position,-4)
	elif tm>mv.h[0] and tm<mv.h[1]:_strike()
	if is_on_floor() and velocity.y<=0. and tm>.08:
		mv={};set_st(S.MOVE);ch.play("land",.06,1.4);Snd.sfx("land",global_position,-8);Fx.dust(stage,global_position,4,.6);ch.expr("calma")
# ---------------------------------------------------------------- ataque
func _target(r:=3.2)->void:
	var best:=1e9;var o:Fighter=null;var d0:=wish.normalized() if wish.length()>.2 else fwd()
	for e:Fighter in stage.fighters:
		if e.team==team or not e.alive() or e.st==S.HELD:continue
		var d:=e.global_position-global_position;d.y=0;var l:=d.length()
		if l>r:continue
		var c:=l*(1.6-d.normalized().dot(d0))+(1.5 if e.st==S.DOWN else 0.)
		if c<best:best=c;o=e
	if o:tgt=o
	elif is_player:tgt=null
func start(n:String,spd:=1.)->bool:
	if not Data.MV.has(n):return false
	if team==0:_target(3.4 if is_player else 2.6)
	mv=Data.MV[n].duplicate();mvn=n;st=S.ATK;tm=0.;sid+=1;hits.clear();var k:=float(def.asp)*spd*(1.2 if buff>0. else 1.);mv.sp=float(mv.v)*k
	if tgt and is_instance_valid(tgt) and tgt_dist()<3.4:turn(tgt.global_position-global_position)
	elif wish.length()>.2:turn(wish)
	magnet=Vector3.ZERO
	if tgt and is_instance_valid(tgt):
		var d:=tgt.global_position-global_position;d.y=0;var l:=d.length();var ideal:=(rad+tgt.rad)+.18+(.25 if mv.r>1.5 else 0.)
		if l<3.3:magnet=d.normalized()*clampf(l-ideal,-.3,2.0)/maxf(.12,mv.h[0]/mv.sp)
	ch.play(mv.c,.07,mv.sp);ch.expr("esfuerzo" if mv.k in["l","m"] else "grito");Snd.sfx("whoosh",global_position,-9 if mv.k=="l" else -5)
	if team==0 and mv.k in["k","u"] and randf()<.5:Snd.voice(self,"kiai")
	elif team==1 and randf()<.18:Snd.voice(self,"kiai")
	return true
func _attack(dt:float)->void:
	var t:=ch.time();var pre:=t<float(mv.h[0]);_root(dt,.35)
	if pre:
		velocity.x+=magnet.x;velocity.z+=magnet.z
		if tgt and is_instance_valid(tgt) and tgt_dist()<3.5:turn(tgt.global_position-global_position,dt,12.)
	elif t<float(mv.h[1]):
		if mv.has("adv"):var f:Vector3=(tgt.global_position-global_position).normalized() if tgt and is_instance_valid(tgt) else fwd();velocity.x+=f.x*mv.adv;velocity.z+=f.z*mv.adv
		_strike()
		if mv.is_empty():return
	elif mv.has("quake") and not mv.get("q",false):mv.q=true;stage.shake(mv.quake);Fx.dust(stage,global_position+fwd()*1.1,8,1.);Snd.sfx("slam",global_position,-6)
	if t>float(mv.e):
		if team==0 and buf!="":
			if buf in["atk","str"]:combo=combo+1 if hits.size()>0 or true else 0;combo_t=.7
			var c:=combo;set_st(S.MOVE);combo=c;ch.expr("calma");_consume();return
		if ch.done() or t>float(mv.e)+.22:combo+=1;combo_t=.45;set_st(S.MOVE);ch.expr("calma")
func _limb()->String:
	var b:="handR";var m:=-9.;var f:=fwd()
	for n in["handL","handR","footL","footR"]:
		var v:=(ch.bone(n)-global_position);var d:=v.dot(f)+(.1 if n.begins_with("foot") and v.y>.5 else 0.)
		if d>m:m=d;b=n
	return b
func _strike()->void:
	var now:=ch.time();var limb:=_limb();var arc:=cos(deg_to_rad(minf(float(mv.get("arc",110.)),360.)*.5))
	for e:Fighter in stage.fighters.duplicate():
		if mv.is_empty():return
		if e.team==team or not e.hittable():continue
		if hits.has(e) and (not mv.has("multi") or now-hits[e]<mv.multi):continue
		var d:=e.global_position-global_position;var dy:=d.y;d.y=0;var l:=d.length()
		if l>float(mv.r)*ch.mscale+e.rad*.6 or absf(dy)>1.7:continue
		if l>.5 and arc>-.99 and d.normalized().dot(fwd())<arc:continue
		hits[e]=now;var p:=ch.bone(limb) if wp.is_empty() else e.center().lerp(ch.bone("handR"),.35);p=p.lerp(Vector3(e.global_position.x,p.y,e.global_position.z)-d.normalized()*e.rad*.6,.6)
		if arc>-.99:ch.pose.ik={limb:[p,.65]}
		var dm:=float(mv.d)*float(def.pw)*(1.25 if buff>0. else 1.)*(1.+.06*mini(combo,6))
		if not wp.is_empty():dm*=float(wp.d)
		var r:=e.take(dm,mv.k,d.normalized() if l>.05 else fwd(),self,float(mv.f),p,mv.s)
		if r and not wp.is_empty() and mvn in["swing","swing2","wsmash"]:
			if team==0:
				wp.u-=1
				if wp.u<=0:drop_weapon(true)
	for o in stage.breakables():
		if mv.is_empty():return
		if hits.has(o):continue
		var d:Vector3=o.global_position-global_position;d.y=0
		if d.length()<float(mv.r)+.55 and (d.length()<.6 or d.normalized().dot(fwd())>.1):hits[o]=now;o.smash(d.normalized(),self)
func take(dm:float,k:String,dir:Vector3,by:Fighter,force:=3.,p:=Vector3.INF,snd:="hit2")->bool:
	if not hittable():
		if st==S.DODGE and perfect>0. and team==0 and is_player:perfect=0.;stage.slow(.35,.45);en=minf(100.,en+15.);Fx.text(stage,center(),"¡ESQUIVA!",Color(.5,.9,1))
		return false
	if p==Vector3.INF:p=center()
	if st==S.BLOCK and dir.dot(fwd())<.3 and k!="x":
		guard-=dm*.012;velocity+=dir*force*.7;Fx.ring(stage,p,Color(.6,.8,1),.7);Snd.sfx("block",p);stop=.05;ch.pose.hit(Vector3(0,0,-1),2.);hp=maxf(1.,hp-dm*.08*(1. if team==0 else .5));en=minf(100.,en+3.)
		if by:by.stop=.06
		if guard<=0.:guard=1.;set_st(S.STUN);Fx.text(stage,center(),"¡GUARDIA ROTA!",Color(1,.5,.3))
		return true
	dm=dm/float(def.df)*stage.dmg_mul(self,by);hp-=dm;stats.dealt+=0.;var big:=k in["k","u"]
	if by and is_instance_valid(by):
		by.stats.dealt+=dm;by.en=minf(100.,by.en+(3.2 if by.team==0 else 0.));if by.team==0:stage.team_e=minf(100.,stage.team_e+dm*.075);stage.combo_hit(by)
		if holder==null and team==1 and randf()<.35:brain.aggro(by)
	if team==0:en=minf(100.,en+dm*.25)
	var hs:=.045 if k=="l" else(.07 if k=="m" else .10)
	if by and is_instance_valid(by):by.stop=hs
	stop=hs*1.1;ch.hurt=1.;Fx.hit(stage,p,dir,big,Color(1,.8,.35) if team==1 else Color(1,.4,.3));Fx.num(stage,center()+Vector3(randf()-.5,.5,0)*.5,dm,Color(1,.95,.7) if team==1 else Color(1,.35,.3),big);Snd.sfx(snd,p);if is_player or(by and is_instance_valid(by) and by.is_player):stage.shake(.10 if k=="l" else(.18 if k=="m" else .32));stage.rumble(.3 if not big else .7)
	var ld:=Basis(Vector3.UP,-yaw)*dir;ch.pose.hit(Vector3(ld.x,-ld.x*.6,ld.z),5. if not big else 8.);ch.expr("dolor");if randf()<.4:Snd.voice(self,"pain")
	if hp<=0.:hp=0.;_die(dir,force);return true
	if st==S.HELD:
		return true
	posture+=dm;post_t=2.6;streak+=1;streak_t=1.2;var arm:=float(def.get("armor",0.));if elite:arm=maxf(arm,.4)
	if boss:
		_boss_hit(dm);if posture<hpm*.11:return true
		posture=0.;set_st(S.STUN);Fx.text(stage,center(),"¡ATURDIDO!",Color(1,.9,.3));return true
	if arm>0. and st in[S.ATK,S.SPEC,S.MOVE,S.BLOCK] and posture<hpm*.45*arm and not(k=="u" and arm<.5):velocity+=dir*force*.2;return true
	if st==S.GRAB:_release()
	if k in["k","u"] or st==S.AIR or st==S.DOWN:launch(dir*force*(1. if k!="u" else .5)+Vector3(0,3.4 if k!="u" else 6.4,0))
	elif team==1 and posture>hpm*.55 and st!=S.STUN:posture=0.;set_st(S.STUN);velocity=dir*force
	elif st==S.STUN and k=="l":velocity=dir*force*.5
	else:
		set_st(S.HIT);mv={t=.34 if k=="l" else .5};ch.play("hitC" if k=="m" else["hitA","hitB"][randi()%2],.04);velocity=Vector3(dir.x*force,velocity.y,dir.z*force)
		if ch.pose:turn(-dir,1.,1.2)
		if team==0 and streak>3:invuln=.7;streak=0
	return true
func _boss_hit(_d:float)->void:
	var n:=int(def.get("ph",1));var want_p:=clampi(int((1.-hp/hpm)*n),0,n-1)
	if want_p>phase:phase=want_p;brain.next_phase()
func launch(v:Vector3)->void:
	if holder:holder._release(false)
	if holding:_release()
	set_st(S.DOWN);landed=false;bounced=false;velocity=v;var h:=Vector3(v.x,0,v.z)
	if h.length()>.5:turn(-h)
	ch.play("knock",.06,1.);global_position.y+=.05
func _down(dt:float)->void:
	velocity.y-=GRAV*dt
	if not landed:
		if ch.time()>.40:ch.ap.speed_scale=.02
		if thrower:
			for e:Fighter in stage.fighters:
				if e!=self and e.team==team and not thit.has(e) and e.hittable() and e.st!=S.DOWN and e.global_position.distance_to(global_position)<1.15:thit[e]=1;e.take(14.*float(thrower.def.pw),"k",velocity.normalized()*Vector3(1,0,1),thrower,4.)
			if velocity.length()>5. and Engine.get_physics_frames()%3==0:Fx.dust(stage,center(),1,.4)
		if is_on_floor() and velocity.y<=0. and tm>.12:
			landed=true;ch.ap.speed_scale=1.2;Snd.sfx("fall",global_position,-3);Fx.dust(stage,global_position,7,.9);stage.shake(.12);tm=0.;ko_t=.55 if team==0 else randf_range(.7,1.2)
	else:
		_slow(dt,6.)
		if tm>ko_t+.35:thrower=null;thit.clear();set_st(S.UP);ch.play("getup",.15,1.75 if team==0 else 1.35);ch.expr("calma")
func _die(dir:Vector3,force:=4.)->void:
	if holder:holder._release(false)
	if holding:_release()
	drop_weapon()
	set_st(S.DEAD);landed=false;ko_t=0.;Snd.voice(self,"ko");ch.expr("dolor")
	if tgt and is_instance_valid(tgt) and team==1:tgt.stats.kos+=1
	velocity=dir*(force+2.)+Vector3(0,4.2,0)
	var hv:=Vector3(velocity.x,0,velocity.z);if hv.length()>.3:turn(-hv)
	if team==1 and not boss and stage.q>0 and stage.ragdolls<stage.q*2:
		stage.ragdolls+=1;dead_done=true;collision_layer=0;ch.ragdoll(velocity*1.05);velocity=Vector3.ZERO;set_physics_process(false);get_tree().create_timer(2.4).timeout.connect(_gone.bind(true))
	else:ch.play("knock",.06,1.);global_position.y+=.05
	died.emit(self)
func _dead(dt:float)->void:
	velocity.y-=GRAV*dt;ko_t+=dt
	if not landed:
		if ch.time()>.40:ch.ap.speed_scale=.02
		if is_on_floor() and velocity.y<=0. and tm>.12:landed=true;ch.ap.speed_scale=1.2;Snd.sfx("fall",global_position,-2);Fx.dust(stage,global_position,8,1.)
	else:_slow(dt,6.)
	if team==1 and not boss and not dead_done and ko_t>2.:dead_done=true;_gone(false)
	elif team==0 and not stage.over:
		if ko_t>14.:revive(.45)
func revive(f:float)->void:
	hp=hpm*f;set_st(S.UP);ch.play("getup",.2,1.3);invuln=2.5;ch.expr("calma");Fx.ring(stage,global_position+Vector3(0,.2,0),Color(.5,1,.6),1.8);Snd.sfx("heal",global_position)
func _gone(r:bool)->void:
	if not is_inside_tree():return
	if r:stage.ragdolls-=1
	Fx.poof(stage,ch.bone("hips"),Color(.75,.9,1));var t:=ch.vanish(.5);t.finished.connect(func():stage.remove(self))
# ---------------------------------------------------------------- agarres y lanzamientos
func _can_grab(stunned:bool)->bool:
	_target(1.7)
	if tgt==null or not is_instance_valid(tgt) or tgt_dist()>1.55+tgt.rad or tgt.boss or tgt.st not in[S.MOVE,S.HIT,S.STUN,S.ATK] or not tgt.is_on_floor():return false
	if stunned:return tgt.st==S.STUN
	return float(tgt.def.get("armor",0.))<.5 or tgt.st==S.STUN or float(def.pw)>1.2
func grab_start(o:Fighter)->void:
	set_st(S.GRAB);holding=o;o.set_st(S.HELD);o.holder=self;hold_t=0.;knees=0;turn(o.global_position-global_position);ch.play("grab",.08);Snd.sfx("grab",global_position);ch.expr("furia");o.ch.expr("sorpresa");o.ch.play("scared",.15,1.4)
func _grab(dt:float)->void:
	_slow(dt,14.);hold_t+=dt
	if holding==null or not is_instance_valid(holding) or holding.st!=S.HELD:holding=null;ch.pose.ik.clear();set_st(S.MOVE);return
	if ch.clip=="throw":
		var k:=ch.time()
		if k<.22:_hold(dt)
		elif holding:
			var o:=holding;var d:=act_dir;holding=null;o.holder=null;ch.pose.ik.clear();o.thrower=self;o.thit.clear();o.st=S.MOVE;o.launch(d*(8.2*clampf(float(def.pw),.9,1.3))+Vector3(0,4.2,0));o.hp-=8.*float(def.pw);Fx.num(stage,o.center(),8.*float(def.pw),Color(1,.8,.3));Snd.sfx("throw",global_position);stats.throws+=1;stage.team_e=minf(100.,stage.team_e+5.);stage.assist(self,o)
			if o.hp<=0.:o.hp=0.;o._die(d,7.)
			set_st(S.ATK);mv=Data.MV.jab.duplicate();mv.h=[9.,9.];mv.e=.42;mv.sp=1.
		return
	_hold(dt)
	if ch.clip=="body":
		if ch.time()>.12 and not mv.get("done",false):mv={done=true};holding.take(9.*float(def.pw),"h",fwd(),self,0.,holding.center(),"hit2")
		if ch.done():ch.play("grab",.12);mv={}
		if holding==null or holding.st!=S.HELD:return
	elif buf=="atk" and knees<3:buf="";knees+=1;mv={};ch.play("body",.06,1.25);return
	if (buf in["str","grab","atk","dodge"]) or hold_t>2.6:
		buf="";act_dir=wish.normalized() if wish.length()>.25 else fwd();turn(act_dir);ch.play("throw",.08,1.15);ch.expr("grito");Snd.voice(self,"kiai")
func _hold(dt:float)->void:
	var o:=holding;var p:=global_position+fwd()*(rad+o.rad+.16);o.global_position=o.global_position.lerp(p,1.-exp(-18.*dt));o.yaw=lerp_angle(o.yaw,yaw+PI,1.-exp(-14.*dt));o.ch.rotation.y=o.yaw
	ch.pose.ik={"handL":[o.ch.bone("armR")+Vector3(0,-.05,0),.9],"handR":[o.ch.bone("armL")+Vector3(0,-.05,0),.9]}
	if ch.clip=="body":ch.pose.ik.erase("handR")
func _release(back:=true)->void:
	var o:=holding;holding=null;ch.pose.ik.clear()
	if o and is_instance_valid(o) and o.st==S.HELD:o.holder=null;o.set_st(S.HIT if back else S.MOVE);o.mv={t=.4};o.ch.play("hitA",.1)
# ---------------------------------------------------------------- armas
func give(w:String)->void:
	drop_weapon();wp=Data.WP[w].duplicate();wp.id=w;var n:=Prop.weapon_mesh(w);wpn=ch.attach("handR",n);n.rotation=Vector3(0,0,0)
func drop_weapon(brk:=false)->void:
	if wp.is_empty():return
	if wpn:
		if brk:Fx.shards(stage,ch.bone("handR"),Color(.9,.3,.3),8);Snd.sfx("break",global_position)
		wpn.queue_free();wpn=null
	wp={}
func cine(c:String,e:="calma",b:=.2)->void: set_st(S.CINE);velocity=Vector3.ZERO;wish=Vector3.ZERO;ch.play(c,b);ch.expr(e)
func free_cine()->void:
	if st in[S.CINE,S.WIN]:set_st(S.MOVE);ch.expr("calma")
