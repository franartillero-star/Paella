class_name Lobby extends RefCounted
## Pantallas del juego en linea: crear sala, entrar con codigo, elegir amigo y fin de fase.
var m;var code_e:LineEdit;var mb:Button;var vl:Label;var ml:={}
func _init(main)->void:
	m=main;Net.changed.connect(_chg);Net.started.connect(func():m.play());Net.closed.connect(_closed);Net.over_.connect(_over);Voz.changed.connect(_chg)
func menu(err:="")->void:
	await m.kill();m.clear("online",m.title);m.bg("res://ui/fondo.webp");Snd.music("titulo");var t:Label=m.lab(m.root,"JUGAR ONLINE",92,m.GOLD,"b",1);m.at(t,Vector4(0,0,1,0),Vector4(0,16,0,120))
	var v:=VBoxContainer.new();v.add_theme_constant_override("separation",20);m.root.add_child(v);m.at(v,Vector4(.5,0,.5,0),Vector4(-520,140,520,900))
	var f:Button=m.btn(v,"CREAR SALA",create,1040,60);m.lab(v,"o entra en la de un amigo con su código:",36,m.CREAM,"o",1)
	code_e=LineEdit.new();code_e.max_length=8;code_e.placeholder_text="CÓDIGO";code_e.alignment=HORIZONTAL_ALIGNMENT_CENTER;code_e.custom_minimum_size=Vector2(1040,110);code_e.add_theme_font_override("font",G.font("b"));code_e.add_theme_font_size_override("font_size",76);code_e.add_theme_color_override("font_placeholder_color",Color(0,0,0,.35));v.add_child(code_e);code_e.text_submitted.connect(func(_t):enter())
	m.btn(v,"ENTRAR",enter,1040,60);var e:Label=m.lab(v,err if err!="" else "De 2 a 5 jugadores, cada uno en su móvil. Solo salen los amigos que juegan.",34,Color(1,.6,.4) if err!="" else m.CREAM,"o",1);e.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART;e.custom_minimum_size.x=1040
	var r:Button=m.btn(m.root,"VOLVER",m.title,260,42);m.at(r,Vector4(0,1,0,1),Vector4(60,-116,320,-34));f.grab_focus();await m.fade(0.,.12)
func create()->void:
	if Net.host():room()
	else:menu("No he podido abrir la conexión. Comprueba que tienes wifi o datos.")
func enter()->void:
	var c:=Net.clean(code_e.text)
	if c.length()!=6:menu("El código tiene 6 letras y números.");return
	if Net.join(c):room()
	else:menu("No he podido abrir la conexión. Comprueba que tienes wifi o datos.")
func quit()->void: Net.leave("",true);menu()
func room()->void: ## la sala, para quien la crea y para los invitados
	var h:=Net.role=="host";m.clear("room",_ask_quit);m.bg("res://ui/fondo.webp");var t:Label=m.lab(m.root,"SALA  "+Net.code,100,m.GOLD,"b");m.at(t,Vector4(0,0,0,0),Vector4(60,14,900,130))
	var H:=HBoxContainer.new();H.add_theme_constant_override("separation",24);H.alignment=BoxContainer.ALIGNMENT_END;m.root.add_child(H);m.at(H,Vector4(1,0,1,0),Vector4(-1150,28,-50,112));mb=m.btn(H,"",Voz.toggle,330,38);_mic()
	if h:m.btn(H,"COPIAR",copy,240,38);m.btn(H,"ENVIAR POR WHATSAPP",wa,470,38)
	var L:=HBoxContainer.new();L.alignment=BoxContainer.ALIGNMENT_CENTER;L.add_theme_constant_override("separation",22);m.root.add_child(L);m.at(L,Vector4(0,0,1,0),Vector4(40,170,-40,650));var ok:=not Net.mine().is_empty();var first:Button
	ml={}
	for id in Data.HERO:
		var o:=Net.players.filter(func(p):return p.hero==id);var me:bool=o.size()>0 and o[0].pid==Net.pid;var b:=Button.new();b.custom_minimum_size=Vector2(320,440);var c:Color=Data.CH[id].col
		for k in["normal","hover","pressed","disabled"]:b.add_theme_stylebox_override(k,m._sb(c.darkened(.25) if o.size()>0 else Color(.2,.16,.27),m.GOLD if me else m.INK,10 if me else 6,.04))
		L.add_child(b);b.disabled=not ok or o.size()>0 and not me;var p:TextureRect=m.img(b,"res://retratos/%s_habla.webp"%id);m.at(p,Vector4(0,0,1,1),Vector4(4,4,-4,-120));p.modulate=Color.WHITE if o.size()>0 else Color(.55,.5,.62)
		var n:Label=m.lab(b,String(Data.CH[id].n).to_upper(),44,m.CREAM,"b",1);m.at(n,Vector4(0,1,1,1),Vector4(0,-122,0,-62));var s:="LIBRE"
		if me:s="TÚ"
		elif o.size()>0:s="CREADOR" if h==false and o[0].pid==Net.players[0].pid else "LISTO"
		if o.size()>0 and Net.mics.get(o[0].pid,false):s+=" · MICRO"
		var q:Label=m.lab(b,s,34,m.GOLD if o.size()>0 else Color(.7,.68,.75),"b",1);m.at(q,Vector4(0,1,1,1),Vector4(0,-64,0,-14));if o.size()>0:ml[o[0].pid]=q
		b.pressed.connect(func():Snd.ui("card");Net.pick(id));if me:first=b
	var st:Label=m.lab(m.root,_status(),38,m.CREAM,"o",1);m.at(st,Vector4(0,0,1,0),Vector4(80,664,-80,780));st.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART;st.vertical_alignment=VERTICAL_ALIGNMENT_CENTER
	var B:=HBoxContainer.new();B.alignment=BoxContainer.ALIGNMENT_CENTER;B.add_theme_constant_override("separation",18);m.root.add_child(B);m.at(B,Vector4(0,1,1,1),Vector4(330,-250,-330,-160))
	if h:
		m.btn(B,"<",func():_ph(-1),100,50);var l:Label=m.lab(B,"FASE %d · %s"%[Net.ph,Data.PH[Net.ph-1].n],40,m.CREAM,"b",1);l.custom_minimum_size.x=640;l.vertical_alignment=VERTICAL_ALIGNMENT_CENTER;m.btn(B,">",func():_ph(1),100,50);m.btn(B,["FÁCIL","NORMAL","DIFÍCIL"][Net.dif],func():Net.set_game(Net.ph,(Net.dif+1)%3),330,40)
		var g:Button=m.btn(m.root,"¡EMPEZAR!",go,520,64);m.at(g,Vector4(.5,1,.5,1),Vector4(-260,-136,260,-34));g.disabled=Net.players.size()<2;if not g.disabled:first=g
	elif ok:m.lab(B,"FASE %d · %s · %s"%[Net.ph,Data.PH[Net.ph-1].n,["FÁCIL","NORMAL","DIFÍCIL"][Net.dif]],44,m.CREAM,"b",1)
	var r:Button=m.btn(m.root,"SALIR",_ask_quit,260,42);m.at(r,Vector4(0,1,0,1),Vector4(60,-116,320,-34));(first if first and not first.disabled else r).grab_focus();await m.fade(0.,.12)
func tick()->void: ## se ilumina quien habla, para comprobar el micro antes de jugar
	for p in ml:if is_instance_valid(ml[p]):ml[p].modulate=Color(.5,3.,.8) if Voz.talking(p) else Color.WHITE
func _status()->String:
	if Voz.deny:return "El móvil no ha dado permiso para el micrófono. Puedes activarlo en Ajustes del teléfono > Aplicaciones."
	if Net.role=="host":return "Pasa el código a tus amigos. Tienen que tener esta misma versión del juego." if Net.players.size()<2 else "Sois %d. Podéis empezar cuando queráis, o esperar a más gente."%Net.players.size()
	return Net.status if Net.mine().is_empty() or Net.status!="Conectado" else "Conectado. Elige amigo y espera a que empiece quien creó la sala."
func _ph(d:int)->void: Net.set_game(clampi(Net.ph+d,1,mini(int(G.prog.un),10)),Net.dif)
func go()->void:
	if Net.role=="host" and Net.players.size()>1:Net.start({})
func copy()->void: DisplayServer.clipboard_set(Net.code)
func wa()->void: OS.shell_open("https://wa.me/?text="+("¡Partida de Té Moruno! Abre el juego, entra en JUGAR ONLINE y pon este código: "+Net.code).uri_encode())
func _mic()->void:
	if mb and is_instance_valid(mb):mb.text="MICRO: SÍ" if Voz.mic else "MICRO: NO"
func _chg()->void:
	_mic()
	if m.scr=="room":room()
func _ask_quit()->void: quit()
func _closed(why:String)->void: menu(why)
func score(p:Node)->void: ## botones al acabar una fase en linea
	if Net.role!="host":m.lab(p,"Esperando a quien creó la sala…",40,m.CREAM,"o",1);m.btn(p,"SALIR",quit,360,38);return
	var w:bool=m.scr=="win";var i:int=Net.ph
	var f:Button=m.btn(p,("SIGUIENTE FASE" if i<10 else "¡A TOMAR EL TÉ!") if w else "LEVANTARSE Y SEGUIR",_next.bind(w),700);m.btn(p,"VOLVER A LA SALA",to_room,520,38);f.grab_focus()
func _next(w:bool)->void:
	if w and Net.ph>=10:Net.playing=false;Net.rev(["fin"]);m.final();return
	if w:Net.ph+=1
	if Net.players.size()<1:return
	Net.start({} if w else G.ck)
func to_room()->void: Net.to_room();Snd.music("titulo");await m.kill();room()
func _over(e:Array)->void: ## avisos de la sala al invitado
	match e[0]:
		"end":
			if m.stage:var s=m.stage;s.score=e[2];s.best=e[3];s.kills=e[4];s.time=e[5];s.retries=e[6];s.dmg_in=e[7];s.over=true;m.result(e[1])
		"fin":Net.playing=false;m.final()
		"sala":Snd.music("titulo");await m.kill();room()
