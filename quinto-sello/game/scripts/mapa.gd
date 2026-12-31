class_name Mapa
## Un mapa en casillas de 16 px: la ciudad real, la alterada, una mazmorra o los interiores
var id:="";var w:=0;var h:=0;var js:={};var suelo:=PackedByteArray();var alto:=PackedByteArray();var col:=PackedByteArray();var ter:=PackedByteArray();var reg:=PackedByteArray();var cal:=PackedByteArray()
var ts:ImageTexture;var ta:ImageTexture;var as_:Texture2D;var ao_:Texture2D;var cs:=64;var ciudad:=false;var sucio:=false;var mini:ImageTexture=null
var oc:={} ## casilla -> cosa que la ocupa
static var cache:={}
static func de(n:String)->Mapa:
	if n in["r","a"] and cache.has(n):
		var c:Mapa=cache[n];c.oc={};return c
	var m:=Mapa.new();m.carga(n)
	if n in["r","a"]:cache[n]=m
	return m
func carga(n:String)->void:
	id=n;ciudad=n in["r","a"];var b:=FileAccess.get_file_as_bytes("res://mapa/%s.dat"%n);w=b.decode_u32(0);h=b.decode_u32(4);var B:=[];var p:=32
	for i in 6:
		var k:=b.decode_u32(8+i*4);B.append(b.slice(p,p+k).decompress(w*h*[2,2,1,1,1,2][i],FileAccess.COMPRESSION_DEFLATE));p+=k
	suelo=B[0];alto=B[1];col=B[2];ter=B[3];reg=B[4];cal=B[5];js=JSON.parse_string(FileAccess.get_file_as_string("res://mapa/%s.json"%n))
	ts=ImageTexture.create_from_image(Image.create_from_data(w,h,false,Image.FORMAT_RG8,suelo));ta=ImageTexture.create_from_image(Image.create_from_data(w,h,false,Image.FORMAT_RG8,alto));as_=_png(n+"_s");ao_=_png(n+"_o");cs=as_.get_width()/16
func _png(n:String)->Texture2D:
	var i:=Image.new();i.load_png_from_buffer(FileAccess.get_file_as_bytes("res://mapa/%s.dat"%n));return ImageTexture.create_from_image(i)
func den(x:int,y:int)->bool:return x>=0 and y>=0 and x<w and y<h
func c(x:int,y:int)->int:return col[y*w+x] if den(x,y) else 1
func te(x:int,y:int)->int:return ter[y*w+x] if den(x,y) else 0
func re(x:int,y:int)->int:return reg[y*w+x] if den(x,y) else 0
func calle(x:int,y:int)->String:
	if cal.is_empty() or not den(x,y):return ""
	var i:=cal.decode_u16((y*w+x)*2);var L:Array=js.calles;return str(L[i]) if i<L.size() else ""
func casilla(x:int,y:int)->int:return suelo.decode_u16((y*w+x)*2) if den(x,y) else 0
func pon(x:int,y:int,n:int,k:int)->void: ## cambia el suelo y su paso
	if den(x,y):
		suelo.encode_u16((y*w+x)*2,n);col[y*w+x]=k;sucio=true
func refresca()->void:
	if sucio:
		sucio=false;ts.update(Image.create_from_data(w,h,false,Image.FORMAT_RG8,suelo))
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
