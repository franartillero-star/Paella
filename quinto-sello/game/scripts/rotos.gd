class_name Rotos extends RefCounted
## La calle se rompe (7.0): farolas que se tumban y aplastan, mesas, cajas, puestos, contenedores, coches con alarma y escaparates.
## Al alejarse un buen rato, el barrio lo arregla todo.
var M:Mundo;var rot:={};var gol:={};var vid:={};var lib:={};var apa:={};var V:=[];var K:=[];var mm:MultiMeshInstance3D;var ala:=[];var tot:=0;var vsk:=0
const FR:={farolav=[3,"farola"],farola1=[3,"farola"],farola2=[3,"farola"],farola3=[3,"farola"],senal=[2,"farola"],banco=[3,"tablas"],macetero=[2,"barro"],flores=[1,"hojas"],cajas=[1,"tablas"],papelera=[1,"vuela"],contenedor_b=[4,"vuela"],hamaca=[1,"vuela"],sombrilla0=[1,"vuela"],sombrilla1=[1,"vuela"],sombrilla2=[1,"vuela"],sombrilla3=[1,"vuela"],terraza0=[2,"terraza"],terraza1=[2,"terraza"],puesto0=[4,"puesto"],puesto1=[4,"puesto"],puesto2=[4,"puesto"],puesto3=[4,"puesto"],
	naranjo=[2,"naranjas"],coche0f=[3,"coche"],coche1f=[3,"coche"],coche2f=[3,"coche"],coche3f=[3,"coche"],coche4f=[3,"coche"],coche5f=[3,"coche"],coche6f=[3,"coche"],furgo0f=[3,"coche"],furgo1f=[3,"coche"]}
const DN:={mazazo=3,bomba=9,moto=9,jefe=9,cuerpo=2,escopeta=3,remate=2,giro=2,lanza=2,pisoton=3,escudazo=2,empujon=2,choque=2}
const HU:={terraza0=Vector2(2,1),terraza1=Vector2(2,1),puesto0=Vector2(2,1),puesto1=Vector2(2,1),puesto2=Vector2(2,1),puesto3=Vector2(2,1),hamaca=Vector2(2,1),contenedor_b=Vector2(1.8,.9)};const HC:=Vector2(3.2,1.6)
const MADE:=[Color(.52,.34,.18),Color(.62,.43,.24),Color(.44,.28,.15)];const VID:=[Color(.72,.90,.96,1.3),Color(.86,.97,1.,1.5),Color(.55,.78,.88,1.2)];const BAR:=[Color(.70,.36,.22),Color(.60,.30,.18),Color(.30,.21,.14),Color(.36,.55,.24)];const FRU:=[Color(.92,.42,.12),Color(.80,.16,.14),Color(.45,.66,.20),Color(.95,.78,.22),Color(.55,.36,.20)];const HIE:=[Color(.20,.24,.24),Color(.30,.33,.33)]
func _init(m:Mundo)->void:M=m
func limpia()->void:
	rot={};gol={};vid={};lib={};apa={};V=[];K=[];ala=[]
	if mm:mm.multimesh.visible_instance_count=0
## ---------------------------------------------------------------- golpes
func golpe(q:Vector2,r:float,tipo:String)->void:
	if not M.map.ciudad:return
	var d:int=DN.get(tipo,1);r=minf(r,44.);var G_:=[]
	for y in range(int(q.y-r-24)>>7,(int(q.y+r+24)>>7)+1):
		for x in range(int(q.x-r-24)>>7,(int(q.x+r+24)>>7)+1):
			for a in M.map.PZ.get(Vector2i(x,y),[]):
				if not FR.has(a[0]) or rot.has(a[1]):continue
				if a[1].distance_to(q)<r+(14. if a[0].length()>6 and a[0]!="senal" else 9.):G_.append(a)
			for e in Mundo3.vidrios().e.get(Vector2i(x,y),[]):
				if vid.has(e[5]) and vid[e[5]].r or e[6] and M.map.id=="a":continue
				var o:Vector2=q-e[0];var h:float=o.dot(e[1]);if h>-8. and h<r+9. and absf(o.dot(e[1].orthogonal()))<e[2]*8.+3.:_cristal(e,d,true)
	for a in G_:
		var F:Array=FR[a[0]];var g:int=int(gol.get(a[1],0))+d;gol[a[1]]=g
		if g>=F[0]:rompe(a,(a[1]-q).normalized() if a[1].distance_to(q)>2. else Vector2.RIGHT,true)
		else:
			Snd.sfx("tin" if F[1] in["farola","coche"] else "tac",-7.,.8,.08,a[1]);M.fx("chispa" if F[1] in["farola","coche"] else "polvo",a[1]+Vector2(0,-10));if F[1]=="naranjas":M.fx("hojas",a[1]+Vector2(0,-30))
func de(p:Vector2)->Array:
	for a in M.map.PZ.get(Vector2i(int(p.x)>>7,int(p.y)>>7),[]):if a[1].distance_to(p)<2. and FR.has(a[0]):return a
	return []
func llega(a:Array)->void: ## lo ha roto otro jugador
	if a[0]=="v":
		for e in Mundo3.vidrios().e.get(Vector2i(int(a[2])>>7,int(a[3])>>7),[]):if e[5]==int(a[1]):_cristal(e,9,false)
	else:
		var x:=de(Vector2(a[1],a[2]));if x.size()>0 and not rot.has(x[1]):rompe(x,Vector2(a[3],a[4]),false)
func rompe(a:Array,d:Vector2,mia:bool)->void:
	var k:String=FR[a[0]][1];var p:Vector2=a[1]
	if k=="coche" and M.jue and M.jue.li and p.distance_to(M.jue.li.p)<190.:k="lanza" ## la 13 no los aparca: los quita de en medio
	rot[p]={n=a[0],t=M.n,k=k,l=[]};tot+=1;M.vis.visk=Vector3i(-99,-99,0);if mia:Net.game(["rot","p",p.x,p.y,d.x,d.y])
	if k!="coche" and k!="naranjas":
		var L_:=[Mapa.ce(p)]
		if HU.has(a[0]) or k=="lanza":
			var c:=cos(a[2]);var s:=-sin(a[2]);var H:Vector2=HU.get(a[0],HC)
			for y in range(-2,3):for x in range(-2,3):var q:=Mapa.ce(p)+Vector2i(x,y);var o:=Vector2(q.x+.5,q.y+.5)-p/16.;if absf(o.x*c+o.y*s)<H.x*.5+.12 and absf(-o.x*s+o.y*c)<H.y*.5+.12:L_.append(q)
		for q in L_:if M.map.c(q.x,q.y)==1 and not lib.has(q):lib[q]=1;rot[p].l.append(q)
	if M.near_(p,330.):M.sacude(1.6 if k!="farola" else 2.4)
	match k:
		"farola":
			var L:=M3.alto(a[0])*16.;var tope:=1.50;var s:=10.
			while s<L: ## si hay una casa, se queda apoyada en ella
				var c:=Mapa.ce(p+d*s);if M.map.c(c.x,c.y)==1 and not lib.has(c) and M.vis.w3.hh.size()>0 and M.vis.w3.hh[clampi(c.y,0,M.vis.w3.hz-1)*M.vis.w3.hw+clampi(c.x,0,M.vis.w3.hw-1)]>16:tope=clampf(asin(clampf((s-5.)/L,.1,1.)),.25,1.5);break
				s+=8.
			V.append({k="cae",n=a[0],p=p,z=0.,y=a[2],d=d,a=.05,w=.012,L=L,top=tope,mia=mia,da=false,t=0});apa[Vector2i(p)]=1;Snd.sfx("hierro",-3.,1.15,.05,p);M.fx("chispa",p+Vector2(0,-6));_cachos(p,6.,9,HIE,2.,d*1.2)
		"vuela":
			var g:bool=a[0]=="contenedor_b";var al:float={contenedor_b=6.,papelera=3.5,hamaca=2.}.get(a[0],2.);V.append({k="vuela",n=a[0],p=p,z=2.,v=d*(2.6 if not g else 1.5)+Vector2(randf_range(-.4,.4),randf_range(-.4,.4)),vz=3.4 if not g else 2.,b=Basis(Vector3.UP,a[2]),ej=Vector3(d.y,0,-d.x).normalized(),w=.13 if not g else .07,gi=0.,al=al,r=false,t=0})
			Snd.sfx("chapa" if not a[0].begins_with("s") and a[0]!="hamaca" else "tablas",-4.,1.,.08,p)
			if a[0] in["papelera","contenedor_b"]:_cachos(p,12.,16 if g else 8,[Color(.9,.9,.86),Color(.75,.62,.42),Color(.3,.45,.7),Color(.8,.3,.25)],1.8,d)
		"lanza":
			var b:Linea13=M.jue.li;var o:=b.d.orthogonal();var s:=signf((p-b.p).dot(o));if s==0.:s=1.
			V.append({k="vuela",n=a[0],p=p,z=3.,v=b.d*randf_range(2.2,3.2)+o*s*randf_range(2.2,3.),vz=randf_range(3.6,4.8),b=Basis(Vector3.UP,a[2]),ej=Vector3(b.d.x,0.,b.d.y)*-s,w=randf_range(.09,.13),gi=0.,al=9.,r=false,t=0})
			Snd.sfx("choque7",-2.,.7,.06,p);Snd.sfx("vidrio",-4.,.9,.05,p);_cachos(p,14.,14,VID,2.6,b.d,Vector3(1.4,.4,1.4));M.fx("boom",p+Vector2(0,-8));M.fx("polvo2",p);if M.near_(p,300.):M.sacude(4.)
		"tablas":Snd.sfx("tablas",-3.,1.,.08,p);_cachos(p,8.,16,MADE,2.6,d,Vector3(2.,.5,6.));M.fx("polvo2",p)
		"terraza":
			Snd.sfx("tablas",-3.,1.15,.06,p);Snd.sfx("vidrio",-9.,1.2,.05,p);_cachos(p,12.,12,MADE,2.6,d,Vector3(1.4,.5,7.));_cachos(p,12.,10,[Color(.95,.95,.92),Color(.85,.9,.95),Color(.9,.8,.5)],2.4,d);M.fx("polvo2",p)
		"puesto":Snd.sfx("tablas",-1.,.85,.05,p);_cachos(p,14.,14,MADE,2.8,d,Vector3(1.8,.6,8.));_cachos(p,16.,26,FRU,3.,d,Vector3(2.4,2.4,2.4));M.fx("polvo2",p);if randf()<.7:M.texto(["¡Mi género!","¡Los tomates, no!","¡Eso lo pagas!"][randi()%3],p+Vector2(0,-34),Color("ffe0a0"))
		"barro":Snd.sfx("olla",-2.,.8,.06,p);_cachos(p,8.,14,BAR,2.2,d);M.fx("hojas",p+Vector2(0,-10))
		"hojas":Snd.sfx("mata",-5.,1.2,.1,p);M.fx("hojas",p+Vector2(0,-8));_cachos(p,6.,8,[Color(.9,.4,.5),Color(.95,.8,.3),Color(.35,.6,.25)],1.8,d)
		"naranjas":Snd.sfx("mata",-3.,.8,.06,p);M.fx("hojas",p+Vector2(0,-34));_cachos(p,34.,9,[Color(.96,.48,.08),Color(.92,.40,.06)],1.2,d*.3,Vector3(2.6,2.6,2.6))
		"coche":Snd.sfx("vidrio",-4.,.9,.05,p);Snd.sfx("chapa",-3.,.8,.05,p);_cachos(p,14.,18,VID,2.2,d,Vector3(1.4,.4,1.4));ala.append([p,M.n,a[2]]);Snd.sfx("alarmac",-7.,randf_range(.9,1.1),.0,p)
	if mia and randf()<float({tablas=.35,puesto=.9,vuela=.30,barro=.3,naranjas=.6,terraza=.3}.get(k,0.)):M.pide(["premio",p.x,p.y+6.])
	if mia:M.est.fl.rotas=int(M.est.fl.get("rotas",0))+1;_queja(k)
func _queja(k:String)->void:
	if randf()<.06 and M.jefe==null and M.jue.on=="":M.j.charla.tras("roto",50)
	var t:=int(M.est.fl.rotas)
	if t in[12,40,100]:M.hud.aviso({12:"El Ayuntamiento ha abierto un expediente.",40:"Carta certificada: «Muy señores nuestros: paren».",100:"Urbanismo os ha puesto una placa. De aviso."}[t])
func _cristal(e:Array,d:int,mia:bool)->void:
	var p:Vector2=e[0]+e[1]*2.;var V_:Dictionary=vid.get(e[5],{g=0,r=false,t=M.n,p=e[0],n=e[1],w=e[2],y0=e[3],y1=e[4],s=int(e[5])%3});V_.g=int(V_.g)+d;V_.t=M.n;vid[e[5]]=V_
	if V_.g<2:Snd.sfx("tin",-5.,1.5,.05,p);_cachos(p+Vector2(0,1),18.,4,VID,1.2,e[1]*.6,Vector3(1.,.3,1.));return
	V_.r=true;Snd.sfx("vidrio",-1.,1.,.07,p);_cachos(p,20.,26,VID,2.2,e[1]*1.1,Vector3(1.9,.35,1.5));_cachos(p,8.,8,VID,1.4,e[1]*.8,Vector3(2.6,.3,1.2));if M.near_(p,300.):M.sacude(1.6)
	if mia:
		Net.game(["rot","v",e[5],e[0].x,e[0].y]);M.est.fl.rotas=int(M.est.fl.get("rotas",0))+1;_queja("v")
		if M.est.hora>8.5 and M.est.hora<21. and M.n-vsk>200 and randf()<.6:vsk=M.n;M.texto(["¡Eh! ¡El escaparate!","¡Mi cristal! ¡Otra vez!","¡Eso lo paga usted!","¡Que tenemos timbre, hombre!"][randi()%4],p+Vector2(0,-46),Color("ffe0a0"))
## ---------------------------------------------------------------- cachos sueltos
func _cachos(p:Vector2,z:float,n:int,C:Array,f:float,d:Vector2,ta:=Vector3(2.,1.,2.))->void:
	if int(G.cfg.cal)==0:n=ceili(n*.5)
	for i in n:
		if K.size()>=230:K.pop_front()
		var g:=randf()*TAU;var u:=randf_range(.3,1.)*f;K.append([Vector3(p.x+randf_range(-5,5),z*randf_range(.6,1.2),p.y+randf_range(-3,3)),Vector3(cos(g)*u+d.x*randf()*1.6,randf_range(.6,1.5)*f,sin(g)*u+d.y*randf()*1.6),Vector3(randf()*TAU,randf()*TAU,randf()*TAU),Vector3(randf_range(-.3,.3),randf_range(-.3,.3),randf_range(-.3,.3)),ta*randf_range(.55,1.15),C[randi()%C.size()],randi_range(500,900),false])
func upd()->void:
	for c in K:
		c[6]-=1
		if c[7]:continue
		c[1].y-=.17;c[0]+=c[1];c[2]+=c[3]
		if c[0].y<c[4].y*.5+.3:
			c[0].y=c[4].y*.5+.3;c[1]=Vector3(c[1].x*.55,-c[1].y*.34,c[1].z*.55);c[3]*=.5
			if absf(c[1].y)<.4:c[7]=true;c[2]=Vector3(0,c[2].y,0)
	if K.size()>0 and K[0][6]<=0:K=K.filter(func(c):return c[6]>0)
	for o in V:
		o.t+=1
		if o.k=="cae":_cae(o)
		elif not o.r:_vuela(o)
	ala=ala.filter(func(a):return M.n-a[1]<300)
	if M.n%240==0:_arregla()
func _cae(o:Dictionary)->void:
	if o.t<420 and o.t%50==0 and o.n!="senal":M.fx("chispa",o.p+Vector2(0,-3))
	if o.w==0.:return
	o.w+=.0042*sin(o.a+.04);o.a+=o.w
	if o.a>=o.top:
		o.a=o.top
		if not o.da: ## el porrazo
			o.da=true;var fi:Vector2=o.p+o.d*o.L*sin(o.top)*.94;Snd.sfx("hierro",0. if o.n!="senal" else -6.,.85,.05,fi);if M.near_(fi,300.):M.sacude(4.5 if o.n!="senal" else 1.5)
			for i in 4:M.fx("polvo2" if i%2 else "chispa",o.p+o.d*o.L*(.35+.2*i))
			_cachos(fi,4. if o.top>1.3 else o.L*cos(o.top),9,VID,2.,o.d,Vector3(1.4,.4,1.4));Snd.sfx("vidrio",-7.,1.2,.05,fi)
			if o.mia and o.n!="senal":
				for b in M.E.values():
					if b.hp<=0. or b.intocable():continue
					var q:Vector2=b.p-o.p;var s:float=clampf(q.dot(o.d),8.,o.L);if q.distance_to(o.d*s)<15.+(18. if b.jefe else 0.):M.golpea(b,9.+int(M.est.cap)*2.2,(q-o.d*s).normalized()*5.,"bomba",M.yo);M.texto("¡FAROLAZO!",b.p+Vector2(0,-52),Color("ffe080"))
		if o.w>.02:o.w=-o.w*.24
		else:o.w=0.
func _vuela(o:Dictionary)->void:
	o.vz-=.19;o.z+=o.vz;o.gi+=o.w;o.b=Basis(o.ej,o.w)*o.b;var c:=Mapa.ce(o.p+o.v*2.);if M.map.c(c.x,c.y)==1 and not lib.has(c):o.v=-o.v*.3
	o.p+=o.v
	if o.z<=0.:
		o.z=0.
		if o.vz<-.9:o.vz=-o.vz*.32;o.v*=.6;Snd.sfx("chapa",-13.,1.2,.1,o.p);M.fx("polvo",o.p)
		else:
			o.v*=.8;o.vz=0.
			if absf(o.gi)>1.35:o.w=0. ## tumbado
			if o.v.length()<.1:o.r=true;if absf(o.gi)<1.2:o.b=Basis(o.ej,1.5-o.gi)*o.b
func _arregla()->void:
	for p in rot.keys():
		if M.n-int(rot[p].t)>10800 and p.distance_to(M.yo.p)>760.:
			for q in rot[p].l:lib.erase(q)
			apa.erase(Vector2i(p));rot.erase(p);gol.erase(p);M.vis.visk=Vector3i(-99,-99,0);V=V.filter(func(o):return o.p.distance_to(M.yo.p)<760.)
	for i in vid.keys():if M.n-int(vid[i].t)>10800 and vid[i].p.distance_to(M.yo.p)>760.:vid.erase(i)
func falta(p:Vector2)->bool:return rot.has(p) and not rot[p].k in["coche","naranjas"] ## ya no esta en su sitio
## ---------------------------------------------------------------- pintar
func luces(L:Array,no:float)->void:
	for o in V:if o.k=="cae" and o.n!="senal" and o.t<900 and no>.05 and (o.t<40 or sin(o.t*.9)*sin(o.t*.23)>.2):var q:Vector2=o.p+o.d*o.L*sin(o.a);L.append([q,54.,54.,Color(1,.74,.40),no*.8])
	for a in ala:if (M.n-a[1])%30<15:L.append([a[0],46.,46.,Color(1,.55,.1),.25+.5*no])
func dib(e:Lapiz)->void:
	var ce:Vector2=M.vis.ce
	for o in V:
		if o.p.distance_to(ce)>520.:continue
		if o.k=="cae":var ej:=Vector3(o.d.y,0,-o.d.x).normalized();e.obj_b(o.n,o.p,0.,Basis(ej,o.a)*Basis(Vector3.UP,o.y))
		else:e.obj_b(o.n,o.p,o.z+o.al*minf(1.,absf(sin(o.gi))),o.b)
	for a in ala:
		if (M.n-a[1])%30<15 and a[0].distance_to(ce)<520.:
			var u:=Vector2(cos(a[2]),-sin(a[2]));for s in[-1.,1.]:e.halo(a[0]+u*s*17.,10.,22.,Color(1,.6,.15,.7))
	for i in vid:
		var v:Dictionary=vid[i];if v.p.distance_to(ce)>520.:continue
		_mallas();e.obj_b(("roto_%d" if v.r else "raja_%d")%v.s,v.p+v.n*.9,v.y0*16.,Basis(Vector3.UP,atan2(v.n.x,v.n.y)).scaled_local(Vector3(v.w/1.7,(v.y1-v.y0)/2.4,1.)))
	_cach()
func _cach()->void:
	if mm==null:
		if K.is_empty():return
		mm=MultiMeshInstance3D.new();var u:=MultiMesh.new();u.transform_format=MultiMesh.TRANSFORM_3D;u.use_custom_data=true;var b:=BoxMesh.new();b.size=Vector3.ONE;u.mesh=b;u.instance_count=230;mm.multimesh=u;var t:=ShaderMaterial.new();t.shader=load("res://shaders/cacho3.gdshader");mm.material_override=t;M.vis.w3.add_child(mm)
	var n:=mini(230,K.size());mm.multimesh.visible_instance_count=n;if n==0:return
	var c0:Vector3=K[n-1][0]*.0625;mm.custom_aabb=AABB(c0-Vector3(40,2,40),Vector3(80,12,80))
	for i in n:var c:Array=K[i];var s:=minf(1.,c[6]/60.)*.0625;mm.multimesh.set_instance_transform(i,Transform3D(Basis.from_euler(c[2]).scaled_local(c[4]*s),c[0]*.0625));mm.multimesh.set_instance_custom_data(i,c[5])
static func _mallas()->void: ## el agujero con sus picos y las rajas
	if M3.PI_.has("roto_0"):return
	M3.hay("x")
	for s in 3:
		var r:=RandomNumberGenerator.new();r.seed=40+s;var B:=[];var g:=0.;var N:=13
		for i in N:g=TAU*i/N+r.randf_range(-.12,.12);var u:=r.randf_range(.50,.93) if i%2==0 else r.randf_range(.34,.66);B.append(Vector2(cos(g)*u*.82,1.2+sin(g)*u*1.14))
		for q in 2:
			var P:=PackedVector3Array();var C:=PackedFloat32Array();var T_:=func(a:Vector2,b:Vector2,c:Vector2,z:float,k:Color)->void:
				if (b-a).cross(c-a)>0.:var x:=b;b=c;c=x
				for v in[a,b,c]:P.append(Vector3(v.x,v.y,z));C.append_array([k.r*255.,k.g*255.,k.b*255.,210.])
			var c0:=Vector2(0,1.2)
			for i in N:
				var a:Vector2=B[i];var b:Vector2=B[(i+1)%N];var o:=(a-c0).normalized();var ou:=c0+o*Vector2(1.,1.3)*r.randf_range(.9,1.25);ou=ou.clamp(Vector2(-.83,.04),Vector2(.83,2.36))
				if q==0:T_.call(c0,a,b,.02,Color(.035,.04,.06));T_.call(a,b,a.lerp(c0,.10),.03,Color(.70,.86,.92))
				var w:=o.orthogonal()*.018;var ini:=a if q==0 else c0+o*.05;if i%2==0 or q==1:T_.call(ini-w,ini+w,ou,.03,Color(.80,.93,.97))
				if q==1 and i%2==0:var m_:=c0.lerp(a,.5);var m2:=c0.lerp(b,.62);var w2:=(m2-m_).orthogonal().normalized()*.013;T_.call(m_-w2,m_+w2,m2,.03,Color(.80,.93,.97))
			var Nn:=PackedVector3Array();Nn.resize(P.size());Nn.fill(Vector3(0,0,1));var A:=[];A.resize(Mesh.ARRAY_MAX);A[Mesh.ARRAY_VERTEX]=P;A[Mesh.ARRAY_NORMAL]=Nn;A[Mesh.ARRAY_CUSTOM0]=C
			var m:=ArrayMesh.new();m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A,[],{},Mesh.ARRAY_CUSTOM_RGBA_FLOAT<<Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT);m.surface_set_material(0,M3.mat("pieza"));var k_:=("roto_%d" if q==0 else "raja_%d")%s;M3.PI_[k_]=m;M3.IX[k_]=[0,0,0,0,0,0,0,0,0,2.4]
