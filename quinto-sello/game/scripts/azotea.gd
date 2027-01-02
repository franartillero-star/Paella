class_name Azotea extends RefCounted
## 7.0: las azoteas. Se sube por las escaleras amarillas, se salta de casa en casa, se pelea arriba y se cae encima de quien este debajo.
## Cada cual lleva en tej la altura del suelo que pisa; lo que se sabe de los tejados sale de tools/tejado7.py (mapa/r_az.dat)
var M:Mundo;var pas:=[];var np:=0 ## pas: por donde se ha subido y saltado, para que los amigos lo repitan · np: cuantas van
var ob:=[];var bor:=0;var vis:={} ## ob: a donde se saltaria ahora · vis: trozos de tejado ya visitados y hasta cuando
func _init(m:Mundo)->void:M=m
func limpia()->void:pas=[];np=0;ob=[];bor=0;vis={}
func hay()->bool:return M.map!=null and M.map.ciudad and not M.map.tj.is_empty()
func col()->Coloso:return M.jefe as Coloso if M.jefe is Coloso and M.jefe.hp>0. else null ## con el Faro delante, las azoteas son media pelea
func libre()->bool:return hay() and(M.arena.is_empty() and M.jefe==null or col()!=null) and(M.jue==null or M.jue.on=="") and not M.cine.on and M.cerrada==""
func _cabe(h:Ent,q:Vector2,al:float)->bool: ## cabria de pie en q, a esa altura?
	var t:=h.tej;h.tej=al;var o:=h.cabe(q,Ent.AND);h.tej=t;return o
func alto_casa(x:int,y:int)->float: ## lo mas alto que hay en esa casilla, en pixeles
	var w:=M.vis.w3;return w.hh[y*w.hw+x]*2. if w.hh.size()>0 and x>=0 and y>=0 and x<w.hw and y<w.hz else 0.
func pisa(x:int,y:int,mo:int,e:Ent)->bool: ## quien esta arriba: por donde puede ir
	if not e is Heroe and mo&(Ent.VUELA|Ent.SALTO)!=0:return alto_casa(x,y)<e.tej+14.
	if M.arena.size()>0 and Vector2(x*16+8,y*16+8).distance_to(M.arena[0])>M.arena[1]+70.:return false
	var a:=M.map.te_al(x,y);return a>0. and absf(a-e.tej)<9.
# ------------------------------------------------------------------ escaleras
func _arriba(h:Ent,e:Array)->Array: ## donde se pone el pie al acabar de subir: [sitio, altura]
	for k in range(14,46,4):
		for s in[0.,7.,-7.,14.,-14.]:
			var q:Vector2=e[0]-e[1]*float(k)+e[1].orthogonal()*s;var a:=M.map.te_en(q-Vector2(0,3))
			if a>0. and _cabe(h,q,a):return [q,a]
	return []
func escalera(h:Heroe)->Array: ## la que tiene a mano: [escalera, de donde sale, a donde llega, alturas]
	if not libre() or h.pat or h.agua:return []
	for e in M.map.escaleras(h.p,54.):
		var pie:Vector2=e[0]+e[1]*9.
		if h.tej<=0.:
			if h.p.distance_to(pie)>19. or h.f.dot(-e[1])<-.2:continue
			var o:=_arriba(h,e);if o.size()>0:return ["sube",pie,o[0],0.,o[1]]
		else:
			var o:=_arriba(h,e)
			if o.size()>0 and absf(o[1]-h.tej)<12. and h.p.distance_to(o[0])<20. and _cabe(h,pie+e[1]*3.,0.):return ["baja",h.p,pie+e[1]*3.,h.tej,0.]
	return []
func a_la_calle(h:Heroe)->Vector2: ## el sitio libre de la calle mas cercano
	var t:=M.yo.tej;M.yo.tej=0.;var q:=M.cine._libre(h.p);M.yo.tej=t;return q
var pel_:=-99
func contexto(h:Heroe)->bool: ## que haria el boton de atacar. Arriba no hay nada de la calle
	if not hay():return false
	if h.est!=Heroe.LIB or h.pat:return h.tej>0.
	var pelea:=M.cerca(h.p,40.)!=null or h.est==Heroe.ATA or M.cerca(h.p+h.f*26.,40.)!=null ## con un bicho delante, el boton pega
	if pelea:pel_=M.n
	elif M.n-pel_<50 and h.tej<=0.:return false ## recien acabada una pelea, que el ultimo golpe no te suba por la escalera
	if h.tej>0. and not pelea:
		var a:=antena(h.p);if a>=0:M.ctx="ENDEREZAR";M.ctx_o=["antena",a];return true
	if not pelea:
		var v:=escalera(h);if v.size()>0:M.ctx="SUBIR" if v[0]=="sube" else "BAJAR";M.ctx_o=v;return true
	return h.tej>0.
func usa(h:Heroe,o:Array)->void:
	if o[0]=="antena":_endereza(h,int(o[1]));return
	h.cruza([o[0],o[1],o[2],o[3],o[4],int(18.+absf(o[4]-o[3])*(.46 if o[0]=="sube" else .24)),0.])
	if int(M.est.fl.get("azotea",0))==0:M.est.fl.azotea=1;M.hud.aviso("¡A las azoteas! En el borde, ESQUIVAR es saltar: al tejado de enfrente o, si no hay, a la calle… y encima de quien pille debajo.")
# ------------------------------------------------------------------ saltos
func borde(h:Heroe,d:Vector2)->bool:
	for s in[9.,17.,25.]:if not h.cabe(h.p+d*s,Ent.AND):return true
	return false
func destino(h:Heroe,d:Vector2)->Array: ## el tejado al que llega de un salto: [sitio, altura]
	var me:=[];var c0:=1e9
	for a in[0.,.24,-.24,.5,-.5]:
		var u:=d.rotated(a);var hue:=false
		for L in range(12,136,6):
			var q:=h.p+u*float(L);var t:=M.map.te_en(q-Vector2(0,3))
			if t<=0. or absf(t-h.tej)>=9.:
				hue=true;if alto_casa(int(q.x)>>4,int(q.y)>>4)>h.tej+44.:break ## una torre en medio
			if not hue or t<=0. or t-h.tej>38. or t-h.tej<-170. or not _cabe(h,q+u*5.,t):continue
			var c:=L*(1.+absf(a)*.6)+maxf(0.,t-h.tej)*1.2;if c<c0:c0=c;me=[q+u*5.,t]
			break
	return me
func calle(h:Heroe,d:Vector2)->Array: ## donde cae si no hay tejado: [sitio, 0]
	var me:=[];var c0:=1e9
	for a in[0.,.3,-.3,.6,-.6]:
		for L in range(14,112,6):
			var q:=h.p+d.rotated(a)*float(L);if M.map.c(int(q.x)>>4,int(q.y-3.)>>4)!=0 or not _cabe(h,q,0.):continue
			var c:=L*(1.+absf(a)*.5);if c<c0:c0=c;me=[q,0.]
			break
	return me
func salta(h:Heroe,queriendo:bool)->bool:
	var d:=(h.eje if h.eje.length()>.25 else h.f).normalized()
	if col()!=null and col().alcanza(h) and d.angle_to(col().p-h.p)<1.2 and d.angle_to(col().p-h.p)>-1.2:col().salta_a(h);return true
	if not borde(h,d):return false
	var o:=destino(h,d);if o.is_empty() and queriendo:o=calle(h,d)
	if o.is_empty():
		if queriendo:h.son("no",-10.)
		return false
	var L:=h.p.distance_to(o[0]);var ca:=h.tej-float(o[1]);h.cruza(["salta" if o[1]>0. else "cae",h.p,o[0],h.tej,o[1],int(15.+L*.17+maxf(0.,ca)*.13),15.+L*.11+maxf(0.,-ca)*.6]);M.est.fl.saltos=int(M.est.fl.get("saltos",0))+1;return true
func anota(v:Array)->void:
	if v[0] in["balcon","torre"] or M.jefe is Coloso and v[0]=="cae" and float(v[3])>180.:return ## ahi sube uno solo
	pas.append(v);np+=1;if pas.size()>14:pas.pop_front()
func llega(h:Heroe,v:Array)->void: ## aterriza
	var ca:float=v[3]-v[4]
	if v[0] in["balcon","torre"]:
		if M.jefe is Coloso:M.jefe.llega(h,v)
		else:h.cruza(["cae",h.p,a_la_calle(h),v[4],0.,40,8.])
		return
	if v[0] in["sube","baja"]:
		h.son("cae",-14.);if v[0]=="sube" and h==M.yo and M.jefe==null:M.j.charla.tras("azotea",60)
		return
	M.fx("polvo2" if ca>30. else "polvo",h.p);h.son("golpe1" if ca<40. else "golpe3",-8. if ca<40. else -2.,.8)
	if v[0]!="cae" or h.mod==1:return
	M.onda_(h.p,46.+minf(40.,ca*.2),Dat.H[h.h].col.lightened(.3));M.sacude(4.+minf(4.,ca*.03));G.vib(60);h.gol={};var n0:=h.nv
	M.pega(h,h.p+Vector2(0,-6),44.+minf(16.,ca*.1),7.,h.ata()*(2.+minf(2.2,ca*.012)),"mazazo",6.5);var da:=h.gol.size()-(1 if h.gol.has(-1) else 0)
	if da>0:M.texto("¡DESDE EL CIELO!" if da<3 else "¡A PLOMO Y A LOS %d!"%da,h.p+Vector2(0,-52),Color("ffe060"));M.golpe_final(h.p,.16,26);M.suma_dos(.12);M.voz(h.h,"vic",.7);h.nv=maxf(h.nv,n0)
	h._a(Heroe.LIB);h.cta=0
# ------------------------------------------------------------------ cada paso
func upd()->void:
	if not hay() or M.yo==null:return
	var J:=M.yo
	if J.tej<=0.:ob=[];return
	if M.n%5==0:
		ob=[];var d:=(J.eje if J.eje.length()>.25 else J.f).normalized()
		if J.est==Heroe.LIB and borde(J,d):ob=destino(J,d);if ob.is_empty():ob=calle(J,d)
	if M.n%40==0 and M.manda():_puebla(J)
func amigo(h:Heroe)->bool: ## los amigos repiten cada escalera y cada salto del que va delante
	var J:=M.yo
	if h.ip<0 or h.ip>np:h.ip=np
	if h.ip>=np:
		if absf(h.tej-J.tej)>40. and not J.est in[Heroe.SUB,Heroe.SAL]:
			h.esp_+=1
			if h.esp_>50:_reune(h,J)
		elif J.tej>0. and M.map.te_en(h.p-Vector2(0,3))<=0.:
			h.esp_+=1
			if h.esp_>24:_reune(h,J)
		else:h.esp_=0
		return false
	var i:=pas.size()-(np-h.ip)
	if i<0 or np-h.ip>4 or h.esp_>260:_reune(h,J);return false
	var v:Array=pas[i];var a:Vector2=v[1];h.esp_+=1
	if np-h.ip==1 and J.est in[Heroe.SUB,Heroe.SAL] and J.k<14+h.ix*12:return false
	if h.p.distance_to(a)<9. or h.esp_>110:
		var w:=v.duplicate();var o:=Vector2.from_angle(h.ix*2.1)*9.;if _cabe(h,v[2]+o,v[4]):w[2]=v[2]+o
		h.ip+=1;h.esp_=0;h.cruza(w);return true
	var d:=a-h.p;h.vel_=h.vel_.lerp(d.normalized()*minf(2.9,d.length()),.3);h.p+=h.vel_;h.f=d.normalized();h.corre=true;return true
func _reune(h:Heroe,J:Heroe)->void:
	h.ip=np;h.esp_=0;h.tej=J.tej;h.z=0.;h._a(Heroe.LIB);h.vel_=Vector2.ZERO;h.sit=Vector2.ZERO
	h.p=J.p
	for k in 24:
		var q:=J.p+Vector2.from_angle(k*2.4+h.ix)*(14.+k*1.2)
		if _cabe(h,q,J.tej):h.p=q;M.fx("humo",q);break
func _puebla(J:Heroe)->void: ## quien vive arriba: pocos, y no en todos los tejados
	if J.est!=Heroe.LIB or not libre() or M.jefe!=null or int(G.cfg.calle)==0 or int(M.est.cap)<1 or M.cerca(J.p,260.)!=null:return
	var k:=Vector2i(int(J.p.x)>>8,int(J.p.y)>>8);if float(vis.get(k,-1e9))>float(M.est.t):return
	vis[k]=float(M.est.t)+260.;if M.dado(k.x,k.y,31)>.55:return
	var L:=[];for i in 60:
		var q:=J.p+Vector2.from_angle(i*2.4)*(84.+i*2.2);var a:=M.map.te_en(q-Vector2(0,3))
		if a>0. and absf(a-J.tej)<60.:L.append([q,a])
	if L.size()<6:return
	var K:=["gaviota","gato","paloma","murcielago","sabana"] if M.map.id=="r" else ["fantasma","sombra","sabana","murcielago","espejo"];var m:=2+int(M.dado(k.x,k.y,32)*(1.4+int(M.est.cap)*.12));var B:=[];var q0:Array=L[int(M.dado(k.x,k.y,33)*L.size())]
	for i in m:
		var q:Array=q0
		for s in 12:var w:Array=L[randi()%L.size()];if w[0].distance_to(q0[0])<70.:q=w;break
		var b:=M.cria(K[int(M.dado(k.x,k.y,34+i%2)*K.size())],q[0]);b.tej=q[1];b.ini=q[0]
		if not b.cabe(b.p,b.modo()):M.quita(b);continue
		B.append(b.id)
	M.gua[Vector2i(7000+k.x,k.y)]={p=q0[0],b=B,hecha=false,z="",te=1}
# ------------------------------------------------------------------ las antenas torcidas: un encargo de todo el vecindario
const AN_:=["¡Ya se ve la Primera!","¡Niño, no la muevas más!","¡Ahora se ve hasta Málaga!","¡Por fin, la novela!","¡Más a la derecha! ¡Ahí, ahí!","¡Te has ganado un café, torero!","¡Se ven las campanadas de este año!","¡Ha vuelto el color!"]
func antenas()->Array:return M.map.AN
func _ya(i:int)->bool:return (int(M.est.fl.get("ant%d"%(i/20),0))>>(i%20))&1==1
func cuantas()->int:
	var m:=0
	for i in antenas().size():m+=int(_ya(i))
	return m
func antena(q:Vector2)->int:
	for i in antenas().size():if antenas()[i][0].distance_to(q)<21. and absf(antenas()[i][1]-M.yo.tej)<14. and not _ya(i):return i
	return -1
func _endereza(h:Heroe,i:int)->void:
	var k:="ant%d"%(i/20);M.est.fl[k]=int(M.est.fl.get(k,0))|(1<<(i%20));M.toca_est();var m:=cuantas();var T_:=antenas().size();var q:Vector2=antenas()[i][0];h.f=(q-h.p).normalized();M.fx("aro",q+Vector2(0,-20));M.fx("brillo",q+Vector2(0,-30));Snd.sfx("resuelto",-4.);M.texto(AN_[(i*5+m)%AN_.size()],q+Vector2(0,-46),Color("bff0ff"))
	for j in 4:M.suelta("duro",h.p+Vector2.from_angle(j*1.6)*8.)
	M.hud.aviso("Antenas enderezadas: %d de %d."%[m,T_])
	if m==T_/3:M.est.duros=int(M.est.duros)+150;M.j.consigue("i_billete","150 DUROS","El vecindario ha hecho una colecta. Ya se ve la tele en medio barrio.",h)
	if m==T_*2/3:M.est.vmax=float(M.est.vmax)+1.;for x in M.jugs()+M.com:x.hp=x.vmax();M.j.consigue("i_cana2","UN TRAGO MÁS DE VIDA","Una vecina baja un caldo que resucita. Aguantáis un golpe más.",h)
	if m==T_:M.est.duros=int(M.est.duros)+600;M.j.consigue("i_billete","600 DUROS Y UNA LLAVE","Melilla entera ve la tele. Os han nombrado vecinos del año. Del año pasado, que este aún no ha salido.",h)
# ------------------------------------------------------------------ dibujo
func dib(e:Lapiz)->void:
	if not hay():return
	var g:=.5+.5*sin(M.n*.12);var J:=M.yo
	for i in antenas().size():
		var a:Array=antenas()[i];if a[0].distance_to(J.p)>560.:continue
		Lapiz.bas=a[1];var t:=0. if _ya(i) else .46+.05*sin(M.n*.04+i);e.obj_b("antena",a[0],0.,Basis(Vector3.UP,i*1.3)*Basis(Vector3.BACK,t))
		if t>0. and J.tej>0. and a[0].distance_to(J.p)<330.:e.obj("o_marca",a[0],44.+3.*g,M.n*.04,Color(1.5,1.2,.5))
	Lapiz.bas=0.
	if J.est==Heroe.LIB and not J.pat and libre():
		if J.tej<=0.:for s in M.map.escaleras(J.p,120. if M.jefe==null else 420.) if int(M.est.fl.get("saltos",0))<5 or M.jefe!=null else []:e.obj("o_marca",s[0]+s[1]*8.,40.+3.*g,M.n*.04,Color(1.5,1.3,.4))
		elif col()!=null and col().alcanza(J):var q:=col().p;Lapiz.bas=0.;e.aro(q,Coloso.ALB,30.+3.*g,3.,Color(1,.9,.35,.95),true);e.obj("o_marca",q,Coloso.ALL+34.+4.*g,M.n*.05,Color(1.8,1.4,.4),1.6)
		elif ob.size()>0:
			Lapiz.bas=ob[1];var c:=Color(1,.9,.35,.9) if ob[1]>0. else Color(.45,.9,1.,.9);e.aro(ob[0],1.6,10.+2.*g,2.2,c,true);e.aro(ob[0],1.4,4.,2.,c,true)
			for i in range(1,8):var u:=i/8.;Lapiz.bas=lerpf(J.tej,ob[1],u)+(16.+J.p.distance_to(ob[0])*.11)*4.*u*(1.-u);e.mota(Lapiz.v3(J.p.lerp(ob[0],u),6.),2.2,Color(c.r,c.g,c.b,.75),0,true)
			Lapiz.bas=0.
