extends Node
## Pantallas: titulo, seleccion de heroe, mapa de fases, ajustes, creditos, pausa, victoria y derrota.
var tester;var ui:CanvasLayer;var root:Control;var world:Node3D;var stage:Stage;var scr:="";var show_h:Array=[];var cam:Camera3D;var ct:=Vector3.ZERO;var cp:=Vector3.ZERO;var cf:=Vector3.ZERO;var sel:=0;var load_c:Control;var back:=Callable();var tm:=0.;var env:StageEnv;var paused_ui:Control;var th:Theme
func _ready()->void:
	process_mode=Node.PROCESS_MODE_ALWAYS;get_tree().set_auto_accept_quit(false);get_tree().quit_on_go_back=false
	ui=CanvasLayer.new();ui.layer=10;add_child(ui);root=_full(Control.new());ui.add_child(root);_theme()
	if G.test.has("phase"):G.phase=int(G.test.phase);if G.test.has("hero"):G.hero=G.test.hero
	if G.test.has("run"):tester=load("res://scripts/test.gd").new();tester.start(self);return
	await _title()
func _full(c:Control)->Control: c.set_anchors_preset(Control.PRESET_FULL_RECT);return c
func _notification(w:int)->void:
	if w==NOTIFICATION_WM_CLOSE_REQUEST:G.save();get_tree().quit()
	elif w==NOTIFICATION_WM_GO_BACK_REQUEST:_goback()
	elif w==NOTIFICATION_APPLICATION_PAUSED or w==NOTIFICATION_APPLICATION_FOCUS_OUT:
		G.save();if stage and scr=="game" and not G.test.has("run"):_pause()
func _goback()->void:
	if scr=="game":_pause()
	elif scr=="pause":_resume()
	elif back.is_valid():back.call()
	else:G.save();get_tree().quit()
func _unhandled_input(e:InputEvent)->void: if e.is_action_pressed("ui_cancel") and scr!="game":_goback()
func _theme()->void:
	th=Theme.new();th.default_font=G.font("o");th.default_font_size=26;var mk:=func(c:Color,b:Color,w:=3)->StyleBoxFlat:var s:=StyleBoxFlat.new();s.bg_color=c;s.border_color=b;s.set_border_width_all(w);s.set_corner_radius_all(14);s.content_margin_left=26;s.content_margin_right=26;s.content_margin_top=10;s.content_margin_bottom=10;s.shadow_color=Color(0,0,0,.4);s.shadow_size=8;return s
	th.set_stylebox("normal","Button",mk.call(Color(.55,.05,.09,.92),Color(.95,.70,.32)));th.set_stylebox("hover","Button",mk.call(Color(.70,.08,.12,.95),Color(1,.85,.5)));th.set_stylebox("focus","Button",mk.call(Color(1,1,1,.06),Color(1,.95,.7),5));th.set_stylebox("pressed","Button",mk.call(Color(.35,.02,.05,.95),Color(1,.85,.5)));th.set_stylebox("disabled","Button",mk.call(Color(.12,.13,.2,.85),Color(.35,.37,.48)))
	th.set_font("font","Button",G.font("b"));th.set_font_size("font_size","Button",32);th.set_color("font_color","Button",Color(1,.96,.86));th.set_color("font_hover_color","Button",Color.WHITE);th.set_color("font_disabled_color","Button",Color(.55,.58,.7));th.set_stylebox("panel","PanelContainer",mk.call(Color(.03,.045,.11,.90),Color(.95,.70,.32,.55),2))
	th.set_stylebox("normal","LineEdit",mk.call(Color(.02,.03,.08,.9),Color(.95,.70,.32,.7),2));root.theme=th
	var g:=mk.call(Color(.02,.03,.08,.9),Color(.95,.70,.32,.5),2) as StyleBoxFlat;g.content_margin_top=5;g.content_margin_bottom=5;th.set_stylebox("slider","HSlider",g);var a:=g.duplicate() as StyleBoxFlat;a.bg_color=Color(.75,.10,.12);th.set_stylebox("grabber_area","HSlider",a);th.set_stylebox("grabber_area_highlight","HSlider",a)
func _btn(p:Node,t:String,f:Callable,w:=330.,sz:=32)->Button:
	var b:=Button.new();b.text=t;b.custom_minimum_size=Vector2(w,62);b.add_theme_font_size_override("font_size",sz);b.pressed.connect(func():Snd.ui("ok");f.call());b.focus_entered.connect(func():Snd.ui("mv"));p.add_child(b);return b
func _lab(p:Node,t:String,sz:=26,c:=Color(1,.97,.9),f:="o",al:=0)->Label:
	var l:=Label.new();l.text=t;l.add_theme_font_override("font",G.font(f));l.add_theme_font_size_override("font_size",sz);l.add_theme_color_override("font_color",c);l.add_theme_color_override("font_outline_color",Color(.04,.02,.08,.9));l.add_theme_constant_override("outline_size",maxi(4,sz/7));l.horizontal_alignment=al;p.add_child(l);return l
func _clear()->void:
	for c in root.get_children():c.queue_free()
func _box(anc:int,off:=Vector2.ZERO,vert:=true,sep:=14)->BoxContainer:
	var b:BoxContainer=VBoxContainer.new() if vert else HBoxContainer.new();b.add_theme_constant_override("separation",sep);root.add_child(b);b.set_anchors_and_offsets_preset(anc);b.position+=off;b.grow_horizontal=Control.GROW_DIRECTION_BOTH;b.grow_vertical=Control.GROW_DIRECTION_BOTH
	if anc in[Control.PRESET_BOTTOM_LEFT,Control.PRESET_TOP_LEFT,Control.PRESET_CENTER_LEFT]:b.grow_horizontal=Control.GROW_DIRECTION_END
	if anc in[Control.PRESET_BOTTOM_RIGHT,Control.PRESET_TOP_RIGHT,Control.PRESET_CENTER_RIGHT]:b.grow_horizontal=Control.GROW_DIRECTION_BEGIN
	if anc in[Control.PRESET_BOTTOM_LEFT,Control.PRESET_BOTTOM_RIGHT,Control.PRESET_CENTER_BOTTOM]:b.grow_vertical=Control.GROW_DIRECTION_BEGIN
	if anc in[Control.PRESET_TOP_LEFT,Control.PRESET_TOP_RIGHT,Control.PRESET_CENTER_TOP]:b.grow_vertical=Control.GROW_DIRECTION_END
	return b
func _loading(t:String)->void:
	if load_c:load_c.queue_free()
	load_c=_full(ColorRect.new());load_c.color=Color(.015,.02,.06);ui.add_child(load_c);load_c.theme=th
	var ph:="res://ui/ph_%d.jpg"%G.phase
	if t.begins_with("Fase") and ResourceLoader.exists(ph):var i:=TextureRect.new();_full(i);i.texture=load(ph);i.expand_mode=TextureRect.EXPAND_IGNORE_SIZE;i.stretch_mode=TextureRect.STRETCH_KEEP_ASPECT_COVERED;i.modulate=Color(.45,.45,.55);load_c.add_child(i)
	var l:=_lab(load_c,t,64,Color(1,.9,.6),"t",1);_full(l);l.vertical_alignment=VERTICAL_ALIGNMENT_CENTER;var k:=_lab(load_c,["Consejo: lanza a un enemigo contra otro y caerán los dos.","Consejo: esquivar justo antes del golpe ralentiza el tiempo.","Consejo: los barriles explotan. Tú verás.","Consejo: la paella cura a todo el equipo.","Consejo: con la barra de equipo llena, ¡todos a una!","Consejo: toca el retrato de un amigo para controlarlo.","Consejo: los jefes avisan en el suelo antes de golpear."][randi()%7],26,Color(.85,.9,1),"o",1);k.set_anchors_and_offsets_preset(Control.PRESET_BOTTOM_WIDE);k.position.y-=70
	for i in 3:await get_tree().process_frame
func _unload()->void:
	var c:=load_c;load_c=null
	if c==null:return
	for i in 4:await get_tree().process_frame
	var t:=c.create_tween();t.tween_property(c,"modulate:a",0.,.45);t.finished.connect(c.queue_free)
func _kill()->void:
	get_tree().paused=false;Engine.time_scale=float(G.test.get("speed","1"))
	if stage:stage.queue_free();stage=null
	if world:world.queue_free();world=null
	show_h=[];env=null;cam=null;await get_tree().process_frame
# ------------------------------------------------ plaza de fondo para los menus
func _plaza()->void:
	if world:return
	await _loading("Operación Salvar a Papá Noel");await _kill();world=Node3D.new();add_child(world);env=StageEnv.new();world.add_child(env);env.build("f1",Data.ph(1),mini(G.quality(),2));env.focus=Vector3(66,0,3)
	for i in 5:
		var id:String=Data.HERO[i];var h:=Chara.new();world.add_child(h);h.setup(id,G.quality());h.position=Vector3(66+(i-2)*1.12,0,4.-absf(i-2)*.25);h.play("calm",0.,1.,i*.4);show_h.append(h)
	cam=Camera3D.new();cam.cull_mask=3;world.add_child(cam);cam.current=true;cam.fov=40;cp=Vector3(66,1.6,11);cf=Vector3(66,1.3,3);cam.position=cp;await _unload()
func _process(dt:float)->void:
	tm+=dt
	if cam and is_instance_valid(cam) and world:
		var p:=cp+Vector3(sin(tm*.25)*.25,sin(tm*.33)*.08,0);cam.position=cam.position.lerp(p,1.-exp(-2.6*dt));ct=ct.lerp(cf,1.-exp(-3.5*dt)) if ct!=Vector3.ZERO else cf;cam.look_at(ct);env.aim(cam)
		for h in show_h:h.pose.look=cam.position;h.pose.look_w=.8
func _title()->void:
	await _plaza();scr="title";back=Callable();_clear();Snd.music("tema");Snd.ambience("a_ciudad");cp=Vector3(64.2,1.35,9.4);cf=Vector3(64.4,1.55,3.)
	for i in 5:show_h[i].play("calm",.3);show_h[i].expr("feliz")
	var t:=_box(Control.PRESET_TOP_LEFT,Vector2(70,40),true,-26);_lab(t,"Operación Salvar a",58,Color(1,.95,.85),"t");_lab(t,"PAPÁ NOEL",150,Color(1,.22,.18),"t").add_theme_color_override("font_outline_color",Color(1,.93,.75));_lab(t," ",12);_lab(t,"Cinco amigos. Una ciudad. Muchas tortas.",28,Color(1,.85,.5))
	var b:=_box(Control.PRESET_BOTTOM_LEFT,Vector2(74,-44),true,12);var first:=_btn(b,"JUGAR" if int(G.prog.un)==1 else "CONTINUAR",func():_select())
	var r:=HBoxContainer.new();r.add_theme_constant_override("separation",12);b.add_child(r);_btn(r,"FASES",func():_map(),159,28);_btn(r,"AJUSTES",func():_settings(func():_title()),159,28);var r2:=HBoxContainer.new();r2.add_theme_constant_override("separation",12);b.add_child(r2);_btn(r2,"CRÉDITOS",func():_credits(),159,28);_btn(r2,"SALIR",func():G.save();get_tree().quit(),159,28);first.grab_focus()
func _select()->void:
	await _plaza();scr="select";back=_title;sel=Data.HERO.find(G.hero);_draw_select()
func _draw_select()->void:
	_clear();var id:String=Data.HERO[sel];var c:Dictionary=Data.CH[id];var x:=66.+(sel-2)*1.12;cp=Vector3(x+.95,1.45,7.2);cf=Vector3(x+.85,1.12,3.)
	for i in 5:show_h[i].play(c.win if i==sel else "calm",.25);show_h[i].expr("feliz" if i==sel else "calma")
	Snd.sfx("whoosh",Vector3(x,1,5),-10)
	var hd:=_box(Control.PRESET_CENTER_TOP,Vector2(0,14));_lab(hd,"ELIGE A TU HÉROE",54,Color(1,.92,.7),"t",1)
	var pn:=PanelContainer.new();root.add_child(pn);pn.set_anchors_and_offsets_preset(Control.PRESET_CENTER_RIGHT);pn.grow_horizontal=Control.GROW_DIRECTION_BEGIN;pn.grow_vertical=Control.GROW_DIRECTION_BOTH;pn.position.x-=60;var v:=VBoxContainer.new();v.custom_minimum_size.x=470;v.add_theme_constant_override("separation",6);pn.add_child(v)
	_lab(v,G.hname(id),50,c.col.lightened(.3),"b");_lab(v,c.t,24,Color(.85,.9,1));var N:=["Fuerza","Velocidad","Resistencia","Técnica"]
	for i in 4:
		var h:=HBoxContainer.new();v.add_child(h);_lab(h,N[i],22).custom_minimum_size.x=150
		for k in 5:var q:=ColorRect.new();q.custom_minimum_size=Vector2(46,14);q.size_flags_vertical=Control.SIZE_SHRINK_CENTER;q.color=c.col if k<int(c.st[i]) else Color(.18,.2,.3);h.add_child(q)
	_lab(v,"Especial: "+c.sn,25,Color(1,.85,.45));var s:=_lab(v,c.sd,21,Color(.9,.93,1));s.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART;s.custom_minimum_size=Vector2(470,84)
	var e:=LineEdit.new();e.placeholder_text="Ponle su nombre real";e.text=G.prog.names.get(id,"");e.max_length=16;e.add_theme_font_size_override("font_size",24);e.text_changed.connect(func(t:String):
		if t.strip_edges()=="":G.prog.names.erase(id)
		else:G.prog.names[id]=t.strip_edges())
	e.text_submitted.connect(func(_t):G.save();_draw_select());v.add_child(e)
	var b:=_box(Control.PRESET_CENTER_BOTTOM,Vector2(0,-24),false,16);_btn(b,"VOLVER",func():_title(),170,28)
	for i in 5:
		var pb:=TextureButton.new();pb.texture_normal=load("res://ui/por_%s.png"%Data.HERO[i]);pb.ignore_texture_size=true;pb.stretch_mode=TextureButton.STRETCH_KEEP_ASPECT;pb.custom_minimum_size=Vector2(96,96) if i==sel else Vector2(74,74);pb.modulate=Color.WHITE if i==sel else Color(.6,.62,.75);pb.size_flags_vertical=Control.SIZE_SHRINK_END;pb.pressed.connect(func():sel=i;Snd.ui("mv");_draw_select());b.add_child(pb)
	_btn(b,"¡A LUCHAR!",func():G.hero=Data.HERO[sel];G.save();_map(),250,34).grab_focus()
func _map()->void:
	await _plaza();scr="map";back=_select;_clear();cp=Vector3(75,6.5,12);cf=Vector3(82,4.5,-8);var sh:=_full(ColorRect.new());sh.color=Color(.01,.015,.05,.55);sh.mouse_filter=Control.MOUSE_FILTER_IGNORE;root.add_child(sh)
	var hd:=_box(Control.PRESET_CENTER_TOP,Vector2(0,10));_lab(hd,"MELILLA, NOCHEBUENA",50,Color(1,.92,.7),"t",1);var g:=GridContainer.new();g.columns=5;g.add_theme_constant_override("h_separation",14);g.add_theme_constant_override("v_separation",12);root.add_child(g);g.set_anchors_and_offsets_preset(Control.PRESET_CENTER);g.grow_horizontal=Control.GROW_DIRECTION_BOTH;g.grow_vertical=Control.GROW_DIRECTION_BOTH
	for i in range(1,11):
		var un:=i<=int(G.prog.un) or G.test.has("all");var b:=Button.new();b.custom_minimum_size=Vector2(270,214);b.disabled=not un;b.clip_contents=true;g.add_child(b);var im:=TextureRect.new();im.texture=load("res://ui/ph_%d.jpg"%i);im.expand_mode=TextureRect.EXPAND_IGNORE_SIZE;im.stretch_mode=TextureRect.STRETCH_KEEP_ASPECT_COVERED;im.position=Vector2(8,8);im.size=Vector2(254,140);im.mouse_filter=Control.MOUSE_FILTER_IGNORE;im.modulate=Color.WHITE if un else Color(.22,.24,.35);b.add_child(im)
		var l:=_lab(b,"%d · %s"%[i,Data.ph(i).n],21,Color(1,.96,.86) if un else Color(.55,.58,.7),"b");l.position=Vector2(12,150);l.size=Vector2(248,26);l.clip_text=true;var bs:Dictionary=G.prog.best.get(i,{});var l2:=_lab(b,("Récord %d · Rango %s"%[bs.score,bs.rank]) if bs.has("score") else(Data.ph(i).sub if un else "Bloqueada"),17,Color(1,.8,.45) if bs.has("score") else Color(.75,.8,.95));l2.position=Vector2(12,177);l2.size=Vector2(248,24);l2.clip_text=true
		if un:b.pressed.connect(func():Snd.ui("ok");play(i))
		if i==mini(int(G.prog.un),10):b.grab_focus()
	var bk:=_box(Control.PRESET_BOTTOM_LEFT,Vector2(40,-14));_btn(bk,"VOLVER",func():_select(),170,26)
	var df:=_box(Control.PRESET_BOTTOM_RIGHT,Vector2(-40,-14),false,10);_lab(df,"Dificultad",24);_opt(df,["Fácil","Normal","Difícil"],int(G.cfg.diff),func(i):G.cfg.diff=i;G.save())
func _opt(p:Node,o:Array,cur:int,f:Callable)->void:
	var h:=HBoxContainer.new();h.add_theme_constant_override("separation",6);p.add_child(h);var bs:=[]
	for i in o.size():
		var b:=Button.new();b.text=o[i];b.toggle_mode=true;b.button_pressed=i==cur;b.add_theme_font_size_override("font_size",22);b.add_theme_font_override("font",G.font("o"));b.modulate=Color.WHITE if i==cur else Color(.6,.62,.75);h.add_child(b);bs.append(b)
		b.pressed.connect(func():
			for k in bs.size():bs[k].button_pressed=k==i;bs[k].modulate=Color.WHITE if k==i else Color(.6,.62,.75)
			Snd.ui("mv");f.call(i))
func _settings(ret:Callable,parent:Control=null)->void:
	var pr:=scr
	if parent==null:_clear()
	scr="set"
	var R:Control=parent if parent else root;var c:=_full(Control.new());R.add_child(c);back=func():G.save();c.queue_free();scr=pr;ret.call()
	var sh:=_full(ColorRect.new());sh.color=Color(.01,.015,.05,.72);c.add_child(sh);var pn:=PanelContainer.new();c.add_child(pn);pn.set_anchors_and_offsets_preset(Control.PRESET_CENTER);pn.grow_horizontal=Control.GROW_DIRECTION_BOTH;pn.grow_vertical=Control.GROW_DIRECTION_BOTH;var v:=VBoxContainer.new();v.add_theme_constant_override("separation",5);pn.add_child(v);_lab(v,"AJUSTES",38,Color(1,.85,.5),"b",1)
	var g:=GridContainer.new();g.columns=2;g.add_theme_constant_override("h_separation",26);g.add_theme_constant_override("v_separation",5);v.add_child(g)
	var sl:=func(n:String,k:String,a:float,b:float):
		_lab(g,n,24);var s:=HSlider.new();s.min_value=a;s.max_value=b;s.step=.05;s.value=G.cfg[k];s.custom_minimum_size=Vector2(430,30);s.size_flags_vertical=Control.SIZE_SHRINK_CENTER;s.value_changed.connect(func(x):G.cfg[k]=x;G.apply());g.add_child(s)
	sl.call("Música","music",0.,1.);sl.call("Efectos","sfx",0.,1.);sl.call("Voces","voice",0.,1.);sl.call("Tamaño de botones","btn",.75,1.25);sl.call("Temblor de cámara","shake",0.,1.);sl.call("Escala de resolución","scale",.6,1.)
	_lab(g,"Calidad gráfica",24);_opt(g,["Auto","Baja","Media","Alta"],int(G.cfg.quality)+1,func(i):G.cfg.quality=i-1;G.apply());_lab(g,"Fotogramas",24);_opt(g,["30","60"],0 if int(G.cfg.fps)==30 else 1,func(i):G.cfg.fps=[30,60][i];G.apply());_lab(g,"Suavizado",24);_opt(g,["No","FXAA","MSAA"],int(G.cfg.aa),func(i):G.cfg.aa=i;G.apply());_lab(g,"Vibración",24);_opt(g,["No","Sí"],1 if G.cfg.vib else 0,func(i):G.cfg.vib=i==1);_lab(g,"Números de daño",24);_opt(g,["No","Sí"],1 if G.cfg.nums else 0,func(i):G.cfg.nums=i==1)
	if parent:_lab(v,"La calidad de sombras y decorado se aplica al empezar la siguiente fase.",18,Color(.7,.76,.9),"o",1)
	_btn(v,"LISTO",func():back.call()).grab_focus()
const CRED:="[center][font_size=56]OPERACIÓN SALVAR A PAPÁ NOEL[/font_size]\n\nProtagonizado por\n[font_size=38]%s[/font_size]\n\ny la ciudad de\n[font_size=38]MELILLA[/font_size]\n\nCartografía de Melilla\n© colaboradores de OpenStreetMap y Overture Maps Foundation (ODbL)\n\nMalla humana base y formas\nMakeHuman Community (CC0)\n\nCaptura de movimiento\nCarnegie Mellon University Graphics Lab — mocap.cs.cmu.edu\nLos datos se obtuvieron de mocap.cs.cmu.edu, base de datos creada con financiación de NSF EIA-0196217\n\nInstrumentos muestreados\nFluidR3 GM — Frank Wen (MIT)\n\nMotor\nGodot Engine (MIT) — © Juan Linietsky, Ariel Manzur y colaboradores\nFísicas: Jolt Physics (MIT)\n\nTipografías (OFL / Apache)\nBangers · Lobster · Oswald · Mountains of Christmas\n\nMúsica, sonidos, personajes, escenarios, texturas y código\ncreados expresamente para este juego\n\nLos enemigos son duendes hechizados:\ncualquier parecido con primos reales es pura coincidencia.\n\n\n[font_size=44]¡FELIZ NAVIDAD![/font_size][/center]"
func _credits(fin:=false)->void:
	await _plaza();scr="cred";back=_title;_clear();Snd.music("tema" if not fin else "rescate");cp=Vector3(66,1.5,10.5);cf=Vector3(66,2.2,0);for h in show_h:h.play(Data.CH[h.id].win,.3);h.expr("feliz")
	var sh:=_full(ColorRect.new());sh.color=Color(.01,.015,.05,.6);root.add_child(sh);var r:=RichTextLabel.new();r.bbcode_enabled=true;r.scroll_active=false;r.fit_content=true;r.add_theme_font_size_override("normal_font_size",25);r.add_theme_font_override("normal_font",G.font("o"));var ns:=[];for h in Data.HERO:ns.append(G.hname(h))
	r.text=CRED%"\n".join(ns);r.size=Vector2(1200,1800);r.position=Vector2(root.size.x/2-600,root.size.y);root.add_child(r);var t:=r.create_tween();t.tween_property(r,"position:y",-1750.,42.);t.finished.connect(func():if scr=="cred":_title())
	var b:=_box(Control.PRESET_BOTTOM_RIGHT,Vector2(-40,-20));_btn(b,"VOLVER",func():_title(),180,26).grab_focus()
# ------------------------------------------------ partida
func play(i:int)->void:
	G.phase=i;_clear();scr="load";await _loading("Fase %d\n%s"%[i,Data.ph(i).n]);await _kill();stage=Stage.new();stage.process_mode=Node.PROCESS_MODE_PAUSABLE;add_child(stage);stage.finished.connect(_end);stage.hud.pause.connect(_pause);scr="game";back=Callable();await _unload()
func _pause()->void:
	if scr!="game" or get_tree().paused:return
	stage.hud.release_all();get_tree().paused=true;scr="pause";_clear();var c:=_full(ColorRect.new());c.color=Color(.01,.015,.05,.72);root.add_child(c);var b:=_box(Control.PRESET_CENTER,Vector2.ZERO,true,12);_lab(b,"PAUSA",72,Color(1,.85,.5),"b",1);_btn(b,"SEGUIR",_resume,360).grab_focus();_btn(b,"AJUSTES",func():_settings(func():scr="pause";back=Callable(),root),360);_btn(b,"REINICIAR FASE",func():play(G.phase),360);_btn(b,"SALIR AL MAPA",func():_map(),360)
	_lab(b,"GOLPE ×4 combo · FUERTE derriba · SALTO + GOLPE patada voladora · BLOQUEO + GOLPE agarra\nAGARRADO: GOLPE rodillazo, FUERTE lanza · ESPECIAL gasta media barra · EQUIPO con la estrella llena",19,Color(.85,.9,1),"o",1)
func _resume()->void: _clear();get_tree().paused=false;scr="game";back=Callable()
func _end(win:bool)->void:
	if not win:_lost();return
	var s:Dictionary=stage.stats();var b:Dictionary=G.prog.best.get(G.phase,{})
	var rec:=not b.has("score") or int(s.score)>int(b.score)
	if rec:G.prog.best[G.phase]={score=s.score,rank=s.rank}
	G.prog.un=maxi(int(G.prog.un),mini(G.phase+1,10));G.save();scr="res";back=_map;_clear()
	var bx:=_box(Control.PRESET_CENTER_LEFT,Vector2(80,0),true,8);_lab(bx,"¡FASE SUPERADA!" if G.phase<10 else "¡PAPÁ NOEL, RESCATADO!",66,Color(1,.85,.4),"t");var pn:=PanelContainer.new();bx.add_child(pn);var h:=HBoxContainer.new();h.add_theme_constant_override("separation",40);pn.add_child(h);var v:=VBoxContainer.new();h.add_child(v)
	_lab(v,"Puntuación   %d%s"%[s.score,"   ¡RÉCORD!" if rec else ""],28);_lab(v,"Tiempo   %d:%02d"%[int(s.time)/60,int(s.time)%60],28);_lab(v,"Combo máximo   %d"%s.combo,28);_lab(v,"Enemigos derrotados   %d"%s.kos,28);var rk:=VBoxContainer.new();h.add_child(rk);_lab(rk,"RANGO",24,Color(.85,.9,1),"o",1);_lab(rk,s.rank,120,{"S":Color(1,.85,.3),"A":Color(.4,1,.5),"B":Color(.4,.75,1),"C":Color(.8,.8,.85)}[s.rank],"b",1)
	var r:=HBoxContainer.new();r.add_theme_constant_override("separation",12);bx.add_child(r)
	if G.phase<10:_btn(r,"SIGUIENTE FASE",func():play(G.phase+1),330).grab_focus()
	else:_btn(r,"CRÉDITOS",func():_credits(true),330).grab_focus()
	_btn(r,"REPETIR",func():play(G.phase),180,28);_btn(r,"MAPA",func():_map(),150,28)
func _lost()->void:
	scr="lost";back=_map;_clear();var c:=_full(ColorRect.new());c.color=Color(.12,0.,.02,.55);root.add_child(c);var b:=_box(Control.PRESET_CENTER,Vector2.ZERO,true,14);_lab(b,"HABÉIS CAÍDO…",84,Color(1,.3,.22),"t",1);_lab(b,"Pero Papá Noel todavía os necesita.",30,Color(1,.92,.85),"o",1);_btn(b,"¡ARRIBA! (desde esta zona)",func():_clear();scr="game";back=Callable();stage.resume_checkpoint(),420).grab_focus();_btn(b,"REINICIAR FASE",func():play(G.phase),420);_btn(b,"SALIR AL MAPA",func():_map(),420)
