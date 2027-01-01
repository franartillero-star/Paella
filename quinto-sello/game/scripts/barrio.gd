class_name Barrio
## Una Melilla que vive sola: el dia de cada vecino, las tiendas que abren y cierran, y como cambia cada barrio con lo que haceis
const AB:={cafe=[7.,24.],churros=[5.,13.5,17.,23.],ultra=[8.,23.],teteria=[10.,25.],barbero=[9.,14.,16.5,20.5],discos=[10.,14.,17.,21.],libros=[10.,14.,17.,20.5],telas=[9.5,14.,16.5,20.5],motos=[9.,14.,16.,20.],mercado=[8.,15.,17.,20.],chiringo=[11.,25.],archivo=[9.,21.]}
const DU:={cafe="paco",churros="encarni",ultra="mimuna",teteria="hamed",barbero="pepe",discos="toni",libros="marga",telas="salomon",motos="piston",mercado="vijay",chiringo="loli"}
const PA:={abdel="senor",yamina="yamina",taxista="taxista",raquel="raquel",samuel="samuel",chavala="chavala",chaval="chaval",enfermera="enfermera",vijay="vijay",paco="senor",encarni="taxista",mimuna="yamina",hamed="abdel",pepe="chaval",toni="chavala",marga="samuel",salomon="vijay",pura="senor",loli="raquel",piston="chaval"} ## quien va contando por ahi cada recado que habeis hecho
static func abierto(s:String,h:float)->bool:
	if not AB.has(s):return true
	var L:Array=AB[s]
	for i in range(0,L.size(),2):if h>=L[i] and h<L[i+1] or h+24.<L[i+1]:return true
	return false
static func aforo(m:Mundo)->int: ## cuanta gente hay de paso a esta hora
	var h:=float(m.est.hora);var q:=1
	if h>=6.5:q=3
	if h>=9.:q=5
	if h>=14.5:q=2 ## la siesta
	if h>=17.:q=6
	if h>=21.5:q=4
	if h>=23.5:q=2
	if Fiesta.hoy!="" and(h>18. or h<1.5):q+=1
	if m.lluv>.5:q-=2
	if int(G.cfg.cal)==0:q=mini(q,3) ## moviles justos: menos gente de paso
	var z:=animo(m,m.zona_n);return clampi(q+(1 if z>0 else -1),1,7)
static func animo(m:Mundo,z:String)->int: ## 0 a oscuras, 1 en calma, 2 en calma y con recados hechos
	if m.map==null or m.map.id!="r" or z=="" or z=="mar":return 0
	if int(m.est.cal.get(z,0))<Mundo.hacen_falta(z):return 0
	var k:=0
	for i in Guion.LU.npc:
		var a:Array=Guion.LU.npc[i]
		if m.est.mis.has(i) and int(m.est.mis[i].s)==2 and Dat.REG[m.map.re(int(a[0]),int(a[1]))]==z:k+=1
	return 2 if k>0 else 1
## ---------------------------------------------------------------- el dia de un vecino
static func plan(i:String,h:float)->String:
	h=fposmod(h-float(absi(i.hash())%50)/60.,24.);var ta:=1.5 if Fiesta.hoy in["feria","ramadan","nochevieja"] else 0.
	if h<7. and h>=ta:return "casa"
	if h<7.:return "paseo"
	if h<14.:return "puesto"
	if h<15.7:return "comer"
	if h<20.3:return "puesto"
	if h<22.8 or ta>0.:return "paseo"
	return "casa"
static func quiere(g:Gente)->String: ## si la historia o un recado le necesitan, no se recoge
	var M:Mundo=Ent.M;var p:=Guion.paso()
	if p[4]=="habla" and p[5]==g.id_:return "puesto"
	if M.est.mis.has("yamina") and int(M.est.mis.yamina.s)==1 and g.id_ in["legion","pescador"]:return "puesto"
	var q:=plan(g.id_,float(M.est.hora));return "puesto" if g.marca and q=="casa" else q
static func mapa_(g:Gente)->void: ## por donde puede andar desde su puesto, y donde quedan su casa, su banco y su paseo
	var M:Mundo=Ent.M;var o:=Mapa.ce(g.ini-Vector2(0,3));var V:={o:o};var D:={o:0};var Q:=[o];var i:=0;var H:=[];var C_:=[];var W:=[]
	while i<Q.size():
		var c:Vector2i=Q[i];i+=1;var d:int=D[c]
		if d>=7 and M.map.c(c.x,c.y-1)==1 and M.map.c(c.x,c.y-3)==1:H.append(c)
		if d>=5 and d<=13 and M.map.te(c.x,c.y)!=6:C_.append(c)
		if d>=9 and M.map.te(c.x,c.y)!=6:W.append(c)
		if d>=20:continue
		for u in[Vector2i(0,1),Vector2i(1,0),Vector2i(-1,0),Vector2i(0,-1),Vector2i(1,1),Vector2i(-1,1),Vector2i(1,-1),Vector2i(-1,-1)]:
			var n:Vector2i=c+u
			if V.has(n) or M.map.c(n.x,n.y)!=0 or M.map.oc.has(n):continue
			if u.x!=0 and u.y!=0 and(M.map.c(c.x+u.x,c.y)!=0 or M.map.c(c.x,c.y+u.y)!=0):continue
			V[n]=c;D[n]=d+1;Q.append(n)
	var k:=absi(g.id_.hash());g.via=V;g.si={puesto=o}
	g.si.casa=H[k%mini(H.size(),9)] if H.size()>0 else(Q[Q.size()-1]);g.si.comer=C_[k%C_.size()] if C_.size()>0 else o;g.si.pas=[]
	for j in 3:if W.size()>0:g.si.pas.append(W[(k/7+j*W.size()/3)%W.size()])
static func senda(g:Gente,a:Vector2i,b:Vector2i)->Array: ## de a a b sin dar mas vuelta de la cuenta
	var A_:=[a];var c:=a
	while g.via.has(c) and g.via[c]!=c:c=g.via[c];A_.append(c)
	var B_:=[b];c=b
	while g.via.has(c) and g.via[c]!=c:c=g.via[c];B_.append(c)
	var L:=[]
	for x in A_:
		L.append(x);var i:=B_.find(x)
		if i>=0:
			for j in range(i-1,-1,-1):L.append(B_[j])
			return L
	return [b]
static func meta(g:Gente)->Vector2i:
	if g.pl=="paseo":return g.si.pas[g.pi%g.si.pas.size()] if g.si.pas.size()>0 else g.si.puesto
	return g.si.get(g.pl,g.si.puesto)
static func vive(g:Gente)->bool: ## true: va andando y ya se ha movido
	var M:Mundo=Ent.M
	if M.map.id!="r" or g.habla=="" or g.sp=="gato" or not Guion.LU.npc.has(g.id_):return false
	var lej:=g.ini.distance_to(M.yo.p)>760.
	if g.n%24==1 or g.pl=="":
		var q:=quiere(g)
		if q!=g.pl:
			if g.via.is_empty():
				if lej and g.pl!="":return false
				mapa_(g)
			var de:=g.pl;g.pl=q;g.pi=0;var b:=meta(g)
			if de=="" or lej:g.p=Mapa.px(b);g.dentro=q=="casa";g.alf=0. if g.dentro else 1.;g.ca_=[]
			else:
				if g.dentro:g.p=Mapa.px(g.si.casa);g.dentro=false;if g.p.distance_to(M.yo.p)<300.:Snd.sfx("puerta",-16.)
				g.ca_=senda(g,Mapa.ce(g.p-Vector2(0,3)),b)
			if g.dentro:g.p=Vector2(-9999,-9999)
	if g.dentro:return false
	g.alf=minf(1.,g.alf+.04)
	if g.bt>0 or M.yo.p.distance_to(g.p)<24. and M.yo.mod!=1:return false ## si le hablas, se para
	if g.ca_.is_empty():
		if g.pl=="casa":
			g.alf-=.08
			if g.alf<=0.:g.dentro=true;g.alf=0.;g.p=Vector2(-9999,-9999)
			return false
		if g.pl=="paseo":
			g.es_+=1
			if g.es_>190+absi(g.id_.hash())%120:g.es_=0;g.pi+=1;g.ca_=senda(g,Mapa.ce(g.p-Vector2(0,3)),meta(g))
		return false
	var q2:=Mapa.px(g.ca_[0]);var d:=q2-g.p
	if d.length()<5.:g.ca_.pop_front();return true
	var v:=d.normalized()*(.62 if g.pl!="paseo" else .48);g.vg=g.vg.lerp(v,.12);g.p+=g.vg;g.f=g.vg;return true
static func come(g:Gente)->bool:return g.pl=="comer" and g.ca_.is_empty() and g.via.size()>0
## ---------------------------------------------------------------- saludar por lo que habeis hecho
static var cd:=400;static var ult:=""
static func tick(m:Mundo)->void:
	if cd>0:cd-=1
	if m.map.id!="r" or cd>0 or m.n%20!=0 or m.quieto() or m.yo.est!=Heroe.LIB or m.cerca(m.yo.p,170.)!=null or int(m.est.pas)<5:return
	var A_:=animo(m,m.zona_n)
	for g in m.N:
		if g.sp=="gato" or g.bt>0 or g.dentro or g.mie>0 or g.id_==ult or g.p.distance_to(m.yo.p)>54. or g.marca:continue
		var L:=debe(m,g.sp,A_);if L.is_empty():continue
		g.cha=null;g.ge_="sal";g.gk_=0;g.gn_=130;g.f=m.yo.p-g.p;g.di(L[randi()%L.size()]);ult=g.id_ if g.id_!="" else g.sp;cd=900+randi()%700
		for h in m.com:if h.mod==1 and randf()<.4:h.gesto("sal",30+randi()%20);break
		return
static func debe(m:Mundo,sp:String,A_:int)->Array: ## lo que este vecino tiene que agradeceros
	var L:=[];var V:Dictionary=Guion.TX.vec
	for i in m.est.mis:if int(m.est.mis[i].s)==2:L+=V.get(sp+"+g_"+str(i),[])
	if A_>0:L+=V.get(sp+"+calma",[])
	if m.est.fl.has("fin"):L+=V.get(sp+"+fin",[])
	return L
static func celebra(m:Mundo,z:String,q:Vector2)->void: ## el barrio vuelve a salir a la calle
	var n:=0
	for i in 40:
		if n>=6:break
		var p:=q+Vector2.from_angle(i*2.4)*randf_range(60.,150.);var c:=Mapa.ce(p)
		if m.map.c(c.x,c.y)!=0 or not m.pasa(c.x,c.y,1,m.yo):continue
		var g:=Gente.new("",["chaval","chavala","senor","enfermera","yamina","samuel"][n],Mapa.px(c),false);g.habla="x";g.ge_=["apl","sal","bai"][n%3];g.gk_=-n*14;g.gn_=360;g.f=m.yo.p-g.p;g.alf=0.;m.N.append(g);m.fx("brillo",g.p);n+=1
	m.vis.visk=Vector3i(-99,-99,0) ## que se enciendan ya las guirnaldas
## ---------------------------------------------------------------- guirnaldas entre farolas
static func cuerdas(m:Mundo,LL:Array)->Array:
	var G_:=[];var F_:=[]
	for l in LL:if l[2]==2:F_.append(Vector2(l[0],l[1]+34.))
	var ce_:Vector2=m.yo.p if m.yo else Vector2.ZERO;F_.sort_custom(func(x,y):return x.distance_squared_to(ce_)<y.distance_squared_to(ce_))
	for a in F_.size():
		var be:=-1;var bd:=190.
		for b in range(a+1,F_.size()):
			var d:float=F_[a].distance_to(F_[b]);if d<bd and d>44.:
				var ok:=true
				for t in[.2,.35,.5,.65,.8]:var c:=Mapa.ce(F_[a].lerp(F_[b],t));if m.map.c(c.x,c.y)==1 and m.map.te(c.x,c.y)==0:ok=false
				if ok:bd=d;be=b
		if be<0:continue
		var mc:=Mapa.ce(F_[a]);if animo(m,Dat.REG[m.map.re(mc.x,mc.y)])>0:G_.append([F_[a],F_[be]])
		if G_.size()>=14:break
	return G_
const CB:=[Color(1,.45,.35),Color(1,.85,.35),Color(.45,1,.6),Color(.45,.75,1),Color(1,.5,.9)]
static func pinta(e:Lapiz,G_:Array,no:float,n:int,vi:float)->void:
	for g in G_:
		var N:=8;var u:Vector2=g[0];var A_:=Lapiz.v3(u,43.)
		for i in range(1,N+1):
			var t:=float(i)/N;var q:Vector2=u.lerp(g[1],t)+Vector2(sin(n*.03+i)*1.6*vi,0);var z:=43.-9.*4.*t*(1.-t);var B_:=Lapiz.v3(q,z);e.cinta(A_,B_,.7,Color(.10,.08,.12,.85))
			var c:Color=CB[i%5]
			if i<N:
				if no>.25:e.mota(B_-Vector3(0,.10,0),5.2,c.lightened(.25),0,true);e.halo(q,z-1.5,15.,Color(c,.55*no))
				else:var w:=(B_-A_)*.42;e.tri(B_-w*.5,B_+w*.5,B_-Vector3(0,.55,0),c.darkened(.08),c.darkened(.08),c.darkened(.2))
			A_=B_
