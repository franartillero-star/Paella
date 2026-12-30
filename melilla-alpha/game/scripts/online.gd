extends Node
## Pantallas del juego en linea: sala con codigo, rival al azar, igualadas con puntos, perfil y ranking mundial
const RG:=[[0,"RECIÉN LLEGADO"],[900,"APRENDIZ DE COLLEJA"],[1050,"COLLEJERO"],[1200,"GUANTAZO DE BRONCE"],[1350,"GUANTAZO DE PLATA"],[1500,"GUANTAZO DE ORO"],[1700,"TERROR DEL PORTAL"],[1900,"DUEÑO DE LA AZOTEA"]]
var m;var kb:={};var cola:Sig=null;var cm:="";var ct:=0;var qt:=0;var qp:=0;var ofr:=0;var oft:=0;var rng:=[];var rgs:="";var err:="";var d:={};var yo_rev:=false;var el_rev:=false;var nota:="";var pts:=0;var cont:=0;var final:Roll=null;var ft:=0;var hj:=0;var ini_t:=0
const PAN:=["online","sala","cola","teclado","perfil","ranking"]
func _ready()->void:
	Net.changed.connect(_cambio);Net.closed.connect(_cerrado);Net.go.connect(_go);Net.aviso.connect(_aviso)
	if str(G.sv.curso)!="": ## se cerro el juego en plena igualada: cuenta como derrota
		_anota(false,str(G.sv.curso),"abandono",1000);G.sv.curso="";G.save()
	if G.arg.has("net"):_auto.call_deferred()
func rango(r:int)->String:
	var o:="";for x in RG:if r>=x[0]:o=x[1]
	return o
func servidor()->String:return str(G.arg.get("srv",G.cfg.srv if str(G.cfg.srv)!="" else G.SRV)).trim_suffix("/")
func entra(s:String)->void:
	if s in["online","sala","cola"]:Snd.music("online");m.fondo("")
	if s=="ranking":_pide()
# ---------- botones
func _d_online(c:Node2D)->void:
	var w:float=m.W();m.tit(c,"EN LÍNEA","%s · %d PUNTOS"%[rango(int(G.sv.rp)),int(G.sv.rp)]);var A:=[["n_azar","RIVAL AL AZAR","Amistoso contra quien esté buscando ahora."],["n_rank","IGUALADA","Con puntos. Si te vas a medias, pierdes."],["n_crea","CREAR SALA","Te damos un código para un amigo."],["n_entra","ENTRAR CON CÓDIGO","El que te han pasado."],["n_perfil","PERFIL","Tu nombre, tus victorias y lo otro."],["n_mundo","RANKING MUNDIAL","Los que no tienen vida social."]]
	var x:="";for i in 6:m.btn(c,A[i][0],Rect2(w*.5-250+(i%2)*256,56+(i/2)*44,244,32),A[i][1],16,0,Color("0c5a54") if i<2 else Color("2a1840"));if m.sel==A[i][0]:x=A[i][2]
	T.s(c,"dia",x,Vector2(w*.5,206),20,Color("ffe8c0"),0)
	T.ml(c,"dia","Se juega de móvil a móvil, sin pasar por nadie. Mejor con wifi: algunas redes de datos no dejan conectar entre sí.",Vector2(w*.5,236),20,w-80,Color("c0a8d8"),16,0)
	if err!="":T.ml(c,"dia",err,Vector2(w*.5,282),20,w-60,Color("ff9070"),16,0)
	m.btn(c,"n_atras",Rect2(20,326,110,24),"VOLVER")
func pulsa(id:String)->bool:
	if m.scr=="teclado":_tecla(id);return true
	if id.begins_with("nk_"):return true
	match id:
		"n_atras":atras()
		"n_azar":_busca("amistoso")
		"n_rank":_busca("igualada")
		"n_crea":
			err=""
			if Net.host():m.ir("sala")
			else:err="No he podido abrir la conexión. Comprueba que tienes wifi o datos."
		"n_entra":teclado("CÓDIGO DE LA SALA","",6,Net.ABC,func(t):err="";if Net.join(t):m.ir("sala") else:err="El código tiene 6 letras y números.";m.ir("online"))
		"n_perfil":m.ir("perfil")
		"n_mundo":m.ir("ranking")
		"n_nombre":teclado("TU NOMBRE",str(G.cfg.name),12,"ABCDEFGHIJKLMNÑOPQRSTUVWXYZ0123456789",func(t):G.cfg.name=t;G.save();m.ir("perfil"))
		"n_srv":teclado("DIRECCIÓN DEL SERVIDOR",str(G.cfg.srv),60,"abcdefghijklmnopqrstuvwxyz0123456789.:/-",func(t):G.cfg.srv=t;G.save();m.ir("ranking"))
		"n_pj":m.pk.merge({ids=["fran",""]},true);m._elige("online")
		"n_ok":if Net.P.size()==2:Net.di(["ok",not Net.P[Net.soy()].ok])
		"n_mic":Voz.toggle()
		"n_copia":DisplayServer.clipboard_set(Net.code);m.aviso("Código copiado")
		"n_wa":OS.shell_open("https://wa.me/?text="+("¿Un té o un guantazo? Abre Melilla a Guantazos, entra en EN LÍNEA > ENTRAR CON CÓDIGO y pon: "+Net.code).uri_encode())
		"n_lug","n_need","n_time":lr(id,1)
		"n_rev":if not yo_rev:yo_rev=true;Net.rev(["rev"]);_rev()
		"n_cam":Net.rev(["cambia"]);_a_sala()
		"n_sal":Net.leave("",true);m.ir("online")
		"n_rinde":m._sigue();_rinde()
		"n_no":m._sigue()
		"n_mas":m.ir("ranking")
		_:return false
	return true
func atras()->bool:
	match m.scr:
		"online":m.ir("menu","online")
		"sala":Net.leave("",true);m.ir("online")
		"cola":_para();Net.leave("",true);m.ir("online")
		"teclado":m.ir(kb.de)
		"perfil","ranking":m.ir("online")
		"elige":if m.pk.modo=="online":m.quien=0;m.ir("sala");return true
		_:
			if m.scr=="elige" or not m.scr in PAN:return false
	return m.scr!="elige"
func lr(id:String,k:int)->bool:
	if Net.role!="host" or Net.sala.is_empty():return id in["n_lug","n_need","n_time"]
	match id:
		"n_lug":var L:=["azar"]+StageV.IDS;Net.sala.stage=L[wrapi(L.find(Net.sala.stage)+k,0,L.size())]
		"n_need":Net.sala.need=wrapi(int(Net.sala.need)-1+k,0,3)+1
		"n_time":Net.sala.time=[30,60,99][wrapi([30,60,99].find(int(Net.sala.time))+k,0,3)]
		_:return false
	Net._lob();return true
# ---------- teclado propio (vale para dedo, mando y teclas)
func teclado(t:String,v:String,n:int,abc:String,ok:Callable)->void:kb={t=t,v=v,n=n,abc=abc,ok=ok,de=m.scr};m.ir("teclado","nk_0")
func _d_teclado(c:Node2D)->void:
	var w:float=m.W();m.tit(c,kb.t);T.panel(c,Rect2(w*.5-230,44,460,38),Color("0c0616"),Color("f0b040"));var z:=24 if kb.v.length()<22 else 12;T.s(c,"txt" if z==12 else "tit",str(kb.v)+("_" if m.tick%40<22 else " "),Vector2(w*.5,72),16 if z==12 else z,Color.WHITE,0);var n:int=kb.abc.length()
	for i in n:var r:=Rect2(w*.5-236+(i%10)*48,96+(i/10)*42,42,36);m.btn(c,"nk_%d"%i,r,"");T.s(c,"tit",kb.abc[i],r.get_center()+Vector2(0,7),18,Color.WHITE,0,1)
	m.btn(c,"nk_del",Rect2(w*.5-236,322,140,28),"BORRAR",16,0,Color("6a2038"));m.btn(c,"nk_ok",Rect2(w*.5+96,322,140,28),"LISTO",16,0,Color("0c6a60"));m.btn(c,"nk_no",Rect2(w*.5-70,322,140,28),"CANCELAR")
	if kb.n==12:m.btn(c,"nk_sp",Rect2(w*.5+148,264,90,30),"ESPACIO")
func _tecla(i:String)->void:
	match i:
		"nk_del":kb.v=str(kb.v).left(-1)
		"nk_ok":(kb.ok as Callable).call(str(kb.v).strip_edges())
		"nk_no":m.ir(kb.de)
		"nk_sp":if str(kb.v).length()<kb.n:kb.v+=" "
		_:if i.begins_with("nk_") and str(kb.v).length()<kb.n:kb.v+=kb.abc[int(i.substr(3))]
func _unhandled_key_input(e:InputEvent)->void:
	if m==null or m.scr!="teclado" or not e.pressed:return
	var u:=char(e.unicode) if e.unicode else ""
	if e.keycode==KEY_BACKSPACE:_tecla("nk_del")
	elif u!="" and kb.abc.contains(u):kb.v=(str(kb.v)+u).left(kb.n)
	elif u!="" and kb.abc.contains(u.to_upper()):kb.v=(str(kb.v)+u.to_upper()).left(kb.n)
	else:return
	get_viewport().set_input_as_handled()
# ---------- sala
func _d_sala(c:Node2D)->void:
	var w:float=m.W();var S:=Net.sala;var priv:bool=S.get("modo","privada")=="privada";m.tit(c,"SALA "+Net.code if priv else("IGUALADA" if S.modo=="igualada" else "AMISTOSO"),("CONEXIÓN %d ms"%Net.ping()) if Net.ping()>=0 else "")
	for p in 2:
		var x:float=0. if p==0 else w*.5;var r:=Rect2(x+(8 if p==0 else 4),40,w*.5-12,176)
		if p<Net.P.size():
			var J:Dictionary=Net.P[p];var a:Array=FView.COL[J.id];T.grad(c,r,Color(a[1]).darkened(.35),Color(a[0]),14);m.ret(c,J.id,J.row,2 if J.ok else 0,Vector2(r.position.x if p==0 else r.end.x,216),1 if p==0 else -1,.78);var al:=1 if p==0 else -1;var tx:=r.end.x-8 if p==0 else r.position.x+8
			T.s(c,"txt",J.name,Vector2(tx,60),16,Color.WHITE,al,1);T.s(c,"mini","%s · %d"%[rango(J.rp),J.rp],Vector2(tx,72),8,Color("ffe070"),al,1);T.s(c,"mini","%d GANADOS · %d PERDIDOS"%[J.w,J.l],Vector2(tx,84),8,Color("ffe8c0"),al,1);T.s(c,"mini",Data.get_f(J.id).p.name,Vector2(tx,208),8,Color.WHITE,al,1)
			if Net.mics.get(J.pid,false):T.s(c,"mini","● HABLANDO" if Voz.talking(J.pid) else "● MICRO",Vector2(tx,96),8,Color("60ffb0") if Voz.talking(J.pid) else Color("a0c0b0"),al,1)
			if J.ok:T.s(c,"tit","¡LISTO!",Vector2(tx,196),18,Color("60ffb0"),al,2)
		else:T.grad(c,r,Color("30204a"),Color("140a20"),14);T.ml(c,"dia",("Esperando a que alguien ponga el código…" if Net.role=="host" else Net.status) if priv else Net.status,Vector2(r.get_center().x,120),20,r.size.x-30,Color("d0b8e8"),17,0)
	if priv and Net.role=="host" and Net.P.size()<2:m.btn(c,"n_copia",Rect2(w*.5+20,158,120,24),"COPIAR");m.btn(c,"n_wa",Rect2(w*.5+148,158,w*.5-164,24),"WHATSAPP",16,0,Color("0c6a40"))
	if priv and not S.is_empty() and S.has("stage"):
		var L:=[["n_lug","LUGAR","AL AZAR" if S.stage=="azar" else str(StageV.NOM[S.stage])],["n_need","ASALTOS PARA GANAR",str(S.need)],["n_time","TIEMPO","%d s"%int(S.time)]]
		for i in 3:
			if Net.role=="host":m.fila(c,L[i][0],222+i*26,L[i][1],L[i][2])
			else:T.s(c,"txt","%s: %s"%[L[i][1],L[i][2]],Vector2(w*.5,240+i*24),16,Color("e0c8f0"),0)
	m.btn(c,"n_atras",Rect2(14,326,90,24),"SALIR");m.btn(c,"n_mic",Rect2(112,326,120,24),"MICRO: SÍ" if Voz.mic else "MICRO: NO",16,0,Color("0c6a40") if Voz.mic else Color("2a1840"));m.btn(c,"n_pj",Rect2(w-318,326,170,24),"CAMBIAR LUCHADOR")
	if Net.P.size()==2:m.btn(c,"n_ok",Rect2(w-140,326,126,24),"¡LISTO!" if not Net.P[Net.soy()].ok else "ESPERA…",16,0,Color("0c6a60"))
	if Voz.deny:T.s(c,"mini","EL MÓVIL NO HA DADO PERMISO PARA EL MICRO",Vector2(w*.5,318),8,Color("ff9070"),0,1)
func elegido()->void:
	G.sv.main=m.pk.ids[0];G.save();var r:int=m.pk.row[0];m.quien=0;m.ir("sala","n_ok");if Net.P.size()>Net.soy():Net.di(["pick",G.sv.main,r])
func _cambio()->void:pass
func _aviso(a:Array)->void:
	match a[0]:
		"llega":
			Snd.dice("conectado");Snd.sfx("ui_premio");hj=0
			if m.scr=="cola":m.ir("sala","n_ok")
			if Net.sala.get("modo","privada")!="privada":hj=Time.get_ticks_msec()+12000 ## en las busquedas se empieza solo
		"rev":el_rev=true;_rev()
		"cambia":if m.scr=="fin":m.aviso("El rival quiere cambiar de luchador");_a_sala()
		"rinde":_acaba(true,"rendicion")
func _cerrado(w:String)->void:
	if m.fight and m.scr=="pelea" and m.fight.roll and not m.fight.fin:
		if d.modo=="igualada" and m.fight.roll.f<600:nota="Partida anulada: se cortó nada más empezar.";G.sv.curso="";G.save();m._fuera();err=nota;m.ir("online");return
		_acaba(true,"abandono");err=w;return
	if m.scr in["fin","sala","vs","elige"] or m.scr=="cola":
		if m.scr=="cola" and cola!=null:return
		if m.scr=="fin":nota="El rival se ha ido.";return
		if m.scr in["elige"] and m.pk.modo!="online":return
		err=w;m.ir("online")
# ---------- combate
func _go(e:Dictionary)->void:
	d=e;yo_rev=false;el_rev=false;nota="";final=null;var q:Array=[];for p in e.P:q.append(Net.limpia(p))
	d.P=q;m.pk.modo="online";m.arc={};m.quien=0;var ig:bool=e.modo=="igualada"
	m.esc={a=q[0].id,b=q[1].id,ra=q[0].row,rb=q[1].row,seed=int(e.seed),stage=e.stage if e.stage in StageV.IDS else "plaza",need=clampi(int(e.need),1,3),time=clampi(int(e.time),30,99),modo={igualada="IGUALADA",amistoso="AMISTOSO"}.get(e.modo,"SALA "+Net.code),nom=[q[0].name,q[1].name],ctl=["p0","net"] if Net.soy()==0 else["net","p0"]}
	if ig:G.sv.curso=q[1-Net.soy()].name;G.save();_post("/inicio",{mid=d.mid,rival=q[1-Net.soy()].uid})
	m.after=func(r):_acaba(r.win==Net.soy() if Net.role!="" else r.win==d.yo,"")
	d.yo=Net.soy();m.ir("vs");ini_t=0
func _physics_process(_x:float)->void:
	if final and ft>0:ft-=1;final.late()
	if m==null:return
	if m.scr=="pelea" and m.fight and m.pk.get("modo","")=="online" and m.fight.roll==null and Net.playing and not m.fight.fin:
		var r:=Roll.new(Net.soy(),Net.ping());m.fight.roll=r;if G.arg.has("net"):r.bot=AI.new([m.esc.a,m.esc.b][Net.soy()],int(G.arg.get("lv","4")),randi())
		Net.cargado(r)
	if m.fight and m.fight.roll:
		var r:Roll=m.fight.roll
		if r.bad and not m.fight.fin: ## los dos moviles no estan de acuerdo: no vale para nadie
			m.fight.fin=true;G.sv.curso="";G.save();print("NET DESACUERDO");m._fuera();Net.leave("",true);err="Los dos móviles no coincidían en el combate y se ha anulado. No cuenta para nadie.";m.ir("online")
	if hj>0 and m.scr=="sala" and Time.get_ticks_msec()>hj and Net.P.size()==2 and not Net.P[Net.soy()].ok:hj=0;Net.di(["ok",true])
	_cola()
func _rinde()->void:Net.rev(["rinde"]);_acaba(false,"rendicion")
func pausa_en_red()->void:m.tab=2;m.fight.paused=false;m.aviso("En línea no hay pausa. Toca otra vez para rendirte") if Time.get_ticks_msec()-pts>1500 else _rinde();pts=Time.get_ticks_msec()
func _acaba(gana:bool,por:String)->void:
	if m.fight==null:return
	var F:Fight=m.fight;F.fin=true;var r:Roll=F.roll;var yo:int=d.yo;var ri:Dictionary=d.P[1-yo];var s:PackedInt32Array=F.sim.s;var q:=Sim.GN;var z:=Sim.PN
	m.res={win=yo if gana else 1-yo,w=[s[Sim.W0],s[Sim.W1]],pts=[F.pts(0),F.pts(1)],hp=[s[q+Sim.HP],s[q+z+Sim.HP]],sm=[0,0],maxc=[s[q+Sim.MAXC],s[q+z+Sim.MAXC]],frames=int(d.seed)}
	final=r;ft=120;if G.arg.has("net"):print("NET FIN yo=%d gana=%s w=%s-%s f=%d conf=%d hash=%d S=%s ping=%d D=%d bad=%s por=%s"%[yo,gana,s[Sim.W0],s[Sim.W1],r.f,r.chk,hash(r.st[(mini(r.chk,r.f-1)/60*60)%Roll.RING]),r.S,Net.ping(),r.D,r.bad,por])
	nota="El rival se ha rendido." if por=="rendicion" and gana else("El rival se ha ido: ganas tú." if por=="abandono" else "")
	var antes:=int(G.sv.rp);_anota(gana,ri.name,por,ri.rp if d.modo=="igualada" else -1,ri.id)
	if d.modo=="igualada":nota+=(" " if nota!="" else "")+"%+d puntos · %s"%[int(G.sv.rp)-antes,rango(int(G.sv.rp))];_post("/resultado",{mid=d.mid,gana=gana,por=por,huella=_huella(r),main=G.sv.main})
	G.sv.curso="";G.save();m._fuera();m.esc.stage=m.esc.stage;m.ir("fin");m.fondo(m.esc.stage);Snd.music("victoria" if gana else "derrota");Snd.dice("gana" if gana else "pierde")
	if Net.role!="":Net.acaba()
	cont+=1
func _huella(r:Roll)->String: ## resumen de los botones de los dos: los dos moviles tienen que mandar el mismo
	var n:=mini(r.chk,mini(r.L.size(),r.R.size()));var a:=r.L.slice(0,n);var b:=r.R.slice(0,n);return(a.to_byte_array().hex_encode()+b.to_byte_array().hex_encode() if r.me==0 else b.to_byte_array().hex_encode()+a.to_byte_array().hex_encode()).sha256_text().left(32)
func _anota(gana:bool,riv:String,por:String,rp:int,pj:="")->void:
	if gana:G.sv.stats.w=int(G.sv.stats.w)+1
	else:G.sv.stats.l=int(G.sv.stats.l)+1
	var x:=0
	if rp>=0:var e:=1./(1.+pow(10.,(rp-float(G.sv.rp))/400.));x=roundi(32.*((1. if gana else 0.)-e));if gana:x=maxi(x,1)
	G.sv.rp=maxi(0,int(G.sv.rp)+x);G.sv.hist.push_front([Time.get_date_string_from_system(),riv,pj,gana,x,por]);G.sv.hist=G.sv.hist.slice(0,30);G.save()
func botones(c:Node2D)->void:
	var w:float=m.W();if nota!="":T.s(c,"txt",nota,Vector2(20,344),16,Color("ffe070"),-1,1)
	if Net.role!="":m.btn(c,"n_rev",Rect2(w-150,274,136,24),"ESPERANDO…" if yo_rev else("¡ACEPTAR!" if el_rev else "REVANCHA"),16,0,Color("0c6a60"));m.btn(c,"n_cam",Rect2(w-150,300,136,24),"CAMBIAR")
	m.btn(c,"n_sal",Rect2(w-150,326,136,24),"SALIR")
func _rev()->void:if yo_rev and el_rev and Net.role=="host":Net.empieza()
func _a_sala()->void:yo_rev=false;el_rev=false;hj=0;m.ir("sala","n_pj")
# ---------- rival al azar: una cola comun en el punto de encuentro
func _busca(x:String)->void:
	err="";cm=x;_para();cola=Sig.new();add_child(cola);cola.msg.connect(_cmsg);qp=(randi()&0x7fffffff)|1;ct=Time.get_ticks_msec();qt=0;ofr=0;var k:=("melilla-a-guantazos cola v%d %d"%[Net.VER,Net.firma]).sha256_buffer();cola.start((k.hex_encode()+x).sha256_text().left(24),k);m.ir("cola")
func _para()->void:
	if cola:cola.stop();cola.queue_free();cola=null
func _vale(r:int)->bool:return cm!="igualada" or absi(r-int(G.sv.rp))<=150+(Time.get_ticks_msec()-ct)/100
func _cola()->void:
	var n:=Time.get_ticks_msec()
	if cola==null:
		if m.scr=="cola" and Net.role!="" and n-oft>25000 and Net.link()==null:Net.leave("",true);_busca(cm) ## no hubo manera de conectar: sigo buscando
		return
	if n-qt>2500 and cola.ready_n()>0:qt=n;cola.send({t="q",p=qp,r=int(G.sv.rp)})
	if ofr and n-oft>4000:ofr=0
func _cmsg(x:Dictionary)->void: ## cada uno anuncia que busca; el numero mas alto se ofrece y el mas bajo abre la sala
	var p:=int(x.get("p",0));if cola==null or p==qp or p==0:return
	match str(x.get("t","")):
		"q":if ofr==0 and qp>p and _vale(int(x.get("r",1000))):ofr=p;oft=Time.get_ticks_msec();cola.send({t="o",p=qp,to=p,r=int(G.sv.rp)})
		"o":
			if int(x.get("to",0))==qp and _vale(int(x.get("r",1000))):
				var c:="";var R:=Crypto.new().generate_random_bytes(10);for b in R:c+=Net.ABC[b%Net.ABC.length()]
				cola.send({t="a",p=qp,to=p,c=c});await get_tree().create_timer(.4).timeout;_para();oft=Time.get_ticks_msec();Net.host(c,cm)
		"a":if int(x.get("to",0))==qp and p==ofr:var c:=Net.clean(str(x.get("c","")));_para();oft=Time.get_ticks_msec();if c.length()==10:Net.join(c)
func _d_cola(c:Node2D)->void:
	var w:float=m.W();var s:=(Time.get_ticks_msec()-ct)/1000;m.tit(c,"BUSCANDO RIVAL","IGUALADA" if cm=="igualada" else "AMISTOSO")
	for i in 8:var a:float=TAU*i/8.+m.tick*.05;T.star8(c,Vector2(w*.5,150)+Vector2.from_angle(a)*52,5+3*sin(m.tick*.1+i),Color("ffd040") if i%2 else Color("40e0b0"))
	T.s(c,"num","%d:%02d"%[s/60,s%60],Vector2(w*.5,156),16,Color.WHITE,0);var L:=["Preguntando en la plaza…","Mirando si hay alguien en el quiosco…","Llamando a telefonillos al azar…","Preguntando a la del tercero…"];T.s(c,"dia",L[(s/6)%4] if Net.role=="" else "¡Alguien ha contestado! Conectando…",Vector2(w*.5,232),20,Color("ffe8c0"),0)
	if cola and cola.ready_n()==0 and s>6:T.s(c,"dia","No llego al punto de encuentro. ¿Tienes internet?",Vector2(w*.5,256),20,Color("ff9070"),0)
	elif s>40:T.ml(c,"dia","Ahora mismo no parece haber nadie más buscando. Puedes esperar, o crear una sala y pasarle el código a un amigo.",Vector2(w*.5,256),20,w-120,Color("c0a8d8"),16,0)
	m.btn(c,"n_atras",Rect2(w*.5-70,316,140,26),"CANCELAR")
# ---------- perfil y ranking
func _d_perfil(c:Node2D)->void:
	var w:float=m.W();var S:Dictionary=G.sv.stats;var n:=int(S.w)+int(S.l);m.tit(c,"PERFIL",rango(int(G.sv.rp)));m.ret(c,G.sv.main,0,2,Vector2(-10,330),1,.95);T.s(c,"tit",G.name_(),Vector2(200,64),22,Color("ffe070"),-1,1);m.btn(c,"n_nombre",Rect2(200,74,150,23),"CAMBIAR NOMBRE")
	var A:=[["PUNTOS",str(int(G.sv.rp))],["GANADOS",str(int(S.w))],["PERDIDOS",str(int(S.l))],["ACIERTO","%d %%"%(roundi(100.*int(S.w)/n) if n else 0)],["PRINCIPAL",Data.get_f(G.sv.main).p.name.left(16)]]
	for i in 5:T.s(c,"txt",A[i][0],Vector2(200,122+i*21),16,Color("ffd0a0"));T.s(c,"txt",A[i][1],Vector2(w*.5+32,122+i*21),16,Color.WHITE,1)
	T.s(c,"txt","ÚLTIMOS COMBATES",Vector2(w*.5+52,58),16,Color("ffb060"));var x:float=w*.5+52
	if G.sv.hist.is_empty():T.s(c,"dia","Ninguno. La paz también cansa.",Vector2(x,82),20,Color("c0a8d8"))
	for i in mini(11,G.sv.hist.size()):var h:Array=G.sv.hist[i];T.s(c,"mini","GANA" if h[3] else "PIERDE",Vector2(x,78+i*20),8,Color("60ffb0") if h[3] else Color("ff7060"));T.s(c,"txt",str(h[1]).left(12),Vector2(x+44,80+i*20),16,Color.WHITE);T.s(c,"mini","%+d"%int(h[4]) if int(h[4]) else "",Vector2(w-14,78+i*20),8,Color("ffe070"),1)
	m.btn(c,"n_atras",Rect2(20,330,110,22),"VOLVER")
func _d_ranking(c:Node2D)->void:
	var w:float=m.W();m.tit(c,"RANKING MUNDIAL");var s:=servidor()
	if s=="":T.ml(c,"dia","El ranking mundial no está disponible: necesita un servidor encendido y todavía no hay ninguno puesto en marcha. Tus puntos, tu rango y tu historial se guardan en este móvil. Cuando haya servidor, escribe aquí su dirección.",Vector2(w*.5,100),20,w-90,Color("f0e0ff"),18,0)
	elif rgs!="ok":T.s(c,"dia",rgs,Vector2(w*.5,130),20,Color("ffb080"),0)
	else:
		if rng.is_empty():T.s(c,"dia","Aún no hay nadie. El primer puesto está tirado de precio.",Vector2(w*.5,130),20,Color("f0e0ff"),0)
		for i in mini(12,rng.size()):
			var r:Dictionary=rng[i];var y:=54.+i*22;if i%2==0:c.draw_rect(Rect2(30,y-14,w-60,21),Color(1,1,1,.06))
			T.s(c,"num",str(i+1),Vector2(64,y),8,Color("ffe070"),1);T.s(c,"txt",str(r.get("nombre","?")).left(12),Vector2(80,y+2),16,Color.WHITE);T.s(c,"txt",rango(int(r.get("rp",0))),Vector2(w*.42,y+2),16,Color("e0c8f0"));T.s(c,"txt",str(int(r.get("rp",0))),Vector2(w-40,y+2),16,Color("60ffb0"),1)
	m.btn(c,"n_atras",Rect2(20,330,110,22),"VOLVER");m.btn(c,"n_srv",Rect2(w-200,330,180,22),"SERVIDOR…")
func _http(met:int,ruta:String,cu:Dictionary,cb:Callable)->void:
	var s:=servidor();if s=="":return
	if str(G.sv.tok)=="":G.sv.tok=Crypto.new().generate_random_bytes(24).hex_encode();G.save()
	cu.merge({uid=str(G.sv.uid).sha256_text().left(16),tok=G.sv.tok,nombre=G.name_()});var h:=HTTPRequest.new();h.timeout=9.;add_child(h)
	h.request_completed.connect(func(_r,k,_h,b):h.queue_free();if cb.is_valid():cb.call(k,JSON.parse_string((b as PackedByteArray).get_string_from_utf8())))
	if h.request(s+ruta,["Content-Type: application/json"],met,JSON.stringify(cu) if met==HTTPClient.METHOD_POST else "")!=OK:
		h.queue_free();if cb.is_valid():cb.call(0,null)
func _post(ruta:String,cu:Dictionary)->void:_http(HTTPClient.METHOD_POST,ruta,cu,func(k,j):if G.arg.has("net"):print("NET SRV ",ruta," ",k," ",j);if k==200 and j is Dictionary and j.has("rp"):G.sv.rp=int(j.rp);G.save())
func _pide()->void:
	if servidor()=="":return
	rgs="Preguntando al servidor…";_http(HTTPClient.METHOD_GET,"/ranking",{},func(k,j):
		if k==200 and j is Array:rng=j;rgs="ok"
		else:rgs="El servidor no contesta. Prueba más tarde.")
# ---------- pruebas automaticas: --net=host|join|azar|igualada --code=XXXXXX --n=combates
func _auto()->void:
	var a:String=G.arg.net;G.cfg.name=G.arg.get("nombre","BOT");G.sv.main=G.arg.get("pj","fran");print("NET ",a);m.ir("online")
	match a:
		"host":Net.host();m.ir("sala")
		"join":Net.join(G.arg.code);m.ir("sala")
		_:_busca(a)
	var n:=int(G.arg.get("n","1"));var t0:=Time.get_ticks_msec();var ls:=""
	while cont<n and Time.get_ticks_msec()-t0<int(G.arg.get("max","50"))*1000:
		await get_tree().create_timer(.25).timeout
		if m.scr!=ls:ls=m.scr;print("NET %5.1f %s %s ping=%d"%[(Time.get_ticks_msec()-t0)/1000.,ls,Net.status,Net.ping()])
		if m.scr=="sala" and Net.P.size()==2 and not Net.P[Net.soy()].ok and not Net.playing:Net.di(["ok",true])
		if m.scr=="vs":m.pelea()
		if Net.role=="host" and G.arg.has("corto"):Net.sala.need=1;Net.sala.time=30 ## pruebas cortas
		if m.fight and m.fight.roll and int((Time.get_ticks_msec()-t0)/250)%32==0:print("NET .. f=%d R=%d on=%s ph=%d %s"%[m.fight.roll.f,m.fight.roll.R.size(),m.fight.roll.on,m.fight.sim.s[Sim.PH],m.fight.roll.S])
		if m.scr=="fin" and not yo_rev and Net.role!="":pulsa("n_rev")
		if G.arg.has("huye") and m.fight and m.fight.roll and m.fight.roll.f>int(G.arg.huye):print("NET HUYE");get_tree().quit();return
		if m.scr=="online" and err!="":print("NET ERR ",err);break
	await get_tree().create_timer(2.5).timeout;print("NET ADIOS rp=",G.sv.rp," ",G.sv.stats);get_tree().quit()
