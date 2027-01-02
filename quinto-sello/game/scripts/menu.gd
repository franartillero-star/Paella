class_name Menu extends Control
## Todos los menus: se dibujan y se pulsan igual con dedo, teclado o mando
var j:Node;var pag:="";var arg_:="";var W:=[];var sel:="";var pb:=65535;var n:=0;var cor:=[];var pest:=0;var scr:=0.;var scm:=0.;var arr:=false;var ay:=0.;var am:=0.;var fic:=0;var slot:=1;var cod:="";var conf:="";var nuevo:={};var mz:=2.;var mof:=Vector2.ZERO;var nom_:="";var res:={};var ntab:=0;var dy:=0.;var ttl:Texture2D=null
const PES:=["MOCHILA","MAPA","DIARIO","PANDILLA","AJUSTES","MÁS"]
func _ready()->void:set_anchors_preset(PRESET_FULL_RECT);mouse_filter=MOUSE_FILTER_IGNORE
func abierto()->bool:return pag!=""
func abre(p:String,a:="")->void:
	if pag=="gramola" and p!=pag:_calla_gra()
	if pag=="estudio" and p!=pag:j.estu.cierra()
	pag=p;arg_=a;pb=65535;n=0;sel="";scr=0.;conf="";fic=0
	if p=="mapa":pag="mochila";pest=1
	elif p=="mochila":pest=0
	if pag=="mochila":Snd.sfx("abre")
	mof=Vector2.ZERO;j.cambia_ocu()
func cierra()->void:
	if pag=="gramola":_calla_gra()
	pag="";W=[];Snd.sfx("cierra");j.cambia_ocu()
func atras()->void:
	if conf!="":conf="";return
	match pag:
		"titulo":conf="¿Salir del juego?"
		"principal":abre("titulo")
		"ranuras","linea","marcas","opciones","creditos":
			if pag=="opciones" and j.jugando:abre("mochila");pest=4
			elif pag=="creditos" and j.jugando:cierra();j.musica()
			else:abre("principal")
		"elige":abre("ranuras" if nuevo.get("tipo","")=="solo" else("marcas" if nuevo.get("tipo","")=="des" else "linea"))
		"teclas","nombre":abre("linea")
		"album","ropa","sabe","informe","foto","reto":
			if pag=="album" and j.mas.so_.size()>0:j.mas.so_=[]
			else:j.mas.vuelve()
		"sala":conf="¿Salir de la sala?"
		"mochila","tienda","coa","cartel":cierra()
		"mejora":j.m.est.pmej=int(j.m.est.pmej);Snd.sfx("no",-8.)
		"mandos":j.mando.ed=false;abre("opciones")
		"gramola":vuelve_()
		"estudio":
			if j.estu.q!="":j.estu.sale()
			else:vuelve_()
func vuelve_()->void: ## a Ajustes, vengas de donde vengas
	if j.jugando:abre("mochila");pest=4
	else:abre("opciones")
## ---------------------------------------------------------------- piezas
func b(id:String,r:Rect2,t:String,cb:Callable,act:=true,co:=Color("44516e"),ic:="",z:=0)->void:
	W.append([id,r,cb,act]);var s:=sel==id;var c:=co if act else Color("2b2e37");
	if s:T.caja(self,r.grow(1.6),Color(1,.82,.35,.30+.12*sin(n*.12)),Color.TRANSPARENT,7.,5.)
	T.caja(self,r,c.lightened(.16) if s else c,T.ORO if s else Color(c.lightened(.35),.9),5.,2.);T.brillo(self,r.grow(-1.5),.14)
	var x:=0.
	if ic!="":T.ico(self,ic,Vector2(r.position.x+13,r.get_center().y),18.,Color.WHITE if act else Color(.4,.4,.5));x=8.
	var m:=Color.WHITE if act else Color("7c7894");T.s(self,t,Vector2(r.get_center().x+x,r.get_center().y+4+z),m,0)
func fondo(k:=.86)->void:draw_rect(Rect2(Vector2.ZERO,size),Color(0.055,0.071,0.108,k))
func titulo(t:String)->void:
	draw_rect(Rect2(0,0,size.x,19),Color(0.070,0.089,0.135,.92));draw_rect(Rect2(0,19,size.x,.75),T.ORO);T.h(self,t,Vector2(size.x*.5,14),T.ORO,0,11.);for k in[-1,1]:T.rombo(self,Vector2(size.x*.5+k*(T.B.get_string_size(t,0,-1,11).x*.5+10),10),2.6,T.TUR)
	W.append(["atras",Rect2(0,0,38,20),atras,true]);var q:=PackedVector2Array([Vector2(8,9),Vector2(15,4),Vector2(15,14)]);draw_colored_polygon(q,T.CRE if sel!="atras" else T.ORO);draw_rect(Rect2(15,7,8,5),T.CRE if sel!="atras" else T.ORO)
func cara(h:String,q:Vector2,s:=48.,fr:=0)->void:
	var co:Color=Dat.H[h].col if Dat.H.has(h) else Color("3c8c84");T.caja(self,Rect2(q,Vector2(s,s)),co.darkened(.42),T.ORO,4.,2.);draw_circle(q+Vector2(s,s)*.5,s*.40,Color(co,.45));T.cara(self,h,q+Vector2(1,1),s-2.,fr)
func muneco(h:String,q:Vector2,an:="idl",z:=.75,m:=Color.WHITE)->void: ## figura entera; q = pies
	if fig==null:fig=Figurin.new();add_child(fig)
	draw_circle_arc_(q,13.*z);draw_texture_rect_region(fig.pide(h,an),Rect2(q-Vector2(26,56)*z,Vector2(52,65)*z),fig.cua(h),m)
var fig:Figurin=null
func draw_circle_arc_(q:Vector2,r:float)->void:draw_set_transform(q,0.,Vector2(1.,.4));draw_circle(Vector2.ZERO,r,Color(0.015,0.024,0.045,.38));draw_set_transform(Vector2.ZERO)
## ---------------------------------------------------------------- entrada
func toca(e:InputEvent)->void:
	if pag=="foto" and j.mas.fo and j.mas.fo.tx==null and(e is InputEventScreenDrag or _en(e.position)==null or not e.pressed):
		if j.mas.fo.toca(e):am=99.;return
	if e is InputEventScreenTouch:
		if e.pressed:
			arr=true;ay=e.position.y;am=0.;var h0=_en(e.position)
			if h0!=null:sel=h0[0]
		else:
			arr=false
			if am<7.:
				var h=_en(e.position)
				if h!=null and n>6:sel=h[0];_pulsa(h)
				elif pag=="cartel" and n>10 or pag=="creditos" and n>90:atras()
	elif e is InputEventScreenDrag:
		am+=e.relative.length()
		if pag=="mochila" and pest==1:mof-=e.relative
		elif pag!="mandos":scr=clampf(scr-e.relative.y,0.,maxf(0.,scm))
func _en(p:Vector2):
	for i in range(W.size()-1,-1,-1):if (W[i][1] as Rect2).grow(2).has_point(p):return W[i]
	return null
func _pulsa(w:Array)->void:
	if not w[3]:Snd.sfx("no",-6.);return
	Snd.sfx("menu",-3.);(w[2] as Callable).call()
func _physics_process(_d:float)->void:
	queue_redraw()
	if pag=="" or j.mando.ed:return
	n+=1;var bi:=G.bits();var p:=bi&~pb;pb=bi
	if W.is_empty():return
	var i:=-1
	for k in W.size():if W[k][0]==sel:i=k
	if p&15:
		if i<0:sel=_prim()
		else:
			var o:Vector2=(W[i][1] as Rect2).get_center();var u:Vector2=[Vector2.UP,Vector2.DOWN,Vector2.LEFT,Vector2.RIGHT][0 if p&1 else(1 if p&2 else(2 if p&4 else 3))];var L:=1e9;var m:=-1
			for k in W.size():
				if k==i:continue
				var q:Vector2=(W[k][1] as Rect2).get_center()-o;var a:=q.dot(u)
				if a>3.:var d:=a+absf(q.dot(u.orthogonal()))*2.4;if d<L:L=d;m=k
			if m>=0:sel=W[m][0];Snd.sfx("menu",-8.,1.2)
			elif scm>0. and p&3:scr=clampf(scr+(24. if p&2 else -24.),0.,scm)
	if p&G.ATQ and n>8:
		if i>=0:_pulsa(W[i])
		elif pag in["titulo","cartel"] or pag=="creditos" and n>90:_pulsa(W[0])
		else:sel=_prim()
	if p&G.ESQ and n>8 or p&G.MEN and n>8:atras()
	elif p&G.MAP and n>8 and pag=="mochila":cierra()
	if pag=="mochila" and p&(G.REL|G.ANT):pest=wrapi(pest+(1 if p&G.REL else -1),0,6);sel="";scr=0.;conf=""
	if pag=="mochila" and pest==1 and G.eje().length()>.3 and j.m.map.ciudad:mof+=G.eje()*4.
func _prim()->String:
	for w in W:if w[0]!="atras" and w[3]:return w[0]
	return W[0][0] if W.size()>0 else ""
func _draw()->void:
	W=[]
	if pag=="":return
	scm=0.;if has_method("p_"+pag):call("p_"+pag)
	else:j.mas.call("p_"+pag,self)
	if conf!="":
		W=[];draw_rect(Rect2(Vector2.ZERO,size),Color(0,0,0,.6));var r:=Rect2(size.x*.5-105,size.y*.5-34,210,68);T.marco(self,r);T.ml(self,conf,Vector2(size.x*.5,r.position.y+18),190,T.CRE,0)
		b("si",Rect2(size.x*.5-90,r.end.y-28,80,20),"SÍ",_conf_si,true,Color("7c2c40"));b("no",Rect2(size.x*.5+10,r.end.y-28,80,20),"NO",func():conf="",true,Color("2c6048"))
		if sel!="si" and sel!="no":sel="no"
func _conf_si()->void:
	var c:=conf;conf=""
	if c.begins_with("¿Salir del juego"):get_tree().quit()
	elif c.begins_with("¿Salir de la sala"):Net.leave("",true);abre("linea")
	elif c.begins_with("¿Volver al título"):j.al_titulo()
	elif c.begins_with("¿Empezar otra vuelta"):j.otra_vuelta(slot)
	elif c.begins_with("¿Borrar"):G.borra("partida%d"%slot);j.lee_ranuras()
	elif c.begins_with("¿Empezar de nuevo"):G.borra("pareja");j.lee_ranuras();_elige({tipo="host",nueva=true})
## ================================================================ titulo
func _cielo()->void: ## detras esta la hoguera de verdad (Vista): solo se oscurecen los bordes
	if j.jugando:fondo();return
	var V:=size;var a:=Color(0.024,0.033,0.054,.62);var o:=Color(0.024,0.033,0.054,0.);draw_polygon(PackedVector2Array([Vector2.ZERO,Vector2(V.x,0),Vector2(V.x,V.y*.45),Vector2(0,V.y*.45)]),PackedColorArray([a,a,o,o]));draw_polygon(PackedVector2Array([Vector2(0,V.y*.72),Vector2(V.x,V.y*.72),V,Vector2(0,V.y)]),PackedColorArray([o,o,a,a]))
func logo(y:float,x:=-1.)->void:
	if ttl==null:ttl=load("res://gfx/logo.png")
	var s:=ttl.get_size()*(298./ttl.get_width())*lz_;draw_texture_rect(ttl,Rect2((size.x*.5 if x<0. else x)-s.x*.5,y,s.x,s.y),false)
var lz_:=1.
func p_titulo()->void:
	_cielo();lz_=.86;logo(size.y*.035+sin(n*.03)*1.)
	W.append(["ya",Rect2(Vector2.ZERO,size),func():abre("principal"),true])
	if n%50<34:T.s(self,"TOCA LA PANTALLA" if G.used_touch else "PULSA ATACAR",Vector2(size.x*.5,size.y*.95),T.CRE,0)
	T.s(self,"v"+G.VER,Vector2(size.x-3,10),Color(1,1,1,.5),1)
func p_principal()->void:
	_cielo();var X:=clampf(size.x*.23,92.,120.);var a:=Color(.02,.02,.05,.70);var o:=Color(.02,.02,.05,0.);draw_polygon(PackedVector2Array([Vector2.ZERO,Vector2(X*2.9,0),Vector2(X*2.3,size.y),Vector2(0,size.y)]),PackedColorArray([a,o,o,a]))
	lz_=.56;logo(6,X);var L:=[["ranuras","AVENTURA","marca"],["linea","JUNTOS, EN LÍNEA","flecha"],["reto","RETO DEL DÍA","anillo3"],["marcas","LA AZOTEA DEL TIEMPO","anillo5"],["opciones","AJUSTES","guantes"],["creditos","CRÉDITOS","carta"]]
	for i in L.size():
		var q:=Rect2(X-80,size.y-111+i*18.,160,16);b(L[i][0],q,L[i][1],func():abre(L[i][0]),true,Color("2b3751"),L[i][2])
	if sel=="":sel="ranuras"
func p_ranuras()->void:
	_cielo();fondo(.6);titulo("AVENTURA")
	for i in 3:
		var y:=26.+i*46;var r:=Rect2(size.x*.5-145,y,250,40);var e=j.ran[i];b("r%d"%i,r,"" if e else "PARTIDA NUEVA",_ranura.bind(i+1),true,Color("3a455e"))
		if e:
			cara(e.hero,r.position+Vector2(6,5),30.);T.s(self,Guion.NOM[e.hero],r.position+Vector2(44,14),T.ORO);T.s(self,"Cap. %d · %s"%[int(e.cap),Guion.CAP[int(e.cap)].capitalize()],r.position+Vector2(44,25),T.CRE,-1,false);T.s(self,j.reloj(float(e.t))+"   ♥ %d   ● %d"%[int(e.vmax)/2,int(e.duros)],r.position+Vector2(44,36),T.GRI,-1,false)
			for s in 5:T.ico(self,"sello%d"%(s+1),Vector2(r.end.x-14-(4-s)*13,r.position.y+10),13.,Color.WHITE if e.inv.has("sello%d"%(s+1)) else Color(0,0,0,.35))
			if e.fl.has("fin"):b("v%d"%i,Rect2(r.end.x-112,y+22,108,15),"%s VUELTA"%["SEGUNDA","TERCERA","OTRA"][clampi(int(e.vuel)-1,0,2)],func():slot=i+1;conf="¿Empezar otra vuelta con la partida %d? La historia empieza de nuevo. Armas, mejoras, ropa y duros se quedan. Y hay sorpresas."%(i+1),true,Color("7c5418"))
			if int(e.vuel)>1:T.s(self,"%dª vuelta"%int(e.vuel),r.position+Vector2(150,14),T.TUR)
			b("b%d"%i,Rect2(r.end.x+6,y+8,36,24),"FUERA",func():slot=i+1;conf="¿Borrar la partida %d? No hay vuelta atrás."%(i+1),true,Color("602c3c"))
	if sel=="":sel="r0"
func _ranura(i:int)->void:
	slot=i
	if j.ran[i-1]:j.continua(i)
	else:_elige({tipo="solo"})
func _elige(d:Dictionary)->void:nuevo=d;abre("elige");sel="fran"
func p_elige()->void:
	_cielo();fondo(.72);titulo("¿CON QUIÉN VAS?");var h:=sel if sel in Dat.HE else "fran";var w:=minf(60.,(size.x-20)/5.)
	for i in 5:
		var q:String=Dat.HE[i];var x:=size.x*.5+(i-2.5)*w;var r:=Rect2(x+2,24,w-4,58);W.append([q,r,func():
			if fic==i+1:_ok_elige(q)
			else:fic=i+1,true]);T.marco(self,r,Dat.H[q].col.darkened(.3 if q==h else .62),T.ORO if q==h else Color("717b95"));muneco(q,Vector2(x+w*.5,74),"idl",.9)
	var d:Dictionary=Dat.H[h];cara(h,Vector2(8,90),48.,2 if n%200>150 else 0);T.s(self,d.n+", "+d.k.to_lower(),Vector2(64,99),d.col.lightened(.35));T.ml(self,{fran="Impaciente, directo y con el botón de pensar roto. Pega como si le debieran dinero. Se lo deben.",jose="Lento, seco y grande. Policía fuera de servicio desde 2009. Si algo no se mueve, lo mueve él. Mañana.",joserra="Lleva toda la vida yéndose. Nadie esquiva mejor un golpe, una cuenta o una mudanza.",nacho="Va delante para que los demás vayan detrás. Avisa siempre. Nadie le hace caso nunca.",joaquin="Habla deprisa, corre deprisa y se arrepiente deprisa. Siempre llega el primero. Normalmente, a otro sitio."}[h],Vector2(64,111),size.x-74,T.CRE)
	T.s(self,"DON: "+d.don,Vector2(64,146),T.ORO);T.ml(self,d.txt,Vector2(64,157),size.x-150,T.GRI);b("ok_",Rect2(size.x-78,146,70,24),"¡VAMOS!",func():_ok_elige(h if sel=="ok_" and fic==0 else(Dat.HE[fic-1] if fic>0 else h)),true,Color("7c4020"))
	if sel=="ok_" and fic>0:pass
	elif sel in Dat.HE:fic=Dat.HE.find(sel)+1
func _ok_elige(q:String)->void:
	match nuevo.tipo:
		"solo":j.nueva(q,slot)
		"des":j.desafio(q)
		"host":nuevo.h=q;_abre_sala(q)
		"join":nuevo.h=q;cod=str(G.cfg.ult);abre("teclas")
## ================================================================ en linea
func p_linea()->void:
	_cielo();fondo(.72);titulo("JUNTOS, EN LÍNEA");var x:=size.x*.5-120;var e=j.par
	T.ml(self,"De dos a cinco móviles, la misma aventura y un micro para echaros la culpa. Uno abre la sala y pasa el código a los demás.",Vector2(size.x*.5,32),260,T.CRE,0)
	b("nom",Rect2(x,56,240,18),"NOMBRE: "+Net.nombre(),func():nom_=str(G.cfg.name);abre("nombre"),true,Color("3a455e"))
	b("ab",Rect2(x,79,240,18),"ABRIR SALA: AVENTURA NUEVA",func():
		if e:conf="¿Empezar de nuevo? Se borra la aventura en línea que tenéis guardada."
		else:_elige({tipo="host",nueva=true}),true,Color("44516e"))
	b("se",Rect2(x,102,240,18),"ABRIR SALA: SEGUIR (CAP. %d, %s)"%[int(e.cap),j.reloj(float(e.t))] if e else "ABRIR SALA: SEGUIR",func():_elige({tipo="host",nueva=false}),e!=null,Color("44516e"))
	b("de",Rect2(x,125,240,18),"ABRIR SALA: LA AZOTEA DEL TIEMPO",func():_elige({tipo="host",des=true}),true,Color("44516e"))
	b("un",Rect2(x,148,240,20),"TENGO UN CÓDIGO",func():_elige({tipo="join"}),true,Color("2c6048"))
	if sel=="":sel="ab"
const ABN:="ABCDEFGHIJKLMNÑOPQRSTUVWXYZ0123456789"
func _tecl(L:String,cb:Callable,y:float)->void:
	var c:=10 if size.x<390 else 13;var w:=minf(26.,(size.x-16)/c)
	for i in L.length():b("k"+L[i],Rect2(size.x*.5+(i%c-c*.5)*w+1,y+(i/c)*21,w-2,19),L[i],func():cb.call(L[i]),true,Color("3a455e"))
func p_teclas()->void:
	_cielo();fondo(.75);titulo("CÓDIGO DE LA SALA")
	for i in 6:var r:=Rect2(size.x*.5-75+i*25,28,22,24);T.marco(self,r,Color("19202f"),T.ORO if i==cod.length() else Color("7c6ca8"));T.s(self,cod[i] if i<cod.length() else "",r.get_center()+Vector2(0,4),Color.WHITE,0)
	_tecl(Net.ABC,func(x):if cod.length()<6:cod+=x,60)
	var y:=size.y-24.;b("pe",Rect2(8,y,70,19),"PEGAR",func():cod=Net.clean(DisplayServer.clipboard_get()).left(6),true,Color("44516e"));b("bo",Rect2(84,y,70,19),"BORRAR",func():cod=cod.left(-1),true,Color("602c3c"));b("en",Rect2(size.x-88,y,80,19),"ENTRAR",func():
		if Net.join(cod,str(nuevo.get("h","jose"))):abre("sala")
		else:j.avisa("No puedo abrir la conexión. ¿Tienes el wifi o los datos encendidos?"),cod.length()==6,Color("2c6048"))
func p_nombre()->void:
	_cielo();fondo(.75);titulo("TU NOMBRE");T.marco(self,Rect2(size.x*.5-70,26,140,22),Color("19202f"));T.s(self,nom_+("_" if n%40<24 else ""),Vector2(size.x*.5,41),Color.WHITE,0)
	_tecl(ABN,func(x):if nom_.length()<12:nom_+=x,54);var y:=size.y-24.;b("bo",Rect2(8,y,70,19),"BORRAR",func():nom_=nom_.left(-1),true,Color("602c3c"));b("en",Rect2(size.x-88,y,80,19),"VALE",func():G.cfg.name=nom_;G.save();abre("linea"),true,Color("2c6048"))
func _abre_sala(h:String)->void:
	var i:={t="des" if nuevo.get("des",false) else("nueva" if nuevo.nueva else "sigue"),cap=int(j.par.cap) if j.par and not nuevo.get("nueva",true) else 1}
	if Net.host(h,i):abre("sala")
	else:j.avisa("No puedo abrir la conexión. ¿Tienes el wifi o los datos encendidos?")
func p_sala()->void:
	_cielo();fondo(.75);titulo("SALA")
	if Net.role=="host":
		T.s(self,"CÓDIGO",Vector2(size.x*.5,34),T.GRI,0);T.s(self," ".join(Net.code.split("")),Vector2(size.x*.5,56),T.ORO,0,true,2);b("cp",Rect2(size.x-86,26,78,18),"COPIAR",func():DisplayServer.clipboard_set("¡Damos un rule! Mi sala en Las Crónicas del Quinto Sello: "+Net.code);j.avisa("Copiado. Pégalo en el chat."))
	T.s(self,{nueva="Aventura nueva",sigue="Seguimos en el capítulo %d"%int(Net.sala.get("cap",1)),des="La Azotea del Tiempo"}.get(Net.sala.get("t",""),Net.status),Vector2(size.x*.5,70),T.CRE,0)
	var w:=minf(72.,(size.x-14.)/5.)
	for i in Net.MAXJ:
		var r:=Rect2(size.x*.5-w*2.5+i*w+2,78,w-4,60);var mia:bool=i<Net.P.size() and int(Net.P[i].pid)==Net.pid;T.marco(self,r,Color("3a4462") if mia else Color("2b3347"),T.ORO if mia else Color("7c6ca8"))
		if i<Net.P.size():
			var p:Dictionary=Net.P[i];cara(p.h,Vector2(r.get_center().x-16,r.position.y+3),32.,2 if p.ok else 0);T.s(self,Net.nombre_de(int(p.pid)).left(10),Vector2(r.get_center().x,r.position.y+44),Dat.H[p.h].col.lightened(.4),0);T.s(self,"¡LISTO!" if p.ok else Dat.H[p.h].n,Vector2(r.get_center().x,r.position.y+54),Color("60e090") if p.ok else T.GRI,0,false)
			if Net.mics.get(int(p.pid),false):draw_circle(r.position+Vector2(6,7),3.,T.NOC);draw_circle(r.position+Vector2(6,7),2.2,Color("ff6050") if Voz.talking(int(p.pid)) else Color("60c0b0"))
		else:T.s(self,"…".substr(0,1) if int(n/25.)%2 else "·",r.get_center()+Vector2(0,3),T.GRI,0);T.s(self,"libre",Vector2(r.get_center().x,r.position.y+54),T.GRI,0,false)
	var y:=size.y-36.
	if Net.P.size()>=2:
		var yo:Dictionary=Net.P[Net.soy()];b("ot",Rect2(size.x*.5-128,y,80,22),"OTRO AMIGO",func():
			var h:String=yo.h
			for i in 5:
				h=Dat.HE[(Dat.HE.find(h)+1)%5];if not Net.P.any(func(p):return p.h==h):break
			Net.di(["pick",h]),not yo.ok and Net.P.size()<5)
		b("mi",Rect2(size.x*.5-42,y,84,22),"MICRO: "+("SÍ" if Voz.mic else "NO"),Voz.toggle,true,Color("2c6048") if Voz.mic else Color("44516e"));b("li",Rect2(size.x*.5+48,y,80,22),"¡VAMOS!" if not yo.ok else "ESPERA",func():Net.di(["ok",not yo.ok]),true,Color("7c4020"))
		T.s(self,"Empieza cuando estéis todos listos. Si alguien llega tarde, puede entrar a mitad.",Vector2(size.x*.5,size.y-5),T.GRI,0,false)
		if sel=="":sel="li"
	else:T.ml(self,"Funciona sin servidor propio: los móviles se buscan solos y luego hablan directamente entre ellos. Con wifi va mejor." if Net.role=="host" else Net.status,Vector2(size.x*.5,y+4),size.x-40,T.GRI,0)
## ================================================================ marcas y desafio
func p_marcas()->void:
	_cielo();fondo(.75);titulo("LA AZOTEA DEL TIEMPO");T.ml(self,"Oleadas sin fin en una azotea donde no pasa el tiempo. Cada cinco, un jefe. Cuentan la oleada y el reloj.",Vector2(size.x*.5,30),size.x-30,T.CRE,0);var L:Array=G.best.get("des",[]);var K:Array=G.best.get("hist",[])
	T.s(self,"MEJORES OLEADAS",Vector2(size.x*.27,60),T.ORO,0);T.s(self,"AVENTURA ACABADA",Vector2(size.x*.75,60),T.ORO,0)
	for i in 7:
		if i<L.size():var r:Array=L[i];T.s(self,"%d. %s"%[i+1,str(r[2]).left(17)],Vector2(12,74+i*11),T.CRE if i>0 else T.ORO,-1,false);T.s(self,"%d  %s"%[int(r[0]),j.reloj(float(r[1]))],Vector2(size.x*.5-8,74+i*11),T.CRE if i>0 else T.ORO,1,false)
		if i<K.size():var r:Array=K[i];T.s(self,"%d. %s"%[i+1,str(r[1]).left(14)],Vector2(size.x*.5+12,74+i*11),T.CRE if i>0 else T.ORO,-1,false);T.s(self,j.reloj(float(r[0])),Vector2(size.x-10,74+i*11),T.CRE if i>0 else T.ORO,1,false)
	if L.is_empty():T.s(self,"Nadie ha subido todavía.",Vector2(12,74),T.GRI,-1,false)
	if K.is_empty():T.s(self,"Todavía nadie.",Vector2(size.x*.5+12,74),T.GRI,-1,false)
	b("su",Rect2(size.x*.5-75,size.y-26,150,20),"SUBIR A LA AZOTEA",func():_elige({tipo="des"}),true,Color("7c4020"))
	if sel=="":sel="su"
func p_findes()->void:
	if res.has("ret"):_fin_reto();return
	fondo(.8);titulo("SE ACABÓ EL TIEMPO");T.s(self,"OLEADA %d"%int(res.get("ola",0)),Vector2(size.x*.5,58),T.ORO,0,true,2);T.s(self,j.reloj(float(res.get("t",0))),Vector2(size.x*.5,78),T.CRE,0)
	T.ml(self,"¡MARCA NUEVA! Puesto %d. Está ganso."%int(res.pu) if int(res.get("pu",99))<8 else ["Las rodillas han dicho basta antes que vosotros.","Está bien para ser martes.","Joserra dice que él ya se iba."][int(res.get("ola",0))%3],Vector2(size.x*.5,98),size.x-40,Color("80ffe0"),0)
	b("ot",Rect2(size.x*.5-125,size.y-40,120,22),"OTRA VEZ",func():j.des_otra(),Net.role!="cl",Color("7c4020"));b("fu",Rect2(size.x*.5+5,size.y-40,120,22),"AL TÍTULO",func():j.al_titulo(),true)
	if sel=="":sel="ot"
func _fin_reto()->void: ## acaba el reto del dia: medalla y sobres
	fondo(.8);titulo("RETO DEL DÍA");var me:=int(res.med);T.s(self,"%d OLEADAS EN %s"%[int(res.ola),j.reloj(float(res.t))],Vector2(size.x*.5,40),T.CRE,0)
	for i in 3:
		var on:=me>i;var k:=clampf((n-20.-i*16.)/12.,0.,1.) if on else 1.;var q:=Vector2(size.x*.5+(i-1)*66.,76.);var c:Color=Mas.COM[i];var r:=20.*(1.+.5*(1.-k));draw_circle(q,r+2.5,c.darkened(.45));draw_circle(q,r,c if on else c.darkened(.7));T.ico(self,"sello5" if on else "",q,26.);T.s(self,Mas.MED[i],q+Vector2(0,34),c if on else T.GRI,0)
		if on and n==32+i*16:Snd.sfx("tesoro")
	T.ml(self,["Casi. El casi no lleva medalla, pero se puede repetir.","Bronce. Con esto ya se puede presumir un poco.","Plata. Nacho dice que lo vio venir.","ORO. Que alguien avise al alcalde."][me],Vector2(size.x*.5,124),size.x-40,Color("80ffe0"),0);if int(res.sob)>0:T.s(self,"Ganáis %d sobre%s de cromos."%[int(res.sob),"" if int(res.sob)==1 else "s"],Vector2(size.x*.5,137),T.ORO,0)
	b("ot",Rect2(size.x*.5-125,size.y-30,120,20),"OTRA VEZ",func():j.mas._al_reto(),true,Color("7c4020"));b("fu",Rect2(size.x*.5+5,size.y-30,120,20),"AL TÍTULO",func():j.al_titulo(),true)
	if sel=="":sel="ot"
## ================================================================ ajustes
func p_opciones()->void:
	if j.jugando:fondo(.85)
	else:_cielo();fondo(.75)
	titulo("AJUSTES");_opc(26.)
func _bar(id:String,y:float,t:String,k:String)->void:
	var x:=size.x*.5;T.s(self,t,Vector2(x-140,y+11),T.CRE);var v:=float(G.cfg[k])
	b(id+"-",Rect2(x+2,y,20,15),"-",func():G.cfg[k]=clampf(v-.1,0,1.4 if k=="bs" else 1.);Snd.volumes();G.save());b(id+"+",Rect2(x+120,y,20,15),"+",func():G.cfg[k]=clampf(v+.1,.3 if k in["op"] else(.7 if k=="bs" else 0.),1.4 if k=="bs" else 1.);Snd.volumes();G.save())
	T.barra(self,Rect2(x+26,y+4,90,7),clampf(v/(1.4 if k=="bs" else 1.),0,1),T.ORO)
func _sw(id:String,r:Rect2,t:String,k:String)->void:b(id,r,t+(": SÍ" if G.cfg[k] else ": NO"),func():G.cfg[k]=not G.cfg[k];G.save(),true,Color("2c6048") if G.cfg[k] else Color("3b414e"))
var otab:=0
const OT:=["SONIDO","IMAGEN","JUEGO","VER BIEN","MANDOS"]
func _eli(id:String,y:float,t:String,k:String,O:Array,ex:Callable=func():pass)->void: ## una fila con opciones que van rotando
	var x:=size.x*.5;T.s(self,t,Vector2(x-140,y+11),T.CRE);var v:=int(G.cfg[k]);b(id,Rect2(x+2,y,138,15),"‹  "+str(O[clampi(v,0,O.size()-1)])+"  ›",func():
		var q:=(v+1)%O.size();G.cfg[k]=q if not G.cfg[k] is bool else q==1
		if k=="cal":G.cfg.cala=false
		G.save();ex.call(),true,[Color("3b414e"),Color("2c4a70"),Color("2c6048"),Color("7c4020")][clampi(v+(1 if O.size()==2 and v==1 else 0),0,3)])
static func _dal(c:Color)->Color: ## lo mismo que hace pantalla.gdshader, para la muestra de los ajustes
	if int(G.cfg.dal)==0:return c
	var l:=Vector3(17.8824*c.r+43.5161*c.g+4.11935*c.b,3.45565*c.r+27.1554*c.g+3.86714*c.b,.0299566*c.r+.184309*c.g+1.46709*c.b)
	match int(G.cfg.dal):
		1:l.y=.494207*l.x+1.24827*l.z
		2:l.x=2.02344*l.y-2.52581*l.z
		3:l.z=-.395913*l.x+.801109*l.y
	var e:=Vector3(c.r-(.0809444479*l.x-.130504409*l.y+.116721066*l.z),c.g-(-.0102485335*l.x+.0540193266*l.y-.113614708*l.z),c.b-(-.000365296938*l.x-.00412161469*l.y+.693511405*l.z))
	return Color(clampf(c.r+(.7*e.z if int(G.cfg.dal)==3 else 0.),0,1),clampf(c.g+.7*(e.x if int(G.cfg.dal)<3 else e.z)+(e.y if int(G.cfg.dal)<3 else 0.),0,1),clampf(c.b+(.7*e.x+e.z if int(G.cfg.dal)<3 else 0.),0,1))
func _opc(y:float)->void:
	var x:=size.x*.5;for i in 5:b("ot%d"%i,Rect2(x-140+i*56.4,y-2,54.4,15),OT[i],func():otab=i,true,Color("8a5a1c") if otab==i else Color("3a455e"))
	y+=20.;var SN:=["NO","SÍ"]
	match otab:
		0:_bar("mu",y,"Música","music");_bar("ef",y+18,"Efectos","sfx");_bar("vo",y+36,"Voces","voice");_bar("am",y+54,"Mar, calle y viento","amb");_eli("su",y+72,"Charlas por el camino","sub",SN);b("gra",Rect2(x-140,y+91,138,16),"LA GRAMOLA",func():abre("gramola"),true,Color("7c4020"),"");b("est",Rect2(x+2,y+91,138,16),"GRABAR VUESTRAS VOCES",func():abre("estudio"),true,Color("2c6048"),"")
		1:_eli("zo",y,"Cámara","zoom",["CERCA","NORMAL","LEJOS"]);_eli("ca",y+18,"Gráficos","cal",["LIGEROS","BUENOS","A TOPE","MÁXIMA"]);_eli("mi_",y+36,"Plano en pantalla","mini",SN);_eli("gi_",y+54,"Girar la cámara","gir",["SOLO CON SU BOTÓN","BOTÓN O CON EL DEDO","ELLA SOLA"]);_eli("sh",y+72,"Temblor en los golpes","shake",SN);_eli("fl",y+90,"Destellos","flash",SN);_eli("ci",y+108,"Escenas de cine","cine",SN)
		2:_eli("di",y,"Dificultad","dif",["PASEO","MELILLA","LEVANTE"]);_eli("cl",y+18,"Bichos por la calle","calle",["CASI NINGUNO","LOS JUSTOS","MUCHOS"]);_eli("co",y+36,"Correr sin pulsar nada","cor",SN);_eli("au",y+54,"Apuntar solo","auto",SN);_eli("fi",y+72,"Fiesta en la calle","fies",["LA DE LA FECHA","NINGUNA"]+Fiesta.NOM.values().map(func(x):return x.to_upper()),func():if j.m:j.m.refiesta());T.s(self,["Para disfrutar de la historia.","Como está pensado.","Para quien no se corta con el levante."][int(G.cfg.dif)],Vector2(x,y+104),T.GRI,0)
		3:
			_eli("le",y,"Tamaño de la letra","letra",["NORMAL","GRANDE","MUY GRANDE"]);_eli("da",y+18,"Colores","dal",["NORMALES","ROJO Y VERDE","ROJO FLOJO","AZUL Y AMARILLO"]);_eli("bo",y+36,"Frases al pelear","boca",["ABAJO Y PEQUEÑAS","NINGUNA"]);_eli("sh2",y+54,"Temblor en los golpes","shake",SN);_eli("fl2",y+72,"Destellos","flash",SN)
			T.gr();T.s(self,"Así se leerán las conversaciones.",Vector2(x,y+105),T.CRE,0);T.gr(false)
			for i in 5:draw_circle(Vector2(x-40+i*20,y+118),6.,_dal([Color("d84848"),Color("48a848"),Color("4878d8"),Color("e0a030"),Color("a050d0")][i]),true,-1.,true)
		4:_bar("op",y,"Brillo de los botones","op");_bar("bs",y+18,"Tamaño de los botones","bs");_eli("vi",y+36,"Vibración","vib",SN);b("mb",Rect2(x-140,y+58,138,17),"MOVER LOS BOTONES",func():j.mando.ed=true;abre("mandos"));b("rb",Rect2(x+2,y+58,138,17),"BOTONES DE FÁBRICA",func():G.cfg.pos={};G.cfg.bs=1.;G.cfg.op=.6;G.save();j.avisa("Botones en su sitio."))
func _calla_gra()->void:
	if j.jugando:Snd.music("");j.musica()
	else:Snd.music("titulo")
func p_gramola()->void:
	fondo(.94);titulo("LA GRAMOLA");var Y0:=46.;var Y1:=size.y-3.;var h:=24.;var L:=Dat.GRA;scm=maxf(0.,L.size()*h-(Y1-Y0));var x:=size.x*.5;var w:=minf(size.x-16.,330.);var x0:=x-w*.5
	T.s(self,"Toca una para oírla. Las que te gusten suenan más; las de FUERA, nunca.",Vector2(x,33),T.GRI,0,false)
	for i in L.size():
		var y:=Y0+i*h-scr;if y<Y0-h*.5 or y>Y1-h*.4:continue
		var g:Array=L[i];var v:=int(G.cfg.vot.get(g[0],0));var on:bool=Snd.now==g[0];var r:=Rect2(x0,y,w-108,h-2.)
		b("g"+g[0],r,"",func():Snd.music(g[0] if Snd.now!=g[0] else ""),true,Color("7c4020") if on else Color("2b3751"))
		var q:=Vector2(x0+11,y+h*.5-1.)
		if on:for k in 3:var a:=3.+3.5*absf(sin(n*.13+k*1.7));draw_rect(Rect2(q+Vector2(-4.+k*3.4,4.-a),Vector2(2.2,a)),T.ORO)
		else:draw_colored_polygon(PackedVector2Array([q+Vector2(-3,-4),q+Vector2(4,0),q+Vector2(-3,4)]),T.ORO if v>=0 else T.GRI)
		T.s(self,g[1],Vector2(x0+22,y+10.),T.CRE if v>=0 else T.GRI);T.s(self,g[2],Vector2(x0+22,y+19.),Color(.62,.66,.80) if v>=0 else Color(.4,.42,.5),-1,false)
		b("s"+g[0],Rect2(x0+w-105,y,52,h-2.),"ME GUSTA",_vota.bind(g[0],1),true,Color("2c6048") if v>0 else Color("2b3347"));b("n"+g[0],Rect2(x0+w-50,y,50,h-2.),"FUERA",_vota.bind(g[0],-1),true,Color("84303c") if v<0 else Color("2b3347"))
	if scm>0.:var hh:=(Y1-Y0);draw_rect(Rect2(size.x-4,Y0+hh*scr/(scm+hh),2,hh*hh/(scm+hh)),T.ORO)
	if sel=="":sel="g"+L[0][0]
func _vota(k:String,v:int)->void:
	if int(G.cfg.vot.get(k,0))==v:G.cfg.vot.erase(k)
	else:G.cfg.vot[k]=v
	G.save()
func p_estudio()->void:j.estu.dib(self)
func p_mandos()->void:
	fondo(.55);T.ml(self,"Arrastra cada botón y la palanca adonde te venga bien.",Vector2(size.x*.5,48),size.x*.6,T.CRE,0);b("hecho",Rect2(size.x*.5-40,size.y*.5-10,80,22),"HECHO",func():j.mando.ed=false;G.save();abre("opciones"),true,Color("2c6048"))
## ================================================================ mochila
func p_mochila()->void:
	fondo(.93);var w:=size.x/6.
	for i in 6:var r:=Rect2(i*w,0,w,17);W.append(["p%d"%i,r,func():pest=i;scr=0.;conf="",true]);T.caja(self,Rect2(r.position+Vector2(1,1),r.size+Vector2(-2,4)),Color("5f7099") if i==pest else Color("202737"),T.ORO if i==pest else Color(.4,.34,.6,.7),4.,0.);T.s(self,PES[i],Vector2(r.get_center().x,12.5),T.ORO if i==pest else(Color.WHITE if sel=="p%d"%i else T.GRI),0)
	draw_rect(Rect2(0,18,size.x,size.y),Color(0.058,0.075,0.117,.97));draw_rect(Rect2(0,17.5,size.x,.75),T.ORO);var e:Dictionary=j.m.est
	if pest==5:j.mas.tab(self)
	else:call(["_p_moch","_p_mapa","_p_diario","_p_pand","_p_sist"][pest],e)
	W.append(["cer",Rect2(size.x-20,size.y-18,20,18),cierra,true]);_x(Vector2(size.x-11,size.y-9),T.ORO if sel=="cer" else T.CRE)
func _x(o:Vector2,c:Color)->void:
	for k in[[5.,Color("0d1018")],[2.,c]]:
		draw_line(o-Vector2(5,5),o+Vector2(5,5),k[1],k[0]);draw_line(o+Vector2(-5,5),o+Vector2(5,-5),k[1],k[0])
func _celda(id:String,q:Vector2,ic:String,on:bool,m:bool,cb:Callable)->void:
	var r:=Rect2(q,Vector2(22,22));W.append([id,r,cb,true]);T.caja(self,r.grow(-.5),Color("7c4c20") if m else(Color("59698d") if sel==id else Color("2b3347")),T.ORO if sel==id or m else Color(.45,.38,.66,.6),4.,1.);T.brillo(self,r.grow(-2),.10)
	if on:T.ico(self,ic,r.get_center(),18.)
	else:T.s(self,"·",r.get_center()+Vector2(0,3),Color(1,1,1,.25),0)
func _p_moch(e:Dictionary)->void:
	var h:Heroe=j.m.yo;T.s(self,"OBJETOS",Vector2(8,30),T.ORO);var I:=["escopeta","garbancera","petardos","chancla","tirachinas","cana_p","farol","levante","poniente","torcida","bocata","termo","patinete"]
	for i in 11:var k:String=I[i];_celda(k,Vector2(8+(i%5)*25,34+(i/5)*25) if i<10 else Vector2(133,34),k,e.inv.has(k),e.obj==k,func():if e.inv.has(k):j.m.pide(["obj",k]);Snd.sfx("mision",-6.));if e.inv.has(k) and k in["bocata","termo","petardos"]:T.s(self,str(int(e.pet) if k=="petardos" else int(e.inv[k])),Vector2(8+(i%5)*25+21,34+(i/5)*25+21),Color.WHITE,1)
	T.s(self,"EQUIPO",Vector2(8,96),T.ORO)
	for q in[["espada","esp",4,0,0],["escudo","esc",3,4,0],["ropa","ropa",3,0,1],["anillo","anillo",6,0,2]]:
		for i in q[2]:
			var k:String="%s%d"%[q[0],i+1];_celda(k,Vector2(8+(i+q[3])*25,100+q[4]*25),k,e.inv.has(k),int(e.eq[q[1]])==i+1,func():
				if e.inv.has(k):j.m.pide(["eq",q[1],0 if int(e.eq[q[1]])==i+1 and q[1] in["anillo"] else i+1]);Snd.sfx("mision",-6.))
	var X:=minf(size.x*.5+34.,size.x-132.)
	for i in 6:var k:String=["sello1","sello2","sello3","sello4","sello5","foto"][i];_celda(k,Vector2(X+i*21.5,24),k,e.inv.has(k),false,func():pass)
	for i in 3:var k:String=["flotador","botas","guantes"][i];_celda(k,Vector2(X+i*25,50),k,e.inv.has(k),false,func():pass)
	T.s(self,"Cañas: %d"%(int(e.vmax)/2)+("½" if int(e.vmax)%2 else ""),Vector2(X+80,58),T.CRE,-1,false) if false else T.s(self,"Vida %d"%int(e.vmax),Vector2(X+80,58),T.CRE,-1,false);T.s(self,"Nervio %d"%int(e.nmax),Vector2(X+80,69),T.CRE,-1,false)
	var r:=Rect2(X-4,78,size.x-X-2,size.y-98);T.marco(self,r,Color("19202f"))
	if Dat.IT.has(sel) and e.inv.has(sel):T.s(self,Dat.IT[sel][0],r.position+Vector2(6,14),T.ORO) if T.w(Dat.IT[sel][0])<r.size.x-10 else T.ml(self,Dat.IT[sel][0],r.position+Vector2(6,14),r.size.x-10,T.ORO);T.ml(self,Dat.IT[sel][1],r.position+Vector2(6,27 if T.w(Dat.IT[sel][0])<r.size.x-10 else 38),r.size.x-12,T.CRE)
	elif Dat.IT.has(sel):T.s(self,"???",r.position+Vector2(6,14),T.GRI);T.ml(self,"Aquí falta algo. En Melilla siempre falta algo.",r.position+Vector2(6,27),r.size.x-12,T.GRI)
	else:muneco(h.h,Vector2(r.get_center().x,r.position.y+56),"idl",1.);T.s(self,Dat.H[h.h].n,Vector2(r.get_center().x,r.end.y-6),T.ORO,0)
func _p_mapa(e:Dictionary)->void:
	var m:Mundo=j.m;var R:=Rect2(4,21,size.x-8,size.y-40)
	if m.map.ciudad:
		draw_rect(R,Color("0c1838"));var t:=m.map.dibuja_mini();var gi:float=m.vis.gb;var c:=m.yo.p/16.+mof.rotated(-gi)/mz*.5;c.x=clampf(c.x,0,m.map.w);c.y=clampf(c.y,0,m.map.h);mof=((c-m.yo.p/16.)*mz*2.).rotated(gi)
		ro_=[];var P:=func(q:Vector2)->Vector2:return R.get_center()+((q-c)*mz).rotated(gi) ## orientado como la calle: lo que tienes arriba en la pantalla esta arriba en el mapa
		var tam:=Vector2(m.map.w,m.map.h);var cu:=PackedVector2Array([P.call(Vector2.ZERO),P.call(Vector2(tam.x,0)),P.call(tam),P.call(Vector2(0,tam.y))])
		for po in Geometry2D.intersect_polygons(cu,PackedVector2Array([R.position,Vector2(R.end.x,R.position.y),R.end,Vector2(R.position.x,R.end.y)])):
			var uv:=PackedVector2Array();for v in po:uv.append((c+(v-R.get_center()).rotated(-gi)/mz)/tam)
			if po.size()>2:draw_colored_polygon(po,Color.WHITE if m.map.id=="r" else Color(.8,.6,1.),uv,t)
		for z in e.zon:
			if not m.map.js.has("zc"):_zc(m.map)
			var q=m.map.js.zc.get(z);if q!=null and z!="mar":var o:Vector2=P.call(q);if R.has_point(o):T.s(self,(Dat.RN[z] if m.map.id=="r" else Dat.RA[z]).to_upper() if mz<.45 else "",o,Color(1,1,1,.85),0)
		for a in m.map.js.get("pos",[]): ## los sitios conocidos, con su nombre al acercarse
			var o:Vector2=P.call(Vector2(a[2],a[3])/16.);if not R.grow(-4).has_point(o):continue
			T.rombo(self,o,3.4,Color("0d1018"));T.rombo(self,o,2.3,Color("ffe9b0"))
			if mz>=.45:T.s(self,a[0],_rot(R,o,a[0]),Color(1,.95,.80),0)
		var S:Dictionary=m.map.js.sitios
		for k in S:
			var o:Vector2=P.call(Vector2(S[k][0],S[k][1]));if not R.grow(-5).has_point(o):continue
			var i:="sello5" if k.begins_with("d") else("" if not k.begins_with("coa") else "parada");if k.begins_with("coa") and k in e.par:draw_rect(Rect2(o-Vector2(5,5),Vector2(10,10)),Color("0d1018"));draw_rect(Rect2(o-Vector2(4,4),Vector2(8,8)),Color("38a0e0"));T.s(self,"B",o+Vector2(0,4),Color.WHITE,0,false)
			elif k.begins_with("carrillo"):draw_rect(Rect2(o-Vector2(3,3),Vector2(6,6)),Color("0d1018"));draw_rect(Rect2(o-Vector2(2,2),Vector2(4,4)),Color("ff9040"))
			elif i=="sello5" and e.sal.any(func(x):return str(x).begins_with(k+":")):draw_circle(o,4.,Color("0d1018"));draw_circle(o,3.,Color("e04060"))
		if m.map.id=="r":for k in Guion.LU.casas:var a:Array=Guion.LU.casas[k];var o:Vector2=P.call(Vector2(a[0]+1,a[1]+1));if R.has_point(o):draw_rect(Rect2(o-Vector2(3,3),Vector2(6,6)),Color("0d1018"));draw_rect(Rect2(o-Vector2(2,2),Vector2(4,4)),Color("ffe080"))
		if Net.role!="":for k in Guion.PAR:var a:Array=Guion.PAR[k];if a[0]==m.map.id and not e.fl.has(k):for dx in[-5.,5.]:var o:Vector2=P.call(Vector2(a[1]+4,a[2]))+Vector2(dx,0);if R.has_point(o):draw_rect(Rect2(o-Vector2(4,4),Vector2(8,8)),Color("0d1018"));draw_rect(Rect2(o-Vector2(3,3),Vector2(6,6)),Color("ffd050"))
		if m.jue:for a in m.jue.car: ## los juegos de la calle, el Faro y la 13
			var o:Vector2=P.call(a[2]/16.);if not R.grow(-4).has_point(o):continue
			T.rombo(self,o,5.,Color("0d1018"));T.rombo(self,o,3.8,Color("ffd040"));if mz>=.45 or a[0] in["faro","bus"]:var nj:String={moto="CARRERA",fut="FUTBITO",esc="ESCONDITE",faro="EL FARO",bus="LA 13"}[a[0]];T.s(self,nj,_rot(R,o,nj),Color("ffe48a"),0)
		var g:=Guion.meta()
		if g.size()>1 and g[1]!=null and n%30<22:
			var o:Vector2=P.call(g[1]/16.);var f:=R.grow(-7);var o2:=Vector2(clampf(o.x,f.position.x,f.end.x),clampf(o.y,f.position.y,f.end.y));T.ico(self,"marca",o2,16.)
		for w in m.ots:
			var q:Vector2=P.call(w.p/16.);if not R.grow(-5).has_point(q):continue
			T.flecha(self,q,_mira_a(w).rotated(gi),6.5,Dat.H[w.h].col);T.s(self,w.dat.n,q+Vector2(0,-8),w.dat.col.lightened(.4),0)
		var y:Vector2=P.call(m.yo.p/16.);var cu_:Color=Dat.H[m.yo.h].col.lightened(.3)
		if R.grow(-6).has_point(y): ## tu: una flecha que mira a donde miras, con lo que tienes delante aclarado
			var d:=_mira_a(m.yo).rotated(gi);T.cono(self,y,d,36.+2.*sin(n*.1),Color(1,.97,.80));T.flecha(self,y,d,11.5+.8*sin(n*.15),Color.WHITE);T.flecha(self,y+d*.4,d,7.,cu_,false)
		else: ## te has ido lejos con el mapa: por donde quedas
			var f2:=R.grow(-12);var o2:=Vector2(clampf(y.x,f2.position.x,f2.end.x),clampf(y.y,f2.position.y,f2.end.y));T.flecha(self,o2,(y-o2).normalized(),6.,cu_);T.s(self,"TÚ",o2-(y-o2).normalized()*9.+Vector2(0,3),Color.WHITE,0)
		draw_rect(R,T.ORO,false,1.);var cc:=R.position+Vector2(17,R.size.y-17);draw_circle(cc,12.,Color(0.055,0.071,0.108,.8));var no:=Vector2.UP.rotated(gi);draw_line(cc-no*9,cc+no*5,T.CRE,1.);T.s(self,"N",cc+no*9+Vector2(0,4),Color("ff6050"),0)
		b("z+",Rect2(R.end.x-24,R.position.y+4,20,18),"+",func():mz=minf(4.,mz*2.));b("z-",Rect2(R.end.x-24,R.position.y+25,20,18),"-",func():mz=maxf(.125,mz*.5));b("zy",Rect2(R.end.x-24,R.position.y+46,20,18),"TÚ",func():mof=Vector2.ZERO)
		T.s(self,"Flecha: tú. Rojo: mazmorras. Azul: COA. Naranja: carrillos. Amarillo: juegos.",Vector2(6,size.y-6),T.GRI,-1,false)
	elif m.map.js.has("salas"):
		var S:Dictionary=m.map.js.salas;var pl:bool=e.plano.has(m.map.id) or m.map.id in["casas","des"];var br:bool=e.bruj.has(m.map.id);var mx:=Vector2.ZERO
		for s in S:mx=mx.max(Vector2(int(S[s].x)/20+1,int(S[s].y)/12+1))
		var u:=minf(minf((R.size.x-10)/mx.x,34.),(R.size.y-22)/mx.y*1.6);var v:=u/1.6;var o:=R.get_center()-Vector2(mx.x*u,mx.y*v)*.5+Vector2(0,6);T.s(self,str(Dat.MA[m.map.id]),Vector2(size.x*.5,R.position.y+10),T.ORO,0)
		for s in S:
			var vis:bool=m.map.id+":"+s in e.sal
			if not vis and not pl:continue
			var r:=Rect2(o+Vector2(int(S[s].x)/20*u,int(S[s].y)/12*v)+Vector2(1,1),Vector2(u-2,v-2));draw_rect(r,Color("0d1018"));draw_rect(r.grow(-1),Color("6848b0") if vis else Color("353e52"))
			if s==m.sala:draw_rect(r.grow(-1),T.ORO,false,1.);var q:=((m.yo.p-Vector2(int(S[s].x),int(S[s].y))*16.)/Vector2(320,192)).clamp(Vector2(.12,.15),Vector2(.88,.85));q=r.position+q*r.size;var d:=_mira_a(m.yo);T.cono(self,q,d,13.,Color.WHITE);T.flecha(self,q,d,6.,Color.WHITE)
		for c in m.C:
			if br and c.t=="cofre" and c.s!=1 and S.has(c.sala):var r:=o+Vector2((int(S[c.sala].x)/20+.8)*u,(int(S[c.sala].y)/12+.3)*v);draw_rect(Rect2(r-Vector2(3,2),Vector2(6,4)),Color("ffc040"))
		if br:for x in m.map.js.ent:if x.t=="jefe" and not m.ab("J:%s:%s"%[m.map.id,x.k]):var r:=o+Vector2((int(S[x.s].x)/20+.5)*u,(int(S[x.s].y)/12+.5)*v);draw_circle(r,4.,Color("0d1018"));draw_circle(r,3.,Color("e83848"))
		for a in[Vector2(1,0),Vector2(0,1)]:for c in m.C:
			if c.t=="puerta" and c.s==0 and c.d.k in["k","j"] and m.map.id+":"+c.sala in e.sal:var r:=o+Vector2(c.p.x/320.*u,c.p.y/192.*v);draw_rect(Rect2(r-Vector2(1,2),Vector2(3,3)),Color("ff9040") if c.d.k=="k" else Color("ff4060"))
		var tt:=T.lines(("" if pl else "Sin plano: solo ves lo que has pisado. ")+("" if br else "Sin brújula: ni idea de los cofres."),size.x-34.);for i in tt.size():T.s(self,tt[i],Vector2(6,size.y-6-(tt.size()-1-i)*11),T.GRI,-1,false)
var ro_:=[]
func _rot(R:Rect2,o:Vector2,t:String)->Vector2: ## donde va el nombre de un sitio: encima, o debajo si no cabe, y sin salirse por los lados ni meterse en los botones
	var w:=T.w(t)*.5+2.;var q:=Vector2.ZERO
	for y in([o.y-6.,o.y+14.] if o.y>R.position.y+17. else [o.y+14.,o.y+26.]):
		q=Vector2(clampf(o.x,R.position.x+w,(R.end.x if y>R.position.y+78. else R.end.x-26.)-w),y);var r:=Rect2(q.x-w,y-9.,w*2.,11.)
		if y<R.end.y-1. and not ro_.any(func(x):return x.intersects(r)):ro_.append(r);return q
	return q
func _mira_a(h:Heroe)->Vector2:return h.f.normalized() if h.f.length()>.1 else Vector2.DOWN
func _zc(m:Mapa)->void: ## centro de cada zona, para poner su nombre
	var A:={}
	for y in range(0,m.h,6):
		for x in range(0,m.w,6):
			var r:=m.re(x,y)
			if r>0 and m.c(x,y)==0:
				var k:String=Dat.REG[r]
				if not A.has(k):A[k]=[0,0,0]
				A[k][0]+=x;A[k][1]+=y;A[k][2]+=1
	var o:={};for k in A:o[k]=Vector2(A[k][0]/A[k][2],A[k][1]/A[k][2])
	m.js.zc=o
func _p_diario(e:Dictionary)->void:
	var L:=["HISTORIA","RECADOS","DICCIONARIO"];for i in 3:b("d%d"%i,Rect2(6+i*(size.x-12)/3.,21,(size.x-12)/3.-3,15),L[i],func():ntab=i;scr=0.,true,Color("5f7099") if ntab==i else Color("2b3347"))
	dy=52.-scr;var Y0:=40.;var Y1:=size.y-18;var lin:=func(t:String,x:float,c:Color,bo:=false):
		for l in T.lines(t,size.x-x-14):
			if dy>Y0+8 and dy<Y1:T.s(self,l,Vector2(x,dy),c,-1,bo)
			dy+=11
	if ntab==0:
		lin.call("CAPÍTULO %d: %s"%[int(e.cap),Guion.CAP[int(e.cap)]],8,T.ORO,true);lin.call("Ahora: "+Guion.paso()[1],8,Color.WHITE);dy+=5
		for i in range(mini(int(e.pas),Guion.H.size()-1)-1,-1,-1):lin.call("✓ "+Guion.H[i][1] if false else "· "+Guion.H[i][1],8,T.GRI)
	elif ntab==1:
		if e.mis.is_empty():lin.call("Nadie os ha pedido nada todavía. Hablad con la gente: aquí todo el mundo necesita algo.",8,T.GRI)
		for i in e.mis:
			var q:Array=Guion.MIS[i];var h_:=int(e.mis[i].s)==2;lin.call(("HECHO · " if h_ else "")+q[0]+("" if h_ or q[3]<2 else "   %d de %d"%[mini(int(e.mis[i].n),q[3]),q[3]]),8,Color("60e090") if h_ else T.ORO,true);if not h_:lin.call(q[5],14,T.CRE)
			dy+=3
	else:
		for g in[["A","COSAS QUE SE DICEN AQUÍ (algunas también en otros sitios)"],["B","JERGA JOVEN (de aquí y de media España)"],["C","PALABRAS AMAZIGH Y DEL DARIYA (por revisar con hablantes)"],["D","LAS DE LA PANDILLA"]]:
			lin.call(g[1],8,T.ORO,true)
			for d in Guion.TX.dic:if d[0]==g[0]:lin.call(d[1]+": "+d[2],12,T.CRE)
			dy+=5
	scm=maxf(0.,dy+scr-Y1+6)
	if scm>0.:var h:=(Y1-Y0)*(Y1-Y0)/(Y1-Y0+scm);draw_rect(Rect2(size.x-6,Y0,2,Y1-Y0),Color("2b3347"));draw_rect(Rect2(size.x-6,Y0+(Y1-Y0-h)*scr/scm,2,h),T.ORO);W.append(["su",Rect2(size.x-22,Y0,18,24),func():scr=maxf(0.,scr-60),true]);W.append(["ba",Rect2(size.x-22,Y1-26,18,24),func():scr=minf(scm,scr+60),true])
func _p_pand(e:Dictionary)->void:
	var m:Mundo=j.m
	for i in 5:
		var h:String=Dat.HE[i];var r:=Rect2(6+(i%2)*(size.x-8)*.5,22+(i/2)*46,(size.x-16)*.5,42);var d:Dictionary=Dat.H[h];var on:bool=m.yo.h==h;var oh:=m.ots.filter(func(o):return o.h==h);var ot:bool=oh.size()>0
		b("h_"+h,r,"",_cambia.bind(h,on or ot),not ot,d.col.darkened(.55));cara(h,r.position+Vector2(5,5),32.,0);T.s(self,d.n+("  (tú)" if on else("  (%s)"%Net.nombre_de(oh[0].pid).capitalize().left(9) if ot else "")),r.position+Vector2(42,14),d.col.lightened(.4));T.s(self,d.k+" · "+d.don,r.position+Vector2(42,25),T.CRE,-1,false);T.s(self,"Fuerza %d  Vel. %d"%[int(d.atk*10),int(d.vel/10)],r.position+Vector2(42,36),T.GRI,-1,false)
	T.ml(self,Dat.H[sel.substr(2)].txt if sel.begins_with("h_") else "Elige quién va delante. Los demás os siguen y opinan.",Vector2(size.x*.5+6,126),size.x*.5-26,T.CRE)
func _cambia(h:String,no:bool)->void:
	if no:return
	j.m.pide(["act",h])
	if not j.m.manda():j.m._relevo(j.m.yo,h)
func _p_sist(_e:Dictionary)->void:
	if Net.role=="":_opc(24.)
	else:
		_opc(24.);b("mi",Rect2(size.x*.5-140,size.y-24,90,18),"MICRO: "+("SÍ" if Voz.mic else "NO"),Voz.toggle,true,Color("2c6048") if Voz.mic else Color("44516e"))
	if j.m.jue and j.m.jue.on!="":b("dj",Rect2(size.x*.5-46,size.y-46,184,18),"DEJAR ESTE JUEGO",func():j.m.pide(["deja"]);cierra(),true,Color("7c4020"))
	b("gu",Rect2(size.x*.5-46,size.y-24,86,18),"GUARDAR",func():j.guarda(true);j.avisa("Partida guardada."),j.est.mapa!="des");b("sa",Rect2(size.x*.5+44,size.y-24,94,18),"AL TÍTULO",func():conf="¿Volver al título? La partida se guarda.",true,Color("602c3c"))
## ================================================================ tienda, COA, cartel, derrota, creditos
func p_tienda()->void:
	fondo(.6);var k:String=str(j.m.ctx_o.d.k) if j.m.ctx_o is Cosa and j.m.ctx_o.t=="tienda" else arg_;arg_=k;var e:Dictionary=j.m.est;titulo("CARRILLO");T.s(self,"● %d duros"%int(e.duros),Vector2(size.x-8,13),T.CRE,1)
	T.ml(self,["Pipas no quedan. Milagros, alguno.","Aquí se fía a partir de los noventa años. Acompañado de los padres.","Tengo de todo. Y lo que no tengo, no lo necesitas, chatarra."][k.hash()%3],Vector2(size.x*.5,32),size.x-24,T.CRE,0);var I:=["bocata","termo","pet","mun"]+([k] if Guion.TU.has(k) else [])+["patinete"]
	for i in I.size():
		var q:String=I[i];var it:String=Guion.TI[q][1] if Guion.TI.has(q) else Guion.TU[k][0];var c:=Guion.precio(q);var ag:bool=Guion.TU.has(q) and e.fl.has("u_"+q);var nom:={caja="Caja de cañas",nervio1="Chute de nervio",petmax="Bolsa para petardos",pet="x"}.get(it,Dat.IT[it][0] if Dat.IT.has(it) else it) as String;var ok:bool=int(e.duros)>=c and not ag and(q!="pet" or e.inv.has("petardos"))
		var r:=Rect2(size.x*.5-135,50+i*25,270,23);b("t"+q,r,"",func():j.m.pide(["compra",q]),ok,Color("44516e"));T.ico(self,{caja="barril",nervio1="nervio",petmax="petardos"}.get(it,it),r.position+Vector2(16,12.5),21.);T.s(self,nom if q!="pet" else "Cinco petardos",r.position+Vector2(32,16),Color.WHITE if ok else T.GRI);T.s(self,"AGOTADO" if ag else "%d ●"%c,Vector2(r.end.x-8,r.position.y+16),T.ORO if ok else Color("a05060"),1)
	if sel=="":sel="tbocata"
func p_coa()->void:
	fondo(.7);titulo("PARADA DEL COA");var e:Dictionary=j.m.est;T.ml(self,"El 3 viene en dos minutos. El panel lleva diciéndolo desde el martes.",Vector2(size.x*.5,32),size.x-40,T.CRE,0);var i:=0;var aq:String=str(j.m.ctx_o.d.k) if j.m.ctx_o is Cosa and j.m.ctx_o.t=="parada" else ""
	if not aq in e.par and aq!="":j.m.pide(["parada",aq])
	for k in e.par:
		var r:=Rect2(8+(i%2)*(size.x-10)*.5,48+(i/2)*21,(size.x-22)*.5,18);var nm:=Guion.nom_coa(k)
		while T.w(nm)>r.size.x-10:nm=nm.left(-1)
		b("c"+k,r,nm,func():cierra();Snd.sfx("bus");j.m.pide(["coa",k]),k!=aq,Color("2c4c80"));i+=1
	if e.par.size()<2:T.s(self,"Solo conocéis esta parada. Dad un rule y buscad otra.",Vector2(size.x*.5,90),T.GRI,0)
func p_cartel()->void:
	W.append(["atras",Rect2(Vector2.ZERO,size),atras,true]);var L:=T.lines(arg_,220);var h:=L.size()*12+20.;var r:=Rect2(size.x*.5-122,size.y*.5-h*.5,244,h);T.marco(self,r,Color("5c3c20"),Color("d8a860"));for i in L.size():T.s(self,L[i],Vector2(size.x*.5,r.position.y+18+i*12),T.CRE,0)
func p_derrota()->void:
	draw_rect(Rect2(Vector2.ZERO,size),Color(.08,.0,.05,minf(.86,n*.02)));T.h(self,"HASTA AQUÍ HEMOS LLEGADO",Vector2(size.x*.5,48),Color("ff6070"),0,17.);muneco(j.m.yo.h,Vector2(size.x*.5,96),"cai",1.);T.ml(self,arg_,Vector2(size.x*.5,114),size.x-60,T.CRE,0)
	if n<50:return
	if Net.role=="cl":T.s(self,"Decide quien abrió la sala…",Vector2(size.x*.5,size.y-20),T.GRI,0);W.append(["x",Rect2(0,0,1,1),func():pass,true]);return
	b("re",Rect2(size.x*.5-125,size.y-34,120,22),"¡OTRA RONDA!",func():j.reintenta(),true,Color("7c4020"));b("sa",Rect2(size.x*.5+5,size.y-34,120,22),"AL TÍTULO",func():j.al_titulo(),true)
	if sel=="":sel="re"
const CRE_:=["LAS CRÓNICAS DEL QUINTO SELLO","","Una aventura original en Melilla","","PROTAGONISTAS","Fran · José Polisia · Joserra","Nacho · Joaquín","","CON","Mohamed, Karim, don Anselmo,","doña Remedios y su gato Interventor","","IDEA","Fran y la pandilla","","HISTORIA, GRÁFICOS, MÚSICA Y CÓDIGO","Hechos a medida para este juego","","MAPA","La planta de la ciudad sale de datos de","Overture Maps Foundation y de los","colaboradores de OpenStreetMap (ODbL).","Lo que pasa dentro es mentira. Casi todo.","","HABLA MELILLENSE","Con las expresiones de la pandilla.","Las voces amazigh y del dariya están","pendientes de revisar con hablantes.","","HERRAMIENTAS","Godot Engine · FluidSynth","Orquesta: MuseScore General (S. C. Collins,","F. Wen y otros; MIT y CC0, con cuerdas","de Versilian Studios)","Voces sintéticas: Kokoro (Apache 2.0)","Letras: Jersey 20 y Bungee (OFL)","","Los personajes son de broma.","La amistad, no.","","A los que faltan en la foto.","","","¡WEIO!"]
func p_creditos()->void:
	_cielo();fondo(.6);W.append(["atras",Rect2(Vector2.ZERO,size),func():if n>90:atras(),true])
	for i in CRE_.size():
		var y:=size.y+10+i*13-n*.36;if y>-10 and y<size.y+12:var l:String=CRE_[i];T.s(self,l,Vector2(size.x*.5,y),T.ORO if l==l.to_upper() else T.CRE,0)
	if n*.36>CRE_.size()*13+size.y:atras()
