class_name Mapa
## Un mapa en casillas de 16 px: la ciudad real, la alterada, una mazmorra o los interiores
var id:="";var w:=0;var h:=0;var js:={};var suelo:=PackedByteArray();var alto:=PackedByteArray();var col:=PackedByteArray();var ter:=PackedByteArray();var reg:=PackedByteArray();var cal:=PackedByteArray()
var ts:ImageTexture;var ta:ImageTexture;var as_:Texture2D;var ao_:Texture2D;var cs:=64;var ciudad:=false;var sucio:=false;var mini:ImageTexture=null
var oc:={} ## casilla -> cosa que la ocupa
static var cache:={}
static func de(n:String)->Mapa:
	if n in["r","a"] and cache.has(n):
		return cache[n]
	var m:=Mapa.new();m.carga(n)
	if n in["r","a"]:cache[n]=m
	return m
func carga(n:String)->void:
	id=n;ciudad=n in["r","a"]
	if ciudad:_ciudad(n);return
	var b:=FileAccess.get_file_as_bytes("res://mapa/%s.dat"%n);w=b.decode_u32(0);h=b.decode_u32(4);var B:=[];var p:=32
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
# ==================================================================== la ciudad: suelo por trozos, piezas y alturas
const CH:=512
var alt:ImageTexture=null;var altb:=PackedByteArray();var PZ:={};var LA:={};var nt:=Vector2i.ZERO;var ixt:=PackedInt32Array();var tz:={};var pend:={};var hechos:=[];var cerr:=Mutex.new()
static var PD:={}
func _ciudad(n:String)->void:
	var b:=FileAccess.get_file_as_bytes("res://mapa/%s.dat"%n);w=b.decode_u32(0);h=b.decode_u32(4);js=JSON.parse_string(FileAccess.get_file_as_string("res://mapa/%s.json"%n));var B:=[];var p:=32;var T_:=[w*h*32,int(js.np)*8,w*h,w*h,w*h,w*h*2]
	for i in 6:
		var k:=b.decode_u32(8+i*4);B.append(b.slice(p,p+k).decompress(T_[i],FileAccess.COMPRESSION_DEFLATE));p+=k
	altb=B[0];col=B[2];ter=B[3];reg=B[4];cal=B[5];alt=ImageTexture.create_from_image(Image.create_from_data(w*4,h*4,false,Image.FORMAT_RG8,altb))
	if PD.is_empty():PD=JSON.parse_string(FileAccess.get_file_as_string("res://gfx/props.json"))
	for i in int(js.np): ## piezas repartidas en cuadros de 128 px
		var k:String=js.piezas[B[1].decode_s16(i*8)];var x:int=B[1].decode_s16(i*8+2);var y:int=B[1].decode_s16(i*8+4);var o:int=B[1].decode_s16(i*8+6);var q:=Vector2i(x>>7,y>>7)
		if not PZ.has(q):PZ[q]=[]
		PZ[q].append([k,Vector2(x,y),float(y+o),PD[k]])
	for l in js.luces:
		var q:=Vector2i(int(l[0])>>7,int(l[1])>>7)
		if not LA.has(q):LA[q]=[]
		LA[q].append(l)
	var f:=FileAccess.open("res://mapa/%s_t.dat"%n,FileAccess.READ);nt=Vector2i(f.get_32(),f.get_32());ixt=f.get_buffer(nt.x*nt.y*16).to_int32_array()
func _lee(q:Vector2i)->Array:
	var f:=FileAccess.open("res://mapa/%s_t.dat"%id,FileAccess.READ);var i:=(q.y*nt.x+q.x)*4;var o:=[null,null]
	for k in 2:
		if ixt[i+k*2+1]>0:
			f.seek(ixt[i+k*2]);var im:=Image.new();im.load_webp_from_buffer(f.get_buffer(ixt[i+k*2+1]));if im.get_format()!=Image.FORMAT_RGBA8:im.convert(Image.FORMAT_RGBA8)
			o[k]=im
	return o
func _tarea(q:Vector2i)->void:
	var o:=_lee(q);cerr.lock();hechos.append([q,o]);cerr.unlock()
## deja listos los trozos que hacen falta para ver r (en pixeles). ya: sin esperar
func trozos(r:Rect2,ya:=false)->Array:
	var o:=[];cerr.lock();var H:=hechos.slice(0,2 if not ya else hechos.size());hechos=hechos.slice(H.size());cerr.unlock()
	for x in H:_mete(x[0],x[1])
	var g:=r.grow(200.)
	for y in range(maxi(0,int(g.position.y)/CH),mini(nt.y-1,int(g.end.y)/CH)+1):
		for x in range(maxi(0,int(g.position.x)/CH),mini(nt.x-1,int(g.end.x)/CH)+1):
			var q:=Vector2i(x,y);var dentro:=Rect2(q*CH,Vector2(CH,CH)).intersects(r)
			if tz.has(q):
				if dentro:o.append(q)
			elif ya and dentro:_mete(q,_lee(q));o.append(q)
			elif not pend.has(q):pend[q]=WorkerThreadPool.add_task(_tarea.bind(q))
	if tz.size()>14:
		var c:=r.get_center()/CH-Vector2(.5,.5)
		for q in tz.keys():if Vector2(q).distance_to(c)>2.6:tz.erase(q)
	return o
func _mete(q:Vector2i,o:Array)->void:
	if pend.has(q):
		WorkerThreadPool.wait_for_task_completion(pend[q]);pend.erase(q)
	tz[q]=[ImageTexture.create_from_image(o[0]) if o[0] else null,ImageTexture.create_from_image(o[1]) if o[1] else null]
func suelta()->void:tz={}
func hg(x:int,y:int,k:int)->int:return altb[(y*w*4+x)*2+k] if x>=0 and y>=0 and x<w*4 and y<h*4 else 0
func a_la_sombra(p:Vector2,sol:Vector2)->bool: ## esta tapado del sol este punto?
	for i in 9:
		var z_:=i*9.+3.;var q:=p-sol*z_;var x:=int(q.x)>>2;var y:=int(q.y)>>2
		if maxi(hg(x,y,0),hg(x,y,1))>z_+9.:return true
	return false
