extends RefCounted
## Prueba de controles, guardado y pantallas: envia toques, mando y teclado reales al arbol de entrada y mira que ocurre.
var m;var ok:=0;var ko:=0;var T:SceneTree
func chk(n:String,c:bool)->void:
	if c:ok+=1
	else:ko+=1
	print("  ","BIEN " if c else "FALLO ",n)
func w(n:int)->void: for i in n:await T.process_frame
func tc(i:int,p:Vector2,d:bool)->void: var e:=InputEventScreenTouch.new();e.index=i;e.position=p*m.get_viewport().get_screen_transform().get_scale();e.pressed=d;Input.parse_input_event(e)
func dg(i:int,p:Vector2)->void: var e:=InputEventScreenDrag.new();e.index=i;e.position=p*m.get_viewport().get_screen_transform().get_scale();Input.parse_input_event(e)
func jb(b:int,d:bool)->void: var e:=InputEventJoypadButton.new();e.button_index=b as JoyButton;e.pressed=d;Input.parse_input_event(e)
func ja(a:int,v:float)->void: var e:=InputEventJoypadMotion.new();e.axis=a as JoyAxis;e.axis_value=v;Input.parse_input_event(e)
func ky(k:int,d:bool)->void: var e:=InputEventKey.new();e.physical_keycode=k as Key;e.keycode=k as Key;e.pressed=d;Input.parse_input_event(e)
func calm(p:Fighter)->void:
	for i in 200:
		await T.process_frame
		if p.state=="free" and p.z<=0. and p.hs<=0.:break
	p.position=Vector2(maxf(p.position.x,700.),860);p.en=100.;p.hp=p.mhp;p.ci=0;p.ct0=0.
func start(main)->void:
	m=main;T=m.get_tree();m.get_window().size=Vector2i(1920,1080);var bak={};DirAccess.remove_absolute("user://partida.cfg");G.phase=1;G.hero="veterano";G.ck={}
	await m.play();var S:Stage=m.stage;var h=S.hud;await w(10)
	for i in 1500: ## historia: se salta con el boton SALTAR
		await w(4)
		if h.li>=0:tc(0,Vector2(h.S.x-150,80),true);await w(1);tc(0,Vector2(h.S.x-150,80),false)
		if not S.cine:break
	chk("la introduccion se puede saltar",not S.cine);var p:Fighter=S.player;S.ai=99
	# --- tactil
	await calm(p);var x0:=p.position.x;tc(0,Vector2(260,820),true);await w(2);dg(0,Vector2(380,820));await w(30);chk("tactil: palanca derecha mueve",p.position.x>x0+60.);x0=p.position.y;dg(0,Vector2(260,700));await w(25);chk("tactil: palanca arriba mueve en profundidad",p.position.y<x0-20.);tc(0,Vector2(260,700),false);await w(3);chk("tactil: al soltar se para",h.stick==Vector2.ZERO)
	for q in[["atk","atk"],["str","atk"],["jump","jump"],["grab","pick"],["dodge","dodge"],["block","block"],["spec","special"]]:
		await calm(p);p.move=Vector2.ZERO;p.face=1;var e0:=p.en;var b:Vector2=h.btn[q[0]][0];var seen:=false
		tc(1,b,true)
		for i in 12:
			await w(1);if p.state==q[1] or q[1]=="special" and p.en<e0-30. or q[1]=="pick" and p.state in["pick","hold","throw"]:seen=true
		tc(1,b,false);chk("tactil: boton "+q[0],seen);await w(40)
	await calm(p);tc(0,Vector2(260,820),true);await w(2);dg(0,Vector2(380,820));tc(1,h.btn.atk[0],true);await w(4);var two:bool=h.stick.x>.5 and p.state=="atk";tc(1,h.btn.atk[0],false);tc(0,Vector2(380,820),false);chk("tactil: dos dedos a la vez",two)
	await calm(p);p.position.x=S.cam.x;var o:Fighter=S.spawn_enemy("chandal",1);o.position=p.position+Vector2(100,0);o.set_meta("in",1);o.brain=null;o.mhp=900.;o.hp=900.;S.time+=9.;p.face=1;var c0:=S.best;var h0:=o.hp
	for f in S.team(0):if f!=p:f.brain=null
	for i in 5:tc(1,h.btn.atk[0],true);await w(2);tc(1,h.btn.atk[0],false);await w(14)
	chk("combo de golpes encadenado (%d)"%S.best,S.best>=3 and o.hp<h0);await w(90);await calm(p);o.set_state("free");o.position=p.position+Vector2(90,0);o.z=0.;p.face=1;await w(2)
	tc(1,h.btn.grab[0],true);await w(3);tc(1,h.btn.grab[0],false);await w(3);chk("agarre",p.state=="hold" and o.state=="held");h0=o.hp;tc(1,h.btn.grab[0],true);await w(2);tc(1,h.btn.grab[0],false);await w(40);chk("lanzamiento",o.hp<h0 and p.hold==null)
	await w(120);await calm(p);o.set_state("free");o.position=p.position+Vector2(110,0);o.face=-1;p.face=1;tc(1,h.btn.block[0],true);o.attack("hook");var st:=false
	for i in 40:
		await w(1)
		if o.state=="atk" and o.clip()>float(o.mv.h[0])-.12 and p.tm>.16:tc(1,h.btn.block[0],false);await w(1);tc(1,h.btn.block[0],true)
		if o.state=="stun":st=true
	tc(1,h.btn.block[0],false);chk("bloqueo a tiempo = contraataque",st)
	await w(30);await calm(p);var k0:=p.position;tc(1,h.btn.jump[0],true);await w(2);tc(1,h.btn.jump[0],false);await w(8);tc(1,h.btn.atk[0],true);await w(3);tc(1,h.btn.atk[0],false);chk("ataque aereo",p.mn=="jumpkick" and p.z>0.);await w(60)
	await calm(p);S.team_g=100.;for i in 3:var q:=S.spawn_enemy("gorrilla",1);q.position=p.position+Vector2(180+i*60,0);q.set_meta("in",1)
	var n0:float=S.foes(0).reduce(func(a,f):return a+f.hp,0.);tc(1,h.btn.team[0],true);await w(3);tc(1,h.btn.team[0],false);await w(260);chk("ataque en equipo",S.team_g<60. and S.foes(0).reduce(func(a,f):return a+f.hp,0.)<n0-60.)
	for f in S.foes(0).duplicate():S.gone(f)
	S.spawn_item("barra",p.position+Vector2(10,0));await calm(p)
	tc(1,h.btn.grab[0],true);await w(3);tc(1,h.btn.grab[0],false);await w(30);chk("recoger un arma",p.wp=="barra")
	p.hp=30.;S.spawn_item("bocata",p.position+Vector2(10,0));await w(30);await _eat(S,p,h);chk("comer recupera vida",p.hp>31.)
	# --- pausa y mando
	tc(1,h.btn.pause[0],true);await w(3);tc(1,h.btn.pause[0],false);chk("pausa tactil",m.scr=="pause" and T.paused);m.notification(Node.NOTIFICATION_WM_GO_BACK_REQUEST);await w(3);chk("boton atras de Android reanuda",m.scr=="game" and not T.paused);m.notification(Node.NOTIFICATION_WM_GO_BACK_REQUEST);await w(3);chk("boton atras pausa",m.scr=="pause");jb(JOY_BUTTON_START,true);await w(2);jb(JOY_BUTTON_START,false);await w(3);chk("mando: START reanuda",m.scr=="game")
	for f in S.foes(0).duplicate():S.gone(f)
	p.drop_wp(true);await calm(p);x0=p.position.x;ja(JOY_AXIS_LEFT_X,1.);await w(25);chk("mando: palanca",p.position.x>x0+50.);ja(JOY_AXIS_LEFT_X,0.);await w(3)
	for q in[[JOY_BUTTON_X,"atk"],[JOY_BUTTON_Y,"atk"],[JOY_BUTTON_A,"jump"],[JOY_BUTTON_B,"dodge"],[JOY_BUTTON_LEFT_SHOULDER,"block"],[JOY_BUTTON_RIGHT_SHOULDER,"pick"]]:
		await calm(p);var s_:=false;jb(q[0],true)
		for i in 10:await w(1);if p.state==q[1] or q[1]=="pick" and p.state in["hold","throw"]:s_=true
		jb(q[0],false);chk("mando: boton %d -> %s (%s)"%[q[0],q[1],p.state],s_);await w(40)
	await calm(p);var e1:=p.en;ja(JOY_AXIS_TRIGGER_RIGHT,1.);await w(6);ja(JOY_AXIS_TRIGGER_RIGHT,0.);chk("mando: gatillo = especial",p.en<e1-30.);await w(90)
	await calm(p);x0=p.position.x;ky(KEY_A,true);await w(20);ky(KEY_A,false);chk("teclado: A mueve",p.position.x<x0-30.);ky(KEY_ESCAPE,true);await w(3);ky(KEY_ESCAPE,false);chk("teclado: ESC pausa una sola vez",m.scr=="pause");m.resume()
	# --- derrota, victoria, guardado
	G.ck={phase=1,arena=2,score=77};G.save();G.ck={};G.load_all();chk("guardado del punto de control",int(G.ck.get("arena",0))==2)
	S.lives=1;p.inv=0.;p.set_state("free");p.hurt(null,{d=999.,k="k",f=200.,unb=true},9999.,1);await w(330);chk("sin vidas: pantalla de derrota",m.scr=="lose")
	await m.play();S=m.stage;await w(5);chk("reintento desde el punto de control",S!=null and S.ai==2)
	S.finished.emit(true);await w(10);chk("pantalla de victoria",m.scr=="win");chk("se desbloquea la fase 2",int(G.prog.un)==2 and G.phase==2);var bs:=int(G.prog.best[1]);G.cfg.music=.35;G.save();G.cfg.music=1.;G.prog.un=1;G.prog.best={};G.load_all();chk("progreso, record y ajustes sobreviven",int(G.prog.un)==2 and int(G.prog.best[1])==bs and is_equal_approx(G.cfg.music,.35))
	for a in[["title",m.title],["hero",m.heroes],["map",m.fases],["set",m.ajustes],["cred",m.creditos]]:a[1].call();await w(30);chk("pantalla "+a[0],m.scr==a[0])
	m.heroes(true);await w(20);m._named("Paquito");await w(20);G.load_all();chk("cambio de nombre guardado",G.prog.names.get(G.hero,"")=="Paquito" and G.hname(G.hero)=="Paquito")
	DirAccess.remove_absolute("user://partida.cfg");print("CONTROLES: %d bien, %d mal"%[ok,ko]);T.quit(0 if ko==0 else 3)
func _eat(S:Stage,p:Fighter,h)->void:
	await calm2(p)
	if p.hp<=31.:tc(1,h.btn.grab[0],true);await w(3);tc(1,h.btn.grab[0],false);await w(30)
func calm2(p:Fighter)->void:
	for i in 200:
		await T.process_frame
		if p.state=="free":break
