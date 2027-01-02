class_name Informe
## Informe de prueba: donde os atascais, donde os tumban y si va a tirones. Se queda en el movil; solo sale si alguien lo manda
static var d:={};static var p0:=Vector2.ZERO;static var tp:=0;static var emp:=0;static var vivo:=true;static var cas:=""
static func ini()->void:
	if not d.is_empty():return
	var g=G.lee("informe");d=g if g is Dictionary and g.has("pas") and str(g.get("ver",""))==G.VER else vacio();d.ses=int(d.ses)+1
static func vacio()->Dictionary:return{ver=G.VER,ses=0,seg=0,pas={},mue=[],par=[],fps={},foto=0}
static func graba()->void:if int(G.cfg.get("inf",1))==1 and not d.is_empty():G.guarda("informe",d)
static func borra()->void:d=vacio();G.borra("informe")
static func seg(m:Mundo)->void: ## una vez por segundo
	if int(G.cfg.get("inf",1))==0:return
	ini();var e:Dictionary=m.est;var z:=str(m.zona_n) if m.map.ciudad else m.map.id
	d.seg=int(d.seg)+1
	if e.mapa!="des":var k:=str(int(e.pas));d.pas[k]=int(d.pas.get(k,0))+1
	var f:=Engine.get_frames_per_second();if d.seg>4:
		var F:Array=d.fps.get(z,[0,0,999]);F[0]=int(F[0])+1;if f<45.:F[1]=int(F[1])+1
		F[2]=mini(int(F[2]),int(f));d.fps[z]=F
	# empujando contra algo sin moverse: se esta atascado
	if m.yo.eje.length()>.6 and m.yo.p.distance_to(p0)<5. and m.yo.est==Heroe.LIB:emp+=1
	else:emp=0
	p0=m.yo.p;if emp==4 and d.par.size()<80:d.par.append([int(e.pas),z,int(m.yo.p.x/16.),int(m.yo.p.y/16.)])
	var v:=not m.yo.caido()
	if vivo and not v and d.mue.size()<120:d.mue.append([int(e.pas),z,cas if cas!="" else "sin saber",int(m.yo.p.x/16.),int(m.yo.p.y/16.),m.yo.h])
	vivo=v
	if v:var b:=m.cerca(m.yo.p,120.);cas=b.nom_() if b else ""
	if int(d.seg)%60==0:graba()
static func _t(s:int)->String:return "%d min"%roundi(s/60.) if s>=90 else "%d s"%s
static func paso_(k:String)->String:var i:=int(k);return str(Guion.H[i][1]) if i<Guion.H.size() else "Paso "+k
static func lineas()->Array: ## [titulo, [cosas]] para leerlo en el juego
	ini();var O:=[];var P:Array=d.pas.keys();P.sort_custom(func(a,b):return int(d.pas[a])>int(d.pas[b]));var A:=[]
	for k in P.slice(0,4):if int(d.pas[k])>=60:A.append("%s: %s"%[_t(int(d.pas[k])),paso_(k)])
	O.append(["DONDE MÁS SE TARDA",A if A.size()>0 else ["Todavía nada que contar."]])
	var M_:={};for x in d.mue:var k_:="%s, en %s"%[x[2],x[1]];M_[k_]=int(M_.get(k_,0))+1
	var K:=M_.keys();K.sort_custom(func(a,b):return M_[a]>M_[b]);O.append(["QUIÉN OS TUMBA (%d)"%d.mue.size(),K.slice(0,4).map(func(k):return "%d × %s"%[M_[k],k]) if K.size()>0 else ["Nadie. De momento."]])
	var R:={};for x in d.par:var k_:="%s (%d, %d)"%[x[1],int(x[2])/8*8,int(x[3])/8*8];R[k_]=int(R.get(k_,0))+1
	var Q:=R.keys();Q.sort_custom(func(a,b):return R[a]>R[b]);O.append(["DÓNDE OS QUEDÁIS ENGANCHADOS",Q.slice(0,3).map(func(k):return "%d × %s"%[R[k],k]) if Q.size()>0 else ["En ningún sitio."]])
	var F:=[];var n:=0;var l:=0
	for z in d.fps:n+=int(d.fps[z][0]);l+=int(d.fps[z][1]);if int(d.fps[z][1])>5:F.append([float(d.fps[z][1])/maxf(1.,float(d.fps[z][0])),z,d.fps[z]])
	F.sort_custom(func(a,b):return a[0]>b[0]);O.append(["SI VA A TIRONES",["%d de cada 100 segundos, por debajo de 45 imágenes."%roundi(100.*l/maxf(1.,n))]+F.slice(0,3).map(func(x):return "%s: %d %%, lo peor %d"%[x[1],roundi(x[0]*100.),int(x[2][2])])]);return O
static func texto()->String: ## lo que se manda
	var t:="QUINTO SELLO %s · INFORME DE PRUEBA\n%s, %s. Partidas abiertas: %d. Jugado: %s. Gráficos %d, dificultad %d.\n"%[G.VER,OS.get_model_name(),OS.get_name(),int(d.ses),_t(int(d.seg)),int(G.cfg.cal),int(G.cfg.dif)]
	for x in lineas():t+="\n"+x[0]+"\n";for y in x[1]:t+="- "+y+"\n"
	return t+"\nDATOS: "+JSON.stringify(d).left(12000)
