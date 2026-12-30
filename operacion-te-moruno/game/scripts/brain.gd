class_name Brain extends RefCounted
## IA de aliados y rivales: reparto de objetivos, turnos de ataque, estilos por categoria.
var f:Fighter;var st;var t:Fighter=null;var cd:=0.;var think:=0.;var goal:=Vector2.ZERO;var side:=1;var mode:="";var combo:=0;var seqt:=0.;var ch:=0.;var r:=RandomNumberGenerator.new()
func _init(x:Fighter)->void: f=x;st=x.st;cd=randf_range(.6,1.8);side=1 if randf()<.5 else -1
func tick(dt:float)->void:
	cd-=dt;think-=dt;seqt-=dt
	if think<=0.:think=randf_range(.22,.42);_target()
	if f.team==0:_ally(dt)
	else:_enemy(dt)
func _target()->void:
	var b:=1e9;var n:Fighter=null
	for o:Fighter in st.foes(f.team):
		if not o.alive() or o.state in["dead","ko"]:continue
		var w:=o.position.distance_to(f.position)
		if f.team==0:
			w+=st.aimed(o,f)*260.
			if o.hold and o.hold.lead:w-=900. ## socorrer al jugador
			if st.player and o.brain and o.brain.t==st.player and st.player.hp<st.player.mhp*.35:w-=350.
			if not st.onscreen(o):w+=1200.
		else:w+=st.aimed(o,f)*200.-(150. if o.lead else 0.)
		if o==t:w-=120.
		if w<b:b=w;n=o
	t=n
func _go(p:Vector2,run:=false)->bool:
	var v:=p-f.position;f.run=run and absf(v.x)>160.
	if v.length()<20.:f.move=Vector2.ZERO;return true
	f.move=Vector2(v.x,v.y/.62).normalized()*clampf(v.length()/46.,.4,1.);return false
func _hitable(rx:float)->bool: return absf(t.position.x-f.position.x)<rx and absf(t.position.y-f.position.y)<38. and t.z<150.
func _face()->void: f.look=1 if t.position.x>f.position.x else -1
# ------------------------------------------------ aliados
func _ally(dt:float)->void:
	var p:Fighter=st.player;f.look=0
	if f.state=="block":
		if f.tm>.5:f.set_state("free")
		return
	if f.state!="free":
		if f.state=="hold" and f.tm>.35:f.do("str" if randf()<.6 else "atk")
		elif f.state=="atk" and combo>0 and f.landed and f.buf=="":f.do("atk");combo-=1
		return
	if f.lead and t==null: ## solo en las pruebas automaticas: el bot avanza
		f.run=not st.act;f.move=Vector2(0. if st.act else 1.,clampf((860.-f.position.y)/80.,-1.,1.)*.5);return
	if t==null or absf(p.position.x-f.position.x)>880.:
		var o:Vector2=st.slot(f);var far:=o.distance_to(f.position);_go(o,far>330.)
		if far<60. and f.idle_t>1.:f.face=p.face
		return
	for a:Fighter in st.team(0): ## levantar a un amigo caido
		if a!=f and a.state=="ko" and a.position.distance_to(f.position)<420. and a.tm>2.5 and st.helper(a,f):
			if _go(a.position+Vector2(50,2),true) or a.position.distance_to(f.position)<110.:f.do("grab")
			return
	if f.hp<f.mhp*.45:
		var it=st.food_near(f,520.)
		if it:
			if _go(it.position,true):pass
			return
	_face();var dx:=absf(t.position.x-f.position.x)
	if t.state=="atk" and t.t_hits(f) and randf()<dt*3.2:f.do("block" if randf()<.55 else "dodge");return
	var s:=signf(f.position.x-t.position.x);if s==0.:s=side
	if dx<150. and _hitable(150.):
		f.move=Vector2.ZERO
		if cd<=0. and not t.state in["down","getup","dead"]:
			cd=randf_range(.9,1.9)/st.ally_k;combo=randi_range(1,3);var q:=randf()
			if f.en>=85. and st.crowd(f,420.)>=3 and q<.5:f.do("spec")
			elif q<.16:f.do("str")
			elif q<.28 and not t.boss:f.do("grab")
			else:f.do("atk")
	else:_go(t.position+Vector2(s*118.,side*3.),dx>420.);if dx>200. and randf()<dt*.12:f.look=0;f.do("jump")
# ------------------------------------------------ rivales
func _enemy(dt:float)->void:
	if not f.has_meta("in") and f.state=="free": ## primero hay que entrar en pantalla
		f.look=0;_go(Vector2(st.cam.x+signf(f.position.x-st.cam.x)*(st.hw-200.),clampf(f.position.y,Data.Y0+20.,Data.Y1-20.)),true);return
	if t==null:f.move=Vector2.ZERO;return
	_face();var cat:String=f.d.get("cat","tecnico");var dx:=absf(t.position.x-f.position.x);var lv:float=st.agr
	if f.state=="block":
		if f.tm>.7:f.set_state("free")
		return
	if f.state=="atk":
		if combo>0 and f.landed and f.clip()>=float(f.mv.e) and f.z<=0.:combo-=1;f.set_state("free");f.attack(_pick())
		return
	if f.state!="free":return
	# defensa
	if t.state=="atk" and t.t_hits(f) and f.tm>.1:
		if f.d.has("dodge") and randf()<float(f.d.dodge)*dt*9.:f.move=Vector2(-f.look,randf_range(-1,1));f.do("dodge");return
		if f.d.has("block") and randf()<float(f.d.block)*dt*9.:f.do("block");return
	if ch>0.: ## carrera de los rapidos
		ch-=dt;f.run=true;f.move=Vector2(side,0);f.look=side
		if _hitable(170.):ch=0.;f.attack("side" if f.has("side") else "jumpkick");cd=randf_range(1.6,2.8)
		elif randf()<dt*.10 and st.funny(f):ch=0.
		return
	var tok:bool=cd<=0. and st.token(f,t)
	if f.d.has("buff") and cd<.5 and randf()<dt*.35: ## la jefa da ordenes
		f.set_state("cast");f.mt=.8;f.play("shout",1.3,true);Snd.voice(f,"kiai");st.fx.txt(f.head(),"¡A POR ELLOS!",Color(1,.8,.3))
		for o:Fighter in st.team(1):if not o.boss and o.position.distance_to(f.position)<700.:o.buff=5.
		return
	if cat=="objetos" and f.d.has("pj"):
		if dx>190. and dx<760. and absf(t.position.y-f.position.y)<30. and tok:
			f.move=Vector2.ZERO;f.set_state("cast");f.mt=.75;f.play("throw",1.25,true);cd=randf_range(2.,3.4)/lv;st.later(.28,func():if is_instance_valid(f) and f.state=="cast":st.shoot(f,f.d.pj,_pj()))
			return
		if dx>170. or cd>.4:_go(Vector2(t.position.x-f.look*430.,t.position.y),false);if not(dx<170. and tok):return
	if cat=="tecnico" and f.d.has("pj") and dx>330. and tok and absf(t.position.y-f.position.y)<30.:
		f.set_state("cast");f.mt=.7;f.play("throw",1.3,true);cd=randf_range(2.4,3.8)/lv;st.later(.25,func():if is_instance_valid(f) and f.state=="cast":st.shoot(f,f.d.pj,_pj()));return
	if tok:
		if cat=="rapido" and f.d.has("charge") and dx>280. and absf(t.position.y-f.position.y)<40.:side=f.look;ch=1.3;return
		var rr:=145. if cat!="pesado" else 158.
		if "jumpkick" in f.d.at and dx>210. and dx<330. and absf(t.position.y-f.position.y)<30.:f.attack("jumpkick");cd=randf_range(1.5,2.6)/lv;return
		if _hitable(rr):
			f.move=Vector2.ZERO;combo=(randi()%2+(1 if cat in["tecnico","rapido"] else 0)) if randf()<.35+.2*lv else 0;f.attack(_pick());cd=randf_range(1.1,2.4)/lv*(1.3 if cat=="pesado" else 1.);if randf()<.12:st.shout_enemy(f)
			if cat=="rapido":seqt=1.1
		else:_go(t.position+Vector2(-f.look*110.,0),dx>380. and cat!="pesado")
	elif seqt>0.:_go(Vector2(t.position.x-f.look*380.,f.position.y+side*60.),true) ## pega y se va
	else: ## rodear
		var k:float=st.ring(f,t);var o:=t.position+Vector2(cos(k)*(250. if cat!="equipo" else 215.),sin(k)*110.)
		if cat=="equipo":o=t.position+Vector2((1. if st.idx(f)%2==0 else -1.)*205.,sin(k)*70.)
		if _go(o):f.move=Vector2(0,sin(Time.get_ticks_msec()*.0012+k*5.)*.35)
		f.run=f.run and dx>520.
func _pick()->String: return f.d.at.pick_random()
func _pj()->Dictionary: return {d=10.,k="m",f=140.,s="hit2",v=620.,spin=9.,cloud=f.d.pj=="especia"}
