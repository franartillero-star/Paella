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
	_seca()
	if clt:clt.update(cls)
	else:clt=ImageTexture.create_from_image(cls)
	var o:=Vector2(sor*128);for k in["suelo","hierba"]:M3.mat(k).set_shader_parameter("cls",clt);M3.mat(k).set_shader_parameter("org",o)
func _seca()->bool: ## suelos puestos sobre la marcha: agua que se vacia
	var ok:=false
	for q in map.par:
		if map.par[q]!="seco":continue
		ok=true;cls.fill_rect(Rect2i(q*4-sor*128,Vector2i(4,4)),Color8(8,0,0))
	return ok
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
	var c:=Vector2(cen.x,cen.z);var r:=Rect2(c-Vector2(25,25)-Vector2(ojo.x,ojo.z)*5.,Vector2(50,50)).grow(12. if lej>.05 else 0.)
	for y in range(maxi(0,int(r.position.y)/32),mini(nt.y-1,int(r.end.y)/32)+1):
		for x in range(maxi(0,int(r.position.x)/32),mini(nt.x-1,int(r.end.x)/32)+1):
			var q:=Vector2i(x,y)
			if tro.has(q):continue
			if ya:
				if pend.has(q):WorkerThreadPool.wait_for_task_completion(pend[q]);pend.erase(q);hechos=hechos.filter(func(a):return a[0]!=q)
				_mete(q,_lee(q))
			elif not pend.has(q):pend[q]=WorkerThreadPool.add_task(_tarea.bind(q))
	if tro.size()>(12 if lej<.05 else 20):
		for q in tro.keys():
			if (Vector2(q)+Vector2(.5,.5)).distance_to(c/32.)>(2.3 if lej<.05 else 3.2):
				if tro[q]:tro[q].queue_free()
				tro.erase(q)
const ARB:=["pino","pino2","ficus","platano","naranjo","jacaranda","palmera","palmera2","palmeron","datilera","cipres","arbusto","adelfa","buganvilla","chumbera_p","pita","roca0","roca1"]
func cambia()->void:if _seca():clt.update(cls)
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
		D[n].resize(u.instance_count*12);u.buffer=D[n];u.visible_instance_count=k;mm[n].custom_aabb=AABB(cen-Vector3(40,2,40),Vector3(80,14,80))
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
	RenderingServer.global_shader_parameter_set("m_ojo",Vector4(ojo.x,ojo.y,ojo.z,0))
func sol(d:Vector3,c:Color,e:float)->void:
	sun.look_at_from_position(Vector3.ZERO,d if d.length()>.1 else Vector3.DOWN,Vector3.UP if absf(d.normalized().y)<.98 else Vector3.BACK);sun.light_color=c;sun.light_energy=e;sun.visible=e>.02
