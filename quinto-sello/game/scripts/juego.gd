extends Node
## Director: arranca, guarda, cambia de pantalla y junta el mundo con los menus y la red
var m:Mundo;var est:Dictionary;var jugando:=false;var hud:Hud;var dlg:Dlg;var menu:Menu;var mini:Mini;var estu:Estudio;var mas:Mas;var mando:Mando;var charla:Charla=null;var cor:ColorRect;var des_r:ColorRect;var ui:Control;var ran:=[null,null,null];var par=null;var slot:="";var des:={};var ocu_:={};var ocu:=false;var av_:="";var avt:=0;var robot:Node=null;var bn:=0
func _ready()->void:
	get_tree().auto_accept_quit=false;randomize();var c0:=CanvasLayer.new();c0.layer=0;add_child(c0);m=Mundo.new();m.j=self;c0.add_child(m)
	var c1:=CanvasLayer.new();c1.layer=1;add_child(c1);cor=_rect("cortina");c1.add_child(cor);cor.visible=false;var c2:=CanvasLayer.new();c2.layer=2;add_child(c2);ui=Control.new();ui.mouse_filter=Control.MOUSE_FILTER_IGNORE;c2.add_child(ui)
	hud=Hud.new();hud.j=self;hud.M=m;m.hud=hud;mando=Mando.new();mando.j=self;dlg=Dlg.new();dlg.j=self;menu=Menu.new();menu.j=self;mini=Mini.new();mini.j=self;estu=Estudio.new();estu.j=self;add_child(estu);mas=Mas.new();mas.j=self;add_child(mas)
	for x in[hud,mando,mini,dlg,menu]:ui.add_child(x)
	des_r=ColorRect.new();des_r.color=Color(1,1,1,0);des_r.set_anchors_preset(Control.PRESET_FULL_RECT);des_r.mouse_filter=Control.MOUSE_FILTER_IGNORE;c2.add_child(des_r)
	charla=Charla.new(m);add_child(charla);get_viewport().size_changed.connect(_mide);_mide();lee_ranuras()
	Net.go.connect(_go);Net.closed.connect(_fin_red);Net.aviso.connect(_av_red);Net.changed.connect(func():if menu.pag=="sala" and Net.role=="":menu.abre("linea"));Voz.changed.connect(func():if Voz.deny:avisa("Sin permiso para el micro. Se puede dar en los ajustes del móvil."))
	menu.abre("titulo");Snd.music("titulo")
	if G.arg.has("robot") or G.arg.has("foto") or G.arg.has("red"):robot=load("res://scripts/robot.gd").new();robot.j=self;add_child(robot)
func _rect(s:String)->ColorRect:var r:=ColorRect.new();r.set_anchors_preset(Control.PRESET_FULL_RECT);r.mouse_filter=Control.MOUSE_FILTER_IGNORE;var q:=ShaderMaterial.new();q.shader=load("res://shaders/%s.gdshader"%s);r.material=q;return r
func _mide()->void: ## respeta el agujero de la camara
	var V:=get_viewport().get_visible_rect().size;var a:=0.;var b:=0.
	if OS.has_feature("mobile"):
		var W:=Vector2(DisplayServer.window_get_size());var S:=DisplayServer.get_display_safe_area()
		if W.x>0:a=clampf(S.position.x/W.x*V.x,0,24);b=clampf((W.x-S.end.x)/W.x*V.x,0,24)
	ui.position=Vector2(a,0);ui.size=Vector2(V.x-a-b,V.y)
func lee_ranuras()->void:
	for i in 3:ran[i]=_sana(G.lee("partida%d"%(i+1)))
	par=_sana(G.lee("pareja"))
func _sana(d): ## completa partidas de otra version y descarta las rotas
	if not d is Dictionary or not d.has("cap") or not d.has("eq"):return null
	if int(d.get("mv",0))<2: ## partidas del plano antiguo: la ciudad ha crecido y las coordenadas ya no valen
		if str(d.get("mapa","r")) in["r","a"]:d.mapa="r";d.dim="r";d.x=0.;d.y=0.
		d.vuelta=["r",0,0];d.mv=2
	var b:Dictionary=Guion.nueva("fran")
	if not d.has("mej"): ## partidas de la 5: se deben las mejoras de los jefes ya vencidos
		d.mej={};d.pmej=mini(13,d.ab.keys().filter(func(k):return str(k).begins_with("J:")).size()+d.fl.keys().filter(func(k):return str(k) in["g_ladron","g_perro","g_toro","g_farero","g_prisa"]).size())
	for k in b:if not d.has(k) or typeof(d[k])!=typeof(b[k]) and not(d[k] is float and b[k] is int):d[k]=b[k]
	for h in d.grupo:if not h in Dat.HE:return null
	for q in[["escopeta",1],["garbancera",19]]:if int(d.pas)>=q[1] and not d.inv.has(q[0]):d.inv[q[0]]=1;if d.obj=="":d.obj=q[0]
	return d if d.hero in Dat.HE and d.act in Dat.HE and d.act2 in Dat.HE else null
## ---------------------------------------------------------------- empezar
func nueva(h:String,s:int)->void:_lanza(Guion.nueva(h),"partida%d"%s)
func continua(s:int)->void:_lanza(ran[s-1].duplicate(true),"partida%d"%s)
func _lanza(e:Dictionary,s:String)->void:
	est=e;slot=s;des={};ocu_={};hud.con=[];hud.av=[];charla.calla()
	if est.mapa=="des":est.mapa="r"
	var id:String=est.mapa;var q:=Vector2(float(est.x),float(est.y));var M_:=Mapa.de(id)
	if id=="r" and est.cap==0:pass
	if not M_.ciudad and id!="casas":q=Vector2(int(M_.js.ini[0])*16,int(M_.js.ini[1])*16+8)
	if q==Vector2.ZERO:q=Guion.cel("r","fuente_");id="r"
	menu.cierra();m.empieza();jugando=true;m.trans=false;await cortina(1,true,Vector2.ZERO,.01);m.carga=true;m.monta(id,q);hud.obj();await cortina(1,false,m.vis.a_pan(m.yo.p+Vector2(0,-16)))
	if int(est.pas)==0 and not est.fl.has("c0"):capitulo(1)
func otra_vuelta(s:int)->void: ## se empieza de nuevo con lo ganado, y Melilla se acuerda
	var v:Dictionary=ran[s-1];var e:Dictionary=Guion.nueva(v.hero);e.vuel=int(v.get("vuel",1))+1
	for k in["mej","pmej","dus","rop","mot","eq","duros","petmax","vis"]:e[k]=v[k].duplicate(true) if v[k] is Dictionary else v[k]
	for k in v.inv:if not(str(k).begins_with("sello") or k in["foto","carta","hierba","pan","pieza"]):e.inv[k]=v.inv[k]
	e.vmax=mini(int(v.vmax),14);e.nmax=v.nmax;e.obj=v.obj;e.pet=v.pet;e.mun=v.mun;e.eq.esp=mini(int(e.eq.esp),3);_lanza(e,"partida%d"%s);guarda(true)
func desafio(h:String)->void:
	var e:Dictionary=Guion.nueva(h);_kit(e);_lanza_des(e)
func _kit(e:Dictionary)->void:
	e.cap=4;e.pas=Guion.H.size()-1;e.mapa="des";e.vmax=16;e.nmax=12;e.pet=10;e.fl={paz=1};for k in["escopeta","garbancera","espada1","espada2","escudo1","escudo2","ropa1","petardos","chancla","tirachinas","farol","levante","anillo3"]:e.inv[k]=1
	e.inv.bocata=2;e.inv.termo=1;e.eq={esp=2,esc=2,ropa=1,anillo=3};e.obj="escopeta"
func _lanza_des(e:Dictionary)->void:
	est=e;slot="";des={ola=0,t=0.,esp=120,fin=false};menu.cierra();m.empieza();jugando=true;hud.con=[];await cortina(1,true,Vector2.ZERO,.01);m.monta("des",Vector2(160,140));await cortina(1,false,m.vis.a_pan(m.yo.p+Vector2(0,-16)));hud.zona(Dat.MA.des,true);musica()
func al_titulo()->void:
	guarda(true);jugando=false;charla.calla();dlg.act=false;dlg.L=[];dlg.q={};dlg.cola=[];Snd.calla()
	if Net.role!="":Net.leave("",true)
	m.map=null;Snd.para();lee_ranuras();menu.abre("titulo");Snd.music("titulo")
func guarda(_f:=false)->void:
	if not jugando or slot=="" or m.map==null or est.mapa=="des":return
	var su_:bool=m.yo.est in[Heroe.FUE,Heroe.SUB,Heroe.SAL] or m.yo.tej>0.;est.x=m.yo.seg.x if su_ else m.yo.p.x;est.y=m.yo.seg.y if su_ else m.yo.p.y;est.mapa=m.map.id;var d:=est.duplicate()
	if m.map.ciudad and m.map.id=="r" and m.arena.size()>0:d.x=m.arena[0].x;d.y=m.arena[0].y
	G.guarda(slot,d)
func _notification(w:int)->void:
	if w==NOTIFICATION_WM_CLOSE_REQUEST:guarda(true);get_tree().quit()
	if w==NOTIFICATION_APPLICATION_PAUSED and jugando:
		guarda(true);if Net.role=="" and menu and not menu.abierto() and not dlg.act:menu.abre("mochila")
	if w==NOTIFICATION_WM_GO_BACK_REQUEST and menu:
		if menu.abierto():menu.atras()
		elif jugando and not dlg.act:menu.abre("mochila")
## ---------------------------------------------------------------- estados
func ocupados()->int:
	var k:=0
	for p in ocu_:if ocu_[p] and not Net.quien(p).is_empty():k+=1
	return k ## cuantos de los demas estan en un menu o leyendo
func ocupado()->bool:return dlg.act or menu.abierto() or mini.act or Net.recon
func pausado()->bool:return menu.abierto() and Net.role==""
func cambia_ocu()->void:
	if ocupado()!=ocu:ocu=ocupado();Net.game(["ocu",ocu])
func reloj(t:float)->String:var s:=int(t);return "%d:%02d:%02d"%[s/3600,s/60%60,s%60] if s>=3600 else "%d:%02d"%[s/60,s%60]
var gik:=0
func avisa(t:String)->void:av_=t;avt=180
func _input(e:InputEvent)->void:
	if not(e is InputEventScreenTouch or e is InputEventScreenDrag):return
	var q:=e.duplicate() as InputEvent;q.position-=ui.position
	if mando.ed:
		if not mando.toque(q):menu.toca(q)
	elif menu.abierto():menu.toca(q)
	elif dlg.act:
		if e is InputEventScreenTouch and e.pressed:dlg.toca(q.position)
	elif mini.act:mini.toca(q)
	elif jugando and m and not m.foto.is_empty():
		if e is InputEventScreenTouch and e.pressed:m.quita_foto()
	elif jugando:mando.toque(q)
func _physics_process(_d:float)->void:
	if avt>0:
		avt-=1;if avt==179:hud.queue_redraw()
	_aviso_ui()
	var b:=G.bits();var p:=b&~bn;bn=b
	if jugando and m.map and not ocupado() and not m.trans:
		if p&G.MEN:menu.abre("mochila")
		elif p&G.MAP:menu.abre("mapa")
		if not m.foto.is_empty() and p:m.quita_foto()
		elif p&G.GIR:m.vis.gira(PI/4.);gik=0;Snd.sfx("tac",-10.)
		elif b&G.GIR:
			gik+=1;if gik==28:m.vis.recto();G.vib(12);Snd.sfx("menu",-8.) ## dejandolo pulsado, la camara vuelve a su sitio
		elif p&G.GII:m.vis.gira(-PI/4.);Snd.sfx("tac",-10.)
		if m.ots.size()>0 and m.manda() and m.jugs().all(func(h):return h.caido() and h.k>90 or h.lejos and h!=m.yo):derrota()
	cambia_ocu();hud.visible=not m.cine.on and not mini.act;mando.visible=not m.cine.on and not mini.act
var avl:Label=null
func _aviso_ui()->void:
	if avl==null:T.ini();avl=Label.new();avl.add_theme_font_override("font",T.O);avl.add_theme_font_size_override("font_size",10);avl.horizontal_alignment=HORIZONTAL_ALIGNMENT_CENTER;avl.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART;avl.z_index=5;ui.add_child(avl);var s:=StyleBoxFlat.new();s.bg_color=Color("241a48");s.border_color=T.ORO;s.set_border_width_all(1);s.set_content_margin_all(4);avl.add_theme_stylebox_override("normal",s)
	avl.visible=avt>0
	if avt>0:avl.text=av_;avl.size=Vector2(minf(ui.size.x-40,maxf(60.,T.w(av_)+14)),0);avl.position=Vector2(roundf(ui.size.x*.5-avl.size.x*.5),24)
## ---------------------------------------------------------------- escenas y premios
func escena(id:String,cb:Callable)->void:Net.game(["esc",id]);charla.calla();dlg.pon(id,cb)
func quiz(Q:Array,cb:Callable)->void:Net.game(["avi","Están examinando a uno de vosotros."]);dlg.quiz(Q,cb)
func lee_cartel(t:String)->void:menu.abre("cartel",t)
func consigue(ic:String,nm:String,tx:String,h:Heroe,callado:=false)->void:
	if tx!="" or not callado:hud.consigue(ic,nm,tx)
	if h==m.yo and not callado and h.est!=Heroe.CAI:h.ens=ic;h._a(Heroe.ENS);charla.pon("escopeta" if ic=="escopeta" else "cofre",ic=="escopeta")
	Snd.sfx("tesoro" if tx!="" else "coge")
func capitulo(c:int)->void:hud.cap=Guion.CAP[c];hud.cap_n=c;hud.capt=0;Snd.sfx("capitulo")
func destello(k:float)->void:
	if not G.cfg.flash:return
	des_r.color.a=k;create_tween().tween_property(des_r,"color:a",0.,.5)
func cortina(modo:int,entra:bool,cen:Vector2,t:=.42)->void:
	cor.visible=true;var q:ShaderMaterial=cor.material;q.set_shader_parameter("modo",modo);q.set_shader_parameter("cen",cen);q.set_shader_parameter("tam",get_viewport().get_visible_rect().size);var w:=create_tween();w.tween_method(func(k:float):q.set_shader_parameter("k",k);q.set_shader_parameter("t",Time.get_ticks_msec()/1000.),0. if entra else 1.,1. if entra else 0.,t if modo!=3 else t*1.4);await w.finished
	if not entra:cor.visible=false
func musica()->void:
	if not jugando or m.map==null:return
	var n:=""
	if m.jefe:n=Dat.J[m.jefe.t][4]
	elif m.map.id=="des":n="desafio"
	elif not m.map.ciudad:n=Dat.TEMA.get(m.map.js.tema,"secreto")
	elif est.fl.has("tormenta"):n="tormenta"
	elif m.map.id=="a":n="alterada"
	elif m.jue and m.jue.musica()!="" and gusta(m.jue.musica()):n=m.jue.musica()
	elif m.fiesta and m.fiesta.tema()!="" and gusta(m.fiesta.tema()):n=m.fiesta.tema()
	elif m.yo and m.yo.mot>0 and m.yo.pat and gusta("moto"):n="moto"
	else:n=_disco(m.zona_n if m.zona_n!="" and m.zona_n!="mar" else(dz if dz!="" else "centro"))
	if m.map.id=="casas":n=str(m.map.js.salas.get(m.sala,{}).get("mus","casa"))
	if not gusta(n):n=_otra(n)
	Snd.music(n)
## la gramola: cada barrio tiene dos canciones (y la de madrugada) y se van turnando; las que no gustan no vuelven a sonar
var dz:="";var dn:="";var dt0:=-99999;var dix:={};const TURNO:=11400
func gusta(x:String)->bool:return int(G.cfg.vot.get(x,0))>=0
func _disco(z:String)->String:
	var t:=m.n;var L:=[z,z+"2"] if not m.noche() else [z,"noche",z+"2"];L=L.filter(gusta)
	for x in L.duplicate():if int(G.cfg.vot.get(x,0))>0:L.append(x) ## las que gustan salen el doble
	if L.is_empty():dz=z;return _otra(z)
	if z==dz and dn in L and t-dt0<TURNO and t>=dt0:return dn
	dix[z]=(int(dix[z])+1)%L.size() if dix.has(z) else L.size()-1
	if L[dix[z]]==dn and z==dz:dix[z]=(dix[z]+1)%L.size()
	dz=z;dn=L[dix[z]];dt0=t;return dn
func _otra(x:String)->String: ## sustituta para una cancion vetada: primero de las que gustan, despues cualquiera que no este vetada
	if x.begins_with("j_") or x in["victoria","derrota"]:return x
	for p_ in[1,0]:
		var L:=Dat.GRA.filter(func(g):return int(G.cfg.vot.get(g[0],0))==p_ and not g[0].begins_with("d_") and not g[0] in["titulo","creditos","casa","tienda"])
		if L.size()>0:return L[absi(x.hash())%L.size()][0]
	return ""
func creditos()->void:
	var L:Array=G.best.get("hist",[]);L.append([float(est.t),(Guion.NOM[est.hero] as String).capitalize()+("" if Net.role=="" else " y "+Net.otros().capitalize())]);L.sort_custom(func(a,b):return a[0]<b[0]);G.best.hist=L.slice(0,7);G.guarda("marcas",G.best);menu.abre("creditos");Snd.music("creditos")
## ---------------------------------------------------------------- derrota
const DER:=["Fran asegura que iba ganando. Nadie más lo ha visto así.","José ya está tumbado. Dice que aprovecha.","Joserra ha caído el último. Como siempre que hay que pagar.","Nacho avisó. No sirve de nada, pero avisó.","Joaquín ya ha empezado otra vez. No os ha esperado.","El monstruo ha pedido otra ronda. Paga él.","Esto con veinte años no pasaba. Con veinte años ni veníamos.","Apunta: no volver a hacer eso."]
func derrota()->void:
	if not des.is_empty():
		if not des.fin:_fin_des()
		return
	if menu.pag=="derrota":return
	est.muertes=int(est.muertes)+1;if m.jefe:var q:="cae_"+m.jefe.t;est.fl[q]=int(est.fl.get(q,0))+1;if int(est.inv.get("bocata",0))<1 and int(est.fl[q])%2==0:est.inv.bocata=1 ## el bar invita
	var t:String=DER[int(est.muertes)%DER.size()];Net.game(["der",t]);menu.abre("derrota",t);Snd.music("derrota")
func reintenta()->void:
	var id:=m.map.id;var q:=m.yo.p
	if m.map.ciudad:
		var L:=1e12
		for a in Guion.LU["ban" if id=="r" else "bana"]:var w:=Vector2(a[0]*16+8,a[1]*16+24);if w.distance_to(m.yo.p)<L and m.map.c(a[0],a[1]+1)==0:L=w.distance_to(m.yo.p);q=w
		if m.arena.size()>0:q=m.arena[0]+Vector2(0,150);if m.map.c(int(q.x)>>4,int(q.y)>>4)!=0:q=m.yo.p
	else:q=m.ult_ent.get(id,Vector2(int(m.map.js.ini[0])*16,int(m.map.js.ini[1])*16+8))
	if m.jefe and not m.map.ciudad:q=m.pj.get(id,q) ## si te tumba un jefe, vuelves a su puerta
	menu.cierra();Net.game(["ret"]);_revive();Snd.para();m.va(id,q)
func _revive()->void:
	for h in[m.yo]:h.hp=float(est.vmax);h.nv=h.nmax();h._a(Heroe.LIB);h.rev=0.;h.inv=90
## ---------------------------------------------------------------- la azotea
func des_tick()->void:
	if des.is_empty() or m.trans or ocupado():return
	if not des.fin:des.t+=1/60.
	if not m.manda():return
	if m.n%30==0:Net.game(["des",des])
	var viv:=0;for b in m.E.values():if not b.hijo or b.jefe:viv+=1
	if viv>0 or m.jefe:return
	des.esp-=1
	if des.esp==40 and int(des.ola)>0:
		for h in[m.yo]:h.cura(3.);h.nv=h.nmax()
		Net.game(["cura",3.])
	if des.esp>0:return
	des.ola=int(des.ola)+1;des.esp=100;if des.has("ret"):mas.ola(m)
	var o:int=des.ola;est.cap=mini(10,3+o/3);hud.aviso("OLEADA %d"%o);Snd.sfx("capitulo")
	if o%5==0 or mas.mod("jef"):
		var L:=["ladron","perro","toro","farero","prisa","percebe","coronel","reflejo","anguila","marea"];var q_:int=(o/5-1)%10 if not mas.mod("jef") else(o-1+int(des.ret.dia))%10;m.est.ab.erase("J:des:"+L[q_]);var jf_:Jefe=m._pon_jefe(L[q_],Vector2(160,80),"");if mas.mod("jef"):jf_.mx*=.45;jf_.hp=jf_.mx
	else:
		var K:=Dat.B.keys().filter(func(k):return not Dat.B[k][4] in["entierra"]);var nb:=mini(9,2+int(o*.55)+m.ots.size()*2);if mas.mod("gig"):nb=maxi(1,nb/2)
		if mas.mod("mini"):nb=mini(16,nb*2+2)
		var az:=RandomNumberGenerator.new();if des.has("ret"):az.seed=int(des.ret.dia)*131+o
		else:az.randomize()
		for i in nb:
			var q:=Vector2(randf_range(56,264),randf_range(56,150));if q.distance_to(m.yo.p)<60:q=Vector2(320-m.yo.p.x,60)
			if m.map.c(int(q.x)>>4,int(q.y)>>4)==0:var bi_:=m.cria(K[az.randi()%mini(K.size(),10+o*3)],q);if des.has("ret"):mas.criado(bi_)
	Net.game(["des",des])
func _fin_des()->void:
	des.fin=true;if des.has("ret"):menu.res=mas.acaba();menu.abre("findes");Snd.music("derrota");return
	var L:Array=G.best.get("des",[]);var nm:String=(Guion.NOM[est.hero] as String).capitalize()+("" if Net.role=="" else " y "+Net.otros().capitalize());var r:=[int(des.ola),snappedf(des.t,.01),nm];L.append(r);L.sort_custom(func(a,b):return a[0]>b[0] or a[0]==b[0] and a[1]<b[1]);var pu:=L.find(r)+1;G.best.des=L.slice(0,7);G.guarda("marcas",G.best);menu.res={ola=r[0],t=r[1],pu=pu};menu.abre("findes");Snd.music("derrota")
	if m.manda():Net.game(["fde",des])
func des_otra()->void:
	if Net.role=="host":_empieza_red("des")
	else:desafio(est.hero)
## ---------------------------------------------------------------- en linea
func _av_red(a:Array)->void:
	match a[0]:
		"llega":Snd.sfx("mision");var q:=Net.nombre_de(int(a[1])) if int(a[1])!=0 else "";avisa("%s está en la sala. Sois %d."%[q.capitalize() if q!="" else "Ha entrado gente",Net.P.size()] if Net.P.size()>1 else "Ya estás dentro.")
		"listos":_empieza_red(str(Net.sala.get("t","nueva")))
		"fuera":
			if jugando:
				avisa(("%s se ha desconectado. Seguís sin parar; puede volver con el mismo código."%str(a[2]).capitalize()) if not a[1] else "%s ha salido. Puede volver con el código %s."%[str(a[2]).capitalize(),Net.code]);est.red.erase(str(a[3]));ocu_.erase(int(a[3]));m.sincro();m.toca_est()
		"cambia": ## vuelve con otro numero de telefono, por decirlo asi
			if jugando and est.red.has(str(a[1])):est.red[str(a[2])]=est.red[str(a[1])];est.red.erase(str(a[1]));ocu_.erase(int(a[1]))
		"sala":if jugando and m.map:m.sincro()
		"reentra":
			if jugando:
				var p:=int(a[1]);var h:=str(Net.quien(p).h);if m.ots.any(func(o):return o.h==h and o.pid!=p) or h==m.yo.h:for k in Dat.HE:if not m.lleva(k):h=k;break
				est.red[str(p)]=h;Net.quien(p).h=h;Net._lob();m.sincro();m.toca_est();Net.lanza({est=est,mapa=m.map.id,x=m.yo.p.x,y=m.yo.p.y,des=des,jefe=_foto_jefe(),C=_cosas()},p);avisa("¡%s está dentro!"%Net.nombre_de(p).capitalize())
		"corte":avisa("Se ha cortado. Reconectando…")
func _foto_jefe()->Array:return [m.jefe.id,m.jefe.t,m.jefe.p.x,m.jefe.p.y,m.jefe.sala] if m.jefe else []
func _cosas()->Array:
	var o:=[];for c in m.C:if c.s!=0 or c.c!=c.ini:o.append([m.CK.find_key(c),c.s,c.c.x,c.c.y,0])
	return o
func _empieza_red(t:String)->void:
	if Net.role!="host" or Net.P.size()<2:return
	var e:Dictionary
	match t:
		"sigue":e=par.duplicate(true) if par else Guion.nueva(Net.P[0].h)
		"des":e=Guion.nueva(Net.P[0].h);_kit(e)
		_:e=Guion.nueva(Net.P[0].h)
	e.act=Net.P[0].h;e.act2=Net.P[1].h;e.red={}
	for p in Net.P.slice(1):e.red[str(p.pid)]=p.h
	var q:=Vector2(float(e.x),float(e.y))
	if t=="des":q=Vector2(160,140)
	elif not e.mapa in["r","a","casas"]:var M_:=Mapa.de(e.mapa);q=Vector2(int(M_.js.ini[0])*16,int(M_.js.ini[1])*16+8)
	est=e;Net.lanza({est=e,mapa=e.mapa,x=q.x,y=q.y,des={ola=0,t=0.,esp=150,fin=false} if t=="des" else {},jefe=[],C=[]});_entra_red(e,e.mapa,q,{ola=0,t=0.,esp=150,fin=false} if t=="des" else {})
func _go(d:Dictionary)->void: ## el que se une recibe la partida entera
	_entra_red(d.est,str(d.mapa),Vector2(d.x,d.y),d.get("des",{}),d.get("jefe",[]),d.get("C",[]))
func _entra_red(e:Dictionary,id:String,q:Vector2,ds:Dictionary,jf:=[],C_:=[])->void:
	est=e;slot="" if not ds.is_empty() else "pareja";des=ds;menu.cierra();dlg.act=false;dlg.L=[];dlg.cola=[];ocu_={};m.empieza();jugando=true;m.trans=false;hud.con=[];await cortina(1,true,Vector2.ZERO,.01);m.monta(id,q)
	for c in C_:m.rec(["cos"]+c)
	if jf.size()>0:m.rec(["jef"]+jf)
	hud.obj();await cortina(1,false,m.vis.a_pan(m.yo.p+Vector2(0,-16)))
	if int(est.pas)==0 and des.is_empty() and not est.fl.has("c0"):capitulo(1)
func _fin_red(why:String)->void:
	if jugando:
		guarda(true);jugando=false;charla.calla();dlg.act=false;dlg.L=[];m.map=null;Snd.para();lee_ranuras();menu.abre("titulo");Snd.music("titulo")
	else:menu.abre("linea")
	if why!="":avisa(why);avt=400
func rec(a:Array)->void: ## sucesos que no son del mundo
	match a[0]:
		"esc":charla.calla();dlg.pon(str(a[1]),Callable())
		"con":consigue(str(a[1]),str(a[2]),str(a[3]),m.de_pid(int(a[4])),bool(a[5]))
		"cap":capitulo(int(a[1]))
		"cre":est.fl.fin=1;creditos()
		"fra":Guion.frase(str(a[1]))
		"cha":charla.dice(str(a[1]),int(a[2]))
		"der":menu.abre("derrota",str(a[1]));Snd.music("derrota")
		"ret":menu.cierra();_revive();Snd.para()
		"des":if a[1] is Dictionary:des=a[1]
		"fde":if a[1] is Dictionary and not des.get("fin",false):des=a[1];des.fin=false;_fin_des()
		"cura":m.yo.cura(float(a[1]));m.yo.nv=m.yo.nmax()
