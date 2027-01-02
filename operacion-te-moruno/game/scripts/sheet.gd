class_name Sheet
## Hoja de sprites entintados: textura + recortes por animacion.
static var C:={};static var OB:Texture2D;static var OJ:={}
static func json(p:String)->Dictionary: return JSON.parse_string(FileAccess.get_file_as_string(p))
static func get_c(id:String)->Dictionary:
	if not C.has(id):
		var j:=json("res://chars/%s.json"%id);j["tex"]=load("res://chars/%s.webp"%id);C[id]=j
	return C[id]
static func free_unused(keep:Array)->void:
	for k in C.keys():
		if not k in keep:C.erase(k)
static func ob(n:String)->AtlasTexture:
	if OB==null:OB=load("res://ui/objetos.png");OJ=json("res://ui/objetos.json")
	var a:=AtlasTexture.new();a.atlas=OB;var r:Array=OJ[n];a.region=Rect2(r[0],r[1],r[2],r[3]);a.filter_clip=true;return a
static func piv(n:String)->Vector2:
	if OB==null:ob(n)
	return Vector2(OJ[n][4],OJ[n][5])
static func rot(s:Sprite2D,n:String)->void: ## al darle la vuelta al coche, su letrero se sigue leyendo bien
	if s.scale.x>0. or not n in["taxi","furgo"]:return
	var R:=Rect2(291,2,71,20) if n=="taxi" else Rect2(30,32,316,98)
	var q:=Sprite2D.new();var a:=AtlasTexture.new();a.atlas=OB;a.region=Rect2(OJ[n][0]+R.position.x,OJ[n][1]+R.position.y,R.size.x,R.size.y);q.texture=a;q.centered=false;q.flip_h=true;q.position=R.position-piv(n);s.add_child(q)
static func spr(n:String,sc:=1.)->Sprite2D: ## sprite de objeto con su pivote
	var s:=Sprite2D.new();s.texture=ob(n);s.centered=false;s.offset=-piv(n);s.scale=Vector2.ONE*sc;return s
