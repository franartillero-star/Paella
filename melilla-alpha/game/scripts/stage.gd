class_name StageV extends Node2D
# Escenario por capas con parallax exacto, luces, vecinos, trafico y vida
const NOM:={plaza="PLAZA DE ESPAÑA",avenida="AVENIDA JUAN CARLOS I",parque="PARQUE HERNÁNDEZ",vieja="MELILLA LA VIEJA",puerto="PUERTO DE MELILLA",paseo="PASEO MARÍTIMO",real="BARRIO DEL REAL",comercial="ZONA COMERCIAL",calles="CALLES DEL RASTRO",teteria="TETERÍA TRADICIONAL",azotea="AZOTEA DEL CASERO"}
const IDS:=["plaza","avenida","parque","vieja","puerto","paseo","real","comercial","calles","teteria","azotea"]
# luz sobre los luchadores y momentos del dia por asalto
const LUZ:={plaza=["ffffff","ffe8c8","ffc8a0"],avenida=["fff0e0","ffd8c0","d0b8e8"],parque=["ffffff","fff0d0","ffd0a0"],vieja=["c0c8f8","b0b8f0","d8c8f0"],puerto=["ffe8d8","fff4ec","ffffff"],paseo=["ffe0d0","ffc8b8","d8a8d0"],real=["ffffff","ffecd0","ffc8a8"],comercial=["d8ccff","ccd0ff","f0c8f0"],calles=["e8d0f0","d8c8f8","c0b8f0"],teteria=["fff0dc","ffe8d0","ffe0c8"],azotea=["ffd8d0","f0b8c0","d0a0c8"]}
var id:="plaza";var J:Dictionary;var L:={};var X:={};var cam:=Vector2.ZERO;var vw:=640.;var t:=0;var gente:=[];var ani:=0;var car:=[];var fx:Dictionary;var fxt:Texture2D;var gt:Texture2D;var gj:Dictionary;var glow:Node2D;var suelo:Node2D;var front:Node2D;var amb:=Color.WHITE;var vt:Texture2D;var vj:Dictionary;var rota:=[]
class Sub extends Node2D:
	var f:Callable
	func _draw()->void:f.call(self)
static func js(p:String)->Dictionary:return JSON.parse_string(FileAccess.get_file_as_string(p))
static var halo:ImageTexture
static func mkhalo()->ImageTexture:
	if halo==null:
		var im:=Image.create(64,64,false,Image.FORMAT_RGBA8);var B:=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5]
		for y in 64:
			for x in 64:var d:=clampf(1.-Vector2(x-31.5,y-31.5).length()/32.,0.,1.);d=d*d;d=floorf((d+(B[(y&3)*4+(x&3)]/16.-.47)*.14)*7.)/7.;im.set_pixel(x,y,Color(1,1,1,clampf(d,0.,1.)))
		halo=ImageTexture.create_from_image(im)
	return halo
func setup(n:String)->StageV:
	id=n;J=js("res://fondos/%s.json"%n)
	for a in J.ly:L[a[0]]=load("res://fondos/%s_%s.png"%[n,a[0]]);X[a[0]]=Vector2(a[1],a[2])
	fx=js("res://ui/fx.json");fxt=load("res://ui/fx.png");gj=js("res://ui/gente.json");gt=load("res://ui/gente.png")
	if ResourceLoader.exists("res://ui/veh.png"):vt=load("res://ui/veh.png");vj=js("res://ui/veh.json")
	var r:=RandomNumberGenerator.new();r.seed=hash(n);var N:int={vieja=5,puerto=5,teteria=6,azotea=3}.get(n,8);var u:=range(gj.ids.size());for i in u.size():var q:=r.randi()%u.size();var z=u[i];u[i]=u[q];u[q]=z
	for i in N:gente.append({x=600.+(-1. if i%2 else 1.)*(70.+(i/2)*78.+r.randf_range(-16,16)),i=u[i%u.size()],o=r.randi()%60,k=.47+r.randf_range(0,.035),d=(1 if i%2 else -1),v=r.randi()%3})
	gente.sort_custom(func(a,b):return a.k<b.k)
	suelo=Sub.new();suelo.f=_suelo;var m:=ShaderMaterial.new();m.shader=load("res://shaders/suelo.gdshader");suelo.material=m;suelo.show_behind_parent=false
	var back:=Sub.new();back.f=_back;add_child(back);add_child(suelo);var near:=Sub.new();near.f=_near;add_child(near);glow=Sub.new();glow.f=_glow;var cm:=CanvasItemMaterial.new();cm.blend_mode=CanvasItemMaterial.BLEND_MODE_ADD;glow.material=cm;add_child(glow)
	if n in["puerto","calles","vieja","comercial","real"]:rota=[{x=-452.,t=-1},{x=452.,t=-1}]
	return self
func anima(n:int)->void:ani=maxi(ani,n)
func golpea(x:float)->void: ## cajas junto a las esquinas: se rompen cuando alguien cae encima
	for c in rota:
		if c.t<0 and absf(c.x-x)<52.:c.t=t;Snd.sfx("madera",-2.)
func ronda(r:int)->void:amb=Color(LUZ[id][clampi(r-1,0,2)]);modulate=Color.WHITE.lerp(amb,.85) if r>1 else Color.WHITE
func upd(c:Vector2,w:float)->void:
	cam=c.round();vw=w;t+=1;ani=maxi(0,ani-1);suelo.material.set_shader_parameter("cam",cam);suelo.material.set_shader_parameter("vw",vw);suelo.material.set_shader_parameter("fy",float(J.fy))
	if vt and id in["plaza","avenida","comercial"] and t%260==20:car.append({x=-160. if (t/260)%2 else vw+160.,d=1. if (t/260)%2 else -1.,i=(t/260+hash(id))%int(vj.n),v=1.2+fmod(t*.37,1.)})
	for a in car:a.x+=a.d*a.v
	car=car.filter(func(a):return a.x>-200 and a.x<vw+200)
	for n in get_children():n.queue_redraw()
func ly(k:float)->Vector2:return Vector2(vw*.5-600.-cam.x*k,-80.+cam.y*k).round()
func lay(c:Node2D,l:String)->void:
	if L.has(l):c.draw_texture(L[l],ly(J.k[l])+X[l])
func fr(c:Node2D,n:String,i:int,p:Vector2,s:=1.)->void:
	var a:Dictionary=fx[n];var f:Array=a.f[i%a.f.size()];c.draw_texture_rect_region(fxt,Rect2(p+Vector2(f[4],f[5])*s,Vector2(f[2],f[3])*s),Rect2(f[0],f[1],f[2],f[3]))
func _back(c:Node2D)->void:
	if L.has("c"):
		var y:=ly(.03).y;c.draw_texture_rect_region(L.c,Rect2(vw*.5-600.-cam.x*.03,y,1200,300),Rect2(0,0,1200,300));c.draw_texture_rect_region(L.c,Rect2(vw*.5-600.,y+300,1200,60),Rect2(0,298,1200,1))
	else:c.draw_rect(Rect2(0,0,vw,360),Color("200a10"))
	lay(c,"l")
	for a in J.an:
		if a[0]=="pajaros" or a[0]=="gaviotas":
			for i in 5:var x:=fposmod(i*173.+t*(.35+i*.06),vw+80.)-40.;fr(c,"gaviota",t/7+i,Vector2(x,34.+i*17.+sin(t*.02+i)*7.+cam.y*.1).round())
	lay(c,"m")
	for a in J.an:
		if a[1]=="m":_an(c,a)
	for a in car:
		var r:Array=vj.f[a.i];var k:=.2;var y:=295.-80.+104.*k+cam.y*k;c.draw_set_transform(Vector2(roundf(a.x-cam.x*k),roundf(y)),0,Vector2(a.d,1));c.draw_texture_rect_region(vt,Rect2(-r[2]/2,-r[3],r[2],r[3]),Rect2(r[0],r[1],r[2],r[3]));c.draw_set_transform(Vector2.ZERO)
func _suelo(c:Node2D)->void:
	var y:=maxf(floorf((float(J.jy)-295.)*(1.+cam.y/104.)+295.-80.)-1.,0.);c.draw_texture_rect(L.f,Rect2(0,y,vw,360.-y),false)
func _near(c:Node2D)->void:
	lay(c,"n")
	for a in J.an:
		if a[1]=="n":_an(c,a)
	for g in gente:
		var p:=ly(g.k)+Vector2(g.x,295.+104.*g.k);var e:int=(t+int(g.o))/(9 if ani else 34);var f:int=(4+(e%2) if g.v==0 else 6+(e%2)) if ani else((e/3%3+0)%2*2+e%2)
		c.draw_set_transform(p.round(),0,Vector2(g.d,1));c.draw_texture_rect_region(gt,Rect2(-35,-94,70,118),Rect2(f*70,g.i*118,70,118));c.draw_set_transform(Vector2.ZERO)
	lay(c,"o")
	for a in J.an:
		if a[1]=="o":_an(c,a)
	for a in rota:
		var p:=Vector2(vw*.5+a.x-cam.x,310.+cam.y).round()
		if a.t<0:fr(c,"caja",0,p-Vector2(0,20));fr(c,"caja",0,p-Vector2(-8*signf(a.x),58))
		elif t-a.t<24:fr(c,"cascotes",(t-a.t)/3,p-Vector2(0,30),1.6)
func _an(c:Node2D,a:Array)->void:
	var p:=ly(J.k[a[1]])+Vector2(a[2],a[3])
	match a[0]:
		"fuente":fr(c,"fuente",t/4,p+Vector2(0,-6))
		"vapor":fr(c,"vapor",t/6,p+Vector2(0,-6))
		"bandera":fr(c,"bandera",t/5,p+Vector2(2,5))
func _glow(c:Node2D)->void:
	var h:=mkhalo()
	for g in J.gl:
		var r:float=g[3]*1.25;var k:float=.34
		if g[5]==1:k*=.0 if fposmod(sin(floorf(t/4.)*12.9898+g[1])*43758.5,1.)<.05 else 1.
		if g[5]==2:k*=.85+.15*sin(t*.19+g[1])
		var q:=Color(g[4]);q.a=k;c.draw_texture_rect(h,Rect2(ly(J.k[g[0]])+Vector2(g[1]-r,g[2]-r),Vector2(r,r)*2.),false,q)
	for a in J.an:
		if a[0]=="faro":
			var p:=ly(J.k[a[1]])+Vector2(a[2],a[3]);var s:=sin(t*.012);var w:=absf(cos(t*.012))*26.+4.;c.draw_colored_polygon(PackedVector2Array([p,p+Vector2(s*420.,-w-14.),p+Vector2(s*420.,w-14.)]),Color(1,.95,.7,.16))
