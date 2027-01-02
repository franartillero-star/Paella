class_name Menu extends Node
# Menus, historias y modos de juego. Dibujo inmediato: cada pantalla registra sus zonas pulsables en `hot`
const DIF:=["MUY FÁCIL","FÁCIL","NORMAL","DIFÍCIL","EXPERTO","MAESTRO"];const STAT:=["FUERZA","VELOCIDAD","DEFENSA","EVASIÓN","TÉCNICA"]
var scr:="";var t:=0;var hot:=[];var sel:="";var ui:Node2D;var low:Node2D;var mid:Node2D;var bg:StageV;var fv:=[];var fight:Fight;var pau:Node2D;var M:Mando;var oy:=0.;var logo:Texture2D;var icu:=[0,0];var rep:=[0,0];var tick:=0;var scl:=0.;var drag:=false;var press:=Vector2.ZERO;var moved:=false
var pk:={};var esc:={};var arc:={};var res:={};var quien:=0;var after:Callable;var tab:=0;var on;var toast:="";var tt:=0
func _ready()->void:
	logo=load("res://ui/logo.png");var c0:=CanvasLayer.new();c0.layer=0;c0.name="C0";add_child(c0);low=StageV.Sub.new();low.f=_low;c0.add_child(low);mid=Node2D.new();c0.add_child(mid);var c:=CanvasLayer.new();c.layer=8;c.name="C8";add_child(c);ui=StageV.Sub.new();ui.f=_ui;c.add_child(ui);M=Mando.new();M.ed=true;M.visible=false;c.add_child(M)
	if ResourceLoader.exists("res://scripts/online.gd"):on=load("res://scripts/online.gd").new();on.m=self;add_child(on)
	if G.arg.has("toques"):_toques()
	if G.arg.has("scr"):_debug()
	elif not G.arg.has("net"):ir("intro")
func W()->float:return ui.get_viewport_rect().size.x
func ir(s:String,foco:="")->void:
	scr=s;t=0;sel=foco;scl=0.;M.visible=s=="mandos";M.act=M.visible;pau=null
	if not s in["elige","vs"]:quita_fv()
	match s:
		"intro":Snd.music("menu");fondo("plaza");icu=[0,0]
		"titulo":Snd.music("menu");Snd.dice("titulo");fondo("plaza")
		"menu","opciones","galeria","ranking":Snd.music("menu");fondo("")
		"elige","escenario":Snd.music("seleccion");fondo("")
		"creditos":Snd.music("creditos");fondo("azotea")
	if on:on.entra(s)
func fondo(id:String)->void:
	if bg and bg.id==id:return
	if bg:bg.queue_free();bg=null
	if id!="":bg=StageV.new().setup(id);low.add_child(bg);bg.show_behind_parent=true
func quita_fv()->void:
	for f in fv:
		if f:f.queue_free()
	fv=[]
func pon_fv(p:int,id:String,row:int)->void:
	while fv.size()<2:fv.append(null)
	if fv[p] and fv[p].c.id==id and fv[p].get_meta("r")==row:return
	if fv[p]:fv[p].queue_free();fv[p]=null
	if id!="":fv[p]=FView.new().setup(id,row);fv[p].set_meta("r",row);mid.add_child(fv[p])
func anim(p:int,a:int,x:float,y:float,d:int,ini:=0)->void:
	if fv.size()>p and fv[p]:var A:PackedInt32Array=fv[p].c.an[a];var i:=tick-ini;fv[p].upd(A[i%A.size()] if ini==0 else A[mini(i,A.size()-1)],d,Vector2(x,y),false,0,Color.WHITE)
func aviso(s:String)->void:toast=s;tt=150
# ---------- entrada
func _process(_d:float)->void:
	var H:=ui.get_viewport_rect().size.y;oy=floorf(maxf(0.,(H-360.)*.5))
	for n in["C0","C8"]:(get_node(n) as CanvasLayer).offset=Vector2(0,oy)
	M.oy=oy
func _physics_process(_d:float)->void:
	tick+=1;t+=1;tt=maxi(0,tt-1);if bg:bg.upd(Vector2(sin(t*.004)*110.,0),W())
	if fight==null or fight.paused or scr!="pelea":_nav()
	if scr=="pelea":ui.visible=fight==null or fight.paused or tt>0
	else:ui.visible=true
	low.visible=scr!="pelea";mid.visible=low.visible
	if has_method("_t_"+scr):call("_t_"+scr)
	if G.arg.has("robot"):_robot()
	if ui.visible:ui.queue_redraw()
	if low.visible:low.queue_redraw()
func _nav()->void:
	for p in 2:
		var b:=0
		if scr=="elige" and pk.get("jvj",false):b=G.bits(p,true)
		elif p==0:b=G.bits(0)
		else:continue
		if fight==null:G.touch=0
		var n:int=b&~icu[p];rep[p]=rep[p]+1 if b&15 else 0
		if rep[p]>18 and rep[p]%5==0:n|=b&15
		icu[p]=b
		if scr=="elige" and pk.get("jvj",false) and p!=quien:continue
		if n&15:mover(Vector2(int(bool(n&8))-int(bool(n&4)),int(bool(n&2))-int(bool(n&1))))
		if n&(16|64|256):pulsa(sel)
		elif n&(128|32):atras()
func mover(d:Vector2)->void:
	if hot.is_empty():return
	var a:Rect2;var ok:=false
	for h in hot:
		if h[0]==sel:a=h[1];ok=true
	if not ok:sel=hot[0][0];Snd.sfx("ui_mv");return
	if has_method("_lr") and d.x!=0. and _lr(sel,int(d.x)):Snd.sfx("ui_mv");return
	var best:="";var m:=1e9
	for vuelta in 2:
		for h in hot:
			if h[0]==sel or str(h[0]).begins_with("_"):continue
			var v:Vector2=(h[1] as Rect2).get_center()-a.get_center()
			if vuelta:v+=d*(Vector2(W(),360))
			var u:=v.dot(d)
			if u<4.:continue
			var k:=u+absf(v.dot(d.orthogonal()))*(2.4 if d.y==0. else 1.3)
			if k<m:m=k;best=h[0]
		if best!="":break
	if best!="":sel=best;Snd.sfx("ui_mv");cambia()
func cambia()->void:
	if scr=="elige" and sel.begins_with("c:"):_mira(sel.substr(2))
	if scr=="escenario" and sel.begins_with("e:"):fondo(sel.substr(2))
func _unhandled_input(e:InputEvent)->void:
	if fight and not fight.paused and scr=="pelea":return
	if e is InputEventScreenTouch:
		var p:Vector2=e.position-Vector2(0,oy)
		if e.pressed:press=p;moved=false
		elif not moved and scr!="mandos" or scr=="mandos" and _en(p) in["volver","reset"]:
			var h:=_en(p)
			if h!="":
				if scr in["elige","escenario"] and h.contains(":") and h!=sel:sel=h;Snd.sfx("ui_mv");cambia()
				else:sel=h;pulsa(h)
			elif has_method("_toca_"+scr):call("_toca_"+scr)
	elif e is InputEventScreenDrag:
		if (e.position-Vector2(0,oy)).distance_to(press)>9.:moved=true
		if moved:scl=maxf(0.,scl-e.relative.y)
	elif e is InputEventKey and e.pressed and not e.echo and e.physical_keycode in[KEY_ENTER,KEY_SPACE]:pulsa(sel)
	elif (e is InputEventKey and e.pressed and not e.echo and e.physical_keycode==KEY_ESCAPE):atras()
	elif e is InputEventJoypadButton and e.pressed and e.button_index==JOY_BUTTON_START:pulsa(sel)
func _en(p:Vector2)->String:
	var o:=""
	for h in hot:
		if (h[1] as Rect2).grow(3).has_point(p):o=h[0]
	return o
func _notification(w:int)->void:
	if w==NOTIFICATION_WM_GO_BACK_REQUEST:
		if fight and scr=="pelea" and not fight.paused:_pausa()
		else:atras()
	elif w==NOTIFICATION_APPLICATION_PAUSED and fight and scr=="pelea" and not fight.paused and fight.roll==null:_pausa()
# ---------- piezas
func btn(c:Node2D,id:String,r:Rect2,txt:String,z:=16,al:=0,col:=Color("2a1840"))->void:
	hot.append([id,r]);if sel=="":sel=id
	var s:=sel==id;T.panel(c,r,Color("c8283c") if s else col,Color("ffe070") if s else Color("9a6a30"),6);var x:=r.get_center().x if al==0 else r.position.x+14.;T.s(c,"txt",txt,Vector2(x,r.get_center().y+z*.32),z,Color.WHITE if s else Color("f0d8b0"),al,1)
	if s:T.star8(c,Vector2(r.position.x-2,r.get_center().y),6.+sin(tick*.2),Color("ffe070"))
func tit(c:Node2D,s:String,sub:="")->void:
	c.draw_rect(Rect2(0,0,W(),30),Color("14081e"));c.draw_rect(Rect2(0,30,W(),2),Color("f0b040"));T.s(c,"tit",s,Vector2(14,23),20,Color("ffd860"),-1,1,Color("6a1028"));if sub!="":T.s(c,"txt",sub,Vector2(W()-14,21),16,Color("e0c8f0"),1,1)
func ret(c:Node2D,id:String,row:int,ex:int,p:Vector2,d:int,k:=1.)->void:Fight._retrato(c,id,row,ex,p,d,k)
func car(c:Node2D,id:String,r:Rect2,row:=0)->void: ## recuadro con la cara
	Fight._retrato(c,id,row,0,Vector2(-999,-999),1);var a:Array=FView.COL[id];T.grad(c,r,Color(a[1]).darkened(.2),Color(a[0]),8);var k:=112./r.size.y;c.draw_texture_rect_region(Fight.pc["%s%d"%[id,row]],r,Rect2(122-r.size.x*k*.5,12,r.size.x*k,112))
func expr(s:String)->int:return 1 if s.contains("¡") else(2 if s.contains("amigo") or s.contains("gratis") else 0)
func _low(c:Node2D)->void:
	var w:=W();var H:=ui.get_viewport_rect().size.y
	if bg==null:
		c.draw_rect(Rect2(0,-oy,w,H),Color("221036"))
		for y in 10: ## azulejo que se desliza
			for x in int(w/48.)+3:
				var p:=Vector2(x*48-fmod(tick*.35,48.)+(y%2)*24-24,y*42-fmod(tick*.2,84.));T.star8(c,p,17,Color("30184a"));T.star8(c,p,10,Color("3c1c50"));T.star8(c,p,4,Color("221036"))
	if scr=="elige" and pk.has("ids"):
		for p in(2 if dos() else 1):
			var x:=0. if p==0 else w*.5;var r:=Rect2(x,32,w if not dos() else w*.5,172)
			if p>quien:T.grad(c,r,Color("30204a"),Color("140a20"),16);T.s(c,"tit","?",r.get_center()+Vector2(0,40),110,Color("4a3468"),0);continue
			var i:String=pk.ids[p];var a:Array=FView.COL[i];T.grad(c,r,Color(a[1]).darkened(.35),Color(a[0]).darkened(.2),16)
			for q in 7:var u:=fmod(q*83.+tick*(3+q%3),r.size.x+90.)-90.;var x0:=maxf(r.position.x,r.position.x+u);c.draw_rect(Rect2(x0,44+q*22,minf(90.,r.end.x-x0),2),Color(Color(a[1]),.35))
			ret(c,i,pk.row[p],2 if pk.ok[p] else 0,Vector2(0 if p==0 else w,204),1 if p==0 else -1,.78);var fx_:=(w*.38 if not dos() else w*.36) if p==0 else w*.64;c.draw_rect(Rect2(fx_-32,198,64,5),Color(0,0,0,.35))
func _oscuro(c:Node2D,a:=.45)->void:c.draw_rect(Rect2(0,-oy,W(),360+oy*2),Color(.05,.02,.1,a))
func _ui(c:Node2D)->void:
	hot=[];var n:="_d_"+scr
	if has_method(n):call(n,c)
	elif on and on.has_method(n):on.call(n,c)
	if tt>0:var q:=T.w("txt",toast,16)+28.;T.panel(c,Rect2(W()*.5-q*.5,300,q,24),Color("14081e"),Color("40e0b0"));T.s(c,"txt",toast,Vector2(W()*.5,317),16,Color.WHITE,0)
	var ok:=false
	for h in hot:if h[0]==sel:ok=true
	if not ok and hot.size():sel=hot[0][0]
# ---------- portada
const INT:=[["plaza","En una ciudad de doce kilómetros cuadrados…"],["teteria","…donde caben cuatro culturas y ningún coche más…"],["puerto","…un casero decidió subirle el alquiler a todo el mundo a la vez."],["azotea","Mala idea."]]
func _d_intro(c:Node2D)->void:
	var i:=mini(t/130,4);var k:=t%130
	if i>=4: ## desfile de luchadores
		var j:=(t-520)/16
		if j>=11:ir("titulo");return
		var id:String=Data.IDS[j];var a:Array=FView.COL[id];var u:=clampf(((t-520)%16)/5.,0,1);_oscuro(c,1.);T.grad(c,Rect2(0,60,W(),240),Color(a[1]),Color(a[0]),12)
		for q in 9:c.draw_rect(Rect2(fmod(q*97.+tick*31.,W()+120.)-120.,70+q*25,120,2),Color(1,1,1,.4))
		ret(c,id,0,1,Vector2(W()*.5-115+(1-u)*300*(1 if j%2 else -1),300),1 if j%2==0 else 1);var ff:=Data.get_f(id);T.s(c,"tit",ff.p.name,Vector2(W()*.5,334),24,Color("ffe070"),0,2,Color("400818"));return
	if bg==null or bg.id!=INT[i][0]:fondo(INT[i][0])
	var f:=clampf(k/18.,0,1)*clampf((130-k)/14.,0,1);_oscuro(c,1.-f*.82);c.draw_rect(Rect2(0,-oy,W(),48+oy),Color.BLACK);c.draw_rect(Rect2(0,296,W(),64+oy),Color.BLACK);T.ml(c,"dia",INT[i][1],Vector2(W()*.5,326),20,W()-60,Color(1,.94,.8,f),0,0)
func _toca_intro()->void:pulsa("")
func _d_titulo(c:Node2D)->void:
	var w:=W();_oscuro(c,.35);var k:=clampf(t/9.,0,1);var z:=lerpf(2.6,1.,k);var s:=logo.get_size()*z
	if k<1. or t%2 and t<16:pass
	ret(c,"fran",0,1,Vector2(-20-(1-k)*200,372),1);ret(c,"habiba",0,0,Vector2(w+20+(1-k)*200,372),-1);c.draw_texture_rect(logo,Rect2((Vector2(w,300)-s)*.5+Vector2(sin(t*.9)*3 if t<22 else 0.,-20),s),false)
	if t==9:Snd.sfx("ui_vs")
	if t%50<34:T.s(c,"tit","PULSA PARA REPARTIR",Vector2(w*.5,286),20,Color.WHITE,0,2,Color("500a20"))
	T.s(c,"mini","JUEGO ORIGINAL · PERSONAJES E HISTORIAS DE FICCIÓN · V"+G.VER,Vector2(w*.5,350),8,Color("ffe8c0"),0,1)
func _toca_titulo()->void:pulsa("")
const MN:=[["arcade","ARCADE","Diez guantazos hasta la azotea. Cada cual con su historia."],["versus","VERSUS","Dos en el mismo aparato, contra la máquina, o mirar."],["online","EN LÍNEA","Contra gente de verdad, por internet o por el mismo wifi."],["entrena","ENTRENAMIENTO","Un saco de boxeo con ojos. No se queja."],["galeria","GALERÍA","Finales, fichas y banda sonora."],["opciones","OPCIONES","Volumen, botones y excusas."],["creditos","CRÉDITOS","Los culpables."]]
func _d_menu(c:Node2D)->void:
	var w:=W();var id:String=G.sv.main;ret(c,id,0,0,Vector2(w-6,362),-1,1.35);c.draw_texture_rect(logo,Rect2(14,2,250,108),false);var tx:=""
	for i in MN.size():
		btn(c,MN[i][0],Rect2(28+i*3,114+i*31,206,24),MN[i][1],16,-1)
		if sel==MN[i][0]:tx=MN[i][2]
	c.draw_rect(Rect2(0,336,w,24+oy),Color("14081e"));T.s(c,"dia",tx,Vector2(18,353),20,Color("ffe8c0"));T.s(c,"num","%s"%G.name_(),Vector2(w-10,20),8,Color("ffd860"),1,1);T.s(c,"mini","MEJOR PUNTUACIÓN %07d"%int(G.sv.best),Vector2(w-10,32),8,Color("e0c8f0"),1,1)
# ---------- acciones generales
func pulsa(id:String)->void:
	if id=="" and not scr in["intro","titulo","escena","vs","fin","creditos","puntos"]:return
	Snd.sfx("ui_ok")
	if on and on.pulsa(id):return
	if has_method("_p_"+scr):call("_p_"+scr,id)
func atras()->void:
	Snd.sfx("ui_no")
	if on and on.atras():return
	match scr:
		"menu":ir("titulo")
		"elige":
			if quien==1 and not pk.get("cpu2",false) or quien==1:quien=0;pk.ok=[false,false]
			else:ir("versus" if pk.modo=="versus" else "menu",pk.modo)
		"escenario":_elige(pk.modo)
		"versus","opciones","galeria","online":ir("menu",scr)
		"mandos":G.save();ir("opciones","mandos")
		"creditos":ir("menu","creditos")
		"escena":_salta()
		"pausa_mov":scr="pelea"
		"pelea":if fight and fight.paused:_sigue()
		"intro":ir("titulo")
func _p_intro(_i:String)->void:ir("titulo")
func _p_titulo(_i:String)->void:ir("menu")
func _p_menu(i:String)->void:
	match i:
		"arcade":_elige("arcade")
		"entrena":_elige("entrena")
		"versus","galeria","opciones","creditos","online":ir(i)
# ---------- versus
func _d_versus(c:Node2D)->void:
	var w:=W();tit(c,"VERSUS","LAS AMISTADES SE ROMPEN AQUÍ");var A:=[["jvj","JUGADOR CONTRA JUGADOR","Uno en la pantalla y otro con mando, o dos mandos."],["jvc","JUGADOR CONTRA MÁQUINA","La máquina no se pica. Tú sí."],["cvc","MÁQUINA CONTRA MÁQUINA","Tú pones las pipas."]]
	for i in 3:btn(c,A[i][0],Rect2(w*.5-170,58+i*50,340,28),A[i][1]);T.s(c,"dia",A[i][2],Vector2(w*.5,100+i*50),20,Color("d8c0e8"),0)
	fila(c,"v_dif",222,"DIFICULTAD",DIF[int(G.cfg.dif)]);fila(c,"v_rnd",250,"ASALTOS PARA GANAR",str(G.cfg.rounds));fila(c,"v_time",278,"TIEMPO","%d s"%int(G.cfg.time));btn(c,"volver",Rect2(20,326,110,24),"VOLVER")
	if sel=="jvj" and Input.get_connected_joypads().is_empty() and OS.has_feature("mobile"):T.s(c,"txt","Conecta un mando Bluetooth para el segundo jugador",Vector2(w-20,343),16,Color("ffb060"),1,1)
func fila(c:Node2D,id:String,y:float,a:String,b:String)->void:
	var w:=W();var r:=Rect2(w*.5-190,y,380,23);hot.append([id,r]);var s:=sel==id;T.panel(c,r,Color("5a2048") if s else Color("241438"),Color("ffe070") if s else Color("6a4a50"),5);T.s(c,"txt",a,Vector2(r.position.x+14,y+17),16,Color("f0d8b0"),-1);T.s(c,"txt","‹  "+b+"  ›" if s else b,Vector2(r.end.x-14,y+17),16,Color("ffe070"),1)
func ciclo(k:String,L:Array,d:int)->void:
	var i:=0
	for j in L.size():if is_equal_approx(float(L[j]),float(G.cfg[k])):i=j
	G.cfg[k]=L[wrapi(i+d,0,L.size())];G.save()
func _lr(id:String,d:int)->bool:
	match id:
		"v_dif","o_dif":ciclo("dif",[0,1,2,3,4,5],d)
		"v_rnd","o_rnd":ciclo("rounds",[1,2,3],d)
		"v_time","o_time":ciclo("time",[30,60,99],d)
		"o_mus":G.cfg.music=clampf(snappedf(float(G.cfg.music)+.1*d,.1),0,1);Snd.volumes();G.save()
		"o_sfx":G.cfg.sfx=clampf(snappedf(float(G.cfg.sfx)+.1*d,.1),0,1);Snd.volumes();G.save()
		"o_voz":G.cfg.voice=clampf(snappedf(float(G.cfg.voice)+.1*d,.1),0,1);Snd.volumes();Snd.voz(0,"v_fran_ataque");G.save()
		"o_op":G.cfg.op=clampf(snappedf(float(G.cfg.op)+.1*d,.02),.2,1.);G.save()
		"o_bs":G.cfg.bs=clampf(snappedf(float(G.cfg.bs)+.1*d,.1),.7,1.5);G.save()
		"o_vib":G.cfg.vib=not G.cfg.vib;G.vib(30);G.save()
		"o_shk":G.cfg.shake=not G.cfg.shake;G.save()
		_:return on!=null and on.lr(id,d)
	return true
func _p_versus(i:String)->void:
	match i:
		"jvj":pk={jvj=true};_elige("versus")
		"jvc":pk={jvj=false};_elige("versus")
		"cvc":pk={jvj=false,cvc=true};_elige("versus")
		"volver":atras()
		_:_lr(i,1)
# ---------- opciones
func _d_opciones(c:Node2D)->void:
	var w:=W();tit(c,"OPCIONES");var P:=func(k:String)->String:return "%d %%"%roundi(float(G.cfg[k])*100.)
	var A:=[["o_mus","MÚSICA",P.call("music")],["o_sfx","EFECTOS",P.call("sfx")],["o_voz","VOCES",P.call("voice")],["o_dif","DIFICULTAD",DIF[int(G.cfg.dif)]],["o_rnd","ASALTOS PARA GANAR",str(G.cfg.rounds)],["o_time","TIEMPO","%d s"%int(G.cfg.time)],["o_op","OPACIDAD DE LOS BOTONES",P.call("op")],["o_bs","TAMAÑO DE LOS BOTONES",P.call("bs")],["o_vib","VIBRACIÓN","SÍ" if G.cfg.vib else "NO"],["o_shk","TEMBLOR DE PANTALLA","SÍ" if G.cfg.shake else "NO"]]
	for i in A.size():fila(c,A[i][0],40+i*27,A[i][1],A[i][2])
	btn(c,"volver",Rect2(20,326,110,24),"VOLVER");btn(c,"mandos",Rect2(w*.5-110,326,220,24),"RECOLOCAR BOTONES");btn(c,"como",Rect2(w-150,326,130,24),"CONTROLES")
func _p_opciones(i:String)->void:
	match i:
		"volver":atras()
		"mandos":ir("mandos")
		"como":ir("como")
		_:_lr(i,1)
func _d_mandos(c:Node2D)->void:_oscuro(c,.6);T.s(c,"tit","ARRASTRA CADA BOTÓN",Vector2(W()*.5,30),20,Color("ffe070"),0,2);T.s(c,"dia","Ponlos donde te lleguen los pulgares. No somos quién para juzgar tus manos.",Vector2(W()*.5,52),20,Color("f0e0ff"),0);btn(c,"volver",Rect2(W()*.5-124,66,116,24),"LISTO");btn(c,"reset",Rect2(W()*.5+8,66,116,24),"DE FÁBRICA")
func _p_mandos(i:String)->void:
	if i=="reset":G.cfg.pos={};M.orig=M.base();G.save();M.queue_redraw()
	else:atras()
func _d_como(c:Node2D)->void:
	var w:=W();tit(c,"CONTROLES");var A:=[["Moverse, agacharse y saltar","Cruceta","W A S D"],["Carrera o salto atrás","Dos toques","Dos toques"],["Puño / puño fuerte","X / Y","U / I"],["Patada / patada fuerte","A / B","J / K"],["Especial (con ↓ ← → cambia)","RB","O"],["Súper (→ nivel 2, ↓ definitivo)","RT","L"],["Bloquear (o andar hacia atrás)","LT","H"],["Agarrar / burla","LB / SELECT","Y / T"],["Pausa","START","ESC"]]
	T.s(c,"txt","MANDO",Vector2(w*.62,50),16,Color("ffb060"),0);T.s(c,"txt","TECLADO",Vector2(w*.85,50),16,Color("ffb060"),0)
	for i in A.size():
		if i%2==0:c.draw_rect(Rect2(14,56+i*22,w-28,22),Color(1,1,1,.06))
		for j in 3:T.s(c,"txt",A[i][j],Vector2([24.,w*.62,w*.85][j],72+i*22),16,Color("fff0d8") if j==0 else Color("a0e8ff"),-1 if j==0 else 0)
	T.ml(c,"dia","Dos fuertes a la vez con un especial lo potencian. Al bloquear, → + especial aparta al rival gastando HERVOR. En el aire, cualquier golpe te recupera. Pulsa agarre a la vez que te agarran y te sueltas.",Vector2(24,272),20,w-48,Color("e0c8f0"),16);btn(c,"volver",Rect2(20,326,110,24),"VOLVER")
func _p_como(_i:String)->void:ir("opciones","como")
# ---------- seleccion
func _elige(modo:String)->void:
	pk.merge({jvj=false,cvc=false});pk.modo=modo;pk.ids=[G.sv.main if G.sv.main in G.roster() else "fran",pk.get("ids",["","jose"])[1] if pk.get("ids",["","jose"])[1]!="" else "jose"];pk.row=[0,1];pk.ok=[false,false];quien=0;ir("elige","c:"+pk.ids[0]);Snd.dice("elige");_mira(pk.ids[0])
func _mira(id:String)->void:
	if id=="casero" and not "casero" in G.roster():return
	pk.ids[quien]=id
func dos()->bool:return pk.modo in["versus","entrena"]
func _d_elige(c:Node2D)->void:
	var w:=W();var R:=G.roster();var id:String=pk.ids[quien];tit(c,"ELIGE LUCHADOR","" if not dos() else(["JUGADOR 1","JUGADOR 2"][quien] if pk.jvj else(["PRIMERO","SEGUNDO"][quien] if pk.cvc else(["TÚ","RIVAL"][quien] if pk.modo=="versus" else["TÚ","EL SACO"][quien]))))
	for p in(2 if dos() else 1):
		if p>quien:continue
		var i:String=pk.ids[p];pon_fv(p,i,pk.row[p])
		T.s(c,"tit",Data.get_f(i).p.name,Vector2(10 if p==0 else w-10,198),17 if T.w("tit",Data.get_f(i).p.name,17)<w*.5-20 else 12,Color.WHITE,-1 if p==0 else 1,2,Color("300818"));T.s(c,"txt","«%s»"%Data.get_f(i).p.nick,Vector2(12 if p==0 else w-12,180),16,Color("ffe070"),-1 if p==0 else 1,1)
	if quien==0:pon_fv(1,"",0)
	if not dos():
		var F:=Data.get_f(id);var x:=w*.58
		for i in 5:
			T.s(c,"mini",STAT[i],Vector2(x,50+i*15),8,Color("fff0d0"),-1,1)
			for j in 10:c.draw_rect(Rect2(x+74+j*11,43+i*15,9,7),(Color("ffd040") if j<int(F.p.stat[i]) else Color(0,0,0,.45)))
		T.ml(c,"dia",Story.BIO[id],Vector2(x,132),20,w-x-10,Color("fff0d8"),15,-1,1)
	var n:=R.size()+(0 if "casero" in R else 1);var cw:=50.;var x0:=roundf((w-6*(cw+6))*.5)
	for i in n:
		var r:=Rect2(x0+(i%6)*(cw+6),212+(i/6)*52,cw,46);var q:String=Data.IDS[i];hot.append(["c:"+q,r]);var s:=sel=="c:"+q;c.draw_rect(r.grow(3 if s else 2),Color("ffe070") if s and tick%12<8 else(Color("e04050") if s else Color("0c0616")))
		if q in R:car(c,q,r)
		else:T.grad(c,r,Color("383048"),Color("18101f"),6);T.s(c,"tit","?",r.get_center()+Vector2(0,11),28,Color("70608a"),0,1)
		for p in 2:
			if pk.ok[p] and pk.ids[p]==q or(p==quien and pk.ids[p]==q):T.s(c,"num","%dP"%(p+1),r.position+Vector2(3 if p==0 else cw-3,9),8,Color("ff8060") if p==0 else Color("60c0ff"),-1 if p==0 else 1,1)
	btn(c,"volver",Rect2(14,326,100,24),"VOLVER");btn(c,"color",Rect2(w-114,236,100,24),"ROPA %d"%(int(pk.row[quien])+1));btn(c,"listo",Rect2(w-114,326,100,24),"¡VAMOS!",16,0,Color("0c6a60"));btn(c,"azar",Rect2(14,236,100,24),"AL AZAR")
	T.s(c,"mini","TOCA DOS VECES PARA ELEGIR",Vector2(w*.5,334),8,Color("c0a8d8"),0) if G.used_touch else T.s(c,"mini","PUÑO O PATADA: ELEGIR · FUERTE: VOLVER",Vector2(w*.5,334),8,Color("c0a8d8"),0)
func _t_elige()->void:
	var w:=W();var A:int=Data.WIN1
	for p in fv.size():
		if fv[p]:anim(p,A if pk.ok[p] else Data.IDLE,(w*.38 if not dos() else w*.36) if p==0 else w*.64,201,1 if p==0 else -1,pk.get("tk",0) if pk.ok[p] and p==quien else 0)
	mid.scale=Vector2.ONE;mid.z_index=20;ui.z_index=0
func _p_elige(i:String)->void:
	if i.begins_with("c:"):
		if i.substr(2)=="casero" and not "casero" in G.roster():aviso("Ese no baja: hay que subir a la azotea y ganarle");Snd.sfx("ui_no");return
		_mira(i.substr(2));i="listo"
	match i:
		"volver":atras()
		"color":pk.row[quien]=(int(pk.row[quien])+1)%4;Snd.sfx("ui_mv")
		"azar":var R:=G.roster();var q:String=R[randi()%R.size()];sel="c:"+q;_mira(q)
		"listo":
			if pk.ok[quien]:return
			pk.ok[quien]=true;pk.tk=tick;Snd.sfx("ui_elige");Snd.dice(pk.ids[quien]);var z:=quien;await get_tree().create_timer(.75).timeout
			if scr!="elige" or not pk.ok[z]:return
			if on and pk.modo=="online":on.elegido();return
			if dos() and z==0:quien=1;sel="c:"+pk.ids[1];return
			if z==0 and not pk.cvc:G.sv.main=pk.ids[0];G.save()
			if pk.modo=="arcade":arcade()
			else:
				if not pk.cvc:G.sv.main=pk.ids[0]
				ir("escenario","e:"+Story.ESC[pk.ids[1]]);fondo(Story.ESC[pk.ids[1]])
func _d_escenario(c:Node2D)->void:
	var w:=W();tit(c,"¿DÓNDE QUEDAMOS?");var n:=StageV.IDS.size();c.draw_rect(Rect2(0,232,w,128+oy),Color("14081eF0"));var cw:=(w-40)/4.
	for i in n:var id:String=StageV.IDS[i];btn(c,"e:"+id,Rect2(14+(i%4)*(cw+4),240+(i/4)*28,cw,23),"",16);T.s(c,"mini",StageV.NOM[id],Vector2(14+(i%4)*(cw+4)+cw*.5,254+(i/4)*28),8,Color.WHITE,0,1)
	btn(c,"volver",Rect2(14,330,100,22),"VOLVER");btn(c,"azar",Rect2(w-114,330,100,22),"AL AZAR");if bg:T.s(c,"tit",StageV.NOM[bg.id],Vector2(w*.5,222),20,Color("ffe070"),0,2)
func _p_escenario(i:String)->void:
	if i=="volver":atras();return
	var e:String=StageV.IDS[randi()%StageV.IDS.size()] if i=="azar" else i.substr(2);var cc:=["p0","ai"]
	if pk.jvj:cc=["p0","p1"]
	elif pk.cvc:cc=["ai","ai"]
	if pk.modo=="entrena":cc=["p0","quieto"]
	esc={a=pk.ids[0],b=pk.ids[1],ra=pk.row[0],rb=pk.row[1],stage=e,ctl=cc,need=int(G.cfg.rounds),time=int(G.cfg.time),modo={versus="VERSUS",entrena="ENTRENAMIENTO"}[pk.modo],train=pk.modo=="entrena",frases=[]};after=_fin_versus
	if pk.modo=="entrena":pelea()
	else:ir("vs")
# ---------- presentacion del duelo
func _d_vs(c:Node2D)->void:
	var w:=W();var D:=Story.duelo(esc.a,esc.b);var ids:=[esc.a,esc.b];var rw:=[esc.ra,esc.rb];var k:=clampf((t-4)/9.,0,1);_oscuro(c,1.)
	for p in 2:
		var a:Array=FView.COL[ids[p]];var P:=PackedVector2Array([Vector2(0,0),Vector2(w*.5+34,0),Vector2(w*.5-34,250),Vector2(0,250)]) if p==0 else PackedVector2Array([Vector2(w*.5+38,0),Vector2(w,0),Vector2(w,250),Vector2(w*.5-30,250)]);c.draw_colored_polygon(P,Color(a[0]))
		for q in 12:var y:=q*21.;var x:=fmod(q*131.+tick*(9+q%4)*(1 if p==0 else -1),w*.5);c.draw_rect(Rect2((x if p==0 else w*.5+fposmod(x,w*.5))*.85,y+4,70,3),Color(Color(a[1]),.55))
		var ha:bool=D.size()>0 and t>70 and D[0 if t<190 else 1][0]==p;ret(c,ids[p],rw[p],1 if ha and tick%16<9 else 0,Vector2(-6-(1-k)*260 if p==0 else w+6+(1-k)*260,250),1 if p==0 else -1,1.1)
	c.draw_rect(Rect2(0,250,w,110+oy),Color("10061a"));c.draw_rect(Rect2(0,250,w,3),Color("f0b040"))
	for p in 2:var n:String=str(esc.get("nom",["",""])[p]) if str(esc.get("nom",["",""])[p])!="" else str(Data.get_f(ids[p]).p.name);T.s(c,"tit",n,Vector2(12 if p==0 else w-12,243),18 if T.w("tit",n,18)<w*.44 else 12,Color.WHITE,-1 if p==0 else 1,2,Color("300818"))
	if t==13:Snd.sfx("ui_vs")
	if t>12:var z:=int(lerpf(110,54,clampf((t-12)/6.,0,1)));T.star8(c,Vector2(w*.5,128),z*.95,Color("14081e"));T.star8(c,Vector2(w*.5,128),z*.86,Color("f0b040"));T.star8(c,Vector2(w*.5,128),z*.72,Color("a01838"));T.s(c,"tit","VS",Vector2(w*.5+1,128+z*.34),z,Color("fff4d0"),0,2,Color("300818"))
	T.s(c,"mini",StageV.NOM[esc.stage]+("  ·  "+str(esc.sub) if esc.has("sub") else ""),Vector2(w*.5,348),8,Color("ffd8a0"),0)
	if D.size() and t>70:
		var i:=0 if t<190 else 1;var q:int=D[i][0]
		if t in[71,190]:dice(ids[q],D[i][1])
		T.ml(c,"dia",str(D[i][1]).left((t-(70 if i==0 else 190))*2),Vector2(24 if q==0 else w-24,278),20,w*.78,Color("fff4e0"),18,-1 if q==0 else 1)
	if t>330 or D.is_empty() and t>130:pelea()
func dice(id:String,s:String)->void:Snd.voz(0,"t_%s_%s"%[id,s.md5_text().left(8)],2.)
func _toca_vs()->void:pulsa("")
func _p_vs(_i:String)->void:
	if t<70:t=70
	elif t<190 and Story.duelo(esc.a,esc.b).size():t=189
	else:pelea()
# ---------- combate y pausa
func pelea()->void:
	fondo("");quita_fv();scr="pelea";t=0;_fuera();fight=Fight.new().setup(esc);fight.done.connect(_done);fight.pausa.connect(_pausa);add_child(fight);icu=[-1,-1]
func _fuera()->void:
	if fight:fight.queue_free();fight=null
	G.touch=0;Snd.fast(1.)
func _done(r:Dictionary)->void:res=r;if after.is_valid():after.call(r)
func _pausa()->void:
	if scr!="pelea" or fight==null or fight.paused or fight.fin:return
	if fight.roll!=null:
		if on:on.pausa_en_red()
		return
	fight.paused=true;fight.mando.act=false;fight.mando.off();sel="sigue";tab=0;Snd.sfx("ui_ok")
func _sigue()->void:fight.paused=false;fight.mando.act=fight.mando.visible;tab=0;icu=[-1,-1]
func _d_pelea(c:Node2D)->void:
	if fight==null or not fight.paused:return
	_oscuro(c,.62);var w:=W()
	if tab==1:_movs(c,fight.o.a if fight.o.ctl[0]!="ai" else fight.o.b);btn(c,"cierra",Rect2(w*.5-60,330,120,22),"VOLVER");return
	T.s(c,"tit","PAUSA",Vector2(w*.5,84),36,Color("ffe070"),0,2,Color("6a1028"));T.s(c,"dia","El rival también aprovecha para beber agua",Vector2(w*.5,106),20,Color("f0e0ff"),0);var A:=[["sigue","SEGUIR"],["mov","LISTA DE GOLPES"],["otra","EMPEZAR DE NUEVO"],["sal","SALIR"]]
	if fight.o.get("train",false):A.insert(2,["saco","EL SACO: "+{"quieto":"QUIETO","ai":"PELEA","ai:0":"FLOJITO"}.get(fight.o.ctl[1],"PELEA")]);A.insert(3,["inf","HERVOR INFINITO: "+("SÍ" if fight.o.get("inf",true) else "NO")])
	if arc.get("on",false):A.remove_at(2)
	for i in A.size():btn(c,A[i][0],Rect2(w*.5-125,122+i*31,250,25),A[i][1])
func _p_pelea(i:String)->void:
	if fight==null:return
	match i:
		"sigue":_sigue()
		"mov":tab=1;sel="cierra"
		"cierra":tab=0;sel="mov"
		"otra":pelea()
		"saco":var q:String=fight.o.ctl[1];q={"quieto":"ai:0","ai:0":"ai","ai":"quieto"}.get(q,"quieto");fight.o.ctl[1]=q;fight.ai[1]=null if q=="quieto" else AI.new(fight.o.b,0 if q=="ai:0" else int(G.cfg.dif),tick)
		"inf":fight.o.inf=not fight.o.get("inf",true)
		"sal":
			_fuera();var a:bool=arc.get("on",false);arc={};if a:ir("menu","arcade")
			else:ir("menu","entrena" if pk.get("modo","")=="entrena" else "versus")
const FL:={17:"",18:"↓",19:"←",20:"→",21:"",22:"→",23:"↓"}
func _movs(c:Node2D,id:String)->void:
	var F:=Data.get_f(id);var w:=W();T.s(c,"tit",F.p.name,Vector2(w*.5,34),22,Color("ffe070"),0,2);var y:=56.
	for i in range(17,24):
		var m:Data.Move=F.mv[i];var r:=Rect2(w*.5-240,y,480,27);T.panel(c,r,Color("241438") if i<21 else Color("4a1430"),Color("9a6a30"),5);T.s(c,"txt",m.nm,Vector2(r.position.x+14,y+19),16,Color.WHITE);var x:=r.end.x-130;flecha(c,Vector2(x,y+13),FL[i]);T.s(c,"txt","ESPECIAL" if i<21 else "SÚPER",Vector2(x+16,y+19),16,Color("ffb040") if i<21 else Color("d080ff"))
		if i>20:T.s(c,"mini","HERVOR %d"%m.cost,Vector2(x-18,y+17),8,Color("ff9060"),1)
		y+=30
	T.ml(c,"dia","Especial + fuerte: versión potente. Con los ataques normales puedes encadenar: flojo, fuerte, especial y súper.",Vector2(w*.5,y+16),20,480,Color("e0d0f0"),15,0)
func flecha(c:Node2D,p:Vector2,d:String)->void:
	if d=="":return
	var v:Vector2={"↓":Vector2.DOWN,"←":Vector2.LEFT,"→":Vector2.RIGHT,"↑":Vector2.UP}[d];var n:=v.orthogonal();c.draw_colored_polygon(PackedVector2Array([p+v*7,p-v*3+n*7,p-v*3-n*7]),Color("a0e8ff"))
func _fin_versus(r:Dictionary)->void:_fuera();arc={};res=r;ir("fin");fondo(esc.stage);Snd.music("victoria")
# ---------- resultado
func _d_fin(c:Node2D)->void:
	var w:=W();var v:int=res.win;var id:String=[esc.a,esc.b][v];var per:String=[esc.b,esc.a][v];_oscuro(c,.55);var a:Array=FView.COL[id];var k:=clampf(t/10.,0,1);c.draw_colored_polygon(PackedVector2Array([Vector2(0,50),Vector2(w,30),Vector2(w,268),Vector2(0,252)]),Color(Color(a[0]),.85));ret(c,id,[esc.ra,esc.rb][v],2 if t%200>100 else 0,Vector2(10-(1-k)*300,262),1,1.02);ret(c,per,[esc.rb,esc.ra][v],3,Vector2(w-10,262),-1,.55)
	T.s(c,"tit","GANA "+(esc.nom[v] if esc.has("nom") and esc.nom[v]!="" else Data.get_f(id).p.name),Vector2(w*.5+40,84),24 if w>700 else 19,Color("ffe070"),0,2,Color("500a20"));var L:Array=Story.V[id];var q:String=L[int(res.frames)%4];if t==24:dice(id,q)
	c.draw_rect(Rect2(0,268,w,92+oy),Color("10061a"));c.draw_rect(Rect2(0,268,w,2),Color("f0b040"));T.ml(c,"dia","«"+q.left(t-20 if t>20 else 0)+"»",Vector2(20,290),20,w-190,Color("fff4e0"),17);var X:=w*.36
	var A:=[["ASALTOS","%d - %d"%[res.w[0],res.w[1]]],["PUNTOS","%d"%res.pts[v]],["MEJOR COMBO","%d golpes"%res.maxc[v]],["AGUANTE FINAL","%d %%"%maxi(0,int(res.hp[v]/10.))]]
	for i in 4:T.s(c,"mini",A[i][0],Vector2(X+30,112+i*24),8,Color("ffd0a0"),-1,1);T.s(c,"txt",A[i][1],Vector2(X+30,126+i*24),16,Color.WHITE,-1,1)
	if t>30:
		if arc.get("on",false):btn(c,"sig",Rect2(w-150,326,136,24),"SEGUIR",16,0,Color("0c6a60"))
		elif on and pk.modo=="online":on.botones(c)
		else:btn(c,"rev",Rect2(w-150,274,136,24),"REVANCHA",16,0,Color("0c6a60"));btn(c,"cam",Rect2(w-150,300,136,24),"CAMBIAR");btn(c,"menu",Rect2(w-150,326,136,24),"MENÚ")
func _p_fin(i:String)->void:
	match i:
		"sig":arc.i+=1;_paso()
		"rev":esc.seed=randi()%99999;pelea()
		"cam":_elige("versus")
		"menu":ir("menu","versus")
# ---------- arcade
func arcade()->void:
	var sd:=randi()%9999;arc={on=true,id=pk.ids[0],row=pk.row[0],L=Story.arcade(pk.ids[0],sd),i=0,pts=0,sub=0,cont=0,t=0};var E:=Story.TORNEO.duplicate();escena(E,"azotea",func():escena(Story.H[arc.id].ini,Story.ESC[arc.id],_paso))
func _paso()->void:
	arc.sub=0
	if arc.i>=arc.L.size():_final();return
	var P:Dictionary=arc.L[arc.i];var tx:=[]
	match P.t:
		"rival":Snd.dice("rival");tx=[["N","Penúltima parada. Alguien te espera con los brazos cruzados."]]
		"doble":Snd.dice("doble");tx=[["N","Dos contra uno. En Melilla a eso se le llama comida familiar."]]
		"jefe":Snd.dice("jefe");tx=[["N","Ocho pisos sin ascensor. Arriba, la azotea. Y el Casero con el recibo en la mano."],["casero","Pase, pase. La entrada son tres meses de fianza."]]
	if tx.size():escena(tx,"azotea" if P.t=="jefe" else Story.ESC[P.ids[0]],_mapa)
	else:_mapa()
func _mapa()->void:ir("mapa");fondo("");Snd.music("seleccion")
func _d_mapa(c:Node2D)->void:
	var w:=W();tit(c,"CAMINO A LA AZOTEA","COMBATE %d DE %d"%[arc.i+1,arc.L.size()]);var n:int=arc.L.size();var st:float=(w-60)/n
	for i in n:
		var P:Dictionary=arc.L[i];var x:float=30+st*(i+.5);var y:=250.-i*17.;if i<n-1:c.draw_line(Vector2(x,y),Vector2(x+st,y-17),Color("f0b040") if i<arc.i else Color("5a4068"),3.)
	for i in n:
		var P:Dictionary=arc.L[i];var x:float=30+st*(i+.5);var y:=250.-i*17.
		for j in P.ids.size():
			var r:=Rect2(x-22+j*12,y-22-j*14,42,40);c.draw_rect(r.grow(2),Color("ffe070") if i==arc.i and tick%20<12 else Color("0c0616"));car(c,P.ids[j],r);if i<arc.i:c.draw_rect(r,Color(.1,.05,.15,.65));T.s(c,"tit","X",r.get_center()+Vector2(0,11),28,Color("ff4050"),0,1)
		if P.t!="n":T.s(c,"mini",{doble="DOBLE",rival="RIVAL",jefe="JEFE"}[P.t],Vector2(x,y+30),8,Color("ff9060"),0,1)
	T.s(c,"txt","PUNTOS %07d"%arc.pts,Vector2(20,320),16,Color("ffd860"),-1,1);T.s(c,"txt","DIFICULTAD "+DIF[int(G.cfg.dif)],Vector2(20,342),16,Color("e0c8f0"),-1,1);btn(c,"va",Rect2(w-150,322,136,26),"¡A PELEAR!",16,0,Color("0c6a60"))
func _toca_mapa()->void:_p_mapa("va")
func _p_mapa(_i:String)->void:_combate()
func _combate()->void:
	var P:Dictionary=arc.L[arc.i];var riv:String=P.ids[arc.sub];var lv:=clampi(int(G.cfg.dif)+[-1,-1,0,0,0,1,1,1][mini(arc.i,7)],0,5);var need:=1 if P.t=="doble" else int(G.cfg.rounds)
	esc={a=arc.id,b=riv,ra=arc.row,rb=1 if riv==arc.id else 0,stage="azotea" if P.t=="jefe" else Story.ESC[riv],ctl=["p0","ai:%d"%lv],dif=lv,need=need,time=int(G.cfg.time),modo="ARCADE %d-%d"%[arc.i+1,arc.L.size()],pts=[arc.pts,0],sub={n="",rival="RIVAL DIRECTO",doble="UNO CONTRA DOS (%d DE 2)"%(arc.sub+1),jefe="COMBATE FINAL"}[P.t]}
	if esc.sub=="":esc.erase("sub")
	if P.t=="doble" and arc.sub==1:esc.hp=[mini(1000,int(arc.hp)+350),1000];esc.sm=[int(arc.sm),500]
	after=_fin_arcade;ir("vs")
func _fin_arcade(r:Dictionary)->void:
	_fuera();res=r;arc.t+=int(r.frames)
	if r.win==0:
		arc.pts=r.pts[0]
		if arc.L[arc.i].t=="doble" and arc.sub==0:arc.sub=1;arc.hp=r.hp[0];arc.sm=r.sm[0];_combate();return
		ir("fin");fondo(esc.stage);Snd.music("victoria");Snd.dice("gana")
	else:ir("continua");fondo(esc.stage);Snd.music("derrota")
func _d_continua(c:Node2D)->void:
	var w:=W();_oscuro(c,.7);var n:=9-t/75;ret(c,arc.id,arc.row,3,Vector2(20,360),1,1.2);T.s(c,"tit","¿OTRA RONDA?",Vector2(w*.62,90),30,Color("ffe070"),0,2,Color("6a1028"));T.s(c,"tit",str(maxi(0,n)),Vector2(w*.62,190),90,Color("ff6040") if n<4 else Color.WHITE,0,3,Color("300818"));T.ml(c,"dia",Story.PER[int(res.frames)%Story.PER.size()],Vector2(w*.62,222),20,w*.6,Color("fff0d8"),17,0,1);btn(c,"si",Rect2(w*.62-150,270,144,28),"¡OTRA!",16,0,Color("0c6a60"));btn(c,"no",Rect2(w*.62+6,270,144,28),"ME RINDO")
	if t%75==1 and n>=0:Snd.sfx("latido")
	if t==2:Snd.dice("otra")
	if n<0:_p_continua("no")
func _p_continua(i:String)->void:
	if i=="si":arc.cont+=1;arc.pts=int(arc.pts*.5);_combate()
	else:_marca();Snd.dice("pierde");arc={};ir("menu","arcade")
func _marca()->bool:
	if arc.pts>int(G.sv.best):G.sv.best=arc.pts;G.save();return true
	return false
func _final()->void:
	var id:String=arc.id;arc.nuevo=not id in G.sv.galeria;arc.pts+=maxi(0,60000-int(arc.t/6))+(50000 if arc.cont==0 else 0)+int(G.cfg.dif)*20000;arc.casero=not G.sv.casero;G.sv.casero=true
	if arc.nuevo:G.sv.galeria.append(id)
	G.sv.arc[id]=maxi(int(G.sv.arc.get(id,0)),int(G.cfg.dif)+1);arc.rec=_marca();G.save();escena(Story.H[id].fin,Story.ESC[id],func():ir("puntos");Snd.dice("premio" if arc.nuevo or arc.casero else "gana"),"dialogo")
func _d_puntos(c:Node2D)->void:
	var w:=W();_oscuro(c,.72);tit(c,"FIN DE LA HISTORIA",Data.get_f(arc.id).p.name);ret(c,arc.id,arc.row,2,Vector2(w-10,360),-1,1.3);var A:=[["PUNTUACIÓN","%07d"%arc.pts],["TIEMPO PELEANDO","%d:%02d"%[arc.t/3600,(arc.t/60)%60]],["VECES QUE TE LEVANTASTE",str(arc.cont)],["DIFICULTAD",DIF[int(G.cfg.dif)]]]
	for i in 4:T.s(c,"txt",A[i][0],Vector2(24,66+i*34),16,Color("ffd0a0"),-1,1);T.s(c,"tit",A[i][1],Vector2(36,84+i*34),18,Color.WHITE,-1,1)
	var y:=218.
	if arc.rec:T.s(c,"txt","¡RÉCORD PERSONAL!",Vector2(24,y),16,Color("60ffc0"),-1,1);y+=20
	if arc.nuevo:T.s(c,"txt","NUEVO EN LA GALERÍA: EL FINAL DE "+Data.get_f(arc.id).p.name,Vector2(24,y),16,Color("60ffc0"),-1,1);y+=20
	if arc.casero:T.s(c,"txt","¡NUEVO LUCHADOR! DON EVARISTO, EL CASERO",Vector2(24,y),16,Color("ffe070"),-1,1)
	btn(c,"sig",Rect2(24,322,160,26),"CRÉDITOS",16,0,Color("0c6a60"))
func _p_puntos(_i:String)->void:arc={};ir("creditos")
# ---------- escenas de historia
var ce:={}
func escena(L:Array,st:String,nx:Callable,mu:="dialogo")->void:ce={L=L,i=0,nx=nx,t0=0,pro=arc.get("id","")};ir("escena");fondo(st);Snd.music(mu);_voz()
func _voz()->void:ce.t0=t;dice(ce.L[ce.i][0],ce.L[ce.i][1])
func _salta()->void:
	if scr=="escena":var n:Callable=ce.nx;n.call()
func _d_escena(c:Node2D)->void:
	var w:=W();var q:Array=ce.L[ce.i];var u:int=t-ce.t0;_oscuro(c,.35);var N:bool=q[0]=="N"
	c.draw_rect(Rect2(0,-oy,w,26+oy),Color.BLACK)
	for h in ce.L: ## el que habla, delante; el otro, en sombra
		if h[0]!="N" and h[0]!=q[0]:var l:bool=h[0]==ce.pro or(ce.pro=="" and h[0]!="casero");ret(c,h[0],arc.get("row",0) if h[0]==ce.pro else 0,0,Vector2(-20 if l else w+20,272),1 if l else -1,.95);c.draw_rect(Rect2(0 if l else w*.6,40,w*.4,232),Color(.05,.02,.1,.0));break
	if not N:var l:bool=q[0]==ce.pro;var k:=clampf(u/8.,0,1);ret(c,q[0],arc.get("row",0) if l else 0,expr(q[1]) if u<str(q[1]).length()*1.1 and tick%18<10 or expr(q[1])==2 else 0,Vector2((8-(1-k)*200) if l else(w-8+(1-k)*200),272),1 if l else -1,1.1)
	c.draw_rect(Rect2(0,272,w,88+oy),Color("10061af2"));c.draw_rect(Rect2(0,272,w,2),Color("f0b040"))
	if not N:var n:String=Data.get_f(q[0]).p.name;T.panel(c,Rect2(14,260,T.w("txt",n,16)+24,22),Color("a01838"),Color("ffe070"));T.s(c,"txt",n,Vector2(26,276),16,Color.WHITE,-1,1)
	var s:=str(q[1]).left(int(u*1.1));if u%4==0 and s.length()<str(q[1]).length():Snd.sfx("ui_texto",-16.)
	T.ml(c,"dia",s,Vector2(w*.5 if N else 24,302),20,w-48,Color("ffe8c0") if N else Color.WHITE,19,0 if N else -1)
	hot.append(["_salta",Rect2(w-84,2,80,20)]);T.s(c,"mini","SALTAR »",Vector2(w-12,16),8,Color("ffd8a0"),1)
	if u>str(q[1]).length() and tick%30<18:T.star8(c,Vector2(w-16,346),5,Color("ffe070"))
	if u>str(q[1]).length()*4+150:_p_escena("")
func _toca_escena()->void:_p_escena("")
func _p_escena(i:String)->void:
	if i=="_salta" and press.y<30. and G.used_touch:_salta();return
	var q:String=ce.L[ce.i][1]
	if (t-ce.t0)*1.1<q.length():ce.t0=t-q.length();return
	ce.i+=1
	if ce.i>=ce.L.size():ce.i=ce.L.size()-1;_salta()
	else:_voz()
# ---------- galeria
var gal:="fran"
const MUS:=[["menu","Alquiler y castigo"],["plaza","Doce kilómetros"],["avenida","Modernismo Funk"],["parque","Swing del quiosco"],["vieja","Murallas"],["puerto","Blues del estibador"],["paseo","Casa Levante"],["real","Ska del Real"],["comercial","Neón y saldo"],["calles","Rastro"],["teteria","Hierbabuena"],["azotea","Don Evaristo"],["seleccion","¿Tú quién eres?"],["online","Larga distancia"],["creditos","Los culpables"]]
func _d_galeria(c:Node2D)->void:
	var w:=W();tit(c,"GALERÍA","%d DE %d FINALES"%[G.sv.galeria.size(),G.roster().size()]);var TB:=["FICHAS","MÚSICA"]
	for i in 2:btn(c,"g%d"%i,Rect2(14+i*112,38,104,22),TB[i],16,0,Color("6a2038") if tab==i else Color("2a1840"))
	btn(c,"volver",Rect2(14,330,100,22),"VOLVER")
	if tab==1:
		for i in MUS.size():btn(c,"m:"+MUS[i][0],Rect2(24+(i%2)*(w*.5-14),68+(i/2)*31,w*.5-40,25),MUS[i][1],16,-1,Color("0c5a54") if Snd.now==MUS[i][0] else Color("2a1840"))
		return
	var R:=G.roster()
	for i in R.size():var r:=Rect2(16+(i%3)*50,70+(i/3)*50,44,42);hot.append(["f:"+R[i],r]);c.draw_rect(r.grow(2),Color("ffe070") if sel=="f:"+R[i] else(Color("e04050") if gal==R[i] else Color("0c0616")));car(c,R[i],r)
	if sel.begins_with("f:"):gal=sel.substr(2)
	var F:=Data.get_f(gal);ret(c,gal,0,2,Vector2(w-4,362),-1,1.1);T.s(c,"tit",F.p.name,Vector2(180,84),17,Color("ffe070"),-1,1);T.s(c,"txt",F.p.nick,Vector2(180,102),16,Color.WHITE,-1,1);T.ml(c,"dia",Story.BIO[gal],Vector2(180,124),20,w-420,Color("f0e0ff"),16);T.s(c,"mini","RIVAL: "+Data.get_f(Story.H[gal].rival).p.name,Vector2(180,206),8,Color("ff9060"),-1,1);var g:bool=gal in G.sv.galeria
	btn(c,"verini",Rect2(180,218,170,24),"VER SU HISTORIA");btn(c,"verfin",Rect2(180,248,170,24),"VER SU FINAL" if g else "FINAL BLOQUEADO");if g:T.s(c,"mini","TERMINADO EN "+DIF[int(G.sv.arc.get(gal,1))-1],Vector2(180,286),8,Color("60ffc0"),-1,1)
func _p_galeria(i:String)->void:
	if i in["g0","g1"]:tab=int(i.right(1))
	elif i=="volver":tab=0;atras()
	elif i.begins_with("m:"):Snd.music(i.substr(2),.2)
	elif i.begins_with("f:"):gal=i.substr(2)
	elif i=="verini" or i=="verfin":
		if i=="verfin" and not gal in G.sv.galeria:aviso("Termina el arcade con este personaje");return
		arc={id=gal,row=0};escena(Story.H[gal].ini if i=="verini" else Story.H[gal].fin,Story.ESC[gal],func():arc={};ir("galeria","f:"+gal))
# ---------- creditos
const CR:=["#MELILLA A GUANTAZOS","","#LOS CINCO","Fran · Joserra · Nacho · José Polisia · Joaquín","","#LOS VECINOS","Mimoun · Habiba · El Joni · Issa · Samuel · Vijay","","#EL QUE COBRA","Don Evaristo","","#MOTOR","Hecho con Godot Engine, de licencia MIT","","#TIPOGRAFÍAS","Press Start 2P, Silkscreen,","Bungee y Jersey 10, de licencia OFL","","#MÚSICA, EFECTOS Y DIBUJOS","Originales de este juego","","#VOCES","Sintetizadas. Ningún actor ha sufrido.","","#AGRADECIMIENTOS","A la hierbabuena","A quien sí paga la comunidad","A la señora del tercero, por no llamar a nadie","","#AVISO","Personajes e historias son ficción y se cuentan con cariño.","Ningún casero real ha bajado el alquiler durante el desarrollo.","","","#¿OTRO TÉ?"]
func _d_creditos(c:Node2D)->void:
	_oscuro(c,.68);var y:=370.-t*.55
	for l in CR:
		var h:bool=l.begins_with("#")
		if y>-20 and y<385:T.s(c,"tit" if h else "dia",l.trim_prefix("#"),Vector2(W()*.5,y),18 if h else 20,Color("ffe070") if h else Color.WHITE,0,1)
		y+=24
	for i in 11:var x:=fmod(i*96.+t*.9,1056.)-60.;if x<W():car(c,Data.IDS[i],Rect2(x,326,34,32))
	if y<150:ir("titulo")
func _toca_creditos()->void:ir("menu","creditos")
func _p_creditos(_i:String)->void:ir("menu","creditos")
# ---------- capturas de prueba
func _debug()->void:
	pk={modo="versus",ids=["fran","vijay"],row=[0,0],ok=[false,false],jvj=false,cvc=false};esc={a="habiba",b="mimoun",ra=0,rb=0,stage="calles"};res={win=0,w=[2,1],pts=[48200,300],hp=[430,0],sm=[0,0],maxc=[9,3],frames=4001};var s:String=G.arg.scr
	for q in s.split(","):
		var z:=q.split(":");match z[0]:
			"elige":pk.ids=["issa","jose"];_elige(z[1] if z.size()>1 else "arcade")
			"escenario":ir(z[0],"e:paseo");fondo("paseo")
			"mapa":arc={on=true,id="fran",row=0,L=Story.arcade("fran",3),i=3,pts=45210,sub=0,cont=0,t=9000};_mapa()
			"escena":arc={id="habiba",row=0};escena(Story.H.habiba.fin,"calles",func():pass)
			"puntos":arc={on=true,id="nacho",row=0,pts=182000,t=20000,cont=1,rec=true,nuevo=true,casero=true};ir("puntos")
			"continua":arc={on=true,id="joserra",row=0,pts=1};ir("continua");fondo("puerto")
			"teclado":on.teclado("CÓDIGO DE LA SALA","AB7",6,Net.ABC,func(_x):pass)
			"sala":Net.host();Net.P=[Net.yo(),Net.yo()];Net.P[1].name="BETO";Net.P[1].id="samuel";Net.P[1].ok=true;Net.mics={Net.P[1].pid:true};ir("sala")
			"cola":on.cm="igualada";on.ct=Time.get_ticks_msec()-9000;ir("cola")
			"perfil":G.sv.stats={w=12,l=5,d=0};G.sv.rp=1213;G.sv.hist=[["","BETO","joni",true,16,""],["","CARLA","issa",false,-14,""],["","DAVID","fran",true,18,"abandono"]];ir("perfil")
			_:ir(z[0]);if z[0] in["fin","vs"]:fondo("calles")
		if z.size()>1 and z[0]=="galeria":tab=int(z[1])
		for i in int(G.arg.get("esp","110")): # solo capturas, con --fixed-fps: se dibujan los ultimos cuadros
			RenderingServer.render_loop_enabled=i>int(G.arg.get("esp","110"))-6;await get_tree().physics_frame
		await RenderingServer.frame_post_draw;get_viewport().get_texture().get_image().save_png("%s_%s.png"%[G.arg.shots,q.replace(":","_")])
	get_tree().quit()
# robot de pruebas: recorre el arcade entero sin manos (--robot=id --scr no usado)
var rl:=""
func _robot()->void:
	if rl!=scr+str(arc.get("i","")):rl=scr+str(arc.get("i",""));print("ROBOT ",scr," ",arc.get("i","-")," ",esc.get("b",""))
	if scr=="pelea" and fight and str(fight.o.ctl[0])=="p0":fight.o.ctl[0]="ai:5";fight.ai[0]=AI.new(fight.o.a,5,tick);fight.sim.s[Sim.GN+Sim.PN+Sim.HP]=mini(400,fight.sim.s[Sim.GN+Sim.PN+Sim.HP])
	if t%12!=6:return
	match scr:
		"intro","titulo":atras() if scr=="intro" else pulsa("x")
		"menu":pk.ids=[G.arg.robot,"jose"];G.sv.main=G.arg.robot;pulsa("arcade" if not G.arg.has("hecho") else "")
		"elige":if not pk.ok[0]:pulsa("c:"+str(G.arg.robot))
		"escena":pulsa("")
		"vs","mapa":pulsa("va")
		"fin":pulsa("sig")
		"continua":pulsa("si")
		"puntos":pulsa("sig")
		"creditos":print("ROBOT OK casero=",G.sv.casero," galeria=",G.sv.galeria," mejor=",G.sv.best);get_tree().quit()
# toques de prueba: --toques=x:y:cuadros;... en coordenadas de 640x360
func _toques()->void:
	for q in str(G.arg.toques).split(";"):
		var z:=q.split(":")
		for i in int(z[2]):await get_tree().physics_frame
		var k:=Vector2(get_window().size)/get_viewport().get_visible_rect().size
		for on_ in[true,false]:
			var e:=InputEventScreenTouch.new();e.index=0;e.position=Vector2(float(z[0]),float(z[1])+oy)*k;e.pressed=on_;Input.parse_input_event(e)
			if on_ and fight:await get_tree().physics_frame;await get_tree().physics_frame;print("  mandos=",G.touch)
			for i in(int(z[3]) if z.size()>3 else 3):await get_tree().physics_frame
		print("TOQUE ",z[0],",",z[1]," -> ",scr," sel=",sel," pj=",fight.sim.s[Sim.GN+Sim.X] if fight else "-"," mv=",fight.sim.s[Sim.GN+Sim.MV] if fight else "-"," pausa=",fight.paused if fight else "-")
	get_tree().quit()
