class_name Mapa
## Un mapa en casillas de 16 px: la ciudad real, la alterada, una mazmorra o los interiores
var id:="";var w:=0;var h:=0;var js:={};var col:=PackedByteArray();var ter:=PackedByteArray();var reg:=PackedByteArray();var cal:=PackedByteArray()
var ciudad:=false;var sucio:=false;var mini:ImageTexture=null
var oc:={} ## casilla -> cosa que la ocupa
static var cache:={}
static func de(n:String)->Mapa:
	if n in["r","a"] and cache.has(n):
		return cache[n]
	var m:=Mapa.new();m.carga(n)
	if n in["r","a"]:cache[n]=m
	return m
func carga(n:String)->void:id=n;ciudad=n in["r","a"];_lee_mapa(n)
func den(x:int,y:int)->bool:return x>=0 and y>=0 and x<w and y<h
func c(x:int,y:int)->int:return col[y*w+x] if den(x,y) else 1
func te(x:int,y:int)->int:return ter[y*w+x] if den(x,y) else 0
func re(x:int,y:int)->int:return reg[y*w+x] if den(x,y) else 0
func calle(x:int,y:int)->String:
	if cal.is_empty() or not den(x,y):return ""
	var i:=cal.decode_u16((y*w+x)*2);var L:Array=js.calles;return str(L[i]) if i<L.size() else ""
var par:={};var hondo:={} ## suelos puestos sobre la marcha: puente, seco. hondo: casillas con agua que se puede vaciar
func pon(x:int,y:int,que:String,k:int)->void:
	if den(x,y):col[y*w+x]=k;ter[y*w+x]=7;par[Vector2i(x,y)]=que;hondo.erase(Vector2i(x,y));sucio=true
var tj:=PackedByteArray();var ES:={} ## tejados por donde se anda (octavos de casilla) y escaleras por cuadros de 256 px: [pie, hacia fuera, alto]
func lee_tejados()->void:
	if not tj.is_empty() or not ciudad:return
	var b:=FileAccess.get_file_as_bytes("res://mapa/r_az.dat");var a:=b.decode_u32(0);var l:=b.decode_u32(4);var k:=b.decode_u32(8);tj=b.slice(16,16+k).decompress(a*l,FileAccess.COMPRESSION_DEFLATE);tjw=a;tjh=l
	var J_:Dictionary=JSON.parse_string(b.slice(16+k).decompress(b.decode_u32(12),FileAccess.COMPRESSION_DEFLATE).get_string_from_utf8());AN=J_.a.map(func(x):return [Vector2(x[0],x[1])*.16,float(x[2])*.16])
	for e in J_.e:
		var p:=Vector2(e[0],e[1])*.16;var g:=deg_to_rad(float(e[2]));var q:=Vector2i(int(p.x)>>8,int(p.y)>>8)
		if not ES.has(q):ES[q]=[]
		ES[q].append([p,Vector2(sin(g),cos(g)),float(e[3])*.16])
var AN:=[];var tjw:=0;var tjh:=0
func te_al(x:int,y:int)->float:return tj[y*tjw+x]*2. if x>=0 and y>=0 and x<tjw and y<tjh else 0. ## altura en pixeles del suelo del tejado, 0 si no se pisa
func te_en(p:Vector2)->float:return te_al(floori(p.x/16.),floori(p.y/16.))
func escaleras(q:Vector2,r:float)->Array:
	var o:=[];var c:=Vector2i(int(q.x)>>8,int(q.y)>>8)
	for y in range(-1,2):for x in range(-1,2):for e in ES.get(c+Vector2i(x,y),[]):if e[0].distance_to(q)<r:o.append(e)
	return o
static func ce(p:Vector2)->Vector2i:return Vector2i(floori(p.x/16.),floori(p.y/16.))
static func px(v:Vector2i)->Vector2:return Vector2(v.x*16+8,v.y*16+10)
func dibuja_mini()->ImageTexture: ## plano de la ciudad en miniatura
	if mini:return mini
	var P:=[Color("1c4878"),Color("3478a0"),Color("e8d090"),Color("948068"),Color("b89868"),Color("58a048"),Color("5c5868"),Color("a8a098"),Color("d87850"),Color("3478a0"),Color("887c74"),Color("2c7040"),Color("705c50"),Color("c8a870"),Color("b06848"),Color("88a050"),Color("48a058"),Color("c8c0b0"),Color("a89478"),Color("180830"),Color("887060"),Color("3c7890")]
	var a:=PackedByteArray();a.resize(w*h*3);var K:=[]
	for q in P:K.append([q.r8,q.g8,q.b8])
	for i in w*h:
		var q:Array=K[mini_t(ter[i],K.size())];a[i*3]=q[0];a[i*3+1]=q[1];a[i*3+2]=q[2]
	mini=ImageTexture.create_from_image(Image.create_from_data(w,h,false,Image.FORMAT_RGB8,a));return mini
static func mini_t(a:int,b:int)->int:return a if a<b else 0
# ==================================================================== lectura: casillas, piezas y farolas
var PZ:={};var LA:={}
func _lee_mapa(n:String)->void:
	var b:=FileAccess.get_file_as_bytes("res://mapa/%s.dat"%n);w=b.decode_u32(0);h=b.decode_u32(4);js=JSON.parse_string(FileAccess.get_file_as_string("res://mapa/%s.json"%n));var B:=[];var p:=32;var T_:=[w*h*32,int(js.np)*8,w*h,w*h,w*h,w*h*2]
	for i in 6:
		var k:=b.decode_u32(8+i*4);B.append(b.slice(p,p+k).decompress(T_[i],FileAccess.COMPRESSION_DEFLATE) if T_[i]>0 and i>0 else PackedByteArray());p+=k
	col=B[2];ter=B[3];reg=B[4];cal=B[5]
	for i in int(js.np): ## piezas repartidas en cuadros de 128 px
		var k:String=js.piezas[B[1].decode_s16(i*8)];var x:int=B[1].decode_s16(i*8+2);var y:int=B[1].decode_s16(i*8+4);var o:int=B[1].decode_s16(i*8+6);var q:=Vector2i(x>>7,y>>7)
		if not PZ.has(q):PZ[q]=[]
		PZ[q].append([k,Vector2(x,y),o*.001 if ciudad else 0.])
	if js.has("ent"):
		for e in js.ent:if e.t=="hondo":hondo[Vector2i(int(e.x),int(e.y))]=1
	for l in js.luces if ciudad else []:
		var q:=Vector2i(int(l[0])>>7,int(l[1])>>7)
		if not LA.has(q):LA[q]=[]
		LA[q].append(l)
