class_name M3
## Mallas de la version 3: figuras con huesos en textura (tools/malla.py), piezas fijas (tools/piezas3.py) y trozos de ciudad (tools/mundo3.py)
static var F:={};static var IX:={};static var DP:=PackedByteArray();static var PI_:={};static var MU:Texture2DArray=null;static var SU:Texture2DArray=null;static var MT:={};static var KP:={}
const FC:=Mesh.ARRAY_CUSTOM_RGBA_FLOAT<<Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT;const FC1:=Mesh.ARRAY_CUSTOM_RGBA_FLOAT<<Mesh.ARRAY_FORMAT_CUSTOM1_SHIFT
static var LU:=1. ## claridad del momento, para el humo y el polvo
static func lee(n:String)->Dictionary:
	if F.has(n):return F[n]
	var r:="res://m3/%s.dat"%n
	if not FileAccess.file_exists(r):F[n]={};return F[n]
	var b:=FileAccess.get_file_as_bytes(r)
	if b.decode_u32(0)==0x375351:F[n]=_lee7(n,b);return F[n]
	var nv:=b.decode_u32(0);var ni:=b.decode_u32(4);var nr:=b.decode_u32(8);var nc:=b.decode_u32(12);var lj:=b.decode_u32(16);var lr:=b.decode_u32(20);var js:Dictionary=JSON.parse_string(b.slice(24,24+lj).get_string_from_utf8());var d:=b.slice(24+lj).decompress(lr,FileAccess.COMPRESSION_DEFLATE);var A:=[];A.resize(Mesh.ARRAY_MAX);var o:=0
	A[Mesh.ARRAY_VERTEX]=d.slice(o,o+nv*12).to_vector3_array();o+=nv*12
	A[Mesh.ARRAY_NORMAL]=d.slice(o,o+nv*12).to_vector3_array();o+=nv*12
	A[Mesh.ARRAY_TEX_UV]=d.slice(o,o+nv*8).to_vector2_array();o+=nv*8
	A[Mesh.ARRAY_CUSTOM0]=d.slice(o,o+nv*16).to_float32_array();o+=nv*16
	A[Mesh.ARRAY_INDEX]=d.slice(o,o+ni*4).to_int32_array();o+=ni*4
	var m:=ArrayMesh.new();m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A,[],{},FC);m.custom_aabb=AABB(Vector3(-4,-1,-4),Vector3(8,8,8))
	var t:=ImageTexture.create_from_image(Image.create_from_data(nr*3,nc,false,Image.FORMAT_RGBAH,d.slice(o)))
	F[n]={m=m,t=t,nc=nc,esc=float(js.get("esc",1.)),alto=float(js.get("alto",30.)),an=js.get("an",{}),rz=int(js.get("rz",-1)),paso=js.get("paso",{})};return F[n]
const F6:=Mesh.ARRAY_CUSTOM_RGB_FLOAT<<Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT;const F7:=F6|Mesh.ARRAY_CUSTOM_RGBA_FLOAT<<Mesh.ARRAY_FORMAT_CUSTOM1_SHIFT|Mesh.ARRAY_CUSTOM_RGB_FLOAT<<Mesh.ARRAY_FORMAT_CUSTOM2_SHIFT
static func basta(n:String)->bool:return int(G.cfg.cal)==0 or int(G.cfg.cal)==1 and not n.substr(2).get_slice("_",0) in Dat.HE ## la figura ligera
static func calidad()->void: ## al cambiar los graficos en marcha
	for n in F:if F[n].has("lig"):F[n].m=F[n].lig if basta(n) else F[n].fina
static func _lee7(n:String,b:PackedByteArray)->Dictionary: ## figuras de una piel (tools/piel.py): dos mallas, la fina y la ligera
	var nr:=b.decode_u32(4);var nc:=b.decode_u32(8);var lj:=b.decode_u32(12);var lr:=b.decode_u32(16);var js:Dictionary=JSON.parse_string(b.slice(20,20+lj).get_string_from_utf8());var d:=b.slice(20+lj).decompress(lr,FileAccess.COMPRESSION_DEFLATE);var o:=0;var L:Array=js.ma;var M:=[]
	for i in L.size():
		var nv:=int(L[i][0]);var ni:=int(L[i][1]);var mu:=int(L[i][2])==1;var tam:=nv*(44+(28 if mu else 0))+ni*4
		if i<2:
			var A:=[];A.resize(Mesh.ARRAY_MAX);var p:=o;var f:=F6
			A[Mesh.ARRAY_VERTEX]=d.slice(p,p+nv*12).to_vector3_array();p+=nv*12
			A[Mesh.ARRAY_NORMAL]=d.slice(p,p+nv*12).to_vector3_array();p+=nv*12
			A[Mesh.ARRAY_TEX_UV]=d.slice(p,p+nv*8).to_vector2_array();p+=nv*8
			A[Mesh.ARRAY_CUSTOM0]=d.slice(p,p+nv*12).to_float32_array();p+=nv*12
			if mu:A[Mesh.ARRAY_CUSTOM1]=d.slice(p,p+nv*16).to_float32_array();p+=nv*16;A[Mesh.ARRAY_CUSTOM2]=d.slice(p,p+nv*12).to_float32_array();p+=nv*12;f=F7
			A[Mesh.ARRAY_INDEX]=d.slice(p,p+ni*4).to_int32_array();var m:=ArrayMesh.new();m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A,[],{},f);m.custom_aabb=AABB(Vector3(-4,-1,-4),Vector3(8,8,8));M.append(m)
		o+=tam
	var an:Dictionary=js.get("an",{});var rz:=int(js.get("rz",-1));var f0:int=int(an.idl[0]) if an.has("idl") else 0;var cu:=Vector3(0,21,0)
	if rz>=0:var q0:=o+(f0*nr*3+rz*3+1)*8;cu=Vector3(d.decode_half(q0),d.decode_half(q0+2),d.decode_half(q0+4)) ## donde tiene el cuello en reposo
	return {cue=cu,m=M[-1] if basta(n) else M[0],fina=M[0],lig=M[-1],t=ImageTexture.create_from_image(Image.create_from_data(nr*3,nc,false,Image.FORMAT_RGBAH,d.slice(o))),nc=nc,esc=float(js.get("esc",1.)),alto=float(js.get("alto",30.)),an=js.get("an",{}),rz=int(js.get("rz",-1)),paso=js.get("paso",{})}
## ---------------------------------------------------------------- texturas y materiales comunes
static func capas(n:String)->Texture2DArray: ## tira vertical (WebP) -> capas con niveles lejanos. Van como .dat para que viajen enteras en el APK
	var im:=Image.new();im.load_webp_from_buffer(FileAccess.get_file_as_bytes("res://gfx3/%s.dat"%n));im.convert(Image.FORMAT_RGB8);var L:Array[Image]=[];var w:=im.get_width()
	for i in im.get_height()/w:var q:=im.get_region(Rect2i(0,i*w,w,w));q.generate_mipmaps();L.append(q)
	var t:=Texture2DArray.new();t.create_from_images(L);return t
static func suelo_t()->Texture2DArray:
	if SU==null:SU=capas("suelos")
	return SU
static func muro_t()->Texture2DArray:
	if MU==null:MU=capas("muros")
	return MU
static func img(n:String)->Texture2D:
	var i:=Image.new();i.load_png_from_buffer(FileAccess.get_file_as_bytes("res://gfx3/%s.dat"%n));i.generate_mipmaps();return ImageTexture.create_from_image(i)
static func mat(n:String)->ShaderMaterial: ## un material por uso, compartido
	if MT.has(n):return MT[n]
	var m:=ShaderMaterial.new();m.shader=load("res://shaders/%s3.gdshader"%n)
	match n:
		"suelo":m.set_shader_parameter("sue",suelo_t());m.set_shader_parameter("mur",muro_t())
		"muro","pieza":m.set_shader_parameter("mur",muro_t())
		"hueco":m.set_shader_parameter("atl",img("huecos"));m.set_shader_parameter("atll",img("huecos_l"));var J_=JSON.parse_string(FileAccess.get_file_as_string("res://gfx3/huecos.json"));m.set_shader_parameter("neo",Vector3(J_.nc,J_.nf,J_.c.rs0[1]*J_.nc+J_.c.rs0[0]))
		"hoja":m.set_shader_parameter("hoj",img("hojas"))
	MT[n]=m;return m
## ---------------------------------------------------------------- piezas
static func hay(n:String)->bool:
	if n.begins_with("rot_"):return n.substr(4) in ROT
	if IX.is_empty():
		var b:=FileAccess.get_file_as_bytes("res://m3/piezas.dat");var lj:=b.decode_u32(0);IX=JSON.parse_string(b.slice(12,12+lj).get_string_from_utf8());DP=b.slice(12+lj).decompress(b.decode_u32(8),FileAccess.COMPRESSION_DEFLATE)
	return IX.has(n)
const ROT:=["bar","archivo","yamina","mercado","pena","hospital","taller","cafe","libros","telas","discos","portal","barbero","churros","ultra","teteria","portal_real","motos","chiringo","casa_abuela"] ## letreros de las puertas, por orden en huecos3.py
static func rotulo(n:String)->ArrayMesh: ## tablilla con el nombre del sitio, encima de la puerta
	var k:=ROT.find(n.substr(4));if k<0:return null
	var J:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://gfx3/huecos.json"));var c:Array=J.c["rs%d"%(6+k/5)];var nc:=float(J.nc);var nf:=float(J.nf);var u0:float=(float(c[0])+.02)/nc;var u1:float=(float(c[0])+.98)/nc;var v0:float=(float(c[1])+((k%5)*16.+.6)/80.)/nf;var v1:float=(float(c[1])+((k%5)*16.+15.4)/80.)/nf
	var m:=ArrayMesh.new();var A:=[];A.resize(Mesh.ARRAY_MAX);var P:=PackedVector3Array();var N:=PackedVector3Array();var U:=PackedVector2Array();var C:=PackedFloat32Array();var w:=1.42;var q:=func(p:Array,r:Array,g:float)->void:
		var no:Vector3=(p[1]-p[0]).cross(p[3]-p[0]).normalized()
		for i in [0,2,1,0,3,2]:P.append(p[i]);N.append(no);U.append(r[i]);C.append_array([g,g,g,128.])
	var R:=[Vector2(u0,v1),Vector2(u1,v1),Vector2(u1,v0),Vector2(u0,v0)];var o:=Vector2(lerpf(u0,u1,.01),lerpf(v0,v1,.5));var O:=[o,o,o,o]
	q.call([Vector3(-w,0,.12),Vector3(w,0,.12),Vector3(w,.84,.0),Vector3(-w,.84,.0)],R,255.)
	q.call([Vector3(-w,.84,.0),Vector3(w,.84,.0),Vector3(w,.84,-.16),Vector3(-w,.84,-.16)],O,235.)
	for s in [-1.,1.]:
		var a:=[Vector3(s*w,0,.12),Vector3(s*w,0,-.16),Vector3(s*w,.84,-.16),Vector3(s*w,.84,0.)]
		if s<0:a=[a[1],a[0],a[3],a[2]]
		q.call(a,O,150.)
	A[Mesh.ARRAY_VERTEX]=P;A[Mesh.ARRAY_NORMAL]=N;A[Mesh.ARRAY_TEX_UV]=U;A[Mesh.ARRAY_CUSTOM0]=C;m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A,[],{},Mesh.ARRAY_CUSTOM_RGBA_FLOAT<<Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT);m.surface_set_material(0,mat("hueco"));return m
static func pieza(n:String)->ArrayMesh:
	if PI_.has(n):return PI_[n]
	if n.begins_with("rot_"):PI_[n]=rotulo(n);return PI_[n]
	if not hay(n):PI_[n]=null;return null
	var q:Array=IX[n];var o:=int(q[0]);var m:=ArrayMesh.new()
	for s in 2:
		var nv:=int(q[1+s*2]);var ni:=int(q[2+s*2])
		if nv==0:continue
		o=mete(m,DP,o,nv,ni,s==1,"pieza" if s==0 else "hoja")
	PI_[n]=m;return m
static func alto(n:String)->float:return float(IX[n][9]) if hay(n) else 1.
static var IDX:=PackedInt32Array()
static func indi(n:int)->PackedInt32Array: ## todos son cuadros: los indices no hace falta guardarlos
	if IDX.size()<n:
		var k:=IDX.size()/6;IDX.resize(maxi(n,60000)/6*6+6)
		for i in range(k,IDX.size()/6):var o:=i*6;var v:=i*4;IDX[o]=v;IDX[o+1]=v+2;IDX[o+2]=v+1;IDX[o+3]=v;IDX[o+4]=v+3;IDX[o+5]=v+2
	return IDX.slice(0,n)
static func mete(m:ArrayMesh,d:PackedByteArray,o:int,nv:int,ni:int,uv:bool,ma:String,so:=false)->int:
	var A:=[];A.resize(Mesh.ARRAY_MAX)
	A[Mesh.ARRAY_VERTEX]=d.slice(o,o+nv*12).to_vector3_array();o+=nv*12
	A[Mesh.ARRAY_NORMAL]=d.slice(o,o+nv*12).to_vector3_array();o+=nv*12
	A[Mesh.ARRAY_CUSTOM0]=d.slice(o,o+nv*16).to_float32_array();o+=nv*16
	if so:o+=nv*16
	if uv:A[Mesh.ARRAY_TEX_UV]=d.slice(o,o+nv*8).to_vector2_array();o+=nv*8
	if so:A[Mesh.ARRAY_INDEX]=indi(ni)
	else:A[Mesh.ARRAY_INDEX]=d.slice(o,o+ni*4).to_int32_array();o+=ni*4
	m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A,[],{},FC);m.surface_set_material(m.get_surface_count()-1,mat(ma));return o
## lo mismo, en rebanadas de unas 4500 caras: se preparan en otro hilo y entran de una en una para no dar tirones
static func rebana(d:PackedByteArray)->Array:
	var R:=[];var o:=0;const MX:=4500
	for s in 2:
		if o>=d.size():break
		var n:=d.decode_u32(o);o+=4;var uv:=s==1;var nv:=n*4;var i:=0
		while i<n:
			var k:=mini(MX,n-i);var a:=i*4;var b:=(i+k)*4;var A:=[];A.resize(Mesh.ARRAY_MAX);var p:=o
			A[Mesh.ARRAY_VERTEX]=d.slice(p+a*12,p+b*12).to_vector3_array();p+=nv*12
			A[Mesh.ARRAY_NORMAL]=d.slice(p+a*12,p+b*12).to_vector3_array();p+=nv*12
			A[Mesh.ARRAY_CUSTOM0]=d.slice(p+a*16,p+b*16).to_float32_array();p+=nv*16
			p+=nv*16 ## el solar: lo usaba la 3.1
			if uv:A[Mesh.ARRAY_TEX_UV]=d.slice(p+a*8,p+b*8).to_vector2_array()
			A[Mesh.ARRAY_INDEX]=indi(k*6);R.append([A,"muro" if s==0 else "hueco"]);i+=k
		o+=nv*(64 if uv else 56)
	return R
static func pon_reb(m:ArrayMesh,r:Array)->void:m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,r[0],[],{},FC);m.surface_set_material(m.get_surface_count()-1,mat(r[1]))
## un trozo ya descomprimido de la ciudad
static func trozo(d:PackedByteArray,so:=false)->ArrayMesh:
	var m:=ArrayMesh.new();var o:=0
	for s in 2:
		if o>=d.size():break
		var n:=d.decode_u32(o);o+=4
		if n>0:o=mete(m,d,o,n*4,n*6,s==1,"muro" if s==0 else "hueco",so)
	return m
