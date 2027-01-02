class_name Vista extends Node2D
## Todo lo que se ve del mundo: camara, luz, sombras, clima y quien sale en cada cuadro.
## La escena es un mundo en volumen que se pinta en pixeles limpios y luego se amplia sin perder nitidez.
var M:Mundo;var vp:SubViewport;var lz:SubViewport;var pan:TextureRect;var V:=Vector2(640,360);var W:=Vector2(512,370);var R:=Vector2(320,180);var w3:Mundo3;var lap:Lapiz;var cl:Capa;var cli:Capa;var let:Capa;var pm:ShaderMaterial
var cf:=Vector2.ZERO;var ce:=Vector2.ZERO;var mira:=Vector2.ZERO;var tem:=0.;var zo:=1.;var zoq:=1.;var dia:=1.;var L:=[];var LL:=[];var visk:=Vector3i(-99,-99,0);var usn:=0;var n:=0;var rojo:=0.;var gris:=0.;var raro:=0.;var gra:GradientTexture2D;var viento:=.4;var ciu:=true;var qv:=Vector4.ZERO;var alz:=18.;var giro:=0.;var pica:=0.;var qk:=-1
var amb:=Vector3.ONE;var scol:=Vector3.ONE;var sene:=1.;var sdir:=Vector3(-.9,-.8,-.6);var noc:=0.;var lis:=false
class Capa extends Node2D:
	var f:Callable
	func _draw()->void:f.call(self)
func _capa(f:Callable,pa:Node,add:=false)->Capa:
	var c:=Capa.new();c.f=f
	if add:var m:=CanvasItemMaterial.new();m.blend_mode=CanvasItemMaterial.BLEND_MODE_ADD;c.material=m
	pa.add_child(c);return c
func _init(m:Mundo)->void:M=m
func _ready()->void:
	var g:=Gradient.new();g.offsets=PackedFloat32Array([0.,.18,.42,.7,1.]);g.colors=PackedColorArray([Color(1,1,1),Color(.84,.84,.84),Color(.50,.50,.50),Color(.20,.20,.20),Color(0,0,0)]);gra=GradientTexture2D.new();gra.gradient=g;gra.width=128;gra.height=128;gra.fill=GradientTexture2D.FILL_RADIAL;gra.fill_from=Vector2(.5,.5);gra.fill_to=Vector2(1.,.5)
	lz=SubViewport.new();lz.disable_3d=true;lz.size=Vector2i(256,256);lz.render_target_update_mode=SubViewport.UPDATE_ALWAYS;lz.canvas_item_default_texture_filter=Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_LINEAR;add_child(lz)
	var ne:=ColorRect.new();ne.color=Color.BLACK;ne.size=Vector2(256,256);lz.add_child(ne);cl=_capa(_luz,lz,true)
	vp=SubViewport.new();vp.own_world_3d=true;vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS;vp.canvas_item_default_texture_filter=Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_NEAREST;vp.handle_input_locally=false;vp.gui_disable_input=true;vp.positional_shadow_atlas_size=0;add_child(vp)
	w3=Mundo3.new();vp.add_child(w3);lap=Lapiz.new(w3);w3.add_child(lap);cli=_capa(_clima,vp)
	pan=TextureRect.new();pan.mouse_filter=Control.MOUSE_FILTER_IGNORE;pan.texture=vp.get_texture();pan.expand_mode=TextureRect.EXPAND_IGNORE_SIZE;pan.stretch_mode=TextureRect.STRETCH_SCALE;pm=ShaderMaterial.new();pm.shader=load("res://shaders/pantalla.gdshader");pm.set_shader_parameter("mundo",vp.get_texture());pan.material=pm;add_child(pan);pan.visible=false
	let=_capa(_dibuja,self);RenderingServer.global_shader_parameter_set("m_luz",lz.get_texture());get_viewport().size_changed.connect(mide);mide()
## ---------------------------------------------------------------- medidas y camara
var lupa:=0. ## solo para fotos de prueba y para el modo foto
func alto_()->float: ## unidades de mundo que caben de arriba abajo
	if lupa>0.:return lupa
	if M.map==null:return 18.
	if M.map.ciudad and M.jue and M.jue.on=="bus":return [23.,25.,28.][clampi(int(G.cfg.zoom),0,2)]
	if M.map.ciudad and M.jefe is Coloso:return [26.,28.,31.][clampi(int(G.cfg.zoom),0,2)]
	if M.map.ciudad:return [18.5,21.5,25.][clampi(int(G.cfg.zoom),0,2)]
	return 14.2 if M.map.id=="casas" else [15.,16.2,17.6][clampi(int(G.cfg.zoom),0,2)]
var pun:=0.;var pun_:=0.;var puq:=Vector2.ZERO;var puz:=.16;var pud:=60.
func asoma(q:Vector2,z:float,d:float)->void:pun=1.;puq=q;puz=z;pud=d
func mide()->void: ## pixeles enteros: la escena se amplia x2, x3, x4…
	R=get_viewport().get_visible_rect().size;if R.y<=0:return
	qk=int(G.cfg.cal);M3.calidad();var H:=float(get_window().size.y) if DisplayServer.get_name()!="headless" else 720.;var k:=maxi(1,roundi(H/[280.,350.,525.,1050.][clampi(qk,0,3)]));var v:=Vector2(ceilf(H/k*R.x/R.y),ceilf(H/k))
	if v.y<200. or v.y>1600.:v=Vector2(ceilf(360.*R.x/R.y),360.)
	V=v;if vp.size!=Vector2i(v):vp.size=Vector2i(v)
	pan.size=R;pan.position=Vector2.ZERO;w3.hierba([0,1,2][clampi(qk,0,2)]);w3.sun.shadow_enabled=qk>0 or true;RenderingServer.directional_shadow_atlas_set_size([1024,2048,3072,4096][clampi(qk,0,3)],true);RenderingServer.directional_soft_shadow_filter_set_quality([RenderingServer.SHADOW_QUALITY_SOFT_VERY_LOW,RenderingServer.SHADOW_QUALITY_SOFT_LOW,RenderingServer.SHADOW_QUALITY_SOFT_MEDIUM,RenderingServer.SHADOW_QUALITY_SOFT_HIGH][clampi(qk,0,3)]);w3.aire([0,0,2,3][clampi(qk,0,3)]);lz.size=Vector2i(1,1)*(256 if qk<2 else 512)
func a_pan(q:Vector2)->Vector2:return w3.cam.unproject_position(Lapiz.v3(q+Vector2(0,16),16.))*(R.y/V.y) ## del mundo a la pantalla
var gp:=0.;var ep:=Vector2.ZERO ## rumbo del mando: mientras lo sostienes no cambia porque la camara se asome
func a_paso(e:Vector2)->Vector2:
	if e.length()<.2 or n<gman+40:ep=Vector2.ZERO;gp=giro
	elif ep==Vector2.ZERO or absf(ep.angle_to(e))>.55:ep=e;gp=giro
	return e.rotated(-gp)
func a_mundo(e:Vector2)->Vector2:return e.rotated(-giro) ## de la cruceta al suelo: arriba es hacia el fondo de la imagen
func monta()->void: ## mapa nuevo
	mp=M.map;ciu=M.map.ciudad;visk=Vector3i(-99,-99,0);zo=1.;zoq=1.;gris=0.;gb=deg_to_rad(-27.)+gm if ciu else deg_to_rad(16.);giro=gb;pib=deg_to_rad(PIB if ciu else 55.);pica=pib;w3.giro=giro;w3.pica=pica;lap.limpia();vc_.clear();w3.monta(M.map);M.map.sucio=true
	var A:=M.map.id=="a";var s:=M3.mat("suelo");s.set_shader_parameter("ag1",Color("123a54") if not A else Color("1a0d44"));s.set_shader_parameter("ag2",Color("2a6478") if not A else Color("402684"));s.set_shader_parameter("ag3",Color("5c9c9c") if not A else Color("8a50c4"))
	for x in["hoja","hierba"]:M3.mat(x).set_shader_parameter("tin",Vector4(1,1,1,1) if not A else Vector4(.62,.72,1.35,1))
	s.set_shader_parameter("pared",Color(PAR.get(str(M.map.js.get("tema","")),"6b5c52")));cam(true);_am(true);w3.mira(Vector3(ce.x/16.,0,ce.y/16.));w3.trozos(true);lis=true
const PAR:={aljibe="5c7470",raices="5c4838",cueva="5c4a40",barco="6c4c30",fuerte="745c50",inundada="4c6c7c",espejo="5c3c70",sello="40386c",faro="6c5848"}
var yt:=0.;var gm:=0.;var gb:=0.;var pib:=.7;var cb:=Vector2.ZERO;var alb:=18.;var yv:=0.;var pw:=0. ## gm: lo que ha girado el jugador la camara; *b: camara normal, sin postal
func gira(d:float)->void:if ciu:gm=wrapf(gm+d,-PI,PI);gman=n;gv=0.;gob=INF
func recto()->void:gira(-gm) ## otra vez como al empezar
var avg:=0;var avn:=0;var gj:=INF
func presta()->void:gj=gm ## en los juegos de la calle la camara se coloca; al acabar, vuelve a donde la tenias
func vuelve()->void:
	if gj!=INF and int(G.cfg.gir)<2:gira(wrapf(gj-gm,-PI,PI))
	gj=INF
## ---- las casas no se mueven: es la camara la que se asoma. Mira la calle que viene y planea el giro entero antes de empezarlo:
## un rumbo por cada paso del camino, con lo que cuesta no ver al protagonista y lo que cuesta marear a quien mira
static var PIB:=54.;const RU:=24
static var PIM:=63.;static var AJ:Array[float]=[.36,.80,.026,.55,1.5,9.,.30,63.,54.,.8,6.] ## lo que cuesta girar un paso, velocidad, subida, ventaja parado, largo del paso, pasos, peso de alrededor, PIM, PIB
var gman:=-999;var urg:=0.;var lsig:=[];var gv:=0.;var gob:=INF;var nec:=0.;var vc_:={};var atr:=0.
static func _mal(t:float,t0:float,t1:float)->float:return 1. if t>t1 else .30*smoothstep(t0,t1,t)
func _tapa(q:Vector2,ex:=false)->PackedFloat32Array: ## cuanto tapan las casas desde cada rumbo a quien este aqui. Se calcula una vez por sitio
	var k:=Vector2i(int(q.x),int(q.y))
	var alt_:bool=yt>.3
	if not ex and not alt_ and vc_.has(k):return vc_[k]
	if vc_.size()>2600:vc_.clear()
	var o:=PackedFloat32Array();o.resize(RU);var c:=Vector2(k.x+.5,k.y+.5);if ex or alt_ or M.map.c(k.x,k.y)!=0:c=q
	var t0:=tan(deg_to_rad(PIB));var t1:=tan(deg_to_rad(PIM));for i in RU:
		var u:=Vector2(sin(i*TAU/RU),cos(i*TAU/RU));var p:=w3.pende(c,.5+yt,u)
		if ex and p<t1:var l:=Vector2(u.y,-u.x)*.45;p=maxf(p,maxf(w3.pende(c+l,.5+yt,u),w3.pende(c-l,.5+yt,u))) ## que se vea entero, no medio hombro detras de un mirador
		o[i]=_mal(p,t0,t1)
	if not ex and not alt_:vc_[k]=o
	return o
func _sigue_()->Array: ## por donde parece que va a seguir, doblando con la calle
	var q:=M.yo.p*.0625;var L:=[q];var d:=M.yo.vel_*60.*.0625
	if d.length()<.7 or yt>.3:return L
	d=d.normalized()
	for i in int(AJ[5]):
		var ok:=false
		for a in[0.,.4,-.4,.8,-.8,1.2,-1.2]:
			var s:=q+d.rotated(a)*AJ[4]
			if M.map.c(int(s.x),int(s.y))==0 and M.map.c(int((s.x+q.x)*.5),int((s.y+q.y)*.5))==0:d=d.rotated(a*.8);q=s;ok=true;break
		if not ok:break
		L.append(q)
	return L
func _planea(g:float)->float: ## a que rumbo conviene ir girando (INF: quieta)
	var L:=_sigue_();lsig=L;var u:=g/TAU*RU;var C:=PackedFloat32Array();C.resize(RU);var cr:=AJ[0];var V0:=_tapa(L[0],true);var Q:=[]
	for i in RU:C[i]=absf(wrapf(i-u,-RU*.5,RU*.5))*cr+V0[i]
	if L.size()==1: ## parado: solo si de verdad no se ve, y una vez
		var n0:=posmod(roundi(u),RU);var m:=V0[n0]-AJ[3];var b:=-1
		if V0[n0]<.9 and not w3.oculto(M.yo.p,yt):return INF
		m=maxf(m,.45)
		for i in RU:var c:=V0[i]+absf(wrapf(i-u,-RU*.5,RU*.5))*.05;if c<m:m=c;b=i
		return b*TAU/RU if b>=0 else INF
	for k in range(1,L.size()):
		var V:=_tapa(L[k]);var D:=PackedFloat32Array();D.resize(RU);var P:=PackedInt32Array();P.resize(RU);var w:=1. if k<4 else 1.-.1*(k-3)
		for i in RU:
			var b:=i;var c:=C[i]
			for s in[-1,1]:var j:=posmod(i+s,RU);if C[j]+cr*.5<c:c=C[j]+cr*.5;b=j
			D[i]=c+w*V[i]+AJ[6]*w*(V[posmod(i+1,RU)]+V[posmod(i-1,RU)])*.5;P[i]=b
		C=D;Q.append(P)
	var b:=0;for i in RU:if C[i]<C[b]:b=i
	for k in range(Q.size()-1,1,-1):b=Q[k][b]
	return INF if absf(wrapf(b-u,-RU*.5,RU*.5))<.62 and gob==INF else b*TAU/RU
func _asoma(ya:bool)->void:
	var g:=deg_to_rad(-27.)+gm
	if ya or n%4==0:
		var u:=Vector2(sin(giro),cos(giro));var q:=M.yo.p*.0625;var a:=M.yo.vel_*60.*.0625;var lim:=tan(deg_to_rad(PIM+lerpf(8.,21.,smoothstep(AJ[10],AJ[10]*2.+12.,atr))));nec=w3.pende(q,.5+yt,u)
		if a.length()>1.:for k in[.5,1.]:var t:=w3.pende(q+a.limit_length(4.)*k,.5+yt,u);if t<lim:nec=maxf(nec,t)
		urg=0.
		if gob!=INF and a.length()>1.: ## si al paso que va se va a tapar antes de que la camara llegue, que gire con mas ganas
			for k in range(1,mini(6,lsig.size())):
				if w3.pende(lsig[k],.5,u)>lim:urg=1.-.12*(k-1);break
	if int(G.cfg.gir)<2:gob=INF ## la camara no se mueve de su rumbo si no lo pide el jugador
	elif ya: ## al llegar a un sitio: la que mejor vea, cerca de la de siempre
		var V:=_tapa(M.yo.p*.0625,true);var m:=1e9
		for i in RU:var a:=i*TAU/RU;var c:=V[i]+.5*(V[posmod(i+1,RU)]+V[posmod(i-1,RU)])+.5*absf(angle_difference(g,a))/PI;if c<m:m=c;gob=a
		if V[posmod(roundi(g/TAU*RU),RU)]<.3:gob=INF
	elif n%8==0 and n>gman+150:gob=_planea(g)
	if n%8==0:atr=clampf(atr+(8. if w3.oculto(M.yo.p,yt) else -3.),0.,140.)
	if atr>=136. and n%30==0 and int(G.cfg.gir)<2 and n>gman+240 and G.bot==null and M.j and not M.quieto(): ## lleva un rato detras de una casa: que lata el boton de girar
		M.j.mando.pul[G.GIR]=40
		if avg<2 and n>avn:avg+=1;avn=n+3600;M.hud.aviso("Te tapa una casa: pulsa GIRAR.")
	if gob!=INF:
		var f:=angle_difference(g,gob)
		if ya:gm=wrapf(gm+f,-PI,PI);gob=INF;gv=0.
		else:
			var vm:=AJ[1]*(1.+AJ[9]*urg);gv=move_toward(gv,clampf(f*1.9,-vm,vm),.020*(1.+AJ[9]*urg));gm=wrapf(gm+gv/60.,-PI,PI)
			if absf(f)<.02 and absf(gv)<.05:gob=INF
	elif gv!=0.:gv=move_toward(gv,0.,.020);gm=wrapf(gm+gv/60.,-PI,PI)
	var pm:=PIM+13.*smoothstep(AJ[10],AJ[10]*2.+12.,atr) ## encajonado entre casas y sin verse un rato: entonces si, un poco mas desde arriba
	var pt:float=clampf(rad_to_deg(atan(nec))+3.,PIB,pm) if nec<tan(deg_to_rad(pm+8.)) else minf(PIB+8.,PIM)
	if M.jue and M.jue.li:pt=clampf(rad_to_deg(atan(nec))+2.,PIB-9.,PIB+7.) ## detras del autobus, mas tumbada: se ve la calle que viene
	pib=deg_to_rad(pt) if ya else lerpf(pib,deg_to_rad(pt),AJ[2]*(1.+.8*smoothstep(0.,40.,atr)) if deg_to_rad(pt)>pib else .012)
func cam(ya:=false)->void: ## un paso de camara
	if M.yo==null or M.map==null:return
	lap.mio=M.yo.h ## tu silueta, dorada; la de los amigos, celeste
	var at_:float=(M.yo.tej+(M.yo.z if M.yo.est in[Heroe.SUB,Heroe.SAL] else 0.))*.0625;yt=at_ if ya else lerpf(yt,at_,.075);if absf(yt-at_)<.01:yt=at_
	if M.map.ciudad and M.foco==null and M.foto.is_empty():_asoma(ya)
	var gq:=deg_to_rad(-27.)+gm if M.map.ciudad else deg_to_rad(16.);gb=gq if ya else lerp_angle(gb,gq,.14);giro=gb;pica=pib
	var yo:=M.yo;var q:=yo.p
	var a:=yo.vel_*(.34 if yo.corre or yo.est==Heroe.DON else .22)*60. if yo.est in[Heroe.LIB,Heroe.DON,Heroe.CAR] else Vector2.ZERO
	if yo.apu:a=yo.f*46.+yo.vel_*6.
	elif yo.pat:a=yo.vel_*17.
	mira=mira.lerp(a.limit_length(54. if not yo.pat else 86.),(.045 if not yo.apu else .075) if not ya else 1.);pat_*=.78
	if M.foco:q=M.foco[0]
	elif M.jefe is Coloso:q=q.lerp(M.jefe.p,.36)
	elif M.arena.size()>0:q=q.lerp(M.arena[0],.35)
	elif M.jefe and M.jefe.hp>0.:q=q.lerp(M.jefe.p,.30)
	elif M.jue and M.jue.li:q=q+mira*.55+(M.jue.li.p-q).limit_length(190.)*(.40 if M.jue.li.cae<=0 else .78)
	else:q+=mira
	if M.otro and M.foco==null and M.map.ciudad and M.otro.p.distance_to(yo.p)<W.y*.6:q=q.lerp(M.otro.p,.22)
	if M.sala!="" and M.map.js.salas.has(M.sala): ## la sala entera cabe en la pantalla: la camara apenas se mueve
		var o:Dictionary=M.map.js.salas[M.sala];var m:=Vector2(int(o.x)*16+160,int(o.y)*16+92);q=m+((q-m)*Vector2(.14,.16)).limit_length(20.)
	else:q=q.clamp(Vector2(120,90),Vector2(M.map.w*16-120,M.map.h*16-90))
	if M.j and M.j.dlg and M.j.dlg.act and M.j.dlg.L.size()>0:q+=Vector2(sin(giro),cos(giro))*alz*16.*.15 ## que el texto no tape a nadie
	if M.map.ciudad and M.foco==null:q-=Vector2(sin(gb),cos(gb))*alb*1.9 ## el protagonista, algo por debajo del centro: se ven mas fachadas
	if M.map.ciudad and M.foco==null and M.arena.is_empty() and not yo.pat: ## corriendo calle arriba no se queda en el borde de abajo, donde van los dialogos y los botones
		var u:=Vector2(sin(gb),cos(gb));var d:=(yo.p-q).dot(u)-alb*16.*.15/maxf(.4,sin(pib));if d>0.:q+=u*d
	if ya or cb.distance_to(q)>W.x*1.2:
		cb=q
		if not ya and M.map.ciudad and M.foto.is_empty() and M.foco==null:_asoma(true);gb=deg_to_rad(-27.)+gm;giro=gb
	else:cb=cb.lerp(q,.13 if M.map.ciudad else .15)
	zoq=(.86 if yo.pat and yo.mot>0 and absf(yo.gas)>2.6 else(1.22 if yo.sen and M.cans>40 else 1.)) if M.map.ciudad and G.bot==null else zoq;zo=lerpf(zo,zoq,.07 if not yo.pat and not yo.sen else .025) if absf(zo-zoq)>.002 else zoq;alb=alto_()/zo if ya else lerpf(alb,alto_()/zo,.12);ce=cb;alz=alb;yv=0.;pw=0.
	if pun>0.: ## golpe final: la camara se asoma un momento
		pun=maxf(0.,pun-1./pud);var k_:=smoothstep(0.,1.,minf((1.-pun)*5.,1.))*smoothstep(0.,1.,minf(pun*2.6,1.));pun_=k_;alz*=1.-puz*k_;ce=ce.lerp(puq,.45*k_)
	else:pun_=0.
	if not M.foto.is_empty():
		var f:Dictionary=M.foto;pw=smoothstep(0.,1.,minf(f.n/52.,(M.FT-f.n)/44.)) if int(G.cfg.gir)==2 or M.posa!=null else float(f.n>=16 and f.n<M.FT-16);var r_:=sin(f.n*.012)*.05;giro=lerp_angle(gb,f.g+r_,pw);pica=lerpf(pib,float(f.get("pi",.506)),pw);ce=cb.lerp(f.c,pw);alz=lerpf(alb,f.al,pw);yv=f.y*pw
	if M.foco==null:yv+=yt*(1.-pw)
	if M.cine and M.cine.on:M.cine.cam(self)
	w3.giro=giro;w3.pica=pica;w3.lej=pw;w3.calla=pw>.25
	W=Vector2(alz*R.x/maxf(1.,R.y),alz/sin(pica))*16.;cf=ce-W*.5
	if tem>0.:tem=maxf(0.,tem-.32)
	rojo=lerpf(rojo,0.,.06);raro=lerpf(raro,.0016 if M.map.id=="a" else 0.,.05);gris=lerpf(gris,.75 if yo.caido() else(.35 if M.lento_>0 and M.fin_<=0 else 0.),.08)
	if yo.hp<=2. and not yo.caido():rojo=maxf(rojo,.20+.12*sin(M.n*.11))
## ---------------------------------------------------------------- la hora y el tiempo: [hora, sol, fuerza, sombra, noche]
const HO:=[[0.,Vector3(.50,.62,1.),.30,Vector3(.050,.058,.150),1.],[5.,Vector3(.50,.62,1.),.30,Vector3(.055,.060,.155),1.],[6.4,Vector3(1.,.50,.34),.22,Vector3(.15,.13,.33),.55],[7.4,Vector3(1.,.60,.24),.95,Vector3(.21,.19,.46),.05],[9.2,Vector3(1.,.79,.36),1.05,Vector3(.23,.25,.58),0.],[13.,Vector3(1.,.84,.47),.99,Vector3(.25,.28,.60),0.],[16.8,Vector3(1.,.77,.30),1.10,Vector3(.23,.25,.62),0.],[18.8,Vector3(1.,.55,.14),1.12,Vector3(.21,.18,.52),.06],[20.,Vector3(1.,.36,.14),.55,Vector3(.16,.13,.40),.45],[21.3,Vector3(.50,.62,1.),.24,Vector3(.060,.062,.175),1.],[24.,Vector3(.50,.62,1.),.30,Vector3(.050,.058,.150),1.]]
static func hora(h:float)->Array:
	for i in range(1,HO.size()):
		if h<=HO[i][0]:var k:=smoothstep(0.,1.,(h-HO[i-1][0])/(HO[i][0]-HO[i-1][0]));return [HO[i-1][1].lerp(HO[i][1],k),lerpf(HO[i-1][2],HO[i][2],k),HO[i-1][3].lerp(HO[i][3],k),lerpf(HO[i-1][4],HO[i][4],k)]
	return HO[0].slice(1)
static func lin(c:Color)->Vector3:var q:=c.srgb_to_linear();return Vector3(q.r,q.g,q.b)
func _am(ya:=false)->void:
	var h:float=M.est.hora;var a:=Vector3.ONE;var s:=Vector3.ONE;var e:=0.;var no:=1.;var d:=Vector3(-.9,-.8,-.6)
	if M.apagon>0:a=Vector3(.012,.012,.030);e=0.
	elif M.map.ciudad:
		var H:=hora(h);s=H[0];e=H[1];a=H[2];no=H[3]
		if h>6.2 and h<20.4:var u:=clampf((h-6.2)/14.2,0.,1.);d=Vector3(lerpf(-.42,1.30,u),-(.50+.62*sin(u*PI)),-(.72+.10*sin(u*PI)))
		else:d=Vector3(.55,-1.,-.65)
		if M.map.id=="a":a=Vector3(.14,.10,.34).lerp(Vector3(.09,.13,.36),.5+.5*sin(M.n*.004));s=Vector3(.62,.46,1.);e=.62;d=Vector3(.8,-.8,-.55);no=1.
		var nu:=maxf(M.lluv,1. if M.est.fl.has("tormenta") else 0.)
		if nu>0.:var g:=(a.x+a.y+a.z)/3.;e*=1.-nu*.80;a=a.lerp(Vector3(g*.96,g*1.04,g*1.22)*(.95+.25*(1.-no)),nu*.8)
	elif M.map.id=="casas":a=Vector3(.155,.155,.275);s=Vector3(1.,.87,.66);e=.47;d=Vector3(-.75,-1.15,-.55);no=.8
	else:
		var c:=lin(Dat.LUZ.get(str(M.map.js.tema),Color.WHITE));var g:=(c.x+c.y+c.z)/3.+.01;c=c/g;a=Vector3(.098,.104,.190)*(Vector3.ONE*.72+c*.28);s=(c*.45+Vector3(.50,.55,.85));e=.27;d=Vector3(-.55,-1.3,-.45)
		if M.map.js.get("osc",0):a*=.30;e=.05
	if M.rayo>0:a=a.lerp(Vector3(1.1,1.2,1.6),M.rayo/10.)
	var k:=1. if ya else .06;if M.rayo>0:k=.7
	amb=amb.lerp(a,k);scol=scol.lerp(s,k);sene=lerpf(sene,e,k);noc=lerpf(noc,no,k);dia=1.-noc;sdir=sdir.lerp(d.normalized(),k)
func _process(_dt:float)->void:
	var ju:bool=M.map!=null and M.yo!=null and M.j.jugando;por=not ju and M.j.menu!=null and M.j.menu.abierto()
	var on:=ju and lis or por;pan.visible=on;vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS if on else SubViewport.UPDATE_DISABLED;lz.render_target_update_mode=vp.render_target_update_mode;let.visible=on;w3.sun.visible=on
	if not on:return
	if qk!=int(G.cfg.cal):mide()
	n+=1;if G.cfg.cala and n%60==0:_apura()
	var t:=Time.get_ticks_msec()/1000.;var P:=Vector3(0,-9,0);var moj:=0.
	if por:_portada(t);P=Vector3(ce.x/16.,1.,ce.y/16.);moj=.0
	else:
		if pdo:pdo=false;monta()
		mp=M.map;_am();P=Vector3(M.yo.p.x/16.,.85+M.yo.z/16.,M.yo.p.y/16.);moj=M.moja
	w3.env.background_color=Color(.03,.04,.10).lerp(Color(.60,.79,.90),dia).lerp(Color(.98,.60,.38),clampf(scol.x-scol.y-.30,0.,.5)*dia) if ciu and M.map and M.map.id=="r" or por else(Color(.16,.08,.30) if ciu else Color(.02,.02,.05))
	w3.alto=alz;w3.mira(Vector3((ce.x+pat_.x)/16.,yv,(ce.y+pat_.y)/16.));var te:=tem*.012*alz/18. if tem>.3 and G.cfg.shake else 0.;w3.cam.h_offset=sin(t*71.)*te;w3.cam.v_offset=cos(t*83.)*te
	w3.sol(sdir,Color(scol.x,scol.y,scol.z).linear_to_srgb(),sene);_globo("m_luzr",Vector4(ce.x/16.-36.,ce.y/16.-36.,1./72.,1./72.));_globo("m_amb",Vector4(amb.x,amb.y,amb.z,noc));w3.sun.light_angular_distance=0.;var so_:=sene*maxf(0.,-sdir.y)*dia if ciu else 0.;_globo("m_sol",Vector4(scol.x*so_,scol.y*so_,scol.z*so_,so_));M3.mat("aire").set_shader_parameter("den",(.030+.055*smoothstep(-.95,-.45,sdir.y)+.03*clampf(moj,0.,1.))*(dia*.85+.15) if ciu else 0.);for x_ in w3.air:x_.visible=ciu and sene>.05
	_globo("m_var",Vector4(fmod(t,3600.),moj,viento,0.));hoy=lerpf(hoy,1.6,.10)
	if not por and M.cine.on:hoy=clampf(alz*1.25,1.5,8.);P=Vector3(ce.x/16.,yv,ce.y/16.)
	_globo("m_hoyo",Vector4(P.x,P.y,P.z,hoy))
	_globo("m_cort",Vector4(0,0,1. if ciu and not por else 0.,0))
	var qs:=Vector4(0,0,-1,0)
	if not ciu and M.sala!="" and M.map.js.salas.has(M.sala):var u:Dictionary=M.map.js.salas[M.sala];qs=Vector4(int(u.x),int(u.y),20,12)
	qv=qs if qv.z<1. or qs.z<1. else qv.lerp(qs,.16);_globo("m_sala",qv)
	if ciu:for i in 2:var x=(M.com[i] if not por and M.com.size()>i else null);M3.mat("hierba").set_shader_parameter("pie%d"%(i+1),Vector4(x.p.x/16.,x.p.y/16.,1.,0.) if x else Vector4(0,0,-9,0))
	pm.set_shader_parameter("tam",V);pm.set_shader_parameter("cal",qk);pm.set_shader_parameter("rojo",clampf(rojo,0,1) if not por else 0.);pm.set_shader_parameter("raro",raro if qk>0 and not por else 0.);pm.set_shader_parameter("gris",gris if not por else 0.);pm.set_shader_parameter("bri",noc);pm.set_shader_parameter("dal",int(G.cfg.dal));pm.set_shader_parameter("noc",noc if ciu and not por else 0.);pm.set_shader_parameter("foc",pun_)
	if mp.sucio:mp.sucio=false;w3.cambia()
	w3.trozos();_visibles()
	if por:L=[];_farolas(noc);_luz_portada()
	else:_junta(Rect2(ce-Vector2(576,576),Vector2(1152,1152)))
	cl.queue_redraw();let.queue_redraw();cli.queue_redraw()
var pat_:=Vector2.ZERO;var manchado:=true;var hoy:=1.7;var len_:=0;var tu:=0;var lan:=0;var ldt:=0
func _apura()->void: ## si el movil no llega, baja solo un escalon de graficos (se puede fijar a mano en Ajustes)
	var t:=Time.get_ticks_msec();var d:=t-tu;tu=t
	if G.arg.size()>0 or n<300 or d>4000:len_=0;return
	len_=len_+1 if d>1400 else 0;ldt=d if len_<=1 else mini(ldt,d)
	if len_<5:return
	if lan>0 and ldt>lan*.92:G.cfg.cal=mini(2,int(G.cfg.cal)+1);G.cfg.cala=false;G.save();return ## bajar no ha servido: el tope es de la pantalla, no del juego
	if int(G.cfg.cal)>0:lan=ldt;G.cfg.cal=int(G.cfg.cal)-1;len_=-3;G.save()
static func _globo(k:String,v:Variant)->void:RenderingServer.global_shader_parameter_set(k,v)
## ---------------------------------------------------------------- la portada: los cinco al fuego, junto al puerto, de noche
var pof:=Vector2(0,-62);var por:=false;var pdo:=false;var mp:Mapa=null;static var PF:=Vector2(float(Guion.LU.fuego[0])*16.+8.,float(Guion.LU.fuego[1])*16.+8.)
func _portada(t:float)->void:
	if not pdo:
		pdo=true;mp=Mapa.de("r");ciu=true;visk=Vector3i(-99,-99,0);qv=Vector4(0,0,-1,0);lap.limpia();w3.monta(mp);ce=PF;cf=ce-W*.5;w3.trozos(true);tem=0.;lis=false
	giro=deg_to_rad(float(Guion.LU.fuego[2])+5.*sin(t*.07));pica=deg_to_rad(21.+1.5*sin(t*.05));w3.giro=giro;w3.pica=pica;yv=2.2;alz=15.5+.6*sin(t*.06);var q_:=Vector2(0,-62.) if M.j.menu.pag!="principal" else Vector2(-74.,-26.);pof=pof.lerp(q_,.05);ce=PF+a_mundo(pof);W=Vector2(alz*R.x/maxf(1.,R.y),alz/sin(pica))*16.
	var H:=hora(21.8);scol=H[0];sene=H[1]*1.15;amb=H[2]*1.1;noc=1.;dia=0.;sdir=Vector3(.62,-.9,-.55).normalized()
func _luz_portada()->void:
	var f:=sin(n*.21)*4.+sin(n*.37)*3.;L.append([PF,96.+f,96.+f,Color(1,.58,.24),1.25]);L.append([PF,210.,210.,Color(1,.55,.25),.35])
func _dib_portada(e:Lapiz)->void:
	e.obj("o_hoguera%d"%(int(n/7.)%4),PF,0.,.4,Color.WHITE,1.15);e.halo(PF,12.,64.,Color(1,.5,.2,.42+.06*sin(n*.2)))
	for i in 16:var h:=fposmod(n*.006+i*.0625,1.);e.mota(Lapiz.v3(PF+Vector2(sin(i*2.4+n*.02)*(4.+h*14.),cos(i*3.1+n*.013)*(4.+h*10.)),12.+h*62.),1.7*(1.-h*.7),Color(1,.62+.3*(1.-h),.25,1.-h*h),0,true)
	for i in 5:
		var a:=[2.75,3.75,4.75,5.65,.28][i] as float;var q:=PF+Vector2.from_angle(a)*Vector2(33.,30.);var h:String=Dat.HE[i];var d:=(PF-q).rotated(.10*sin(n*.011+i*2.))
		if not PA_.has(h):PA_[h]=Anim.new().de("p_"+h)
		var A:Anim=PA_[h];var fi:=posmod(n+i*410,2050)
		if fi<190:A.pon("fid",fi/22.,false,14.)
		else:A.pon("idl",n/21.+i*1.7,true,14.)
		A.ti.y=lerpf(A.ti.y,.55*sin(n*.006+i*1.9)*float(sin(n*.0023+i)>-.2),.05);e.cuerpo("p_"+h,q,0.,atan2(d.x,d.y),A);e.sombra(q,7.,.4)
var PA_:={}
func _cabe(d:Vector2,u:Vector2)->bool:var f:=d.dot(u);var z:=alz if not M.cine.on else 19.;return f>-z*14.-90. and absf(d.dot(Vector2(u.y,-u.x)))<z*(18.+f*.016)+120. ## entra en lo que ve la camara, con margen
var GUI_:=[]
func _visibles()->void: ## mobiliario y arboles de alrededor
	var k:=Vector3i(int(ce.x)>>6,int(ce.y)>>6,roundi(giro*7.) if ciu else 0)
	if k==visk and M.usado.size()==usn:return
	usn=M.usado.size();visk=k;LL=[];LN=[];var P:=[];var me:=(clampf(alz*29.,440.,720.) if not M.cine.on else 720.) if ciu else 440.;var g:=Rect2(ce-Vector2(me,me)-Vector2(sin(giro),cos(giro))*70.,Vector2(me,me)*2.);var uf:=Vector2(-sin(giro),-cos(giro))
	for y in range(int(g.position.y)>>7,(int(g.end.y)>>7)+1):
		for x in range(int(g.position.x)>>7,(int(g.end.x)>>7)+1):
			for a in mp.PZ.get(Vector2i(x,y),[]):if g.has_point(a[1]) and(por or not M.rom.falta(a[1])) and(a[0]!="moto" or por) and(not ciu or _cabe(a[1]-ce,uf)):P.append(a if a[0]!="moto" else["vespino",a[1],a[2]])
			if ciu:for a in Mundo3.vidrios().r.get(Vector2i(x,y),[]):if g.has_point(a[0]) and a[2]<5. and not(a[5] and mp.id=="a"):LN.append([a[0]+a[1]*13.,19.+a[3]*5.,Mundo3.vidrios().c[a[4]],.62 if a[4]%4!=3 else .34])
			if ciu:for a in Mundo3.vidrios().e.get(Vector2i(x,y),[]):if a[5]%2==0 and g.has_point(a[0]) and not(a[6] and mp.id=="a"):LN.append([a[0]+a[1]*15.,22.,Color(1.,.74,.44),.40])
			for a in mp.LA.get(Vector2i(x,y),[]):if por or not M.rom.apa.has(Vector2i(int(a[0]),int(a[1])+34)):LL.append([a[0],a[1],a[2],1. if por or M.map==null or M.map.id!="r" else float(Barrio.animo(M,Dat.REG[mp.re(int(a[0])>>4,int(a[1])>>4)]))])
	if ciu and not por: ## los matorrales que se siegan (y esconden cosas)
		var n_:="o_mata_a" if M.map.id=="a" else "o_mata";var a0:=Mapa.ce(ce)-Vector2i(20,19);var a1:=a0+Vector2i(39,35)
		for y in range(a0.y,a1.y+1):
			for x in range(a0.x,a1.x+1):
				if M.mata_en(x,y):P.append([n_,Vector2(x*16+8,y*16+10)])
	w3.piezas(P,mp.id=="a");if ciu and not por:w3.escalas(mp.escaleras(ce,me*1.25),M.azo)
	GUI_=Barrio.cuerdas(M,LL) if ciu and not por and M.map.id=="r" else []
## ---------------------------------------------------------------- luces: [posicion, radio x, radio y, color, fuerza]
func _junta(g:Rect2)->void:
	L=[];var osc:=noc;var no:=noc if ciu else 0.;var P_:=func(q:Vector2,rx:float,ry:float,c:Color,w:float):if w>.02 and g.has_point(q):L.append([q,rx,ry,c,w])
	var A:=M.map.id=="a"
	if ciu and no>.05 and M.apagon<=0:_farolas(no)
	if ciu:M.rom.luces(L,no)
	if M.yo and osc>.35:var f:bool=M.est.inv.has("farol");P_.call(M.yo.p,(124. if f else 78.),(124. if f else 78.),Color(1,.82,.58),(osc-.2)*(1.05 if f else .75))
	if osc>.35:for o_ in M.ots:P_.call(o_.p,86.,86.,Color(1,.84,.6),osc*.8)
	if A and ciu: ## en la otra Melilla los vivos llevan luz calida: se ven de un vistazo
		for h in M.jugs()+M.com:P_.call(h.p,46.,46.,Color(1,.72,.42),.36 if h.mod!=1 else .12)
		for x in M.N:P_.call(x.p,34.,34.,Color(1,.72,.42),.30)
		for x in M.E.values():P_.call(x.p,36.,36.,Color(1,.40,.50),.40)
	for x in M.P:
		if x.t in["fuego","llamita","llama","petardo","bomba"]:P_.call(x.p,48.,48.,Color(1,.55,.22),.8 if x.t!="llama" else .22)
		elif x.t in["orbe","orbev","chispazo"]:P_.call(x.p+Vector2(0,8),44.,44.,Color(.60,.45,1.),.8)
		elif x.t=="rayo" and x.k>=x.vida:P_.call(x.p+x.v*.5,150.,130.,Color(1,.9,.7),.8)
	var fk_:=0.;for x in M.X:if x is Efe and x.lu>0.:fk_+=x.lw()
	fk_=1.35/maxf(1.35,fk_)*lerpf(.55,1.,noc) ## muchos golpes a la vez no dejan la pantalla en blanco
	for x in M.X:
		if x is Efe and x.lu>0. and(x.t!="fogon" or x.k<4):P_.call(x.p+Vector2(0,x.y0),x.lu,x.lu,x.lc,x.lw()*minf(1.,fk_))
	for x in M.C:
		if M.sala!="" and x.sala!=M.sala and x.sala!="":continue
		match x.t:
			"antorcha":if x.s==1:P_.call(x.p,108.+sin(n*.21+x.c.x)*5.,108.+sin(n*.17+x.c.y)*5.,Color(1,.62,.28),1.05)
			"portal":P_.call(x.p,58.,58.,Color(.45,.8,1.),.8)
			"cristal":P_.call(x.p,56. if x.s==1 else 24.,56. if x.s==1 else 24.,Color(.45,1.,.95),.8)
			"cofre":if x.s==0:P_.call(x.p,32.,32.,Color(1,.85,.5),.35)
			"casa":var ab_:float=1.-.8*float(x.per);P_.call(x.p+Vector2(0,8),58.,48.,Color(1,.74,.42),(.20+no*.85)*ab_)
			"banco":P_.call(x.p,80.+sin(n*.2)*4,80.,Color(1,.6,.28),.30+osc*.85)
			"entrada":P_.call(x.p,46.,40.,Color(.6,.7,1.),.25+osc*.45)
			"tienda":P_.call(x.p,60.,52.,Color(1,.8,.5),.15+no*.75)
	if not ciu:
		for l in M.map.js.get("luces",[]):P_.call(Vector2(l[0],l[1]+14),92.+sin(n*.19+l[0])*4,92.,Color(1,.64,.32) if l[2]<3 else(Color(.4,.8,1.) if l[2]==3 else Color(.8,.4,1.)),.85)
	for b in M.E.values():
		if b.t in["farolillo","candil","medusa","ojo","fantasma","sombra","gremial"]:P_.call(b.p,46.,46.,Color(1,.65,.3) if b.t in["farolillo","candil"] else Color(.6,.55,1.),.55*b.alfa)
		elif b is Coloso:b.luces(L)
		elif b.jefe and b is Jefe:P_.call(b.p,120.,110.,Color(.95,.75,.7),.35)
	for x in M.vida:if x.t=="coche" and no>.2:P_.call(x.p+x.f*58,62.,62.,Color(1,.92,.7),no*.9)
	if L.size()>72:L.resize(72)
var LN:=[] ## rotulos y escaparates encendidos
func _farolas(no:float)->void:
	var A:=mp.id=="a";var g:=Rect2(ce-Vector2(576,576),Vector2(1152,1152))
	var nl:=smoothstep(.45,.75,no)*(.35 if A else 1.);if nl>.02:for l in LN:if g.has_point(l[0]):L.append([l[0],l[1],l[1],l[2],l[3]*nl*(1. if fmod(l[0].x*.37+l[0].y*.11,7.)>.5 or sin(n*.9+l[0].x)*sin(n*.13+l[0].y)<.3 else .25)])
	for l in LL:
		var q:=Vector2(l[0],l[1])
		if not g.has_point(q):continue
		var an:float=l[3];var fa_:=1.+.16*an if an>0. or A else(1. if int(l[0]+l[1])%3!=0 else(.25 if sin(n*.37+l[0])*sin(n*.083+l[1])>.25 else .8)) ## barrio a oscuras: farolas que parpadean
		if l[2]==2:L.append([q+Vector2(0,34),98.+10.*an,98.+10.*an,Color(1,.74,.40) if not A else Color(.20,.70,.80),no*1.15*fa_])
		else:L.append([q+Vector2(0,10),46.,40.,Color(1,.78,.48) if not A else Color(.9,.4,1.),no*.66])
func _halos(e:Lapiz,no:float)->void:
	var co:=Color(1,.62,.26) if mp.id=="r" else Color(.3,.85,1.)
	for l in LL:if l[2]==2:e.halo(Vector2(l[0],l[1]+34),44.,26.+sin(n*.05+l[0]),Color(co.r,co.g,co.b,.42*no))
func _luz(c:CanvasItem)->void:
	if not por and lis and M.map and M.yo:_linternas(c)
	var o:=ce-Vector2(576,576);var k:=lz.size.x/1152.
	for l in L:c.draw_texture_rect(gra,Rect2((l[0]-o-Vector2(l[1],l[2]))*k,Vector2(l[1],l[2])*2.*k),false,Color(l[3].r*l[4]*.72,l[3].g*l[4]*.72,l[3].b*l[4]*.72))
func _linternas(c:CanvasItem)->void: ## de noche, cada uno alumbra lo que mira; los cuerpos y las paredes cortan el haz
	if noc<.3 or M.apagon>0 and false:return
	var LI:=[[M.yo,1.]]
	for o_ in M.ots:LI.append([o_,.9])
	var g_:=M.yo;if g_.pat and g_.mot>0:for x in M.com:if x.mot==1:LI.append([x,.55])
	for x in LI:
		var h:Heroe=x[0]
		if h.caido() or h.est==Heroe.FUE or h.agua or h.sen:continue
		if h.pat and h.mot>0:_haz(c,h.p+Vector2(sin(h.der),cos(h.der))*12.,h.der,.36,230.,Color(1,.90,.66),noc*(.85 if M.jue==null or M.jue.li==null else .32)*x[1],h)
		else:_haz(c,h.p,h.yaw+h.A.ti.x+h.A.ti.y*.35,.40,176. if ciu else 140.,Color(1,.93,.76),(noc-.25)*(.95 if ciu else .55)*x[1],h)
const NR:=30
func _haz(c:CanvasItem,q:Vector2,yaw:float,ab:float,L:float,co:Color,w:float,due:Heroe)->void:
	var o:=ce-Vector2(576,576);var k:=lz.size.x/1152.;var S:=[]
	for A in [M.E.values(),M.N]:for x in A:if x.p.distance_squared_to(q)<L*L and x.p.distance_to(q)>10.:S.append(x.p-q)
	var P:=PackedVector2Array();var D:=PackedFloat32Array();var a0:=Vector2(sin(yaw),cos(yaw)).angle()
	for i in NR+1:
		var a:=a0+lerpf(-ab,ab,float(i)/NR);var d:=Vector2.from_angle(a);var r:=12.
		while r<L:
			r+=9.;var e:=Mapa.ce(q+d*r)
			if M.map.c(e.x,e.y)==1 and(not ciu or M.map.te(e.x,e.y)==8):r+=5.;break
		for s in S:
			var t:float=s.dot(d);if t>8. and t<r and absf(s.dot(d.orthogonal()))<5.5:r=t+5.
		P.append(q+d*minf(r,L));D.append(minf(r,L))
	var V_:=(q-o)*k
	for i in NR:
		var bi:=1.-absf((i+.5)/NR*2.-1.);var f_:=w*smoothstep(0.,.45,bi);var c0:=Color(co.r*f_*.62,co.g*f_*.62,co.b*f_*.62);var c1:=func(l:float)->Color:var z:=1.-l/L;z=z*z*.9+z*.25;return Color(c0.r*z,c0.g*z,c0.b*z)
		var m0:=minf(D[i],D[i+1]);var mi_:=m0*.5;var u0:=(P[i]-q)/maxf(1.,D[i]);var u1:=(P[i+1]-q)/maxf(1.,D[i+1]);var A0:=(q+u0*mi_-o)*k;var A1:=(q+u1*mi_-o)*k
		c.draw_primitive(PackedVector2Array([V_,A0,A1]),PackedColorArray([c0,c1.call(mi_),c1.call(mi_)]),PackedVector2Array())
		c.draw_primitive(PackedVector2Array([A0,(P[i]-o)*k,(P[i+1]-o)*k,A1]),PackedColorArray([c1.call(mi_),c1.call(D[i]),c1.call(D[i+1]),c1.call(mi_)]),PackedVector2Array())
## ---------------------------------------------------------------- un cuadro entero: se ejecuta al pintar la capa de letras
func _dibuja(c:CanvasItem)->void:
	if por:M3.LU=.5;lap.empieza(c,Vector2.ONE*R.y/V.y);_dib_portada(lap);_halos(lap,1.);lap.acaba();return
	if M.map==null or M.yo==null or not lis:return
	var e:=lap;M3.LU=(amb.x+amb.y+amb.z)/3.+sene*.45;e.empieza(c,Vector2.ONE*R.y/V.y);var g:=Rect2(ce-W*.5-Vector2(110,90),W+Vector2(220,230));var no:=noc if ciu else 0.
	for q in M.map.par:if M.map.par[q]=="puente" and g.has_point(Vector2(q*16)):e.obj("o_puente",Vector2(q.x*16+8,q.y*16+8))
	for h in M.hielo:if M.hielo[h]-M.n>90 or M.n%10<6:e.obj("o_hielo",Vector2(h.x*16+8,h.y*16+8))
	for x in M.hue:var P:=Lapiz.v3(x[0],.5);e.cinta(P,P+Vector3(.14,0,.03),1.6,Color(.05,.03,.08,.4*x[1]/240.))
	if M.cine.on:
		for A in[M.C,M.X,M.N.filter(func(x):return not M.cine.D.values().any(func(d):return d.fig=="p_"+x.sp or d.p.distance_to(x.p)<14.)),M.vida.filter(func(x):return x.p.distance_to(M.cine.cen)>90.)]:for x in A:if x and g.has_point(x.p):x.dib(e)
		M.cine.dib(e)
	else:
		for A in[M.C,M.E.values(),M.P,M.X,M.N]+([[M.posa],M.vida.filter(func(x):return x.p.distance_to(M.posa.c)>110.)] if M.posa!=null else [M.com,M.jugs().filter(func(h):return not h.lejos),M.vida]): ## para la foto, fuera pajaros y coches de delante
			for x in A:
				if x is Fotos:x.dib(e)
				elif x and(g.has_point(x.p) or x.t in["rayo","onda"]):Lapiz.bas=x.tej;x.dib(e)
		Lapiz.bas=0.
	if manchado:manchado=false;w3.manchas(M.man)
	for m_ in M.motos:if g.has_point(m_[0]):e.obj(M.vespino(),m_[0],0.,m_[1],Color.WHITE,1.,0.,.13);e.sombra(m_[0],11.,.4)
	if M.arena.size()>0:var nk:=maxi(48,int(M.arena[1]*.3));for k in nk:var q:Vector2=M.arena[0]+Vector2.from_angle(TAU*k/nk+M.n*.004)*M.arena[1];e.halo(q,7.+2.*sin(M.n*.08+k),7.,Color(.7,.4,1.,.9));e.mota(Lapiz.v3(q,7.+2.*sin(M.n*.08+k)),2.6,Color(.95,.85,1.),1)
	if M.cerrada!="" and M.map.js.salas.has(M.cerrada):
		var o:Dictionary=M.map.js.salas[M.cerrada]
		for k in 2:for q in[Vector2(int(o.x)+9+k,int(o.y)+1),Vector2(int(o.x)+9+k,int(o.y)+10)]:if M.map.c(int(q.x),int(q.y))==0:e.obj("o_pinchos1",q*16+Vector2(8,8))
	if ciu and no>.05 and M.apagon<=0:_halos(e,no)
	if GUI_.size()>0:Barrio.pinta(e,GUI_,no if M.apagon<=0 else 0.,n,viento)
	if not ciu:
		for l in M.map.js.get("luces",[]):
			var q:=Vector2(l[0],l[1]-2);if not g.has_point(q) or M.sala!="" and M.sala_de(q+Vector2(0,16))!=M.sala:continue
			var co:=(Color(1,.5,.2) if l[2]<3 else(Color(.3,.7,1.) if l[2]==3 else Color(.7,.3,1.)));e.obj("o_antorcha%d"%(int(n/6.+l[0])%4),q+Vector2(0,8),12.,0.,Color.WHITE,.8);e.halo(q+Vector2(0,10),34.,26.,Color(co.r,co.g,co.b,.40+.06*sin(n*.27+l[0])))
	if ciu and not por:M.rom.dib(e)
	if ciu and not por and not M.cine.on and M.posa==null:M.azo.dib(e)
	if M.fiesta:M.fiesta.dib(e)
	if M.jue and not M.cine.on:M.jue.dib(e)
	_motas(e);if not M.cine.on and M.posa==null:Guion.flecha(M,e)
	e.acaba()
func _motas(e:Lapiz)->void: ## hojas, polvo, luciernagas y salpicaduras, pegadas al mundo
	if not ciu:return
	var t:=M.n;var ll:=maxf(M.lluv,1. if M.est.fl.has("tormenta") else 0.);var z:String=M.zona_n;var S:=W+Vector2(80,80);var o:=ce-S*.5
	var P_:=func(x:float,y:float)->Vector2:return o+Vector2(fposmod(x-o.x,S.x),fposmod(y-o.y,S.y))
	if M.map.id=="a":
		for i in 40:var q:Vector2=P_.call(i*71.3+sin(t*.01+i)*18.,i*37.7-t*.12);e.mota(Lapiz.v3(q,4.+fposmod(i*13.+t*.16,50.)),1.4+i%2,Color(.45,1.,.92,.5+.45*sin(t*.05+i)),0,true)
		return
	if ll>.1:for i in int(34*ll):var h:=fposmod(t*.05+i*.37,1.);var q:Vector2=P_.call(i*97.3+floorf(t*.05+i*.37)*61.7,i*53.9+floorf(t*.05+i*.37)*37.1);e.aro(q,.6,1.+h*4.,1.,Color(.75,.85,1.,.5*(1.-h)*ll),false,0.,TAU,8)
	if z in["parque","real","centro"] and ll<.3 and noc<.6:
		for i in(16 if z=="parque" else 6):var q:Vector2=P_.call(i*61.3+t*(.4+viento),i*43.7+t*.22+sin(t*.03+i)*12.);var P:=Lapiz.v3(q,6.+14.*absf(sin(t*.021+i*1.7)));e.mota(P,2.4 if (t/7+i)%4<2 else 1.5,[Color("8ca03c"),Color("c8963c"),Color("7c9044")][i%3])
	if noc>.6 and z in["parque","fuertes","acantilados","rio","cabrerizas"] and ll<.3:
		for i in 16:var q:Vector2=P_.call(i*83.+sin(t*.013+i*2.)*34.,i*59.+cos(t*.017+i)*26.);var a:=maxf(0.,sin(t*.04+i*1.7));e.mota(Lapiz.v3(q,9.+4.*sin(t*.02+i)),1.5,Color(.85,1,.4,a),0,true);e.halo(q,9.,5.,Color(.7,1.,.3,a*.5))
	if M.levante>.05: ## dia de levante: arena, hojas y algun papel, todo hacia poniente
		for i in int(84*M.levante):
			var v:=2.6+(i%5)*.5;var q:Vector2=P_.call(i*89.-t*v,i*47.+t*.35+sin(t*.03+i)*16.);var z_:=3.+(i*7)%44;var P:=Lapiz.v3(q,z_+6.*sin(t*.05+i*1.3))
			if i%11==0:e.mota(P,4.6,Color(.96,.95,.90,.9))
			elif i%4==0:e.mota(P,2.6,[Color("8ca03c"),Color("a87838"),Color("7c9044")][i%3])
			else:e.cinta(P,P+Vector3(.55,0.,-.07)*(.9+M.levante),1.7,Color(1.,.90,.70,.62*M.levante),false,Color(1.,.88,.62,0.))
	if z in["cabrerizas","fuertes","acantilados","rastro"] and ll<.2 and noc<.6: ## polvo de levante
		for i in 18:var q:Vector2=P_.call(i*77.+t*(.9+viento*1.5),i*41.+sin(t*.02+i)*9.);e.mota(Lapiz.v3(q,3.+i%5*3.),1.4,Color(1,.86,.58,.45))
func _clima(c:CanvasItem)->void: ## la lluvia cae en la pantalla, en los mismos pixeles que la escena
	if M.map==null or not ciu or por:return
	var ll:=maxf(M.lluv,1. if M.est.fl.has("tormenta") else 0.);if ll<.02:return
	var t:=M.n;var q:=Lapiz.v3(ce);var s:=Vector2(q.x*cos(giro)-q.z*sin(giro),q.x*sin(giro)+q.z*cos(giro))*V.y/alz
	for i in int((96. if qk>0 else 46.)*ll*V.x/640.):
		var pr:=.8+(i%3)*.22;var x:=fposmod(i*97.31-t*2.2*pr-s.x*pr,V.x+40.)-10.;var y:=fposmod(i*53.77+t*12.5*pr-s.y*pr,V.y+40.)-20.;c.draw_line(Vector2(x,y),Vector2(x-2.*pr,y+13.*pr),Color(.78,.86,1.,.22+.16*pr*ll),1.)
