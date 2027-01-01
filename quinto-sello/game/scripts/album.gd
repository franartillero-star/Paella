class_name Album
## Album de cromos de Melilla, sobres, ropa y motos que se ganan. Es del movil, no de la partida: vale para todas
const PAG:=["SITIOS","VECINOS","BICHOS","JEFES","LOS CINCO"]
const GEN:=["mohamed","karim","anselmo","abuela","yamina","abdel","raquel","vijay","samuel","pescador","legion","chaval","chavala","senor","taxista","enfermera","paco","encarni","mimuna","hamed","pepe","toni","marga","salomon","pura","loli","piston","nora","dani","yas","ruben","colono","panadera","nina","sereno","torero","aguador"]
const ROP:=["DE DIARIO","DE GALA","DE FERIA","DE PLAYA","DEL BARRIO"]
const MOT:=["ROJA","AZUL","NEGRA","ROSA","DORADA","VERDE"]
## como se gana cada cosa: [cuanto hace falta, lo que se dice]
const PRE:={ropa1=[1,"Acabad la aventura."],ropa2=[3,"Medalla en tres retos del día."],ropa3=[12,"Encontrad doce sitios de Melilla."],ropa4=[3,"Dejad en calma tres barrios."],
mot1=[3,"Haced tres recados a los vecinos."],mot2=[1,"Medalla de oro en un reto del día."],mot3=[20,"Hablad con veinte vecinos."],mot4=[0,"Completad el álbum entero."],mot5=[10,"Abrid diez sobres de cromos."]}
static var d:={};static var TO:=[];static var IX:={};static var TX:Texture2D=null
static func ini()->void:
	if not d.is_empty():return
	var g=G.lee("album");d=g if g is Dictionary and g.has("c") else {c={},sob=1,ab=0,gan={},ret={},fot=0,vis={}}
	for k in["sob","ab","fot"]:d[k]=int(d.get(k,0))
	for k in["gan","ret","vis"]:if not d.get(k) is Dictionary:d[k]={}
static func graba()->void:G.guarda("album",d)
static func todos()->Array: ## [id, pagina, nombre, lo que se dice de el]
	if TO.size()>0:return TO
	var P:Array=Mapa.de("r").js.pos
	for i in P.size():TO.append(["s%d"%i,0,P[i][0],P[i][1]])
	for g in GEN:TO.append(["g_"+g,1,Guion.NOM[g],"Habla con esta persona en la calle o en su casa."])
	for b in Dat.B:if b!="ladrona":TO.append(["b_"+b,2,Dat.B[b][0],"Quítalo de en medio una vez."])
	for k in Dat.J:TO.append(["j_"+k,3,Dat.J[k][0],Dat.J[k][1]])
	for h in Dat.HE:
		for n in 5:TO.append(["f_%s%d"%[h,n],4,Dat.H[h].n+("" if n==0 else ", "+ROP[n].to_lower()),"Solo sale en los sobres." if n>0 else "Viene con el juego."])
	for i in TO.size():IX[TO[i][0]]=i
	return TO
static func de(i:String)->Array:todos();return TO[IX[i]] if IX.has(i) else ["",0,"",""]
static func tiene(i:String)->bool:return d.c.has(i)
static func cuantos(p:=-1)->Vector2i:
	var a:=0;var b:=0
	for t in todos():if p<0 or t[1]==p:b+=1;a+=int(d.c.has(t[0]))
	return Vector2i(a,b)
static func repes()->int:
	var k:=0;for i in d.c:k+=maxi(0,int(d.c[i])-1)
	return k
## ---------------------------------------------------------------- ganar cromos
static func repasa(m:Mundo)->Array: ## mira la partida y pega lo que falte; devuelve los nuevos
	ini();var e:Dictionary=m.est;var N:=[];var da:=func(i:String):if IX.has(i) and not d.c.has(i):d.c[i]=1;N.append(i)
	todos()
	if e.mapa!="des":
		for k in e.fl:
			var s:=str(k)
			if s.begins_with("v_r"):da.call("s"+s.substr(3))
			elif s.begins_with("o_") and s.length()>3:da.call("g_"+s.substr(2))
		for k in e.mis:if int(e.mis[k].s)==2:da.call("g_"+str(k))
		for k in e.ab:if str(k).begins_with("J:"):da.call("j_"+str(k).get_slice(":",2))
	for k in e.vis:if int(e.vis[k])>0:da.call("b_"+str(k))
	for k in d.vis:da.call("g_"+str(k))
	for h in Dat.HE:da.call("f_%s0"%h)
	if e.mapa!="des": ## un sobre por recado hecho y dos por barrio en calma
		var n:int=e.mis.keys().filter(func(k):return int(e.mis[k].s)==2).size()+2*m.en_calma();var y:=int(e.fl.get("sobs",0))
		if n>y:d.sob+=n-y;e.fl.sobs=n;m.hud.aviso("%s de cromos. Pausa, MÁS."%("Un sobre" if n-y==1 else "%d sobres"%(n-y)))
	if N.size()>0:graba()
	return N
static func habla(i:String)->void:ini();if i in GEN:d.vis[i]=1
static func sobre()->Array: ## abre uno: tres cromos [id, nuevo]
	ini()
	if d.sob<=0:return []
	d.sob-=1;d.ab+=1;var O:=[];var T_:=todos();var F:=T_.filter(func(t):return not d.c.has(t[0]))
	for i in 3:
		var t:Array=(F.pick_random() if F.size()>0 and randf()<(.55 if i>0 else .8) else T_.pick_random());var nu:bool=not d.c.has(t[0]);d.c[t[0]]=int(d.c.get(t[0],0))+1;O.append([t[0],nu]);F=F.filter(func(x):return x[0]!=t[0])
	graba();return O
static func cambia()->String: ## cuatro repes por uno que falte
	if repes()<4:return ""
	var F:=todos().filter(func(t):return not d.c.has(t[0]))
	if F.is_empty():return ""
	var q:=4
	for i in d.c:
		while q>0 and int(d.c[i])>1:d.c[i]=int(d.c[i])-1;q-=1
	var t:Array=F.pick_random();d.c[t[0]]=1;graba();return t[0]
## ---------------------------------------------------------------- ropa y motos
static func lleva(k:String,m:Mundo)->int: ## por donde va cada premio
	var e:Dictionary=m.est;var R:Dictionary=d.ret
	match k:
		"ropa1":return int(e.fl.has("fin") or int(e.get("vuel",1))>1)
		"ropa2":return int(R.get("tot",0))
		"ropa3":return cuantos(0).x
		"ropa4":return m.en_calma()
		"mot1":return e.mis.keys().filter(func(x):return int(e.mis[x].s)==2).size()
		"mot2":return int(R.get("oro",0))
		"mot3":return cuantos(1).x
		"mot4":return cuantos().x
		"mot5":return d.ab
	return 0
static func hace(k:String)->int:return PRE[k][0] if k!="mot4" else todos().size()
static func hay(k:String)->bool:return k in["ropa0","mot0"] or d.gan.has(k)
static func premios(m:Mundo)->String: ## el primero que se acabe de ganar
	for k in PRE:
		if not d.gan.has(k) and lleva(k,m)>=hace(k):d.gan[k]=1;graba();return k
	return ""
static func nombre(k:String)->String:return "Ropa %s para los cinco"%ROP[int(k.right(1))].to_lower() if k.begins_with("ropa") else "Vespino "+MOT[int(k.right(1))].to_lower()
## ---------------------------------------------------------------- dibujo
const CE:=Vector2(112,112);const CO:=13
static func cromo(c:CanvasItem,i:String,r:Rect2,on:=true,luz:=false)->void:
	if TX==null and ResourceLoader.exists("res://gfx/cromos.webp"):TX=load("res://gfx/cromos.webp")
	var t:=de(i);var k:int=IX.get(i,0);var co:Color=[Color("3c86b8"),Color("c88430"),Color("7c4ca0"),Color("b03c48"),Color("2c9080")][t[1]]
	if not on:T.caja(c,r,Color(.10,.13,.20,.8),Color(1,1,1,.16),3.,0.);T.s(c,str(k+1),r.get_center()+Vector2(0,4),Color(1,1,1,.28),0,false);return
	T.caja(c,r,Color("fffaf0"),Color.TRANSPARENT,3.,2.);var s:=r.grow(-r.size.x*.045);s.size.y-=r.size.y*.10;c.draw_rect(s,co)
	if TX:var a:=s.size.x/s.size.y;var q:=Vector2(CE.x,CE.x/a) if a>=1. else Vector2(CE.y*a,CE.y);c.draw_texture_rect_region(TX,s,Rect2(Vector2(k%CO,k/CO)*CE+(CE-q)*.5,q))
	c.draw_rect(Rect2(s.position.x,s.end.y,s.size.x,r.size.y*.06),co.darkened(.25))
	if luz:c.draw_rect(r.grow(1.5),T.ORO,false,1.5)
