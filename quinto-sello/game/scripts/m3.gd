class_name M3
## Mallas de la version 3: figuras con huesos en textura (tools/malla.py), piezas fijas (tools/piezas3.py) y trozos de ciudad (tools/mundo3.py)
static var F:={};static var IX:={};static var DP:=PackedByteArray();static var PI_:={};static var MU:Texture2DArray=null;static var SU:Texture2DArray=null;static var MT:={};static var KP:={}
const FC:=Mesh.ARRAY_CUSTOM_RGBA_FLOAT<<Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT;const FC1:=Mesh.ARRAY_CUSTOM_RGBA_FLOAT<<Mesh.ARRAY_FORMAT_CUSTOM1_SHIFT
static var LU:=1. ## claridad del momento, para el humo y el polvo
static func lee(n:String)->Dictionary:
	if F.has(n):return F[n]
	var r:="res://m3/%s.dat"%n
	if not FileAccess.file_exists(r):F[n]={};return F[n]
	var b:=FileAccess.get_file_as_bytes(r);var nv:=b.decode_u32(0);var ni:=b.decode_u32(4);var nr:=b.decode_u32(8);var nc:=b.decode_u32(12);var lj:=b.decode_u32(16);var lr:=b.decode_u32(20);var js:Dictionary=JSON.parse_string(b.slice(24,24+lj).get_string_from_utf8());var d:=b.slice(24+lj).decompress(lr,FileAccess.COMPRESSION_DEFLATE);var A:=[];A.resize(Mesh.ARRAY_MAX);var o:=0
	A[Mesh.ARRAY_VERTEX]=d.slice(o,o+nv*12).to_vector3_array();o+=nv*12
	A[Mesh.ARRAY_NORMAL]=d.slice(o,o+nv*12).to_vector3_array();o+=nv*12
	A[Mesh.ARRAY_TEX_UV]=d.slice(o,o+nv*8).to_vector2_array();o+=nv*8
	A[Mesh.ARRAY_CUSTOM0]=d.slice(o,o+nv*16).to_float32_array();o+=nv*16
	A[Mesh.ARRAY_INDEX]=d.slice(o,o+ni*4).to_int32_array();o+=ni*4
	var m:=ArrayMesh.new();m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A,[],{},FC);m.custom_aabb=AABB(Vector3(-4,-1,-4),Vector3(8,8,8))
	var t:=ImageTexture.create_from_image(Image.create_from_data(nr*3,nc,false,Image.FORMAT_RGBAH,d.slice(o)))
	F[n]={m=m,t=t,nc=nc,esc=float(js.get("esc",1.)),alto=float(js.get("alto",30.)),an=js.get("an",{}),rz=int(js.get("rz",-1)),paso=js.get("paso",{})};return F[n]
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
		"hueco":m.set_shader_parameter("atl",img("huecos"));m.set_shader_parameter("atll",img("huecos_l"))
		"hoja":m.set_shader_parameter("hoj",img("hojas"))
	MT[n]=m;return m
## ---------------------------------------------------------------- piezas
static func hay(n:String)->bool:
	if IX.is_empty():
		var b:=FileAccess.get_file_as_bytes("res://m3/piezas.dat");var lj:=b.decode_u32(0);IX=JSON.parse_string(b.slice(12,12+lj).get_string_from_utf8());DP=b.slice(12+lj).decompress(b.decode_u32(8),FileAccess.COMPRESSION_DEFLATE)
	return IX.has(n)
static func pieza(n:String)->ArrayMesh:
	if PI_.has(n):return PI_[n]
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
	if so:A[Mesh.ARRAY_CUSTOM1]=d.slice(o,o+nv*16).to_float32_array();o+=nv*16
	if uv:A[Mesh.ARRAY_TEX_UV]=d.slice(o,o+nv*8).to_vector2_array();o+=nv*8
	if so:A[Mesh.ARRAY_INDEX]=indi(ni)
	else:A[Mesh.ARRAY_INDEX]=d.slice(o,o+ni*4).to_int32_array();o+=ni*4
	m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A,[],{},FC|(FC1 if so else 0));m.surface_set_material(m.get_surface_count()-1,mat(ma));return o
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
			A[Mesh.ARRAY_CUSTOM1]=d.slice(p+a*16,p+b*16).to_float32_array();p+=nv*16
			if uv:A[Mesh.ARRAY_TEX_UV]=d.slice(p+a*8,p+b*8).to_vector2_array()
			A[Mesh.ARRAY_INDEX]=indi(k*6);R.append([A,"muro" if s==0 else "hueco"]);i+=k
		o+=nv*(64 if uv else 56)
	return R
static func pon_reb(m:ArrayMesh,r:Array)->void:m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,r[0],[],{},FC|FC1);m.surface_set_material(m.get_surface_count()-1,mat(r[1]))
## un trozo ya descomprimido de la ciudad
static func trozo(d:PackedByteArray,so:=false)->ArrayMesh:
	var m:=ArrayMesh.new();var o:=0
	for s in 2:
		if o>=d.size():break
		var n:=d.decode_u32(o);o+=4
		if n>0:o=mete(m,d,o,n*4,n*6,s==1,"muro" if s==0 else "hueco",so)
	return m
