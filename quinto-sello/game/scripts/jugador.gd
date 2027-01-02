extends Node
## Robot de pruebas: juega la aventura entera con los mismos botones que una persona. No va en el juego publicado.
## --robot=historia [--dios=1] [--desde=N] [--hasta=N] [--heroe=fran] [--todo=1]   --robot=red ...
var j:Node;var bo;var M:Mundo;var S:Dictionary;var tk:=0;var muertes:=0;var fallos:=[];var dios:=false;var AG:={};var hol:=0;var log_t:=0;var esq:=0;var tpas:=0;var usos:={};var par_:=false;var acaba:=false
func _ready()->void:
	S=JSON.parse_string(FileAccess.get_file_as_string("/home/user/Paella/quinto-sello/pruebas/sol.json"));dios=G.arg.has("dios");seed(int(G.arg.get("semilla","7")));_go.call_deferred()
func di(s:String)->void:print("[%d:%02d] %s"%[tk/3600,tk/60%60,s])
func tic(n:=1)->void:for i in n:await get_tree().physics_frame
func _physics_process(_d:float)->void:
	M=j.m;tk+=1
	if tk%900==0 and G.arg.has("pul"):di("· %s %s hp %.1f est %d eje %s b %d dlg %s menu %s trans %s E %d cel %s vel %s"%[M.map.id if M.map else "-",M.yo.p.round() if M.yo else "",M.yo.hp if M.yo else 0.,M.yo.est if M.yo else 0,bo.eje,bo.b,j.dlg.act,j.menu.pag,M.trans,M.E.size(),celda() if M.yo else "",M.yo.vel_ if M.yo else ""])
	if dios and M.yo:M.yo.hp=maxf(M.yo.hp,M.yo.vmax()*.6);M.yo.inv=2 if M.yo.est!=Heroe.DON else 0
	if j.dlg.act:
		bo.eje=Vector2.ZERO
		if j.dlg.q.size()>0:j.dlg.sel=int(j.dlg.q.Q[j.dlg.q.i][2]) if j.dlg.q.i<j.dlg.q.Q.size() else 0
		bo.b=G.ATQ if tk%6<2 else 0;if G.arg.has("rapido") and j.dlg.n>12 and j.dlg.q.is_empty():j.dlg.salta()
	elif j.menu.pag=="derrota" and Net.role!="cl":
		if j.menu.n>70:muertes+=1;par_=true;bo.b=0;bo.eje=Vector2.ZERO;j.reintenta()
	elif j.menu.pag=="creditos":bo.b=0;acaba=true
	elif j.menu.pag in["cartel","mochila","tienda","coa"] and j.menu.n>20:j.menu.cierra()
func libre()->bool:return not j.ocupado() and not M.trans and M.map!=null and M.yo.est in[Heroe.LIB,Heroe.ATA,Heroe.OBJ,Heroe.DON,Heroe.ESQ,Heroe.CAR]
func espera(mx:=3600)->void:
	bo.b=0;bo.eje=Vector2.ZERO;var n:=0
	while not libre() and n<mx and not acaba and j.menu.pag!="findes":n+=1;await tic()
	if n>=mx:falla("espera infinita: dlg %s menu %s trans %s est %d"%[j.dlg.ids if j.dlg.act else "-",j.menu.pag,M.trans,M.yo.est])
func falla(t:String)->void:fallos.append(t);di("FALLO: "+t+"  mapa %s sala %s celda %s"%[M.map.id if M.map else "-",M.sala,Mapa.ce(M.yo.p)])
func pulsa(q:int,n:=3)->void:
	bo.b=0;await tic(2);bo.b=q;await tic(n);bo.b=0;await tic(1)
func mira(d:Vector2)->void:bo.eje=d;await tic(2);bo.eje=Vector2.ZERO;await tic(1)
## ------------------------------------------------------------------ rutas
func _solida(x:int,y:int,fin:Vector2i)->bool:
	var v:=Vector2i(x,y)
	if v==fin:return false
	var q:=M.map.c(x,y)
	if q!=0:return true
	var o=M.map.oc.get(v)
	if o!=null:
		if o.t=="puerta" and o.s==0:return not(o.d.k=="k" and int(M.est.llaves.get(M.map.id,0))>0 or o.d.k=="j" and M.est.llavon.has(M.map.id) or o.d.k=="g")
		if o.t=="pinchos":return false
		if o.t=="salida":return true
		if o.t in["placa","placag","prisa"]:return false
		if o.t=="portal":return true
		if o.t in["olla","roca"]:return o.s==0
		if o.solida(1,M.yo):return true
	return M.map.ciudad and M.mata_en(x,y)
func ruta(a:Vector2i,b:Vector2i)->Array:
	var g:AStarGrid2D;var id:String=M.map.id
	if M.map.ciudad:
		if not AG.has(id):
			g=AStarGrid2D.new();g.region=Rect2i(0,0,M.map.w,M.map.h);g.diagonal_mode=AStarGrid2D.DIAGONAL_MODE_NEVER;g.update()
			for y in M.map.h:for x in M.map.w:if M.map.c(x,y)!=0 or M.mata_en(x,y):g.set_point_solid(Vector2i(x,y))
			AG[id]=g
		g=AG[id];var pu:=[]
		for c in M.map.oc:
			if not g.region.has_point(c):continue
			var s:=_solida(c.x,c.y,b);if s!=g.is_point_solid(c):pu.append([c,g.is_point_solid(c)]);g.set_point_solid(c,s)
		if not g.region.has_point(a) or not g.region.has_point(b):return []
		var sb:=g.is_point_solid(b);var sa:=g.is_point_solid(a);g.set_point_solid(b,false);g.set_point_solid(a,false);var r:=g.get_id_path(a,b);g.set_point_solid(b,sb);g.set_point_solid(a,sa)
		for q in pu:g.set_point_solid(q[0],q[1])
		return Array(r)
	g=AStarGrid2D.new();g.region=Rect2i(0,0,M.map.w,M.map.h);g.diagonal_mode=AStarGrid2D.DIAGONAL_MODE_NEVER;g.update()
	for y in M.map.h:for x in M.map.w:
			if _solida(x,y,b) and Vector2i(x,y)!=a:g.set_point_solid(Vector2i(x,y))
			elif M.map.oc.get(Vector2i(x,y))!=null and M.map.oc[Vector2i(x,y)].t in["pinchos","puerta","placa"]:g.set_point_weight_scale(Vector2i(x,y),6. if M.map.oc[Vector2i(x,y)].t!="puerta" or M.map.oc[Vector2i(x,y)].s==0 else 1.)
	return Array(g.get_id_path(a,b))
func celda()->Vector2i:return Mapa.ce(M.yo.p-Vector2(0,3))
func apaga()->void:bo.b=0;bo.eje=Vector2.ZERO
## anda hasta una casilla. op: corre, don (mantener un boton), nolucha
func ve(b:Vector2i,op:={})->bool:
	var id:String=M.map.id;var fa:=0;var rt:=[];var i:=0;var qu:=0;var ul:=Vector2.ZERO;par_=false
	while true:
		if par_ or M.map==null or M.map.id!=id:apaga();return false
		if not libre():await espera();continue
		if M.yo.pat:M.yo.baja()
		if celda()==b and M.yo.p.distance_to(Mapa.px(b))<(2.2 if op.has("fino") else 4.):
			apaga()
			if op.has("fino"):
				await tic(9)
				if M.yo.p.distance_to(Mapa.px(b))>3.:continue
			return true
		if rt.is_empty():
			rt=ruta(celda(),b);i=0
			if rt.is_empty():
				var c0:=celda()
				if M.map.c(c0.x,c0.y)!=0 and fa<3:fa+=1;await tic(40);continue
				apaga();return false
		if not op.has("nolucha") and await _pelea(op):rt=[];continue
		while i<rt.size() and M.yo.p.distance_to(Mapa.px(rt[i]))<(1.8 if op.has("fino") else 3.2):i+=1
		if i>=rt.size():rt=[];continue
		var q:=Mapa.px(rt[i]);var d:=q-M.yo.p
		if d.length()>40.:rt=[];continue
		var o=M.map.oc.get(rt[i])
		if o!=null and o.t=="puerta" and o.d.k=="g" and o.s==0:await _revienta(o);rt=[];continue
		bo.eje=d.normalized() if d.length()>1. else Vector2.ZERO
		if absf(d.x)<1.5:bo.eje=Vector2(0,signf(d.y))
		elif absf(d.y)<1.5:bo.eje=Vector2(signf(d.x),0)
		if o!=null and o.t=="pinchos" and M.n%130>40 and not op.has("don") and celda()!=rt[i] and M.map.oc.get(celda())!=o:bo.eje=Vector2.ZERO
		if op.has("fino") and M.yo.p.distance_to(Mapa.px(b))<14.:bo.eje*=.45
		bo.b=int(op.get("don",0))
		if op.has("corre") and M.yo.cd<=0 and i+5<rt.size() and rt[i+5]-rt[i]==(rt[i+1]-rt[i])*5 and absf(d.normalized().dot(Vector2(rt[i+1]-rt[i])))>.95:bo.b|=G.ESQ ## solo en rectas
		await tic();qu=qu+1 if M.yo.p.distance_to(ul)<.3 else 0;ul=M.yo.p
		if qu>116 and G.arg.has("pul"):di("qu %d p %s eje %s bo %s yoeje %s v %s libre %s quieto %s est %d emp %d cong %s n %d"%[qu,M.yo.p,bo.eje,bo.b,M.yo.eje,M.yo.vel_,libre(),M.quieto(),M.yo.est,M.yo.emp,M.cong,M.n])
		if qu>120:
			qu=0;fa+=1;rt=[];apaga();await pulsa(G.ATQ);await espera();bo.eje=Vector2.from_angle(randf()*TAU);await tic(16);apaga()
			if G.arg.has("pul"):di("ATASCO rt %d q %s p %s eje %s vel %s est %d pat %s ctx %s cabe %s cerca %s gente %s oc %s"%[i,q,M.yo.p,d.normalized(),M.yo.vel_,M.yo.est,M.yo.pat,M.ctx,M.yo.cabe(M.yo.p+d.normalized(),M.yo.modo()),M.vida.filter(func(w):return w.p.distance_to(M.yo.p)<50.).map(func(w):return w.t),M.N.filter(func(w):return w.p.distance_to(M.yo.p)<50.).size(),M.E.values().filter(func(w):return w.p.distance_to(M.yo.p)<80.).map(func(w):return [w.t,w.con,w.st])])
			if fa>6:falla("atascado hacia %s (%s)"%[b,o.t if o else "-"]);return false
	return false
func _revienta(o:Cosa)->void:
	await pon("fran");var d:=(o.p+Vector2(0,-16)-M.yo.p);var u:=Vector2(signf(d.x),0) if absf(d.x)>absf(d.y) else Vector2(0,signf(d.y));await mira(u);await pulsa(G.DON);await tic(40)
	if o.s==0 and M.yo.nv<2.:await tic(240)
func pon(h:String)->void:
	if M.yo.h!=h:M.pide(["act",h]);await tic(4)
## ------------------------------------------------------------------ pelear
func _cura_()->void:
	if M.yo.hp<=M.yo.vmax()*.35 and int(M.est.inv.get("bocata",0))>0:M.pide(["obj","bocata"]);await pulsa(G.OBJ);await espera()
	elif M.yo.hp<=2. and usos.get(tk/600,0)<1:usos[tk/600]=1
func _pelea(op:={})->bool:
	var r:=float(op.get("r",42.));var b:=M.cerca(M.yo.p,r)
	if b==null or b.jefe and not op.has("jefe"):return false
	if b.con in["electrica"] and b.st==Bicho.ACTUA:return false
	await golpea(b);return true
func amenaza()->Vector2: ## hacia donde apartarse
	var a:=Vector2.ZERO;var p:=M.yo.p
	for x in M.P:
		if x.de!=0:continue
		if x.t in["aviso","bomba"]:
			if x.p.distance_to(p)<30.:a+=(p-x.p).normalized()*1.4
			continue
		if x.t=="rayo":continue
		var d:Vector2=p+Vector2(0,-6)-x.p
		if d.length()<62. and x.v.length()>.1 and x.v.normalized().dot(d.normalized())>.55:var o:Vector2=x.v.orthogonal().normalized();a+=o*(1. if o.dot(d)>0 else -1.)*(1.4-d.length()/62.)
	return a
func golpea(b:Bicho)->void:
	var n:=0
	while is_instance_valid(b) and M.E.has(b.id) and b.hp>0. and n<260 and libre():
		n+=1;var d:=b.p-M.yo.p;var L:=d.length();var u:=d.normalized();var al:=M.yo.alcance()+(10. if b.jefe else 0.)
		if L>120. or b.intocable() and n>60:break
		var am:=amenaza()
		if am.length()>.7 and M.yo.cd<=0 and randf()<.10:bo.eje=am.normalized();bo.b=0;await tic();bo.b=G.ESQ;await tic(3);bo.b=0;continue
		if b.st==Bicho.AVISO and L<46. and not b.jefe and randf()<.05:bo.eje=u.orthogonal();await tic();bo.b=G.ESQ;await tic(2);bo.b=0;continue
		if b.st in[Bicho.AVISO,Bicho.ACTUA] and b.con in["lanza","salta"] and L<40.:bo.eje=(u.orthogonal()-u*.3+am).normalized();bo.b=0
		elif L<al:
			bo.eje=u if ang(M.yo.f,u)>.5 else Vector2.ZERO;bo.b=G.ATQ if n%5<2 and ang(M.yo.f,u)<.8 else 0
		else:bo.eje=(u+am*.7).normalized();bo.b=0
		await tic()
	apaga();await _cura_()
static func ang(a:Vector2,b:Vector2)->float:return absf(a.angle_to(b))
func limpia(s:String,mx:=5400)->void: ## mata a todo lo que hay en la sala
	var n:=0
	while n<mx and not par_:
		var L:=M.E.values().filter(func(b):return b.sala==s and b.hp>0. and b.t!="ladrona")
		if L.is_empty():break
		if not libre():await espera()
		var V:=L.filter(func(b):return not b.intocable());var o:Bicho=null;var m:=1e9
		for b in(V if V.size()>0 else L):if b.p.distance_to(M.yo.p)<m:m=b.p.distance_to(M.yo.p);o=b
		n+=1
		if o.con=="timido" and m<46. and o.alfa<.8: ## se le espera de espaldas y se le pega al girarse
			await mira((M.yo.p-o.p).normalized());await tic(20);n+=24;continue
		if o.intocable():
			if o.con in["estatua","entierra","timido"]:bo.eje=(o.p-M.yo.p).normalized() if m>30. else Vector2.ZERO
			await tic();continue
		var rt:=ruta(celda(),Mapa.ce(o.p-Vector2(0,3)))
		if m>60. and rt.size()>2 and rt.size()<40:
			for i in range(1,mini(rt.size(),5)):
				var q:=Mapa.px(rt[i]);var k:=0
				while M.yo.p.distance_to(q)>3. and k<40 and libre():k+=1;n+=1;bo.eje=(q-M.yo.p).normalized();await tic()
				if M.cerca(M.yo.p,34.):break
			continue
		if rt.is_empty() and m>34.: ## al otro lado de un hueco: a distancia
			for w in["tirachinas","petardos","chancla"]:if M.est.inv.has(w):M.pide(["obj",w]);await mira((o.p-M.yo.p).normalized());await pulsa(G.OBJ);await tic(30);n+=40;break
			n+=30;await tic(30);continue
		var t0:=tk;await golpea(o);n+=tk-t0+1
	apaga()
	if n>=mx:falla("no acaba con la sala "+s+": "+str(M.E.values().filter(func(b):return b.sala==s).map(func(b):return[b.t,b.p,b.st,b.k,b.cd,b.hp,b.alfa,b.f]))+" yo "+str([M.yo.p,M.yo.est,M.yo.hp,M.yo.f,M.quieto(),ruta(celda(),celda()+Vector2i(1,1)).size()]))
	await espera()
const DEB:={fuego="farol",chancla="chancla",bomba="petardos",cana="cana_p",piedra="tirachinas",hielo="poniente",viento="levante"}
var co_:="";var cok_:=0
func _jefes()->void: ## cada jefe en una sala vacia, con los cinco
	j.nueva("fran",1);await tic(80);M=j.m;avanzada(M.est,int(G.arg.get("ava","30")));M.est.vmax=int(G.arg.get("vm","40"));M.sincro();Snd.para()
	for q in str(G.arg.jefes).split(","):
		if q=="farazo":
			M.est.hora=12.;M.va("r",Coloso.CEN+Vector2(0,150));await tic(90);await espera();M.yo.hp=M.yo.vmax();Coloso.empieza(M);await tic(5);await jefe();await tic(200);await espera();di("duros %d vmax %d"%[int(M.est.duros),int(M.est.vmax)]);continue
		M.est.ab["J:d1:anguila"]=1;M.va("d1",Vector2(20*16+160,110.));await tic(90);await espera();M._pon_jefe(q,M.yo.p+Vector2(0,-30),"H");await tic(5)
		di("grupo %s com %d"%[M.est.grupo,M.com.size()]);await jefe();await tic(150);await espera()
	di("FIN fallos=%d"%fallos.size());get_tree().quit()
func _repar(b:Jefe)->bool: ## cerrado: a su losa o a la palanca mas cercana
	if b.co=="" or b.co=="cebo" or b.los.is_empty():return false
	var w_:=Vector2.ZERO
	if b.co=="losas":for x in b.los:if x.h==M.yo.h:w_=x.p
	if b.co=="palancas":
		var md:=1e9
		for i in b.los.size():
			var x=b.los[i];var q_:float=x.p.distance_to(M.yo.p)
			if M.ots.size()>0:q_=0. if i==(0 if Net.role=="host" else 1) else 9.
			if q_<md:md=q_;w_=x.p
		if M.yo.p.distance_to(w_)<20.:bo.eje=(w_-M.yo.p).normalized()*.3;await tic(3);bo.b=G.ATQ;await tic(2);bo.b=0;await tic(20);return true
	var wf:=w_;if w_!=Vector2.ZERO:w_=b.via(M.yo,w_)
	if w_!=Vector2.ZERO:bo.b=0;bo.eje=(w_-M.yo.p).limit_length(1.) if wf!=w_ or w_.distance_to(M.yo.p)>5. else Vector2.ZERO;await tic();return true
	return false
var azc:=0
func _coloso(b:Coloso)->void: ## el Faro: a los pies, al puno o a la linterna; y fuera de las marcas
	var Y:=M.yo;azc+=1
	if Y.hp<=Y.vmax()*.35 and int(M.est.inv.get("bocata",0))>0:M.pide(["obj","bocata"]);await pulsa(G.OBJ);await espera();return
	var hu:=Vector2.ZERO;var D:=Y.p-b.p
	if b.st in[Bicho.AVISO,Bicho.ACTUA]:
		match b.at:
			"pisa":var q:=b.de_(Coloso.PUN) if b.k>30 else b.tg;if b.k>18 and Y.p.distance_to(q)<74.:hu=(Y.p-q).normalized()
			"salto":if Y.p.distance_to(b.tg)<92.:hu=(Y.p-b.tg).normalized()
			"gira":if D.length()<180. and D.length()>44.:hu=D.normalized()*(1. if D.length()>100. else -1.)
			"luz":if b._haz_da(b.dir.rotated(b.sg*.16)):bo.eje=-b.dir.orthogonal()*b.sg;bo.b=0;await tic();bo.b=G.ESQ;await tic(3);bo.b=0;await tic(8);return
	if hu!=Vector2.ZERO:bo.eje=hu;bo.b=G.ESQ if Y.cd<=0 and azc%30==0 else 0;await tic();return
	var x:Bicho=null;var m:=1e9
	for z in b.pa:if z.on:var l:float=z.p.distance_to(Y.p)-(60. if z.i>1 else 0.);if l<m:m=l;x=z
	if x==null:bo.eje=Vector2.ZERO;bo.b=0;await tic();return
	var d:=x.p-Y.p;if d.length()<Y.alcance()+14.:bo.eje=d.normalized() if ang(Y.f,d)>.5 else Vector2.ZERO;bo.b=G.ATQ if azc%5<2 else 0
	else:bo.eje=d.normalized();bo.b=0
	await tic()
func jefe()->void: ## pelea con el jefe que haya
	co_=""
	var b:Jefe=M.jefe;var n:=0;var u0:=0;var hp0:=M.yo.hp
	if b==null:return
	di("jefe %s vida %d"%[b.t,int(b.mx)])
	while M.jefe==b and is_instance_valid(b) and n<60*60*6 and not par_:
		if b.hp<=0.:apaga();await tic(10);continue
		if not libre():await espera();continue
		if b is Coloso:n+=1;await _coloso(b);continue
		n+=1;var d:=b.p-M.yo.p;var L:=d.length();var u:=d.normalized();var c:String=b.c.deb;var am:=amenaza();if b.co!="" and b.co!=co_:di("  cerrado: "+b.co)
		if b.co=="" and co_!="":di("  abierto en %d pasos"%cok_)
		co_=b.co;cok_=b.cok;if b.co!="":c=""
		if b.t=="umbral" and M.yo.h!=Dat.HE[b.ojo_] and M.n-M.rel>30:await pon(Dat.HE[b.ojo_])
		if M.yo.hp<=M.yo.vmax()*.35 and int(M.est.inv.get("bocata",0))>0:M.pide(["obj","bocata"]);await pulsa(G.OBJ);await espera();continue
		if b.st!=Bicho.ATUR and b.cdb<=0 and tk-u0>150 and M.yo.nv>=1.5:
			if DEB.has(c) and M.est.inv.has(DEB[c]) and L<120.:
				u0=tk;M.pide(["obj",DEB[c]]);await tic(2);await mira(u);await pulsa(G.OBJ);continue
			if c=="empujon" and L<70.:u0=tk;await pon("jose");await mira(u);await pulsa(G.DON);continue
			if c=="esprint" and L<110.:u0=tk;await pon("joaquin");bo.eje=u;bo.b=G.DON;await tic(30);apaga();continue
			if c=="reflejo" and am.length()>.3:u0=tk-90;await pon("nacho");await mira(u);bo.b=G.DON;await tic(50);apaga();continue
		if am.length()<.6 and await _repar(b):continue
		if b.st==Bicho.ACTUA and b.at=="embiste" and L<90. or am.length()>.75:
			bo.eje=(am.normalized() if am.length()>.3 else u.orthogonal()*(1. if (n/200)%2 else -1.));if M.yo.cd<=0:bo.b=0;await tic();bo.b=G.ESQ;await tic(3);bo.b=0
			await tic(4);continue
		if b.st in[Bicho.AVISO,Bicho.ACTUA] and L<74. and b.c.mov!="fijo" or b.st==Bicho.VAGA and b.cd<14 and L<56.: ## hay que saber retirarse
			var w:=-u;var ce:=(b.cen-M.yo.p)
			if ce.length()>70.:w=(w*.6+ce.normalized()*.5+u.orthogonal()*(.8 if (n/240)%2 else -.8)).normalized()
			bo.eje=(w+am).normalized();bo.b=0;await tic();continue
		var des:=b.p
		if b.co=="cebo":c="espalda"
		if c=="espalda" and b.st!=Bicho.ATUR:des=b.p-b.f*26.
		var dd:=des-M.yo.p
		if L<M.yo.alcance()+16. and(c!="espalda" or dd.length()<16. or b.st==Bicho.ATUR):bo.eje=u if ang(M.yo.f,u)>.5 else Vector2.ZERO;bo.b=G.ATQ if n%5<2 else 0
		else:bo.eje=(dd.normalized()+am*.8).normalized();bo.b=0
		await tic()
	apaga();di("  jefe acabado en %d s, vida %.1f/%d, muertes %d"%[n/60,M.yo.hp,int(M.yo.vmax()),muertes])
	if n>=60*60*6:falla("jefe eterno "+b.t)
	await espera()
## ------------------------------------------------------------------ mazmorras
const DD:={u=Vector2(0,-1),d=Vector2(0,1),l=Vector2(-1,0),r=Vector2(1,0)}
func abs_(s:String,t:String)->Vector2i:var o:Dictionary=M.map.js.salas[s];var a:=t.split(",");return Vector2i(int(o.x)+2+int(a[0]),int(o.y)+2+int(a[1]))
func usa(o:String)->void:M.pide(["obj",o]);await tic(2);await pulsa(G.OBJ);await tic(14)
func junto_a(q:Vector2i,mn:=1,mx:=1)->Array: ## casilla desde la que se ve q en linea recta: [casilla, direccion]
	var o:=[];for k in DD:
		var d:=Vector2i(DD[k]);var ok:=true
		for i in range(1,mx+1):
			var w:=q-d*i;var c:=M.map.c(w.x,w.y);if c==1 or M.map.oc.get(w)!=null and M.map.oc[w].solida(1,M.yo) and not M.map.oc[w].t in["pinchos","placa"]:ok=false
			if not ok:break
			if i>=mn and not _solida(w.x,w.y,Vector2i(-1,-1)):var r:=ruta(celda(),w);if r.size()>0:o.append([r.size(),w,DD[k]])
	o.sort_custom(func(a,b):return a[0]<b[0]);return o[0].slice(1) if o.size()>0 else []
func resuelve(s:String)->void:
	for it in String(S[M.map.id][s]).replace("i:cana","i:cana_p").split(" ",false):
		if par_:return
		var a:=it.split(":");await espera();var K:String=a[0]
		match K:
			"k":await limpia(s)
			"g":if not await ve(abs_(s,a[1]),{r=30.}) and not par_:falla("no llega a %s en %s"%[a[1],s])
			"f":await mira(DD[a[1]])
			"a":await pulsa(G.ATQ);await tic(16)
			"w":await tic(int(a[1]))
			"h":await pon(a[1])
			"i":M.pide(["obj",a[1]]);await tic(2);var sg:=String(S[M.map.id][s]).replace("i:cana","i:cana_p");if not(sg.contains("i:"+a[1]+" T:") or sg.contains("i:"+a[1]+" Q:") or sg.contains("i:"+a[1]+" W:")):await pulsa(G.OBJ);await tic(10)
			"H":
				var ho:=M.yo.h in["nacho","joaquin"];while M.yo.nv<2.:await tic(20)
				for w_ in 60:
					if M.yo.est==Heroe.LIB and M.yo.k>2:break
					await tic()
				bo.b=G.DON;await tic(26 if ho else 3);bo.b=0;await tic(34);await espera()
			"Q","T","W":
				var q:=abs_(s,a[1]);var o=M.map.oc.get(q)
				for i in 5:
					if o==null or o.s!=0:break
					var w:=junto_a(q,1,1 if K!="W" else 4);if w.is_empty():falla("sin sitio para "+it);break
					await ve(w[0]);await mira(w[1]);while M.yo.nv<1.:await tic(20)
					await usa("farol" if K!="W" else "levante");await tic(40)
				if o!=null and o.s==0 and not par_:falla("no funciona "+it+" en "+s)
			"p":
				var q:=abs_(s,a[1]);var d:=Vector2i(DD[a[2]]);var n:=int(a[3]);var c:Cosa=null
				for x in M.C:if x.t in["bloque","bloqueg"] and q in x.casillas():c=x
				if c==null:falla("no hay bloque en "+it+" "+s);continue
				var fin:Vector2i=c.c+d*n;var tr:=0
				while c.c!=fin and tr<n*4 and not par_:
					tr+=1;var w:Vector2i=(q-d) if c.t=="bloque" else c.c+(Vector2i(0 if d.x>0 else 0,0) if false else Vector2i(-1 if d.x>0 else(2 if d.x<0 else 0),-1 if d.y>0 else(2 if d.y<0 else 0)))
					if c.t=="bloque":w=c.c-d
					if not await ve(w,{r=24.,fino=1}):
						if not par_:falla("no puede empujar "+it+" en "+s)
						break
					var c0:=c.c;bo.eje=Vector2(d);var k:=0
					while c.c==c0 and k<120:k+=1;await tic();if not libre():await espera();bo.eje=Vector2(d)
					apaga();await tic(16)
				if c.c!=fin and not par_:falla("bloque a medias "+it+" en "+s+" bloque %s fin %s oc %s"%[c.c,fin,M.map.oc.get(c.c+d*2)])
			"N":
				var q:=abs_(s,a[1]);await ve(q,{don=G.DON,nolucha=1})
			"X":
				var q:=abs_(s,a[1]);var o=M.map.oc.get(q);var t0:=tk
				while o!=null and o.s==0 and tk-t0<60*70 and not par_:
					var w:=junto_a(q,2,5);if w.is_empty():w=junto_a(q,1,2)
					if w.is_empty():falla("sin sitio para "+it);break
					await ve(w[0],{r=26.});await mira(w[1]);while M.yo.nv<3.:await tic(30)
					var k:=0
					while k<260 and o.s==0 and M.yo.nv>.4 and libre():
						k+=1;bo.b=G.DON if amenaza().length()>0. or M.P.any(func(x):return x.de==0 and x.p.distance_to(M.yo.p)<44.) else 0;await tic()
					apaga();await tic(20)
				if o!=null and o.s==0 and not par_:falla("cristal sin encender "+it+" en "+s)
			"I":
				await ve(abs_(s,a[1]));await hiela(DD[a[2]],abs_(s,a[1]),int(a[3]));continue
				var d:Vector2=DD[a[2]];var fin:=abs_(s,a[1])+Vector2i(d)*int(a[3]);var t0:=tk
				while celda()!=fin and tk-t0<60*40 and not par_:
					if not libre():await espera()
					if M.yo.p.distance_to(Mapa.px(abs_(s,a[1])))>16*int(a[3])+30 or ang(d,Mapa.px(fin)-M.yo.p)>1. and celda()!=fin:await ve(abs_(s,a[1]))
					var w:=celda()+Vector2i(d);var q:=M.map.c(w.x,w.y)
					if q in[2,3,5] and(not M.hielo.has(w) or M.hielo[w]-M.n<70):
						apaga();await mira(d);while M.yo.nv<1.:await tic(10)
						await usa("poniente");await tic(8)
					var lat:=Mapa.px(celda())-M.yo.p;bo.eje=(d*1.+(Vector2(0,lat.y*.1) if d.x!=0 else Vector2(lat.x*.1,0))).normalized();await tic()
				apaga()
				if celda()!=fin and not par_:falla("hielo "+it+" en "+s)
			"J":
				var q:=abs_(s,a[1]);var o=M.map.oc.get(q);if o!=null and o.s==1:continue
				if M.prisa_t<=0:while M.yo.nv<M.yo.nmax()-.5:await tic(20)
				await ve(q,{don=G.DON,nolucha=1})
func cofres(s:String)->void:
	for c in M.C.duplicate():
		if c.t!="cofre" or c.sala!=s or c.s!=0 or par_:continue
		var w:=[];var b:=Vector2i(c.c.x,c.c.y+c.b)
		for q in[b,b+Vector2i(1,0) if c.a>1 else b,c.c+Vector2i(-1,0),c.c+Vector2i(c.a,0),c.c+Vector2i(0,-1)]:
			if not _solida(q.x,q.y,Vector2i(-1,-1)) and(q==celda() or ruta(celda(),q).size()>0):w=[q];break
		if w.is_empty():continue
		if not await ve(w[0]):continue
		var d:Vector2=(c.p+Vector2(0,-c.b*8)-M.yo.p+Vector2(0,4));await mira(Vector2(signf(d.x),0) if absf(d.x)>absf(d.y) else Vector2(0,signf(d.y)));await pulsa(G.ATQ);await tic(8);await espera()
		if c.s!=1:await pulsa(G.ATQ);await tic(20);await espera()
		if c.s==1:di("  cofre %s: %s"%[s,c.d.q])
func entra_sala(s:String)->Vector2i: ## casilla de la sala mas cercana a la que se llega
	var o:Dictionary=M.map.js.salas[s];var me:=Vector2i(-1,-1);var L:=99999
	if M.sala==s:return celda()
	var x0:=int(o.x)+2;var y0:=int(o.y)+2
	for q in[Vector2i(x0+7,y0+7),Vector2i(x0+8,y0),Vector2i(x0,y0+3),Vector2i(x0+15,y0+4),Vector2i(x0+15,y0+3),Vector2i(x0,y0+4),Vector2i(x0+7,y0),Vector2i(x0+8,y0+7)]:
		if _solida(q.x,q.y,Vector2i(-1,-1)):continue
		var r:=ruta(celda(),q).size();if r>0 and r<L:L=r;me=q
	return me
func pendiente(s:String)->bool:
	if String(S[M.map.id][s])!="" and not M.ab("S:%s:%s"%[M.map.id,s]) and M.map.js.salas[s].has("si"):return true
	return M.C.any(func(c):return c.t=="cofre" and c.sala==s and c.s!=1)
func cruza(met:Callable)->bool: ## camino con saltos (Joserra), hielo y poste: da el primer tramo especial
	var c0:=celda();var D:={c0:0};var P:={};var B:=[];for i in 900:B.append([])
	B[0].append(c0);var fin:=Vector2i(-1,-1);var k0:=0
	while k0<900 and fin.x<0:
		var i:=0
		while i<B[k0].size():
			var c:Vector2i=B[k0][i];i+=1
			if int(D[c])<k0:continue
			if met.call(c):fin=c;break
			for k in DD:
				var d:=Vector2i(DD[k]);var q:Vector2i=c+d
				if not _solida(q.x,q.y,Vector2i(-1,-1)):
					if int(D.get(q,99999))>k0+1 and k0+1<900:D[q]=k0+1;P[q]=[c,k,"",1];B[k0+1].append(q)
					continue
				var h:=M.map.c(q.x,q.y);if not h in[4,5]:continue
				var n:=1;while n<16 and M.map.c(c.x+d.x*n,c.y+d.y*n)==h and M.map.oc.get(c+d*n)==null:n+=1
				var f:Vector2i=c+d*n;var como:="";var co:=0
				if _solida(f.x,f.y,Vector2i(-1,-1)):
					var po=M.map.oc.get(f)
					if po!=null and po.t=="poste" and n<11 and n>2 and M.est.inv.has("cana_p") and M.map.c(f.x,f.y)==0:como="cana";co=14;f-=d;n-=1
					## se cae junto al poste, del lado que haya suelo
					if como!="":
						for e in[Vector2i(0,1),Vector2i(0,-1),d]:
							var g:Vector2i=f+d+e;if not _solida(g.x,g.y,Vector2i(-1,-1)):f=g;break
				elif n<=4:como="H";co=12
				elif h==5 and M.est.inv.has("poniente"):como="I";co=30+n
				if como=="":continue
				co+=int(vis_.get([c,k],0))*120;if k0+co<900 and int(D.get(f,99999))>k0+co:D[f]=k0+co;P[f]=[c,k,como,n];B[k0+co].append(f)
		k0+=1
	if fin.x<0:
		if G.arg.has("dbg"):di("   cruza nada: vistas %d salas %s puertas %s"%[D.size(),M.map.js.salas.keys().filter(func(s):return D.keys().any(func(c):return en_sala(c,s))),M.C.filter(func(c):return c.t=="puerta").map(func(c):return [c.c,c.d.k,c.s,_solida(c.c.x,c.c.y,Vector2i(-1,-1))])])
		return false
	var pr=null;var z:=fin
	while z!=c0:
		if P[z][2]!="":pr=P[z]
		z=P[z][0]
	if pr==null:return await ve(fin)
	var v:Vector2i=pr[0];var u:Vector2=DD[pr[1]];vis_[[v,pr[1]]]=int(vis_.get([v,pr[1]],0))+1;di("  cruza %s en %s %s con %s"%[M.sala,v,pr[1],pr[2]])
	if not await ve(v):return true
	if pr[2]=="H":await pon("joserra");await mira(u);while M.yo.nv<2.:await tic(20)
	await mira(u)
	if pr[2]=="H":await pulsa(G.DON);await tic(40);await espera()
	elif pr[2]=="cana":await usa("cana_p");await tic(70);await espera()
	else:await hiela(u,v,int(pr[3]))
	return true
func en_sala(c:Vector2i,s:String)->bool:var o:Dictionary=M.map.js.salas[s];return c.x>=int(o.x)+2 and c.x<int(o.x)+18 and c.y>=int(o.y)+2 and c.y<int(o.y)+10
func puede(s:String)->bool: ## tenemos lo que pide la solucion?
	for it in String(S[M.map.id][s]).split(" ",false):
		if it.begins_with("i:"):
			var o:String=it.substr(2);if o=="cana":o="cana_p"
			if not M.est.inv.has(o) and not M.C.any(func(c):return c.t=="cofre" and c.sala==s and String(c.d.q)==it.substr(2)):return false
		if it.begins_with("I:") and not M.est.inv.has("poniente"):return false
		if it.begins_with("W:") and not M.est.inv.has("levante"):return false
	return true
func hiela(d:Vector2,ini:Vector2i,n:int)->void:
	var fin:=ini+Vector2i(d)*n;var t0:=tk
	while celda()!=fin and tk-t0<60*40 and not par_:
		if not libre():await espera()
		if M.yo.p.distance_to(Mapa.px(ini))>16*n+30 or ang(d,Mapa.px(fin)-M.yo.p)>1. and celda()!=fin:await ve(ini)
		var w:=celda()+Vector2i(d);var q:=M.map.c(w.x,w.y)
		if q in[2,3,5] and(not M.hielo.has(w) or M.hielo[w]-M.n<70):
			apaga();await mira(d);while M.yo.nv<1.:await tic(10)
			await usa("poniente");await tic(8)
		if Vector2(celda()-fin).dot(d)>=0. and M.map.c(celda().x,celda().y)==0:
			await ve(fin);break
		var lat:=Mapa.px(ini)-M.yo.p;bo.eje=(d*1.+(Vector2(0,lat.y*.1) if d.x!=0 else Vector2(lat.x*.1,0))).normalized();await tic()
	apaga()
	if Vector2(celda()-fin).dot(d)<0. and not par_:falla("hielo desde %s"%ini)
var vis_:={}
func mazmorra(id:String)->void:
	vis_={}
	var hec:={};var v:=0;var fin:=func()->bool:return M.map.id!=id
	while not fin.call() and v<70 and not acaba:
		v+=1;par_=false;await espera()
		if M.jefe:await jefe();continue
		## sala pendiente mas cercana
		var me:="";var L:=99999;var q0:=Vector2i.ZERO;var bs:=""
		for e in M.map.js.ent:if e.t=="jefe" and not M.ab("J:%s:%s"%[id,e.k]):bs=e.s if bs=="" else bs
		if bs=="" and id=="d8" and Guion.paso()[5]=="umbral":bs="H"
		for s in M.map.js.salas:
			if not pendiente(s) or int(hec.get(s,0))>=4 or s==bs or not puede(s):continue
			var q:=entra_sala(s);if q.x<0:continue
			var r:=ruta(celda(),q).size()+int(hec.get(s,0))*200;if r<L:L=r;me=s;q0=q
		if me!="":
			hec[me]=int(hec.get(me,0))+1
			if M.sala!=me:
				if not await ve(q0):continue
			await tic(20);await espera()
			if M.sala!=me:continue
			var ya:=M.ab("S:%s:%s"%[id,me]);var cl:=M.C.any(func(c):return c.t=="cofre" and c.sala==me and c.s==0)
			await cofres(me)
			if not pendiente(me):continue
			if String(S[id][me])!="" and not ya:await resuelve(me)
			await tic(60);await espera();await cofres(me)
			if pendiente(me):di("  sala %s sin acabar (intento %d)"%[me,hec[me]])
			else:di("  sala %s resuelta"%me)
			continue
		if bs!="":
			var o:Dictionary=M.map.js.salas[bs];var q:=Vector2i(int(o.x)+9,int(o.y)+6)
			if not await ve(q):
				if M.map.id!=id or M.jefe or par_:continue
				var pe:Array=M.map.js.salas.keys().filter(func(s):return pendiente(s) and int(hec.get(s,0))<4 and s!=bs and puede(s))
				if await cruza(func(c:Vector2i)->bool:return en_sala(c,bs) or pe.any(func(s):return en_sala(c,s) and M.sala!=s)):continue
				if int(hec.get("JJ",0))>2:
					falla("no llega al jefe de "+id);print("   llaves ",M.est.llaves," llavon ",M.est.llavon," puertas cerradas ",M.C.filter(func(c):return c.t=="puerta" and c.s==0).map(func(c):return "%s%s%s"%[c.sala,c.d.l,c.d.k])," pendientes ",M.map.js.salas.keys().filter(pendiente)," alcanza ",M.map.js.salas.keys().filter(func(s):return entra_sala(s).x>=0)," cofres ",M.C.filter(func(c):return c.t=="cofre" and c.s!=1).map(func(c):return "%s:%s:%d"%[c.sala,c.d.q,c.s]))
					if G.arg.has("dios"):get_tree().quit()
					return
				hec.JJ=int(hec.get("JJ",0))+1
			await tic(30);continue
		await tic(60)
		if v>60 or M.jefe==null and bs=="":return
	if v>=70:falla("mazmorra sin acabar "+id)
## ------------------------------------------------------------------ ciudad
func dim(d:String)->bool: ## cambia de dimension
	if M.map.id==d:return true
	for i in 8:
		await espera();M.pide(["obj","torcida"]);await tic(2);await pulsa(G.OBJ);await tic(20);await espera()
		if M.map.id==d:return true
		var c:=celda();for q in 30:
			var w:=c+Vector2i(randi()%17-8,randi()%17-8);if not _solida(w.x,w.y,Vector2i(-1,-1)) and ruta(c,w).size()>0:await ve(w);break
	return false
func _firme(x:int,y:int)->bool: ## tierra con sitio alrededor, no un rincon entre el agua y una valla
	if M.map.c(x,y)!=0:return false
	var k:=0
	for b in range(-2,3):for a in range(-2,3):if M.map.c(x+a,y+b)==0:k+=1
	return k>=13
func _junto_agua(c:Vector2i)->bool: ## metido en un rincon de una o dos casillas pegado al agua
	var k:=0
	for d in [Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:if M.map.c(c.x+d.x,c.y+d.y)==0:k+=1
	return k<=1 and not _firme(c.x,c.y)
func orilla()->void: ## con el flotador se puede acabar en el agua: volver a tierra
	var n:=0
	while M.map.ciudad and (M.map.c(celda().x,celda().y)!=0 or n>0 and not _firme(celda().x,celda().y) or n==0 and _junto_agua(celda())) and n<300:
		n+=1;var c:=celda();var A:={c:c};var Q:=[c];var k:=0;var fin:=c
		while k<Q.size(): ## por tierra o nadando, pero rodeando vallas
			var u:Vector2i=Q[k];k+=1
			if u!=c and _firme(u.x,u.y):fin=u;break
			for d in [Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
				var w:Vector2i=u+d;if not A.has(w) and maxi(absi(w.x-c.x),absi(w.y-c.y))<15 and M.pasa(w.x,w.y,M.yo.modo(),M.yo):A[w]=u;Q.append(w)
		while A[fin]!=c and fin!=c:fin=A[fin]
		bo.eje=(Vector2(fin*16)+Vector2(8,8)-M.yo.p).normalized() if fin!=c else Vector2.ZERO;await tic()
	apaga()
func ve2(d:String,b:Vector2i)->bool: ## a un punto de una de las dos ciudades, cruzando si hace falta
	await espera();if M.yo.tej>0.:di("  baja del tejado %s"%celda());M.yo.p=M.azo.a_la_calle(M.yo);M.yo.tej=0.;await tic(3)
	if M.map.id=="casas" or not M.map.ciudad:await sal()
	for i in 14:
		await espera();await orilla()
		if not M.map.ciudad:await sal()
		if M.map.id==d:
			if ruta(celda(),b).size()>0 or celda()==b:
				if await ve(b,{corre=1}):return true
				if M.map.id!=d and not M.map.ciudad:return true
				continue
		## busca a pie el punto de cruce que deja mas cerca
		if not M.est.inv.has("torcida"):falla("sin camino a %s"%b);return false
		var ot:String="a" if M.map.id=="r" else "r";var O:Mapa=Mapa.cache.get(ot,null);if O==null:O=Mapa.de(ot)
		var r:=_cruce(d,b);if r.is_empty():falla("sin cruce hacia %s %s · col %d tej %.0f est %d z %.0f"%[d,b,M.map.c(celda().x,celda().y),M.yo.tej,M.yo.est,M.yo.z]);return false
		if not await ve(r[0],{corre=1}):continue
		if not await dim(ot):falla("no cambia de dimension");return false
	return false
func _cruce(d:String,b:Vector2i)->Array: ## busqueda conjunta en las dos ciudades desde el destino
	var A:=[Mapa.de("r") if M.map.id!="r" else M.map,Mapa.de("a") if M.map.id!="a" else M.map];var w:int=A[0].w;var h:int=A[0].h;var N:=w*h;var V:=PackedByteArray();V.resize(N*2);var me:=0 if M.map.id=="r" else 1;var g0:=ruta(celda(),celda());var Q:=PackedInt32Array();var s:=(0 if d=="r" else N)+b.y*w+b.x;Q.append(s);V[s]=1;var i:=0;var yo_:=me*N+celda().y*w+celda().x;var PR:=PackedInt32Array();PR.resize(N*2)
	var LB:=[];for k in 2:
		var B:=PackedByteArray(A[k].col);LB.append(B)
	while i<Q.size():
		var c:=Q[i];i+=1
		if c==yo_:
			while true:
				var n:=PR[c];if (n>=N)!=(c>=N):var z:=c%N;return [Vector2i(z%w,z/w)]
				c=n;if c==s:return []
		var k:=0 if c<N else 1;var z:=c%N
		for o in[1,-1,w,-w]:
			var y:int=z+o;if y<0 or y>=N or LB[k][y]!=0 or V[k*N+y]:continue
			if A[k].mata_(y%w,y/w) if false else M.map!=null and k==me and M.mata_en(y%w,y/w):continue
			V[k*N+y]=1;PR[k*N+y]=c;Q.append(k*N+y)
		var u:=(1-k)*N+z;if LB[1-k][z]==0 and not V[u]:V[u]=1;PR[u]=c;Q.append(u)
	return []
func sal()->void: ## salir de una casa o mazmorra andando
	for i in 4:
		await espera();if M.map.ciudad:return
		var o=null;for c in M.C:if c.t=="salida" and(M.map.id!="casas" or c.sala==M.sala):o=c
		if o==null:falla("sin salida");return
		await ve(Vector2i(o.c.x,o.c.y));if M.map.ciudad:return
		bo.eje=Vector2(0,1);var k:=0
		while not M.trans and k<90:k+=1;await tic()
		apaga();await tic(10);await espera()
		if not M.map.ciudad:di("no sale de %s: %s est %d entr %s"%[M.map.id,M.yo.p,M.yo.est,M.est.entr])
func puerta(d:String,to:String)->bool: ## entra por una puerta de la calle
	for i in 5:
		await espera();if M.map.id==to or to in Guion.LU.casas and M.map.id=="casas":return true
		var a:Vector2=Guion.cel(d,to if not to in["s3","s4"] else {s3="toros",s4="faro"}[to]);if not await ve2(d,Mapa.ce(a)):if not par_:return false
		var c=null;for x in M.C:if x.t in["entrada","casa"] and x.d.to==to:c=x
		if c==null:di("  sin puerta "+to);continue
		if G.arg.has("dbg"):di("  puerta %s en %s s %d yo %s"%[to,c.c,c.s,celda()])
		await ve(Vector2i(c.c.x,c.c.y+c.b));await mira(Vector2(0,-1))
		if c.s==0 and c.d.get("g","")=="y":await usa("farol");await tic(60)
		if c.s==0 and c.d.get("g","")=="g":M.pide(["obj","petardos"]);await tic(2);await ve(Vector2i(c.c.x,c.c.y+c.b+1));await mira(Vector2(0,-1));if int(M.est.pet)<=0:M.est.pet=1
		if c.s==0 and c.d.get("g","")=="g":await pulsa(G.OBJ);await tic(130)
		var vv=await ve(Vector2i(c.c.x,c.c.y+c.b));bo.eje=Vector2(0,-1);var k:=0
		while not M.trans and k<120:
			k+=1;await tic()
		apaga();await tic(6);await espera()
	return M.map.id==to or to in Guion.LU.casas and M.map.id=="casas"
func habla(quien:String)->void:
	var f0:=fallos.size()
	for i in 5:
		await espera();var g:Gente=null;for x in M.N:if x.id_==quien:g=x
		if g==null:falla("no esta "+quien);return
		var c:=Mapa.ce(g.p-Vector2(0,3));var h:=false
		for d in[Vector2i(0,1),Vector2i(1,0),Vector2i(-1,0),Vector2i(0,-1),Vector2i(0,2),Vector2i(0,3),Vector2i(1,2),Vector2i(-1,2),Vector2i(1,3),Vector2i(-1,3),Vector2i(2,1),Vector2i(-2,1),Vector2i(2,2),Vector2i(-2,2),Vector2i(0,-2),Vector2i(1,-2),Vector2i(-3,0),Vector2i(0,-3),Vector2i(3,0)]:
			var q:Vector2i=c+d;if _solida(q.x,q.y,Vector2i(-1,-1)) or ruta(celda(),q).is_empty() and celda()!=q:continue
			await ve(q);await mira((g.p-M.yo.p).normalized());await pulsa(G.ATQ);await tic(6)
			if j.dlg.act:h=true
			await espera()
			if h:fallos.resize(f0);return ## si al final hablo, los tropiezos no cuentan
	falla("no consigue hablar con "+quien)
func _go()->void:
	await tic(20);var he:String=G.arg.get("heroe","fran")
	if G.arg.get("robot","")=="des":await _des();return
	if G.arg.get("robot","")=="jefes":await _jefes();return
	if G.arg.has("red"):await _red();return
	if G.arg.has("cargar"):j.lee_ranuras();j.continua(1)
	else:j.nueva(he,1)
	await tic(70);M=j.m
	if G.arg.has("vuel"):M.est.vuel=int(G.arg.vuel) ## segunda vuelta
	if G.arg.has("desde"):
		j.dlg.salta();await tic(4);get_parent()._pas(int(G.arg.desde));var e:Dictionary=M.est;e.duros=300
		for q in {7:["farol"],11:["farol","chancla"],15:["farol","chancla","petardos"],18:["farol","chancla","petardos","cana_p"],22:["farol","chancla","petardos","cana_p","tirachinas"],25:["farol","chancla","petardos","cana_p","tirachinas","poniente"],26:["farol","chancla","petardos","cana_p","tirachinas","poniente","levante"]}.keys():if int(G.arg.desde)>=q:for x in {7:["farol"],11:["chancla"],15:["petardos"],18:["cana_p"],22:["tirachinas"],25:["poniente"],26:["levante"]}[q]:e.inv[x]=1
		if e.inv.has("petardos"):e.pet=10
		if int(G.arg.desde)>26:for g in Guion.GU:e.fl["g_"+g]=1
		if int(G.arg.desde)>17:e.inv.guantes=1;e.inv.anillo1=1;e.eq.anillo=1;e.inv.ropa1=1;e.eq.ropa=1;e.inv.bocata=2
		e.vmax=6+2*int(e.cap)+int(e.cap)/2;e.nmax=8+int(e.cap)/2;M.yo.hp=e.vmax;M.va("r",Guion.cel("r","fuente_")+Vector2(0,30));await tic(80)
	await historia(int(G.arg.get("hasta","99")))
	if G.arg.get("todo","")=="1":await extras()
	if G.arg.has("sal"):
		for x in str(G.arg.sal).split(","):
			if not await puerta("a" if x in["d3","d4","d6","d7","d8"] else "r",x):falla("no entra en "+x);continue
			await sal();if M.map.ciudad:di("%s: entra y sale bien"%x)
			else:falla("no sale de "+x)
	if G.arg.has("rec"):await termina_recados(str(G.arg.rec).split(","))
	if G.arg.has("sec"):await secretos(str(G.arg.sec).split(","))
	di("FIN pas=%d cap=%d muertes=%d fallos=%d tiempo=%s vmax=%d nmax=%d duros=%d inv=%s"%[M.est.pas,M.est.cap,muertes,fallos.size(),j.reloj(M.est.t),M.est.vmax,M.est.nmax,M.est.duros,M.est.inv.keys()]);for f in fallos:print("  - ",f)
	get_tree().quit()
func avanzada(e:Dictionary,n:int)->void: ## partida de alguien que ya va por el paso n
	get_parent()._pas(n,e);e.duros=300
	for q in[[8,"farol"],[11,"chancla"],[15,"petardos"],[18,"cana_p"],[22,"tirachinas"],[25,"poniente"],[26,"levante"]]:if n>=q[0]:e.inv[q[1]]=1
	if e.inv.has("petardos"):e.pet=10
	e.vmax=6+2*int(e.cap);e.nmax=8+int(e.cap)/2;e.fl.c0=1;var p:Vector2=Guion.cel("r","fuente_")+Vector2(0,30);e.mapa="r";e.x=p.x;e.y=p.y
func foto_est()->String:
	var e:Dictionary=M.est;return "pas %d cap %d duros %d inv %d obj %s mapa %s abiertos %d llaves %s | yo %s %s hp %.1f | otro %s | bichos %d jefe %s ping %d perd %s"%[e.pas,e.cap,e.duros,e.inv.size(),e.obj,M.map.id if M.map else "-",e.ab.size(),e.llaves,M.yo.h,M.yo.p.round(),M.yo.hp," ; ".join(M.ots.map(func(o):return "%s %s hp %.1f est %d%s"%[o.h,o.p.round(),o.hp,o.est," FUERA" if o.lejos else ""])) if M.ots.size()>0 else "nadie",M.E.size(),("%s %d"%[M.jefe.t,int(M.jefe.hp)]) if M.jefe else "-",Net.ping(),Net.stat]
func _informa()->void:
	while true:
		await tic(int(G.arg.get("cada","300")))
		if M and M.map and Net.playing:di("RED "+foto_est())
func _red()->void:
	var h:String=G.arg.get("heroe","fran");Engine.max_fps=60;Net.aviso.connect(func(a):di("aviso %s"%[a]));Net.closed.connect(func(w):di("cerrado: "+w))
	if G.arg.red=="host":
		var t:String=G.arg.get("tipo","nueva")
		if G.arg.has("desde"):t="sigue";j.par=Guion.nueva(h);avanzada(j.par,int(G.arg.desde))
		Net.host(h,{t=t,cap=1})
	else:Net.join(G.arg.code,h)
	_informa();var n:=0
	while not Net.playing and n<60*40:
		n+=1;await tic()
		if n%60==30 and Net.P.size()==int(G.arg.get("sois","2")) and not Net.P[Net.soy()].ok:di("sala: %s"%[Net.P.map(func(p):return p.name+" "+p.h)]);Net.di(["ok",true])
	if not Net.playing:di("SIN PAREJA "+Net.status);get_tree().quit();return
	await tic(80);M=j.m;di("jugando con "+Net.otros());_corte();_cae()
	if G.arg.has("voz"):
		var o:=load("res://audio/v/"+DirAccess.get_files_at("res://audio/v")[40 if G.arg.red=="host" else 400].get_basename().trim_suffix(".ogg")+".ogg") as AudioStreamOggVorbis;o.loop=true;Voz.fake=o;await Voz.turn_on();_oye()
	if G.arg.has("viste"): ## el invitado se cambia de ropa y de moto: lo tienen que ver los dos
		await tic(90)
		if G.arg.red!="host":M.pide(["rop","jose",2]);M.pide(["mot",3])
		await tic(120);di("VISTE %s %s"%[M.ropa("jose"),M.vespino()])
	if G.arg.has("gem"):await _gem2();return
	if G.arg.has("jue"):await _juegos2();return
	if G.arg.has("jefe"):await _jefe2();return
	if G.arg.has("tipo") and G.arg.tipo=="des":await _des2()
	elif G.arg.red=="host":await historia(int(G.arg.get("hasta","99")))
	else:await acompana()
	di("FIN RED "+foto_est()+" fallos %s"%[fallos]);await tic(120);if Net.role=="host":j.al_titulo();await tic(60)
	get_tree().quit()
func _jefe2()->void: ## --jefe=d1,d2 : quien manda entra en la sala del jefe y lo vencen entre todos
	apaga();await tic(60)
	for q in String(G.arg.jefe).split(","):
		if G.arg.red=="host":
			await espera()
			if q=="farazo":M.va("r",Coloso.CEN+Vector2(0,150));await tic(150);await espera();Coloso.empieza(M)
			else:var S:Dictionary=Mapa.de(q).js.salas.H;M.va(q,Vector2(int(S.x)*16+160,int(S.y)*16+96))
			await tic(150);await espera()
			if M.jefe==null:falla("no sale el jefe de "+q);continue
			var n_:=0
			while M.jefe and n_<60*75:n_+=1;await jefe()
			if M.jefe:falla("no cae el jefe de "+q)
			await tic(300)
		else:
			var n_:=0
			while M.jefe==null and n_<900:n_+=1;await tic()
			if M.jefe==null:falla("no llega el jefe de "+q);continue
			acaba=false;n_=0
			while M.jefe and n_<60*80:n_+=1;await _acompana1()
			di("JEFE "+q+(" vencido" if M.jefe==null else " sigue"));apaga();await tic(120)
	di("FIN RED jefes fallos=%d"%fallos.size());await tic(200);get_tree().quit()
func _juegos2()->void: ## --jue=moto:1,fut:0,esc:0 : cada movil juega solo a cada juego y al final cuentan lo mismo
	apaga();var host:bool=G.arg.red=="host";var n_:=0
	while M.map.id!="r" and n_<1200:n_+=1;await tic()
	await tic(120)
	for x in String(G.arg.jue).split(","):
		var k:=x.get_slice(":",0);var i:=int(x.get_slice(":",1));var w:=0
		if host:M.pide(["juego",k,i])
		while M.jue.on=="" and w<900:w+=1;await tic()
		if M.jue.on=="":falla("no empieza "+x);continue
		j.robot.auto=true;if k=="fut":M.jue.t=5400
		w=0;var dist:=0.;var p0:=M.yo.p
		while M.jue.on!="" and M.jue.fin_==0 and w<8400:w+=1;dist+=minf(20.,M.yo.p.distance_to(p0));p0=M.yo.p;await tic()
		await tic(20);di("JUEGO %s acaba=%s tic=%d ando=%d gol=%s %s %s"%[x,M.jue.fin_>0,w,int(dist),M.jue.go,M.jue.ti,M.jue.res])
		if w>=8400:falla("no acaba "+x)
		j.robot.auto=false;apaga();w=0
		while M.jue.on!="" and w<900:w+=1;await tic()
		await tic(240)
	di("FIN RED juegos fallos=%d"%fallos.size());await tic(60);get_tree().quit()
func _corte()->void: ## --corte=segundo,duracion : se va la cobertura
	if not G.arg.has("corte"):return
	var a:PackedStringArray=String(G.arg.corte).split(",");await tic(int(a[0])*60);di("--- SE VA LA COBERTURA");Net.loss=1.;await tic(int(a[1])*60);Net.loss=0.;di("--- VUELVE")
func _cae()->void: ## --cae=segundo : cae y espera a que lo levanten
	if not G.arg.has("cae"):return
	await tic(int(G.arg.cae)*60);M.yo.inv=0;M.yo.hp=1.;M.yo.v=Vector2.ZERO;var n:=0
	while not M.yo.caido() and n<600:n+=1;M.yo.inv=0;M.yo.dano(30.,M.yo.p+Vector2(8,0));await tic(5)
	var t0:=tk;di("--- CAIDO %s"%M.yo.est)
	while M.yo.caido() and tk-t0<60*30:await tic()
	di("--- LEVANTADO a los %.1f s con vida %.1f"%[(tk-t0)/60.,M.yo.hp])
func acompana()->void: ## el segundo jugador: sigue al otro, pelea, levanta
	var n:=0
	while Net.playing and not acaba and not(int(M.est.pas)>=int(G.arg.get("hasta","99")) and n>200):
		n+=1;await _acompana1()
	apaga()
func _acompana1()->void:
	var gu:=M.de_pid(int(Net.P[0].pid)) if Net.P.size()>0 else null
	if not libre() or gu==null:apaga();await tic();return
	var ca:Heroe=null;for o in M.ots:if o.caido() and o.k>20 and(ca==null or o.p.distance_to(M.yo.p)<ca.p.distance_to(M.yo.p)):ca=o
	if ca!=null:
		if M.ctx!="LEVANTAR" and M.yo.p.distance_to(ca.p)>14.:bo.eje=(ca.p-M.yo.p).normalized();bo.b=0
		else:bo.eje=Vector2.ZERO;bo.b=G.ATQ
		await tic();return
	if M.jefe and not M.yo.caido() and M.jefe.co!="":
		if await _repar(M.jefe):return
	var b:=M.cerca(M.yo.p,60.)
	if b and not b.intocable() and not M.yo.caido():
		if b.jefe:
			if b is Jefe and b.co!="" and b.co!="cebo":
				if await _repar(b):return
			if b is Jefe and b.co=="cebo" and b.ceb==M.yo.h:var v_:=(M.yo.p-b.p);bo.b=0;bo.eje=(v_.orthogonal().normalized()+(v_.normalized()*(1. if v_.length()<90. else -.6))).normalized();await tic();return
			await _golpe_jefe(b);return
		await golpea(b);return
	if M.yo.p.distance_to(gu.p)>40.:
		var r:=ruta(celda(),Mapa.ce(gu.p-Vector2(0,3)))
		if r.size()>1:
			for i in range(1,mini(r.size()-1,6)):
				var q:=Mapa.px(r[i]);var k:=0
				while M.yo.p.distance_to(q)>3. and k<40 and libre():k+=1;bo.eje=(q-M.yo.p).normalized();bo.b=0;await tic()
		else:bo.eje=(gu.p-M.yo.p).normalized();await tic()
	else:apaga();await tic()
func _golpe_jefe(b:Bicho)->void:
	var u:=(b.p-M.yo.p);var am:=amenaza();bo.eje=(-u.normalized()+am).normalized() if b.st in[Bicho.AVISO,Bicho.ACTUA] and u.length()<74. else(u.normalized()+am*.8).normalized();bo.b=0
	if u.length()<M.yo.alcance()+14. and not b.st in[Bicho.AVISO,Bicho.ACTUA]:bo.eje=u.normalized();bo.b=G.ATQ if tk%5<2 else 0
	await tic()
func _des2()->void:
	var t0:=tk
	while j.menu.pag!="findes" and tk-t0<60*int(G.arg.get("seg","60")) and Net.playing:
		if G.arg.has("quieto"):apaga();await tic(10);continue ## dejarse ganar, para ver como acaba
		if G.arg.red!="host":await acompana2();continue
		if M.jefe:await jefe()
		elif M.E.size()>0:await limpia("",300)
		else:await tic(10)
	di("DESAFIO oleada %d menu %s marcas %s"%[j.des.get("ola",0),j.menu.pag,G.best])
func acompana2()->void:
	if not libre():apaga();await tic();return
	var b:=M.cerca(M.yo.p,300.)
	if b==null or b.intocable():apaga();await tic();return
	if b.jefe:await _golpe_jefe(b)
	else:await golpea(b)
func historia(ha:int)->void:
	var ant:=-1;var rep:=0
	while int(M.est.pas)<mini(ha,Guion.H.size()-1) and not acaba:
		await espera();par_=false;var i:=int(M.est.pas);var p:=Guion.paso()
		if i!=ant:di("PASO %d cap %d: %s  (vida %d, muertes %d)"%[i,M.est.cap,p[1],M.est.vmax,muertes]);ant=i;rep=0
		else:
			rep+=1;if rep>9:falla("paso %d no avanza"%i);return
		match p[4]:
			"intro":await tic(30)
			"calle":await sal();await tic(30)
			"zona":await ve2(p[2],Mapa.ce(Guion.cel(p[2],p[3])+Vector2(0,16)));await tic(40)
			"lucha":await limpia("");await tic(30)
			"habla":
				if Guion.LU.casas.has(p[3]):
					if await puerta("r",p[3]):await habla(p[5])
				else:
					var c:=Mapa.ce(Guion.cel("r",p[3]));for d in[Vector2i(0,1),Vector2i(1,1),Vector2i(-1,1),Vector2i(1,0),Vector2i(-1,0)]:if M.map.c(c.x+d.x,c.y+d.y)==0:c+=d;break
					await ve2("r",c);await habla(p[5])
			"maz":await puerta(p[2],p[5]);await tic(30)
			"dim":
				if M.map.id=="casas":await sal()
				await dim("a")
			"jefe":
				if M.map.id!=p[2]:
					var de:="r" if p[2] in["d1","d2","d3","d5"] else "a";await puerta(de,p[2])
				await mazmorra(p[2]);await tic(30)
			"guard":
				var L:=[];for g in Guion.GU:if not M.est.fl.has("g_"+g):L.append(g)
				if M.jefe:await jefe()
				elif L.size()>0:
					var a:Array=Guion.LU.are[L[0]];await ve2("r",Vector2i(int(a[0]),int(a[1])));await tic(30);await espera();await jefe()
				await tic(30)
			_:await tic(30)
	if acaba:di("CRÉDITOS a los %s de juego"%j.reloj(M.est.t))
func extras()->void:
	if j.menu.pag=="creditos":await tic(100);j.menu.cierra();await tic(200)
	acaba=false;await espera();await tic(200);await espera()
	for i in["abdel","taxista","raquel","samuel","chavala","chaval","enfermera","vijay","senor","abuela","yamina"]:
		await espera();di("recado "+i);if Guion.LU.npc.has(i):await ve2("r",_cerca(Mapa.ce(Guion.cel("r","n:"+i))))
		elif i=="abuela":await puerta("r","casa_abuela")
		await habla(i);await tic(10);await espera()
	for i in["pescador","legion"]:await ve2("r",_cerca(Mapa.ce(Guion.cel("r","n:"+i))));await habla(i)
	di("mis "+str(M.est.mis))
func _salta(d:String,c:Vector2i)->void: ## en las pruebas de recados, de un barrio a otro sin andar
	await espera();M.va(d,Mapa.px(_cerca(c)));await tic(90);await espera()
const DON_:={abuela="casa_abuela",paco="cafe",encarni="churros",mimuna="ultra",hamed="teteria",pepe="barbero",toni="discos",marga="libros",salomon="telas",pura="portal",nora="portal_real",piston="motos",loli="chiringo",dani="libros",yas="teteria",ruben="churros"}
func _a_ver(i:String)->void: ## llega hasta alguien, este en la calle o dentro de algun sitio
	if DON_.has(i):
		var a:Array=Guion.LU.casas[DON_[i]];await _salta("r",Vector2i(a[0]+1,a[1]+2));await puerta("r",DON_[i])
	else:await _salta("r",Mapa.ce(Guion.cel("r","n:"+i)))
func acepta(i:String)->void:
	for v in 3: ## la primera vez puede saltar una escena de paso en vez de la charla
		await _a_ver(i);await habla(i);await tic(20);await espera()
		if M.est.mis.has(i):break
	if M.map.id=="casas":await sal()
	if not M.est.mis.has(i):falla("no acepta "+i)
func termina_recados(L:PackedStringArray)->void:
	await espera()
	for i in L:
		if i=="olvidados":
			for k in Guion.LU.npa:var a:Array=Guion.LU.npa[k];await _salta("a",Vector2i(a[0],a[1]));await habla(k);await espera()
		elif i in["senor","pepe"]:await acepta(i);await tic(60);await espera()
		else:
			await acepta(i);var d:Array=Guion.MIS[i]
			match d[1]:
				"mata":
					var n:=0
					while int(M.est.mis[i].n)<int(d[3]) and n<40:
						n+=1;await espera();var b:=M.cria(d[2],M.yo.p+Vector2(26,0));var t:=0
						while M.E.has(b.id) and t<20:
							t+=1;await espera()
							if b.p.distance_to(M.yo.p)<110.:await golpea(b)
							else:await tic(10)
						if M.E.has(b.id):b.hp=.1
				"lleva":
					for k in d[2]:
						await _a_ver(k);await habla(k);await tic(20);await espera()
						if M.map.id=="casas":await sal()
				"moto":for k in 30:Guion.rueda(100.)
				"pan":for k in["legion","pescador"]:await _salta("r",Mapa.ce(Guion.cel("r","n:"+k)));await habla(k);await espera()
				"gato":await _salta("r",Mapa.ce(Guion.cel("r","kiosco")+Vector2(-70,70)));await habla("gato");await espera()
				"par":for k in Mapa.de("r").js.sitios:if k.begins_with("coa") and M.est.par.size()<Guion.cuanto(i):var a:Array=Mapa.de("r").js.sitios[k];await _salta("r",Vector2i(a[0],a[1]))
				"piez":for a in Guion.LU.piez:await _salta("r",Vector2i(a[0],a[1]));await ve(Vector2i(a[0],a[1]));await tic(70)
				"zon":
					for z in range(1,Dat.REG.size()):var q:=_sitio_zona(z);if q!=Vector2i.ZERO:await _salta("r",q)
					di("zonas %s"%[M.est.zon])
			await tic(70)
			await _a_ver(i);await habla(i);await tic(20);await espera()
			if M.map.id=="casas":await sal()
		await tic(30);await espera();di("%s: %s"%[i,M.est.mis.get(i)])
		if int(M.est.mis.get(i,{s=0}).s)!=2:falla("recado sin acabar "+i)
func secretos(L:PackedStringArray)->void:
	for s in L:
		if not await puerta("r",s):falla("no entra en "+s);continue
		await mazmorra(s);di("%s: cofres sin abrir %s"%[s,M.C.filter(func(c):return c.t=="cofre" and c.s!=1).map(func(c):return c.d.q)]);await sal()
func _cerca(c:Vector2i)->Vector2i:
	for d in[Vector2i(0,1),Vector2i(1,1),Vector2i(-1,1),Vector2i(1,0),Vector2i(-1,0),Vector2i(0,2)]:if M.map.c(c.x+d.x,c.y+d.y)==0 and M.map.oc.get(c+d)==null:return c+d
	return c
func _des()->void:
	if G.arg.has("dia"):await j.mas._al_reto()
	else:j.desafio(G.arg.get("heroe","fran"))
	await tic(80);M=j.m;var v:=0;var tope:=int(G.arg.get("olas","99"))
	if G.arg.has("bi"): ## los cuarenta enemigos, de tres en tres: todos tienen que poder caer
		j.des.fin=true
		for k in(Dat.B.keys() if G.arg.bi=="1" else G.arg.bi.split(",")):
			var t0:=tk;M.yo.hp=16.;M.yo.inv=99999;j.des.esp=99999
			for i in 3:M.cria(k,[Vector2(70,70),Vector2(250,70),Vector2(160,140)][i])
			await tic(5);await limpia("",3000);di("%s: %d vivos en %d s"%[k,M.E.size(),(tk-t0)/60]);for e in M.E.values():M.quita(e)
		di("FIN BICHOS fallos %s"%[fallos]);get_tree().quit();return
	while j.menu.pag!="findes" and tk<60*60*12:
		if M.jefe:await jefe()
		elif M.E.size()>0:await limpia("",1200)
		else:await tic(10)
		if int(j.des.ola)!=v:v=int(j.des.ola);di("oleada %d vida %.1f %s bichos %d %s"%[v,M.yo.hp,M.yo.h,M.E.size(),M.jefe.t if M.jefe else ""])
		if v>tope:j._fin_des()
	if G.arg.has("dia"):await tic(40);di("RETO %s %s"%[j.menu.res,Album.d])
	di("AZOTEA: oleada %d, %s, marcas %s"%[j.des.ola,j.reloj(j.des.t),G.best]);get_tree().quit()

func _oye()->void: ## que llega de la voz del otro y con que nivel
	var i:=AudioServer.get_bus_index("Charla");var c:=AudioEffectCapture.new();AudioServer.add_bus_effect(i,c)
	while true:
		var e:=0.;var n:=0;for k in 480:
			await tic()
			var b:=c.get_buffer(c.get_frames_available());for v in b:e+=v.x*v.x;n+=1
			if G.arg.voz=="2" and k==200:Voz.toggle()
		di("VOZ mic %s oigo %s nivel %.4f (mio %.4f) muestras %d"%[Voz.mic,Voz.T.keys().map(func(p):return Voz.talking(p)),sqrt(e/maxf(1,n)),Voz.nivel,n])

func _gem2()->void: ## los puzles de dos
	if G.arg.red=="host":
		await espera();M.yo.inv=99999
		for g in Guion.PAR:
			if G.arg.gem!="1" and not g in str(G.arg.gem):continue
			var a:Array=Guion.PAR[g];await _salta(a[0],Vector2i(a[1]+3,a[2]+1));var n:=0
			await ve(Vector2i(a[1],a[2]))
			while not M.est.fl.has(g) and n<60*32:
				n+=1;await tic();if n%180==0 and G.arg.has("pul"):di("gem %s · %s"%[M.gem,M.E.values().map(func(b):return [b.t,int(b.p.distance_to(Vector2(a[1]*16+64,a[2]*16+8))),int(b.tej),b.st,b.mision,M.map.c(Mapa.ce(b.p).x,Mapa.ce(b.p).y)])])
			di("%s %s: %s en %d s, gem %s duros %d vmax %d nmax %d petmax %d"%[g,a[3],M.est.fl.has(g),n/60,M.gem,M.est.duros,M.est.vmax,M.est.nmax,M.est.petmax]);await tic(60);await espera()
			if not M.est.fl.has(g):falla("gemelas "+g)
		di("FIN GEMELAS fallos %s"%[fallos]);get_tree().quit();return
	while Net.playing:
		await espera();M.yo.inv=99999;var g:="";for k in Guion.PAR:if Guion.PAR[k][0]==M.map.id and not M.est.fl.has(k) and M.yo.p.distance_to(Vector2(Guion.PAR[k][1]*16+64,Guion.PAR[k][2]*16+8))<150.:g=k
		var b:=M.cerca(M.yo.p,130.)
		if g=="":
			await tic(5)
		elif Guion.PAR[g][3]=="dos":await ve(Vector2i(Guion.PAR[g][1]+7,Guion.PAR[g][2]));await tic(30)
		elif b:await golpea(b);await tic()
		elif M.yo.p.distance_to(Vector2(Guion.PAR[g][1]*16+64,Guion.PAR[g][2]*16+8))>70.:await ve(Vector2i(Guion.PAR[g][1]+5,Guion.PAR[g][2]+1)) ## sin alejarse de la losa
		else:await tic(5)
func _sitio_zona(z:int)->Vector2i: ## un punto despejado de cada barrio
	var m:=Mapa.de("r");var L:=[]
	for y in range(20,m.h-20,9):for x in range(20,m.w-20,9):if m.re(x,y)==z and m.c(x,y)==0 and m.c(x+1,y)==0 and m.c(x,y+1)==0 and m.re(x-8,y)==z and m.re(x+8,y)==z:L.append(Vector2i(x,y))
	return L[L.size()/2] if L.size()>0 else Vector2i.ZERO
