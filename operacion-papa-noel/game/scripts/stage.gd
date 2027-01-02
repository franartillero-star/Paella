class_name Stage extends Node3D
## Partida: arenas, oleadas, jefes, cinematicas, peligros, puntuacion.
signal finished(win)
var env:StageEnv;var cam:Cam;var hud;var fighters:Array=[];var heroes:Array=[];var player:Fighter;var boss:Fighter;var q:=1;var W:=7.;var len:=150.;var lock:Array=[];var ai:=0;var wi:=0;var combat:=false;var over:=false;var cine:=true
var tokens:=0;var max_tokens:=2;var team_e:=0.;var score:=0;var combo:=0;var combo_t:=0.;var combo_m:=0;var tme:=0.;var kos:=0;var hard:=1.;var items:Array=[];var ragdolls:=0;var debris:=0;var fxn:=0;var fxmax:=60;var fxl:=0;var fxt:=0;var slow_t:=0.;var phase:=1;var arenas:Array;var haz:=3.;var runner:Fighter;var elites:Array=[];var santa:Chara;var cage:Node3D;var hint:=0;var log:=[];var retry:=0;var pend:=0;var skip:=false;var wait_boss:=false
func _ready()->void:
	phase=G.phase;q=G.quality();fxmax=[26,48,80][q];hard=[.7,1.,1.35][G.cfg.diff]*(1.+.035*(phase-1));max_tokens=[1,2,3][G.cfg.diff]+(1 if phase>5 else 0)
	var c:Dictionary=Data.ph(phase);env=StageEnv.new();add_child(env);env.build(c.id,c,q);W=env.data.w;len=env.data.len;arenas=Data.ST[phase-1]
	cam=Cam.new();cam.stage=self;add_child(cam);cam.current=true
	var ids:=[G.hero]
	for h in Data.HERO:if h!=G.hero:ids.append(h)
	for i in ids.size():
		var f:=Fighter.new();add_child(f);f.setup(self,ids[i],0,Data.CH[ids[i]],q);f.global_position=Vector3(2.5-(i+1)/2*1.3,0.05,(1 if i%2 else -1)*((i+1)/2)*1.15);f.yaw=PI/2;fighters.append(f);heroes.append(f);f.died.connect(_hero_down)
	player=heroes[0];player.is_player=true
	if G.test.has("bot"):for h in heroes:h.brain.auto=true
	hud=load("res://scripts/hud.gd").new();hud.stage=self;add_child(hud);_props()
	Snd.ambience(["a_ciudad","a_ciudad","a_parque","a_ciudad","a_viento","a_mar","a_mar","a_ventisca","a_viento","a_castillo"][phase-1]);_prewarm();env.focus=player.global_position
	_flow()
func _prewarm()->void: ## compila los sombreadores de efectos tras la pantalla de carga
	var p:=Vector3(5,1,0);Fx.hit(self,p,Vector3.RIGHT,true,Color.WHITE);Fx.boom(self,p,1.);Fx.poof(self,p,Color.WHITE);Fx.warn(self,p,1.,.2);Fx.wave(self,p,Color.WHITE,1.);Fx.shards(self,p,Color.WHITE,2);Fx.dust(self,p);Fx.bolt(self,p,p+Vector3.UP,Color.WHITE,.1);tr0()
func tr0()->void: cam.tr=0.
func _props()->void:
	var r:=RandomNumberGenerator.new();r.seed=phase*77;var K:Array=[["regalo","caja","cesta"],["regalo","caja","cesta"],["regalo","cesta","caja"],["regalo","caja","cesta"],["caja","barril","cesta"],["caja","barril","barril"],["caja","cesta","regalo"],["regalo","caja","barril"],["caja","barril","regalo"],["regalo","barril","caja"]][phase-1]
	var x:=9.;var n:=0
	while x<len-8.:
		for s in[-1,1]:
			if r.randf()<.62:
				var z=s*(W-r.randf_range(.5,1.6));var d="" if r.randf()<.35 else(["polvoron","polvoron","churros","estrella","roscon"][r.randi()%5]);n+=1
				if n==7:d="paella"
				Prop.make(self,K[r.randi()%3],Vector3(x+r.randf()*3,0,z),d)
				if r.randf()<.3:Prop.make(self,K[r.randi()%3],Vector3(x+r.randf()*2+1.2,0,z*.93),"")
		x+=r.randf_range(8,12)
	var ws:=["baston","barra","sarten","abeto","llave"]
	for a in arenas:drop(ws[(r.randi()+phase)%5],Vector3(a[0]+r.randf_range(-4,4),0,r.randf_range(-3,3)),true)
	if phase==10 and env.data.has("cage"):_cage(Vector3(env.data.cage[0]+9.,0,0))
func breakables()->Array: return get_tree().get_nodes_in_group("rompible").filter(func(o):return not o.broken)
func remove(f:Fighter)->void:
	fighters.erase(f)
	if f==boss:boss=null
	f.queue_free()
func shake(k:float)->void: cam.add_shake(k)
func rumble(k:float)->void:
	G.vib(int(18+k*45))
	for d in Input.get_connected_joypads():if G.cfg.vib:Input.start_joy_vibration(d,k*.6,k,.12+.15*k)
func slow(s:float,t:float)->void:
	if G.test.has("bot"):return
	Engine.time_scale=s;slow_t=t
func dmg_mul(v:Fighter,by:Fighter)->float:
	if v.team==0:return hard*(1. if v.is_player else .55)*(.55 if G.test.has("easy") else 1.)
	return 1. if by==null or not is_instance_valid(by) or by.is_player else .5
func combo_hit(f:Fighter)->void:
	if f.is_player:combo+=1;combo_t=2.4;combo_m=maxi(combo_m,combo);score+=10+combo*2
func goal_x()->float:
	if over:return player.global_position.x
	return clampf(float(arenas[mini(ai,arenas.size()-1)][0]),4.,len-4.)
func nearest_item(p:Vector3,r:float)->Node3D:
	var b:Node3D=null
	for i in items:
		if is_instance_valid(i) and not i.get_meta("arma",false) and i.global_position.distance_to(p)<r:r=i.global_position.distance_to(p);b=i
	return b
func drop(k:String,p:Vector3,arma:=false)->void:
	var n:=Node3D.new();n.set_meta("k",k);n.set_meta("arma",arma);n.set_meta("t",0.);var m:=Prop.weapon_mesh(k) if arma else Prop.item_mesh(k);n.add_child(m);m.position.y=.75 if arma else .55;m.rotation=Vector3(0,0,.9) if arma else Vector3.ZERO;add_child(n);n.global_position=p;items.append(n);Fx.ring(self,p+Vector3(0,.4,0),Color(1,.85,.4),.8)
func _items(dt:float)->void:
	for i in items.duplicate():
		if not is_instance_valid(i):items.erase(i);continue
		var t:float=i.get_meta("t")+dt;i.set_meta("t",t);i.rotation.y+=dt*1.6;i.get_child(0).position.y+=sin(t*3.)*dt*.12
		if Engine.get_physics_frames()%40==0:Fx.spark(self,i.global_position+Vector3(0,.5,0),Color(1,.85,.4),2,.8)
		if i.get_meta("arma"):continue
		for h:Fighter in heroes:
			if h.alive() and t>.4 and h.global_position.distance_to(i.global_position)<1. and(h.is_player or h.hp<h.hpm*.85):_eat(h,i);break
func _eat(h:Fighter,i:Node3D)->void:
	var d:Dictionary=Data.IT[i.get_meta("k")];h.hp=minf(h.hpm,h.hp+float(d.get("hp",0.)));h.en=minf(100.,h.en+float(d.get("en",0.)));score+=100;Snd.sfx("eat" if d.has("hp") else "star",h.global_position);Fx.text(self,h.center(),d.n,Color(.6,1,.6));Fx.ring(self,h.center(),Color(.5,1,.6),1.2)
	if i.get_meta("k")=="paella":
		for a in heroes:if a.alive():a.hp=a.hpm
		hud.banner("¡PAELLA PARA TODOS!",Color(1,.8,.2),1.4)
	items.erase(i);i.queue_free()
func can_pick(f:Fighter)->Node3D:
	for i in items:
		if is_instance_valid(i) and i.get_meta("arma") and i.global_position.distance_to(f.global_position)<1.7:return i
	return null
func pick(f:Fighter)->bool:
	var i:=can_pick(f)
	if i==null:return false
	items.erase(i);var w:String=i.get_meta("k");i.queue_free();f.set_st(Fighter.S.HIT);f.mv={t=.42};f.ch.play("pickup",.08,1.7);f.give(w);Snd.sfx("grab",f.global_position);if f.is_player:hud.toast(Data.WP[w].n)
	return true
# ---------------------------------------------------------------- bucle
func _physics_process(dt:float)->void:
	if slow_t>0.:
		slow_t-=dt/maxf(Engine.time_scale,.05)
		if slow_t<=0.:Engine.time_scale=float(G.test.get("speed","1"))
	env.focus=player.global_position if is_instance_valid(player) else Vector3.ZERO
	env.aim(cam);combo_t-=dt
	if combo_t<=0.:combo=0
	if cine or over:return
	tme+=dt;_controls();_items(dt)
	for h:Fighter in heroes: # nadie se queda atras
		if h!=player and h.alive() and h.global_position.distance_to(player.global_position)>16.:h.global_position=player.global_position-Vector3(1.5,0,randf()*2-1);h.set_st(Fighter.S.MOVE);Fx.poof(self,h.center(),h.def.col)
	if not combat and ai<arenas.size() and player.global_position.x>float(arenas[ai][0])-6.5:_arena()
	elif combat and pend==0 and not wait_boss and _foes()==0:_wave_done()
	if hint==0 and tme>1.5:hint=1;hud.tip("Mueve con la mano izquierda · GOLPE para encadenar combos")
	if not combat:_hazard(dt)
	elif phase in[5,6,9]:_hazard(dt*.45)
func _foes()->int: return fighters.filter(func(e):return e.team==1 and e.alive()).size()
func _controls()->void:
	if G.test.has("bot"):return
	var v:Vector2=hud.stick+Vector2(Input.get_axis("ml","mr"),Input.get_axis("mu","md"));v=v.limit_length(1.);var c:=Input.get_axis("cl","cr")
	if absf(c)>.1:cam.drag(Vector2(c*14.,0))
	player.wish=cam.right()*v.x-cam.fwd()*v.y;player.run=v.length()>.55
	for a in["atk","str","jump","dodge","spec","grab"]:if Input.is_action_just_pressed(a):press(a)
	if Input.is_action_just_pressed("swap"):swap()
	if Input.is_action_just_pressed("team"):team_attack()
	var b:bool=Input.is_action_pressed("block") or hud.blocking
	if b!=(player.st==Fighter.S.BLOCK):player.block(b)
func press(a:String)->void:
	if cine or over:skip=true;return
	if a=="grab" and player.st==Fighter.S.MOVE and can_pick(player)==null and not player._can_grab(false):return
	player.want(a)
func team_attack()->void:
	if team_e>=100. and not cine and player.alive() and player.st in[Fighter.S.MOVE,Fighter.S.ATK,Fighter.S.BLOCK]:Special.team(self)
func swap(to:Fighter=null)->void:
	if cine and to==null:return
	var i:=heroes.find(player)
	for k in range(1,6):
		var h:Fighter=heroes[(i+k)%5] if to==null else to
		if h.alive() and h!=player:
			player.is_player=false;player.wish=Vector3.ZERO;if player.st==Fighter.S.BLOCK:player.block(false)
			h.is_player=true;player=h;Fx.wave(self,h.global_position,h.def.col,1.8);Fx.flash(self,h.center(),.8,h.def.col);Snd.ui("swap");hud.toast(G.hname(h.id));return
func _hero_down(f:Fighter)->void:
	log.append("KO "+f.id);Snd.sfx("down",f.global_position)
	if heroes.filter(func(h):return h.alive()).is_empty():_defeat();return
	if f==player:slow(.4,.6);get_tree().create_timer(.9,false,true).timeout.connect(func():
		if not over and not player.alive():
			for h in heroes:if h.alive():swap(h);break)
func assist(by:Fighter,o:Fighter)->void: ## un aliado remata al enemigo lanzado
	for h:Fighter in heroes:
		if h!=by and h.alive() and h.st==Fighter.S.MOVE and not h.is_player and h.global_position.distance_to(o.global_position)<5.:
			h.tgt=o;h.want("jump");get_tree().create_timer(.16,false,true).timeout.connect(func():
				if is_instance_valid(h):h.want("atk"))
			hud.toast("¡Combo con %s!"%G.hname(h.id));score+=150;return
func spawn(id:String,sd:=0,el:=false,at:=Vector3.INF)->Fighter:
	var d:Dictionary=Data.BOSS[id] if Data.BOSS.has(id) else Data.EN[id];d=d.duplicate(true);var isb=Data.BOSS.has(id);d.hp=float(d.hp)*(1.2+.06*(phase-1) if not isb else 1.55)*[.8,1.,1.2][G.cfg.diff]
	if el:d.hp=float(d.hp)*3.6;d.pw=float(d.pw)*1.2
	var f:=Fighter.new();add_child(f);f.boss=isb;f.elite=el;f.setup(self,id,1,d,q,1.12 if el else 1.);fighters.append(f)
	if isb and G.test.has("bosshp"):f.hp*=float(G.test.bosshp)
	if at==Vector3.INF:
		var cx:float=(lock[0]+lock[1])/2. if lock.size()==2 else player.global_position.x;var s:=sd if sd!=0 else(1 if randf()<.65 else -1);at=Vector3(clampf(cx+s*(9.+randf()*2.),1.,len-1.),0.05,randf_range(-W+1.5,W-1.5))
		if phase==3 or randf()<.25:at=Vector3(clampf(cx+randf_range(-6,6),1.,len-1.),3.5,(W-.8)*(1 if randf()<.5 else -1))
	f.global_position=at;f.yaw=-PI/2;f.died.connect(_foe_down);f.brain.cd=randf_range(.3,1.4);Fx.poof(self,at+Vector3(0,1,0),Color(.7,.4,1))
	if randf()<.28 and not isb:get_tree().create_timer(.5).timeout.connect(func():
		if is_instance_valid(f) and f.alive():hud.say(f,f.def.say))
	return f
func _foe_down(f:Fighter)->void:
	kos+=1;score+=int(f.def.pts)*(2 if f.elite else 1);log.append("KO "+f.id)
	if f.elite:drop(["churros","roscon"][randi()%2],Vector3(f.global_position.x,0,f.global_position.z))
	elif randf()<.10:drop("polvoron",Vector3(f.global_position.x,0,f.global_position.z))
	if _foes()==0 and pend==0 and not f.boss:slow(.35,.55);shake(.3)
	if f.boss:_boss_down(f)
func _arena()->void:
	combat=true;wi=0;tokens=0;var x:float=arenas[ai][0];lock=[maxf(x-10.,-1.5),minf(x+10.,len+1.5)];log.append("arena %d"%ai)
	if runner and is_instance_valid(runner):Fx.poof(self,runner.center(),Color(.2,.2,.2));remove(runner);runner=null
	for h in heroes:if h.alive() and h.global_position.x<lock[0]:h.global_position.x=lock[0]+1.
	if ai==0:Snd.music("f%d"%phase)
	if G.test.has("skipwaves") and ai==int(G.test.get("arena","0")):wi=arenas[ai][1].size()-1;_wave_done.call_deferred();return
	if arenas[ai][1].size()>0:hud.banner("¡A PELEAR!" if ai==0 else "¡OTRA VEZ!" if ai<3 else "¡ÚLTIMA DEFENSA!",Color(1,.35,.25),1.);Snd.ui("fight");_wave()
	else:_wave_done()
	if hint==1:hint=2;hud.tip("BLOQUEO + GOLPE agarra · FUERTE derriba · ESQUIVA en el último instante")
func _wave()->void:
	var L:Array=arenas[ai][1][wi];log.append("oleada %d.%d %s"%[ai,wi,",".join(L)]);tokens=0;pend=L.size()
	for i in L.size():
		get_tree().create_timer(.15+.35*i,false).timeout.connect(func():
			pend-=1
			if not over:spawn(L[i]))
func _wave_done()->void:
	if over:return
	wi=maxi(wi,-1)+1;tokens=0
	if wi<arenas[ai][1].size():_wave();return
	var extra:String=arenas[ai][2] if arenas[ai].size()>2 else ""
	if extra!="" and wi<90:
		wi=99
		if extra.begins_with("boss:"):_boss_intro(extra.substr(5));return
		if extra.begins_with("elite:"):
			elites=[];pend=1;hud.banner("¡CABECILLA!",Color(1,.6,.2),1.2);Snd.sfx("horn",player.global_position,2);Snd.intensity(1.03)
			get_tree().create_timer(.5,false).timeout.connect(func():
				pend=0
				for n in extra.substr(6).split("+"):var e:=spawn(n,1,true);elites.append(e);hud.say(e,e.def.say))
			return
	combat=false;lock=[];ai+=1;elites=[]
	for h in heroes:
		if h.alive():h.hp=minf(h.hpm,h.hp+h.hpm*.18)
		else:h.revive(.5)
	if ai>=arenas.size():_victory()
	else:hud.go();Snd.ui("go");if phase==8:_runner()
func _runner()->void: ## fase 8: Carbonilla huye sembrando carbon
	if ai>=arenas.size()-0:return
	runner=Fighter.new();add_child(runner);runner.setup(self,"carbonilla",1,Data.BOSS.carbonilla,q);runner.global_position=player.global_position+Vector3(7,0,0);runner.invuln=999.;runner.set_st(Fighter.S.CINE);runner.yaw=PI/2;hud.say(runner,"¡No me pillas, abuelo!");haz=1.
func _hazard(dt:float)->void:
	if runner and is_instance_valid(runner):
		var tx:=minf(player.global_position.x+7.5,float(arenas[ai][0])+4.);var v:=clampf((tx-runner.global_position.x)*2.,0.,7.5);runner.ch.play("run" if v>.5 else "laugh",.2,1.1);runner.global_position.x+=v*dt;runner.global_position.z=sin(tme*1.4)*3.;haz-=dt
		if haz<=0.:haz=1.3;var p:=runner.ch.bone("handR");Proj.shoot(self,"carbon",runner,p,Proj.lob(p,player.global_position+Vector3(randf()*3,0,randf()*3-1.5),11.,.9));Snd.sfx("throw",p)
		return
	if not phase in[5,6,7,9] or cine:return
	haz-=dt
	if haz>0.:return
	haz=randf_range(2.6,4.4);var p:=player.global_position+player.velocity*.6+Vector3(randf()*5-2.,0,randf()*5-2.5);p.z=clampf(p.z,-W,W);p.y=0
	match phase:
		5,6:_drop_bomb(p,Color(1,.55,.15) if phase==5 else Color(1,.75,.2))
		7:
			if not combat and _foes()<2:var e:=spawn("patines",1,false,Vector3(minf(player.global_position.x+13.,len-1.),.05,p.z));e.hp=20.;e.brain.scd=0.
		9:Fx.warn(self,p,1.1,.8,Color(.4,.7,1,.9));get_tree().create_timer(.8,false,true).timeout.connect(func():spike(p,Color(.5,.8,1));_haz_hit(p,1.1,13.))
func _drop_bomb(p:Vector3,c:Color)->void:
	Fx.warn(self,p,2.,.95,c);Snd.sfx("fallbomb",p,-8);var m:=Prop.proj_mesh("canon");add_child(m);m.global_position=p+Vector3(-3,13,-2);var t:=m.create_tween();t.tween_property(m,"global_position",p,.95).set_ease(Tween.EASE_IN);t.finished.connect(func():m.queue_free();Fx.boom(self,p+Vector3(0,.4,0),1.8,c);_haz_hit(p,2.,15.))
func _haz_hit(p:Vector3,r:float,d:float)->void:
	for e:Fighter in fighters.duplicate():
		if e.hittable() and e.global_position.distance_to(p)<r:e.take(d,"k",(e.global_position-p).normalized() if e.global_position.distance_to(p)>.1 else Vector3.RIGHT,null,4.)
func spike(p:Vector3,c:Color)->void:
	var n:=Node3D.new();add_child(n);n.global_position=p
	for i in 3:var h:=randf_range(1.,1.8);Prop.add(n,Prop.cy(.17,.0,h,6),Prop.mt(Color(c.r*.7,c.g*.7,c.b*.7),.1,.1,.9),Vector3(randf()*.5-.25,h/2.,randf()*.5-.25),Vector3(randf()*.5-.25,0,randf()*.5-.25))
	n.scale=Vector3(1,.05,1);var t:=n.create_tween();t.tween_property(n,"scale",Vector3.ONE,.09);t.tween_interval(.55);t.tween_property(n,"scale",Vector3(.6,.01,.6),.25);t.finished.connect(n.queue_free);Fx.shards(self,p,c,3)
func chain(f:Fighter,d:Vector3,l:float,c:Color)->void:
	var n:=Node3D.new();add_child(n);n.global_position=f.ch.bone("handR");n.look_at(n.global_position+d);var k:=int(l/.3)
	for i in k:Prop.add(n,Prop.to(.05,.09,8),Prop.mt(Color(.35,.33,.35),.35,.8,0.),Vector3(0,0,-i*.3),Vector3(0,0,PI/2*(i%2)),Vector3(1,1,1.7))
	n.scale.z=.05;var t:=n.create_tween();t.tween_property(n,"scale:z",1.,.10);t.tween_interval(.1);t.tween_property(n,"scale:z",.05,.2);t.finished.connect(n.queue_free);Fx.spark(self,f.global_position+d*l+Vector3(0,1,0),c,10,5.)
func firework(p:Vector3,c:Color)->void: Fx._burst(self,p,c,40,1.3,7.,.16,3.);Fx.flash(self,p,1.6,c,.3);Snd.sfx("firework",p,-3)
# ---------------------------------------------------------------- cinematicas
func _t(t:float)->void: ## espera saltable
	if G.test.has("bot") and not G.test.has("cineplay"):t=minf(t,.12)
	var e:=0.
	while e<t and not skip:await get_tree().process_frame;e+=get_process_delta_time()/maxf(Engine.time_scale,.1)
func _line(w,txt:String)->void:
	var n:="";var c:=Color.WHITE
	if w is String:
		n=G.hname(w) if Data.CH.has(w) else(Data.BOSS[w].n if Data.BOSS.has(w) else "Papá Noel");c=Data.CH[w].col if Data.CH.has(w) else Color(1,.5,.4)
		for f in fighters:if f.id==w:f.ch.talk=minf(.5+txt.length()*.045,3.)
		if w=="papanoel" and santa:santa.talk=2.
	hud.line(n,txt,c);Snd.ui("talk");skip=false;await _t(1.1+txt.length()*.048);skip=false;hud.line("","",c)
func _heroes_cine(c:="calm",e:="calma")->void: for h in heroes:if h.alive():h.cine(c,e)
func _free()->void: for h in heroes:h.free_cine()
func _flow()->void:
	cine=true;hud.bars(true);_heroes_cine();await get_tree().process_frame;await get_tree().process_frame
	if G.test.has("skipcine"):cine=false
	if phase==1 and retry==0 and not G.test.has("noprologue"):await _prologue()
	Snd.music("ambiente" if phase<9 else "tension");hud.title(phase)
	var L:=len;cam.shot(Vector3(L*.36,7.5,4.),Vector3(L*.36+14.,3.,-2.),true,58.);cam.shot(Vector3(L*.20,5.2,4.6),Vector3(L*.36,2.4,-3.),false,54.);skip=false;await _t(3.2)
	cam.shot(Vector3(6.6,1.55,1.9),Vector3(1.4,1.25,0.),true,44.);cam.shot(Vector3(6.0,1.45,-1.2),Vector3(1.4,1.2,0),false,42.)
	for d in Data.DIA[phase-1]:
		for h in heroes:h.ch.expr("furia" if h.id==d[0] else "calma")
		await _line(d[0],d[1])
	cam.end_cine();hud.bars(false);_free();cine=false;log.append("inicio")
	if G.test.has("arena"): ## solo pruebas: saltar a una zona
		ai=int(G.test.arena);for h in heroes:h.global_position.x+=maxf(float(arenas[ai][0])-9.,0.)
func _krampus_fx(p:Vector3)->void: Fx.bolt(self,p+Vector3(0,14,0),p,Color(1,.3,.1),.4);Fx.boom(self,p+Vector3(0,.6,0),2.6,Color(1,.3,.08));shake(.9);Snd.sfx("thunder",p,3)
func _prologue()->void:
	for h in heroes:h.visible=false
	Snd.music("ambiente");var sp:=Vector3(66,0,3.);var s:=Chara.new();add_child(s);s.setup("papanoel",q);s.global_position=sp;s.rotation.y=.25;s.play("win_happy");s.expr("feliz");santa=s
	cam.shot(sp+Vector3(5.5,2.6,8.5),sp+Vector3(0,1.6,0),true,48.);cam.shot(sp+Vector3(1.6,1.5,4.3),sp+Vector3(0,1.25,0),false,40.);skip=false
	hud.line("","Melilla. Nochebuena. Plaza de España.",Color.WHITE);await _t(2.4);await _line("papanoel","¡Jo, jo, jo! ¡Feliz Navidad, Melilla! El saco viene bien cargado este año…")
	s.expr("sorpresa");s.play("scared");Snd.music("tension",.3);var kp:=sp+Vector3(-2.1,0,-1.3);_krampus_fx(kp);var k:=Chara.new();add_child(k);k.setup("krampus",q);k.global_position=kp;k.rotation.y=1.;k.play("roar",0.,.7);k.expr("grito");Snd.sfx("bossroar",kp,4)
	cam.shot(sp+Vector3(3.6,.75,4.8),sp+Vector3(-1.2,1.7,-.5),true,50.);await _t(1.7);k.expr("rie");k.play("laugh");k.talk=2.6;Snd.sfx("laugh",kp,3);hud.line("KRAMPUS","Este año, viejo… el regalo eres TÚ. ¡Al castillo!",Color(1,.35,.2));await _t(3.1);hud.line("","",Color.WHITE)
	k.play("claw",.1);k.expr("furia");await _t(.3);_krampus_fx(sp+Vector3(-.6,0,-.4));s.visible=false;k.visible=false;await _t(.9);cam.shot(sp+Vector3(1.5,.6,3.4),sp+Vector3(0,.2,0),true,44.)
	var hat:=Prop.item_mesh("estrella");add_child(hat);hat.global_position=sp+Vector3(0,.25,0);await _t(1.1);s.queue_free();k.queue_free();hat.queue_free();santa=null
	for h in heroes:h.visible=true
func _boss_intro(id:String)->void:
	log.append("jefe "+id);cine=true;wait_boss=true;hud.bars(true);Snd.music("krampus" if id=="krampus" else "jefe",.4);_heroes_cine("idle","furia");var x:float=(lock[0]+lock[1])/2.+4.5;if phase==10:x=minf(x,len-18.)
	for i in heroes.size():if heroes[i].alive():heroes[i].global_position=Vector3(x-6.5-(i%2)*1.1,.05,(i-2)*1.25);heroes[i].yaw=PI/2
	var p:=Vector3(x,.05,0);_krampus_fx(p) if id=="krampus" else Fx.boom(self,p+Vector3(0,.8,0),2.4,Boss_col(id));boss=spawn(id,0,false,p);boss.cine("roar","grito");boss.yaw=-PI/2;var h:=boss.ch.height
	cam.shot(p+Vector3(-3.4,.6,1.7),p+Vector3(0,h*.62,0),true,52.);cam.shot(p+Vector3(-2.1,h*.8,.9),p+Vector3(0,h*.86,0),false,38.);Snd.sfx("bossroar",p,4);shake(.6);hud.boss_card(boss.def.n,boss.def.sub);skip=false;await _t(1.9);boss.ch.expr("furia");boss.ch.play("idle",.3);await _line(id,boss.def.say)
	cam.end_cine();hud.bars(false);_free();boss.free_cine();boss.brain.scd=1.6;cine=false;wait_boss=false;hud.banner("¡COMBATE!",Color(1,.3,.2),1.)
func Boss_col(id:String)->Color: return {"escarcha":Color(.4,.8,1),"percebe":Color(.3,1,.75),"carbonilla":Color(1,.4,.1),"rodolfo":Color(1,.15,.08)}.get(id,Color(1,.7,.25))
func _boss_down(f:Fighter)->void:
	log.append("jefe derrotado "+f.id);wait_boss=true;cine=true;slow(.22,1.6);shake(1.);Fx.boom(self,f.center(),3.,Boss_col(f.id));Snd.music("",.3);hud.bars(true)
	for e in fighters.duplicate():if e.team==1 and e!=f and e.alive():e._die((e.global_position-f.global_position).normalized())
	cam.focus_cine(f.global_position,4.2,3.);await _t(1.8);Engine.time_scale=float(G.test.get("speed","1"));f.ch.expr("dolor");await _line(f.id,f.def.end);for i in 4:Fx.boom(self,f.global_position+Vector3(randf()-.5,.4+randf(),randf()-.5),1.2,Boss_col(f.id));await _t(.18)
	Fx.poof(self,f.global_position+Vector3(0,.6,0),Color(.8,.9,1));f.ch.vanish(.7);await _t(.8)
	if is_instance_valid(f):remove(f)
	cam.end_cine();wait_boss=false
	if phase==10:await _rescue()
	else:cine=false;hud.bars(false)
func _defeat()->void:
	if over:return
	over=true;log.append("derrota");slow(.4,1.);Snd.music("derrota",.4);hud.bars(true);cam.focus_cine(player.global_position,5.,6.);await _t(2.6);Engine.time_scale=float(G.test.get("speed","1"));finished.emit(false)
func resume_checkpoint()->void: ## reintentar desde la ultima arena
	over=false;retry+=1;Snd.now="";hud.bars(false);cam.end_cine()
	for f in fighters.duplicate():if f.team==1:remove(f)
	boss=null;elites=[];pend=0;tokens=0;combat=false;wait_boss=false;lock=[];cine=false;var x:=maxf(float(arenas[ai][0])-10.,2.)
	for i in heroes.size():var h:Fighter=heroes[i];h.global_position=Vector3(x-i*.7,.05,(i-2)*.9);h.revive(1.);h.en=60.
	Snd.music("f%d"%phase)
func _victory()->void:
	over=true;log.append("victoria");Snd.music("victoria",.3);hud.bars(true);_heroes_cine();var c:=player.global_position;c.z=0
	c.x=clampf(c.x,5.,len-5.)
	for i in heroes.size():
		var h:Fighter=heroes[i]
		if not h.alive():h.revive(.5)
		h.global_position=c+Vector3(-.5*absf(i-2),0,(i-2)*1.15);h.yaw=PI/2;h.cine(h.def.win,"feliz",.25)
	cam.shot(c+Vector3(5.2,1.7,2.),c+Vector3(0,1.15,0),true,46.);cam.shot(c+Vector3(4.4,1.35,-1.),c+Vector3(0,1.1,0),false,42.);skip=false
	for i in 6:firework(c+Vector3(randf()*6-8,4+randf()*3,randf()*8-4),Color.from_hsv(randf(),.8,1.));await _t(.55)
	finished.emit(true)
func stats()->Dictionary:
	var g:=score+int(maxf(0.,900.-tme))*6+combo_m*40;var d:=[9000,16000,24000];var r:="C" if g<d[0] else("B" if g<d[1] else("A" if g<d[2] else "S"));return {score=g,time=tme,combo=combo_m,kos=kos,rank=r}
# ---------------------------------------------------------------- rescate final
func _cage(p:Vector3)->void:
	cage=Node3D.new();add_child(cage);cage.global_position=p;var m:=Prop.mt(Color(.16,.14,.15),.35,.8);var g:=Prop.mt(Color(.9,.65,.2),.25,.8)
	Prop.add(cage,Prop.cy(1.25,1.25,.14,20),m,Vector3(0,.07,0));Prop.add(cage,Prop.cy(1.25,1.25,.1,20),m,Vector3(0,2.6,0));Prop.add(cage,Prop.cy(1.25,.1,.7,20),m,Vector3(0,3.,0));Prop.add(cage,Prop.to(1.18,1.26,24),g,Vector3(0,.42,0));Prop.add(cage,Prop.to(1.18,1.26,24),g,Vector3(0,2.45,0))
	for i in 16:var a:=i*TAU/16;Prop.add(cage,Prop.cy(.03,.03,2.5,6),m,Vector3(cos(a)*1.2,1.35,sin(a)*1.2))
	santa=Chara.new();add_child(santa);santa.setup("papanoel",2);santa.global_position=p+Vector3(0,.14,0);santa.rotation.y=-PI/2;santa.play("scared");santa.expr("sorpresa")
	var l:=OmniLight3D.new();l.light_color=Color(1,.8,.5);l.light_energy=2.2;l.omni_range=5.;cage.add_child(l);l.position=Vector3(-1.,2.2,1.)
func _rescue()->void:
	log.append("rescate");lock=[];combat=false;cine=true;hud.bars(true);RenderingServer.global_shader_parameter_set("tint",Vector3.ONE);var p:=cage.global_position;Snd.music("rescate",.6)
	for i in heroes.size():
		var h:Fighter=heroes[i]
		if not h.alive():h.revive(.6)
		h.global_position=p+Vector3(-3.2-.35*absf(i-2),0,(i-2)*1.05);h.yaw=PI/2;h.cine("calm","feliz")
	santa.play("win_happy",.4);santa.expr("feliz");cam.shot(p+Vector3(-3.8,1.4,2.6),p+Vector3(0,1.3,0),true,46.);cam.shot(p+Vector3(-2.7,1.4,1.4),p+Vector3(0,1.4,0),false,40.);await _line("papanoel","¡Sabía que vendríais! ¡Sacadme de aquí, que me espera medio mundo!")
	var t:Fighter=heroes.filter(func(h):return h.id=="tanque")[0];t.global_position=p+Vector3(-2.1,0,0);await _line("tanque","Apártese, jefe.");t.ch.play("smash",.1,1.);t.ch.expr("grito");cam.shot(p+Vector3(-4.6,1.1,3.4),p+Vector3(-.4,1.2,0),true,48.);await _t(.5)
	Fx.boom(self,p+Vector3(-.6,1.1,0),2.,Color(1,.85,.4));Fx.shards(self,p+Vector3(0,1.4,0),Color(.3,.28,.3),26,7.);shake(.9);Snd.sfx("metal",p,4);cage.queue_free();cage=null;await _t(.8);santa.expr("rie");santa.play("laugh",.3)
	var w:=santa.create_tween();santa.play("walk",.3);w.tween_property(santa,"global_position",p+Vector3(-2.0,0,0),1.7);t.global_position=p+Vector3(-3.4,0,-1.6);t.ch.play("calm",.3);cam.shot(p+Vector3(-3.5,1.6,5.4),p+Vector3(-2.6,1.1,0),false,44.);await _t(1.7);santa.play("laugh",.3)
	var c:=p+Vector3(-2.,0,0);var ps:=[Vector3(-.15,0,-1.0),Vector3(-.2,0,1.0),Vector3(-.5,0,-1.95),Vector3(-.5,0,1.95),Vector3(-.95,0,-.55)]
	for i in heroes.size():var h:Fighter=heroes[i];h.global_position=c+Vector3(0,0,0)+Vector3(ps[i].z,0,-absf(ps[i].x)*1.);h.yaw=0.
	santa.global_position=c;santa.rotation.y=0.;cam.shot(c+Vector3(1.6,1.5,5.6),c+Vector3(0,1.15,0),true,46.);cam.shot(c+Vector3(-.6,1.35,4.3),c+Vector3(0,1.15,0),false,44.)
	for h in heroes:h.ch.play(h.def.win,.3);h.ch.expr("feliz")
	santa.play("win_happy",.3);santa.expr("rie");for i in 5:firework(c+Vector3(randf()*10-5,5+randf()*4,-6-randf()*4),Color.from_hsv(randf(),.8,1.));await _t(.4)
	await _line("papanoel","¡Jo, jo, jo! Este año la lista de los buenos empieza por vosotros cinco.");await _line("rubio","¿Y… nos invita a una paella?");await _line("papanoel","¡Subid al trineo! ¡Todavía llegamos a tiempo!")
	santa.expr("feliz")
	for i in 10:
		firework(c+Vector3(randf()*14-7,5+randf()*5,-7-randf()*5),Color.from_hsv(randf(),.85,1.))
		if i==3:hud.big("¡FELIZ NAVIDAD, MELILLA!")
		await _t(.45)
	over=true;log.append("fin");G.prog.done=true;finished.emit(true)
