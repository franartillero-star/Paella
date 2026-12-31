class_name Vista extends Node2D
## Todo lo que se ve del mundo: camara, luz, sombras, clima y orden de dibujo.
## El mundo se pinta en pixeles limpios en su propia pantalla y luego se amplia sin perder nitidez.
var M:Mundo;var vp:SubViewport;var lz:SubViewport;var pan:TextureRect;var V:=Vector2(568,320);var R:=Vector2(320,180);var su:Capa;var pis:Capa;var som:Capa;var lay:Capa;var al:Capa;var bri:Capa;var cli:Capa;var amb:ColorRect;var cl:Capa;var mus:=[];var pm:ShaderMaterial;var am:ShaderMaterial
var cf:=Vector2.ZERO;var mira:=Vector2.ZERO;var tem:=0.;var zo:=1.;var zoq:=1.;var sol:=Vector2(.8,.35);var ksol:=0.;var dia:=1.;var amc:=Color.WHITE;var L:=[];var LL:=[];var vis:=[];var visk:=Vector2i(-99,-99);var usn:=0;var tr:=[];var pal_:=[];var n:=0;var rojo:=0.;var gris:=0.;var raro:=0.;var gra:GradientTexture2D;var lin:=0;var viento:=.4;var ciu:=true;var aves:=[];var qv:=Vector4.ZERO
class Capa extends Node2D:
	var f:Callable
	func _draw()->void:f.call(self)
func _capa(f:Callable,pa:Node,sh:="",mez:=-1)->Capa:
	var c:=Capa.new();c.f=f
	if sh!="":var m:=ShaderMaterial.new();m.shader=load("res://shaders/%s.gdshader"%sh);c.material=m;mus.append(m)
	elif mez>=0:var m:=CanvasItemMaterial.new();m.blend_mode=mez;c.material=m
	pa.add_child(c);return c
func _sv()->SubViewport:
	var s:=SubViewport.new();s.disable_3d=true;s.render_target_update_mode=SubViewport.UPDATE_ALWAYS;s.canvas_item_default_texture_filter=Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_NEAREST;s.snap_2d_transforms_to_pixel=false;s.handle_input_locally=false;s.gui_disable_input=true;add_child(s);return s
func _init(m:Mundo)->void:M=m
func _ready()->void:
	var g:=Gradient.new();g.offsets=PackedFloat32Array([0.,.18,.42,.7,1.]);g.colors=PackedColorArray([Color(1,1,1),Color(.82,.82,.82),Color(.42,.42,.42),Color(.12,.12,.12),Color(0,0,0)]);gra=GradientTexture2D.new();gra.gradient=g;gra.width=128;gra.height=128;gra.fill=GradientTexture2D.FILL_RADIAL;gra.fill_from=Vector2(.5,.5);gra.fill_to=Vector2(1.,.5)
	lz=_sv();lz.canvas_item_default_texture_filter=Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_LINEAR;amb=ColorRect.new();lz.add_child(amb);cl=_capa(_luz,lz,"",CanvasItemMaterial.BLEND_MODE_ADD)
	vp=_sv();vp.render_target_clear_mode=SubViewport.CLEAR_MODE_ALWAYS
	su=_capa(_suelo,vp,"ciudad");pis=_capa(_piso,vp,"actor");som=_capa(_sombras,vp,"sombra");lay=_capa(_dibuja,vp,"actor");al=_capa(_alto,vp,"ciudad");bri=_capa(_brillo,vp,"",CanvasItemMaterial.BLEND_MODE_ADD);cli=_capa(_clima,vp)
	(al.material as ShaderMaterial).set_shader_parameter("arr",true)
	pan=TextureRect.new();pan.mouse_filter=Control.MOUSE_FILTER_IGNORE;pan.texture=vp.get_texture();pan.expand_mode=TextureRect.EXPAND_IGNORE_SIZE;pan.stretch_mode=TextureRect.STRETCH_SCALE;pm=ShaderMaterial.new();pm.shader=load("res://shaders/pantalla.gdshader");pm.set_shader_parameter("mundo",vp.get_texture());pan.material=pm;add_child(pan);pan.visible=false
	var nu:Texture2D=G.tex("nubes")
	for x in mus:x.set_shader_parameter("luz",lz.get_texture());x.set_shader_parameter("nub",nu)
	get_viewport().size_changed.connect(mide);mide()
## ---------------------------------------------------------------- medidas y camara
func lineas()->int:
	if M.map==null:return 320
	if M.map.ciudad:return [272,324,380][clampi(int(G.cfg.zoom),0,2)]
	return 214 if M.map.id=="casas" else [214,236,262][clampi(int(G.cfg.zoom),0,2)]
func mide()->void:
	R=get_viewport().get_visible_rect().size;if R.y<=0:return
	lin=lineas();var v:=Vector2(ceilf(R.x*lin/R.y),lin);if v.x>900.:v=(v*900./v.x).ceil()
	V=v;var s:=Vector2i(V)+Vector2i(2,2);if vp.size!=s:vp.size=s;lz.size=Vector2i(s/4)+Vector2i(1,1);visk=Vector2i(-99,-99)
	pan.size=R;pan.position=Vector2.ZERO
func a_pan(q:Vector2)->Vector2:return ((q-cf-V*.5)*zo+V*.5)*R.y/V.y ## del mundo a la pantalla
func monta()->void: ## mapa nuevo
	ciu=M.map.ciudad;mide();visk=Vector2i(-99,-99);aves=[];zo=1.;zoq=1.;gris=0.
	for c in[su,al]:c.material.set_shader_parameter("alt",M.map.alt);c.material.set_shader_parameter("tam_m",Vector2(M.map.w,M.map.h)*16.)
	var A:=M.map.id=="a"
	for x in mus:
		if x.shader.resource_path.contains("actor") or x.shader.resource_path.contains("sombra"):continue
		for c in[["a1",Color("123f78") if not A else Color("180c40")],["a2",Color("1c74a6") if not A else Color("3c2080")],["a3",Color("4eb6cc") if not A else Color("8c48c8")],["a4",Color("dcfaf8") if not A else Color("e4b8ff")]]:x.set_shader_parameter(c[0],Vector3(c[1].r,c[1].g,c[1].b))
	cam(true);_am(true);tr=M.map.trozos(Rect2(cf,V),true);su.queue_redraw();al.queue_redraw()
func cam(ya:=false)->void: ## un paso de camara
	if M.yo==null or M.map==null:return
	if lineas()!=lin:mide()
	var yo:=M.yo;var q:=yo.p+Vector2(0,-14)
	var a:=yo.vel_*(.34 if yo.corre or yo.est==Heroe.DON else .22)*60. if yo.est in[Heroe.LIB,Heroe.DON,Heroe.CAR] else Vector2.ZERO;mira=mira.lerp(a.limit_length(V.y*.16),.045 if not ya else 1.)
	if M.foco:q=M.foco[0]
	elif M.arena.size()>0:q=q.lerp(M.arena[0],.35)
	elif M.jefe and M.jefe.hp>0.:q=q.lerp(M.jefe.p,.30)
	else:q+=mira
	if M.otro and M.foco==null and M.map.ciudad and M.otro.p.distance_to(yo.p)<V.y*.6:q=q.lerp(M.otro.p,.22)
	var r:=Rect2(Vector2.ZERO,Vector2(M.map.w*16,M.map.h*16));var m:=q-V*.5
	if M.sala!="" and M.map.js.salas.has(M.sala):var o:Dictionary=M.map.js.salas[M.sala];r=Rect2(int(o.x)*16,int(o.y)*16,320,192)
	for i in 2:
		if r.size[i]<=V[i]:m[i]=r.position[i]-(V[i]-r.size[i])*.5
		else:m[i]=clampf(m[i],r.position[i],r.end[i]-V[i])
	if M.j and M.j.dlg and M.j.dlg.act and M.j.dlg.L.size()>0:m.y=maxf(m.y,q.y+14.-V.y*.56) ## que el texto no tape a nadie
	if ya or cf.distance_to(m)>V.x*1.2:cf=m
	else:cf=cf.lerp(m,.13 if M.map.ciudad else .15)
	zo=lerpf(zo,zoq,.07) if absf(zo-zoq)>.002 else zoq
	if tem>0.:tem=maxf(0.,tem-.32)
	rojo=lerpf(rojo,0.,.06);raro=lerpf(raro,.0016 if M.map.id=="a" else 0.,.05);gris=lerpf(gris,.75 if yo.caido() else(.35 if M.lento_>0 else 0.),.08)
	if yo.hp<=2. and not yo.caido():rojo=maxf(rojo,.20+.12*sin(M.n*.11))
## ---------------------------------------------------------------- la hora y el tiempo
const HO:=[[0.,Color(.30,.36,.70)],[4.8,Color(.32,.37,.70)],[6.2,Color(.70,.56,.72)],[7.2,Color(1.08,.84,.70)],[8.8,Color(1.05,1.,.93)],[13.,Color(1.05,1.05,1.02)],[16.8,Color(1.08,1.,.88)],[18.8,Color(1.16,.84,.60)],[20.,Color(.96,.66,.66)],[21.2,Color(.44,.43,.76)],[24.,Color(.30,.36,.70)]]
static func hora_col(h:float)->Color:
	for i in range(1,HO.size()):
		if h<=HO[i][0]:return HO[i-1][1].lerp(HO[i][1],smoothstep(0.,1.,(h-HO[i-1][0])/(HO[i][0]-HO[i-1][0])))
	return HO[0][1]
func _am(ya:=false)->void:
	var h:float=M.est.hora;var c:=Color.WHITE;var ks:=0.;var di:=1.
	if M.apagon>0:c=Color(.12,.11,.26);di=0.
	elif M.map.ciudad:
		var a:=clampf((h-6.4)/13.8,0.,1.);var sube:=clampf(minf(a,1.-a)*7.,0.,1.);var nu:=maxf(M.lluv,1. if M.est.fl.has("tormenta") else 0.)
		c=hora_col(h);di=clampf((c.r-.44)/.5,0.,1.)
		if h>6.4 and h<20.2:sol=Vector2(lerpf(-1.25,1.35,a),.30+.20*sin(a*PI));ks=.92*sube
		else:sol=Vector2(.62,.42);ks=.34
		if M.map.id=="a":c=Color(.92,.80,1.0).lerp(Color(.80,.86,1.04),.5+.5*sin(M.n*.004));sol=Vector2(-.8,.45);ks=.7;di=0.
		if nu>0.:c=c.lerp(Color(.62,.67,.82)*(.50+.50*di),nu*.72);ks*=1.-nu*.85
	elif M.map.id=="casas":c=Dat.LUZ.casa;di=.4
	elif M.map.js.get("osc",0):c=Color(.25,.23,.38);di=0.
	else:c=Dat.LUZ.get(M.map.js.tema,Color.WHITE)*Color(.80,.80,.84);di=0.
	if M.rayo>0:c=c.lerp(Color(1.7,1.75,1.95),M.rayo/10.)
	var k:=1. if ya else .06;if M.rayo>0:k=.7
	amc=amc.lerp(c,k);ksol=lerpf(ksol,ks,k);dia=lerpf(dia,di,k)
func _process(_dt:float)->void:
	pan.visible=M.map!=null and M.yo!=null and M.j.jugando;var on:=pan.visible
	vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS if on else SubViewport.UPDATE_DISABLED;lz.render_target_update_mode=vp.render_target_update_mode
	if not on:return
	n+=1;var t:=Time.get_ticks_msec()/1000.;_am()
	var s:=Vector2(sin(t*71.),cos(t*83.))*tem*.8 if tem>.3 else Vector2.ZERO;var cc:=cf+s;var c:=cc.floor();var fr:=cc-c;var r:=Rect2(c-Vector2.ONE,V+Vector2(2,2))
	for x in[su,pis,som,lay,al,bri]:x.position=-r.position
	var qs:=Vector4.ZERO
	if not ciu and M.sala!="" and M.map.js.salas.has(M.sala):var o:Dictionary=M.map.js.salas[M.sala];qs=Vector4(int(o.x)*16,int(o.y)*16,320,192)
	if qv.z<1. or qs.z<1.:qv=qs
	else:qv=qv.lerp(qs,.16)
	for x in[su,al]:x.material.set_shader_parameter("sala",qv)
	var q:=int(G.cfg.cal);var no:=maxf(M.lluv,1. if M.est.fl.has("tormenta") else 0.)
	for x in mus:x.set_shader_parameter("t",t);x.set_shader_parameter("dia",dia)
	for x in[su,al]:var m:ShaderMaterial=x.material;m.set_shader_parameter("sol",sol);m.set_shader_parameter("ksol",ksol);m.set_shader_parameter("mojado",M.moja);m.set_shader_parameter("knub",dia*(1.-no)*.9 if M.map.id=="r" else .5);m.set_shader_parameter("cal",q)
	pm.set_shader_parameter("tam",r.size);var ver:=V/zo;pm.set_shader_parameter("ver",ver);pm.set_shader_parameter("ini",Vector2.ONE+fr+(V-ver)*.5);pm.set_shader_parameter("cal",q);pm.set_shader_parameter("rojo",clampf(rojo,0,1));pm.set_shader_parameter("raro",raro if q>0 else 0.);pm.set_shader_parameter("gris",gris);pm.set_shader_parameter("bri",1.-dia)
	var t2:=M.map.trozos(r)
	if t2!=tr or M.map.sucio:tr=t2;M.map.sucio=false;su.queue_redraw();al.queue_redraw()
	_visibles(r)
	amb.size=lz.size;amb.color=Color(amc.r*.5,amc.g*.5,amc.b*.5);_junta(r)
	for x in[cl,pis,som,lay,bri,cli]:x.queue_redraw()
	if n%3==0:_umbrias()
func _umbrias()->void: ## quien esta a la sombra de un edificio se oscurece
	for A in[M.com,[M.yo,M.otro],M.N,M.E.values(),M.vida]:
		for x in A:
			if x is Ent:x.umb=lerpf(x.umb,1. if ciu and ksol>.4 and x.z<20. and M.map.a_la_sombra(x.p,sol) else 0.,.35)*(1. if ciu else 0.)
func _visibles(r:Rect2)->void:
	var k:=Vector2i(int(r.position.x)>>5,int(r.position.y)>>5)
	if k==visk and M.usado.size()==usn:return
	usn=M.usado.size();visk=k;vis=[];LL=[];var g:=Rect2(r.position-Vector2(64,24),r.size+Vector2(160,190))
	for y in range(int(g.position.y)>>7,(int(g.end.y)>>7)+1):
		for x in range(int(g.position.x)>>7,(int(g.end.x)>>7)+1):
			for a in M.map.PZ.get(Vector2i(x,y),[]):if g.has_point(a[1]):vis.append(a+[1.])
			for a in M.map.LA.get(Vector2i(x,y),[]):LL.append(a)
	if ciu: ## los matorrales que se siegan (y esconden cosas)
		var o:Array=(Mundo.CO["mata_a" if M.map.id=="a" else "mata"] as Array)+[1];var a0:=Mapa.ce(r.position)-Vector2i(1,1);var a1:=Mapa.ce(r.end)+Vector2i(1,2)
		for y in range(a0.y,a1.y+1):
			for x in range(a0.x,a1.x+1):
				if M.mata_en(x,y):vis.append([0,Vector2(x*16+8,y*16+15),y*16+14.,o,1.,1])
	vis.sort_custom(func(a,b):return a[2]<b[2])
## ---------------------------------------------------------------- luces: [posicion, radio x, radio y, color, fuerza]
func _junta(r:Rect2)->void:
	L=[];var osc:=1.-clampf(amc.v,0.,1.);var no:=1.-dia;var g:=r.grow(110.);var P_:=func(q:Vector2,rx:float,ry:float,c:Color,w:float):if g.has_point(q) and w>.02:L.append([q,rx,ry,c,w])
	var A:=M.map.id=="a"
	if ciu and no>.05 and M.apagon<=0:
		var co:=Color(1,.74,.40) if not A else Color(.20,.60,.70)
		for l in LL:
			var q:=Vector2(l[0],l[1])
			if l[2]==2:P_.call(q+Vector2(0,30),92.,66.,co,no*1.15);P_.call(q,30.,30.,co,no*.9)
			else:P_.call(q,46.,30.,Color(1,.80,.50) if not A else Color(.9,.4,1.),no*.62)
	if M.yo and osc>.35:var f:bool=M.est.inv.has("farol");P_.call(M.yo.p+Vector2(0,-8),118. if f else 74.,88. if f else 56.,Color(1,.84,.60),(osc-.2)*(1.15 if f else .8))
	if M.otro and osc>.35:P_.call(M.otro.p+Vector2(0,-8),84.,64.,Color(1,.84,.6),osc*.8)
	if A and ciu: ## en la otra Melilla los vivos llevan luz calida: se ven de un vistazo
		for h in [M.yo,M.otro]+M.com:if h:P_.call(h.p+Vector2(0,-10),46.,38.,Color(1,.72,.42),.30 if h==M.yo or h==M.otro else .09)
		for x in M.N:P_.call(x.p+Vector2(0,-10),34.,30.,Color(1,.72,.42),.26)
		for x in M.E.values():P_.call(x.p+Vector2(0,-10),36.,32.,Color(1,.40,.50),.34)
	for x in M.P:
		if x.t in["fuego","llamita","llama","petardo","bomba"]:P_.call(x.p+Vector2(0,-x.z),48.,40.,Color(1,.55,.22),.8)
		elif x.t in["orbe","orbev","chispazo"]:P_.call(x.p,44.,38.,Color(.60,.45,1.),.8)
		elif x.t=="rayo" and x.k>=x.vida:P_.call(x.p+x.v*.5,150.,110.,Color(1,.9,.7),.8)
	for x in M.X:
		if x is Efe and x.lu>0.:P_.call(x.p,x.lu,x.lu*.8,x.lc,x.lw())
	for x in M.C:
		if not g.has_point(x.p) or(M.sala!="" and x.sala!=M.sala and x.sala!=""):continue
		match x.t:
			"antorcha":if x.s==1:P_.call(x.p+Vector2(0,-14),104.+sin(n*.21+x.c.x)*5.,84.+sin(n*.17+x.c.y)*5.,Color(1,.62,.28),1.05)
			"portal":P_.call(x.p+Vector2(0,-8),58.,48.,Color(.45,.8,1.),.8)
			"cristal":P_.call(x.p+Vector2(0,-8),56. if x.s==1 else 24.,44. if x.s==1 else 20.,Color(.45,1.,.95),.8)
			"cofre":if x.s==0:P_.call(x.p+Vector2(0,-8),32.,26.,Color(1,.85,.5),.35)
			"casa":P_.call(x.p+Vector2(0,4),58.,40.,Color(1,.74,.42),.25+no*.8)
			"banco":P_.call(x.p+Vector2(0,-8),76.+sin(n*.2)*4,58.,Color(1,.6,.28),.35+osc*.8)
			"entrada":P_.call(x.p,46.,34.,Color(.6,.7,1.),.3+osc*.4)
			"tienda":P_.call(x.p+Vector2(0,-6),60.,44.,Color(1,.8,.5),.2+no*.7)
	if not ciu:
		for l in M.map.js.get("luces",[]):P_.call(Vector2(l[0],l[1]),80.+sin(n*.19+l[0])*4,66.,Color(1,.64,.32) if l[2]<3 else(Color(.4,.8,1.) if l[2]==3 else Color(.8,.4,1.)),.75)
	for b in M.E.values():
		if b.t in["farolillo","candil","medusa","ojo","fantasma","sombra","gremial"]:P_.call(b.p+Vector2(0,-10-b.z),46.,38.,Color(1,.65,.3) if b.t in["farolillo","candil"] else Color(.6,.55,1.),.55*b.alfa)
		elif b.jefe:P_.call(b.p+Vector2(0,-20),120.,90.,Color(.95,.75,.7),.35)
	for x in M.vida:if x.t=="coche" and no>.2:P_.call(x.p+x.f*46+Vector2(0,-4),62.,40.,Color(1,.92,.7),no*.9)
	if L.size()>64:L.resize(64)
func _luz(c:CanvasItem)->void:
	var o:=lay.position
	for l in L:c.draw_texture_rect(gra,Rect2((l[0]+o-Vector2(l[1],l[2]))*.25,Vector2(l[1],l[2])*.5),false,Color(l[3].r*l[4]*.5,l[3].g*l[4]*.5,l[3].b*l[4]*.5))
## ---------------------------------------------------------------- capas
func _suelo(c:CanvasItem)->void:
	if M.map==null:return
	for q in tr:if M.map.tz.has(q) and M.map.tz[q][0]:c.draw_texture(M.map.tz[q][0],q*Mapa.CH)
	for q in M.map.hondo: ## agua que se puede vaciar
		var o:=Vector2(q*16);c.draw_texture_rect(_cod(100),Rect2(o,Vector2(16,16)),false)
		for d in[[Vector2i(0,-1),Rect2(o,Vector2(16,2))],[Vector2i(0,1),Rect2(o+Vector2(0,15),Vector2(16,1))],[Vector2i(-1,0),Rect2(o,Vector2(1,16))],[Vector2i(1,0),Rect2(o+Vector2(15,0),Vector2(1,16))]]:if not M.map.hondo.has(q+d[0]):c.draw_texture_rect(_cod(200),d[1],false)
var _co:={}
func _cod(k:int)->Texture2D: ## un punto con la clave del agua
	if not _co.has(k):var i:=Image.create_empty(1,1,false,Image.FORMAT_RGBA8);i.set_pixel(0,0,Color8(k,0,0,128));_co[k]=ImageTexture.create_from_image(i)
	return _co[k]
func _alto(c:CanvasItem)->void:
	if M.map==null:return
	for q in tr:if M.map.tz.has(q) and M.map.tz[q][1]:c.draw_texture(M.map.tz[q][1],q*Mapa.CH)
const PLA:=["placa","placag","prisa","pinchos","portal","gemela"]
func _piso(c:CanvasItem)->void:
	if M.map==null:return
	var g:=Rect2(cf-Vector2(30,30),V+Vector2(60,60))
	for q in M.map.par:if M.map.par[q]=="puente":Ent.cosa(c,"puente",Vector2(q.x*16+8,q.y*16+8))
	for h in M.hielo:Ent.cosa(c,"hielo",Vector2(h.x*16+8,h.y*16+8),false,Color(1,1,1,1. if M.hielo[h]-M.n>90 or M.n%10<6 else .4))
	for x in M.C:if x.t in PLA and g.has_point(x.p):x.dib(c)
	for x in M.hue:c.draw_rect(Rect2(x[0].floor(),Vector2(2,1)),Color(.1,.06,.12,.35*x[1]/240.))
func _sombras(c:CanvasItem)->void:
	if M.yo==null or int(G.cfg.cal)<1:return
	var g:=Rect2(cf-Vector2(40,40),V+Vector2(80,100));Ent.SOM=true;var k0:=ksol if ciu else 0.
	(som.material as ShaderMaterial).set_shader_parameter("c",Vector4(.05,.03,.16,1.))
	for A in[M.E.values(),M.N,M.com,[M.yo,M.otro],M.vida]:
		for x in A:
			if x==null or not g.has_point(x.p):continue
			var S:=sol*.62;var k:float=k0*.46*(1.-x.umb)
			if k<.24: ## de noche manda la luz mas cercana
				var me:=0.
				for l in L:
					var d:Vector2=x.p-l[0];var q:float=(1.-Vector2(d.x/l[1],d.y/l[2]).length())*l[4]
					if q>me and d.length()>9.:me=q;S=d.normalized()*Vector2(.8,.62)*clampf(d.length()/52.,.3,1.)
				k=maxf(k,minf(.42,me*.75))
			if k<.03:continue
			Ent.SV=S;c.self_modulate=Color.WHITE;SK=k;x.dib(c)
	Ent.SOM=false
static var SK:=.4
static func PD_(k:String)->Array:return Mapa.PD.get(k,[0,0,1,1,0,0,0])
func _dibuja(c:CanvasItem)->void:
	if M.map==null or M.yo==null:return
	var g:=Rect2(cf-Vector2(60,60),V+Vector2(120,170));var D:=[];var yo:=M.yo
	for x in M.C:if not x.t in PLA and g.has_point(x.p):D.append(x)
	for A in[M.E.values(),M.P,M.X,M.N,M.com,[M.yo,M.otro],M.vida]:for x in A:if x and(g.has_point(x.p) or x.t in["rayo","onda"]) and not(x is Efe and x.bri):D.append(x)
	D.sort_custom(func(a,b):return a.p.y+a.y0<b.p.y+b.y0)
	var i:=0;var tv:=M.n*.028;var am_:=.010+.022*viento;var tc:Texture2D=Mundo.TC;var tp:Texture2D=G.tex("props_a" if M.map.id=="a" else "props");var ca:=yo.p+Vector2(0,-17)
	if true:
		for a in vis:
			if a.size()<4:continue
			if qv.z>0. and not Rect2(qv.x-4,qv.y,qv.z+8,qv.w+24).has_point(a[1]):continue
			while i<D.size() and D[i].p.y+D[i].y0<a[2]:D[i].dib(c);i+=1
			var p:Array=a[3];var q:Vector2=a[1];var tx:Texture2D=tc if a.size()>5 else tp;var e:=Vector2(p[4],p[5]);var w:=Vector2(p[2],p[3]);var ta:=1.
			if a[2]>yo.p.y and p[3]>34 and Rect2(q-e+w*.12,w*Vector2(.76,.74)).has_point(ca):ta=.42
			a[4]=lerpf(a[4],ta,.14);var m:=Color(1,1,1,a[4])
			if p[6]:c.draw_set_transform_matrix(Transform2D(Vector2(1,0),Vector2(-(sin(tv+q.x*.021+q.y*.013)+.4*sin(tv*2.3+q.x*.05))*am_,1),q));c.draw_texture_rect_region(tx,Rect2(-e,w),Rect2(p[0],p[1],p[2],p[3]),m);c.draw_set_transform_matrix(Transform2D.IDENTITY)
			else:c.draw_texture_rect_region(tx,Rect2(q-e,w),Rect2(p[0],p[1],p[2],p[3]),m)
	while i<D.size():D[i].dib(c);i+=1
	if M.arena.size()>0:for k in 48:var q:Vector2=M.arena[0]+Vector2.from_angle(TAU*k/48+M.n*.004)*M.arena[1];Ent.cosa(c,"orbe%d"%(int(M.n/8.+k)%2),q,false,Color(1,1,1,.7))
	if M.cerrada!="":
		var o:Dictionary=M.map.js.salas[M.cerrada]
		for k in 2:for q in[Vector2(int(o.x)+9+k,int(o.y)+1),Vector2(int(o.x)+9+k,int(o.y)+10)]:if M.map.c(int(q.x),int(q.y))==0:Ent.cosa(c,"pinchos1",q*16+Vector2(8,8))
	Guion.flecha(M,c)
func _brillo(c:CanvasItem)->void:
	if M.map==null:return
	for x in M.X:if x is Efe and x.bri:x.dib(c)
	var no:=1.-dia
	if ciu and no>.05 and M.apagon<=0:
		var co:=Color(1,.70,.34) if M.map.id=="r" else Color(.3,.85,1.)
		for l in LL:if l[2]==2:var q:=Vector2(l[0],l[1]-6);var r_:=21.+sin(M.n*.05+l[0])*1.;c.draw_texture_rect(gra,Rect2(q-Vector2(r_,r_),Vector2(r_,r_)*2),false,Color(co.r,co.g,co.b)*(.34*no))
	for x in M.C:
		if x.t=="antorcha" and x.s==1:var q:Vector2=x.p+Vector2(0,-16);c.draw_texture_rect(gra,Rect2(q-Vector2(24,24),Vector2(48,48)),false,Color(1,.5,.18)*(.36+.06*sin(n*.3+x.c.x)))
	if not ciu:for l in M.map.js.get("luces",[]):var q:=Vector2(l[0],l[1]);c.draw_texture_rect(gra,Rect2(q-Vector2(20,20),Vector2(40,40)),false,(Color(1,.5,.2) if l[2]<3 else(Color(.3,.7,1.) if l[2]==3 else Color(.7,.3,1.)))*(.30+.05*sin(n*.27+l[0])))
	for x in M.P:
		if x.t in["fuego","llamita","llama","orbe","orbev"]:var q:Vector2=x.p;c.draw_texture_rect(gra,Rect2(q-Vector2(15,15),Vector2(30,30)),false,(Color(1,.5,.2) if not x.t.begins_with("orbe") else Color(.6,.4,1.))*.45)
func _clima(c:CanvasItem)->void:
	if M.map==null or not ciu:return
	var t:=M.n;var ll:=maxf(M.lluv,1. if M.est.fl.has("tormenta") else 0.);var W:=V+Vector2(2,2)
	if ll>.02:
		var N:=int((70. if int(G.cfg.cal)>0 else 36.)*ll*W.x/568.)
		for i in N:
			var pr:=.7+(i%3)*.25;var x:=fposmod(i*97.31-t*3.1*pr-cf.x*pr,W.x+40.)-10.;var y:=fposmod(i*53.77+t*10.5*pr-cf.y*pr,W.y+30.)-15.;c.draw_line(Vector2(x,y),Vector2(x-3.*pr,y+11.*pr),Color(.72,.84,1.,.20+.16*pr*ll),1.)
	if M.map.id=="a":
		for i in 34:var x:=fposmod(i*71.+sin(t*.01+i)*18-cf.x*.6,W.x);var y:=fposmod(i*37.-t*.25-cf.y*.6,W.y);c.draw_rect(Rect2(floorf(x),floorf(y),1+i%2,1+i%2),Color(.55,1,.95,.45+.4*sin(t*.05+i)))
		return
	var z:String=M.zona_n;var no:=dia<.35
	if z in["parque","real","centro"] and ll<.3 and not no: ## hojas
		for i in(14 if z=="parque" else 4):var x:=fposmod(i*61.+t*(.5+viento)+sin(t*.03+i)*12-cf.x,W.x+10);var y:=fposmod(i*43.+t*.42+cos(t*.05+i*2)*5-cf.y,W.y+10);var k:=(t/7+i)%4;c.draw_rect(Rect2(floorf(x),floorf(y),2 if k%2 else 3,2 if k%2 else 1),[Color("94c850"),Color("c8a040"),Color("78b048")][i%3])
	if no and z in["parque","fuertes","acantilados","rio","cabrerizas"] and ll<.3: ## luciernagas
		for i in 12:var x:=fposmod(i*83.+sin(t*.013+i*2.)*34-cf.x,W.x);var y:=fposmod(i*59.+cos(t*.017+i)*26-cf.y,W.y);var a:=maxf(0.,sin(t*.04+i*1.7));c.draw_rect(Rect2(floorf(x),floorf(y),2,2),Color(.8,1,.45,a*.8));c.draw_rect(Rect2(floorf(x)-1,floorf(y)-1,4,4),Color(.8,1,.45,a*.16))
	if z in["cabrerizas","fuertes","acantilados","rastro"] and ll<.2 and not no: ## polvo de levante
		for i in 16:var x:=fposmod(i*77.+t*(1.+viento*1.5)-cf.x,W.x+20)-10;var y:=fposmod(i*41.+sin(t*.02+i)*9-cf.y,W.y);c.draw_rect(Rect2(floorf(x),floorf(y),3,1),Color(1,.92,.72,.28))
