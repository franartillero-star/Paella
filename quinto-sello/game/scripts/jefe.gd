class_name Jefe extends Bicho
## Quince jefes con fases, ataques propios y un punto debil cada uno
## mov: como se mueve; deb: golpe que lo deja vendido; bala; a1/a2/a3: ataques de cada fase
const T_:={
camarero={mov="persigue",deb="don",bala="plato",v=36,a=[["abanico","embiste"],["abanico","embiste","abanico"],["embiste","circulo","abanico"]],pista="Se tapa con la bandeja. Con un golpe corriente no se entera."},
anguila={mov="orbita",deb="fuego",bala="gota_b",v=46,a=[["abanico","embiste"],["abanico","circulo","embiste"],["espiral","embiste","circulo"]],pista="Abre la boca para rugir. Dale luz, que lleva siglos a oscuras."},
ficus={mov="fijo",deb="chancla",bala="hoja",v=0,a=[["lluvia","abanico"],["lluvia","raices","abanico"],["raices","circulo","lluvia","invoca"]],inv="hoja",pista="Con raíces no corre. Una chancla a tiempo lo deja tonto."},
canon={mov="lado",deb="bomba",bala="bala",v=52,a=[["abanico","canonazo"],["canonazo","embiste","abanico"],["canonazo","embiste","lluvia"]],pista="Traga pólvora por la boca. Dale un petardo de los tuyos."},
percebe={mov="lado",deb="cana",bala="gota_b",v=80,a=[["abanico","salta"],["salta","embiste","abanico"],["salta","circulo","embiste","invoca"]],inv="cangrejo",pista="Se agarra a todo. Tírale de la caña y verás qué descoque."},
coronel={mov="persigue",deb="piedra",bala="hueso",v=44,a=[["embiste","abanico"],["embiste","rayos","abanico"],["rayos","embiste","espiral","invoca"]],inv="soldado",pista="La cabeza la lleva en la mano. Con un tirachinas no se falla."},
marea={mov="orbita",deb="hielo",bala="gota_b",v=40,a=[["olas","circulo"],["olas","lluvia","circulo"],["olas","espiral","lluvia"]],pista="El agua no se pega. El hielo, sí."},
reflejo={mov="flota",deb="viento",bala="orbev",v=50,a=[["copias","abanico"],["copias","rayos","circulo"],["copias","espiral","rayos"]],pista="Hay tres y solo una es de verdad. Ventila un poco."},
ladron={mov="persigue",deb="fuego",bala="orbe",v=58,a=[["embiste","abanico"],["apaga","embiste","abanico"],["apaga","circulo","embiste"]],pista="Vive de la oscuridad. Enciéndele el farol en la cara."},
perro={mov="persigue",deb="empujon",bala="fuego",v=62,a=[["embiste","abanico"],["embiste","salta","abanico"],["embiste","embiste","salta","circulo"]],pista="Pesa más que José. Casi. Que lo empuje él."},
toro={mov="persigue",deb="pared",bala="piedra",v=48,a=[["embiste"],["embiste","embiste","salta"],["embiste","salta","embiste","lluvia"]],pista="Haz que se dé contra la barrera. No hace falta nada más."},
farero={mov="fijo",deb="reflejo",bala="fuego",v=0,a=[["faro","abanico"],["faro","circulo"],["faro","espiral","invoca"]],inv="farolillo",pista="Todo lo que lanza se lo puede devolver un buen escudo."},
prisa={mov="persigue",deb="esprint",bala="orbe",v=104,a=[["embiste"],["embiste","embiste","abanico"],["embiste","circulo","embiste"]],pista="Solo la alcanza quien corre más que ella."},
mohamed={mov="flota",deb="reflejo",bala="orbe",v=56,a=[["abanico","lluvia"],["olas","rayos","abanico"],["espiral","canonazo","rayos","copias"]],pista="Usa los cinco sellos. Lo que lanza vuelve si se lo devuelves."},
relojero={mov="flota",deb="espalda",bala="reloj",v=46,a=[["agujas","abanico"],["para","agujas","circulo"],["para","espiral","agujas","invoca"]],inv="reloj",pista="Siempre mira la hora. Nunca mira detrás."},
farazo={mov="persigue",deb="linterna",bala="fuego",v=22,a=[["pisa"],["pisa"],["pisa"]],pista="Dale en los pies y en el puño que deja clavado. O sube a una azotea y sáltale a la linterna."},
umbral={mov="fijo",deb="ojo",bala="orbe",v=0,a=[["abanico","lluvia"],["rayos","espiral","lluvia"],["espiral","agujas","rayos","olas","invoca"]],inv="sombra",pista="Cinco ojos. A cada uno solo le duele quien dejó de mirar."}}
## reparto: cuando le queda esa parte de la vida, se cierra y hay que abrirlo entre todos
## losas: cada uno a la de su color, todos a la vez · palancas: las dos casi a la vez · cebo: mira a uno; los demas, por detras
const RE:={anguila=[[.5,"losas"]],ficus=[[.55,"palancas"]],canon=[[.6,"palancas"]],percebe=[[.6,"cebo"]],coronel=[[.62,"cebo"],[.3,"losas"]],marea=[[.6,"losas"]],reflejo=[[.5,"palancas"]],prisa=[[.55,"losas"]],mohamed=[[.66,"losas"],[.33,"cebo"]],relojero=[[.55,"palancas"]],umbral=[[.6,"losas"],[.3,"palancas"]]}
const TXR:={losas="¡Se ha cerrado! Cada uno a la losa de su color. Todos a la vez.",palancas="¡Se ha cerrado! Dos palancas: hay que darles casi a la vez.",cebo="Por delante no le entra nada. Uno lo entretiene y los demás, por la espalda."}
var co:="";var cok:=0;var los:=[];var ceb:="";var rei:=0;var hp0:=0.;var hol:=0
func _equipo()->Array:return ([M.yo]+M.ots+M.com).filter(func(h):return not h.lejos and h.hp>0.)
var pis:={};var vias:={}
func _alcance()->void: ## suelo de la sala al que se llega andando
	pis={};var k:=Mapa.ce(M.yo.p-Vector2(0,3));var q:=[k];pis[k]=1
	while q.size()>0 and pis.size()<900:
		var z:Vector2i=q.pop_back()
		for d_ in[Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
			var w:Vector2i=z+d_
			if not pis.has(w) and M.pasa(w.x,w.y,Ent.AND,M.yo):pis[w]=1;q.append(w)
func via(h:Heroe,w:Vector2)->Vector2: ## hacia donde andar ahora para acabar en w rodeando lo que haya
	if h.p.distance_to(w)<15.:return w
	var v:Array=vias.get(h.h,[-99,[],Vector2.ZERO]);var c0:=Mapa.ce(h.p-Vector2(0,3))
	if n-int(v[0])>24 or v[2]!=w:
		var g:=Mapa.ce(w-Vector2(0,3));var de:={g:g};var q:=[g];var i:=0 ## desde el sitio hacia el que anda
		while i<q.size() and not de.has(c0) and i<900:
			var z:Vector2i=q[i];i+=1
			for d_ in[Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
				var x:Vector2i=z+d_
				if not de.has(x) and(x==c0 or M.pasa(x.x,x.y,Ent.AND,h)):de[x]=z;q.append(x)
		var L:=[]
		if de.has(c0):
			var z:Vector2i=c0
			while z!=g and L.size()<80:z=de[z];L.append(Mapa.px(z))
			if L.size()>0:L[-1]=w
		v=[n,L,w];vias[h.h]=v
	var P_:Array=v[1]
	while P_.size()>1 and P_[0].distance_to(h.p)<7.:P_.pop_front()
	return P_[0] if P_.size()>0 else w
func _sit(q:Vector2)->Vector2:
	for r in 14:
		for a in 8:var w:=q+Vector2.from_angle(a*PI/4.)*r*8.;if M.yo.cabe(w,Ent.AND) and(pis.is_empty() or pis.has(Mapa.ce(w-Vector2(0,3)))) and _hol(w) and(sala=="" or M.sala_de(w)==sala):return w
	return q
func _hol(w:Vector2)->bool: ## ni pegada a otra ni en un pasillo de una casilla
	return M.yo.cabe(w+Vector2(6,0),Ent.AND) and M.yo.cabe(w-Vector2(6,0),Ent.AND)
func _centro()->Vector2:
	if M.map.js.has("salas") and M.map.js.salas.has(sala):var o:Dictionary=M.map.js.salas[sala];return Vector2(int(o.x)*16+160,int(o.y)*16+98)
	return cen
func _reparte(k:String)->void: ## lo decide quien manda
	var E_:=_equipo();if E_.size()<2:return
	_alcance();var o:=_centro();var L:=[]
	match k:
		"losas":for i in E_.size():var a:=-PI*.5+TAU*i/E_.size()+.3;var w:=_sit(o+Vector2(cos(a)*98.,sin(a)*44.));L.append([w.x,w.y,E_[i].h])
		"palancas":for s in[-1,1]:var w:=_sit(o+Vector2(s*112.,s*22.));L.append([w.x,w.y,""])
		"cebo":var Q:=E_.filter(func(h):return h.mod==1) if M.ots.is_empty() else [M.yo]+M.ots;L=[Q[randi()%Q.size()].h]
	Net.game(["jre",k,L]);cierra(k,L)
func cierra(k:String,L:Array)->void:
	if G.arg.has("robot"):print("REPARTO cierra ",t," ",k," ",L)
	co=k;cok=0;hol=0;hp0=hp;los=[];ceb="";M.hud.aviso(TXR[k]);son("escudo");M.sacude(3.);M.fx("aro",p)
	if k=="cebo":ceb=str(L[0])
	else:for x in L:los.append({p=Vector2(x[0],x[1]),h=str(x[2]),t=0})
	if M.j.charla:M.j.charla.pon("cebo" if k=="cebo" else "reparto",true)
func abre_(avisa:=true)->void:
	if co=="":return
	if G.arg.has("robot"):print("REPARTO abre ",t," a los ",cok);if cok>2000:for x in los:var z=M.jue.heroe(x.h) if x.h!="" else _mano();print("   falta ",x.h," en ",x.p," t=",x.t," heroe ",z.p if z else null," est ",z.est if z else -1 ," hp ",z.hp if z else -1," suelo ",pis.size()," alli ",pis.has(Mapa.ce(z.p-Vector2(0,3))) if z else 0," via ",vias.get(z.h,0) if z else 0," cabe ",z.cabe(z.p,Ent.AND|Ent.NADA) if z else 0)
	co="";los=[];ceb=""
	if avisa:Net.game(["jro"]);hp=maxf(1.,hp-mx*.05)
	st=ATUR;k=0;son("rompe");M.texto("¡ABIERTO!",p+Vector2(0,-70),Color("80ffd0"));M.sacude(5.);M.fx("aro",p)
func _rescata()->void: ## un amigo que se ha quedado fuera al cerrarse la puerta, o trabado, entra con los demas
	for x in M.com:
		if x.lejos or x.hp<=0. or x.caido():continue
		var k:String=x.h;var a:Array=tra.get(k,[x.p,0]);var quieto_:bool=a[0].distance_to(x.p)<2.;var hecho:bool=co=="palancas" and x!=_mano()
		for l in los:if l.h==k and l.p.distance_to(x.p)<14. or l.h=="" and l.p.distance_to(x.p)<24.:hecho=true
		tra[k]=[x.p,int(a[1])+1 if quieto_ and not hecho else 0]
		if not pis.has(Mapa.ce(x.p-Vector2(0,3))) or int(tra[k][1])>=3:x.p=_sit(M.yo.p+Vector2(0,14));x.vel_=Vector2.ZERO;vias.erase(k);tra[k]=[x.p,0];M.fx("polvo",x.p)
var tra:={}
func cierre_()->void: ## cada paso mientras esta cerrado (en todos los moviles; solo abre quien manda)
	cok+=1;var mando_:=not red
	if mando_ and cok%40==20 and co!="cebo":_rescata()
	match co:
		"losas":
			var T_Q:=_equipo();var si:=0
			for x in los:
				var h=null;for e_ in T_Q:if e_.h==x.h:h=e_
				if h==null or h.p.distance_to(x.p)<14.:
					if x.t==0:son("clic",-4.,1.+.1*si)
					x.t=45
				elif x.t>0:x.t-=1
				si+=int(x.t>0)
			hol=hol+1 if si==los.size() else 0
			if mando_ and hol>10:abre_();return
		"palancas":
			for x in los:if x.t>0:x.t-=1
			if mando_ and los.all(func(x):return x.t>0):abre_();return
		"cebo":
			if mando_ and M.ots.size()>0 and cok%420==0:var Q:=([M.yo]+M.ots).filter(func(h):return h.h!=ceb and h.hp>0.);if Q.size()>0:var k_:=cok;var h1:=hp0;Net.game(["jre","cebo",[Q[0].h]]);ceb=Q[randi()%Q.size()].h;Net.game(["jre","cebo",[ceb]]);cok=k_;hp0=h1
			if mando_ and hp<hp0-mx*.16:abre_();return
	if mando_ and cok>(2100 if M.ots.is_empty() else 2700):abre_() ## que nadie se quede atascado
func tocan(q:Vector2)->void: ## un golpe ha dado cerca de una palanca
	if co!="palancas":return
	for i in los.size():
		if los[i].p.distance_to(q)<23. and los[i].t<30:
			los[i].t=400 if M.ots.is_empty() else 150;Snd.sfx("clic");M.fx("chispa",los[i].p+Vector2(0,-10))
			if not red:Net.game(["jle",i,los[i].t])
func _mano()->Heroe: ## el amigo que va a la otra palanca: el primero que este en pie
	for x in M.com:if not x.lejos and x.hp>0. and not x.caido():return x
	return null
func ayuda(h:Heroe)->bool: ## los amigos que no lleva nadie ponen de su parte
	var w:=Vector2.INF;var Y:=M.yo
	match co:
		"losas":for x in los:if x.h==h.h:w=x.p
		"palancas":
			if M.ots.is_empty() and h==_mano(): ## uno se va a la otra y la da cuando tu das la tuya
				var i:=0 if los[0].p.distance_to(Y.p)>los[1].p.distance_to(Y.p) else 1;w=los[i].p+Vector2(0,13)
				if h.p.distance_to(w)<(9. if los[1-i].t>240 else 30.) and los[1-i].t>0 and los[i].t==0:h.f=Vector2.UP;h._a(Heroe.ATA);h.combo=0;h.son("tajo1",-8.);tocan(los[i].p)
		"cebo":if h.h==ceb:var o:=_centro();var a:=(h.p-o).angle()+.5;w=o+Vector2(cos(a)*104.,sin(a)*46.)
	if w==Vector2.INF or h.est!=Heroe.LIB:return false
	var fin_:=w;w=via(h,w) if co!="cebo" else w;var d:=w-h.p;if w!=fin_:d=d.normalized()*12.
	h.vel_=h.vel_.move_toward(d.normalized()*minf(1.95,d.length()*.25) if d.length()>2. else Vector2.ZERO,.2);h.mueve(h.vel_,Ent.AND|Ent.NADA,true);if h.vel_.length()>.2:h.f=h.vel_.normalized()
	else:h.f=(p-h.p).normalized()
	return true
func _dib_cierre(e:Lapiz)->void:
	var g:=.5+.5*sin(n*.14)
	if co!="cebo":for i in 3:e.aro(p,6.+i*17.+sin(n*.05+i)*3.,hw*1.5-i*2.,2.2,Color(1.,.80,.3,.55+.3*g),true)
	else:
		for h in _equipo():if h.h==ceb:e.aro(h.p,1.,13.+2.*g,2.2,Color(1.,.25,.2,.9),true);e.obj("o_susto",h.p,46.+3.*g,n*.05,Color(1.6,.5,.4))
		var b_:=p-f.normalized()*hw*1.7;e.aro(b_,1.,11.+2.*g,2.,Color(.4,1.,.7,.9),true);e.obj("o_marca",b_,26.+3.*g,n*.05,Color(.6,1.6,1.))
	for x in los:
		if co=="losas":
			var cc:Color=Dat.H[x.h].col.lightened(.25);e.aro(x.p,1.,13.,2.6,Color(cc,1. if x.t>0 else .55+.4*g),true);e.disco(x.p,.8,11.,Color(cc,.75 if x.t>0 else .22),true);if x.t<=0:e.obj("o_marca",x.p,30.+3.*g,n*.04,Color(cc.r*1.5,cc.g*1.5,cc.b*1.5))
		else:e.obj("o_inter%d"%int(x.t>0),x.p);e.aro(x.p,1.,13.,2.,Color(.4,1.,.7,.9) if x.t>0 else Color(1.,.8,.3,.5+.4*g),true);if x.t>0:e.aro(x.p,1.4,17.,2.4,Color(.4,1.,.7,.9),true,0.,TAU*minf(1.,x.t/(400. if M.ots.is_empty() else 150.)))
		if co!="losas" and x.t<=0:e.obj("o_marca",x.p,32.+3.*g,n*.04,Color(1.5,1.2,.5))
var c:Dictionary;var fas:=1;var at:="";var cen:=Vector2.ZERO;var esp:=0;var ojo_:=0;var cop:=0;var cdb:=0;var tg:=Vector2.ZERO;var ncop:=[];var sola:=false;var mu:=0;var dorado:=false;var pared:=0
func _init(kind:="",q:=Vector2.ZERO)->void:
	t=kind;p=q;ini=q;gan=q;cen=q;c=T_[kind];var a:Array=Dat.J[kind];d=[a[0],a[2],a[3],c.v,"jefe",{}];con="jefe";co="bandeja" if kind=="camarero" else "";mx=a[2]*M.dureza_j()*(1.-.07*mini(4,int(M.est.fl.get("cae_"+kind,0))));hp=mx;jefe=true;dorado=int(M.est.get("vuel",1))>1;hw=16.;hh=20.;esp=90;nv=1.
func modo()->int:return AND|NADA|(VUELA if c.mov in["flota"] or t in["anguila","marea","reflejo"] else 0)
func intocable()->bool:return alfa<.4
func toca_dano()->float:return 0. if st==ATUR or hp<=0. or esp>0 or M.quieto() else d[2]
func upd()->void:
	n+=1
	if flash>0:flash-=1
	if co!="" and(hp>0.) and co!="bandeja":cierre_()
	if red:
		p=p.lerp(gan,.3) if p.distance_to(gan)<90. else gan;return
	if hp<=0.:
		mu+=1
		if mu%9==1:M.fx("boom",p+Vector2(randf_range(-28,28),randf_range(-50,0)));son("boom",-4.)
		if mu>100:M.jefe_muerto(self)
		return
	if esp>0:esp-=1;return
	k+=1;if cd>0:cd-=1
	if cdb>0:cdb-=1
	fas=1 if hp>mx*.66 else(2 if hp>mx*.33 else 3)
	if t=="umbral":
		if n%420==0:ojo_=(ojo_+1)%5
	var h:=M.obj(p)
	if co=="cebo":for x in _equipo():if x.h==ceb:h=x
	if h==null:return
	if co=="" and RE.has(t) and rei<RE[t].size() and hp<mx*float(RE[t][rei][0]):rei+=1;_reparte(RE[t][rei-1][1]);if co!="" and st==ATUR:st=VAGA;k=0;cd=60
	var D:=h.p-p;var L:=D.length();var u:=D/maxf(L,.01)
	if st==ATUR:
		z=maxf(0.,z-1.5);alfa=1.
		if k>150:
			st=VAGA;k=0;cd=30
			if t=="camarero":co="bandeja";cok=0;cdb=0;son("para")
		return
	if st==VAGA:
		_mov(u,L)
		if cd<=0:
			var A:Array=c.a[fas-1];at=A[randi()%A.size()];st=AVISO;k=0;dir=u;tg=h.p;son("ruge",-7.,randf_range(.85,1.15)) if randf()<.4 else null
	elif st==AVISO:
		if k>[34,28,22][fas-1]:st=ACTUA;k=0;dir=u;tg=h.p
	elif st==ACTUA:_atq(h,u)
	elif st==RECUP:
		z=maxf(0.,z-1.)
		if k>[60,46,34][fas-1]:st=VAGA;k=0;cd=[46,34,20][fas-1]+(0 if co=="" else(95 if M.ots.is_empty() else 60))
func _mov(u:Vector2,L:float)->void:
	var s:float=c.v*(1.+.15*(fas-1))/60.
	match c.mov:
		"orbita":f=u;mueve((cen+Vector2(cos(n*.012)*84,sin(n*.024)*26)-p).limit_length(s*1.4),modo())
		"lado":
			if n%120<60:mueve(Vector2(s,0),modo())
			else:mueve(Vector2(-s,0),modo())
			f=u;mueve(Vector2(0,signf(cen.y-p.y)*.3),modo())
		"persigue":
			f=u;if L>34.:mueve(u*s,modo())
		"flota":
			z=6.+sin(n*.06)*4;f=u;mueve((u*(1. if L>90. else -.7)+u.orthogonal()*sin(n*.02)).limit_length(1.)*s,modo())
		"fijo":f=u;z=sin(n*.05)*2+2 if t=="umbral" else 0.
func _fin()->void:st=RECUP;k=0
func _b(dd:Vector2,s:=1.9,kk:="")->void:M.tira(kk if kk!="" else c.bala,p+Vector2(0,-18)+dd*14,dd*s,d[2]*.75,170)
func _atq(h:Heroe,u:Vector2)->void:
	match at:
		"abanico":
			if k%16==1:
				var m:=2+fas
				for i in m:_b(u.rotated((i-(m-1)*.5)*.26),1.8+fas*.15)
				son("escupe",-3.,.8)
			if k>16*fas:_fin()
		"circulo":
			if k%26==1:
				var m:=8+fas*2
				for i in m:_b(Vector2.from_angle(TAU*i/m+k*.05),1.5)
				son("magia",-3.)
			if k>26*maxi(1,fas-1):_fin()
		"espiral":
			if k%5==0:
				_b(Vector2.from_angle(k*.21),1.6)
				if fas>2:_b(Vector2.from_angle(k*.21+PI),1.6)
			if k%20==0:son("magia",-6.)
			if k>110:_fin()
		"embiste":
			var ch:=mueve(dir*(3.1+fas*.35),modo())
			if k%5==0:M.fx("humo",p);M.rom.golpe(p+dir*12.,26.,"jefe")
			if k==1:son("embiste")
			if ch!=Vector2.ZERO and k>4:
				M.sacude(5.);son("mazazo",-3.)
				if c.deb=="pared":_debil()
				else:_fin()
			elif k>46:_fin()
		"salta":
			z=sin(clampf(k/44.,0,1)*PI)*70.;mueve((tg-p).limit_length(3.),modo())
			if k==1:son("salto")
			if k>=44:z=0.;M.sacude(6.);son("mazazo");M.rom.golpe(p,38.,"jefe");M.tira("onda",p,Vector2.ZERO,d[2]*.7,200);_fin()
		"lluvia":
			if k%[14,11,8][fas-1]==1:M.tira("aviso",h.p+h.eje*18+Vector2(randf_range(-34,34),randf_range(-26,26))*(1. if k%3 else .2),Vector2.ZERO,d[2]*.75,48)
			if k>90:_fin()
		"raices":
			if k%12==1:M.tira("aviso",p+u*(18.+k*2.4),Vector2.ZERO,d[2]*.75,26);M.tira("aviso",p+u.rotated(.5)*(18.+k*2.4),Vector2.ZERO,d[2]*.75,26)
			if k>84:_fin()
		"canonazo":
			if k%34==1:M.tira("bomba",p+Vector2(0,-24),(h.p+h.eje*20-p)/50.,d[2]*.9,50);son("canon")
			if k>34*fas:_fin()
		"rayos":
			if k==1:
				for i in fas:M.tira("rayo",p+Vector2(0,-20),u.rotated((i-(fas-1)*.5)*.42)*240.,d[2]*.8,46)
			if k>84:_fin()
		"agujas": ## aguja de reloj que gira
			if k%9==1:M.tira("rayo",p+Vector2(0,-20),Vector2.from_angle(dir.angle()+k*.018)*210.,d[2]*.7,40)
			if k>[60,90,120][fas-1]:_fin()
		"faro":
			if k%8==1:
				M.tira("rayo",p+Vector2(0,-36),Vector2.from_angle(dir.angle()-.6+k*.02)*260.,d[2]*.7,34)
				if fas>1:M.tira("rayo",p+Vector2(0,-36),Vector2.from_angle(dir.angle()+PI-.6+k*.02)*260.,d[2]*.7,34)
			if k>80:_fin()
		"olas":
			if k%[52,42,32][fas-1]==1:M.tira("onda",p,Vector2.ZERO,d[2]*.7,220);son("chapuzon",-2.,.7)
			if k>120:_fin()
		"copias":
			if k==1:cop=2;son("magia");M.fx("aro",p+Vector2(0,-20))
			if k==20:
				for i in 3:var q:=cen+Vector2((i-1)*88,-20 if i==1 else 14);M.tira(c.bala,q+Vector2(0,-18),(h.p-q).normalized()*1.7,d[2]*.7,170)
				p=cen+Vector2((randi()%3-1)*88,0)
			if k>30:_fin()
		"apaga":
			if k==1:M.apagon=300;son("apagon")
			if k==26:p=h.p-h.f*46;if not cabe(p,AND):p=cen
			if k>40:_fin()
		"para":
			if k==1:
				son("tiempo");M.fx("aro",h.p);M.difunde(["lento",80])
			if k%14==0:_b(u,2.2)
			if k>70:_fin()
		"invoca":
			if k==10:
				var m:=0
				for e in M.E.values():if not e is Jefe and e is Bicho:m+=1
				for i in 2 if m<4 else 0:var b:=M.cria(c.inv,cen+Vector2(-60+120*i,30));b.hijo=true
				son("invoca")
			if k>30:_fin()
		_:_fin()
const DON_:=["mazazo","empujon","esprint","reflejo","pisoton","lanza","bomba","garbanzo","remate_d"]
func _debil()->void:
	if st==ATUR or cdb>0:return
	st=ATUR;k=0;cdb=420;cop=0;son("rompe");M.texto("¡VENDIDO!",p+Vector2(0,-70),Color("ffe060"));M.sacude(4.);M.apagon=0
func golpe(q:float,emp:Vector2,tipo:String)->bool:
	if hp<=0. or red or intocable() or esp>0:return false
	if co=="bandeja": ## solo la abre lo que cada uno sabe hacer, o entrarle por la espalda
		if tipo in DON_ or tipo!="amigo" and emp.length()>.1 and f.dot(emp.normalized())>.45:
			co="";cok=0;cdb=0;_debil();M.fx("aro",p+Vector2(0,-16));son("escudo",0.,.7)
			for i in 5:M.X.append(Efe.new("chispa",p+Vector2.from_angle(i*1.26)*12.+Vector2(0,-18)))
		else:
			if n%3==0 or tipo!="amigo":M.fx("chispa",p+f*12.+Vector2(0,-20));son("para",-5.,1.15)
			flash=2;return true
	if tipo==c.deb and hp>0. and co=="":_debil()
	if co=="" and c.deb=="espalda" and tipo in["tajo","giro","remate"] and f.dot(emp.normalized())>.5:_debil()
	var m:=1.5 if st==ATUR else .62
	if t=="umbral":
		var bien:bool=M.golpeador==Dat.HE[ojo_];m=1.15 if bien else .3
		if bien and randf()<.06:_debil()
	if tipo in["chancla","viento","hielo","fuego","cana"]:m*=.8
	if tipo=="bomba":m*=2.
	if co!="":
		var tras:bool=co=="cebo" and M.golpeador!=ceb and f.dot(emp.normalized())>-.15
		if not tras:
			if n%3==0:M.fx("chispa",p+Vector2(0,-20));Snd.sfx("escudo",-6.,1.2)
			flash=2;hp=maxf(1.,hp-q*.03);return true
		m=1.25
	var su:=0. if co!="" or not RE.has(t) or rei>=RE[t].size() or _equipo().size()<2 else mx*float(RE[t][rei][0])-1. ## ningun golpe se salta el reparto
	hp=maxf(minf(su,hp),hp-q*m);flash=5;son("golpe2",-3.)
	if hp<=0.:st=RECUP;mu=0;alfa=1.;M.jefe_cae(self)
	return true
func cuadro()->int:
	if hp<=0. or st==ATUR:return 12+int(n/10.)%2
	if st==AVISO:return 6+int(k/8.)%2
	if st==ACTUA:return 8+int(k/6.)%4
	return int(n/8.)%6
func dib(e:Lapiz)->void:
	if not red:fr=cuadro()
	gira(f,.14);cuad(fr,.26);var x:=Vector2(sin(n*1.3)*1.6,0) if st==AVISO or(hp<=0. and n%2==0) else Vector2.ZERO;var m:=Color(1,1,1,alfa);var de:=Vector4.ZERO;var N_:="j_"+t;var H:=e.alto(N_)+z
	if flash>2:de=Vector4(1,.96,.9,.8)
	elif st==ATUR:m=Color(.72,.74,1.1,alfa)
	elif st==AVISO and n%8<4:de=Vector4(1,.4,.2,.30)
	elif dorado:de=Vector4(1,.62,.06,.5)
	elif hp<=0. and n%6<3:de=Vector4(1,1,1,.7)
	e.sombra(p,hw*1.5,.5*alfa)
	if t=="prisa" and st==ACTUA:for a in range(1,5):e.fig(N_,p-dir*a*15+x,z,yaw,fr,fr,1.,Color.WHITE,Vector4(.6,.3,1.,.8),.55-a*.11)
	if cop>0 and st!=ATUR:for a in cop:e.fig(N_,cen*2-p+Vector2((a*2-1)*70,sin(n*.05+a)*10),z,yaw,fa_,fb_,mz_,Color.WHITE,Vector4(.5,.6,1.,.25),.55)
	e.fig(N_,p+x,z,yaw,fa_,fb_,mz_,m,de,alfa)
	if t=="umbral" and hp>0.:
		var cc:Color=Dat.H[Dat.HE[ojo_]].col.lightened(.3);var a:=-PI/2+ojo_*PI*.4+fr*.1;var w:=Lapiz.v3(p,52.+z)+(e.dr*cos(a)-e.da*sin(a))*1.5+e.w.ojo;e.mota(w,34.+4.*sin(n*.2),Color(cc,.85),2,true);e.mota(w,18.+3.*sin(n*.2),Color(1,1,1),3)
	_est(e,H)
func _est(e:Lapiz,H:float)->void:
	if co!="" and co!="bandeja" and hp>0.:_dib_cierre(e)
	if st==ATUR:for a in 5:e.mota(Lapiz.v3(p+Vector2(cos(n*.12+a*1.26),sin(n*.12+a*1.26))*26.,H+4.),7.,Color("ffe060"),3)
