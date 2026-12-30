class_name Data
# Carga los luchadores (tablas horneadas) y los deja en arrays de enteros para la simulacion.
const IDS:=["fran","joserra","nacho","jose","joaquin","mimoun","habiba","joni","issa","samuel","vijay","casero"]
const AN:=["idle","walk","back","crouch","stand","pre","up","apex","down","land","flipF","dashF","dashB","block","cblock","ablock","hitH","hitHH","hitG","hitGH","hitC","air1","air2","air3","bounce","ground","getup","trip","dizzy","crush","win1","win2","intro","lose"]
enum{IDLE,WALK,BACK,CROUCH,STAND,PRE,UP,APEX,DOWN,LAND,FLIP,DASHF,DASHB,BLOCK,CBLOCK,ABLOCK,HITH,HITHH,HITG,HITGH,HITC,AIR1,AIR2,AIR3,BOUNCE,GROUND,GETUP,TRIP,DIZZY,CRUSH,WIN1,WIN2,INTRO,LOSE}
class Move:
	var n:String;var nm:String;var vo:String;var tot:int;var sq:PackedInt32Array;var h:=[];var mv:=[];var inv:=[];var arm:=[];var pj:=[];var air:int;var can:int;var cost:int;var flash:int;var trail:int;var thru:int;var turn:int;var refl:=[];var shake:=[];var buf:=[];var steal:int;var cine:int;var taunt:int;var thr:=[];var cat:=[];var scr:={};var sf:String;var last:=0;var first:=99
class Fighter:
	var id:String;var p:Dictionary;var fr:=[];var an:=[];var nm:PackedInt32Array;var mv:=[];var pj:=[];var ix:={}
static var cache:={}
static func it(a:Array)->Array:
	var r:=[]
	for x in a:r.append(it(x) if x is Array else (int(x) if x is float else x))
	return r
static func flat(a:Array)->PackedInt32Array:
	var r:=PackedInt32Array()
	for x in a:
		for i in int(x[1]):r.append(int(x[0]))
	return r
static func di(d:Dictionary)->Dictionary:
	var r:={}
	for k in d:
		var v:Variant=d[k];r[k]=int(v) if v is float else (it(v) if v is Array else v)
	return r
static func get_f(id:String)->Fighter:
	if cache.has(id):return cache[id]
	var J:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://chars/%s.json"%id));var f:=Fighter.new();f.id=id;f.p=di(J.p)
	for x in J.fr:f.fr.append(PackedInt32Array(it(x)))
	for n in AN:f.an.append(flat(J.an[n]))
	f.nm=PackedInt32Array(it(J.nm))
	for q in J.pj:f.pj.append(di(q))
	for d in J.mv:
		var m:=Move.new();m.n=d.n;m.nm=d.nm;m.vo=d.vo;m.tot=int(d.tot);m.sq=flat(d.an);m.sf=d.sf
		for h in d.h:var q:=di(h);m.h.append(q);m.last=maxi(m.last,q.t1);m.first=mini(m.first,q.t0)
		m.mv=it(d.mv);m.inv=it(d.inv);m.arm=it(d.arm);m.pj=it(d.pj);m.refl=it(d.refl);m.shake=it(d.shake);m.buf=it(d.buf)
		for k in["air","can","cost","flash","trail","thru","turn","steal","cine","taunt"]:m.set(k,int(d[k]))
		if d.has("thr"):m.thr=it(d.thr)
		if d.has("cat"):m.cat=it(d.cat)
		if d.has("scr"):m.scr=di(d.scr)
		for x in m.pj:m.first=mini(m.first,x[0]);m.last=maxi(m.last,x[0])
		f.ix[m.n]=f.mv.size();f.mv.append(m)
	cache[id]=f;return f
