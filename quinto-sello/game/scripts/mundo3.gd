class_name Mundo3 extends Node3D
## La escena en volumen: suelo, edificios, vegetacion, mobiliario y hierba alrededor de la camara
var map:Mapa;var cam:Camera3D;var sun:DirectionalLight3D;var env:Environment;var sue:MeshInstance3D;var hie:MultiMeshInstance3D;var tro:={};var pend:={};var hechos:=[];var ce:=Mutex.new();var ix:=PackedInt32Array();var nt:=Vector2i.ZERO;var ruta:="";var cls:Image;var clt:ImageTexture;var mm:={};var giro:=deg_to_rad(28.);var pica:=deg_to_rad(50.);var alto:=18.;var cen:=Vector3.ZERO;var ojo:=Vector3(0,1,0);var capas:=[];var kmm:=Vector2i(-999,-999);var nod:Node3D
func _ready()->void:
	var w:=WorldEnvironment.new();env=Environment.new();env.background_mode=Environment.BG_COLOR;env.background_color=Color(.02,.02,.05);env.ambient_light_source=Environment.AMBIENT_SOURCE_DISABLED;w.environment=env;add_child(w)
	sun=DirectionalLight3D.new();sun.shadow_enabled=true;sun.directional_shadow_mode=DirectionalLight3D.SHADOW_ORTHOGONAL;sun.directional_shadow_fade_start=1.;sun.shadow_bias=.06;sun.shadow_normal_bias=1.2;add_child(sun)
	cam=Camera3D.new();cam.fov=28.;cam.near=4.;cam.far=110.;add_child(cam)
	sue=MeshInstance3D.new();var pm:=PlaneMesh.new();pm.size=Vector2(190,190);sue.mesh=pm;sue.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;sue.material_override=M3.mat("suelo");add_child(sue)
	nod=Node3D.new();add_child(nod);hierba(1)
func hierba(q:int)->void: ## rejilla de matas; q: 0 nada 1 media 2 entera
	if hie:hie.queue_free();hie=null
	if q<1:return
	var v:=PackedVector3Array();var n_:=PackedVector3Array();var g:=RandomNumberGenerator.new();g.seed=4;var b:=5 if q<2 else 8
	for i in b:
		var a:=TAU*i/b+g.randf()*.6;var r:=g.randf_range(.02,.16);var p:=Vector3(cos(a)*r,0,sin(a)*r);var d:=Vector3(cos(a+1.6),0,sin(a+1.6))*g.randf_range(.022,.036);var l:=Vector3(cos(a),0,sin(a))*g.randf_range(.06,.24);var h:=g.randf_range(.6,1.)
		for x in[p-d,p+l+Vector3(0,h,0),p+d]:v.append(x);n_.append(Vector3.UP)
	var A:=[];A.resize(Mesh.ARRAY_MAX);A[Mesh.ARRAY_VERTEX]=v;A[Mesh.ARRAY_NORMAL]=n_;var m:=ArrayMesh.new();m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A);m.custom_aabb=AABB(Vector3(-1,-1,-1),Vector3(2,3,2))
	var M_:=MultiMesh.new();M_.transform_format=MultiMesh.TRANSFORM_3D;M_.mesh=m;var nx:=112;var nz:=104;M_.instance_count=nx*nz;var B:=PackedFloat32Array();B.resize(nx*nz*12);var k:=0
	for z in nz:
		for x in nx:B[k]=1.;B[k+5]=1.;B[k+10]=1.;B[k+3]=(x-nx/2)*.34;B[k+11]=(z-nz/2)*.34;k+=12
	M_.buffer=B;hie=MultiMeshInstance3D.new();hie.multimesh=M_;hie.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;hie.material_override=M3.mat("hierba");hie.custom_aabb=AABB(Vector3(-20,-6,-20),Vector3(40,9,40));add_child(hie)
	if clt:M3.mat("hierba").set_shader_parameter("cls",clt)
func monta(m:Mapa)->void:
	for q in tro:if tro[q]:tro[q].queue_free()
	for k in mm:mm[k].queue_free()
	mm={};tro={};map=m;kmm=Vector2i(-999,-999)
	for t in pend.values():WorkerThreadPool.wait_for_task_completion(t)
	pend={};hechos=[];reb=[];M3.indi(27000)
	sb=FileAccess.get_file_as_bytes("res://mapa/%s_s.dat"%m.id);var w:=sb.decode_u32(0);var h:=sb.decode_u32(4);var lj:=sb.decode_u32(8);snx=sb.decode_u32(12);capas=JSON.parse_string(sb.slice(16,16+lj).get_string_from_utf8());sny=ceili(h/128.);var q0:=16+lj;var q1:=q0+snx*sny*8;six=sb.slice(q0,q1).to_int32_array();sbo=q1;stz={};sor=Vector2i(-999,-999);ventana()
	var T_:Array=JSON.parse_string(FileAccess.get_file_as_string("res://gfx3/capas.json")).suelos;var ca:=PackedInt32Array();ca.resize(24)
	for i in capas.size():ca[i]=T_.find(capas[i])
	var de:=0. if m.ciudad else 1.;var s:=M3.mat("suelo");s.set_shader_parameter("capa",ca);s.set_shader_parameter("dentro",de);M3.mat("hueco").set_shader_parameter("dentro",de);M3.mat("muro").set_shader_parameter("dentro",de)
	if hie:hie.visible=m.ciudad
	hh=PackedByteArray()
	if m.ciudad:var b_:=FileAccess.get_file_as_bytes("res://mapa/%s_h.dat"%m.id);hw=b_.decode_u32(0);hz=b_.decode_u32(4);hh=b_.slice(12).decompress(hw*hz,FileAccess.COMPRESSION_DEFLATE)
	ruta="res://mapa/%s_m.dat"%(m.id if m.id!="a" else "r");RenderingServer.global_shader_parameter_set("m_otra",1. if m.id=="a" else 0.);var f:=FileAccess.open(ruta,FileAccess.READ);nt=Vector2i(f.get_32(),f.get_32());ix=f.get_buffer(nt.x*nt.y*12).to_int32_array()
var lej:=0.;var sb:=PackedByteArray();var six:=PackedInt32Array();var sbo:=0;var snx:=0;var sny:=0;var stz:={};var sor:=Vector2i(-999,-999);const VN:=6
func ventana()->void: ## el suelo se sube a la tarjeta por ventanas de 192x192 casillas alrededor de la camara
	var c:=Vector2i(floori(cen.x/32.-VN*.5+.5),floori(cen.z/32.-VN*.5+.5))
	if c==sor or six.is_empty():return
	sor=c;cls=Image.create_empty(VN*128,VN*128,false,Image.FORMAT_RG8);cls.fill(Color8(0 if map.ciudad else 5,255,0))
	for y in VN:
		for x in VN:
			var q:=c+Vector2i(x,y);if q.x<0 or q.y<0 or q.x>=snx or q.y>=sny:continue
			if not stz.has(q):var i:=(q.y*snx+q.x)*2;stz[q]=Image.create_from_data(128,128,false,Image.FORMAT_RG8,sb.slice(sbo+six[i],sbo+six[i]+six[i+1]).decompress(32768,FileAccess.COMPRESSION_DEFLATE))
			cls.blit_rect(stz[q],Rect2i(0,0,128,128),Vector2i(x,y)*128)
	for q in stz.keys():if absi(q.x-c.x-3)>6 or absi(q.y-c.y-3)>6:stz.erase(q)
	_seca();_cielo(c)
	if clt:clt.update(cls)
	else:clt=ImageTexture.create_from_image(cls)
	var o:=Vector2(sor*128);for k in["suelo","hierba"]:M3.mat(k).set_shader_parameter("cls",clt);M3.mat(k).set_shader_parameter("org",o)
## cuanto cielo ve cada rincon (tools/cielo7.py): tres planos grises apilados, por ventanas como el suelo
static var cb_:=PackedByteArray();static var VI:={} ## VI: rotulos y escaparates por cuadros de 128 px
var cig:Image;var cit:ImageTexture
func _cielo(c:Vector2i)->void:
	RenderingServer.global_shader_parameter_set("m_cier",Vector4(c.x*32.,c.y*32.,1./(VN*32.),1. if map.ciudad else 0.))
	if not map.ciudad:return
	if cb_.is_empty():cb_=FileAccess.get_file_as_bytes("res://mapa/r_c.dat")
	var nx:=cb_.decode_u32(0);var ny:=cb_.decode_u32(4);var T_:=VN*64;cig=Image.create_empty(T_,T_*3,false,Image.FORMAT_L8);cig.fill_rect(Rect2i(0,0,T_,T_*2),Color.WHITE)
	for y in VN:
		for x in VN:
			var q:=c+Vector2i(x,y);if q.x<0 or q.y<0 or q.x>=nx or q.y>=ny:continue
			var i:=8+(q.y*nx+q.x)*8;var l:=cb_.decode_u32(i+4);if l==0:continue
			var o:=cb_.decode_u32(i);var g:=Image.new();if g.load_webp_from_buffer(cb_.slice(o,o+l))!=OK:continue
			g.convert(Image.FORMAT_L8);for k in 3:cig.blit_rect(g,Rect2i(0,k*64,64,64),Vector2i(x*64,y*64+k*T_))
	if cit:cit.update(cig)
	else:cit=ImageTexture.create_from_image(cig);RenderingServer.global_shader_parameter_set("m_cie",cit)
static func vidrios()->Dictionary:
	if VI.is_empty():
		var b:=FileAccess.get_file_as_bytes("res://mapa/r_v.dat");var J:Dictionary=JSON.parse_string(b.slice(4).decompress(b.decode_u32(0),FileAccess.COMPRESSION_DEFLATE).get_string_from_utf8());VI={c=J.c.map(func(c):return Color(c[0],c[1],c[2])),r={},e={}}
		for a in J.r:
			var g:=deg_to_rad(a[3]);var q:=Vector2i(int(a[0]*.16)>>7,int(a[1]*.16)>>7)
			if not VI.r.has(q):VI.r[q]=[]
			VI.r[q].append([Vector2(a[0],a[1])*.16,Vector2(sin(g),cos(g)),a[2]*.01,a[4]*.01,int(a[5]),int(a[6])])
		for i in J.e.size():
			var a:Array=J.e[i];var g:=deg_to_rad(a[2]);var q:=Vector2i(int(a[0]*.16)>>7,int(a[1]*.16)>>7)
			if not VI.e.has(q):VI.e[q]=[]
			VI.e[q].append([Vector2(a[0],a[1])*.16,Vector2(sin(g),cos(g)),a[3]*.01,a[4]*.01,a[5]*.01,i,int(a[6])])
	return VI
var air:=[]
func aire(k:int)->void: ## capas finas de aire que dibujan los rayos de sol entre las casas
	while air.size()>k:air.pop_back().queue_free()
	while air.size()<k:var x:=MeshInstance3D.new();var pm:=PlaneMesh.new();pm.size=Vector2(72,72);x.mesh=pm;x.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;x.material_override=M3.mat("aire");x.sorting_offset=20.;add_child(x);air.append(x)
func _seca()->bool: ## suelos puestos sobre la marcha: agua que se vacia
	var ok:=false
	for q in map.par:
		if map.par[q]!="seco":continue
		ok=true;cls.fill_rect(Rect2i(q*4-sor*128,Vector2i(4,4)),Color8(8,0,0))
	return ok
var hh:=PackedByteArray();var hw:=0;var hz:=0 ## alto de los tejados, en octavos de casilla
## pendiente minima con la que hay que mirar para ver el punto q (en casillas, a y de alto) desde el rumbo u: 0 si no hay nada delante
func pende(q:Vector2,y:float,u:Vector2,tope:=1.)->float:
	var t:=0.;var s:=.7
	if hh.is_empty() or q.x<0. or q.y<0. or q.x>=hw or q.y>=hz:return 0.
	var h0:=hh[int(q.y)*hw+int(q.x)] ## el alero o el toldo que tiene encima no cuenta
	while s*maxf(t,tope)<22.-y:
		var x:=int(q.x+u.x*s);var z:=int(q.y+u.y*s)
		if x<0 or z<0 or x>=hw or z>=hz:break
		var h:=hh[z*hw+x]
		if h>0 and(h>h0 or s>2.2):t=maxf(t,(h*.125-y)/s)
		s+=.7 if s<8. else 1.
	return t
var calla:=false ## en las postales no hay siluetas
func oculto(p:Vector2,y:=0.)->bool: ## le tapa una casa al que esta aqui? (en pixeles de juego)
	if hh.is_empty() or calla:return false
	var q:=p*.0625;var d:=Vector3(cam.position.x-q.x,cam.position.y-.3-y,cam.position.z-q.y);var l:=Vector2(d.x,d.z).length()
	return pende(q,.3+y,Vector2(d.x,d.z)/maxf(l,.01),d.y/maxf(l,.01))>d.y/maxf(l,.01)
func _lee(q:Vector2i)->PackedByteArray:
	var i:=(q.y*nt.x+q.x)*3
	if ix[i+1]==0:return PackedByteArray()
	var f:=FileAccess.open(ruta,FileAccess.READ);f.seek(ix[i]);return f.get_buffer(ix[i+1]).decompress(ix[i+2],FileAccess.COMPRESSION_ZSTD if map.ciudad else FileAccess.COMPRESSION_DEFLATE)
var reb:=[] ## rebanadas por poner: [trozo, datos]
func _tarea(q:Vector2i)->void:
	var d=_lee(q)
	if map.ciudad:d=M3.rebana(d)
	ce.lock();hechos.append([q,d]);ce.unlock()
func _mete(q:Vector2i,d)->void:
	if d.is_empty():tro[q]=null;return
	var x:=MeshInstance3D.new();nod.add_child(x);tro[q]=x
	if d is PackedByteArray:x.mesh=M3.trozo(d,map.ciudad);return
	x.mesh=ArrayMesh.new();for a in d:reb.append([x,a])
func trozos(ya:=false)->void:
	ce.lock();var H:=hechos.slice(0,1 if not ya else hechos.size());hechos=hechos.slice(H.size());ce.unlock()
	for x in H:
		WorkerThreadPool.wait_for_task_completion(pend[x[0]]);pend.erase(x[0]);_mete(x[0],x[1])
	while not reb.is_empty(): ## una por fotograma; al entrar en un mapa, todas
		var a:Array=reb.pop_front()
		if is_instance_valid(a[0]) and not a[0].is_queued_for_deletion():
			M3.pon_reb(a[0].mesh,a[1])
			if not ya:break
	var c:=Vector2(cen.x,cen.z)-Vector2(ojo.x,ojo.z).normalized()*5.;var ra:=maxf(37.,alto*1.75)+(28. if lej>.02 else 8.);var r:=Rect2(c-Vector2(ra,ra),Vector2(ra,ra)*2.)
	for y in range(maxi(0,int(r.position.y)/32),mini(nt.y-1,int(r.end.y)/32)+1):
		for x in range(maxi(0,int(r.position.x)/32),mini(nt.x-1,int(r.end.x)/32)+1):
			var q:=Vector2i(x,y)
			if tro.has(q) or _lejos(q,c)>ra:continue
			if ya:
				if pend.has(q):WorkerThreadPool.wait_for_task_completion(pend[q]);pend.erase(q);hechos=hechos.filter(func(a):return a[0]!=q)
				_mete(q,_lee(q))
			elif not pend.has(q):pend[q]=WorkerThreadPool.add_task(_tarea.bind(q))
	if tro.size()>16:
		for q in tro.keys():
			if _lejos(q,c)>ra+22.:
				if tro[q]:tro[q].queue_free()
				tro.erase(q)
const ARB:=["pino","pino2","ficus","platano","naranjo","jacaranda","palmera","palmera2","palmeron","datilera","cipres","arbusto","adelfa","buganvilla","chumbera_p","pita","roca0","roca1"]
static func _lejos(q:Vector2i,c:Vector2)->float:return c.distance_to(c.clamp(Vector2(q)*32.,Vector2(q)*32.+Vector2(32,32)))
var esm:={} ## las escaleras de las azoteas: tramos iguales uno encima de otro
func escalas(L_:Array,az:Azotea)->void:
	var D:={escala=PackedFloat32Array(),escala_t=PackedFloat32Array()}
	for a in L_:
		var q:Vector2=a[0]*.0625;var u:Vector2=a[1];var H:float=float(a[2])*.0625;var m:=maxi(1,roundi(H));var s:=H/m
		for i in m:D.escala.append_array(PackedFloat32Array([u.y,0,u.x,q.x,0,s,0,i*s,-u.x,0,u.y,q.y]))
		D.escala_t.append_array(PackedFloat32Array([u.y,0,u.x,q.x,0,1,0,H,-u.x,0,u.y,q.y]))
	for n in D:
		if not esm.has(n):var i:=MultiMeshInstance3D.new();i.multimesh=MultiMesh.new();i.multimesh.transform_format=MultiMesh.TRANSFORM_3D;i.multimesh.mesh=M3.pieza(n);add_child(i);esm[n]=i
		var u:MultiMesh=esm[n].multimesh;var k:int=D[n].size()/12
		if u.instance_count<k:u.instance_count=k+16
		if k>0:D[n].resize(u.instance_count*12);u.buffer=D[n]
		u.visible_instance_count=k;esm[n].custom_aabb=AABB(cen-Vector3(60,2,60),Vector3(120,30,120))
func cambia()->void:if _seca():clt.update(cls)
const GOR:=["coche","furgo","palm","datil","pino","plat","naran","ficus","terr","quio","kios","arbol","barca","puesto"] ## en Ligeros solo dan sombra las cosas grandes
func piezas(L_:Array,otra:=false)->void: ## L_: [nombre, posicion en pixeles]
	var D:={}
	for a in L_:
		var n:String=a[0]
		if not D.has(n):D[n]=PackedFloat32Array()
		var p:Vector2=a[1]/16.;var s:=1.;var c:=1.;var se:=0.
		if a.size()>2 and a[2]!=0.:c=cos(a[2]);se=sin(a[2])
		if n in ARB:var r:=fposmod(sin(p.x*12.98+p.y*78.2)*43758.5,1.);var g:=r*TAU;s=.90+.28*fposmod(r*7.,1.);c=cos(g)*s;se=sin(g)*s
		D[n].append_array(PackedFloat32Array([c,0,se,p.x,0,s,0,0,-se,0,c,p.y]))
	for n in mm:if not D.has(n):mm[n].multimesh.visible_instance_count=0
	for n in D:
		if not mm.has(n):
			var me:=M3.pieza(n)
			if me==null:continue
			var i:=MultiMeshInstance3D.new();i.multimesh=MultiMesh.new();i.multimesh.transform_format=MultiMesh.TRANSFORM_3D;i.multimesh.mesh=me;add_child(i);mm[n]=i
		var u:MultiMesh=mm[n].multimesh;var k:int=D[n].size()/12
		if u.instance_count<k:u.instance_count=k+6
		D[n].resize(u.instance_count*12);u.buffer=D[n];u.visible_instance_count=k;mm[n].custom_aabb=AABB(cen-Vector3(48,2,48),Vector3(96,16,96))
		mm[n].cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if int(G.cfg.cal)>0 or GOR.any(func(g):return n.begins_with(g)) else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
var mam:MultiMeshInstance3D=null
func manchas(L_:Array)->void: ## [sitio, radio, giro, dibujo]: tinta 0-3, rodada 4
	if mam==null:
		mam=MultiMeshInstance3D.new();var u:=MultiMesh.new();u.transform_format=MultiMesh.TRANSFORM_3D;u.use_custom_data=true;var q:=PlaneMesh.new();q.size=Vector2(2,2);u.mesh=q;u.instance_count=170;mam.multimesh=u;mam.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;var t:=ShaderMaterial.new();t.shader=load("res://shaders/mancha3.gdshader");t.render_priority=-1;mam.material_override=t;mam.custom_aabb=AABB(Vector3(-9999,-9,-9999),Vector3(19999,19,19999));add_child(mam)
	var n:=mini(170,L_.size());mam.multimesh.visible_instance_count=n
	for i in n:
		var a:Array=L_[i];var r:float=a[1]*.0625;var ro:=Vector3(r,1.,r) if a[3]<4 else Vector3(.10,1.,.42);mam.multimesh.set_instance_transform(i,Transform3D(Basis(Vector3.UP,a[2])*Basis.from_scale(ro),Vector3(a[0].x*.0625,.018+.0004*(i%40),a[0].y*.0625)));mam.multimesh.set_instance_custom_data(i,Color(a[3],fposmod(a[0].x*.13+a[0].y*.07,1.),0,0))
func mira(c:Vector3,te:=Vector3.ZERO)->void:
	cen=c;ojo=Vector3(sin(giro)*cos(pica),sin(pica),cos(giro)*cos(pica));cam.look_at_from_position(c+te+ojo*(alto*.5/tan(deg_to_rad(cam.fov*.5))),c+te)
	sue.position=Vector3(roundf(c.x-ojo.x*10.),0,roundf(c.z-ojo.z*10.));ventana();if hie:hie.position=Vector3(roundf((c.x-ojo.x*3.5)/.34)*.34,0,roundf((c.z-ojo.z*3.5)/.34)*.34)
	sun.directional_shadow_max_distance=alto*.5/tan(deg_to_rad(cam.fov*.5))+alto*1.3
	for i in air.size():air[i].position=Vector3(c.x-ojo.x*6.,[1.1,2.6,4.4][i],c.z-ojo.z*6.)
	RenderingServer.global_shader_parameter_set("m_ojo",Vector4(ojo.x,ojo.y,ojo.z,0))
func sol(d:Vector3,c:Color,e:float)->void:
	sun.look_at_from_position(Vector3.ZERO,d if d.length()>.1 else Vector3.DOWN,Vector3.UP if absf(d.normalized().y)<.98 else Vector3.BACK);sun.light_color=c;sun.light_energy=e;sun.visible=e>.02
