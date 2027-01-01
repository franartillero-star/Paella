class_name Cine extends RefCounted
## Las escenas de la historia, rodadas: quien sale, donde se pone, que plano toca en cada frase, que cara pone cada uno.
## Cada movil rueda la suya: aqui no se mueve a nadie de verdad, se dibujan unos dobles y los personajes esperan detras de la camara
class Doble extends Ent:
	var h:="";var fig:="";var f:=Vector2.DOWN;var ges:="";var gk:=0;var hab:=false;var boca:=0.;var ris:=0.;var cej:=0.;var ca_:=Vector4.ZERO;var al:=1.;var alq:=1.;var es:=1.;var pose:="";var mir:=Vector2.INF;var des:=Vector4.ZERO;var va:=Vector2.INF;var vel:=.9;var cor:=false;var sub:=0.;var ix:=0;var cola:=false
	func pon(q:String,d:Vector2,i:int)->Doble:h=q;fig=M.ropa(q) if q in Dat.HE else "p_"+q;p=d;ix=i;A=Anim.new().de(fig);n=i*37;return self
	func alto()->float:return Lapiz.alto(fig)*es*.0625
	func gesto(g:String)->void:
		if g=="ens" and not h in Dat.HE:g="hab"
		if not A.hay(g):g={ind="hab",vic="apl",chc="apl",fid="bra",com="bra"}.get(g,"hab")
		ges=g if A.hay(g) else "";gk=0
	func paso()->void:
		n+=1;var mv:=Vector2.ZERO
		if va!=Vector2.INF:
			var d:=va-p
			if d.length()<vel*1.2:p=va;va=Vector2.INF
			else:mv=d.normalized()*vel;p+=mv;f=mv
		zanca(mv,f,cor);al=move_toward(al,alq,.03)
		var mo:=mar!="" and mar!="pas"
		if pose!="":A.pon(pose,n/24.,pose in["sen","bra","com","gua"],14.)
		elif mo:A.pon(mar,A.cic(mar),true,9.)
		elif ges!="":
			var D_:Array=Heroe.GD.get(ges,[10.,120,true]);gk+=1;A.pon(ges,gk/float(D_[0]),bool(D_[2]),9.)
			if gk>mini(int(D_[1]),150):ges=""
		elif mar=="pas":A.pon("pas",A.cic("pas"),true,7.)
		else:A.pon("idl",(n+ix*37)/21.,true,14.)
		A.arriba("hab" if hab and ges=="" and not mo and pose=="" else "",n/11.,true,.9,12.);A.ti.z=lerpf(A.ti.z,0.,.1)
		if mir!=Vector2.INF:var dd:=mir-p;A.ti.y=lerpf(A.ti.y,clampf(angle_difference(yaw+A.ti.x,atan2(dd.x,dd.y)),-.48,.48) if dd.length()>6. else 0.,.10)
		else:A.ti.y=lerpf(A.ti.y,.35*sin(n*.011+ix),.05)
		if n%4==0:bo_=randf_range(.18,1.) if hab and(Snd.hablando() or M.j.dlg.escribe()) else 0.
		boca=lerpf(boca,bo_,.42);var pa:=1. if (n+ix*53)%(150+ix*19)<5 else 0.;ca_=ca_.lerp(Vector4(0.,0.,cej,ris),.10);A.ca=Vector4(boca,pa,ca_.z,ca_.w)
	func dib(e:Lapiz)->void:
		if al<.02:return
		e.sombra(p,7.*es,.45*al);e.cuerpo(fig,p,z,yaw,A,Color.WHITE,des,al,es,inc)
		if h in Dat.HE and es==1. and des.w<.1: ## con lo que llevan a la espalda
			var gun:String=M.est.obj;if gun in["escopeta","garbancera"] and h==M.yo.h:e.cuerpo("e_%s%d"%[h,5 if gun=="escopeta" else 6],p,z,yaw,A,Color(1.1,1.08,1.05),des,al,es,inc)
			if int(M.est.eq.get("esp",0))>0:e.cuerpo("e_%s%d"%[h,clampi(int(M.est.eq.esp),1,4)],p,z,yaw,A,Color(1.15,1.12,1.1),des,al,es,inc)
var on:=false;var id:="";var L:=[];var D:={};var or_:=[];var cen:=Vector2.ZERO;var g0:=0.;var n:=0;var li:=-1;var lk:=0;var a_:={};var b_:={};var pk:=0;var pt:=300;var dentro:=false;var ult:="";var vis_:="";var fx:={};var foc:=Vector2.ZERO;var P0:=Vector2.ZERO;var suj:="";var su2:Doble=null
## lo rodado a mano: escena -> frase -> [plano, gesto del que habla, cara]. Lo que no esta aqui lo decide _dir()
const PL:={
intro_v={0:["grua"],1:["med","vic"],3:["pri","que"],4:["med","ind"],5:["dos:joaquin"],7:["negro"],8:["negro"],9:["med","ind","susto"],10:["gen"],11:["pri","bra"]},
calle1_v={0:["cielo","ind","susto"],2:["med","ind","enfado"],3:["gen","ind"]},camarero1_v={0:["jefe:j_camarero"],1:["pri","ind","susto"],2:["med","vic","enfado"],4:["jefe:j_camarero"],5:["gen","vic"]},
apagon2_v={0:["gen","vic"],2:["agua"],3:["med","ind","feliz"],4:["agua"],6:["agua"],7:["pri","ris","feliz"],8:["agua"],9:["fuente"],10:["pri","","serio"],12:["gen","ind"]},
archivo1_v={0:["grua"],1:["dos:anselmo","ind"],3:["pri"],5:["med","ind"],8:["med","ens"]},sello1_v={0:["obj:i_sello1"],1:["gen","vic"],2:["med","ind","serio"],4:["med:fran","ens:"],5:["pri:fran"],6:["pri","que"]},
mohamed1_v={0:["med"],2:["pri"],3:["dos:jose"],4:["pri","","serio"],6:["pri","","serio"],8:["pri","","feliz"],9:["ido"],10:["gen","","feliz"]},
intro={0:["grua"],1:["med","vic"],3:["pri","que"],5:["med","ind"],6:["dos:joaquin"],10:["negro"],11:["negro"],12:["med","ind","susto"],14:["gen","vic"],17:["pri","bra"]},
calle1={0:["cielo","ind","susto"],2:["med","ind","enfado"],3:["gen","ind"]},camarero1={0:["jefe:j_camarero"],1:["pri","ind","susto"],2:["med","vic","enfado"],4:["jefe:j_camarero"],5:["gen","vic"]},
apagon={0:["fuente"],1:["med","ind","susto"],3:["sombras"],4:["pri","sus","susto"]},
apagon2={0:["gen","vic"],2:["agua"],3:["med","sus","susto"],4:["agua"],6:["agua"],7:["pri","ind","enfado"],8:["agua"],9:["fuente"],10:["pri","","serio"],12:["gen","ind"]},
archivo1={0:["grua"],1:["dos:anselmo","ind"],3:["pri"],7:["med","ind"],10:["med","ens"]},
sello1={0:["obj:i_sello1"],1:["gen","vic"],2:["med","ind","serio"],4:["med:fran","ens:"],5:["pri:fran"],7:["pri","ind"],8:["pri","que"]},
sello2={0:["obj:i_sello2"],1:["pri","","serio"],3:["gen","vic"]},
mohamed1={0:["med"],2:["pri"],4:["dos:jose"],6:["pri","","serio"],8:["pri","","serio"],10:["pri","","serio"],11:["ido"],12:["gen","","serio"]},
brujula={2:["med","ens"],3:["med","ind"],4:["pri"],6:["pri","","serio"],7:["pri","que"]},
otra={0:["giro"],1:["cielo","vic","susto"],2:["gen"],5:["med","ind"]},
sello3={0:["grua"],1:["med","ind"],4:["pri","ind","susto"],6:["pri","","serio"],7:["obj:i_sello3"],8:["med","","serio"]},
pescador1={0:["med"],4:["med","ens"],6:["pri","","serio"]},
sello4={0:["obj:i_sello4"],1:["med:fran","ens"],2:["zapa"],3:["pri","","triste"],4:["pri","","triste"],6:["gen"],7:["med:fran","ens"],8:["pri","","serio"],9:["pri:nacho"]},
sello5a={0:["grua"],1:["med","ens","serio"],2:["pri","","serio"],3:["pri","","serio"],4:["pri","","serio"],5:["pri","que"],6:["pri","","serio"],7:["gen"],9:["med","ens"]},
abuela1={0:["med","sal","feliz"],2:["pri","","feliz"],4:["med","ens"],5:["obj:i_foto"],6:["pri","","triste"],7:["pri","","triste"],8:["pri","","serio"]},
karim1={0:["obj:i_flotador"],1:["obj:i_flotador"],2:["pri","","susto"],3:["rea"],4:["med","ind","susto"],5:["obj:i_flotador"],6:["pri","","serio"],7:["obj:i_flotador"],8:["gen"],9:["pri","","enfado"],10:["med:nacho","ens"],12:["med","","serio"],13:["gen"]},
traicion={0:["grua"],1:["pri","ind","enfado"],2:["pri","","serio"],4:["pri","","serio"],5:["pri","ind","enfado"],6:["med","","serio"],7:["lado"],8:["med","ind","serio"],9:["pri","vic","feliz"],10:["sellos"],11:["med","","serio"],12:["pri","que","susto"],13:["pri","","triste"]},
origen={0:["grua"],1:["pri","","triste"],2:["pri","","triste"],3:["ninos"],4:["mayor"],5:["pri","","triste"],6:["med","","triste"],7:["pri","","serio"],9:["med","","serio"],10:["pri","","enfado"],11:["pri","","triste"]},
mohamed2={0:["pri","","enfado"],1:["med","ind"],2:["pri","","serio"]},
mohamed3={0:["med","dol"],1:["pri","","serio"],3:["med","que"],5:["med:mohamed","ris","feliz"],6:["entra"]},
relojero1={0:["grua"],1:["pri","ind","enfado"],2:["pri","","serio"]},
umbral1={0:["med:anselmo"],1:["pri","","feliz"],2:["polvo"],3:["lado"],4:["med","ind","susto"],5:["gen","vic"]},
final={0:["nino"],1:["pri","","serio"],2:["pri","","triste"],3:["pri","","triste"],4:["pri","","susto"],5:["abrazo"],6:["pri","","triste"],7:["med","","serio"],8:["pri","","feliz"],9:["pri","","feliz"],10:["pri","","feliz"],11:["pri","","feliz"],12:["pri","vic","feliz"],13:["pri","","enfado"],14:["cierra"]},
final2={0:["grua"],1:["med","ens"],3:["med","que"],6:["pri","que"],8:["med","que"],9:["pri","ris","feliz"],10:["corro"],11:["foto"]},
g_ladron={0:["jefe:j_ladron"]},g_perro={0:["jefe:j_perro"]},g_toro={0:["jefe:j_toro"],1:["pri","sus","susto"]},g_farero={0:["jefe:j_farero"]},g_prisa={0:["jefe:j_prisa"],1:["med","ind","susto"]},
g_ladron2={0:["pri","","triste"],2:["pri","","triste"],4:["pri","ris","feliz"]},g_perro2={0:["pri","","triste"],2:["pri","","triste"],4:["med","","feliz"]},g_toro2={0:["pri","","triste"],2:["pri","","triste"],4:["pri","ind","feliz"]},g_farero2={0:["pri","","triste"],2:["pri","","triste"],4:["pri","","feliz"]},g_prisa2={0:["pri","","triste"],2:["pri","","triste"],3:["gen"],4:["pri","ris","feliz"]}}
static var fu_:=Vector2.INF
func _fu()->Vector2: ## la fuente redonda de la plaza
	return Vector2(800.5,833.5)*16.
const FUE:={sello1=["anselmo"],sello4=["anselmo"],karim1=["karim"],umbral1=["karim"],apagon2=["mohamed"]} ## voces que no estan delante
const SIN:=["dim_no"]
static func vale(q:String)->bool: ## que escenas se ruedan: la historia; los recados de la calle siguen en su recuadro
	return bool(G.cfg.get("cine",true)) and not q in SIN and not q.begins_with("q_") and not q.begins_with("ll_") and not q.begins_with("pan_") and Guion.TX.esc.has(q)
var M:Mundo:
	get:return Ent.M
var pis:={} ## suelo al que se llega desde la puerta, cuando se rueda en un local
func empieza(q:String,l:Array)->void:
	id=q;L=l;n=0;li=-1;on=true;D={};or_=[];fx={};ult="";dentro=not M.map.ciudad;M.foto={};P0=M.yo.p
	var NP:=[];for e in L:if e[0]!="N" and not e[0] in Dat.HE and not e[0] in NP and not e[0] in FUE.get(q,[]) and M3.lee("p_"+Guion.SP.get(e[0],e[0])).size()>0:NP.append(e[0])
	cen=M.yo.p
	if q in["apagon","apagon2","camarero1"]:cen=_fu()+(M.yo.p-_fu()).normalized()*172.
	if M.sala!="" and M.map.js.has("salas") and M.map.js.salas.has(M.sala):var o:Dictionary=M.map.js.salas[M.sala];cen=cen.clamp(Vector2(int(o.x)*16+94,int(o.y)*16+70),Vector2(int(o.x)*16+226,int(o.y)*16+150))
	if real0(NP)==Vector2.INF and not dentro and not id in["apagon","apagon2","camarero1"]:cen=_claro(cen)
	g0=_mejor();var R:=Vector2(cos(g0),-sin(g0));var F:=Vector2(sin(g0),cos(g0));var real:=Vector2.INF
	for x in NP:
		for g in M.N:if g.sp==Guion.SP.get(x,x) and g.p.distance_to(M.yo.p)<130. and real==Vector2.INF:real=g.p;NP.erase(x);NP.push_front(x);break
		if real!=Vector2.INF:break
	if real!=Vector2.INF:cen=real-R*34.+F*8.
	pis={}
	if M.map.id=="casas" and M.map.js.salas.has(M.sala): ## en un local, todos del lado de la puerta: nadie detras de la barra
		var o:Dictionary=M.map.js.salas[M.sala];var q0:=Vector2i(int(o.x)+9,int(o.y)+9);var pi_:=[q0];pis[q0]=1
		while pi_.size()>0:
			var z:Vector2i=pi_.pop_back()
			for d in[Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
				var w:Vector2i=z+d
				if not pis.has(w) and w.x>=int(o.x)+2 and w.x<int(o.x)+18 and w.y>=int(o.y)+2 and w.y<int(o.y)+10 and M.map.c(w.x,w.y)==0:pis[w]=1;pi_.append(w)
		if real!=Vector2.INF:
			var rc:=Mapa.ce(real)
			for k in[1,2]:if M.map.c(rc.x,rc.y+k)==1:for w in pis.keys():if w.y<=rc.y+k:pis.erase(w) ## quien atiende esta tras la barra: los demas, delante
			if pis.is_empty():pis[q0]=1
			var me:=1e9;var ce_:=cen;var ab_:=Vector2(0,64 if pis.size()<100 else 30)
			for w in pis:
				var u:=Vector2(w*16)+Vector2(8,8);var di_:=u.distance_to(real+ab_);var li_:=0
				for a in[Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(1,1),Vector2i(-1,1),Vector2i(2,0),Vector2i(-2,0)]:li_+=int(pis.has(w+a))
				if di_-li_*7.<me:me=di_-li_*7.;ce_=u
			cen=ce_.clamp(Vector2(int(o.x)*16+112,int(o.y)*16+60),Vector2(int(o.x)*16+214,int(o.y)*16+150))
	var H:=Dat.HE.filter(func(h):return h in M.est.grupo);H.erase(M.yo.h);H.push_front(M.yo.h)
	var hab_:=H.filter(func(h):return L.any(func(e):return e[0]==h));H=hab_+H.filter(func(h):return not h in hab_)
	var S:=[[-8,10],[-31,-2],[-54,9],[-20,-26],[-45,-27]];var de:=27. if NP.is_empty() else 0.
	for i in H.size():_mete(H[i],cen+R*(S[i][0]+de)+F*S[i][1],i)
	for i in NP.size():
		var w:=cen+R*(34.+i*25.)+F*(0.-i*6.);if i==0 and real!=Vector2.INF:w=real
		_mete(NP[i],w,5+i,i==0 and real!=Vector2.INF)
	for x in D.values():x.f=F;x.yaw=atan2(F.x,F.y)
	_plano(_gen(1.))
func real0(NP:Array)->Vector2:
	for x in NP:
		for g in M.N:if g.sp==Guion.SP.get(x,x) and g.p.distance_to(M.yo.p)<130.:return g.p
	return Vector2.INF
func _claro(q:Vector2)->Vector2: ## un sitio con aire alrededor, para que quepan los cinco
	var me:=q;var mv:=-1e9
	for r in 7:
		for a in(1 if r==0 else 10):
			var w:=q+Vector2.from_angle(a*TAU/10.)*r*17.;if not M.yo.cabe(w,Ent.AND):continue
			var v:=-r*.55;var c:=Mapa.ce(w)
			for y in range(-3,4):for x in range(-4,5):if M.map.c(c.x+x,c.y+y)!=0 or M.map.oc.has(Vector2i(c.x+x,c.y+y)):v-=1.2 if absi(x)<3 and absi(y)<2 else .5
			if v>mv:mv=v;me=w
	return me
func _mete(h:String,q:Vector2,i:int,fijo:=false)->void:var d:=Doble.new().pon(h,q if fijo else _libre(q),i);D[h]=d;or_.append(h)
func _libre(q:Vector2)->Vector2: ## el sitio pisable mas cercano, sin ponerse encima de otro
	for r in 9:
		for a in(1 if r==0 else 12):
			var w:=q+Vector2.from_angle(a*TAU/12.)*r*6.
			if not pis.is_empty() and not pis.has(Mapa.ce(w)):continue
			if M.yo.cabe(w,Ent.AND) and not D.values().any(func(x):return x.p.distance_to(w)<15.):
				if not dentro and r<8:var c:=Mapa.ce(w);if M.map.c(c.x+1,c.y)==1 or M.map.c(c.x-1,c.y)==1 or M.map.c(c.x,c.y+1)==1 or M.map.c(c.x,c.y-1)==1:continue ## pegado a un arbol, no
				return w
	return q
func _mejor()->float: ## desde que lado se rueda: que detras haya ciudad y no una pared en las narices
	if dentro:return deg_to_rad(randf_range(-12.,16.))
	if id in["apagon","apagon2","camarero1"]:var d:=cen-_fu();return atan2(d.x,d.y)+.35
	var me:=M.vis.giro;var mv:=-1e9;var w3:=M.vis.w3
	for i in 16:
		var a:=i*TAU/16.;var u:=Vector2(sin(a),cos(a));var v:=-absf(angle_difference(M.vis.giro,a))*.25;var q:=cen*.0625;var de:=99.;var al:=0.
		for s in range(2,44,2):
			var x:=int(q.x-u.x*s);var z:=int(q.y-u.y*s)
			if x<0 or z<0 or x>=w3.hw or z>=w3.hz:break
			var h:float=w3.hh[z*w3.hw+x]*.125
			if h>1.5 and de>90.:de=s
			al=maxf(al,h/s)
		v+=-2. if de<4. else(1.2 if de<34. else 0.);v+=minf(al,.5)
		for s in range(1,6):if w3.hh.size()>0:var x:=clampi(int(q.x+u.x*s),0,w3.hw-1);var z:=clampi(int(q.y+u.y*s),0,w3.hz-1);if w3.hh[z*w3.hw+x]>8:v-=.35
		if v>mv:mv=v;me=a
	return me
func fin()->void:
	on=false;D={};fx={}
	if M.vis:M.vis.w3.cam.near=4.
## ---------------------------------------------------------------- planos
func _v(q:Vector2,al:float,g:float,p:float,y:float,r:=2.2)->Dictionary:return {c=q,al=al,g=g,p=deg_to_rad(p),y=y,r=r}
func _plano(a:Dictionary,b={},t:=340)->void:a_=a;b_=b if b is Dictionary and not b.is_empty() else a;pk=0;pt=t
func _gr()->Vector2: ## centro del grupo
	var s:=Vector2.ZERO;var k:=0
	for x in D.values():if x.alq>.1 and x.es>.9:s+=x.p;k+=1
	return s/maxi(1,k)
func _an()->float: ## lo ancho que es
	var c:=_gr();var r:=20.;for x in D.values():if x.alq>.1:r=maxf(r,absf((x.p-c).dot(Vector2(cos(g0),-sin(g0)))))
	return r*.0625
func _gen(s:=1.)->Dictionary:var c:=_gr();return _v(c,maxf(4.3,_an()*1.42)*s,g0+.10,17. if not dentro else 25.,1.25,7.)
func _cara(d:Doble,al:float,ba:float,la:=0.)->Dictionary: ## plano de una persona: un poco de lado, a la altura de los ojos
	var g:=atan2(d.f.x,d.f.y);var s:=signf(angle_difference(g0,g)) if absf(angle_difference(g0,g))>.05 else(1. if d.ix%2 else -1.);g-=s*.34;g=g0+clampf(angle_difference(g0,g),-.95,.95);var hd:=d.alto()-.44*d.es
	return _v(d.p+Vector2(cos(g),-sin(g))*la,al,g,8. if not dentro else 13.,hd-ba,1.5)
func fija(g:float,p_:float,al:float,y:float,d:Vector2)->void: ## para hacer fotos en las pruebas
	on=true;g0=g;a_=_v(M.yo.p+d*16.,al,g,rad_to_deg(p_),y,6.);b_=a_;pk=0;pt=10
func linea(i:int)->void: ## empieza una frase
	li=i;lk=0;var e:Array=L[i];var q:String=e[0];var tx:String=e[2];var X:Array=PL.get(id,{}).get(i,[]);var d:Doble=D.get(q);var pl:String=X[0] if X.size()>0 else "";var ge:String=X[1] if X.size()>1 else "";var ca:String=X[2] if X.size()>2 else ""
	for x in D.values():x.hab=x==d;x.cej=lerpf(x.cej,0.,.5);x.ris=lerpf(x.ris,0.,.6);if x!=d and x.ges!="":x.ges="" if x.gk>40 else x.ges
	var R:=Vector2(cos(g0),-sin(g0));var F:=Vector2(sin(g0),cos(g0));var ant:Doble=D.get(vis_)
	if d: ## a quien mira el que habla, y los demas a el
		var ot:Doble=null
		for h in Dat.HE+D.keys():if h!=q and D.has(h) and tx.to_lower().contains(h if h!="jose" else "jose ") or h=="jose" and tx.contains("José") and D.has(h) and h!=q:ot=D[h];break
		if ot==null and ant and ant!=d:ot=ant
		if ot==null:for h in or_:if h!=q and D[h].alq>.1:ot=D[h];break
		if ot:d.mir=ot.p;d.f=((ot.p-d.p).normalized()+F*1.1).normalized()
		for x in D.values():if x!=d:x.mir=d.p;x.f=((d.p-x.p).normalized()*.9+F).normalized()
		if e[1]:d.ris=.9;for x in D.values():if x!=d and not ca in["serio","triste"] and randf()<.6:x.ris=.7
		if ge=="" and X.size()<2:ge=_gesto(q,tx)
		if ge=="ens:":ge="ens"
		if ge!="":d.gesto(ge)
		if tx.contains("?") and ca=="":d.cej=-.55
		elif tx.contains("¡") and ca=="":d.cej=-.3
		match ca:
			"susto":d.cej=-1.;for x in D.values():if x!=d:x.cej=-.7
			"enfado":d.cej=1.
			"serio":d.cej=.45;d.ris=0.
			"triste":d.cej=-.35;d.ris=-.25;for x in D.values():if x!=d:x.ris=-.15
			"feliz":d.ris=1.;d.cej=-.2
	if pl=="":pl=_dir(i,q,tx)
	ult=pl;var K:=pl.split(":");var su:Doble=D.get(K[1]) if K.size()>1 and D.has(K[1]) else d
	if d==null and su!=null and K[0] in["med","pri"] and ge!="":su.gesto("ens" if ge=="ens:" else ge)
	suj=(su.h if su else "") if K[0] in["med","pri"] else "";su2=null
	match K[0]:
		"grua":
			var a:=_gen(2.5);a.p=deg_to_rad(46.);a.y=2.2;var b:=_gen(1.05)
			if dentro:a=_gen(1.35);a.p=deg_to_rad(44.)
			_plano(a,b,mini(300,90+tx.length()*3))
		"gen":var a:=_gen(1.);var b:=_gen(.86);a.g+=.16;b.g-=.10;_plano(a,b,400)
		"lado":var a:=_gen(.9);a.g=g0+.62;var b:=_gen(.8);b.g=g0+.40;_plano(a,b,420)
		"corro":var a:=_gen(1.1);a.g=g0-.5;a.p=deg_to_rad(30.);var b:=_gen(.8);b.g=g0+.25;_plano(a,b,460)
		"giro":var a:=_gen(1.9);a.g=g0-1.5;a.p=deg_to_rad(38.);var b:=_gen(1.);_plano(a,b,300)
		"cielo":var a:=_gen(1.1);a.p=deg_to_rad(3.);a.y=3.2;var b:=a.duplicate();b.y=1.5;b.p=deg_to_rad(9.);_plano(a,b,220)
		"med":if su:_plano(_cara(su,2.9,.72),_cara(su,2.55,.62),340)
		"pri":if su:_plano(_cara(su,1.62,.18),_cara(su,1.42,.15),380)
		"rea":
			var x:Doble=D.get(vis_);if x==null or x==d:for h in or_:if D[h]!=d and h in Dat.HE:x=D[h];break
			if x:suj=x.h;_plano(_cara(x,1.7,.2),_cara(x,1.5,.16),380)
		"dos":
			if su and d and su!=d:_dos(d,su)
			elif d:_plano(_cara(d,2.9,.72),_cara(d,2.55,.62),340)
		"obj":
			fx={t="obj",o=K[1],p=_gr()+F*46.};var a:=_v(fx.p,3.7,g0+.5,16.,1.15,2.6);var b:=_v(fx.p,3.0,g0-.3,9.,1.2,2.4);_plano(a,b,420)
		"zapa":fx={t="obj",o="i_botas",p=_gr()+F*46.,zap=1};_plano(_v(fx.p,1.9,g0+.4,20.,.95,1.2),_v(fx.p,1.5,g0-.2,12.,1.,1.2),300)
		"negro":fx={t="negro"};_plano(_gen(1.),_gen(.85),400)
		"jefe":
			var q_:=_libre(cen-F*118.);fx={t="jefe",o=K[1],p=q_};var hh:=Lapiz.alto(K[1])*.0625;_plano(_v(q_,hh*1.15,g0+.35,5.,hh*.36,5.),_v(q_,hh*1.5,g0-.1,9.,hh*.46,7.),360)
			for x in D.values():x.mir=q_;x.f=(q_-x.p).normalized()
		"fuente","agua","sombras","ido","sellos","ninos","mayor","entra","polvo","nino","abrazo","cierra","foto":_especial(K[0],d,F,R)
	if d:vis_=q
	if i==0:M.j.dlg.neg=1.
func _dos(a:Doble,b:Doble)->void:
	suj=a.h;su2=b;var m:=(a.p+b.p)*.5;var u:=(b.p-a.p);var g:=atan2(u.y,-u.x);if absf(angle_difference(g,g0))>PI*.5:g+=PI
	g=g0+clampf(angle_difference(g0,g),-.7,.7);var al:=clampf(u.length()*.0625*.78+1.5,2.5,5.);var hd:=maxf(a.alto(),b.alto());_plano(_v(m,al*1.08,g+.10,9. if not dentro else 15.,hd-.95,2.2),_v(m,al*.95,g-.05,8. if not dentro else 14.,hd-.9,2.2),360)
func _especial(k:String,d:Doble,F:Vector2,R:Vector2)->void:
	match k:
		"fuente":
			var q:=_fu();fx={t="fuente",p=q};_plano(_v(q.lerp(cen,.45),15.,g0+.5,26.,3.,17.),_v(q.lerp(cen,.4),11.5,g0+.1,13.,3.4,17.),420)
			for x in D.values():x.mir=q;x.f=(q-x.p).normalized()
		"agua": ## la cara de Mohamed en el agua
			var q:=_fu()+(cen-_fu()).normalized()*84.;fx={t="agua",p=q,d=Doble.new().pon("mohamed",q,7)};var f_:Doble=fx.d;f_.f=(cen-q).normalized();f_.yaw=atan2(f_.f.x,f_.f.y);f_.es=2.4;f_.z=16.;f_.des=Vector4(.30,.75,1.,.42);f_.hab=true;f_.cej=.4
			_plano(_v(q,7.4,g0+.34,8.,4.1,4.),_v(q,5.6,g0-.05,5.,4.9,4.),420);for x in D.values():x.mir=q;x.f=(q-x.p).normalized()
		"sombras":
			fx={t="sombras",L=[]};for h in Dat.HE:if D.has(h):var s:=Doble.new().pon(h,D[h].p-F*15.+R*8.,D[h].ix);s.f=F;s.yaw=D[h].yaw;s.des=Vector4(.02,.01,.05,1.);s.al=.9;s.alq=.9;s.sub=1.;s.h="";fx.L.append(s)
			var a:=_gen(1.1);a.p=deg_to_rad(34.);a.y=.5;var b:=_gen(.95);b.p=deg_to_rad(12.);_plano(a,b,300);for x in D.values():x.cej=-1.;x.mir=x.p-F*30.
		"ido":
			var m:Doble=D.get("mohamed");if m:m.vel=.62;m.va=m.p+R*150.-F*70.;_plano(_v(m.p,4.2,g0+.2,10.,1.5,5.),_v(m.p+R*40.-F*26.,6.,g0+.05,14.,1.5,9.),420);for x in D.values():if x!=m:x.mir=m.p;x.f=R
		"sellos":
			fx={t="sellos",p=_gr()};var a:=_gen(.9);var b:=_gen(1.5);b.p=deg_to_rad(36.);_plano(a,b,240);M.sacude(5.);M.j.destello(.8);Snd.sfx("rompe");for x in D.values():x.cej=-1.;x.gesto("sus")
		"ninos","mayor":
			fx={t="ninos",L=[],k=0,m=k=="mayor"};var q:=_gr()+F*70.;var H:=["fran","nacho","jose","joserra","joaquin","karim","mohamed"]
			if k=="mayor":H=["mohamed"]
			for i in H.size():
				var s:=Doble.new().pon(H[i],q+R*(-96.-i*17.)+F*float(i%3)*9.,i);s.es=.66 if H[i]!="mohamed" else .76;if H[i]=="karim":s.es=.78
				s.des=Vector4(.75,.92,1.,.55);s.al=0.;s.alq=.8;s.cor=k!="mayor";s.vel=1.7 if k!="mayor" else .7;s.va=q+R*(150.-i*17.)+F*float(i%3)*9.;s.ris=1. if k!="mayor" else -.3;fx.L.append(s)
			for x in D.values():x.alq=0. if k=="ninos" else .0
			_plano(_v(q-R*20.,4.6,g0+.16,13.,1.,9.),_v(q+R*30.,4.,g0-.12,9.,1.,9.),420)
		"entra":
			if d:d.p=_libre(cen+R*70.-F*6.);d.al=0.;d.alq=1.;_plano(_cara(d,2.9,.7),_cara(d,2.3,.5),340);for x in D.values():if x!=d:x.cej=-.8
		"polvo":
			var m:Doble=D.get("anselmo");fx={t="polvo",p=m.p if m else _gr(),j=_gr()-F*130.}
			if m:m.alq=0.
			_plano(_gen(.9),_v(_gr()-F*60.,10.5,g0+.1,10.,3.,30.),330);for x in D.values():x.cej=-1.;x.mir=fx.j;x.f=(fx.j-x.p).normalized()
		"nino":
			var m:Doble=D.get("karim");if m:m.pose="sen";_plano(_v(m.p,3.6,g0+.5,24.,1.,2.4),_v(m.p,2.4,g0+.1,10.,.9,2.),420)
		"abrazo":
			var m:Doble=D.get("karim");var w:Doble=D.get("mohamed")
			if m and w:m.pose="";w.va=m.p+(w.p-m.p).normalized()*11.;w.vel=1.4;m.f=(w.p-m.p).normalized();w.ris=1.;m.ris=1.;w.mir=m.p;m.mir=w.p;_plano(_v(m.p,3.6,g0+.35,9.,1.4,2.),_v(m.p,2.9,g0,7.,1.45,2.),420)
			for x in D.values():if not x in[m,w]:x.ris=.8;x.gesto("apl")
		"cierra":fx={t="cierra",p=_gr()-F*90.};_plano(_gen(.85),_gen(1.35),420);for x in D.values():x.mir=fx.p;x.ris=.5
		"foto":
			for x in D.values():x.f=F;x.mir=x.p+F*60.;x.ris=1.;x.gesto("vic" if x.ix%2 else "sal")
			_plano(_gen(.95),_gen(.93),300);M.despues(26,func():M.j.destello(1.);Snd.sfx("clic"));fx={t="foto"}
func _dir(i:int,q:String,tx:String)->String: ## el realizador automatico
	if i==0:return "grua" if q=="N" or L.size()>6 else "gen"
	if q=="N" or not D.has(q):return "gen" if ult!="gen" else "lado"
	if tx.length()<34 and ult.begins_with("pri"):return "med"
	if i%5==3 and ult!="gen":return "gen"
	if vis_!="" and vis_!=q and D.has(vis_) and i%4==2:return "dos:"+vis_
	return "pri" if tx.length()<86 and not ult.begins_with("pri") or tx.length()>130 else "med"
func _gesto(q:String,t:String)->String:
	var l:=t.to_lower()
	if l.contains("ja, ja") or l.contains("jeje"):return "ris"
	if l.begins_with("buenas") or l.begins_with("hola") or l.contains("¡alto!"):return "sal"
	if l.contains("mirad") or l.contains("ahí") or l.contains("allí") or l.contains("ese ") or l.contains("esa ") or l.contains("fíjate") or l.contains("vamos"):return "ind"
	if t.contains("?") and randf()<.5 or l.contains("no sé") or l.contains("no lo sé"):return "que"
	if t.contains("¡") and q=="joaquin" and randf()<.6:return "vic"
	if t.contains("¡") and randf()<.35:return "ind"
	return "bra" if randf()<.10 else ""
## ---------------------------------------------------------------- cada paso
func tick()->void:
	if not on:return
	n+=1;lk+=1;pk+=1
	for x in D.values():x.paso()
	match fx.get("t",""):
		"agua":fx.d.paso();fx.d.z=16.+sin(n*.03)*2.
		"sombras":
			for s in fx.L:s.paso();s.sub=maxf(0.,s.sub-.008)
		"ninos":
			for s in fx.L:s.paso()
			if lk>150 and not fx.m:for s in fx.L:if s.h!="karim" and s.va==Vector2.INF:s.alq=0.
func cam(v:Vista)->void: ## la camara del juego se coloca donde dice el plano
	var t:=smoothstep(0.,1.,float(pk)/pt) if pt>0 else 1.;var c:Vector2=a_.c.lerp(b_.c,t);var al:=lerpf(a_.al,b_.al,t)
	v.giro=lerp_angle(a_.g,b_.g,t)+sin(n*.013)*.006;v.pica=lerpf(a_.p,b_.p,t)+sin(n*.017+1.)*.003;v.ce=c;v.alz=al;v.yv=lerpf(a_.y,b_.y,t);v.pw=1.
	var di:=al*.5/tan(deg_to_rad(v.w3.cam.fov*.5));v.w3.cam.near=maxf(.22,di-lerpf(a_.r,b_.r,t)) ## lo que estorba entre la camara y la escena no se ve
func dib(e:Lapiz)->void:
	var so:Doble=D.get(suj) if suj!="" else null;var gv:float=M.vis.giro;var u:=Vector2(sin(gv),cos(gv));var r_:=Vector2(u.y,-u.x)
	for x in D.values():
		if so and x!=so and x!=su2:
			var d:Vector2=x.p-so.p;if d.dot(u)>3. and absf(d.dot(r_))<M.vis.alz*16.*.62+8.:continue ## no se cruza por delante del que habla
		x.dib(e)
	var t:=n*.05
	match fx.get("t",""):
		"obj":
			var z:=13.+sin(n*.06)*1.5;e.obj(fx.o,fx.p,z,n*.02,Color.WHITE,.95);var br:=.5+.2*sin(n*.09)
			if fx.has("zap"):br=.9 if n%40<20 else .1
			e.halo(fx.p,z+5.,34.,Color(1,.85,.45,br*.6));e.sombra(fx.p,8.,.4);for i in 10:var a:=i*.628+t*.4;e.mota(Lapiz.v3(fx.p+Vector2.from_angle(a)*(12.+4.*sin(t+i)),z+4.+6.*sin(t*.7+i*2.)),1.2,Color(1,.9,.55,.8),0,true)
		"jefe":
			var F:=M3.lee(fx.o)
			if not F.is_empty():var f0:=int(n/9.)%maxi(1,mini(4,int(F.nc)));e.fig(fx.o,fx.p,0.,g0,f0,(f0+1)%maxi(1,mini(4,int(F.nc))),fposmod(n/9.,1.));e.sombra(fx.p,22.,.5)
		"fuente","agua":
			var q:Vector2=fx.p;var s:=smoothstep(0.,1.,minf(1.,lk/120.)) if fx.t=="fuente" else 1.
			for i in 34:var a:=i*2.4+t*.5;var h:=fposmod(i*.173+n*.006,1.);e.mota(Lapiz.v3(q+Vector2.from_angle(a)*(10.+6.*sin(i)),h*88.*s),3.2*(1.1-h*.6),Color(.55,.88,1.,.75*(1.-h*.5)),0,true)
			for i in 5:var a:=i*TAU/5.+t*.25;var P:=q+Vector2.from_angle(a)*44.;e.halo(P,64.*s,14.,Color(.5,.85,1.,.6*s));e.mota(Lapiz.v3(P,64.*s),6.,[Color("ff7060"),Color("60a8ff"),Color("70e080"),Color("ffc850"),Color("d080ff")][i],0,true)
			for i in 40:var a:=i*TAU/40.+t*.25;e.mota(Lapiz.v3(q+Vector2.from_angle(a)*44.,64.*s),1.8,Color(.7,.95,1.,.8*s),0,true)
			if fx.has("d"):fx.d.dib(e);e.halo(q,60.,110.,Color(.3,.7,1.,.14))
		"sombras":for s in fx.L:var k:float=1.-s.sub;e.cuerpo(s.fig,s.p,0.,s.yaw,s.A,Color(.06,.04,.12),s.des,.9,lerpf(.15,1.06,smoothstep(0.,1.,k)))
		"ninos":for s in fx.L:s.dib(e);if s.al>.1:e.halo(s.p,14.,30.,Color(.6,.85,1.,.20*s.al))
		"sellos":for i in 4:var a:=i*1.57+.5;var k:=minf(1.,lk/190.);var q:Vector2=fx.p+Vector2.from_angle(a)*(14.+k*k*110.);e.obj("i_sello%d"%(i+1),q,30.+k*46.,n*.12,Color.WHITE,.62);e.halo(q,34.+k*46.,22.,Color(1,.85,.5,.6))
		"polvo":
			for i in 40:var h:=fposmod(i*.137+lk*.008,1.);e.mota(Lapiz.v3(fx.p+Vector2(sin(i*2.3+t)*14.*(1.+h),cos(i*1.7)*9.),h*52.),1.7,Color(.9,.85,.7,(1.-h)*clampf(2.2-lk/110.,0.,1.)),0)
			if lk>60:var F:=M3.lee("j_umbral");if not F.is_empty():var al:=clampf((lk-60)/90.,0.,1.);e.fig("j_umbral",fx.j,0.,g0,0,mini(1,int(F.nc)-1),.5+.5*sin(t),Color.WHITE,Vector4.ZERO,al);e.halo(fx.j,60.,160.,Color(.7,.3,1.,.35*al))
		"cierra":var k:=clampf(1.-lk/200.,0.,1.);for i in 60:var a:=i*TAU/60.+t;e.mota(Lapiz.v3(fx.p+Vector2(cos(a)*cos(g0),-cos(a)*sin(g0))*46.*k,44.+sin(a)*40.*k),3.,Color(.75,.45,1.,k),0,true);e.halo(fx.p,44.,150.*k+4.,Color(.7,.4,1.,.6*k))
