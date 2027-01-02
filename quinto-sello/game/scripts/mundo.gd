class_name Mundo extends Node2D
## El mundo en marcha: mapa, personajes, bichos, piezas y reglas. En linea manda el jugador 1.
static var CO:={};static var TC:Texture2D
var gem:={};var cine:Cine=Cine.new();var fiesta:Fiesta=null;var jue:Juegos=null;var levq:=0.
var j:Node;var hud:Node;var est:Dictionary;var map:Mapa;var yo:Heroe;var ots:Array[Heroe]=[];var com:=[];var E:={};var P:=[];var X:=[];var N:=[];var C:=[];var CK:={};var nid:=1;var n:=0;var cong:=0;var sala:="";var act:={};var pin:=false;var hielo:={};var apagon:=0;var golpeador:="fran";var jefe:Jefe=null;var cerrada:="";var arena:=[];var prisa_t:=0;var dr:={};var est_t:=0;var est_s:=false;var cierre:=0;var cor:={};var pel:=0;var LC:={};var ctx:="";var ctx_o=null;var foco=null;var zona_n:="";var calle_n:="";var mat:={};var hist_cel:=Vector2i(-1,-1);var lluv:=0.;var rel:=0;var usado:={};var azo:Azotea;var rom:Rotos;var trans:=false;var congel:=false;var seg_map:="";var ult_ent:={};var toque:=0
var vis:Vista;var cam:Vector2:
	get:return vis.cf
var moja:=0.;var rayo:=0;var hue:=[];var vida:=[];var lento_:=0;var fin_:=0;var baj_:=[];var fic_:=-9999;var lluq:=0.;var levante:=0.
func _init()->void:
	Ent.M=self
	if CO.is_empty():CO=JSON.parse_string(FileAccess.get_file_as_string("res://gfx/cosas.json"));TC=G.tex("cosas")
func _ready()->void:rom=Rotos.new(self);azo=Azotea.new(self);vis=Vista.new(self);add_child(vis)
var otro:Heroe: ## el jugador de otro movil que tengo mas cerca (o nadie)
	get:
		var o:Heroe=null;var L:=1e12
		for h in ots:var d:=h.p.distance_squared_to(yo.p)+(1e9 if h.lejos else 0.);if d<L:L=d;o=h
		return o
func jugs()->Array:return [yo]+ots ## todos los que lleva una persona
func de_pid(p:int)->Heroe:
	if p==Net.pid:return yo
	for h in ots:if h.pid==p:return h
	return null
func lleva(h:String)->bool: ## ese amigo ya lo lleva alguien?
	return yo.h==h or ots.any(func(o):return o.h==h)
func vista()->Vector2:return vis.W ## lo que se ve, en pixeles de juego
func manda()->bool:return Net.role!="cl"
func solo()->bool:return Net.role=="" or ots.is_empty()
var foto:={};const FT:=200 ## postal: la primera vez que llegas a un sitio conocido, la camara te ensena su fachada
func quieto()->bool:return j.ocupado() or trans or not foto.is_empty()
func _postal()->void:
	if jue and jue.on!="" or not foto.is_empty() or not ots.is_empty() or trans or j.ocupado() or jefe!=null or arena.size()>0 or G.bot!=null or yo.est!=Heroe.LIB or yo.mod!=0 or not map.js.has("pos"):return
	if int(est.pas)<4 and map.id=="r":return ## con el jamon por medio no hay postales
	for i in map.js.pos.size():
		var a:Array=map.js.pos[i];var k:="v_"+map.id+str(i)
		if est.fl.has(k) or yo.p.distance_to(Vector2(a[2],a[3]))>float(a[7])*16. or cerca(yo.p,150.)!=null:continue
		est.fl[k]=1;ve_foto(i);return
func ve_foto(i:int)->void:var a:Array=map.js.pos[i];foto={n=0,nom=a[0],lin=a[1],c=Vector2(a[2],a[3]),g=deg_to_rad(float(a[4])),al=float(a[5]),y=float(a[6]),pi=deg_to_rad(float(a[8]) if a.size()>8 else 29.)}
func quita_foto()->void:if not foto.is_empty() and foto.n>(44 if int(G.cfg.gir)<2 else 24):foto.n=maxi(foto.n,FT-(32 if int(G.cfg.gir)<2 else 44))
func dureza()->float:return (1.+.13*(int(est.cap)-1)+.40*(int(est.get("vuel",1))-1))*(1.+.25*ots.size())
func fiereza()->float:return 1.+.11*(int(est.cap)-1)+.16*minf(3.,int(est.get("vuel",1))-1)
func dureza_j()->float:return (1.+.35*minf(3.,int(est.get("vuel",1))-1))*(1.+.45*ots.size())*[.75,1.,1.25][int(G.cfg.dif)]
# ==================================================================== carga de mapas
func empieza()->void: ## crea a los personajes segun la partida
	est=j.est;ots=[];yo=Heroe.new(quien_lleva(Net.pid),0);sincro()
	yo.hp=vmax_();yo.nv=yo.nmax()
func quien_lleva(p:int)->String: ## que amigo lleva cada jugador
	if Net.role=="" or Net.P.size()>0 and p==int(Net.P[0].pid):return est.act
	var h:=str(est.red.get(str(p),Net.quien(p).get("h","")));return h if h in Dat.HE else str(est.act2)
func sincro()->void: ## los demas jugadores, segun quien hay en la sala
	if Net.role=="":ots=[]
	else:
		var v:={};var q:Array[Heroe]=[]
		for o in ots:v[o.pid]=o
		for p in Net.P:
			if int(p.pid)==Net.pid:continue
			var h:=quien_lleva(int(p.pid));var o:Heroe=v.get(int(p.pid))
			if o==null:o=Heroe.new(h,2);o.pid=int(p.pid);o.p=yo.p;o.gan=yo.p
			elif o.h!=h:o.pon(h)
			q.append(o)
		ots=q
		for o in ots:o.nom=Net.nombre_de(o.pid).capitalize() if ots.size()>1 else ""
	var K:=Dat.HE.filter(func(h):return h in est.grupo and not lleva(h))
	if com.size()!=K.size() or com.any(func(c):return not c.h in K):_amigos()
func vmax_()->float:return float(est.vmax)
func _amigos()->void:
	com=[]
	for h in Dat.HE:
		if lleva(h) or not h in est.grupo:continue
		var c:=Heroe.new(h,1);c.ix=com.size();c.p=yo.p;com.append(c)
func va(id:String,q:Vector2,puerta:=false)->void: ## cambio de mapa (lo decide quien manda)
	if manda():
		Net.game(["va",id,q.x,q.y]);_va(id,q,puerta)
func _va(id:String,q:Vector2,puerta:=false,dim:=false)->void:
	if trans:return
	trans=true;est.mapa=id;est.x=q.x;est.y=q.y
	await j.cortina(3 if dim else 1,true,vis.a_pan(yo.p+Vector2(0,-16)));monta(id,q);await j.cortina(3 if dim else 1,false,vis.a_pan(yo.p+Vector2(0,-16)));trans=false
func monta(id:String,q:Vector2)->void:
	hud.jefe(null);map=Mapa.de(id);map.lee_tejados();azo.limpia();map.oc={};est.mapa=id;gem={};E={};P=[];X=[];N=[];C=[];CK={};act={};hielo={};jefe=null;cerrada="";arena=[];dr={};apagon=0;sala="";LC={};zona_n="";calle_n="";mat={};pel=0;foto={};foco=null;cor={};usado={};rom.limpia();ctx="";ctx_o=null
	hor_=maxi(hor_,1800);hue=[];vida=[];rayo=0;gua={};tur_={};man=[];mani=0;motos=[];reb={};vis.manchado=true
	for h_ in[yo]+com:h_.pat=false;h_.mot=0;h_.sen=false;h_.sit=Vector2.ZERO;h_.gas=0.;h_.tej=0.;h_.z=0.;h_.vi=[]
	if map.id=="r":for q_ in map.PZ:for a_ in map.PZ[q_]:if a_[0]=="moto":motos.append([a_[1]+Vector2(0,-1),fposmod(a_[1].x*.37+a_[1].y*.11,TAU)])
	yo.p=q;yo.seg=q;yo.rast=[];yo._a(Heroe.LIB);yo.inv=maxi(yo.inv,50)
	if ots.size()>0: ## cada jugador en su hueco, el mismo en todos los moviles
		for i in Net.P.size():
			var h:=de_pid(int(Net.P[i].pid));if h==null:continue
			var w2:Vector2=q+[Vector2.ZERO,Vector2(18,8),Vector2(-18,6),Vector2(30,-8),Vector2(-30,-8)][i%5]
			if i>0 and not yo.cabe(w2,Ent.AND):w2=q+Vector2(8 if i%2 else -8,0);if not yo.cabe(w2,Ent.AND):w2=q
			h.p=w2;h.gan=w2;h.rast=[];h.lejos=false
			if h==yo:yo.seg=w2
	_piezas()
	for i in com.size():
		com[i].est=Heroe.LIB;com[i].p=q;com[i].f=Vector2.DOWN;var w:Vector2=q+([Vector2(-18,6),Vector2(18,8),Vector2(-30,-8),Vector2(31,-6)] if ots.is_empty() else [Vector2(0,-12),Vector2(14,-16),Vector2(-14,-16),Vector2(0,20)])[i%4];if com[i].cabe(w,Ent.AND):com[i].p=w
	if map.ciudad: ## una partida de otra version puede haber guardado donde ahora hay una casa
		var h_:=_hueco(yo.p,carga)
		carga=false
		if h_!=yo.p:
			yo.p=h_;yo.seg=h_
			for o in ots:o.p=h_;o.gan=h_
			for c in com:c.p=h_
	elif id=="casas" and carga: ## o donde ahora hay un mueble: al sitio mas cercano al que se llega desde la puerta
		carga=false;var o_:=Vector2i(int(yo.p.x/320.)*20,int(yo.p.y/192.)*12);var k0:=o_+Vector2i(9,9);var S_:={k0:1};var Q_:=[k0]
		while Q_.size()>0:
			var z:Vector2i=Q_.pop_back()
			for d_ in[Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
				var w_:Vector2i=z+d_
				if not S_.has(w_) and w_.x>=o_.x+2 and w_.x<o_.x+18 and w_.y>=o_.y+2 and w_.y<o_.y+10 and pasa(w_.x,w_.y,Ent.AND,yo):S_[w_]=1;Q_.append(w_)
		if not S_.has(Mapa.ce(yo.p-Vector2(0,3))) or not yo.cabe(yo.p,Ent.AND):
			var me_:=1e9;var h_:=Mapa.px(k0)
			for w_ in S_:if Mapa.px(w_).distance_to(yo.p)<me_ and yo.cabe(Mapa.px(w_),Ent.AND):me_=Mapa.px(w_).distance_to(yo.p);h_=Mapa.px(w_)
			yo.p=h_;yo.seg=h_;for c in com:c.p=h_
	Guion.puebla(self);_sala();fiesta=Fiesta.new(self);jue=Juegos.new(self);vis.monta();j.musica()
	if map.ciudad:est.dim=id
	elif id!="casas":ult_ent[id]=q
## el sitio mas cercano donde se cabe y desde el que se puede ir a alguna parte
var carga:=false
func refiesta()->void: ## se ha cambiado la fiesta en los ajustes
	if map==null:Fiesta.mira();return
	for c in C.filter(func(x):return x is Fiesta.Bulto and not x.d.has("jue")):c.libera();C.erase(c);CK.erase(c.clave+c.t)
	fiesta=Fiesta.new(self);j.musica()
func _hueco(q:Vector2,am:bool)->Vector2:
	var c0:=Mapa.ce(q-Vector2(0,3))
	if yo.cabe(q,yo.modo()) and(not am or _amplio(c0)):return q
	for r in range(1,40):
		var me:=Vector2.INF
		for y in range(-r,r+1):
			for x in range(-r,r+1):
				if maxi(absi(x),absi(y))!=r:continue
				var w:=Mapa.px(c0+Vector2i(x,y))
				if w.distance_squared_to(q)<me.distance_squared_to(q) and yo.cabe(w,yo.modo()) and _amplio(c0+Vector2i(x,y)):me=w
		if me!=Vector2.INF:return me
	return q
func _amplio(c:Vector2i)->bool: ## al menos 60 casillas seguidas
	var V:={c:1};var A:=[c]
	while A.size()>0 and V.size()<60:
		var u:Vector2i=A.pop_back()
		for d in[Vector2i.UP,Vector2i.DOWN,Vector2i.LEFT,Vector2i.RIGHT]:
			if not V.has(u+d) and pasa(u.x+d.x,u.y+d.y,yo.modo(),yo):V[u+d]=1;A.append(u+d)
	return V.size()>=60
func _pon(c:Cosa)->Cosa:C.append(c);CK[c.clave+c.t]=c;c.ocupa();return c
func ab(k:String)->bool:return est.ab.has(k)
func _piezas()->void:
	for e in map.js.ent if map.js.has("ent") else []:
		var t:String=e.t;var q:=Vector2i(int(e.x),int(e.y))
		if t in["ene","jefe","hondo"]:continue
		var g:=t in["bloqueg","rocon","placag","puerta"];var c:=Cosa.new(t,q,2 if g else int(e.get("w",1)),2 if g else 1,e);c.sala=str(e.get("s",""));_pon(c);_estado(c)
	if map.js.has("salas"):
		for s in map.js.salas:
			if ab("S:%s:%s"%[map.id,s]) :_puente(s);_vacia(s,false)
	if map.ciudad:Guion.ciudad(self)
func _estado(c:Cosa)->void: ## como quedo la ultima vez
	var k:="%s:%s"%[map.id,c.clave];var so:=c.sala!="" and ab("S:%s:%s"%[map.id,c.sala])
	match c.t:
		"cofre":
			if ab(k):c.s=1
			elif c.d.k in["d","D"] and not so:c.s=2
		"puerta":
			if ab(k) or c.d.k=="v" and so:c.s=1
		"roca","rocon","raiz":
			if ab(k):c.s=1
		"inter","cristal","placa","placag","palanca","antorcha","molino","prisa":if so:c.s=1
		"bloque","bloqueg":if so:c.s=0
	if c.s==1 and c.t in["roca","rocon","raiz","puerta"]:c.libera()
	if c.s==2:c.libera()
func _puente(s:String)->void:
	if not map.js.has("salas") or not map.js.salas.has(s):return
	var o:Dictionary=map.js.salas[s]
	if o.has("puente"):
		var a:PackedStringArray=str(o.puente).split(",")
		for k in(int(a[3]) if a.size()>3 else 1):for i in int(a[2]):map.pon(int(o.x)+2+int(a[0])+i,int(o.y)+2+int(a[1])+k,"puente",0)
func _vacia(s:String,ruido:=true)->void: ## se va el agua
	for e in map.js.ent:
		if e.t=="hondo" and e.s==s:
			map.pon(int(e.x),int(e.y),"seco",0)
# ==================================================================== paso y colisiones
func pasa(x:int,y:int,mo:int,e:Ent)->bool:
	if e!=null and e.tej>0.:return azo.pisa(x,y,mo,e)
	var q:=map.c(x,y);var K:=Vector2i(x,y)
	if q==1:return mo&8!=0 and map.den(x,y) or rom.lib.has(K)
	var ce:="A" if map.id=="des" else cerrada ## la azotea no tiene salida: la puerta es de adorno
	if ce!="" and e is Heroe:
		var o:Dictionary=map.js.salas[ce];if x<int(o.x)+2 or x>int(o.x)+17 or y<int(o.y)+2 or y>int(o.y)+9:return false
	if arena.size()>0 and (e is Heroe or e is Bicho) and Vector2(x*16+8,y*16+8).distance_to(arena[0])>arena[1]:return false
	if q==4:return mo&20!=0
	if q==5 or q==3:return mo&20!=0 or hielo.has(K)
	if q==2:return mo&22!=0 or hielo.has(K)
	var o=map.oc.get(K)
	if o!=null and o.solida(mo,e):return false
	if map.ciudad and mata_en(x,y) and not mo&20:return false
	return true
func mata_en(x:int,y:int)->bool: ## matorrales: salen de una cuenta fija, no ocupan memoria
	var t:=map.te(x,y)
	if not t in[4,5,15,16]:return false
	var h:=((x*7349)^(y*9151)^((x*y)&255)*37)&1023
	return h<(46 if t==15 else 26) and not usado.has(Vector2i(x,y)) and map.c(x,y)==0 and map.c(x,y+1)==0 and map.c(x+1,y)==0 and map.c(x-1,y)==0
func hueco(q:Vector2)->bool:var c:=Mapa.ce(q);var k:=map.c(c.x,c.y);var o=map.oc.get(c);return k in[4,5,2,3] and not hielo.has(c) or o!=null and o.t=="pinchos"
func sala_de(q:Vector2)->String:
	if not map.js.has("salas"):return ""
	var x:=floori(q.x/320.)*20;var y:=floori(q.y/192.)*12
	for s in map.js.salas:
		var o:Dictionary=map.js.salas[s];if int(o.x)==x and int(o.y)==y:return s
	return ""
func nivel(q:Vector2)->float:return yo.tej if yo!=null and yo.tej>0. and q.distance_to(yo.p)<190. else 0. ## lo que salta alrededor de quien esta en una azotea sale a su altura
func obj(q:Vector2,al:=-1.)->Heroe: ## al: solo quien este a esa altura
	var o:Heroe=null;var L:=1e9
	for h in jugs():
		if not h.caido() and not h.lejos and(al<0. or absf(h.tej-al)<26. and not h.est in[Heroe.SUB,Heroe.SAL]):
			var d:float=h.p.distance_to(q);if d<L:L=d;o=h
	return o
func cerca(q:Vector2,r:float)->Bicho:
	var o:Bicho=null
	for b in E.values():
		if b is Bicho and not b.intocable() and b.hp>0. and absf(b.tej-yo.tej)<26. and b.p.distance_to(q)<r+(18. if b.jefe else 0.):r=b.p.distance_to(q);o=b
	return o
# ==================================================================== golpes
func tajo(h:Heroe)->void:
	_estela(h)
	if h==yo:Net.game(["taj",h.f.x,h.f.y,h.combo])
func _estela(h:Heroe)->void:
	if jefe and jefe.co=="palancas" and manda():jefe.tocan(h.p+h.f*11.)
	var e:=Efe.new("tajo",h.p+Vector2(0,-13));e.giro=h.f.angle();e.se=1. if h.combo%2==0 else -1.;e.ra=h.alcance()*.80;e.due=h;var g_:=h.go();e.du=clampi(int(int(g_[1])*.9),9,20)
	if str(g_[10])=="":return
	e.ti_=str(g_[10]);if h.combo>=h.lis().size()-1:e.du+=4;e.ra+=6.
	e.col=[Color(1,.96,.85),Color(1,.96,.85),Color(.75,.92,1.),Color(.6,1.,.9),Color(1.,.82,.45)][h.eq("esp")];X.append(e)
func pega(h:Heroe,q:Vector2,r:float,arco:float,dn:float,tipo:String,emp:float)->void:
	for b in E.values():
		if h.gol.has(b.id) or b.hp<=0. or absf(b.tej-h.tej)>26.:continue
		var o:Vector2=b.p+Vector2(0,-6 if not b.jefe else -20)-q;var R:float=r+(6. if not b.jefe else 24.)
		if o.length()<R and(arco>6. or o.length()<9. or absf(h.f.angle_to(o))<arco*.75) and b.z<34.:h.gol[b.id]=1;golpea(b,dn,o.normalized()*emp,tipo,h)
	if not h.gol.has(-1):h.gol[-1]=1;rompe(q+h.f*13+Vector2(0,3),13. if arco<6. else r*.8,tipo)
# ------------------------------------------------------------------ la 6.0: cargados, mejoras y ataques de dos
var dos:=0.;var cub:={};var dok:=0 ## dos: lo llena que esta la fuerza de dos (0..1); cub: a quien cubre la tapa y hasta cuando
func difunde_car(h:Heroe)->void:if h==yo:Net.game(["car",h.f.x,h.f.y])
func onda_(q:Vector2,r:float,c:Color)->void:X.append(Duo.Onda.new(q,r,c))
func rebota_(h:Heroe,m:int)->void:X.append(Duo.Tapa.new(h,m,h==yo));if h==yo:Net.game(["tap",m])
func brasa_(q:Vector2,d:float)->void:if X.size()<80:X.append(Duo.Brasa.new(q,d))
func grieta_(h:Heroe)->void: ## el mazazo sigue por el suelo
	var q:=h.p+h.f*30.;var f:=h.f;var d_:=h.ata()*1.05;var ya:={}
	for i in 6:
		despues(2+i*3,func():
			var w:=q+f*(i*17.);if rayo_(h.p,f,w.distance_to(h.p))<w.distance_to(h.p)-20.:return
			fx("polvo2",w);fx("humo",w);mancha(w,7.,-1,-1.);Snd.sfx("piedra",-8.,1.+i*.06)
			for b in E.values():if b.hp>0. and not ya.has(b.id) and b.p.distance_to(w)<20.+(16. if b.jefe else 0.):ya[b.id]=1;golpea(b,d_,f*6.,"mazazo",h))
func cubre(h:Heroe)->bool: ## le tapa otro?
	if int(cub.get(h.h,0))>n:return true
	if est.get("mej",{}).has("n2"):for x in jugs():if x!=h and x.h=="nacho" and x.est==Heroe.DON and x.aire==0 and x.p.distance_to(h.p)<32.:return true
	return false
func suma_dos(q:float)->void:
	if est.grupo.size()<2:return
	var a_:=dos;dos=minf(1.,dos+q*(1.7 if est.get("mej",{}).has("g1") else 1.));if a_<1. and dos>=1.:Snd.sfx("cargado",-3.,.8);dok=n
func pareja_()->Heroe: ## con quien iria ahora el ataque de dos
	var o:Heroe=null;var L:=130.
	for h in ots+com:
		if h.lejos or h.caido() or h.agua or h.pat or h.fija!="" or h.mod==1 and not h.est in[Heroe.LIB,Heroe.ATA] or h.mod==2 and not h.est in[Heroe.LIB,Heroe.ATA,Heroe.CAR]:continue
		var d:float=h.p.distance_to(yo.p)-(60. if h.mod==2 else 0.);if d<L:L=d;o=h
	return o
func duo_ya()->bool:
	if dos<1. or quieto() or jue and jue.on!="" or yo.agua or yo.pat or cerca(yo.p,260.)==null:return false
	var o:=pareja_();if o==null:Snd.sfx("no",-6.);hud.aviso("Acércate a uno de los vuestros.");return true
	var k_:=Dat.duo(yo.h,o.h);if k_=="":return false
	var f_:=yo.f;if yo.eje.length()>.3:f_=yo.eje.normalized()
	else:var b_:=cerca(yo.p,170.);if b_:f_=(b_.p-yo.p).normalized()
	dos=0.;Net.game(["duo",k_,yo.p.x,yo.p.y,f_.x,f_.y]);_duo(k_,yo.p,f_,true);return true
func de_nombre(h:String)->Heroe:
	for x in [yo]+ots+com:if x.h==h:return x
	return null
func _duo(k_:String,q:Vector2,f_:Vector2,mia:bool)->void:
	if not Dat.DUO.has(k_):return
	var K:=k_.split("+");var a:=de_nombre(K[0]);var b:=de_nombre(K[1]);if a==null or b==null or a.lejos or b.lejos or a.caido() or b.caido():return
	for x in X:if x is Duo:x._acaba()
	if a!=yo and b!=yo or mia:pass
	var d_:=Duo.new(k_,a,b,a.p if a.p.distance_to(q)<140. else q,f_,mia);X.append(d_);hud.duo(K[0],K[1],Dat.DUO[k_][0]);Snd.sfx("jefe_in" if false else "cargado",0.,1.2);voz(K[0],"car",1.);voz(K[1],"rel",1.);if solo():cong=maxi(cong,9)
	est.fl["duos"]=int(est.fl.get("duos",0))+1;est.dus=est.get("dus",{});est.dus[k_]=int(est.dus.get(k_,0))+1
func pega_en(pr:Proy,q:Vector2,r:float,dn:float,tipo:String,emp:float)->bool:
	for b in E.values():
		if pr.yad.has(b.id) or b.hp<=0. or b.intocable() or absf(b.tej-pr.tej)>26.:continue
		var o:Vector2=b.p+Vector2(0,-8-b.z if not b.jefe else -26)-q
		if o.length()<r+(8. if not b.jefe else 26.):pr.yad[b.id]=1;golpea(b,dn,(pr.v if pr.v.length()>.2 else o).normalized()*emp,tipo,pr.due if pr.due else yo);return true
	if pr.t in["piedra","chancla"] or pr.ref:rompe(q+Vector2(0,6),8.,tipo)
	return false
func golpe_final(q:Vector2,z:float,t:int)->void: ## camara lenta y de cerca; con gente en linea solo se acerca, que el reloj es de todos
	fic_=n;vis.asoma(q,z,t*1.15);X.append(Efe.new("anillo",q,"",Color(1,.85,.45)))
	if solo():lento_=t;fin_=t
	G.vib(70)
func _ultimo(b:Bicho)->void: ## el ultimo de una pelea de las de verdad
	baj_=baj_.filter(func(x):return n-x<900);baj_.append(n)
	if baj_.size()<3 or n-fic_<1100 or b.t=="ladrona" or jefe!=null:return
	for o in E.values():if o is Bicho and o!=b and o.hp>0. and o.p.distance_to(b.p)<280.:return
	baj_=[];golpe_final(b.p,.15,40)
func golpea(b:Bicho,dn:float,emp:Vector2,tipo:String,h:Heroe)->void:
	if h and h==yo and h.cont>0:h.cont=0
	if h and h==yo and tipo in["tajo","giro","mazazo","remate","lanza","escudazo","empujon"] and h.aire!=2:h.nv=minf(h.nmax(),h.nv+(.16 if h.h!="joaquin" else .10));suma_dos({fran=.055,jose=.05,joserra=.04,nacho=.045,joaquin=.03}[h.h]*(1.5 if b.jefe else 1.))
	elif tipo=="amigo":suma_dos(.02)
	if not manda():
		b.flash=5;fx("chispa",b.p+Vector2(0,-10));Snd.sfx("golpe1",0.,1.,.05,b.p);cong=2;Net.game(["gol",b.id,dn,emp.x,emp.y,tipo,h.h]);return
	golpeador=h.h if h else "fran"
	if b.golpe(dn,emp,tipo):
		if h!=null and h.mod==0:
			var fu:=tipo in["remate","mazazo","giro","lanza","pisoton"];cong=maxi(cong,(4 if not fu else 8)+(3 if b.hp<=0. else 0));sacude(1.6 if not fu else 4.5);G.vib(12 if not fu else 28)
			if h.perf>0:h.perf=0
		if b.hp<=0. and h!=null and not b.jefe:_ultimo(b)
		var fu_:=tipo in["remate","mazazo","giro","empujon","escopeta","bomba","lanza","pisoton"] or b.hp<=0.;fx("zas" if fu_ else "chispa",b.p+Vector2(randf_range(-4,4),-12-(18 if b.jefe else 0)),h.dat.col.lightened(.45) if h else Color.WHITE)
		if fu_ and n-ono>26:ono=n;X.append(Efe.new("ono",b.p+Vector2(randf_range(-6,6),-34-(24 if b.jefe else 0)),_onoma(tipo,h),Color("fff0a0") if b.hp>0. else Color("ffb040")))
		Snd.sfx("golpe%d"%(1+randi()%2),-2.,clampf(1.25-b.mx*.01,.7,1.2),.05,b.p)
		if dn>=9.:sacude(2.)
		if b.hp<=0. and h!=null and h.h=="jose" and h.mej("j3"):
			est.fl.jcom=int(est.fl.get("jcom",0))+1;if int(est.fl.jcom)%8==0 and h==yo:yo.cura(.5);texto("¡ÑAM!",yo.p+Vector2(0,-44),Color("a0ff90"))
		if tipo in["remate","mazazo","giro","bomba","lanza","pisoton"]:tinta(b.p,emp.normalized() if emp.length()>.1 else Vector2.DOWN,3)
var ono:=-99
const ONO:={fran=["¡ZASCA!","¡TOMA!","¡BRUUUM!"],jose=["¡PUM!","¡MULTA!","¡QUIETO!"],joserra=["¡ZAS!","¡FIIIU!","¡REVUELO!"],nacho=["¡CLONC!","¡PLAS!","¡ORDEN!"],joaquin=["¡ZIS!","¡TOMAYÁ!","¡PIUM!"]}
func _onoma(t:String,h:Heroe)->String:
	if t in["escopeta","bomba"]:return["¡PUUUM!","¡CATAPLUM!"][randi()%2]
	if t=="mazazo":return["¡CATAPLÁN!","¡PATAPUM!"][randi()%2]
	if t=="giro":return["¡MOLINETE!","¡FUUUSH!"][randi()%2]
	if t=="pisoton":return["¡TEMBLEQUE!","¡BUUUM!"][randi()%2]
	if t=="lanza":return["¡A PASEO!","¡CIRCULE!"][randi()%2]
	if t=="choque":return["¡CARAMBOLA!","¡CLACA!"][randi()%2]
	return ONO[h.h if h else "fran"][randi()%3]
func nota_golpe(b:Bicho)->void:fx("chispa",b.p+Vector2(0,-8));Snd.sfx("chispazo",0.,1.,.05,b.p)
func explota(q:Vector2,r:float,dn:float,de:String,romper:=true)->void:
	fx("boom",q+Vector2(0,-6));sacude(5.);Snd.sfx("boom" if r>24. else "piedra",-2.,1.,.05,q)
	if yo.p.distance_to(q)<r*.85 and de!="jug" or de=="jug" and yo.p.distance_to(q)<r*.5:yo.dano(dn if de=="bicho" else 1.,q,"suelo")
	if de=="otro" or not manda():return
	if de!="bicho" or r>24.:
		for b in E.values():
			if b.p.distance_to(q)<r+(22. if b.jefe else 0.):golpea(b,6.+int(est.cap)*.8 if de!="bicho" else 3.,(b.p-q).normalized()*6.,"bomba",yo)
	if romper:rompe(q,r,"bomba")
func rompe(q:Vector2,r:float,tipo:String)->void: ## vasijas, matas, rocas, interruptores…
	if yo.tej>0. and q.distance_to(yo.p)<120.:return
	rom.golpe(q,r,tipo)
	for c in C:
		var ce_:Vector2=c.p+Vector2(0,-c.b*8.)
		if absf(ce_.x-q.x)<r+c.a*7. and absf(ce_.y-q.y)<r+c.b*7. and c.s!=1 or c.t in["inter","palanca"] and absf(ce_.x-q.x)<r+7 and absf(ce_.y-q.y)<r+7:
			match c.t:
				"olla","roca" when c.t=="olla" or tipo in["mazazo","bomba"]:pide(["cosa",c.clave+c.t,"rompe"])
				"rocon" when tipo in["mazazo","bomba"]:pide(["cosa",c.clave+c.t,"rompe"])
				"puerta" when c.d.k=="g" and tipo in["mazazo","bomba"]:pide(["cosa",c.clave+c.t,"abre"])
				"entrada" when c.s==0 and c.d.get("g","")=="g" and tipo in["bomba"]:pide(["cosa",c.clave+c.t,"abre"])
				"inter" when c.k==0:c.k=24;pide(["cosa",c.clave+c.t,"act"])
				"palanca" when c.k==0 and tipo!="chancla":c.k=24;pide(["cosa",c.clave+c.t,"act"])
				"cristal" when tipo in["reflejo"]:pide(["cosa",c.clave+c.t,"act"])
	if map.ciudad:
		for y in range(floori((q.y-r)/16.),floori((q.y+r)/16.)+1):
			for x in range(floori((q.x-r)/16.),floori((q.x+r)/16.)+1):
				if mata_en(x,y):usado[Vector2i(x,y)]=n;fx("humo",Vector2(x*16+8,y*16+8),Color(.6,1,.5));Snd.sfx("mata",-6.,1.4,.1,Vector2(x*16+8,y*16+8));Net.game(["mata",x,y]);if randf()<.34:pide(["premio",x*16+8,y*16+12])
func quema(q:Vector2)->void:
	for c in C:
		var d_:Vector2=c.p+Vector2(0,-8)-q;d_.x=maxf(0.,absf(d_.x)-(c.a-1)*8.)
		if d_.length()<(15. if c.a<2 else 18.): ## las cosas anchas arden por cualquier lado
			if c.t=="raiz" and c.s==0:pide(["cosa",c.clave+c.t,"quema"])
			if c.t=="antorcha" and c.s==0:pide(["cosa",c.clave+c.t,"act"])
			if c.t=="entrada" and c.s==0 and c.d.get("g","")=="y":pide(["cosa",c.clave+c.t,"abre"])
func sopla(q:Vector2)->void:
	for c in C:if c.t=="molino" and c.s==0 and (c.p+Vector2(0,-8)).distance_to(q)<22.:pide(["cosa",c.clave+c.t,"act"])
func hiela(q:Vector2)->void:
	for dx in[0,-7,7]:
		for dy in[0,-6,6]:
			var c:=Mapa.ce(q+Vector2(dx,dy))
			if map.c(c.x,c.y)in[2,3,5] and map.oc.get(c)==null:
				if not hielo.has(c):Snd.sfx("hielo",-8.);Net.game(["hie",c.x,c.y])
				hielo[c]=n+560
func cristal(q:Vector2)->bool:
	for c in C:if c.t=="cristal" and (c.p+Vector2(0,-8)).distance_to(q)<13.:if c.s==0:pide(["cosa",c.clave+c.t,"act"]);return true
	return false
func gancho(q:Vector2):
	for c in C:if c.t=="poste" and (c.p+Vector2(0,-8)).distance_to(q)<12.:return c
	for b in E.values():if not b.intocable() and (b.p+Vector2(0,-9 if not b.jefe else -26)).distance_to(q)<(11. if not b.jefe else 28.):return b
	return null
func junto(c:Cosa,de:Vector2)->Vector2: ## donde se cae al soltarse del poste
	var o:=de;var L:=1e9;var S=null
	for dd in[Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
		var q:Vector2i=c.c+dd;if map.c(q.x,q.y)==0 and map.oc.get(q)==null:var w:=Mapa.px(q);if w.distance_to(c.p)+de.distance_to(w)*.01<L:L=w.distance_to(c.p)+de.distance_to(w)*.01;S=w
	return S if S!=null else o
func apunta(h:Heroe,f:Vector2,m:=.62)->Vector2: ## punteria ayudada
	var o:=f.normalized()
	if not bool(G.cfg.auto):return o
	for c in C:if c.t in["cristal","inter"] and c.s==0 and c.sala==sala:
		var q:Vector2=c.p+Vector2(0,-8)-h.p-Vector2(0,-9);if q.length()<300. and absf(f.angle_to(q))<m:m=absf(f.angle_to(q));o=q.normalized()
	for b in E.values():
		if b.intocable() or absf(b.tej-h.tej)>26.:continue
		var q:Vector2=b.p+Vector2(0,-8 if not b.jefe else -26)-h.p-Vector2(0,-9);if q.length()<220. and absf(f.angle_to(q))<m:m=absf(f.angle_to(q));o=q.normalized()
	return o
# ==================================================================== turnos: no se te echan todos encima
var tur_:={}
func max_turnos()->int:return 1 if int(est.cap)<=1 else(2 if int(est.cap)<7 else 3)+ots.size()
func coge_turno(b:Bicho)->bool:
	for i in tur_.keys():if not E.has(i) or E[i].tur<=0:tur_.erase(i)
	if tur_.has(b.id):return true
	if tur_.size()>=max_turnos():return false
	tur_[b.id]=1;return true
func suelta_turno(b:Bicho)->void:tur_.erase(b.id);b.tur=0
func avisa_grupo(b:Bicho)->void:for o in E.values():if o is Bicho and not o.jefe and not o.despi and o.p.distance_to(b.p)<84. and(o.sala==b.sala):o.despi=true;o.ale=34+randi()%16
func anillo_(h:Heroe)->void:var e:=Efe.new("tajo",h.p+Vector2(0,-13));e.giro=h.f.angle();e.ex=1;e.ra=44.;e.du=16;e.due=h;e.col=Color(.7,1.,1.);X.append(e)
# ==================================================================== bichos
func tira(k:String,q:Vector2,w:Vector2,dn:float,vida:=150)->void: ## disparo enemigo (solo quien manda)
	if jefe==null:var lt:float=[.68,.80,1.][int(G.cfg.dif)];w*=lt;vida=int(vida/lt) ## los disparos de la tropa se ven venir
	var o:=Proy.new(k,q,w,dn,vida);if k=="onda":o.r=8.
	P.append(o);Net.lote([k,q.x,q.y,w.x,w.y,dn,vida])
func cria(k:String,q:Vector2,sl:="")->Bicho:
	var b:Bicho=Bicho.new(k,q) if Dat.B.has(k) else(Jefe.new(k,q) if k!="farazo" else Coloso.new(k,q));nid+=1;b.id=nid;b.sala=sl;E[b.id]=b;fx("humo",q)
	if Dat.B.has(k):est.vis[k]=int(est.vis.get(k,0))
	return b
func quita(b:Bicho)->void:E.erase(b.id)
func muere(b:Bicho,premio:=true)->void:
	E.erase(b.id);cae_(b);Net.game(["mue",b.id]);est.vis[b.t]=int(est.vis.get(b.t,0))+1;est.ntot=int(est.ntot)+1
	if b.con=="divide" and not b.hijo and premio:
		for i in[-1,1]:var h:=cria(b.t,b.p+Vector2(i*7,0),b.sala);h.hijo=true;h.hp=2.;h.mx=2.;h.v=Vector2(i*2.4,0)
	if b.robado>0:
		for i in mini(6,b.robado/5+1):suelta("duro",b.p)
	elif premio:azar(b.p,.55 if not b.hijo else .2)
	Guion.mata(b);nota("mata",yo)
	if map.ciudad or sala!="":_celebra()
	if randf()<.05:j.charla.pon("mata")
func cae_(b:Bicho)->void: ## el cuerpo sale despedido, rueda, se queda y se deshace en tinta
	Snd.sfx("muere",-3.,clampf(1.3-b.mx*.03,.6,1.3),.05,b.p)
	if b.jefe or b.alfa<.4:fx("humo",b.p+Vector2(0,-6));return
	var m:=0;for x in X:if x is Cuerpo:m+=1
	if m>=14:for x in X:if x is Cuerpo and x.k<380:x.k=380;break
	X.append(Cuerpo.new(b))
func azar(q:Vector2,pr:float)->void:
	if randf()>pr:return
	var x:=randf();var fal:=yo.hp/yo.vmax()
	if x<(.42 if fal<.5 else .2):suelta("cana",q)
	elif x<.36+(.14 if fal<.5 else 0.):suelta("nervio",q)
	elif x<.48 and est.inv.has("petardos"):suelta("pet",q)
	elif x<.66 and(est.inv.has("escopeta") or est.inv.has("garbancera")):suelta("mun",q)
	elif x<.93:suelta("duro",q)
	else:suelta("billete",q)
func suelta(k:String,q:Vector2)->void:
	nid+=1;dr[nid]=k;X.append(Cogido.new(k,q,nid));Net.game(["dro",k,q.x,q.y,nid])
func recoge(k:String,i:int)->void:
	Snd.sfx({cana="cana",nervio="nervio",pet="coge"}.get(k,"duro"),-4.)
	if k=="cana":yo.cura(2.)
	if k=="nervio":yo.nv=minf(yo.nmax(),yo.nv+3.)
	pide(["coge",k,i])
func fx(k:String,q:Vector2,c:=Color.WHITE)->void:if X.size()<90:X.append(Efe.new(k,q,"",c))
func texto(s:String,q:Vector2,c:=Color.WHITE)->void:X.append(Efe.new("txt",q,s,c))
func sacude(x:float)->void:if G.cfg.shake:vis.tem=maxf(vis.tem,x)
func voz(h:String,k:String,pr:=1.)->void:if randf()<pr:Snd.grito(h,k)
func nota(ev:String,h:Heroe)->void:if j.charla:j.charla.nota(ev,h)
func difunde(a:Array)->void:Net.game(["dif",a]);_dif(a)
func _dif(a:Array)->void:
	if a[0]=="lento":yo.lento=int(a[1]);fx("aro",yo.p)
# ==================================================================== gestos: saludar, reir, bailar... y que te contesten
func near_(q:Vector2,r:float)->bool:return yo!=null and yo.p.distance_to(q)<r
func nota_mus(q:Vector2)->void:X.append(Efe.new("nota",q+Vector2(0,-38),"",[Color("ffd860"),Color("80e8ff"),Color("ff90b0"),Color("a8f080")][randi()%4]))
func gesto(g:String)->bool: ## lo hace el que llevas
	if yo==null or yo.est!=Heroe.LIB or yo.agua or yo.pat or yo.reg>0 or j.dlg.act:return false
	Net.game(["ges",g]);_gesto(yo,g);return true
func _gesto(h:Heroe,g:String)->void:
	if not Heroe.GD.has(g):return
	h.gesto(g);var ot_:Heroe=null;var L:=70.
	for x in com+ots+[yo]:
		if x==null or x==h or x.est!=Heroe.LIB:continue
		if x.p.distance_to(h.p)<L:L=x.p.distance_to(h.p);ot_=x
	match g:
		"chc":
			if ot_:
				h.f=(ot_.p-h.p).normalized();ot_.f=-h.f;if ot_.mod==1:ot_.gesto("chc");ot_.sit=h.p+h.f*19.;ot_.sitk=120
				var m_:=(h.p+ot_.p)*.5;despues(14,func():Snd.sfx("palma",0.,1.,.05,m_);fx("zas",m_+Vector2(0,-30),Color(1,.95,.7)))
			else:h.gesto("sal")
		"bai":for i in com.size():if com[i].est==Heroe.LIB and com[i].p.distance_to(h.p)<110.:com[i].gesto("bai",30+i*34+randi()%20)
		"ris":for i in com.size():if com[i].est==Heroe.LIB and com[i].p.distance_to(h.p)<90. and randf()<.7:com[i].gesto("ris",24+i*22)
		"sal":if ot_ and ot_.mod==1:ot_.gesto("sal",26)
		"que":if ot_ and ot_.mod==1:ot_.gesto("ris" if randf()<.5 else "apl",46)
	var c_:=0
	for x in N:
		if x.p.distance_to(h.p)>96. or x.sp=="gato" or x.mie>0:continue
		x.responde(g,h,18+c_*16);c_+=1
		if c_>=6:break
	if g in["que","ind"] and manda(): ## a los bichos tambien se les puede llamar la atencion
		for b in E.values():if b is Bicho and not b.jefe and not b.despi and b.p.distance_to(h.p)<130. and not b.intocable():b.sos=1.;break
var des_:=[];var mop_:={}
func despues(k:int,c:Callable)->void:des_.append([n+k,c])
func _despues()->void:
	for x in des_:if n>=int(x[0]):x[1].call()
	des_=des_.filter(func(x):return n<int(x[0]))
var gan_:=0
func _celebra()->void: ## cae el ultimo de la cuadrilla: cada uno lo celebra a su manera
	if n-gan_<1500 or jefe!=null:return
	for b in E.values():if b is Bicho and b.hp>0. and b.despi and b.p.distance_to(yo.p)<260.:return
	gan_=n;if solo():lento_=36
	despues(50,func():
		for b in E.values():if b is Bicho and b.hp>0. and b.despi and b.p.distance_to(yo.p)<260.:return
		for i in com.size():if com[i].est==Heroe.LIB:com[i].gesto("vic" if (i+n)%3!=2 else "apl",i*13)
		if yo.est==Heroe.LIB and yo.sv.length()<.3:yo.gesto("vic"))
# ==================================================================== lo que piden los jugadores
func pide(a:Array)->void:
	if manda():_haz(a,yo)
	else:Net.game(["pide",a])
func ropa(h:String)->String:var r_:=int(est.get("rop",{}).get(h,0));return "p_"+h if r_<1 or r_>4 else "p_%s_%d"%[h,r_] ## la ropa que lleva puesta cada uno
func vespino()->String:var r_:=int(str(est.get("mot","")));return "vespino" if r_<1 or r_>5 else "vespino%d"%r_
var posa=null ## modo foto: los cinco donde se les ponga
func toca_est()->void:est_s=true
func _haz(a:Array,h:Heroe)->void: ## solo se ejecuta en quien manda
	match a[0]:
		"cosa":var c=CK.get(a[1]);if c:_cosa(c,a[2],a,h)
		"premio":azar(Vector2(a[1],a[2]),1.)
		"rop":if str(a[1]) in Dat.HE:est.rop[str(a[1])]=clampi(int(a[2]),0,4);toca_est()
		"mot":est.mot=str(clampi(int(a[1]),0,5));toca_est()
		"coge":
			if not dr.has(int(a[2])):return
			dr.erase(int(a[2]));Net.game(["nodro",a[2]]);var m:=2 if int(est.eq.get("anillo",0))==4 else 1
			if a[1]=="duro":duros(1*m)
			if a[1]=="billete":duros(10*m)
			if a[1]=="mun":est.mun=mini(99,int(est.get("mun",0))+4);toca_est()
			if a[1]=="pet":est.pet=mini(int(est.petmax),int(est.pet)+3);toca_est()
		"pet":est.pet=maxi(0,int(est.pet)-1);toca_est()
		"gasta":
			if int(est.inv.get(a[1],0))>0:
				est.inv[a[1]]=int(est.inv[a[1]])-1;if est.inv[a[1]]<=0:est.inv.erase(a[1]);if est.obj==a[1]:est.obj=""
			toca_est()
		"roba":
			var q:=mini(int(est.duros),int(a[2]));est.duros=int(est.duros)-q;toca_est();var b=E.get(int(a[1]));if b:b.robado=maxi(1,q)
		"compra":Guion.compra(str(a[1]),h)
		"juego":jue.pon(str(a[1]),int(a[2]))
		"deja":jue.deja()
		"col":if jefe is Coloso:jefe._dice("monta",Vector2.ZERO)
		"paga":duros(-clampi(int(a[1]),0,200))
		"gana":duros(clampi(int(a[2]),0,120));est.fl["mj_"+str(a[1])]=int(est.fl.get("mj_"+str(a[1]),0))+1;toca_est()
		"tinte":
			if not est.has("tin"):est.tin={}
			est.tin[str(a[1])]=int(a[2]);toca_est()
		"habla":Guion.habla(str(a[1]),h)
		"eq":est.eq[a[1]]=a[2];toca_est()
		"obj":est.obj=a[1];toca_est()
		"act":
			if a[1] in est.grupo and h.h!=a[1] and not lleva(str(a[1])):
				if h==yo:est.act=a[1]
				else:est.red[str(h.pid)]=a[1]
				toca_est();_relevo(h,a[1])
		"mejora":Guion.mejora(str(a[1]))
		"cura2":
			if yo.h in[a[1],a[2]]:yo.cura(1.)
			Net.game(["curad",[a[1],a[2]]])
		"dim":_dim(h)
		"parada":if not a[1] in est.par:est.par.append(a[1]);toca_est()
		"coa":Guion.coa(str(a[1]))
		"entra":Guion.entra(str(a[1]),h)
		"sale":Guion.sale(h,str(a[1]) if a.size()>1 else "")
		"zona":if not a[1] in est.zon:est.zon.append(a[1]);toca_est()
		"levanta":
			var o:=de_pid(int(a[1]))
			if o==yo:yo.rev=1.
			elif o!=null:Net.a_uno(o.pid,["arriba"])
func duros(q:int)->void:est.duros=maxi(0,mini(9999,int(est.duros)+q));toca_est()
func marca(k:String)->void:est.ab[k]=1;toca_est()
func _cosa(c:Cosa,ac:String,a:Array,h:Heroe)->void:
	var k:="%s:%s"%[map.id,c.clave]
	match ac:
		"rompe":
			if c.s!=0:return
			c.s=1;c.libera();Snd.sfx("rompe" if c.t!="olla" else "olla",-3.,1.,.05,c.p)
			for i in(1 if c.a==1 else 4):fx("humo",c.p+Vector2(randf_range(-10,10)*(c.a-1),-8-randf()*12*(c.a-1)))
			if c.t=="olla":azar(c.p,.6)
			elif c.t=="rocon" or c.t=="roca" and not map.ciudad:marca(k)
			if c.t=="rocon":azar(c.p,.8)
		"abre":
			if c.s!=0:return
			c.s=1;marca(k);Snd.sfx("puerta")
			if c.t!="entrada":c.libera()
			elif not Guion.abierta(str(c.d.to)):c.s=0;c.d.g=""
			fx("humo",c.p+Vector2(0,-14))
			if c.d.get("k","")=="g" or c.t=="entrada":sacude(4.);Snd.sfx("secreto")
		"llave":
			if c.s!=0:return
			if c.d.k=="k" and int(est.llaves.get(map.id,0))>0:est.llaves[map.id]=int(est.llaves[map.id])-1
			elif c.d.k=="j" and est.llavon.has(map.id):pass
			else:return
			c.s=1;c.libera();marca(k);Snd.sfx("cerrojo")
		"cofre":
			if c.s!=0:return
			c.s=1;marca(k);Snd.sfx("cofre");Guion.da(str(c.d.q),h)
		"act":
			match c.t:
				"inter","palanca","antorcha","cristal","molino":
					if c.s==1:return
					c.s=1;c.fl=6;Snd.sfx({antorcha="fuego",cristal="cristal",molino="viento"}.get(c.t,"clic"))
					if c.t=="palanca":_vacia(c.sala);Snd.sfx("desagua");Net.game(["vac",c.sala])
				"prisa":
					if c.s==1:return
					c.s=1;Snd.sfx("clic");if prisa_t<=0:prisa_t=205
		"quema":if c.s==0:c.s=2;c.k=34;c.libera();marca(k);Snd.sfx("fuego")
		"emp":
			var D:=Vector2i(int(a[3]),int(a[4]));if c.des!=Vector2.ZERO:return
			if c.t=="bloqueg" and str(a[5])!="jose":return
			for q in c.casillas():
				var w:Vector2i=q+D;if w in c.casillas():continue
				var o=map.oc.get(w);if map.c(w.x,w.y)!=0 or(o!=null and not o.t in["placa","placag","prisa","pinchos","gemela"]):Snd.sfx("no",-10.);return
				if c.sala!="" and sala_de(Vector2(w.x*16+8,w.y*16+8))!=c.sala:return
				var oo:Dictionary=map.js.salas.get(c.sala,{}) if map.js.has("salas") else {}
				if not oo.is_empty() and(w.x<int(oo.x)+2 or w.x>int(oo.x)+17 or w.y<int(oo.y)+2 or w.y>int(oo.y)+9):return
			c.libera();c.c+=D;c._pos();_reocupa();c.ocupa();c.des=Vector2(-D*16);Snd.sfx("arrastra",-4.)
	Net.game(["cos",c.clave+c.t if ac!="emp" else CK.find_key(c),c.s,c.c.x,c.c.y,c.k])
func _reocupa()->void:for c in C:if c.t in["placa","placag","prisa","pinchos","gemela"]:c.ocupa()
func empuja(h:Heroe,D:Vector2i)->void: ## lleva un rato apretando contra algo
	var q:=Mapa.ce(h.p+Vector2(D)*11.+Vector2(0,-3));var c=map.oc.get(q)
	if c==null:
		for w in[Vector2i(0,0)]+([Vector2i(1,0),Vector2i(-1,0)] if D.x==0 else [Vector2i(0,1),Vector2i(0,-1)]):
			c=map.oc.get(q+w);if c!=null and c.t in["puerta","casa","entrada"]:break
			c=null
	if c==null:return
	var k:String=CK.find_key(c)
	match c.t:
		"bloque":pide(["cosa",k,"emp",D.x,D.y,h.h])
		"bloqueg":
			if h.h=="jose":pide(["cosa",k,"emp",D.x,D.y,h.h])
			elif n-toque>240:toque=n;j.charla.pon("pesa")
		"puerta":
			if c.s==0:
				if c.d.k=="k" and int(est.llaves.get(map.id,0))>0 or c.d.k=="j" and est.llavon.has(map.id):pide(["cosa",k,"llave"])
				elif n-toque>200:toque=n;Snd.sfx("no");hud.aviso({k="Cerrada. Hace falta una llave.",j="Pide el llavón de esta mazmorra.",v="Una reja. Algo en esta sala la abre.",g="La pared está rajada. Un petardo o un mazazo de Fran.",s="Sellada."}[c.d.k])
		"casa","entrada":
			if D.y<0 and n-toque>30:toque=n;pide(["entra",c.d.to])
		"rocon","roca":
			if n-toque>240:toque=n;hud.aviso("Roca rajada. Fran la parte de un mazazo.")
		"raiz":if n-toque>240:toque=n;hud.aviso("Raíces secas. Con fuego se quitan.")
		"rendija":if n-toque>240:toque=n;hud.aviso("Una rendija. Solo cabe Joaquín, y corriendo.")
func contexto()->void: ## que haria el boton de atacar aqui delante
	ctx="";ctx_o=null
	if quieto() or yo.caido() or jue and jue.on!="":return
	for o in ots:if o.caido() and not o.lejos and o.p.distance_to(yo.p)<26.:ctx="LEVANTAR";ctx_o=o;return
	if yo.tej>0.:azo.contexto(yo);return
	var q:=yo.p+yo.f*13.+Vector2(0,-4);var L:=25.
	var pelea:=cerca(yo.p,46.)!=null ## con un bicho encima el boton pega, no saluda
	for g in N if not pelea else []:
		var d:float=g.p.distance_to(yo.p+yo.f*8.);if g.habla!="" and d<L:L=d;ctx="HABLAR";ctx_o=g
	if ctx!="":return
	if map.id=="r" and not pelea and yo.est==Heroe.LIB and yo.vel_.length()<.3:
		var a:=Vida.mimo(yo.p+yo.f*8.);if a:ctx="ACARICIAR";ctx_o=a;return
	if map.ciudad and not pelea and not yo.pat and yo.est==Heroe.LIB:
		var mi:=moto_en(yo.p+yo.f*8.);if mi>=0:ctx="MONTAR";ctx_o=mi;return
	for c in C:
		if absf(c.p.x-q.x)<c.a*8.+8. and absf(c.p.y-c.b*8.-q.y)<c.b*8.+9.:
			if c.t=="cofre" and c.s==0:ctx="ABRIR"
			elif pelea:continue
			elif c.t=="cartel":ctx="LEER"
			elif c.t=="tienda":ctx="COMPRAR"
			elif c.t=="parada":ctx="COA"
			elif c.t=="banco":ctx="DESCANSAR" if not yo.sen else ""
			elif c.d.has("ct") and not(jefe!=null and c.d.has("jue")):ctx=str(c.d.ct)
			if ctx!="":ctx_o=c;return
	if azo.contexto(yo):return
	if not pelea and not yo.pat and yo.est==Heroe.LIB and yo.reg<=0:
		var r_:=_rebuscable(yo.p+yo.f*10.);if r_.size()>0:ctx="REGISTRAR";ctx_o=r_
func accion(_h:Heroe)->bool:
	contexto()
	if ctx_o==null:return false
	if ctx=="LEVANTAR":return true
	if ctx_o is Array and ctx_o.size()>1 and ctx in["SUBIR","BAJAR","ENDEREZAR"]:azo.usa(yo,ctx_o);return true
	if ctx_o is Fiesta.Bulto:
		if ctx_o.d.has("jue"):jue.propone(ctx_o.d)
		else:fiesta.usa(ctx_o)
		return true
	if ctx=="MONTAR":yo.monta(int(ctx_o));return true
	if ctx=="REGISTRAR":yo.reg=Heroe.REG;yo.f=(ctx_o[1]-yo.p).normalized();return true
	if ctx=="ACARICIAR":ctx_o.acaricia();return true
	if ctx=="HABLAR":ctx_o.mira(yo.p);if ctx_o.fijo:pide(["habla",ctx_o.id_])
	if ctx=="HABLAR" and not ctx_o.fijo:ctx_o.frase()
	if ctx=="ABRIR":
		if ctx_o.k<=0 or true:pide(["cosa",CK.find_key(ctx_o),"cofre"])
	if ctx=="LEER":j.lee_cartel(str(ctx_o.d.txt))
	if ctx=="COMPRAR":j.menu.abre("tienda")
	if ctx=="COA":j.menu.abre("coa")
	if ctx=="DESCANSAR":descansa(ctx_o)
	return true
func descansa(c:Cosa)->void: ## alrededor del fuego: se cura, se guarda y pasa el rato
	fuego=Vector2(c.c.x*16+8,c.c.y*16+8);yo.hp=yo.vmax();yo.nv=yo.nmax();Snd.sfx("descansa");hud.aviso("Descansáis. Partida guardada.");j.guarda(true);cans=0;yo.f=(fuego-yo.p).normalized()
	if solo():yo.sen=true;yo.vel_=Vector2.ZERO;if j.charla:j.charla.pon("fuego")
# ==================================================================== objetos y relevo
func cuantos(o:String)->int:return int(est.pet) if o=="petardos" else(int(est.get("mun",0)) if o in["escopeta","garbancera"] else int(est.inv.get(o,1)))
## ---------------------------------------------------------------- tiros: corchos de feria y garbanzos
var motos:=[];var man:=[];var mani:=0;var hqs:=[];var reb:={};var fuego:=Vector2.ZERO;var cans:=0
func rayo_(q:Vector2,d:Vector2,L:float)->float: ## hasta donde llega en linea recta
	var s:=0.
	while s<L:
		s+=6.;var c:=Mapa.ce(q+d*s);var k:=map.c(c.x,c.y)
		if yo.tej>0.:
			if azo.alto_casa(c.x,c.y)>yo.tej+22.:return s-6.
			continue
		if k==1 and(not map.ciudad or map.te(c.x,c.y)==8):return s-6.
		var o=map.oc.get(c);if o!=null and o.t in["puerta","rocon","roca","bloque","bloqueg","casa","entrada"] and o.solida(Ent.VUELA,yo):return s-4.
	return L
func a_tiro(q:Vector2,w:Vector2)->bool:var d:=w-q;return rayo_(q,d.normalized(),d.length())>d.length()-14.
func dispara(h:Heroe,o:String,d:Vector2)->void:
	_fogon(h,o,d);Net.game(["tir",o,d.x,d.y]);toca_est()
	if o=="escopeta":
		var A:=E.values();var da:=0
		for b in A:
			if b.hp<=0. or b.intocable() or absf(b.tej-h.tej)>26.:continue
			var w:Vector2=b.p+Vector2(0,-4)-h.p;var L:=w.length()-(18. if b.jefe else 0.);var an:=absf(d.angle_to(w))
			if L>100. or an>.40+(8./maxf(14.,L)) or not a_tiro(h.p,b.p):continue
			var k:=clampf(1.25-L/105.,.30,1.);da+=1;golpea(b,(5.5+int(est.cap)*.95)*k*h.dat.atk,d.slerp(w.normalized(),.5).normalized()*(5.+7.5*k),"escopeta",h);tinta(b.p,d,4+int(k*5.))
		rompe(h.p+d*30.+Vector2(0,-4),17.,"escopeta");rompe(h.p+d*62.+Vector2(0,-4),15.,"escopeta");sacude(4.5);vis.pat_=-d*5.;G.vib(40)
		if da>1:cong=maxi(cong,5)
		for c in C:if c.t=="cristal" and c.s==0 and absf(d.angle_to(c.p+Vector2(0,-8)-h.p))<.3 and c.p.distance_to(h.p)<100.:cristal(c.p+Vector2(0,-8))
	else:
		var x:=Proy.new("garbanzo",h.boca()+Vector2(0,-9),d.rotated(randf_range(-.07,.07))*7.4,1.1+int(est.cap)*.24,27);x.de=1;x.due=h;P.append(x);vis.pat_=-d*1.3
func _fogon(h:Heroe,o:String,d:Vector2)->void:
	var q:=h.p+d*(23. if o=="escopeta" else 20.)+d.orthogonal()*2.5;var e:=Efe.new("fogon",q);e.giro=d.angle();e.ra=1. if o=="escopeta" else .55;X.append(e)
	if o=="escopeta":
		for i in 8:var g:=d.rotated(randf_range(-.34,.34));var L:=rayo_(h.p,g,randf_range(70.,112.));var t_:=Efe.new("corcho",q);t_.giro=g.angle();t_.ra=maxf(10.,L-20.);X.append(t_)
		Snd.sfx("escopeta",0.,1.,.04,h.p)
	else:Snd.sfx("garbanzo",-7.,1.,.10,h.p)
## ---------------------------------------------------------------- lo que queda en el suelo: tinta y rodadas
func mancha(q:Vector2,r:float,k:=-1,g:=-1.)->void:
	var c:=Mapa.ce(q);if map.c(c.x,c.y)in[1,2,3,4,5]:return
	var m:=[q,r,randf()*TAU if g<0. else g,(randi()%4) if k<0 else k,n]
	if man.size()<170:man.append(m)
	else:man[mani%170]=m
	mani+=1;vis.manchado=true
func tinta(q:Vector2,d:Vector2,m:int)->void: ## salpica: gotas en el aire y luego en el suelo
	var e:=Efe.new("tinta",q+Vector2(0,-10));e.giro=d.angle();e.ex=m;X.append(e)
	for i in m:var w:=d.rotated(randf_range(-.6,.6))*randf_range(8.,15.+m*6.);mancha(q+w,randf_range(1.6,4.2))
func huella(q:Vector2,d:Vector2)->void:mancha(q,5.,4,atan2(d.x,d.y))
## ---------------------------------------------------------------- contenedores y cajas: hay de todo
func _rebuscable(q:Vector2)->Array:
	if not map.ciudad:return []
	for y in range(int(q.y-30)>>7,(int(q.y+30)>>7)+1):
		for x in range(int(q.x-30)>>7,(int(q.x+30)>>7)+1):
			for a in map.PZ.get(Vector2i(x,y),[]):
				if (a[0] in["contenedor_b","cajas","papelera"] or str(a[0]).begins_with("coche") or str(a[0]).begins_with("furgo") or str(a[0]).begins_with("cubo")) and a[1].distance_to(q)<(20. if not str(a[0]).begins_with("coche") else 24.) and float(reb.get(a[1],-9999.))<float(est.t)-420.:return a
	return []
func rebuscado(h:Heroe)->void:
	var a:=_rebuscable(h.p+h.f*10.)
	if a.is_empty():return
	reb[a[1]]=float(est.t);var q:Vector2=h.p+h.f*3.;var r:=randf();var ar:bool=est.inv.has("escopeta") or est.inv.has("garbancera");Snd.sfx("coge",-3.)
	if ar and r<.55:suelta("mun",q)
	elif r<.75:for i in 2+randi()%3:suelta("duro",q)
	elif r<.86:suelta("cana",q)
	elif r<.95:suelta("nervio",q)
	else:
		hud.aviso(["Un zapato. Solo uno. Siempre uno.","Un décimo de lotería de 1994. Sin mirar.","La factura de la luz de otro. Ahí se queda.","Un mando de tele. Sin pilas, claro."][randi()%4]);Snd.sfx("no",-8.)
func moto_en(q:Vector2)->int:
	for i in motos.size():if motos[i][0].distance_to(q)<24.:return i
	return -1
func hay_pelea()->bool:
	for b in E.values():if b.hp>0. and(b.jefe or b.despi) and b.p.distance_to(yo.p)<170.:return true
	return false
func usa(h:Heroe)->bool:
	var o:String=est.obj
	if o=="" or not est.inv.has(o):Snd.sfx("no",-6.);return true
	var q:=h.p+Vector2(0,-8)+h.f*7;var c:float={farol=.5,levante=1.,poniente=1.}.get(o,0.)
	if h.nv<c:Snd.sfx("no");hud.tiembla=12;return true
	var pr:Proy=null
	match o:
		"petardos":
			if int(est.pet)<=0:Snd.sfx("no");hud.aviso("No quedan petardos.");return true
			pide(["pet"]);pr=Proy.new("petardo",h.p+h.f*12,h.f*1.6,3.,90);pr.hw=5.;pr.hh=5.;Snd.sfx("mecha")
		"chancla":
			for x in P:if x.t=="chancla" and x.due==h:return true
			pr=Proy.new("chancla",q,apunta(h,h.f)*4.6,0.,50);Snd.sfx("lanza")
		"tirachinas":pr=Proy.new("piedra",q,apunta(h,h.f)*5.2,2.+int(est.cap)*.55,60);Snd.sfx("goma")
		"cana_p":
			for x in P:if x.t=="anzuelo" and x.due==h:return true
			pr=Proy.new("anzuelo",q,h.f.normalized()*6.4,0.,31);Snd.sfx("lanza",-2.,1.3)
		"farol":pr=Proy.new("llamita",q,h.f.normalized()*4.2,0.,16);Snd.sfx("fuego",-4.)
		"levante":pr=Proy.new("viento",q,h.f.normalized()*4.4,0.,36);Snd.sfx("viento")
		"poniente":pr=Proy.new("escarcha",q,_cuatro(h.f)*3.6,0.,18);Snd.sfx("hielo")
		"patinete":
			if not map.ciudad:Snd.sfx("no");hud.aviso("El patinete, en la calle. Aquí dentro resbala.");return true
			if h.agua:return true
			h.pat=not h.pat;h.vel_*=.5;Snd.sfx("salto" if not h.pat else "esprint",-6.);fx("polvo",h.p);return true
		"torcida":
			if not map.ciudad:Snd.sfx("no");hud.aviso("La Brújula Torcida solo gira en la calle.");return true
			pide(["dim"]);h._a(Heroe.OBJ);return true
		"bocata":
			if h.hp>=h.vmax():hud.aviso("Estás lleno. Guárdalo para luego.");return true
			h.cura(8.);pide(["gasta",o]);Snd.sfx("come");h.ens="bocata";h._a(Heroe.ENS);h.k=30;return true
		"termo":h.nv=h.nmax();pide(["gasta",o]);Snd.sfx("come");h.ens="termo";h._a(Heroe.ENS);h.k=30;return true
		_:return true
	h.nv-=c;pr.de=1;pr.due=h;P.append(pr);h._a(Heroe.OBJ);Net.game(["pro",pr.t,pr.p.x,pr.p.y,pr.v.x,pr.v.y,pr.vida]);return true
func _cuatro(f:Vector2)->Vector2:return Vector2(signf(f.x),0) if absf(f.x)>absf(f.y) else Vector2(0,signf(f.y))
func objs()->Array:
	var o:=[]
	for k in["escopeta","garbancera","petardos","chancla","tirachinas","cana_p","farol","levante","poniente","torcida","patinete","bocata","termo"]:if est.inv.has(k):o.append(k)
	return o
func sig_obj()->void:
	var o:=objs();if o.size()>0:pide(["obj",o[(o.find(est.obj)+1)%o.size()]]);Snd.sfx("menu",-6.)
func relevo(d:int)->void:
	if jue and jue.on!="":return
	if est.grupo.size()<2 or n-rel<14:return
	rel=n;var i:int=est.grupo.find(yo.h)
	for q in est.grupo.size():
		i=wrapi(i+d,0,est.grupo.size());var h:String=est.grupo[i]
		if not lleva(h):
			pide(["act",h])
			if not manda():_relevo(yo,h)
			return
func _relevo(h:Heroe,q:String)->void:
	if h.h==q:return
	var a:=h.h;h.pon(q)
	if h==yo:
		Snd.sfx("relevo",-3.);fx("aro",h.p+Vector2(0,-10));voz(q,"rel",.5);texto(Dat.H[q].n,h.p+Vector2(0,-36),Dat.H[q].col.lightened(.3))
	for c in com:if c.h==q:c.pon(a)
	sincro()
func _dim(h:Heroe)->void:
	if not map.ciudad or est.cap<3 or cerrada!="" or arena.size()>0:return
	var o:=Mapa.de("a" if map.id=="r" else "r");var g:=map;var c0:=Mapa.ce(h.p-Vector2(0,3));var mejor=null
	for r in 5:
		for y in range(-r,r+1):
			for x in range(-r,r+1):
				if maxi(absi(x),absi(y))!=r:continue
				var c:=c0+Vector2i(x,y);if mejor==null and o.c(c.x,c.y)==0 and o.c(c.x,c.y+1)!=1:mejor=c
		if mejor!=null:break
	if mejor==null:Snd.sfx("no");Net.game(["avi","Al otro lado no hay sitio aquí. Prueba unos pasos más allá."]);hud.aviso("Al otro lado no hay sitio aquí. Prueba unos pasos más allá.");map=g;return
	Snd.sfx("dimension");var q:=Mapa.px(mejor);Net.game(["va",o.id,q.x,q.y,1]);_va(o.id,q,false,true);Guion.evento("dim",o.id)
# ==================================================================== bucle
func _physics_process(dt:float)->void:
	if map==null or yo==null or not j.jugando:return
	n+=1;var qq:=quieto() or jue!=null and jue.para();yo.b=0 if qq else G.bits();yo.eje=Vector2.ZERO if qq else(G.eje() if G.bot!=null else vis.a_paso(G.eje()))
	if j.pausado():return
	if des_.size()>0:_despues()
	if n%60==0:Guion.segundo()
	if n%15==0 and manda():
		for h in jugs():
			if h.mot==1 and mop_.has(h.pid) and h.p.distance_to(mop_[h.pid])<140.:Guion.rueda(h.p.distance_to(mop_[h.pid])/8.)
			mop_[h.pid]=h.p
	if not foto.is_empty():
		foto.n+=1;if foto.n>FT:foto={}
	vis.cam();if rayo>0:rayo-=1
	if cong>0:cong-=1;return
	if lento_>0:
		lento_-=1;if fin_>0:fin_-=1
		if (lento_%3 if fin_<=0 else lento_%2)!=0:return
	congel=j.ocupado() or not foto.is_empty() or j.ocupados()>ots.size()/2 ## con uno de dos basta para esperar; con mas, hace falta la mitad
	est.t=float(est.t)+dt
	if yo.sen:cans+=1
	if not congel:est.hora=fmod(float(est.hora)+dt/26.*(1. if not yo.sen or cans<70 or ots.size()>0 else 26.),24.)
	yo.upd()
	for o in ots:o.upd()
	for c in com:c.upd()
	for g in N:g.upd()
	Vida.tick()
	for c in C:c.upd()
	for x in X:x.upd()
	X=X.filter(func(x):return not x.fin);rom.upd();azo.upd()
	if not congel and not trans:
		for i in E.keys():
			var b=E.get(i)
			if b:b.upd();if not yo.caido():_choca(b)
		for x in P:x.upd()
		P=P.filter(func(x):return not x.fin);_trampas()
	_tiempo();if fiesta and not trans:fiesta.tick()
	if jue and not trans:jue.tick()
	if n%60==0:
		for k in hielo.keys():if hielo[k]<n:hielo.erase(k)
	if apagon>0:apagon-=1
	_sala()
	if manda():_reglas()
	if not trans:Guion.tick(self)
	if n%4==0:contexto()
	if ctx=="LEVANTAR" and ctx_o is Heroe and G.bits()&G.ATQ:
		ctx_o.rev=minf(1.,ctx_o.rev+.011);if ctx_o.rev>=1.:ctx_o.rev=0.;pide(["levanta",ctx_o.pid])
	if est_s and n-est_t>12:est_s=false;est_t=n;Net.game(["est",est])
	Net.foto(self)
	if n%1800==0 and not quieto():j.guarda()
	if n%40==0 and j.menu.pag=="":j.musica()
func _choca(b:Bicho)->void:
	var d:=b.toca_dano();if d<=0. or yo.mod!=0 or absf(b.tej-yo.tej)>20. or yo.est in[Heroe.SUB,Heroe.SAL]:return
	var r:=20. if b.jefe else 9.;var q:=yo.p-b.p
	if absf(q.x)<r+3. and absf(q.y+(8. if b.jefe else 0.))<r*.8+2. and b.z<16.:
		if b.con=="ladron" and b.robado==0 and int(est.duros)>0:
			b.robado=1;pide(["roba",b.id,8+int(est.cap)*3]);Snd.sfx("roba");texto("¡MIS DUROS!",yo.p+Vector2(0,-34),Color("ff8060"))
		yo.dano(d,b.p)
func _trampas()->void:
	var q:=Mapa.ce(yo.p-Vector2(0,3));var c=map.oc.get(q);var m:=n%130
	if pin!=(m>66):pin=m>66;if pin and C.any(func(x):return x.t=="pinchos" and x.sala==sala):Snd.sfx("pinchos",-12.)
	if c and c.t=="pinchos" and pin and not(yo.est==Heroe.DON and yo.h=="joserra"):yo.dano(1.+int(est.cap)*.12,yo.p-yo.f*6,"suelo")
	for x in C:
		if x.sala!=sala and x.t!="salida":continue
		if x.t=="llama": ## chorro que cruza la sala
			var D:Vector2={">":Vector2(1,0),"<":Vector2(-1,0),"v":Vector2(0,1)}[x.d.k];var f:=(n+int(x.c.y)*17)%170
			if f==60:Snd.sfx("fuego",-8.)
			if f>60:
				if n%5==0:var pr:=Proy.new("llama",Vector2(x.c.x*16+8,x.c.y*16+8)+D*10,D*4.4,1.+int(est.cap)*.12,60);pr.hh=1.;P.append(pr)
		if x.t=="ojo" and x.k<=0 and manda() and not ab("S:%s:%s"%[map.id,sala]):
			x.k=100;var h:=obj(x.p);if h:var o:Vector2=x.p+Vector2(0,-8);tira("orbe",o,(h.p+Vector2(0,-9)-o).normalized()*2.3,1.+int(est.cap)*.1,150);Snd.sfx("escupe",-6.)
		if x.t=="portal" and Mapa.ce(yo.p-Vector2(0,3))==x.c and n-cierre>50 and yo.est!=Heroe.FUE:
			for y in C:
				if y!=x and y.t=="portal" and y.d.k==x.d.k and y.sala==x.sala:
					cierre=n;yo.p=Mapa.px(y.c);yo.rast=[];fx("aro",yo.p);Snd.sfx("portal");for a in com:a.p=yo.p
					return
		if x.t=="prisa" and x.s==0 and Mapa.ce(yo.p-Vector2(0,3))==x.c:pide(["cosa",CK.find_key(x),"act"]);x.s=1 if not manda() else x.s
		if x.t=="salida" and map.id!="casas" and yo.p.y>x.c.y*16+9 and yo.p.y<x.c.y*16+64 and absf(yo.p.x-(x.c.x*16+16))<18. and not trans and yo.est==Heroe.LIB:pide(["sale"])
	if map.id=="casas" and not trans:
		for x in C:if x.t=="salida" and x.sala==sala and yo.p.y>x.c.y*16+9:pide(["sale"])
var pj:={} ## mazmorra -> sitio seguro a la puerta de su jefe
func hay_jefe(s:String)->bool:
	if map.id=="d8" and s=="H" and Guion.paso()[5]=="umbral":return true
	for e in map.js.ent if map.js.has("ent") else []:if e.t=="jefe" and e.s==s and not ab("J:%s:%s"%[map.id,e.k]):return true
	return false
func _antes_jefe(s:String)->void:
	if map.ciudad or not hay_jefe(s):return
	for a in yo.rast:
		var q:Vector2=a[0]
		if sala_de(q)==sala and sala!="" and q.distance_to(yo.p)>34. and yo.cabe(q,Ent.AND):pj[map.id]=q;return
func _sala()->void:
	if map.js.has("salas"):
		var s:=sala_de(yo.p)
		if s!="" and s!=sala:_antes_jefe(s);sala=s;P=P.filter(func(x):return x.de==1);if not map.id+":"+s in est.sal:est.sal.append(map.id+":"+s)
	elif n%12==0:
		var c:=Mapa.ce(yo.p);var z:String=Dat.REG[map.re(c.x,c.y)]
		if z!=zona_n:
			var a:=zona_n;zona_n=z;if z!="mar":hud.zona((Dat.RA if map.id=="a" else Dat.RN)[z],a=="");j.musica()
			if not z in est.zon:pide(["zona",z])
		var k:=map.calle(c.x,c.y);var L:=130.;_postal()
		for a in map.js.get("rot",[]): ## al pasar junto a un edificio con nombre, sale el suyo en vez del de la calle
			if absf(a[1]-yo.p.x)<130. and absf(a[2]-yo.p.y)<130.:var d:=Vector2(a[1],a[2]).distance_to(yo.p)-float(a[3]);if d<minf(L,34.):L=d;k=a[0]
		if k!="" and k!=calle_n:calle_n=k;hud.calle(k)
func _reglas()->void:
	if prisa_t>0:
		prisa_t-=1;if prisa_t%20==0:Snd.sfx("tac",-6.)
		if prisa_t==0:
			for c in C:if c.t=="prisa" and c.sala==sala and not ab("S:%s:%s"%[map.id,c.sala]):c.s=0;Net.game(["cos",CK.find_key(c),0,c.c.x,c.c.y,0])
			Snd.sfx("no")
	if map.js.has("salas") and map.id!="casas":
		var S:={}
		for h in jugs():if not h.lejos:S[sala_de(h.p)]=1
		for s in act.keys():
			if not S.has(s):
				act.erase(s);for b in E.values():if b.sala==s and not b.jefe:E.erase(b.id);Net.game(["mue",b.id,1])
		for s in S:
			if s=="":continue
			if not act.has(s):_abre_sala(s)
			_mira_sala(s)
		if jefe==null and cerrada=="":
			for e in map.js.ent:
				if e.t=="jefe" and S.has(e.s) and not ab("J:%s:%s"%[map.id,e.k]):
					var o:Dictionary=map.js.salas[e.s];var R:=Rect2(int(o.x)*16+40,int(o.y)*16+40,240,100)
					if jugs().any(func(h):return R.has_point(h.p) and sala_de(h.p)==e.s) and not quieto() and not Guion.antes(str(e.k)):_pon_jefe(str(e.k),Vector2(int(e.x)*16+16,int(e.y)*16+22),str(e.s))
	elif map.ciudad:
		if n%24==0 and not quieto():_brota()
func _abre_sala(s:String)->void:
	act[s]=0;var i:=0;var o:Dictionary=map.js.salas[s];var so:=ab("S:%s:%s"%[map.id,s])
	if not so: ## los bloques vuelven a su sitio
		for c in C:
			if c.sala==s and c.t in["bloque","bloqueg"] and c.c!=c.ini:c.libera();c.c=c.ini;c._pos();_reocupa();c.ocupa();Net.game(["cos",CK.find_key(c),c.s,c.c.x,c.c.y,0])
	if o.has("desafio") or o.get("si","")=="mata" and so:return
	for e in map.js.ent:
		if e.t=="ene" and e.s==s:
			var L:Array=map.js.e if e.k=="e" else map.js.E
			if L.is_empty():L=map.js.e
			i+=1;cria(L[(int(e.x)*7+int(e.y)*13+i)%L.size()] if e.k=="e" else L[(int(e.x)+int(e.y))%L.size()],Vector2(int(e.x)*16+8,int(e.y)*16+12),s);act[s]+=1
func _mira_sala(s:String)->void:
	var o:Dictionary=map.js.salas[s];var viv:=0
	for b in E.values():if b.sala==s and not b.jefe and not b.hijo:viv+=1
	if act[s]>0 and viv==0:
		act[s]=-1;var k:="V:%s:%s"%[map.id,s]
		if not ab(k):
			marca(k);var m:=0;for x in est.ab:if str(x).begins_with("V:%s:"%map.id):m+=1
			if map.id.begins_with("d"):
				if m==1:Guion.da("plano",yo)
				elif m==2:Guion.da("brujula",yo)
	if not o.has("si") or ab("S:%s:%s"%[map.id,s]):return
	var ok:=false
	match o.si:
		"mata":ok=act[s]==-1
		"inter":ok=_todos(s,["inter","palanca","molino"])
		"antorchas":ok=_todos(s,["antorcha"])
		"cristales":ok=_todos(s,["cristal"])
		"prisa":ok=_todos(s,["prisa"])
		"placas":
			ok=true
			for c in C:
				if c.sala!=s or not c.t in["placa","placag"]:continue
				var pi:=false
				for x in C:if x.sala==s and(x.t=="bloque" and c.t=="placa" or x.t=="bloqueg" and c.t=="placag") and x.c==c.c:pi=true
				if c.t=="placa":for h in jugs():if Mapa.ce(h.p-Vector2(0,3))==c.c:pi=true
				if pi!=(c.s==1):c.s=1 if pi else 0;Snd.sfx("clic",-6.);Net.game(["cos",CK.find_key(c),c.s,c.c.x,c.c.y,0])
				ok=ok and pi
	if ok:resuelve(s)
func _todos(s:String,T_:Array)->bool:
	var m:=0
	for c in C:
		if c.sala==s and c.t in T_:
			m+=1;if c.s!=1:return false
	return m>0
func resuelve(s:String)->void:marca("S:%s:%s"%[map.id,s]);Net.game(["res",s]);_resuelve(s);j.charla.pon("puzle")
func _resuelve(s:String)->void:
	prisa_t=0;Snd.sfx("resuelto");_puente(s);map.sucio=true
	for c in C:
		if c.sala!=s and str(c.d.get("s",""))!=s:continue
		if c.t=="puerta" and c.d.k=="v" and c.s==0:c.s=1;c.libera();fx("humo",c.p+Vector2(0,-14));Snd.sfx("puerta")
		if c.t=="cofre" and c.s==2:c.s=0;c.k=24;c.ocupa();foco=[c.p,90]
# ==================================================================== jefes
func _pon_jefe(k:String,q:Vector2,s:String)->Jefe:
	if jefe:return jefe
	var b:=cria(k,q,s) as Jefe;jefe=b;b.cen=q;cerrada=s;Net.game(["jef",b.id,k,q.x,q.y,s]);_intro(b);return b
func _intro(b:Jefe)->void:Snd.sfx("ruge");hud.jefe(b);j.musica();sacude(4.);j.charla.jefe(b.t)
func jefe_cae(b:Jefe)->void:Net.game(["jca",b.id]);_jcae(b)
func _jcae(b:Jefe)->void:
	Snd.para();P=[];cong=14;sacude(8.);j.destello(.6);golpe_final(b.p,.26,100)
	for e in E.values():if not e.jefe:E.erase(e.id);fx("humo",e.p)
	b.hp=0.
func jefe_muerto(b:Jefe)->void:
	var k:="J:%s:%s"%[map.id,b.t];E.erase(b.id);jefe=null;cerrada="";arena=[];marca(k);Net.game(["jmu",b.id]);_jmu();if b.sala!="":resuelve(b.sala)
	Guion.jefe(b)
func _jmu()->void:
	if int(est.get("vuel",1))>1:Album.ini();Album.d.sob+=1;Album.graba();hud.aviso("El jefe llevaba un sobre de cromos.")
	var gig_:=jefe is Coloso;jefe=null;cerrada="";arena=[];hud.jefe(null);Snd.sfx("victoria_c");yo.hp=yo.vmax();j.musica();j.charla.tras("tras_jefe" if not gig_ else "tras_faro",200)
func cae_heroe(h:Heroe)->void:Snd.sfx("cae_h");j.charla.pon("caido")
func derrota()->void:j.derrota()
# ==================================================================== la calle: manchas del Umbral en sitios fijos
## la ciudad esta tranquila; los bichos viven en manchas repartidas y una mancha limpia tarda en volver
const GU:=40 ## casillas por sector: una mancha como mucho cada 640 px, y no en todos
var gua:={};var limp:={}
static func hacen_falta(z:String)->int:return {centro=1,vieja=1,parque=1,paseo=2}.get(z,4) ## manchas que tiene que borrar cada barrio para quedar en calma
func en_calma()->int:return est.cal.keys().filter(func(z):return int(est.cal[z])>=hacen_falta(z)).size()
func noche()->bool:return map.id=="r" and(est.hora<6.5 or est.hora>20.5)
static func dado(x:int,y:int,k:int)->float:return float(((x*73856093)^(y*19349663)^(k*83492791))&0x7fffffff)/2147483647.
func hay_mancha(s:Vector2i)->bool:
	if est.cap==0 or est.fl.has("paz") or int(G.cfg.calle)==0 and map.id=="r" and int(est.cap)<2:return false
	var z:=re_sector(s);if z==0:return false
	var pr:=.70 if map.id=="a" else(.44+.012*int(est.cap))*(1.25 if noche() else 1.)
	pr*=[.5,1.,1.6][int(G.cfg.calle)];if map.id=="r" and int(est.cal.get(Dat.REG[z],0))>=hacen_falta(Dat.REG[z]):pr*=.35
	return dado(s.x,s.y,11 if map.id=="r" else 12)<pr
func re_sector(s:Vector2i)->int:return map.re(s.x*GU+GU/2,s.y*GU+GU/2)
func sitio_mancha(s:Vector2i)->Vector2: ## punto despejado y fijo dentro del sector
	for i in 22:
		var c:=Vector2i(s.x*GU+2+int(dado(s.x,s.y,20+i)*(GU-4)),s.y*GU+2+int(dado(s.x,s.y,50+i)*(GU-4)));var ok:=true
		for y in range(-1,2):for x in range(-1,2):if map.c(c.x+x,c.y+y)!=0 or map.oc.has(c+Vector2i(x,y)):ok=false
		if not ok or not map.te(c.x,c.y)in[2,4,5,7,10,11,13,14,15,16,17,18,20]:continue ## nunca en mitad de la calzada
		var q:=Mapa.px(c)
		for g in N:if g.fijo and g.ini.distance_to(q)<190.:ok=false
		for t in C:if t.t in["tienda","parada","casa","banco","entrada"] and t.p.distance_to(q)<150.:ok=false
		if ok:return q
	return Vector2.ZERO
func _brota()->void:
	if jue and jue.on!="":return
	hor_-=24
	for s in gua.keys(): ## manchas que quedan lejos se guardan
		var g:Dictionary=gua[s]
		if g.has("hor"):for i in g.b:if E.has(i):g.p=E[i].p;break
		var L:=1e9;for h in jugs():L=minf(L,h.p.distance_to(g.p))
		if L>vista().x*.9+160.:
			for i in g.b:if E.has(i):E.erase(i);Net.game(["mue",i,1])
			gua.erase(s);continue
		if not g.hecha:
			var viv:=0;for i in g.b:if E.has(i):viv+=1
			if viv==0:
				if g.has("hor"):j.charla.tras("tras_horda",90)
				g.hecha=true;limp["%s%d,%d"%[map.id,s.x,s.y]]=float(est.t)+540.;_limpia(g)
	if arena.size()>0 or trans:return
	_horda()
	for h in jugs():
		var c0:=Mapa.ce(h.p)/GU
		for y in range(-2,3):
			for x in range(-2,3):
				var s:=c0+Vector2i(x,y);if gua.has(s) or float(limp.get("%s%d,%d"%[map.id,s.x,s.y],0.))>float(est.t) or not hay_mancha(s):continue
				var q:=sitio_mancha(s);if q==Vector2.ZERO:continue
				var L:float=h.p.distance_to(q);if L<(vista().length()*.44 if n>90 else 130.) or L>vista().x*.8:continue
				_mancha(s,q)
var hor_:=3600
func _horda()->void: ## de noche, muy de vez en cuando, una procesion del Umbral cruza la calle: se puede dejar pasar
	if hor_>0 or not noche() or int(est.cap)<2 or est.fl.has("paz") or int(G.cfg.calle)==0 or jefe!=null or j.est.mapa!="r" or not foto.is_empty() or yo.sen or cerca(yo.p,200.)!=null or gua.keys().any(func(s):return gua[s].has("hor")):return
	hor_=1200;if randf()<.5 or map.re(int(yo.p.x/16),int(yo.p.y/16))==0:return
	for i in 24:
		var u:=Vector2.from_angle(randf()*TAU);var q:=yo.p+u*vista().length()*randf_range(.50,.58);var c:=Mapa.ce(q);var ok:=true
		for y in range(-2,3):for x in range(-2,3):if map.c(c.x+x,c.y+y)!=0 or map.oc.has(c+Vector2i(x,y)):ok=false
		if not ok:continue
		var w:=yo.p-u*vista().length()*.6+u.orthogonal()*(150. if randf()<.5 else -150.);var B:=[];var L:=["sombra","sombra",Dat.RB.get(Dat.REG[maxi(1,map.re(c.x,c.y))],["sombra"])[0]]
		for k in 5+mini(4,int(est.cap)/2):
			var a:=q+Vector2.from_angle(k*2.4)*(9.+k*5.);var z_:=Mapa.ce(a);if map.c(z_.x,z_.y)!=0 or map.oc.has(z_):a=q
			var o:=cria(L[k%3],a);o.ini=w;o.uvi=w+Vector2.from_angle(k*2.4)*(9.+k*5.);o.bus=1500;B.append(o.id)
		gua[Vector2i(9000,n&0xffff)]={p=q,b=B,hecha=false,z=Dat.REG[maxi(1,map.re(c.x,c.y))],hor=1};hor_=15000;j.charla.pon("horda",true);return
func _mancha(s:Vector2i,q:Vector2)->void:
	var z:String=Dat.REG[re_sector(s)];var LI:Array=(Dat.RBA if map.id=="a" else Dat.RB).get(z,["rata"]);var m:=(2 if int(est.cap)<=1 else 2+int(dado(s.x,s.y,5)*(1.6+int(est.cap)*.16))) if map.id=="r" else 3+int(dado(s.x,s.y,5)*2.2);var B:=[]
	var a:String=LI[int(dado(s.x,s.y,6)*LI.size())];var b:String=LI[int(dado(s.x,s.y,7)*LI.size())]
	if map.id=="r" and int(est.cap)==1 and dado(s.x,s.y,8)<.3:b="sombra"
	if int(est.get("vuel",1))>1 and dado(s.x,s.y,11)<.55:var K:=Dat.B.keys().filter(func(k):return Dat.B[k][4]!="entierra" and not k in["ladrona","patinete"]);b=K[int(dado(s.x,s.y,12)*K.size())] ## segunda vuelta: bichos donde no tocan
	var en:=Guion.encargo(LI);if en!="":a=en
	for i in m:
		var w:=q+Vector2.from_angle(i*2.4+dado(s.x,s.y,9)*6.)*Vector2(26,20)*(0. if i==0 else 1.);var c:=Mapa.ce(w);if map.c(c.x,c.y)!=0 or map.oc.has(c):w=q
		var o:=cria(a if i%2==0 else b,w);o.ini=q;B.append(o.id)
	gua[s]={p=q,b=B,hecha=false,z=z};Net.game(["man",q.x,q.y])
func _limpia(g:Dictionary)->void: ## mancha borrada: propina y un paso mas para la calma del barrio
	var q:Vector2=g.p if not g.has("te") else yo.p;for i in 3+int(est.cap)/3:suelta("duro",q+Vector2(randf_range(-10,10),randf_range(-8,8)))
	if map.id!="r" or g.has("te"):_haz_calma("",q);return
	var v:int=int(est.cal.get(g.z,0))+1;est.cal[g.z]=v;toca_est();_haz_calma(g.z,q);Net.game(["cal",g.z,q.x,q.y,v])
func _haz_calma(z:String,q:Vector2)->void:
	fx("aro",q+Vector2(0,-6),Color(.7,1,.8));Snd.sfx("resuelto",-4.);if z=="":return
	var v:int=int(est.cal.get(z,0))
	var hf:=hacen_falta(z)
	if v<hf:hud.aviso("Mancha borrada en %s: %d de %d."%[Dat.RN[z],v,hf])
	elif v==hf:
		hud.aviso("¡%s recupera la calma!"%Dat.RN[z]);Snd.sfx("secreto");Barrio.celebra(self,z,q);if manda():duros(60)
		if manda() and en_calma()in[3,6,9]:Guion.da("caja",yo)
# ==================================================================== tiempo que hace
func _tiempo()->void:
	if not map.ciudad:lluv=0.;moja=0.;return
	if n%600==0 and randf()<.30:lluq=[0.,0.,0.,.55,1.][randi()%5] if lluq<=0. else 0.
	if map.id=="a":lluq=0.
	if n%900==0:levq=0. if lluq>0. or est.fl.has("tormenta") or map.id=="a" else([0.,.7,1.][randi()%3] if levq<=0. and randf()<.45 else(0. if randf()<.5 else levq)) ## dias de levante
	levante=move_toward(levante,levq,.0015);lluv=move_toward(lluv,lluq,.002);var ll:=maxf(lluv,1. if est.fl.has("tormenta") else 0.);moja=move_toward(moja,1. if ll>.3 else 0.,.003 if ll>.3 else .0007);vis.viento=lerpf(vis.viento,.35+.6*ll+1.1*levante+(.25+.2*levante)*sin(n*.0017),.01)
	if ll>.9 and n%420==0 and randf()<.6 and G.cfg.flash:rayo=10;Snd.sfx("trueno",-5.)
	if n%30==0:Snd.lluvia(ll if not trans else 0.)
	if n%12==0:
		for x in hue:x[1]-=12.
		hue=hue.filter(func(x):return x[1]>0.)
# ==================================================================== mensajes del otro movil
func rec(a:Array,w:=0)->void: ## w: quien lo ha hecho
	var h:=manda();var otro:=de_pid(w)
	if otro==yo or h and otro==null:return
	match a[0]:
		"pide" when h:_haz(a[1],otro)
		"gol" when h:var b=E.get(int(a[1]));if b:golpea(b,clampf(float(a[2]),0.,60.),Vector2(a[3],a[4]).limit_length(12.),str(a[5]),otro);golpeador=str(a[6])
		"taj":if otro:otro.f=Vector2(a[1],a[2]);otro.combo=int(a[3]) if a.size()>3 else 0;_estela(otro)
		"tir":if otro:otro.f=Vector2(a[2],a[3]);otro.dis=0;otro.lar_="gun";otro.des=200;_fogon(otro,str(a[1]),otro.f)
		"pro":
			var pr:=Proy.new(a[1],Vector2(a[2],a[3]),Vector2(a[4],a[5]),0.,int(a[6]));pr.de=2;pr.due=otro;P.append(pr)
		"rot":rom.llega(a.slice(1))
		"mata":usado[Vector2i(int(a[1]),int(a[2]))]=n;fx("humo",Vector2(a[1]*16+8,a[2]*16+8),Color(.6,1,.5))
		"hie":hielo[Vector2i(int(a[1]),int(a[2]))]=n+560
		"ref":
			for x in P:if x.de==0 and x.p.distance_to(Vector2(a[1],a[2]))<30.:x.fin=true;break
			var pr:=Proy.new(a[3],Vector2(a[1],a[2]),Vector2(a[4],a[5]),0.,110);pr.de=2;pr.ref=true;P.append(pr)
		"lev":pass
		"dif":_dif(a[1])
		"ocu":j.ocu_[w]=bool(a[1])
		"ges":if otro:_gesto(otro,str(a[1]))
		"car":if otro:otro.f=Vector2(a[1],a[2]);texto(Dat.CARG[otro.h]+"!",otro.p+Vector2(0,-46),otro.dat.col.lightened(.45));if otro.h=="jose":despues(13,func():onda_(otro.p,70.,otro.dat.col);sacude(3.))
		"tap":if otro:X.append(Duo.Tapa.new(otro,int(a[1]),false))
		"duo":_duo(str(a[1]),Vector2(a[2],a[3]),Vector2(a[4],a[5]),false)
		"jue":if jue:jue.rec(a)
	if h:return
	match a[0]:
		"va":_va(str(a[1]),Vector2(a[2],a[3]),false,a.size()>4)
		"est":
			var viejo:=est;est=a[1];j.est=est
			if yo:
				var mi:=quien_lleva(Net.pid);if mi!=yo.h:_relevo(yo,mi)
				sincro()
			if viejo.get("cap",0)!=est.cap:j.musica()
		"cos":
			var c=CK.get(a[1]);if c==null:return
			var q:=Vector2i(int(a[3]),int(a[4]))
			if q!=c.c:c.libera();c.des=Vector2((c.c-q)*16);c.c=q;c._pos();_reocupa();c.ocupa();Snd.sfx("arrastra",-6.)
			if c.s!=int(a[2]):
				c.s=int(a[2]);c.k=int(a[5]);c.fl=6
				if c.t in["roca","rocon","olla","raiz","puerta"] and c.s!=0:c.libera();fx("humo",c.p+Vector2(0,-8));Snd.sfx("rompe" if c.t!="puerta" else "puerta",-4.)
				elif c.t=="entrada":c.s=1
				else:Snd.sfx("clic",-6.)
		"vac":_vacia(str(a[1]));Snd.sfx("desagua")
		"res":_resuelve(str(a[1]))
		"bal":
			for q in a[1]:var o:=Proy.new(q[0],Vector2(q[1],q[2]),Vector2(q[3],q[4]),q[5],int(q[6]));P.append(o)
		"mue":
			Net.mue[int(a[1])]=1
			var b=E.get(int(a[1]));if b:E.erase(b.id);if a.size()<3:cae_(b)
		"dro":X.append(Cogido.new(a[1],Vector2(a[2],a[3]),int(a[4])))
		"nodro":for x in X:if x is Cogido and x.nid==int(a[1]):x.fin=true
		"jef":
			var b:Jefe=Jefe.new(str(a[2]),Vector2(a[3],a[4])) if str(a[2])!="farazo" else Coloso.new("farazo",Vector2(a[3],a[4]));b.id=int(a[1]);b.red=true;b.hp=b.mx;b.sala=str(a[5]);E[b.id]=b;jefe=b;cerrada=b.sala;_intro(b)
		"are":arena=[Vector2(a[1],a[2]),float(a[3])] if a.size()>2 else []
		"jca":var b=E.get(int(a[1]));if b:_jcae(b)
		"col":if jefe is Coloso:jefe.haz(a)
		"jre":if jefe:jefe.cierra(str(a[1]),a[2])
		"jro":if jefe:jefe.abre_(false)
		"jle":if jefe and int(a[1])<jefe.los.size():jefe.los[int(a[1])].t=int(a[2]);Snd.sfx("clic")
		"jmu":Net.mue[int(a[1])]=1;E.erase(int(a[1]));_jmu()
		"arriba":yo.rev=1.
		"cura1":yo.cura(float(a[1]))
		"curad":if yo.h in a[1]:yo.cura(1.)
		"cal":est.cal[str(a[1])]=int(a[4]);_haz_calma(str(a[1]),Vector2(a[2],a[3]))
		"man":pass
		"avi":hud.aviso(str(a[1]))
		"tel":yo.p=Vector2(a[1],a[2]);yo.rast=[]
		_:j.rec(a)
func avisa_gan()->void:pass
func avisa_ref(x:Proy)->void:Net.game(["ref",x.p.x,x.p.y,x.t,x.v.x,x.v.y])
