extends SceneTree
# Prueba de controles: pulsaciones tactiles y mando inyectados como eventos reales del sistema
var S;var ok:=0;var bad:=0
func _init()->void: call_deferred("go")
func chk(n:String,c:bool)->void:
	if c:ok+=1
	else:bad+=1
	print(("BIEN  " if c else "FALLO ")+n)
func fr(n:int)->void: for i in n:await physics_frame
func tp(p:Vector2,d:bool,i:=0)->void:
	var e:=InputEventScreenTouch.new();e.index=i;e.position=S.hud.d.get_global_transform_with_canvas()*p*Vector2(root.size)/root.get_visible_rect().size;e.pressed=d;Input.parse_input_event(e)
func drag(p:Vector2,r:Vector2,i:=0)->void:
	var e:=InputEventScreenDrag.new();e.index=i;var k:=Vector2(root.size)/root.get_visible_rect().size;e.position=p*k;e.relative=r*k;Input.parse_input_event(e)
func tap(b:String)->void: tp(S.hud.btn[b][0],true,3);await fr(3);tp(S.hud.btn[b][0],false,3)
func joy(b:int,d:bool)->void: var e:=InputEventJoypadButton.new();e.button_index=b;e.pressed=d;Input.parse_input_event(e)
func rest()->void:
	for i in 200:
		await physics_frame
		if S.player.st==0:break
	await fr(12)
func go()->void:
	await process_frame;var g=root.get_node("G");g.test={"nosave":"1","noprologue":"1","q":"0"};g.phase=1;g.hero="veterano"
	S=load("res://scripts/stage.gd").new();root.add_child(S);for i in 1200:
		await physics_frame
		if "inicio" in S.log:break
		S.skip=true
	await fr(20);var P=S.player;S.ai=0;S.arenas=[[140,[["chandal"]]]];S.lock=[]
	chk("la fase arranca y el jugador tiene el control",not S.cine and P.st==0)
	var x0:Vector3=P.global_position;tp(Vector2(200,540),true);await fr(2);drag(Vector2(300,540),Vector2(100,0));await fr(60);chk("joystick derecha mueve (%.1f m)"%(P.global_position-x0).length(),(P.global_position-x0).length()>2.);chk("corre a fondo",P.ch.clip=="run")
	drag(Vector2(200,440),Vector2(-100,-100));await fr(10);var z0:float=P.global_position.z;await fr(30);chk("joystick arriba aleja de camara",P.global_position.z<z0-.3);tp(Vector2(200,440),false);await fr(30);chk("al soltar se para",Vector2(P.velocity.x,P.velocity.z).length()<.3)
	await tap("atk");await fr(3);chk("golpe",P.st==P.S.ATK);await fr(6);await tap("atk");await fr(22);chk("encadena combo (%d)"%P.combo,P.combo>=2 or P.st==P.S.ATK);await rest()
	await tap("str");await fr(2);chk("golpe fuerte",P.st==P.S.ATK);await rest()
	await tap("jump");await fr(6);chk("salto",P.st==P.S.AIR and P.global_position.y>.2);await tap("atk");await fr(3);chk("patada voladora: "+P.ch.clip,P.st in[P.S.AIR,P.S.ATK]);await rest()
	await tap("dodge");await fr(2);chk("esquiva",P.st==P.S.DODGE);await rest()
	tp(S.hud.btn.block[0],true,4);await fr(6);chk("bloqueo mantenido",P.st==P.S.BLOCK);tp(S.hud.btn.block[0],false,4);await fr(4);chk("bloqueo suelto",P.st==P.S.MOVE)
	P.en=100.;await tap("spec");await fr(3);chk("especial consume energia (%d)"%P.en,P.en<60.);await rest()
	S.drop("baston",P.global_position+Vector3(.6,0,0),true);await fr(4);await tap("grab");await fr(30);chk("recoge arma: "+str(P.wp),str(P.wp)!="");await rest()
	var e=S.spawn("chandal",0,false,P.global_position+P.fwd()*1.0);e.brain.cd=99.;e.invuln=0.;P.tgt=e;await fr(8);await tap("grab");await fr(16);chk("agarra a un enemigo",P.st==P.S.GRAB);if P.st==P.S.GRAB:
		await tap("str");await fr(30);chk("lo lanza",e.st!=e.S.HELD)
	await rest();var p0=S.player;tp(Vector2(S.hud.sw[1][0].get_center()),true,5);await fr(2);tp(Vector2(10,10),false,5);chk("cambio de personaje tocando el retrato: "+S.player.id,S.player!=p0);await rest()
	S.team_e=100.;await tap("team");await fr(6);chk("ataque de equipo (barra %d)"%S.team_e,S.team_e<100.);await fr(200);await rest()
	var y0:float=S.cam.uyaw;tp(Vector2(1000,200),true,6);await fr(1);drag(Vector2(1100,200),Vector2(100,0),6);await fr(2);chk("arrastrar gira la camara",absf(S.cam.uyaw-y0)>.1);tp(Vector2(1100,200),false,6)
	P=S.player;await rest();joy(JOY_BUTTON_X,true);await fr(4);joy(JOY_BUTTON_X,false);chk("mando X golpe",P.st==P.S.ATK);await rest();joy(JOY_BUTTON_A,true);await fr(5);joy(JOY_BUTTON_A,false);chk("mando A salto",P.st==P.S.AIR);await rest()
	var m:=InputEventJoypadMotion.new();m.axis=JOY_AXIS_LEFT_X;m.axis_value=1.;Input.parse_input_event(m);var xx:float=P.global_position.x;await fr(40);chk("mando stick mueve (%.1f m)"%(P.global_position.x-xx),P.global_position.x>xx+1.);m=m.duplicate();m.axis_value=0.;Input.parse_input_event(m)
	joy(JOY_BUTTON_DPAD_UP,true);await fr(3);joy(JOY_BUTTON_DPAD_UP,false);chk("mando cambio",S.player!=P)
	var h=S.player;h.hp=1.;h.invuln=0.;h.take(50.,"k",Vector3.RIGHT,null,4.);await fr(150);chk("si cae el jugador se pasa a otro amigo: "+S.player.id,S.player!=h and S.player.alive())
	S.over=false;for q in S.heroes:q.invuln=0.;q.take(9999.,"k",Vector3.RIGHT,null,4.)
	await fr(200);chk("sin amigos en pie hay derrota",S.over);S.resume_checkpoint();await fr(30);chk("reintento revive a los cinco",S.heroes.filter(func(a):return a.alive()).size()==5 and not S.over)
	print("RESULTADO controles: %d bien, %d fallos"%[ok,bad]);quit(1 if bad else 0)
