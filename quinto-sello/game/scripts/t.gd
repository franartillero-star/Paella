class_name T
## Letra, marcos, iconos y retratos de la interfaz. En el mundo (Vista.Capa) se usa la letra de pixel; en los menus, letra fina
static var F:Font=null;static var O:Font=null;static var J:Font=null;static var B:Font=null;static var SB:={};static var IC:={};static var TI:Texture2D=null
const CA:=160;static var K:=1. ## letra grande: solo en lo que se lee jugando (dialogos, charlas, avisos)
const ORO:=Color("f4c050");const CRE:=Color("fff0d0");const GRI:=Color("b0a8cc");const NOC:=Color("141925");const TUR:=Color("40c8b8")
static func gr(si:=true)->float:K=[1.,1.18,1.36][clampi(int(G.cfg.letra),0,2)] if si else 1.;return K
static func ini()->void:
	if F==null:F=load("res://fonts/f.fnt");O=load("res://fonts/o.fnt");J=load("res://fonts/jersey20.ttf");B=load("res://fonts/bungee.ttf")
static func w(t:String,z:=1)->float:
	ini();return J.get_string_size(t,HORIZONTAL_ALIGNMENT_LEFT,-1,roundi(12*K)).x if z<2 else B.get_string_size(t,HORIZONTAL_ALIGNMENT_LEFT,-1,15).x
## al: -1 izquierda, 0 centro, 1 derecha. p.y = linea base. z=2: letra de titulo
static func s(c:CanvasItem,t:String,p:Vector2,col:=Color.WHITE,al:=-1,borde:=true,z:=1)->float:
	ini()
	if z>=2:return h(c,t,p,col,al,15.)
	var Z:=roundi((10 if c is Vista.Capa else 12)*K);var W:=0. if al<0 else w(t)*(10. if c is Vista.Capa else 12.)/12.;var q:=Vector2(p.x-(0. if al<0 else(W*.5 if al==0 else W)),p.y+.3)
	if borde:c.draw_string_outline(J,q+Vector2(0,.5),t,HORIZONTAL_ALIGNMENT_LEFT,-1,Z,3,Color(0.042,0.057,0.090,col.a*.92))
	c.draw_string(J,q,t,HORIZONTAL_ALIGNMENT_LEFT,-1,Z,col);return W
## titular
static func h(c:CanvasItem,t:String,p:Vector2,col:=ORO,al:=0,tam:=15.)->float:
	ini();var W:=B.get_string_size(t,HORIZONTAL_ALIGNMENT_LEFT,-1,int(tam)).x;var q:=Vector2(p.x-(0. if al<0 else(W*.5 if al==0 else W)),p.y)
	c.draw_string_outline(B,q+Vector2(0,tam*.09),t,HORIZONTAL_ALIGNMENT_LEFT,-1,int(tam),maxi(3,int(tam*.34)),Color(0.049,0.066,0.108,col.a*.95));c.draw_string(B,q+Vector2(0,tam*.06),t,HORIZONTAL_ALIGNMENT_LEFT,-1,int(tam),Color(col.r*.62,col.g*.42,col.b*.45,col.a));c.draw_string(B,q,t,HORIZONTAL_ALIGNMENT_LEFT,-1,int(tam),col);return W
static func lines(t:String,W:float)->Array:
	var o:=[];var l:=""
	for P in t.split("\n"):
		l=""
		for x in P.split(" "):
			var n:String=x if l=="" else l+" "+x
			if w(n)>W and l!="":
				o.append(l);l=x
			else:l=n
		o.append(l)
	return o
static func ml(c:CanvasItem,t:String,p:Vector2,W:float,col:=Color.WHITE,al:=-1,borde:=false,hh:=11)->int:
	var L:=lines(t,W)
	for i in L.size():s(c,L[i],p+Vector2(0,i*hh),col,al,borde)
	return L.size()*hh
static func caja(c:CanvasItem,r:Rect2,a:Color,b:=Color.TRANSPARENT,rad:=4.,som:=3.,gr:=1.)->void: ## panel redondeado
	var k:="%s%s%d%d%d"%[a.to_html(),b.to_html(),int(rad*10),int(som*10),int(gr*10)]
	if not SB.has(k):
		if SB.size()>300:SB.clear()
		var x:=StyleBoxFlat.new();x.bg_color=a;x.border_color=b;x.set_border_width_all(0);x.set_corner_radius_all(int(rad));x.corner_detail=6;x.anti_aliasing=true;x.anti_aliasing_size=.35;x.shadow_color=Color(0.018,0.029,0.054,.42*a.a);x.shadow_size=int(som);x.shadow_offset=Vector2(0,som*.4)
		if b.a>0.:x.set_border_width_all(maxi(1,int(gr)))
		SB[k]=x
	c.draw_style_box(SB[k],r)
static func rombo(c:CanvasItem,q:Vector2,r:float,col:Color)->void:c.draw_colored_polygon(PackedVector2Array([q+Vector2(0,-r),q+Vector2(r,0),q+Vector2(0,r),q+Vector2(-r,0)]),col)
## flecha del mapa: la punta es hacia donde mira. Y el cono, lo que tiene delante
static func flecha(c:CanvasItem,o:Vector2,d:Vector2,r:float,col:Color,borde:=true)->void:
	var P:=func(k:float)->PackedVector2Array:return PackedVector2Array([o+d*r*k,o+d.rotated(2.45)*r*.86*k,o-d*r*.30*k,o+d.rotated(-2.45)*r*.86*k])
	if borde:
		var q:PackedVector2Array=P.call(1.);q.append(q[0]);c.draw_colored_polygon(P.call(1.),NOC);c.draw_polyline(q,NOC,2.6,true)
	c.draw_colored_polygon(P.call(1.),col)
static func cono(c:CanvasItem,o:Vector2,d:Vector2,r:float,col:Color)->void:
	var p:=PackedVector2Array([o]);var k:=PackedColorArray([Color(col,.62)])
	for i in 9:p.append(o+d.rotated(lerpf(-.52,.52,i/8.))*r);k.append(Color(col,.10))
	c.draw_polygon(p,k)
static func brillo(c:CanvasItem,r:Rect2,k:=.10)->void: ## luz que cae desde arriba
	var a:=Color(1,.95,1.,k);var z:=Color(1,1,1,0);var e:=r.position+Vector2(r.size.x,0);var m:=r.size.y*.55;c.draw_polygon(PackedVector2Array([r.position,e,e+Vector2(0,m),r.position+Vector2(0,m)]),PackedColorArray([a,a,z,z]))
## marco con remates de azulejo melillense
static func marco(c:CanvasItem,r:Rect2,a:=Color("2b3347"),b:=ORO)->void:
	var f:=a;f.a=.95 if a.a>=1. else a.a;caja(c,r,f,b,5.,4.);brillo(c,r.grow(-1.5),.09)
	if r.size.y<30.:return
	c.draw_rect(r.grow(-3.5),Color(b.r,b.g,b.b,.20),false,.5)
	for q in[r.position,Vector2(r.end.x,r.position.y),Vector2(r.position.x,r.end.y),r.end]:rombo(c,q+(r.get_center()-q).sign()*2.2,4.6,NOC);rombo(c,q+(r.get_center()-q).sign()*2.2,3.7,b);rombo(c,q+(r.get_center()-q).sign()*2.2,2.2,Color("2c9080"));rombo(c,q+(r.get_center()-q).sign()*2.2,.9,CRE)
static func ico(c:CanvasItem,k:String,q:Vector2,tam:=20.,m:=Color.WHITE)->void: ## icono fino, tam en puntos de pantalla
	if IC.is_empty():IC=JSON.parse_string(FileAccess.get_file_as_string("res://gfx/iconos.json"));TI=G.tex("iconos")
	var a=IC.get(k)
	if a==null:
		if k=="":return
		var r=Mundo.CO.get(k);if r:c.draw_texture_rect_region(Mundo.TC,Rect2(q-Vector2(r[2],r[3])*.5*tam/20.,Vector2(r[2],r[3])*tam/20.),Rect2(r[0],r[1],r[2],r[3]),m)
		return
	c.draw_texture_rect_region(TI,Rect2(q-Vector2(tam,tam)*.5,Vector2(tam,tam)),Rect2(a[0],a[1],40,40),m)
## retrato: fila 0 callado, 1 hablando, 2 parpadeo. rec: recorte de la parte alta (0..1)
static func cara(c:CanvasItem,k:String,q:Vector2,sz:float,fila:=0,m:=Color.WHITE,fl:=false)->void:
	var i:int=int(Dlg.CX.get(k,0));c.draw_texture_rect_region(G.tex("caras"),Rect2(q+Vector2(sz if fl else 0.,0),Vector2(-sz if fl else sz,sz)),Rect2((i%14)*CA,((i/14)*3+fila)*CA,CA,CA),m)
static func disco(c:CanvasItem,k:String,q:Vector2,r:float,co:Color,fila:=0,m:=Color.WHITE)->void: ## retrato en medallon
	c.draw_circle(q+Vector2(0,1),r+2.,Color(0.018,0.029,0.054,.5),true,-1.,true);c.draw_circle(q,r+1.6,NOC,true,-1.,true);c.draw_circle(q,r+.9,ORO*m,true,-1.,true);c.draw_circle(q,r,co.darkened(.45)*m,true,-1.,true);c.draw_circle(q-Vector2(0,r*.25),r*.7,co.darkened(.2)*Color(1,1,1,.5)*m,true,-1.,true)
	var i:int=int(Dlg.CX.get(k,0));var o:=Vector2((i%14)*CA,((i/14)*3+fila)*CA);var P:=PackedVector2Array();var U:=PackedVector2Array();var tx:Texture2D=G.tex("caras");var S_:=tx.get_size()
	for a in 24:var u:=Vector2.from_angle(a*TAU/24.);P.append(q+u*r);U.append((o+Vector2(.47,.46)*CA+u*CA*.44)/S_)
	c.draw_colored_polygon(P,m,U,tx)
static func barra(c:CanvasItem,r:Rect2,v:float,co:Color,v2:=-1.)->void: ## barra con brillo; v2: rastro
	caja(c,r.grow(1.),NOC,Color.TRANSPARENT,r.size.y*.5+1.,2.);caja(c,r,Color(.16,.10,.24),Color.TRANSPARENT,r.size.y*.5,0.)
	if v2>v:caja(c,Rect2(r.position,Vector2(maxf(r.size.y,r.size.x*v2),r.size.y)),Color(1,.94,.78),Color.TRANSPARENT,r.size.y*.5,0.)
	if v>0.:var q:=Rect2(r.position,Vector2(maxf(r.size.y,r.size.x*clampf(v,0.,1.)),r.size.y));caja(c,q,co,Color.TRANSPARENT,r.size.y*.5,0.);caja(c,Rect2(q.position+Vector2(1,.6),Vector2(maxf(.1,q.size.x-2),q.size.y*.32)),co.lightened(.5),Color.TRANSPARENT,1.,0.)
