extends Node
## Pantallas: titulo, amigos, fases, ajustes, creditos, pausa, victoria, derrota y final.
var ui:=CanvasLayer.new();var root:=Control.new();var stage:Stage;var scr:="";var th:Theme;var back:Callable;var tester;var cover:ColorRect;var fin:Final;var lob:Lobby
const INK:=Color(.05,.03,.08);const CREAM:=Color(1,.97,.88);const GOLD:=Color(1,.86,.30)
func _ready()->void:
	process_mode=Node.PROCESS_MODE_ALWAYS;get_tree().set_auto_accept_quit(false);get_tree().quit_on_go_back=false;ui.layer=10;add_child(ui);root.set_anchors_preset(Control.PRESET_FULL_RECT);root.mouse_filter=Control.MOUSE_FILTER_IGNORE;ui.add_child(root);_theme()
	cover=ColorRect.new();cover.set_anchors_preset(Control.PRESET_FULL_RECT);cover.color=INK;cover.mouse_filter=Control.MOUSE_FILTER_IGNORE;ui.add_child(cover);cover.modulate.a=0.
	lob=Lobby.new(self)
	if G.test.has("phase"):G.phase=int(G.test.phase)
	if G.test.has("hero"):G.hero=G.test.hero
	if G.test.has("uni"):tester=load("res://scripts/test_uni.gd").new();tester.start(self);return
	if G.test.has("mem"):tester=load("res://scripts/test_mem.gd").new();tester.start(self);return
	if G.test.has("ctl"):tester=load("res://scripts/test_ctl.gd").new();tester.start(self);return
	if G.test.has("bot"):tester=load("res://scripts/test.gd").new();tester.start(self);return
	if G.test.has("nethost") or G.test.has("netjoin"):tester=load("res://scripts/test_net.gd").new();tester.start(self);return
	if G.test.has("screen"):_shot();return
	title()
func _shot()->void: ## captura de una pantalla concreta para revision
	match G.test.screen:
		"title":title()
		"online":lob.menu()
		"room","sala2":
			G.prog.un=6;G.test.sig="ws://127.0.0.1:1/x";Net.host();Net.players.append({pid=5,hero="rubio"})
			if G.test.screen=="room":Net.players.append({pid=6,hero="tanque"});Net.mics={5:true}
			else:Net.role="cl"
			lob.room()
		"hero":heroes()
		"map":G.prog.un=6;fases()
		"set":ajustes()
		"cred":creditos()
		"lose":await play_stage();await get_tree().create_timer(1.).timeout;_lose()
		"final":final()
		"pausa":await play_stage();await get_tree().create_timer(1.).timeout;pausa()
		"win":await play_stage();await get_tree().create_timer(1.).timeout;_won()
		"play":
			if G.test.has("arena"):G.ck={phase=G.phase,arena=int(G.test.arena),score=0}
			play()
	var L:=String(G.test.get("shots","2")).split(",");var t:=0.;var i:=0
	while i<L.size():
		RenderingServer.render_loop_enabled=t>float(L[i])-.15 ## solo dibuja lo que se captura (requiere --fixed-fps)
		await get_tree().process_frame;t+=get_process_delta_time()
		if G.test.has("walk") and scr=="game":
			if stage.act or stage.cine:Input.action_release("mr")
			else:Input.action_press("mr")
		if G.test.has("sp") and scr=="game" and stage.act and not stage.cine and stage.player.can():stage.player.en=100.;stage.player.do("spec")
		if G.test.has("tm") and scr=="game" and stage.act and not stage.cine and stage.team_g<100. and t<float(G.test.tm):stage.team_g=100.
		if G.test.has("tm") and scr=="game" and stage.act and t>float(G.test.tm) and stage.team_g>=100.:stage.team_attack()
		if G.test.has("tap") and stage and is_instance_valid(stage) and stage.hud and stage.hud.li>=0 and int(t*60)%int(G.test.tap)==0:stage.hud.adv=true
		if t>float(L[i]):await RenderingServer.frame_post_draw;get_viewport().get_texture().get_image().save_png("%s_%02d.png"%[G.test.out,i]);i+=1
	get_tree().quit()
func _process(_dt:float)->void: if scr=="room":lob.tick()
func _notification(w:int)->void:
	if w==NOTIFICATION_WM_CLOSE_REQUEST:G.save();get_tree().quit()
	elif w==NOTIFICATION_WM_GO_BACK_REQUEST:_goback()
	elif w==NOTIFICATION_APPLICATION_PAUSED or w==NOTIFICATION_APPLICATION_FOCUS_OUT:
		if Voz.mic and w==NOTIFICATION_APPLICATION_PAUSED:Voz.off() ## nunca se escucha con el juego en segundo plano
		if G.test.is_empty():G.save();if scr=="game" and not Net.playing:pausa()
func _goback()->void:
	if scr=="game":pausa()
	elif scr=="pause":resume()
	elif back.is_valid():Snd.ui("mv");back.call()
	else:G.save();get_tree().quit()
func _unhandled_input(e:InputEvent)->void:
	if scr=="game":return
	if e.is_action_pressed("ui_cancel") or scr=="pause" and e.is_action_pressed("pause"):_goback()
func _sb(c:Color,b:Color,w:=5,sk:=.12)->StyleBoxFlat: var s:=StyleBoxFlat.new();s.bg_color=c;s.border_color=b;s.set_border_width_all(w);s.skew=Vector2(sk,0);s.content_margin_left=34;s.content_margin_right=34;s.content_margin_top=8;s.content_margin_bottom=8;s.shadow_color=Color(0,0,0,.45);s.shadow_size=2;s.shadow_offset=Vector2(8,8);return s
func _theme()->void:
	th=Theme.new();th.default_font=G.font("o");th.default_font_size=36;th.set_stylebox("normal","Button",_sb(Color(.78,.11,.17),INK));th.set_stylebox("hover","Button",_sb(Color(.92,.20,.22),INK));th.set_stylebox("pressed","Button",_sb(Color(1,.72,.15),INK));th.set_stylebox("disabled","Button",_sb(Color(.32,.30,.38),INK));var f:=_sb(Color(1,.72,.15,.0),GOLD,7);f.draw_center=false;f.shadow_size=0;th.set_stylebox("focus","Button",f)
	th.set_font("font","Button",G.font("b"));th.set_font_size("font_size","Button",50);th.set_color("font_color","Button",CREAM);th.set_color("font_hover_color","Button",Color.WHITE);th.set_color("font_focus_color","Button",Color.WHITE);th.set_color("font_disabled_color","Button",Color(.62,.6,.68));th.set_color("font_outline_color","Button",INK);th.set_constant("outline_size","Button",12)
	th.set_stylebox("normal","LineEdit",_sb(CREAM,INK,4,0.));th.set_color("font_color","LineEdit",INK);th.set_color("caret_color","LineEdit",INK);var sl:=_sb(Color(.2,.14,.26),INK,4,0.);sl.content_margin_top=12;sl.content_margin_bottom=12;sl.shadow_size=0;th.set_stylebox("slider","HSlider",sl);var ga:=sl.duplicate();ga.bg_color=Color(1,.55,.12);th.set_stylebox("grabber_area","HSlider",ga);th.set_stylebox("grabber_area_highlight","HSlider",ga);root.theme=th
func btn(p:Node,t:String,f:Callable,w:=520.,sz:=50)->Button:
	var b:=Button.new();b.text=t;b.custom_minimum_size=Vector2(w,84);b.add_theme_font_size_override("font_size",sz);b.pressed.connect(func():Snd.ui("ok");f.call());b.focus_entered.connect(func():Snd.ui("mv"));b.button_down.connect(func():b.pivot_offset=b.size*.5;create_tween().tween_property(b,"scale",Vector2(.95,.95),.05));b.button_up.connect(func():create_tween().tween_property(b,"scale",Vector2.ONE,.08));p.add_child(b);return b
func lab(p:Node,t:String,sz:=36,c:=CREAM,f:="o",al:=0,out:=-1)->Label:
	var l:=Label.new();l.text=t;l.add_theme_font_override("font",G.font(f));l.add_theme_font_size_override("font_size",sz);l.add_theme_color_override("font_color",c);l.add_theme_color_override("font_outline_color",INK);l.add_theme_constant_override("outline_size",out if out>=0 else int(sz*.28));l.horizontal_alignment=al as HorizontalAlignment;l.mouse_filter=Control.MOUSE_FILTER_IGNORE;p.add_child(l);return l
func at(c:Control,a:Vector4,o:Vector4)->Control: c.anchor_left=a.x;c.anchor_top=a.y;c.anchor_right=a.z;c.anchor_bottom=a.w;c.offset_left=o.x;c.offset_top=o.y;c.offset_right=o.z;c.offset_bottom=o.w;return c
func img(p:Node,t:String,cov:=false)->TextureRect: var i:=TextureRect.new();i.texture=load(t);i.expand_mode=TextureRect.EXPAND_IGNORE_SIZE;i.stretch_mode=TextureRect.STRETCH_KEEP_ASPECT_COVERED if cov else TextureRect.STRETCH_KEEP_ASPECT_CENTERED;i.mouse_filter=Control.MOUSE_FILTER_IGNORE;p.add_child(i);return i
func clear(s:String,b:=Callable())->void:
	scr=s;back=b
	for c in root.get_children():c.queue_free()
func bg(t:String,m:=Color.WHITE)->TextureRect: var i:=img(root,t,true);at(i,Vector4(0,0,1,1),Vector4.ZERO);i.modulate=m;return i
func fade(a:float,t:=.25)->void: var w:=create_tween();w.tween_property(cover,"modulate:a",a,t);await w.finished
func kill()->void:
	get_tree().paused=false;Engine.time_scale=1.
	if stage:stage.queue_free();stage=null
	if fin:fin.queue_free();fin=null
	await get_tree().process_frame
# ---------------------------------------------------------------- titulo
func title()->void:
	await kill();clear("title");Snd.music("titulo");Snd.ambience("");var b:=bg("res://ui/titulo.webp");b.pivot_offset=Vector2(960,540);var w:=create_tween().set_loops();w.tween_property(b,"scale",Vector2(1.025,1.025),7.).set_trans(Tween.TRANS_SINE);w.tween_property(b,"scale",Vector2.ONE,7.).set_trans(Tween.TRANS_SINE);w.bind_node(b)
	var lg:=img(root,"res://ui/logo.webp");at(lg,Vector4(0,0,0,0),Vector4(60,26,1010,470));lg.pivot_offset=Vector2(475,220);lg.scale=Vector2.ONE*2.2;lg.modulate.a=0.;var q:=create_tween();q.tween_property(lg,"scale",Vector2.ONE,.28).set_ease(Tween.EASE_IN);q.parallel().tween_property(lg,"modulate:a",1.,.2);q.tween_callback(func():Snd.ui("card"))
	var v:=VBoxContainer.new();v.add_theme_constant_override("separation",18);root.add_child(v);at(v,Vector4(0,1,0,1),Vector4(100,-590,640,-40));var f:Button;var saf:=int(G.prog.un)>1 or int(G.ck.get("arena",0))>0
	if saf:f=btn(v,"CONTINUAR",func():G.phase=mini(int(G.prog.un),10) if G.ck.is_empty() else int(G.ck.phase);heroes(true))
	var n:=btn(v,"NUEVA PARTIDA",func():G.ck={};G.phase=1;heroes(true));if not saf:f=n
	btn(v,"JUGAR ONLINE",lob.menu);btn(v,"ELEGIR FASE",fases)
	var h:=HBoxContainer.new();h.add_theme_constant_override("separation",18);v.add_child(h);btn(h,"AJUSTES",ajustes,251,38);btn(h,"CRÉDITOS",creditos,251,38)
	if G.prog.done:btn(v,"VER EL FINAL",final)
	f.grab_focus();var c:=lab(root,"v1.1 · Ninguna tetería ha sufrido daños permanentes",24,Color(1,1,1,.8));at(c,Vector4(1,1,1,1),Vector4(-760,-48,-30,-12));c.horizontal_alignment=HORIZONTAL_ALIGNMENT_RIGHT;await fade(0.)
# ---------------------------------------------------------------- amigos
func heroes(play_:=false)->void:
	clear("hero",title);bg("res://ui/fondo.webp");var sel:=[Data.HERO.find(G.hero)];var big:=img(root,"res://retratos/veterano_pose.webp");at(big,Vector4(.5,0,.5,1),Vector4(-430,90,330,60));var t:=lab(root,"¿QUIÉN PAGA… DIGO, QUIÉN PEGA?",76,GOLD,"b",1);at(t,Vector4(0,0,1,0),Vector4(0,18,0,110))
	var I:=VBoxContainer.new();I.add_theme_constant_override("separation",10);root.add_child(I);at(I,Vector4(1,0,1,1),Vector4(-720,130,-60,-190));var nm:=lab(I,"",84,CREAM,"b");var ti:=lab(I,"",40,GOLD,"l");var bi:=lab(I,"",32);bi.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART;var bars:=[]
	for s in["FUERZA","VELOCIDAD","AGUANTE","COMBOS"]:
		var h:=HBoxContainer.new();I.add_child(h);var l:=lab(h,s,34,CREAM,"b");l.custom_minimum_size.x=210;var B:=[]
		for i in 5:var r:=Panel.new();r.custom_minimum_size=Vector2(64,26);r.size_flags_vertical=Control.SIZE_SHRINK_CENTER;h.add_child(r);B.append(r)
		bars.append(B)
	var sn:=lab(I,"",46,Color(1,.6,.25),"b");var sd:=lab(I,"",30);sd.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	var A:=Demo.new();root.add_child(A);at(A,Vector4(0,1,0,1),Vector4(360,-420,360,-420))
	var H:=HBoxContainer.new();H.add_theme_constant_override("separation",16);root.add_child(H);at(H,Vector4(.5,1,.5,1),Vector4(-640,-186,340,-22));var cards:=[];var upd:=Callable()
	upd=func(first:=false):
		var id:String=Data.HERO[sel[0]];var d:Dictionary=Data.CH[id];G.hero=id;big.texture=load("res://retratos/%s_pose.webp"%id);nm.text=d.n.to_upper();ti.text=d.t;bi.text=d.bio;sn.text="ESPECIAL: "+d.sn.to_upper();sd.text=d.sd
		for i in 4:for j in 5:bars[i][j].add_theme_stylebox_override("panel",_sb(d.col if j<d.st[i] else Color(.25,.2,.32),INK,4,.2))
		for i in 5:cards[i].modulate=Color.WHITE if i==sel[0] else Color(.55,.5,.62);cards[i].scale=Vector2.ONE*(1.08 if i==sel[0] else 1.)
		big.position.x+=140;big.modulate.a=0.;var w:=create_tween().set_parallel();w.tween_property(big,"position:x",big.position.x-140,.16);w.tween_property(big,"modulate:a",1.,.12);A.show_id(id)
		if not first:Snd.ui("card");Snd.sfx("kiai%d"%(1+randi()%3),960.,-2.,0.,"Voces",float(d.voz))
	for i in 5:
		var id:String=Data.HERO[i];var b:=Button.new();b.custom_minimum_size=Vector2(180,164);var x:=_sb(Color(Data.CH[id].col).darkened(.3),INK,6,.08);for k in["normal","hover","pressed"]:b.add_theme_stylebox_override(k,x)
		b.pivot_offset=Vector2(90,82);H.add_child(b);var p:=img(b,"res://retratos/%s_habla.webp"%id);at(p,Vector4(0,0,1,1),Vector4(4,-26,-4,-4));cards.append(b);b.pressed.connect(func():sel[0]=i;upd.call());b.focus_entered.connect(func():_foc(sel,i,upd))
	upd.call(true);var g:=btn(root,"¡A POR EL TÉ!" if play_ else "ELEGIR",func():_pick(play_),420,58);at(g,Vector4(1,1,1,1),Vector4(-490,-140,-60,-36));var r:=btn(root,"VOLVER",func():back.call(),230,40);at(r,Vector4(0,1,0,1),Vector4(50,-120,280,-40));var e:=btn(root,"NOMBRE",_rename,190,34);at(e,Vector4(0,1,0,1),Vector4(50,-220,240,-140));cards[sel[0]].grab_focus();await fade(0.,.12)
func _foc(sel:Array,i:int,u:Callable)->void:
	if sel[0]!=i:sel[0]=i;u.call()
func _pick(play_:bool)->void:
	G.save()
	if play_:dificultad()
	else:back.call()
func _rename()->void: ## cada grupo de amigos tiene sus motes
	var p:=_panel("¿CÓMO LO LLAMÁIS?",900,420);var e:=LineEdit.new();e.max_length=16;e.text=Data.CH[G.hero].n;e.custom_minimum_size=Vector2(700,90);p[1].add_child(e);btn(p[1],"GUARDAR",func():_named(e.text.strip_edges()),420,44);e.grab_focus()
func _named(s:String)->void:
	if s!="":Data.CH[G.hero].n=s;G.prog.names[G.hero]=s;G.save()
	heroes(true)
func _panel(t:String,w:float,h:float)->Array:
	var o:=ColorRect.new();o.color=Color(0,0,0,.72);o.set_anchors_preset(Control.PRESET_FULL_RECT);root.add_child(o);var p:=Panel.new();p.add_theme_stylebox_override("panel",_sb(Color(.16,.10,.24),GOLD,6,0.));o.add_child(p);at(p,Vector4(.5,.5,.5,.5),Vector4(-w*.5,-h*.5,w*.5,h*.5));var v:=VBoxContainer.new();v.alignment=BoxContainer.ALIGNMENT_CENTER;v.add_theme_constant_override("separation",18);p.add_child(v);at(v,Vector4(0,0,1,1),Vector4(60,24,-60,-24));lab(v,t,64,GOLD,"b",1);return [o,v]
func dificultad()->void:
	var p:=_panel("¿CÓMO DE FUERTE EL TÉ?",980,640);var i:=0;var f:Button
	for q in[["FLOJITO (fácil)",0],["CON HIERBABUENA (normal)",1],["DE LOS QUE TE LEVANTAN (difícil)",2]]:
		var b:=btn(p[1],q[0],func():G.cfg.diff=q[1];G.save();play(),820,44);if q[1]==int(G.cfg.diff):f=b
		i+=1
	btn(p[1],"VOLVER",func():p[0].queue_free(),300,36);f.grab_focus()
# ---------------------------------------------------------------- fases
func fases()->void:
	clear("map",title);bg("res://ui/fondo.webp");var t:=lab(root,"RUTA DEL TÉ",84,GOLD,"b",1);at(t,Vector4(0,0,1,0),Vector4(0,14,0,110));var g:=GridContainer.new();g.columns=5;g.add_theme_constant_override("h_separation",26);g.add_theme_constant_override("v_separation",26);root.add_child(g);at(g,Vector4(.5,0,.5,0),Vector4(-890,150,890,900));var f:Button
	for i in range(1,11):
		var ok:=i<=int(G.prog.un);var b:=Button.new();b.custom_minimum_size=Vector2(335,350);b.disabled=not ok;for k in["normal","hover","pressed","disabled"]:b.add_theme_stylebox_override(k,_sb(Color(.16,.10,.24) if ok else Color(.12,.10,.16),INK,6,0.))
		var fo:=_sb(GOLD,GOLD,8,0.);fo.draw_center=false;b.add_theme_stylebox_override("focus",fo);g.add_child(b);var m:=img(b,"res://ui/mini%d.webp"%i,true);at(m,Vector4(0,0,1,0),Vector4(10,10,-10,206));m.clip_contents=true;m.modulate=Color.WHITE if ok else Color(.2,.2,.25);var n:=lab(b,str(i),74,GOLD if ok else Color(.5,.5,.55),"b");at(n,Vector4(0,0,0,0),Vector4(18,0,120,90));var l:=lab(b,Data.PH[i-1].n if ok else "???",31,CREAM,"b",1);at(l,Vector4(0,1,1,1),Vector4(8,-136,-8,-60));l.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART;l.vertical_alignment=VERTICAL_ALIGNMENT_CENTER
		var s:=lab(b,("RÉCORD %d"%int(G.prog.best[i])) if G.prog.best.has(i) else("" if ok else "BLOQUEADA"),26,Color(1,.8,.4),"o",1);at(s,Vector4(0,1,1,1),Vector4(8,-54,-8,-12));b.pressed.connect(func():Snd.ui("ok");G.ck={};G.phase=i;heroes(true));b.focus_entered.connect(func():Snd.ui("mv"));if i==1 or i==mini(int(G.prog.un),10):f=b
	var r:=btn(root,"VOLVER",func():back.call(),260,42);at(r,Vector4(0,1,0,1),Vector4(60,-116,320,-34));f.grab_focus();await fade(0.,.12)
# ---------------------------------------------------------------- partida
func play_stage()->Stage:
	await kill();clear("game");Sheet.free_unused(Data.HERO+["vecina","turista","camarero"]);stage=Stage.new(G.phase);stage.process_mode=Node.PROCESS_MODE_PAUSABLE;add_child(stage);move_child(stage,0);stage.hud.pause.connect(pausa);await get_tree().process_frame;return stage
func play()->void:
	await fade(1.,.2);clear("load");var l:=lab(root,["Consejo: agarra a uno y lánzalo contra los demás. Bolos sociales.","Consejo: bloquea justo cuando te pegan y contraatacas.","Consejo: los caídos se levantan antes si les das a AGARRAR al lado.","Consejo: la comida del suelo es comida.","Consejo: no te fíes de los «cinco minutitos» de Joaquín.","Consejo: dos toques en una dirección y corres. Si puedes.","Consejo: cuando Hassan se burla, es el momento de interrumpirle."].pick_random(),40,CREAM,"o",1);at(l,Vector4(0,.5,1,.5),Vector4(100,-60,-100,60));l.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART;cover.color=INK;l.z_index=5;ui.move_child(root,1);await get_tree().create_timer(.05).timeout
	for i in 2:await get_tree().process_frame
	var s:=await play_stage();ui.move_child(root,0);s.finished.connect(_ended);await fade(0.,.35)
func pausa()->void:
	if scr!="game" or stage==null or stage.over:return
	if Net.playing:_pausa_net();return
	scr="pause";stage.hud.release_all();get_tree().paused=true;Snd.ui("mv");var p:=_panel("PAUSA (hasta los héroes mean)",900,760);p[0].name="P";var f:=btn(p[1],"SEGUIR",resume,620);btn(p[1],"AJUSTES",func():ajustes(true),620);btn(p[1],"REPETIR FASE",func():G.ck={};play(),620);btn(p[1],"SALIR AL MENÚ",func():G.save();title(),620);lab(p[1],"Mover: palanca  ·  dos toques: correr  ·  AGARRAR: coger, levantar amigos, lanzar",24,CREAM,"o",1);f.grab_focus()
func resume()->void:
	get_tree().paused=false;if stage:stage.menu=false
	clear("game")
func _pausa_net()->void: ## en linea la partida no se para
	scr="pause";stage.hud.release_all();stage.menu=true;Snd.ui("mv");var p:=_panel("LA PARTIDA SIGUE SIN TI",900,640);var f:=btn(p[1],"SEGUIR",resume,620);btn(p[1],"AJUSTES",func():ajustes(true),620)
	if Net.role=="host":btn(p[1],"TODOS A LA SALA",lob.to_room,620)
	btn(p[1],"SALIR DE LA PARTIDA",lob.quit,620);f.grab_focus()
func result(w:bool)->void: (_won if w else _lose).call()
func _ended(w:bool)->void: ## fin de fase: en linea se avisa a los demas
	var s:=stage
	if Net.playing:Net.finish([w,s.score,s.best,s.kills,s.time,s.retries,s.dmg_in])
	result(w)
func _won()->void:
	var s:=stage;var i:=G.phase;var sc:=s.score+maxi(0,3000-int(s.time)*4)+s.lives*500;var rec:bool=sc>int(G.prog.best.get(i,0));if rec:G.prog.best[i]=sc
	G.prog.un=maxi(int(G.prog.un),mini(i+1,10));G.ck={};if i==10:G.prog.done=true
	if not Net.playing:G.phase=mini(i+1,10)
	G.save();clear("win");var p:=_panel("%s: SUPERADA"%Data.PH[i-1].n.to_upper(),1180,820);var rk:=clampi(4-s.retries-int(s.dmg_in/260.)+int(s.best>=30),0,4)
	for q in[["PUNTOS",str(sc)+("  ¡RÉCORD!" if rec else "")],["COMBO MÁXIMO","%d golpes"%s.best],["RIVALES TUMBADOS",str(s.kills)],["TIEMPO","%d:%02d"%[int(s.time)/60,int(s.time)%60]],["CAÍDAS",str(s.retries)]]:var h:=HBoxContainer.new();p[1].add_child(h);var a:=lab(h,q[0],42,CREAM,"b");a.size_flags_horizontal=Control.SIZE_EXPAND_FILL;lab(h,q[1],42,GOLD,"b")
	lab(p[1],"LA NOTA DE NACHO: "+["INSUFICIENTE, PERO SIMPÁTICO","APROBADO RASPADO","BIEN, SIN MÁS","NOTABLE","SOBRESALIENTE (NO OS ACOSTUMBRÉIS)"][rk],40,Color(1,.6,.3),"b",1)
	if Net.playing:lob.score(p[1]);return
	var f:=btn(p[1],"SIGUIENTE FASE" if i<10 else "¡A TOMAR EL TÉ!",(play if i<10 else final),700);if i<10:btn(p[1],"MENÚ",title,360,38)
	f.grab_focus()
func s_np()->int: return stage.np if stage else 1
func _lose()->void:
	clear("lose");var o:=bg("res://ui/fondo.webp",Color(.45,.4,.55));o.name="b";var x:=img(root,"res://retratos/hassan_rie.webp");at(x,Vector4(1,1,1,1),Vector4(-860,-860,-60,0));var t:=lab(root,"OS HAN DADO LA MERIENDA" if s_np()>1 else "TE HAN DADO LA MERIENDA",110,Color(1,.35,.3),"b");at(t,Vector4(0,0,1,0),Vector4(90,70,0,200));var q:=lab(root,(["Hassan: «¡Cuando termine con vosotros, el té lo vais a tomar con pajita!»","Hassan: «¡Volved cuando tengáis reserva!»","Hassan: «¡Que alguien barra a estos señores!»"] if s_np()>1 else["Hassan: «¿Tú solo? ¡Y encima sin reserva!»","Hassan: «¡Vuelve cuando tengas reserva!»","Hassan: «¡Que alguien barra a este señor!»"]).pick_random(),44,CREAM,"l");at(q,Vector4(0,0,0,0),Vector4(90,220,1100,420));q.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	var v:=VBoxContainer.new();v.add_theme_constant_override("separation",20);root.add_child(v);at(v,Vector4(0,1,0,1),Vector4(110,-460,760,-60));if Net.playing:lob.score(v);return
	var f:=btn(v,"LEVANTARSE Y SEGUIR",play,650);btn(v,"CAMBIAR DE AMIGO",func():heroes(true),650);btn(v,"MENÚ",title,650);f.grab_focus()
# ---------------------------------------------------------------- ajustes y creditos
func ajustes(inp:=false)->void:
	if not inp:clear("set",title);bg("res://ui/fondo.webp")
	var p:=_panel("AJUSTES",1240,1040);if not inp:p[0].color=Color(0,0,0,.2)
	var row:=_row.bind(p[1])
	for q in[["Música","music",1.],["Efectos","sfx",1.],["Voces","voice",1.],["Temblor de pantalla","shake",1.5],["Tamaño de botones","btn",1.3]]:
		var h:HBoxContainer=row.call(q[0]);var s:=HSlider.new();s.min_value=0. if q[1]!="btn" else .75;s.max_value=q[2];s.step=.05;s.value=float(G.cfg[q[1]]);s.custom_minimum_size=Vector2(560,56);s.size_flags_vertical=Control.SIZE_SHRINK_CENTER;h.add_child(s);s.value_changed.connect(func(v):G.cfg[q[1]]=v;G.apply())
	for q in[["Vibración","vib",[["NO",false],["SÍ",true]]],["Números de daño","nums",[["NO",false],["SÍ",true]]],["Fluidez","fps",[["30 FPS",30],["60 FPS",60]]],["Dificultad","diff",[["FÁCIL",0],["NORMAL",1],["DIFÍCIL",2]]]]:
		var h:HBoxContainer=row.call(q[0]);var L:Array=q[2];var b:=btn(h,"",func():pass,360,34);b.pressed.connect(_cyc.bind(b,q[1],L))
		for x in L:if x[1]==G.cfg[q[1]]:b.text=x[0]
	for c in p[1].get_children():if c is HBoxContainer:for q in c.get_children():if q is Button:q.custom_minimum_size.y=66
	p[1].add_theme_constant_override("separation",12);var f:=btn(p[1],"LISTO",_setdone.bind(p[0],inp),360,44);f.size_flags_horizontal=Control.SIZE_SHRINK_CENTER;f.grab_focus()
func _row(n:String,p:Node)->HBoxContainer: var h:=HBoxContainer.new();p.add_child(h);var l:=lab(h,n,38,CREAM,"b");l.custom_minimum_size.x=520;return h
func _cyc(b:Button,k:String,L:Array)->void:
	var i:=0
	for j in L.size():
		if L[j][1]==G.cfg[k]:i=j
	i=(i+1)%L.size();G.cfg[k]=L[i][1];b.text=L[i][0];G.apply()
func _setdone(p:Node,inp:bool)->void:
	G.save();p.queue_free()
	if not inp:title()
const CRED:=["MELILLA: OPERACIÓN TÉ MORUNO","","LOS CINCO QUE QUERÍAN MERENDAR","Fran · Joserra · Nacho · José Polisia · Joaquín","","EL QUE NO QUERÍA","Hassan (y su chaqueta alquilada)","","LOS LUGARTENIENTES","Pepe «el Churrero» · Don Rodrigo, guía oficial","El patrón Cipriano · Don Anselmo, el casero","El Primo de Hassan","","LA CUADRILLA","Rachid · Yusra · Samir · Karim · Mimoun","Dris · Farida · Mustafá · Jordi · Hamed","Encarna · Paco · Toni · Nayim · Lola","","ESCENARIOS","Melilla, que se deja querer","","MÚSICA, DIBUJO Y PROGRAMACIÓN","Hecho a medida para cinco amigos","","HERRAMIENTAS LIBRES","Godot Engine (MIT) · MakeHuman (CC0)","Capturas de movimiento CMU Graphics Lab","Sonidos FluidR3 GM (MIT) · Tipografías Bangers, Oswald y Lobster (OFL)","","Todos los personajes son ficticios.","Cualquier parecido con tu casero es pura estadística.","","Ningún churro fue devuelto a la freidora.","","GRACIAS POR JUGAR","Y reserva mesa, hombre. Reserva mesa."]
func creditos()->void:
	clear("cred",title);bg("res://ui/fondo.webp",Color(.5,.45,.6));Snd.music("creditos");roll(root,title)
func roll(p:Node,done:Callable)->void:
	var v:=VBoxContainer.new();p.add_child(v);at(v,Vector4(0,0,1,0),Vector4(0,1080,0,1080));var hd:=true
	for s in CRED:lab(v,s,(92 if s==CRED[0] else 54) if hd and s!="" else 40,GOLD if hd else CREAM,"b" if hd else "o",1);hd=s=="" or(hd and s=="")
	var b:=btn(p,"VOLVER",done,260,40);at(b,Vector4(1,1,1,1),Vector4(-320,-120,-50,-36));b.grab_focus();await get_tree().process_frame
	if not is_instance_valid(v):return
	var w:=v.create_tween();w.tween_property(v,"position:y",-v.size.y-60.,38.);w.tween_callback(done)
func _fin_ok()->void:
	clear("cred",title);bg("res://ui/fondo.webp",Color(.4,.35,.5));Snd.music("creditos")
	if fin:fin.queue_free();fin=null
	var bk:Callable=title if Net.role=="" else lob.to_room if Net.role=="host" else _cl_back
	back=bk;roll(root,bk)
func _cl_back()->void: ## el invitado vuelve a la sala tras los creditos
	Net.seats=[];await kill();lob.room()
func final()->void:
	await fade(1.,.3);await kill();clear("final",title);fin=Final.new();fin.P=Net.heroes() if Net.role!="" else [G.hero]
	if G.test.has("np"):fin.P=Data.HERO.slice(0,int(G.test.np))
	add_child(fin);fin.done.connect(_fin_ok);await fade(0.,.4)
