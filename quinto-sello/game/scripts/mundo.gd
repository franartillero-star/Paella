class_name Mundo extends Node2D
## El mundo en marcha: mapa, personajes, bichos, piezas y reglas. En linea manda el jugador 1.
static var CO:={};static var TC:Texture2D
var gem:={}
var j:Node;var hud:Node;var est:Dictionary;var map:Mapa;var yo:Heroe;var otro:Heroe=null;var com:=[];var E:={};var P:=[];var X:=[];var N:=[];var C:=[];var CK:={};var nid:=1;var n:=0;var cong:=0;var tem:=0.;var cam:=Vector2.ZERO;var sala:="";var act:={};var pin:=false;var hielo:={};var apagon:=0;var golpeador:="fran";var jefe:Jefe=null;var cerrada:="";var arena:=[];var prisa_t:=0;var dr:={};var est_t:=0;var est_s:=false;var cierre:=0;var cor:={};var pel:=0;var LC:={};var ctx:="";var ctx_o=null;var foco=null;var zona_n:="";var calle_n:="";var mat:={};var hist_cel:=Vector2i(-1,-1);var lluv:=0.;var rel:=0;var usado:={};var trans:=false;var congel:=false;var seg_map:="";var ult_ent:={};var toque:=0
var rs:ColorRect;var ra:ColorRect;var rl:ColorRect;var lay:Capa;var cli:Capa
class Capa extends Node2D:
	var f:Callable
	func _draw()->void:f.call(self)
func _init()->void:
	Ent.M=self
	if CO.is_empty():
		CO=JSON.parse_string(FileAccess.get_file_as_string("res://gfx/cosas.json"));TC=G.tex("cosas");var q:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://gfx/bichos.json"))
		for i in q.b.size():Bicho.IX[q.b[i]]=i
		for i in q.j.size():Bicho.IX["J"+q.j[i]]=i
func _ready()->void:
	rs=_rect("suelo");lay=Capa.new();lay.f=_dibuja;var m:=ShaderMaterial.new();m.shader=load("res://shaders/actor.gdshader");lay.material=m;add_child(lay);ra=_rect("suelo");rl=_rect("luz");cli=Capa.new();cli.f=_clima;add_child(cli)
	(rs.material as ShaderMaterial).set_shader_parameter("fondo",true);(ra.material as ShaderMaterial).set_shader_parameter("fondo",false)
func _rect(s:String)->ColorRect:
	var r:=ColorRect.new();r.mouse_filter=Control.MOUSE_FILTER_IGNORE;var m:=ShaderMaterial.new();m.shader=load("res://shaders/%s.gdshader"%s);r.material=m;add_child(r);return r
func vista()->Vector2:return get_viewport_rect().size
func manda()->bool:return Net.role!="cl"
func solo()->bool:return Net.role=="" or otro==null
func quieto()->bool:return j.ocupado() or trans
func dureza()->float:return (1.+.13*(int(est.cap)-1))*(1.25 if not solo() else 1.)
func fiereza()->float:return 1.+.11*(int(est.cap)-1)
func dureza_j()->float:return (1.5 if not solo() else 1.)*[.75,1.,1.25][int(G.cfg.dif)]
# ==================================================================== carga de mapas
func empieza()->void: ## crea a los personajes segun la partida
	est=j.est;yo=Heroe.new(est.act if Net.role!="cl" else est.act2,0);otro=null
	if Net.role!="":otro=Heroe.new(est.act2 if Net.role=="host" else est.act,2);otro.nom=""
	_amigos();yo.hp=vmax_();yo.nv=yo.nmax()
func vmax_()->float:return float(est.vmax)
func _amigos()->void:
	com=[]
	for h in Dat.HE:
		if h==yo.h or otro and h==otro.h or not h in est.grupo:continue
		var c:=Heroe.new(h,1);c.ix=com.size();c.p=yo.p;com.append(c)
func va(id:String,q:Vector2,puerta:=false)->void: ## cambio de mapa (lo decide quien manda)
	if manda():
		Net.game(["va",id,q.x,q.y]);_va(id,q,puerta)
func _va(id:String,q:Vector2,puerta:=false,dim:=false)->void:
	if trans:return
	trans=true;est.mapa=id;est.x=q.x;est.y=q.y
	await j.cortina(3 if dim else 1,true,yo.p-cam+Vector2(0,-10));monta(id,q);await j.cortina(3 if dim else 1,false,yo.p-cam+Vector2(0,-10));trans=false
func monta(id:String,q:Vector2)->void:
	hud.jefe(null);map=Mapa.de(id);map.oc={};est.mapa=id;gem={};E={};P=[];X=[];N=[];C=[];CK={};act={};hielo={};jefe=null;cerrada="";arena=[];dr={};apagon=0;sala="";LC={};zona_n="";calle_n="";mat={};pel=0;foco=null;cor={};usado={};ctx="";ctx_o=null
	for r in[rs,ra]:
		var m:ShaderMaterial=r.material;m.set_shader_parameter("idx",map.ts if r==rs else map.ta);m.set_shader_parameter("atl",map.as_ if r==rs else map.ao_);m.set_shader_parameter("cols",map.cs if r==rs else map.ao_.get_width()/16);var A:=id=="a"
		for c in[["a1",Color("16406e") if not A else Color("1c1048")],["a2",Color("22689c") if not A else Color("3c2878")],["a3",Color("4ca0c0") if not A else Color("7850b8")],["a4",Color("d0f4f4") if not A else Color("c8a8f8")]]:m.set_shader_parameter(c[0],Vector3(c[1].r,c[1].g,c[1].b))
	for l in map.js.luces:
		var k:=Vector2i(int(l[0])>>7,int(l[1])>>7)
		if not LC.has(k):LC[k]=[]
		LC[k].append(l)
	yo.p=q;yo.seg=q;yo.rast=[];yo._a(Heroe.LIB);yo.inv=maxi(yo.inv,50)
	if otro: ## en pareja, uno al lado del otro: quien se une aparece a la derecha
		var w2:=q+Vector2(18,8);if not yo.cabe(w2,Ent.AND):w2=q+Vector2(8,0)
		if Net.role=="cl":yo.p=w2;yo.seg=w2;otro.p=q
		else:otro.p=w2
		otro.gan=otro.p;otro.rast=[]
	_piezas()
	for i in com.size():
		com[i].est=Heroe.LIB;com[i].p=q;com[i].f=Vector2.DOWN;var w:Vector2=q+([Vector2(-18,6),Vector2(18,8),Vector2(-30,-8),Vector2(31,-6)] if otro==null else [Vector2(-18,6),Vector2(-30,-8),Vector2(34,-6),Vector2(0,-10)])[i%4];if com[i].cabe(w,Ent.AND):com[i].p=w
	Guion.puebla(self);_cam(true);_sala();j.musica();map.refresca()
	if map.ciudad:est.dim=id
	elif id!="casas":ult_ent[id]=q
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
		for k in(int(a[3]) if a.size()>3 else 1):for i in int(a[2]):map.pon(int(o.x)+2+int(a[0])+i,int(o.y)+2+int(a[1])+k,int(map.js.puente),0)
func _vacia(s:String,ruido:=true)->void: ## se va el agua
	for e in map.js.ent:
		if e.t=="hondo" and e.s==s:
			var q:=map.casilla(int(e.x),int(e.y));map.pon(int(e.x),int(e.y),int(map.js.puente) if not ruido or q!=int(e.a) else int(map.js.puente),0)
# ==================================================================== paso y colisiones
func pasa(x:int,y:int,mo:int,e:Ent)->bool:
	var q:=map.c(x,y);var K:=Vector2i(x,y)
	if q==1:return mo&8!=0 and map.den(x,y)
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
func obj(q:Vector2)->Heroe:
	var o:Heroe=null;var L:=1e9
	for h in[yo,otro]:
		if h and not h.caido():
			var d:float=h.p.distance_to(q);if d<L:L=d;o=h
	return o
func cerca(q:Vector2,r:float)->Bicho:
	var o:Bicho=null
	for b in E.values():
		if b is Bicho and not b.intocable() and b.hp>0. and b.p.distance_to(q)<r+(18. if b.jefe else 0.):r=b.p.distance_to(q);o=b
	return o
# ==================================================================== golpes
func tajo(h:Heroe)->void:
	var e:=Efe.new("tajo",h.p+Vector2(0,-9)+h.f*3);e.ex=wrapi(roundi(h.f.angle()/(PI/2)),0,4);X.append(e)
	if h==yo:Net.game(["taj",h.f.x,h.f.y])
func pega(h:Heroe,q:Vector2,r:float,arco:float,dn:float,tipo:String,emp:float)->void:
	for b in E.values():
		if h.gol.has(b.id) or b.hp<=0.:continue
		var o:Vector2=b.p+Vector2(0,-6 if not b.jefe else -20)-q;var R:float=r+(6. if not b.jefe else 24.)
		if o.length()<R and(arco>6. or o.length()<9. or absf(h.f.angle_to(o))<arco*.75) and b.z<34.:h.gol[b.id]=1;golpea(b,dn,o.normalized()*emp,tipo,h)
	if not h.gol.has(-1):h.gol[-1]=1;rompe(q+h.f*13+Vector2(0,3),13. if arco<6. else r*.8,tipo)
func pega_en(pr:Proy,q:Vector2,r:float,dn:float,tipo:String,emp:float)->bool:
	for b in E.values():
		if pr.yad.has(b.id) or b.hp<=0. or b.intocable():continue
		var o:Vector2=b.p+Vector2(0,-8-b.z if not b.jefe else -26)-q
		if o.length()<r+(8. if not b.jefe else 26.):pr.yad[b.id]=1;golpea(b,dn,(pr.v if pr.v.length()>.2 else o).normalized()*emp,tipo,pr.due if pr.due else yo);return true
	if pr.t in["piedra","chancla"] or pr.ref:rompe(q+Vector2(0,6),8.,tipo)
	return false
func golpea(b:Bicho,dn:float,emp:Vector2,tipo:String,h:Heroe)->void:
	if h and h==yo and h.cont>0:h.cont=0
	if h and h==yo and tipo in["tajo","giro","mazazo"]:h.nv=minf(h.nmax(),h.nv+.16)
	if not manda():
		b.flash=5;fx("chispa",b.p+Vector2(0,-10));Snd.sfx("golpe1");cong=2;Net.game(["gol",b.id,dn,emp.x,emp.y,tipo,h.h]);return
	golpeador=h.h if h else "fran"
	if b.golpe(dn,emp,tipo):
		if h!=null and h.mod==0:cong=maxi(cong,3 if dn<8. else 5)
		fx("chispa",b.p+Vector2(randf_range(-4,4),-10-(18 if b.jefe else 0)));Snd.sfx("golpe%d"%(1+randi()%2),-2.,clampf(1.25-b.mx*.01,.7,1.2))
		if dn>=9.:sacude(2.)
func nota_golpe(b:Bicho)->void:fx("chispa",b.p+Vector2(0,-8));Snd.sfx("chispazo")
func explota(q:Vector2,r:float,dn:float,de:String,romper:=true)->void:
	fx("boom",q+Vector2(0,-6));sacude(5.);Snd.sfx("boom" if r>24. else "piedra",-2.)
	if yo.p.distance_to(q)<r*.85 and de!="jug" or de=="jug" and yo.p.distance_to(q)<r*.5:yo.dano(dn if de=="bicho" else 1.,q,"suelo")
	if de=="otro" or not manda():return
	if de!="bicho" or r>24.:
		for b in E.values():
			if b.p.distance_to(q)<r+(22. if b.jefe else 0.):golpea(b,6.+int(est.cap)*.8 if de!="bicho" else 3.,(b.p-q).normalized()*6.,"bomba",yo)
	if romper:rompe(q,r,"bomba")
func rompe(q:Vector2,r:float,tipo:String)->void: ## vasijas, matas, rocas, interruptores…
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
				if mata_en(x,y):usado[Vector2i(x,y)]=n;fx("humo",Vector2(x*16+8,y*16+8),Color(.6,1,.5));Snd.sfx("mata",-6.);Net.game(["mata",x,y]);if randf()<.34:pide(["premio",x*16+8,y*16+12])
func quema(q:Vector2)->void:
	for c in C:
		if (c.p+Vector2(0,-8)).distance_to(q)<15.:
			if c.t=="raiz" and c.s==0:pide(["cosa",c.clave+c.t,"quema"])
			if c.t=="antorcha" and c.s==0:pide(["cosa",c.clave+c.t,"act"])
			if c.t=="entrada" and c.s==0 and c.d.get("g","")=="y":pide(["cosa",c.clave+c.t,"abre"])
func sopla(q:Vector2)->void:
	for c in C:if c.t=="molino" and c.s==0 and (c.p+Vector2(0,-8)).distance_to(q)<20.:pide(["cosa",c.clave+c.t,"act"])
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
func apunta(h:Heroe,f:Vector2)->Vector2: ## punteria ayudada
	var o:=f.normalized();var m:=.62
	for c in C:if c.t in["cristal","inter"] and c.s==0 and c.sala==sala:
		var q:Vector2=c.p+Vector2(0,-8)-h.p-Vector2(0,-9);if q.length()<300. and absf(f.angle_to(q))<m:m=absf(f.angle_to(q));o=q.normalized()
	for b in E.values():
		if b.intocable():continue
		var q:Vector2=b.p+Vector2(0,-8 if not b.jefe else -26)-h.p-Vector2(0,-9);if q.length()<220. and absf(f.angle_to(q))<m:m=absf(f.angle_to(q));o=q.normalized()
	return o
# ==================================================================== bichos
func tira(k:String,q:Vector2,w:Vector2,dn:float,vida:=150)->void: ## disparo enemigo (solo quien manda)
	var o:=Proy.new(k,q,w,dn,vida);if k=="onda":o.r=8.
	P.append(o);Net.lote([k,q.x,q.y,w.x,w.y,dn,vida])
func cria(k:String,q:Vector2,sl:="")->Bicho:
	var b:=Bicho.new(k,q) if Dat.B.has(k) else Jefe.new(k,q);nid+=1;b.id=nid;b.sala=sl;E[b.id]=b;fx("humo",q)
	if Dat.B.has(k):est.vis[k]=int(est.vis.get(k,0))
	return b
func quita(b:Bicho)->void:E.erase(b.id)
func muere(b:Bicho,premio:=true)->void:
	E.erase(b.id);fx("humo",b.p+Vector2(0,-6));fx("humo",b.p+Vector2(4,-12));Snd.sfx("muere",-3.,clampf(1.3-b.mx*.03,.6,1.3));Net.game(["mue",b.id]);est.vis[b.t]=int(est.vis.get(b.t,0))+1;est.ntot=int(est.ntot)+1
	if b.con=="divide" and not b.hijo and premio:
		for i in[-1,1]:var h:=cria(b.t,b.p+Vector2(i*7,0),b.sala);h.hijo=true;h.hp=2.;h.mx=2.;h.v=Vector2(i*2.4,0)
	if b.robado>0:
		for i in mini(6,b.robado/5+1):suelta("duro",b.p)
	elif premio:azar(b.p,.55 if not b.hijo else .2)
	Guion.mata(b);nota("mata",yo)
	if randf()<.05:j.charla.pon("mata")
func azar(q:Vector2,pr:float)->void:
	if randf()>pr:return
	var x:=randf();var fal:=yo.hp/yo.vmax()
	if x<(.42 if fal<.5 else .2):suelta("cana",q)
	elif x<.36+(.14 if fal<.5 else 0.):suelta("nervio",q)
	elif x<.50 and est.inv.has("petardos"):suelta("pet",q)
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
func sacude(x:float)->void:if G.cfg.shake:tem=maxf(tem,x)
func voz(h:String,k:String,pr:=1.)->void:if randf()<pr:Snd.grito(h,k)
func nota(ev:String,h:Heroe)->void:if j.charla:j.charla.nota(ev,h)
func difunde(a:Array)->void:Net.game(["dif",a]);_dif(a)
func _dif(a:Array)->void:
	if a[0]=="lento":yo.lento=int(a[1]);fx("aro",yo.p)
# ==================================================================== lo que piden los jugadores
func pide(a:Array)->void:
	if manda():_haz(a,yo)
	else:Net.game(["pide",a])
func toca_est()->void:est_s=true
func _haz(a:Array,h:Heroe)->void: ## solo se ejecuta en quien manda
	match a[0]:
		"cosa":var c=CK.get(a[1]);if c:_cosa(c,a[2],a,h)
		"premio":azar(Vector2(a[1],a[2]),1.)
		"coge":
			if not dr.has(int(a[2])):return
			dr.erase(int(a[2]));Net.game(["nodro",a[2]]);var m:=2 if int(est.eq.get("anillo",0))==4 else 1
			if a[1]=="duro":duros(1*m)
			if a[1]=="billete":duros(10*m)
			if a[1]=="pet":est.pet=mini(int(est.petmax),int(est.pet)+3);toca_est()
		"pet":est.pet=maxi(0,int(est.pet)-1);toca_est()
		"gasta":
			if int(est.inv.get(a[1],0))>0:
				est.inv[a[1]]=int(est.inv[a[1]])-1;if est.inv[a[1]]<=0:est.inv.erase(a[1]);if est.obj==a[1]:est.obj=""
			toca_est()
		"roba":
			var q:=mini(int(est.duros),int(a[2]));est.duros=int(est.duros)-q;toca_est();var b=E.get(int(a[1]));if b:b.robado=maxi(1,q)
		"compra":Guion.compra(str(a[1]),h)
		"habla":Guion.habla(str(a[1]),h)
		"eq":est.eq[a[1]]=a[2];toca_est()
		"obj":est.obj=a[1];toca_est()
		"act":
			var K:="act" if h==yo else "act2";var o:="act2" if h==yo else "act"
			if a[1] in est.grupo and(solo() or est[o]!=a[1]):est[K]=a[1];toca_est();_relevo(h,a[1])
		"dim":_dim(h)
		"parada":if not a[1] in est.par:est.par.append(a[1]);toca_est()
		"coa":Guion.coa(str(a[1]))
		"entra":Guion.entra(str(a[1]),h)
		"sale":Guion.sale(h,str(a[1]) if a.size()>1 else "")
		"zona":if not a[1] in est.zon:est.zon.append(a[1]);toca_est()
		"levanta":if otro and h!=otro or h==otro:var o:=yo if h==otro else otro;o.rev=1.;if o==otro:Net.game(["arriba"])
func duros(q:int)->void:est.duros=maxi(0,mini(9999,int(est.duros)+q));toca_est()
func marca(k:String)->void:est.ab[k]=1;toca_est()
func _cosa(c:Cosa,ac:String,a:Array,h:Heroe)->void:
	var k:="%s:%s"%[map.id,c.clave]
	match ac:
		"rompe":
			if c.s!=0:return
			c.s=1;c.libera();Snd.sfx("rompe" if c.t!="olla" else "olla",-3.)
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
					if c.t=="palanca":_vacia(c.sala);map.refresca();Snd.sfx("desagua");Net.game(["vac",c.sala])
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
	if quieto() or yo.caido():return
	if otro and otro.caido() and otro.p.distance_to(yo.p)<26.:ctx="LEVANTAR";ctx_o=otro;return
	var q:=yo.p+yo.f*13.+Vector2(0,-4);var L:=25.
	var pelea:=cerca(yo.p,46.)!=null ## con un bicho encima el boton pega, no saluda
	for g in N if not pelea else []:
		var d:float=g.p.distance_to(yo.p+yo.f*8.);if g.habla!="" and d<L:L=d;ctx="HABLAR";ctx_o=g
	if ctx!="":return
	for c in C:
		if absf(c.p.x-q.x)<c.a*8.+8. and absf(c.p.y-c.b*8.-q.y)<c.b*8.+9.:
			if c.t=="cofre" and c.s==0:ctx="ABRIR"
			elif pelea:continue
			elif c.t=="cartel":ctx="LEER"
			elif c.t=="tienda":ctx="COMPRAR"
			elif c.t=="parada":ctx="COA"
			elif c.t=="banco":ctx="DESCANSAR"
			if ctx!="":ctx_o=c;return
func accion(_h:Heroe)->bool:
	contexto()
	if ctx_o==null:return false
	if ctx=="LEVANTAR":return true
	if ctx=="HABLAR":ctx_o.mira(yo.p);if ctx_o.fijo:pide(["habla",ctx_o.id_])
	if ctx=="HABLAR" and not ctx_o.fijo:ctx_o.frase()
	if ctx=="ABRIR":
		if ctx_o.k<=0 or true:pide(["cosa",CK.find_key(ctx_o),"cofre"])
	if ctx=="LEER":j.lee_cartel(str(ctx_o.d.txt))
	if ctx=="COMPRAR":j.menu.abre("tienda")
	if ctx=="COA":j.menu.abre("coa")
	if ctx=="DESCANSAR":descansa()
	return true
func descansa()->void:yo.hp=yo.vmax();yo.nv=yo.nmax();Snd.sfx("descansa");hud.aviso("Descansáis. Partida guardada.");j.guarda(true)
# ==================================================================== objetos y relevo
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
	for k in["petardos","chancla","tirachinas","cana_p","farol","levante","poniente","torcida","bocata","termo"]:if est.inv.has(k):o.append(k)
	return o
func sig_obj()->void:
	var o:=objs();if o.size()>0:pide(["obj",o[(o.find(est.obj)+1)%o.size()]]);Snd.sfx("menu",-6.)
func relevo(d:int)->void:
	if est.grupo.size()<2 or n-rel<14:return
	rel=n;var i:int=est.grupo.find(yo.h)
	for q in est.grupo.size():
		i=wrapi(i+d,0,est.grupo.size());var h:String=est.grupo[i]
		if h!=yo.h and not(otro and otro.h==h):
			pide(["act",h])
			if not manda():_relevo(yo,h)
			return
func _relevo(h:Heroe,q:String)->void:
	if h.h==q:return
	var a:=h.h;h.pon(q)
	if h==yo:
		Snd.sfx("relevo",-3.);fx("aro",h.p+Vector2(0,-10));voz(q,"rel",.5);texto(Dat.H[q].n,h.p+Vector2(0,-36),Dat.H[q].col.lightened(.3))
	for c in com:if c.h==q:c.pon(a)
	if est.grupo.size()-(1 if otro else 0)-1!=com.size() or otro and com.any(func(c):return c.h==otro.h or c.h==yo.h):_amigos()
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
	n+=1;yo.b=0 if quieto() else G.bits();yo.eje=Vector2.ZERO if quieto() else G.eje()
	if j.pausado():return
	if tem>0.:tem=maxf(0.,tem-.35)
	if cong>0:cong-=1;return
	congel=j.ocupado() or otro!=null and j.otro_ocupado
	est.t=float(est.t)+dt
	if not congel:est.hora=fmod(float(est.hora)+dt/26.,24.)
	yo.upd()
	if otro:otro.upd()
	for c in com:c.upd()
	for g in N:g.upd()
	for c in C:c.upd()
	for x in X:x.upd()
	X=X.filter(func(x):return not x.fin)
	if not congel and not trans:
		for i in E.keys():
			var b=E.get(i)
			if b:b.upd();if not yo.caido():_choca(b)
		for x in P:x.upd()
		P=P.filter(func(x):return not x.fin);_trampas()
	if n%60==0:
		for k in hielo.keys():if hielo[k]<n:hielo.erase(k)
	if apagon>0:apagon-=1
	_sala()
	if manda():_reglas()
	if not trans:Guion.tick(self)
	if n%4==0:contexto()
	if ctx=="LEVANTAR" and G.bits()&G.ATQ:
		otro.rev=minf(1.,otro.rev+.011);if otro.rev>=1.:otro.rev=0.;pide(["levanta"])
	if est_s and n-est_t>12:est_s=false;est_t=n;Net.game(["est",est])
	Net.foto(self);_cam();map.refresca()
	if n%1800==0 and not quieto():j.guarda()
func _choca(b:Bicho)->void:
	var d:=b.toca_dano();if d<=0. or yo.mod!=0:return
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
func _sala()->void:
	if map.js.has("salas"):
		var s:=sala_de(yo.p)
		if s!="" and s!=sala:sala=s;P=P.filter(func(x):return x.de==1);if not map.id+":"+s in est.sal:est.sal.append(map.id+":"+s)
	elif n%12==0:
		var c:=Mapa.ce(yo.p);var z:String=Dat.REG[map.re(c.x,c.y)]
		if z!=zona_n:
			var a:=zona_n;zona_n=z;if z!="mar":hud.zona((Dat.RA if map.id=="a" else Dat.RN)[z],a=="");j.musica()
			if not z in est.zon:pide(["zona",z])
		var k:=map.calle(c.x,c.y);if k!="" and k!=calle_n:calle_n=k;hud.calle(k)
func _reglas()->void:
	if prisa_t>0:
		prisa_t-=1;if prisa_t%20==0:Snd.sfx("tac",-6.)
		if prisa_t==0:
			for c in C:if c.t=="prisa" and c.sala==sala and not ab("S:%s:%s"%[map.id,c.sala]):c.s=0;Net.game(["cos",CK.find_key(c),0,c.c.x,c.c.y,0])
			Snd.sfx("no")
	if map.js.has("salas") and map.id!="casas":
		var S:={}
		for h in[yo,otro]:if h:S[sala_de(h.p)]=1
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
					if (R.has_point(yo.p) or otro and R.has_point(otro.p) and sala_de(otro.p)==e.s) and not quieto() and not Guion.antes(str(e.k)):_pon_jefe(str(e.k),Vector2(int(e.x)*16+16,int(e.y)*16+22),str(e.s))
	elif map.ciudad:
		if n%36==0 and not quieto():_brota()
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
				if c.t=="placa":for h in[yo,otro]:if h and Mapa.ce(h.p-Vector2(0,3))==c.c:pi=true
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
	prisa_t=0;Snd.sfx("resuelto");_puente(s);map.refresca()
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
	Snd.para();P=[];cong=22;sacude(8.);j.destello(.6)
	for e in E.values():if not e.jefe:E.erase(e.id);fx("humo",e.p)
	b.hp=0.
func jefe_muerto(b:Jefe)->void:
	var k:="J:%s:%s"%[map.id,b.t];E.erase(b.id);jefe=null;cerrada="";arena=[];marca(k);Net.game(["jmu",b.id]);_jmu();if b.sala!="":resuelve(b.sala)
	Guion.jefe(b)
func _jmu()->void:jefe=null;cerrada="";arena=[];hud.jefe(null);Snd.sfx("victoria_c");yo.hp=yo.vmax();j.musica()
func cae_heroe(h:Heroe)->void:Snd.sfx("cae_h");j.charla.pon("caido")
func derrota()->void:j.derrota()
# ==================================================================== la calle: bichos que aparecen y se van
func densidad()->float:
	if est.cap==0 or est.fl.has("paz"):return 0.
	return 5.+int(est.cap)*.35 if map.id=="a" else(2.4+int(est.cap)*.2)*(1.6 if noche() else 1.)
func noche()->bool:return map.id=="r" and(est.hora<6.5 or est.hora>20.5)
func _brota()->void:
	for b in E.values():
		if b.jefe or b.mision!="":continue
		var L:=yo.p.distance_to(b.p);if otro:L=minf(L,otro.p.distance_to(b.p))
		if L>360.:E.erase(b.id);Net.game(["mue",b.id,1])
	if arena.size()>0:return
	for h in[yo,otro]:
		if h==null:continue
		var m:=0
		for b in E.values():if b.p.distance_to(h.p)<330.:m+=1
		if m>=densidad() or randf()>.5:continue
		var a:=randf()*TAU;var V:=vista()*.5+Vector2(26,30);var q:Vector2=h.p+Vector2(cos(a),sin(a)).normalized()*maxf(V.x,V.y);if absf(cos(a))*V.y<absf(sin(a))*V.x:q=h.p+Vector2(V.y*cos(a)/maxf(.05,absf(sin(a))),V.y*signf(sin(a)))
		q=Vector2(Mapa.px(Mapa.ce(q)));var c:=Mapa.ce(q);var ok:=true
		for g in N:if g.fijo and g.p.distance_to(q)<130.:ok=false
		for t in C:if t.t in["tienda","parada","casa","banco"] and t.p.distance_to(q)<110.:ok=false
		if not ok:continue
		var z:String=Dat.REG[map.re(c.x,c.y)];var L:Array=(Dat.RBA if map.id=="a" else Dat.RB).get(z,["rata"]);var k:String=L[randi()%L.size()]
		if map.id=="r" and est.cap==1 and randf()<.4:k="sombra" if randf()<.3 else L[0]
		if map.c(c.x,c.y)==0 and map.c(c.x+1,c.y)==0 and map.c(c.x-1,c.y)==0 and map.oc.get(c)==null:cria(k,q)
# ==================================================================== camara y dibujo
func _cam(ya:=false)->void:
	var V:=vista();var q:=yo.p+Vector2(0,-12)
	if foco:
		q=foco[0];foco[1]-=1;if foco[1]<=0:foco=null
	elif arena.size()>0:q=q.lerp(arena[0],.35)
	elif yo.est==Heroe.LIB:q+=yo.eje*18.
	if otro and foco==null and map.ciudad and otro.p.distance_to(yo.p)<130.:q=q.lerp(otro.p,.18)
	var r:=Rect2(Vector2.ZERO,Vector2(map.w*16,map.h*16));var m:=q-V*.5
	if sala!="" and map.js.salas.has(sala):
		var o:Dictionary=map.js.salas[sala];r=Rect2(int(o.x)*16,int(o.y)*16,320,192);m=q-V*.5
	if r.size.x<=V.x:m.x=r.position.x-(V.x-r.size.x)*.5
	else:m.x=clampf(m.x,r.position.x,r.end.x-V.x)
	if r.size.y<=V.y:m.y=r.position.y-(V.y-r.size.y)*.5
	else:m.y=clampf(m.y,r.position.y,r.end.y-V.y)
	cam=m if ya else cam.lerp(m,.16 if cam.distance_to(m)<260. else 1.)
	if cam.distance_to(m)<.6:cam=m
func _process(_dt:float)->void:
	if map==null or yo==null:return
	var V:=vista();var s:=Vector2(randf_range(-tem,tem),randf_range(-tem,tem)).round() if tem>.4 else Vector2.ZERO;var c:=cam.round()+s;var t:=Time.get_ticks_msec()/1000.
	for r in[rs,ra,rl]:
		r.position=Vector2.ZERO;r.size=V;var m:ShaderMaterial=r.material;m.set_shader_parameter("tam",V);m.set_shader_parameter("t",t);if r!=rl:m.set_shader_parameter("cam",c)
	lay.position=-c;lay.queue_redraw();cli.queue_redraw();_luces(c,V)
func ambiente()->Color:
	if apagon>0:return Color(.10,.08,.2)
	if map.ciudad:
		if map.id=="a":return Color(.70,.60,.86)
		if est.fl.has("tormenta"):return Color(.42,.44,.66)
		var h:float=est.hora;var no:=Color(.40,.42,.68);var am:=Color(1.,.80,.66);var dia:=Color(1,1,1)
		if h<5.5 or h>21.5:return no
		if h<7.:return no.lerp(am,(h-5.5)/1.5)
		if h<8.5:return am.lerp(dia,(h-7.)/1.5)
		if h<18.5:return dia
		if h<20.:return dia.lerp(am,(h-18.5)/1.5)
		return am.lerp(no,(h-20.)/1.5)
	if map.js.osc and map.id!="casas":return Color(.16,.13,.24)
	return Dat.LUZ.get(map.js.tema,Color.WHITE)
func _luces(c:Vector2,V:Vector2)->void:
	var a:=ambiente();rl.visible=a.v<.985 or a.s>.03
	if not rl.visible:return
	var L:=[];var K:=[];var osc:=1.-a.v
	var mete:=func(q:Vector2,r:float,co:Color,w:float):
		if L.size()<32:L.append(Vector4(q.x-c.x,q.y-c.y,r,w));K.append(Vector4(co.r,co.g,co.b,1))
	if yo and(map.js.get("osc",0) or apagon>0 or osc>.4):mete.call(yo.p+Vector2(0,-8),86. if est.inv.has("farol") else 52.,Color(1,.86,.6),1.1*osc+.15)
	if otro:mete.call(otro.p+Vector2(0,-8),64.,Color(1,.86,.6),.9*osc+.1)
	for x in P:
		if x.t in["fuego","orbe","orbev","llamita","llama","petardo"] and L.size()<22:mete.call(x.p,38.,Color(1,.6,.3) if not x.t.begins_with("orbe") else Color(.6,.5,1),.8)
	for x in X:
		if x is Efe and x.t=="boom":mete.call(x.p,90.,Color(1,.8,.5),1.)
	for x in C:
		if x.t=="antorcha" and x.s==1 and (sala=="" or x.sala==sala):mete.call(x.p+Vector2(0,-14),76.+sin(n*.2+x.c.x)*3,Color(1,.72,.4),1.05)
		elif x.t in["cristal","portal"] and x.sala==sala and x.t=="portal" or x.t=="cristal" and x.s==1 and x.sala==sala:mete.call(x.p+Vector2(0,-8),40.,Color(.5,.9,.9),.7)
	if osc>.08 and apagon<=0:
		for ky in range(int(c.y)>>7,(int(c.y+V.y)>>7)+1):
			for kx in range(int(c.x)>>7,(int(c.x+V.x)>>7)+1):
				for l in LC.get(Vector2i(kx,ky),[]):if l[2]==2 or map.id=="a" or noche():mete.call(Vector2(l[0],l[1]),54. if l[2]==2 else 26.,Color(1,.82,.5) if map.id=="r" else Color(.55,.9,1),(1. if l[2]==2 else .8)*minf(1.,osc*1.8))
		for x in C:if x.t=="casa":mete.call(x.p+Vector2(0,-2),44.,Color(1,.8,.5),osc*1.6)
	var m:ShaderMaterial=rl.material;m.set_shader_parameter("amb",Vector3(a.r,a.g,a.b));m.set_shader_parameter("n",L.size())
	while L.size()<32:L.append(Vector4.ZERO);K.append(Vector4.ZERO)
	m.set_shader_parameter("L",L);m.set_shader_parameter("C",K)
func _dibuja(c:CanvasItem)->void:
	if map==null or yo==null:return
	var V:=Rect2(cam-Vector2(50,70),vista()+Vector2(100,150));var L:=[]
	for h in hielo:Ent.cosa(c,"hielo",Vector2(h.x*16+8,h.y*16+8),false,Color(1,1,1,1. if hielo[h]-n>90 or n%10<6 else .4))
	for x in C:
		if not V.has_point(x.p):continue
		if x.t in["placa","placag","prisa","pinchos","portal","gemela"]:x.dib(c)
		else:L.append(x)
	if map.ciudad:
		for y in range(int(V.position.y)>>4,(int(V.end.y)>>4)+1):for x in range(int(V.position.x)>>4,(int(V.end.x)>>4)+1):if mata_en(x,y):Ent.cosa(c,"mata" if map.id=="r" else "mata_a",Vector2(x*16+8,y*16+7))
	for A in[E.values(),P,X,N,com,[yo,otro]]:for x in A:if x and(V.has_point(x.p) or x.t in["rayo","onda"]):L.append(x)
	L.sort_custom(func(a,b):return a.p.y+a.y0<b.p.y+b.y0)
	for x in L:x.dib(c)
	if arena.size()>0:for i in 40:var q:Vector2=arena[0]+Vector2.from_angle(TAU*i/40+n*.004)*arena[1];Ent.cosa(c,"orbe%d"%(int(n/8.+i)%2),q,false,Color(1,1,1,.7))
	if cerrada!="":
		var o:Dictionary=map.js.salas[cerrada]
		for i in 2:for q in[Vector2(int(o.x)+9+i,int(o.y)+1),Vector2(int(o.x)+9+i,int(o.y)+10)]:if map.c(int(q.x),int(q.y))==0:Ent.cosa(c,"pinchos1",q*16+Vector2(8,8))
	Guion.flecha(self,c)
func _clima(c:CanvasItem)->void:
	if map==null or not map.ciudad:return
	var V:=vista();var t:=n
	if est.fl.has("tormenta") or lluv>0.:
		for i in 46:
			var x:=fposmod(i*97.3-t*2.2-cam.x*1.,V.x+30.);var y:=fposmod(i*53.7+t*7.5-cam.y,V.y+20.);c.draw_line(Vector2(x,y),Vector2(x-2,y+8),Color(.75,.85,1,.42),1.)
		if t%500 in[3,4,5,9,10] and G.cfg.flash:c.draw_rect(Rect2(Vector2.ZERO,V),Color(.9,.92,1,.32))
		if t%500==12:Snd.sfx("trueno",-6.)
	elif map.id=="a":
		for i in 22:var x:=fposmod(i*71.+sin(t*.01+i)*14-cam.x*.6,V.x);var y:=fposmod(i*37.-t*.25-cam.y*.6,V.y);c.draw_rect(Rect2(floorf(x),floorf(y),1+i%2,1+i%2),Color(.6,1,.95,.5+.4*sin(t*.05+i)))
	elif zona_n=="parque":
		for i in 9:var x:=fposmod(i*61.+t*.5+sin(t*.03+i)*10-cam.x,V.x+10);var y:=fposmod(i*43.+t*.42-cam.y,V.y+10);c.draw_rect(Rect2(floorf(x),floorf(y),2,1),Color("90c850"))
	elif zona_n in["puerto","paseo","vieja","acantilados"] and not noche():
		for i in 2:
			var x:=fposmod(i*230.+t*.7,V.x+60)-30;var y:=24.+i*30+sin(t*.03+i)*6;var w:=3+int(sin(t*.18+i)*2);c.draw_line(Vector2(x-4,y-w).round(),Vector2(x,y).round(),Color(1,1,1,.8),1.);c.draw_line(Vector2(x,y).round(),Vector2(x+4,y-w).round(),Color(1,1,1,.8),1.)
# ==================================================================== mensajes del otro movil
func rec(a:Array)->void:
	var h:=manda()
	match a[0]:
		"pide" when h:_haz(a[1],otro)
		"gol" when h:var b=E.get(int(a[1]));if b:golpea(b,clampf(float(a[2]),0.,60.),Vector2(a[3],a[4]).limit_length(12.),str(a[5]),otro);golpeador=str(a[6])
		"taj":if otro:otro.f=Vector2(a[1],a[2]);var e:=Efe.new("tajo",otro.p+Vector2(0,-9)+otro.f*3);e.ex=wrapi(roundi(otro.f.angle()/(PI/2)),0,4);X.append(e)
		"pro":
			var pr:=Proy.new(a[1],Vector2(a[2],a[3]),Vector2(a[4],a[5]),0.,int(a[6]));pr.de=2;pr.due=otro;P.append(pr)
		"mata":usado[Vector2i(int(a[1]),int(a[2]))]=n;fx("humo",Vector2(a[1]*16+8,a[2]*16+8),Color(.6,1,.5))
		"hie":hielo[Vector2i(int(a[1]),int(a[2]))]=n+560
		"ref":
			for x in P:if x.de==0 and x.p.distance_to(Vector2(a[1],a[2]))<30.:x.fin=true;break
			var pr:=Proy.new(a[3],Vector2(a[1],a[2]),Vector2(a[4],a[5]),0.,110);pr.de=2;pr.ref=true;P.append(pr)
		"lev":pass
		"dif":_dif(a[1])
		"ocu":j.otro_ocupado=bool(a[1])
	if h:return
	match a[0]:
		"va":_va(str(a[1]),Vector2(a[2],a[3]),false,a.size()>4)
		"est":
			var viejo:=est;est=a[1];j.est=est
			if yo and est.act2!=yo.h:_relevo(yo,est.act2)
			elif yo:_amigos_ok()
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
		"vac":_vacia(str(a[1]));map.refresca();Snd.sfx("desagua")
		"res":_resuelve(str(a[1]))
		"bal":
			for q in a[1]:var o:=Proy.new(q[0],Vector2(q[1],q[2]),Vector2(q[3],q[4]),q[5],int(q[6]));P.append(o)
		"mue":
			Net.mue[int(a[1])]=1
			var b=E.get(int(a[1]));if b:E.erase(b.id);if a.size()<3:fx("humo",b.p+Vector2(0,-8));Snd.sfx("muere",-4.)
		"dro":X.append(Cogido.new(a[1],Vector2(a[2],a[3]),int(a[4])))
		"nodro":for x in X:if x is Cogido and x.nid==int(a[1]):x.fin=true
		"jef":
			var b:=Jefe.new(str(a[2]),Vector2(a[3],a[4]));b.id=int(a[1]);b.red=true;b.hp=b.mx;b.sala=str(a[5]);E[b.id]=b;jefe=b;cerrada=b.sala;_intro(b)
		"are":arena=[Vector2(a[1],a[2]),float(a[3])] if a.size()>2 else []
		"jca":var b=E.get(int(a[1]));if b:_jcae(b)
		"jmu":Net.mue[int(a[1])]=1;E.erase(int(a[1]));_jmu()
		"arriba":yo.rev=1.
		"avi":hud.aviso(str(a[1]))
		"tel":yo.p=Vector2(a[1],a[2]);yo.rast=[]
		_:j.rec(a)
func _amigos_ok()->void:
	if otro:otro.pon(est.act)
	var m:=0
	for h in est.grupo:if h!=yo.h and not(otro and otro.h==h):m+=1
	if m!=com.size() or com.any(func(c):return c.h==yo.h or otro and c.h==otro.h):_amigos()
func avisa_gan()->void:pass
func avisa_ref(x:Proy)->void:Net.game(["ref",x.p.x,x.p.y,x.t,x.v.x,x.v.y])
