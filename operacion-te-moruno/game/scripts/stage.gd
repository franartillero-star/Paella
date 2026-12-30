class_name Stage extends Node2D
## Fase: decorado por capas, camara, oleadas, cinematicas, peligros y ambiente.
signal finished(win:bool)
var n:=1;var info:={};var fighters:Array=[];var props:Array=[];var items:Array=[];var player:Fighter;var fx:Fx;var hud:Hud;var lay:=[];var world:=Node2D.new();var back:=Node2D.new();var camn:=Camera2D.new()
var cam:=Vector2(960,622);var hw:=813.;var Z:=1.18;var zt:=1.18;var trauma:=0.;var lock:=false;var lx:=0.;var ai:=0;var act:=false;var cine:=true;var over:=false;var lives:=3;var score:=0;var combo:=0;var combo_t:=0.;var best:=0;var team_g:=0.;var nums:=true;var time:=0.;var agr:=1.;var ally_k:=1.;var revive:=11.;var diff:=1;var boss:Fighter=null;var tok:={};var ctl:={};var tapt:=0.;var tapd:=0;var heldt:=0.;var bufa:="";var buft:=0.;var bk_t:=3.;var splat_t:=6.;var haz:=9.;var amb_t:=2.;var went:=0.;var retries:=0;var tgt:Fighter=null;var tgt_t:=0.;var kills:=0;var dmg_in:=0.;var bal:=[];var bot:=false;var log_:=[]
func _init(phase:int)->void: n=phase;info=Data.PH[n-1]
func _ready()->void:
	diff=int(G.cfg.diff);agr=[.65,.88,1.2][diff]+.014*n;nums=G.cfg.nums;bot=G.test.has("bot");lives=[4,3,3][diff];ai=int(G.ck.get("arena",0)) if int(G.ck.get("phase",0))==n else 0;score=int(G.ck.get("score",0)) if ai>0 else 0
	world.y_sort_enabled=true;back.z_index=-20;add_child(back);add_child(world);fx=Fx.new(self);add_child(fx);add_child(camn);camn.anchor_mode=Camera2D.ANCHOR_MODE_DRAG_CENTER;camn.make_current();_bg();hud=Hud.new(self);add_child(hud)
	var sx:=300. if ai==0 else float(Data.ST[n-1][ai-1][0])+1100.;var ids:=[G.hero];for h in Data.HERO:if h!=G.hero:ids.append(h)
	for i in ids.size():
		var f:=Fighter.new();world.add_child(f);f.setup(ids[i],0,Data.CH[ids[i]],self);f.position=Vector2(sx-[0,120,-110,210,-200][i]*.9,[870,780,760,930,960][i]);fighters.append(f);f.died.connect(_hero_down)
		if i==0:f.lead=true;player=f;f.brain=Brain.new(f) if bot else null
		else:f.brain=Brain.new(f)
		f.en=30.
	_props();cam.x=clampf(sx+350.,hw,Data.W-hw);_cam(0.);Snd.music(info.mus);Snd.ambience(info.amb);if ai==0:G.team_en=0.
	_run()
# ================================================================ decorado
func _bg()->void:
	for k in[["c",1,0.],["m",3,0.],["p",4,1.]]:
		var g:=Node2D.new();g.z_index={"c":-30,"m":-29,"p":-28}[k[0]];g.z_as_relative=false;add_child(g);var x:=0.
		for i in k[1]:var s:=Sprite2D.new();s.texture=load("res://fondos/f%d_%s%d.webp"%[n,k[0],i]);s.centered=false;s.position=Vector2(x,0);g.add_child(s);x+=s.texture.get_width()
		lay.append([g,x])
	for i in 4: ## primer plano desenfocado
		var s:=Sprite2D.new();s.texture=load("res://fondos/frente%d.webp"%[0 if n in[1,3,7] else(1 if n in[2,4,8,9] else(2 if n in[5,6] else 3))]);s.centered=false;s.z_index=60;s.scale=Vector2(2,2);s.modulate=Color(info.tint.r*.55,info.tint.g*.5,info.tint.b*.6);add_child(s);lay.append([s,900.+i*2600.])
func _cam(dt:float)->void:
	var vs:=get_viewport_rect().size;Z=lerpf(Z,zt,1.-exp(-5.*dt));hw=vs.x/Z*.5;var hh:=vs.y/Z*.5
	if player and dt>0. and not over:
		var tx:=player.position.x+player.face*70.+player.move.x*60.;if lock:tx=lx+clampf((player.position.x-lx)*.10,-60,60)
		tx=clampf(tx,hw,Data.W-hw)
		if not lock:tx=maxf(tx,cam.x-0. if ai>0 or act else tx)
		cam.x=lerpf(cam.x,tx,1.-exp(-3.4*dt))
	cam.y=1080.-hh;trauma=maxf(0.,trauma-dt*2.6);var a:=trauma*trauma*26.*float(G.cfg.shake);camn.zoom=Vector2.ONE*Z;camn.position=cam+Vector2(randf_range(-a,a),randf_range(-a,a)*.8)
	var l:=cam.x-hw;var tr:=maxf(1.,Data.W-hw*2.)
	for i in 3:var g:Node2D=lay[i][0];g.position.x=l-l*(float(lay[i][1])-hw*2.)/tr if i<2 else 0.
	for i in range(3,lay.size()):lay[i][0].position=Vector2(l+float(lay[i][1])-l*1.45,1080.-lay[i][0].texture.get_height()*1.5 if n!=10 else cam.y-hh-150.);lay[i][0].modulate.a=.72
func shake(k:float)->void: trauma=minf(1.,trauma+k*.045)
func slowmo(t:float,k:float)->void:
	if bot:return
	Engine.time_scale=k;await get_tree().create_timer(t,true,false,true).timeout;Engine.time_scale=1.
func wait(t:float)->void: await get_tree().create_timer(t,false).timeout
func later(t:float,c:Callable)->void:
	await wait(t);if is_inside_tree() and c.is_valid():c.call()
# ================================================================ consultas
func foes(t:int)->Array: return fighters.filter(func(f):return f.team!=t)
func team(t:int)->Array: return fighters.filter(func(f):return f.team==t)
func onscreen(f:Fighter)->bool: return absf(f.position.x-cam.x)<hw
func aimed(o:Fighter,me:Fighter)->int:
	var c:=0
	for f in fighters:if f!=me and f.team==me.team and f.brain and f.brain.t==o and f.alive():c+=1
	return c
func idx(f:Fighter)->int: return fighters.find(f)
func ring(f:Fighter,_t:Fighter)->float: return idx(f)*2.4+time*.22
func crowd(f:Fighter,r:float)->int: return foes(f.team).filter(func(o):return o.alive() and o.position.distance_to(f.position)<r).size()
func token(f:Fighter,t:Fighter)->bool:
	var c:=0
	for k in tok.keys():
		if not is_instance_valid(k) or tok[k][1]<time:tok.erase(k)
		elif tok[k][0]==t and k!=f:c+=1
	if tok.has(f) and tok[f][0]==t:return true
	if c>=((1+int(diff>0)+int(n>5 and diff>1)) if t.lead else 1):return false
	tok[f]=[t,time+1.7];return true
func dscale(o:Fighter,by:Fighter)->float:
	if by==null:return 1. if o.team==1 else .7
	if by.team==0:return [1.15,1.,.95][diff] if by.lead else .42
	return [.38,.54,.72][diff]*(1. if o.lead else .55)
func slot(f:Fighter)->Vector2: var i:=idx(f);return player.position+Vector2(-player.face*[0,130,-80,220,-190][i%5],[0,-84,-110,60,86][i%5])
func helper(a:Fighter,f:Fighter)->bool:
	var b:Fighter=null
	for o in team(0):if o!=a and not o.lead and o.alive() and (b==null or o.position.distance_to(a.position)<b.position.distance_to(a.position)):b=o
	return b==f
func lim(f:Fighter)->Vector2:
	if f.team==1:
		if not f.has_meta("in"):
			if absf(f.position.x-cam.x)<hw-70.:f.set_meta("in",1)
			return Vector2(cam.x-hw-420.,cam.x+hw+420.)
		return Vector2(cam.x-hw+50.,cam.x+hw-(50. if act==false else 130.))
	if f.lead or lock:return Vector2(cam.x-hw+60.,cam.x+hw-(60. if not act else 140.))
	return Vector2(cam.x-hw-160.,cam.x+hw+160.)
func near_item(f:Fighter)->Item:
	for i in items:if is_instance_valid(i) and i.wpn() and absf(i.position.x-f.position.x)<95. and absf(i.position.y-f.position.y)<52.:return i
	return null
func food_near(f:Fighter,r:float)->Item:
	for i in items:if is_instance_valid(i) and not i.wpn() and Data.IT[i.n].has("hp") and i.position.distance_to(f.position)<r and player.hp>player.mhp*.5:return i
	return null
func quiet_splat()->bool:
	if splat_t>0. or bot:return false
	splat_t=14.;return true
func funny(f:Fighter)->bool: ## tropezon comico
	fx.txt(f.head(),["¡UPS!","¡EL CORDÓN!","¡AY MI TOBILLO!"].pick_random(),Color(1,.9,.5));Snd.sfx("slip",f.position.x);f.launch(f.face*320.,240.);f._chip(4.);f.thrown=f;return true
# ================================================================ creacion
func spawn_item(k:String,p:Vector2,u:=0)->Item: var i:=Item.new(self,k,Vector2(clampf(p.x,40,Data.W-40),clampf(p.y,Data.Y0+4,Data.Y1)),u);world.add_child(i);items.append(i);i.tree_exited.connect(func():items.erase(i));return i
func shoot(f:Fighter,k:String,q:Dictionary)->void: world.add_child(Proj.new(self,f,k,q));Snd.sfx("throw",f.position.x,-5.)
func lob(f:Fighter,k:String,p:Vector2,dm:float)->void:
	p.y=clampf(p.y,Data.Y0,Data.Y1);var q:=Proj.new(self,f,k,{d=dm,spin=7.});q.mode="lob";q.z=190.;q.vz=560.;var T:=(560.+sqrt(560.*560.+2.*1500.*190.))/1500.;q.vx=(p.x-q.position.x)/T;q.vy=(p.y-q.position.y)/T;world.add_child(q);mark(p,T)
func rain(k:String,p:Vector2,T:float,dm:float,f)->void:
	var q:=Proj.new(self,f,k,{d=dm,spin=5. if k!="banderin" else 0.});q.mode="rain";q.position=p;q.vx=0.;q.vy=0.;q.vz=-300.;q.z=300.*T+750.*T*T;if k=="banderin":q.s.rotation=1.9
	world.add_child(q);mark(p,T)
func mark(p:Vector2,T:float)->void: ## marca de peligro en el suelo
	var s:=Sheet.spr("onda",.45);s.position=p;s.modulate=Color(1,.2,.15,.9);s.z_index=-1;world.add_child(s);var t:=s.create_tween();t.tween_property(s,"scale",Vector2.ONE*.12,T);t.tween_callback(s.queue_free)
func puddle(p:Vector2)->void:
	var s:=Sheet.spr("aceite",1.5);s.position=p;s.z_index=-1;world.add_child(s);var t:=0.
	while t<9. and is_instance_valid(s):
		await get_tree().process_frame;if not is_inside_tree():return
		t+=get_process_delta_time()
		for f in fighters:
			if f.alive() and f.state in["free","dodge"] and f.z<=0. and f.move.length()>.3 and absf(f.position.x-p.x)<76. and absf(f.position.y-p.y)<22. and not f.boss:fx.txt(f.head(),"¡RESBALÓN!",Color(1,.9,.4));Snd.sfx("slip",f.position.x);f.launch(f.face*260.,300.);f._dmg(minf(5.,f.hp-1.),null);t=99.;break
	if is_instance_valid(s):s.queue_free()
func spawn_enemy(id:String,side:int,bossy:=false)->Fighter:
	var f:=Fighter.new();world.add_child(f);var d:Dictionary=(Data.BOSS[id] if bossy else Data.EN[id]).duplicate();d.hp=float(d.hp)*(1.+.045*(n-1))*[.8,1.,1.25][diff];f.setup(id,1,d,self);f.brain=BossBrain.new(f) if bossy else Brain.new(f);var c:=fighters.filter(func(o):return o.team==1 and not o.has_meta("in")).size()
	f.position=Vector2(cam.x+side*(hw+90.+c*46.),randf_range(Data.Y0+30.,Data.Y1-30.));f.face=-side;fighters.append(f);f.died.connect(_enemy_down)
	if id=="sombra" and randf()<.6:f.position.x=clampf(player.position.x+randf_range(-420,420),cam.x-hw+120,cam.x+hw-120);f.set_state("jump");f.play("fall");f.z=900.;f.vz=-100.;f.set_meta("in",1)
	return f
const PK:=[["tiesto","basura","caja","mesita"],["basura","vending","pila","mesita","tiesto"],["tiesto","basura","mesita","caja"],["pila","vending","basura","caja"],["barril","caja","tiesto","barril"],["barril","caja","bidon","pila","bidon"],["mesita","tiesto","basura","barril"],["tiesto","basura","pila","caja"],["bidon","basura","pila","vending","caja"],["mesita","tiesto","barril","mesita"]]
const WK:=[["barra","silla","tubo"],["barra","paellera","botella"],["sombrilla","chancla","silla"],["botella","guitarra","tubo"],["tubo","jamon","botella"],["atun","llave","tubo"],["sombrilla","chancla","paellera"],["silla","chancla","jamon"],["guitarra","tubo","llave"],["jamon","silla","botella"]]
func _props()->void:
	var r:=RandomNumberGenerator.new();r.seed=n*77+ai;var i:=0;var x:=700.;var fo:=["te","churros","te","bocata","moneda","pincho","te","tortilla","cartera","churros","lata","bandeja"]
	while x<Data.W-300.:
		var k:String=PK[n-1][i%PK[n-1].size()];var dr:=""
		match i%4:
			0:dr=WK[n-1][(i/4)%3]
			1:dr=fo[(i/2+n)%fo.size()]
			2:dr=["moneda","lata","moneda","te"][(i/4)%4]
			3:dr=fo[(i+n*3)%fo.size()]
		var p:=Prop.new(self,k,Vector2(x,r.randf_range(Data.Y0+6,Data.Y0+46) if i%3!=2 else r.randf_range(860,1000)),dr);world.add_child(p);props.append(p);x+=r.randf_range(300,470);i+=1
	if n in[4,7]:spawn_item("vida",Vector2(5200,740))
# ================================================================ guion de la fase
func say(k:Array)->void: ## dialogo con retratos
	if bot or k.is_empty():return
	cine=true;for f in fighters:f.move=Vector2.ZERO
	await hud.talk(k)
func _run()->void:
	cine=true;await get_tree().process_frame
	var first:=ai==0
	if first:
		if not bot:
			hud.card("FASE %d"%n,info.n.to_upper(),info.sub);await wait(2.3)
			if n==1:await _story()
			else:
				if n==5 or n==9:Snd.voice(player,"kiai")
			await say([[G.hero,"habla",Data.LEAD[G.hero][n-1]]]+Data.SCENE[n-1])
	cine=false;hud.go(true)
	while ai<Data.ST[n-1].size():
		var A:Array=Data.ST[n-1][ai];var cx:=clampf(float(A[0])+960.,hw,Data.W-hw)
		while cam.x<cx-24. or player.position.x<cx-hw*.55:
			await get_tree().process_frame;if not is_inside_tree() or over:return
			cx=clampf(float(A[0])+960.,hw,Data.W-hw)
			if cam.x>=cx-24.:lock=true;lx=cx
		lock=true;lx=cx;act=true;hud.go(false);G.ck={phase=n,arena=ai,score=score};Snd.intensity(1.)
		for w in(A[1] if not G.test.has("bossnow") else []):
			var sd:=1
			for e in w:
				spawn_enemy(e,sd);sd=-sd;await wait(randf_range(.25,.7));if not is_inside_tree() or over:return
			if n in[2,4,8] and randf()<.65:_taxi()
			while _live()>(1 if w!=A[1][-1] else 0):
				await wait(.25);if not is_inside_tree() or over:return
			await wait(.5)
		if A.size()>2:
			await _special_fight(String(A[2]));if not is_inside_tree() or over:return
		ai+=1;act=false;lock=false;tok.clear();Snd.intensity(0.);log_.append("arena %d t=%.0f hp=%.0f vidas=%d"%[ai,time,player.hp,lives])
		if player.hp<player.mhp*.6 and diff<2:spawn_item(["te","bocata","churros"].pick_random(),Vector2(cam.x+hw*.5,850.)) ## respiro entre peleas
		if ai<Data.ST[n-1].size():hud.go(true);Snd.ui("go");if randf()<.6:bark(player,"idle")
	await _win()
func _live()->int: return fighters.filter(func(f):return f.team==1 and f.hp>0.).size()
func _story()->void: ## la quedada y la aparicion de Hassan
	Snd.music("intro");var h:=Fighter.new();world.add_child(h);h.setup("hassan",1,Data.BOSS.hassan,self);h.position=Vector2(cam.x+hw+160,850);h.set_state("cine");h.face=-1;h.play("walk");fighters.append(h)
	for i in fighters.size()-1:fighters[i].set_state("cine");fighters[i].play("calm");fighters[i].face=1 if fighters[i].position.x<player.position.x+30. else -1
	await say(Data.INTRO.slice(0,5));for i in fighters.size()-1:fighters[i].face=1
	var t:=create_tween();t.tween_property(h,"position:x",player.position.x+430.,1.8);await t.finished;h.play("laugh");Snd.voice(h,"laugh");await say(Data.INTRO.slice(5));h.face=1;h.play("run",1.2);t=create_tween();t.tween_property(h,"position:x",cam.x+hw+300,1.4);await t.finished;fighters.erase(h);h.queue_free()
	for f in fighters:f.set_state("free")
	Snd.music(info.mus)
func _special_fight(a:String)->void:
	var k:=a.split(":");Snd.music("jefe" if k[1]!="hassan" else "hassan")
	if k[0]=="elite":
		hud.warn("¡DUELO!");var i:=0
		for e in k[1].split("+"):
			var f:=spawn_enemy(e,1 if i%2==0 else -1);f.hp*=2.6;f.mhp=f.hp;f.buff=9999.;f.d.pw=float(f.d.pw)*1.2;f.d.armor=maxf(.35,float(f.d.get("armor",0.)));f.body.scale*=1.1;f.d.n=String(f.d.n)+" (cabreado)";f.d.armor=.45;boss=f;i+=1
			later(1.,func():if is_instance_valid(f):shout_enemy(f))
		hud.boss=boss;bark(player,"boss")
	else:
		cine=true;var b:=spawn_enemy(k[1],1,true);boss=b;b.set_state("cine");b.play("walk");var t:=create_tween();t.tween_property(b,"position:x",cam.x+330.,1.5);b.position.y=850.
		for f in team(0):f.move=Vector2.ZERO
		await t.finished;if not is_inside_tree():return
		b.play("laugh");b.set_meta("in",1);Snd.voice(b,"laugh")
		if not bot:await wait(1.1);b.play("calm");await say(Data.BOSSIN[k[1]]);hud.vs(b);Snd.sfx("bossroar",b.position.x);await wait(2.1)
		b.set_state("free");cine=false;hud.boss=b;b.play("idle");balloon(b,b.d.say,3.);later(9.,func():if is_inside_tree() and not over:bark(team(0).filter(func(f):return f.alive()).pick_random() if team(0).any(func(f):return f.alive()) else player,"boss"))
	while _live()>0:
		await wait(.2);if not is_inside_tree() or over:return
	hud.boss=null
func boss_phase(f:Fighter,p:int)->void: hud.warn("¡%s SE ENFADA!"%String(f.d.n).split(" «")[0] if p==1 else "¡ÚLTIMO ASALTO!");Snd.intensity(1.+p*.5);spawn_item(["te","bocata","tortilla"][p%3],cam+Vector2(randf_range(-300,300),200))
func _win()->void:
	over=true;cine=true;await wait(1.);if not is_inside_tree():return
	Snd.music("victoria")
	for f in team(0):
		if f.hp<=0.:f.hp=f.mhp*.3
		f.drop_wp(false);f.z=0.;f.set_state("win");f.play("win",1.,true);f.modulate.a=1.;f.face=1
	hud.go(false);over=false;if not bot:hud.win_msg();await wait(2.4);await say(Data.OUTRO[n-1])
	over=true;G.ck={};finished.emit(true)
# ================================================================ sucesos
func _enemy_down(f:Fighter)->void:
	kills+=1;add_score(int(float(f.d.pts)*(1.+minf(combo,40)*.05)));tok.erase(f)
	if f.boss:
		boss=null;shake(22.);Snd.sfx("quake",f.position.x);balloon(f,f.d.end,3.2);for o in foes(0).duplicate():if o!=f and o.hp>0.:o.hp=0.;o.launch(randf_range(-300,300),400.)
	else:
		if randf()<.22:balloon(f,f.d.bye,1.6)
		elif randf()<.18 and f.last:bark(f.last if f.last.team==0 else player,"kill")
		if randf()<.13:spawn_item(["moneda","moneda","te","churros","lata"].pick_random(),f.position)
	if f.cam_kill:_splat(f)
func gone(f:Fighter)->void: fighters.erase(f);f.queue_free()
func _splat(f:Fighter)->void: ## vuela contra la pantalla
	f.visible=false;var s:=Sprite2D.new();s.texture=f.sh.tex;s.region_enabled=true;s.region_rect=f.sp.region_rect;hud.add_child(s);var c:=get_viewport_rect().size;s.position=(f.mid()-cam)*Z+c*.5;s.scale=Vector2.ONE;var t:=create_tween();t.tween_property(s,"scale",Vector2.ONE*4.6,.32).set_ease(Tween.EASE_IN);t.parallel().tween_property(s,"position",c*Vector2(.5,.45),.32);t.parallel().tween_property(s,"rotation",5.8,.32)
	t.tween_callback(func():Snd.sfx("wall",cam.x,3.);Snd.sfx("break",cam.x);shake(24.);hud.crack(c*Vector2(.5,.45)));t.tween_interval(.35);t.tween_property(s,"position:y",c.y+700.,.9).set_ease(Tween.EASE_IN);t.tween_callback(s.queue_free);t.parallel().tween_callback(func():Snd.sfx("slide",cam.x))
func _hero_down(f:Fighter)->void:
	bark(f,"ko")
	if f.lead:
		combo=0;await wait(2.);if not is_inside_tree() or over:return
		lives-=1;retries+=1
		if lives>0:
			f.revive(1.);fx.wave(f.position,2.);shake(14.);f.en=maxf(f.en,50.);Special._area(f,420.,{d=8.,k="k",f=420.,s="hit3",unb=true})
		else:over=true;Snd.music("derrota");cine=true;finished.emit(false)
func combo_hit(o:Fighter,dm:float)->void:
	combo+=1;combo_t=2.4;best=maxi(best,combo);add_score(int(dm));tgt=o;tgt_t=3.
	if combo in[10,20,35,50,75,100]:hud.praise(["¡APAÑADO!","¡QUÉ BRUTO!","¡ESO DUELE!","¡SALVAJE!","¡SIN MERENDAR Y TODO!","¡PATRIMONIO DE MELILLA!"][[10,20,35,50,75,100].find(combo)]);Snd.ui("praise")
func hurt_lead(dm:float)->void: dmg_in+=dm;if dm>9.:combo=0;hud.hurt=1.;G.vib(40)
func add_score(p:int)->void: score+=p
func shout_enemy(f:Fighter)->void:
	if f.d.has("say") and bk_t<=0.:var s=f.d.say;balloon(f,s.pick_random() if s is Array else s,1.9);bk_t=3.5
func bark(f:Fighter,k:String)->void:
	if f==null or bk_t>0. and not(k in["team","boss"]):return
	bk_t=5.5;var s:=Data.bark(k,f.id);if s!="":balloon(f,s,2.2);Snd.blip(f)
func balloon(f:Fighter,s:String,t:float)->void:
	if s=="":return
	bal=bal.filter(func(b):return is_instance_valid(b))
	for b in bal.duplicate():if b.f==f:b.queue_free();bal.erase(b)
	if bal.size()>=2:bal[0].queue_free();bal.pop_front()
	var b:=Balloon.new(self,f,s,t);b.z_index=55;add_child(b);bal.append(b)
func cut(f:Fighter)->void:
	if f.lead:hud.cutin(f);slowmo(.45,.12)
	fx.txt(f.head(),String(f.d.sn).to_upper(),f.d.col,44)
func team_attack()->void: ## los cinco a la vez
	var E:=foes(0).filter(func(o):return o.alive() and onscreen(o) and o.state!="cine")
	if team_g<100. or cine or E.is_empty() or not player.can():return
	team_g=0.;cine=true;var L:=team(0).filter(func(f):return f.alive());hud.team_cut(L);Snd.sfx("charge",cam.x);balloon(player,Data.BARK.team[0][1],1.6);slowmo(.9,.1);await wait(.18);if not is_inside_tree():return
	for f in L:f.inv=3.
	zt=1.42
	for r in 3:
		for i in L.size():
			var f:Fighter=L[i];if E.is_empty() or not is_instance_valid(f):continue
			var o:Fighter=E[(i+r)%E.size()];if not is_instance_valid(o) or not o.alive():continue
			var sd:=1 if i%2==0 else -1;fx.dust(f.position,1.);f.position=o.position+Vector2(-sd*118,3);f.position.x=clampf(f.position.x,cam.x-hw+90.,cam.x+hw-90.);f.position.y=clampf(f.position.y,Data.Y0,Data.Y1);f.face=sd;f.set_state("free");f.attack(["cross","kick","round","bash","upper"][(i+r)%5],1.3);later(.12,func():if is_instance_valid(o) and is_instance_valid(f) and o.alive():f.hits[o]=1;f.hit(o,{d=13.,k="k" if r==2 else "m",f=260.,s="hit3",unb=true},o.mid(),2.4 if not f.lead else 1.));shake(6.);await wait(.07);if not is_inside_tree():return
		await wait(.16);if not is_inside_tree():return
	Snd.sfx("quake",cam.x);shake(24.);fx.wave(player.position,3.);zt=1.18
	for o in E:if is_instance_valid(o) and o.alive():player.hits={};player.hit(o,{d=16.,k="u",f=300.,s="hit3",unb=true,arc=true},o.mid())
	fx.txt(cam+Vector2(0,-120),"¡CINCO CONTRA TODOS!",Color(1,.85,.2),96);cine=false
func _taxi()->void: ## peligro: vehiculo que cruza la calle
	await wait(randf_range(2.,5.));if not is_inside_tree() or over or cine:return
	var d:=1 if randf()<.5 else -1;var y:=965.;hud.warn("¡QUE VIENE UN %s!"%["TAXI","CHURRERO"][int(n==8)]);Snd.sfx("horn",cam.x);await wait(1.);if not is_inside_tree():return
	var s:=Sheet.spr("taxi" if n!=8 else "furgo",1.25);s.position=Vector2(cam.x-d*(hw+500.),y+22.);s.scale.x*=(-d if n!=8 else d);world.add_child(s);var hits:={};Snd.sfx("engine",cam.x)
	while is_instance_valid(s) and absf(s.position.x-cam.x)<hw+620.:
		s.position.x+=d*1500.*get_process_delta_time()
		for f in fighters.duplicate():
			if f.alive() and not hits.has(f) and f.z<130. and f.state!="cine" and absf(f.position.x-s.position.x)<300. and absf(f.position.y-y)<58.:hits[f]=1;f.hurt(null,{d=22.,k="u",f=520.,unb=true},22.,d);fx.txt(f.head(),"¡ATROPELLO!",Color(1,.8,.2));Snd.sfx("wall",f.position.x)
		await get_tree().process_frame;if not is_inside_tree():return
	if is_instance_valid(s):s.queue_free()
# ================================================================ ambiente vivo
func _ambient(dt:float)->void:
	amb_t-=dt;if amb_t>0.:return
	if get_tree().get_nodes_in_group("amb").size()>2:return
	amb_t=randf_range(2.6,5.5);var d:=1 if randf()<.5 else -1;var q:=randf();var x0:=cam.x-d*(hw+140.)
	if n!=10 and q<.5: ## peaton
		var id:String=["vecina","turista","camarero"].pick_random();var S:=Sheet.get_c(id);var s:=Sprite2D.new();s.texture=S.tex;s.region_enabled=true;s.centered=false;s.scale=Vector2(d*.9,.9);s.position=Vector2(x0,664);var c:Color=info.tint;s.modulate=Color(c.r*.86,c.g*.84,c.b*.9);world.add_child(s);s.add_to_group("amb");var a:="run" if act and S.a.has("run") else "walk";var sp:=430. if a=="run" else 190.;var t:=0.
		while is_instance_valid(s) and (s.position.x-cam.x)*d<hw+150.:
			var e:=get_process_delta_time();t+=e;s.position.x+=d*sp*e;var F:Array=S.a[a].f;var f:Array=F[int(t*float(S.a[a].fps))%F.size()];s.region_rect=Rect2(f[0],f[1],f[2],f[3]);s.offset=Vector2(f[4],f[5]);await get_tree().process_frame;if not is_inside_tree():return
		if is_instance_valid(s):s.queue_free()
	else:
		var k:="gaviota" if n in[1,6,7] and q<.85 else("gato" if q>.8 else "paloma");if n==10:k="gato" if randf()<.35 else ""
		if k=="":return
		var y:=randf_range(230,420) if k!="gato" else 676.;var s:=Sheet.spr(k+"0",1. if k!="paloma" else .9);s.position=Vector2(x0,y);s.scale.x*=d;world.add_child(s) if k=="gato" else back.add_child(s);s.add_to_group("amb");if k!="gato":s.z_index=0
		var t:=0.;var sp:={"gaviota":260.,"paloma":330.,"gato":300.}[k] as float
		while is_instance_valid(s) and (s.position.x-cam.x)*d<hw+150.:
			var e:=get_process_delta_time();t+=e;s.position.x+=d*sp*e;if k!="gato":s.position.y=y+sin(t*2.)*26.
			var i:=int(t*(6. if k!="gaviota" else 4.))%2;s.texture=Sheet.ob(k+str(i));s.offset=-Sheet.piv(k+str(i));await get_tree().process_frame;if not is_inside_tree():return
		if is_instance_valid(s):s.queue_free()
# ================================================================ bucle
func _process(dt:float)->void:
	dt=minf(dt,.05);time+=dt;bk_t-=dt;splat_t-=dt;tgt_t-=dt;_cam(dt);if not bot:_ambient(dt)
	if combo_t>0.:combo_t-=dt;if combo_t<=0.:combo=0
	for f in fighters:f.ct0=maxf(0.,f.ct0-dt) if f.state=="free" else f.ct0
	if over or cine:return
	if act and n in[5,9]:
		haz-=dt
		if haz<=0.:haz=randf_range(9,16);var x:=clampf(player.position.x+randf_range(-60,60),cam.x-hw+100,cam.x+hw-100);fx.txt(Vector2(x,560),"¡AGUA VA!",Color(.7,.9,1));rain("tiesto",Vector2(x,player.position.y),1.,14.,null)
	if not bot:_control(dt)
	else:
		if team_g>=100. and _live()>2:team_attack()
func _control(dt:float)->void:
	var p:=player;var m:=Vector2(Input.get_axis("ml","mr"),Input.get_axis("mu","md"));if hud.stick.length()>.12:m=hud.stick
	if m.length()<.2:m=Vector2.ZERO
	p.look=0;p.move=m;var dx:=int(signf(m.x)) if absf(m.x)>.55 else 0
	if dx!=0 and tapd!=dx:
		if tapt>0. and ctl.get("ld",0)==dx:p.run=true
		ctl["ld"]=dx;tapt=.26;heldt=0.
	tapd=dx;tapt-=dt;heldt+=dt if dx!=0 else 0.
	if dx==0 and m.length()<.3:p.run=false
	elif heldt>.55 and not act:p.run=true
	for a in["atk","str","jump","dodge","grab","spec"]:
		if Input.is_action_just_pressed(a) or hud.pressed(a):bufa=a;buft=.16
	if bufa!="":
		buft-=dt
		if p.hs<=0. and p.do(bufa):bufa=""
		elif buft<=0.:bufa=""
	var bl:bool=Input.is_action_pressed("block") or hud.down("block")
	if bl and p.state=="free":p.do("block")
	elif p.state=="block" and not bl:p.set_state("free")
	if Input.is_action_just_pressed("team") or hud.pressed("team"):team_attack()
