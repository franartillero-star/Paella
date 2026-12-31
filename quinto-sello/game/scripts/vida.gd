class_name Vida extends Ent
## La calle viva: trafico, autobus, palomas, gatos, perros, gaviotas y barcas. Es adorno de cada movil: ni pega ni viaja por la red
static var J:Dictionary={};static var cd:=0;static var claxon:=0
var f:=Vector2.RIGHT;var sp:="";var est:=0;var k:=0;var vm:=1.2;var va:=0.;var pie:=0.;var fr:=0;var esp:=0;var ha:=Vector2.ZERO;var am:=0;var due:Ent=null;var boc:="";var bt:=0;var ang_:=0.;var mudo:=false
const QUEJA:=["¡Quillo, que verde más verde no se pone!","¡Apártate, chatarra, que tengo el horno puesto!","¿Tú qué eres, una rotonda?","¡Que me como la mediana, muchacho!","¡Venga, que cierran el carrillo!","¡Pisha, el paso de cebra está ahí mismo!","¡Mira que llevo la ITV al día!","¡Ni que fuera la feria!"]
const BUS_:=["El 3. Dos minutos tarde. Como manda la ley.","¡Con cambio justo, muchachos!"]
func _init(t_:String,q:Vector2,s:="")->void:
	t=t_;p=q;sp=s;k=randi()%200
	if J.is_empty():J=JSON.parse_string(FileAccess.get_file_as_string("res://gfx/vida.json"))
	match t:
		"coche":hw=13.;hh=10.;vm=randf_range(1.05,1.55) if s!="bus" else .95
		"gaviota":z=randf_range(90.,130.)
static func via(q:Vector2)->bool:var x:=floori(q.x/16.);var y:=floori(q.y/16.);return M.map.te(x,y)==6 and M.map.c(x,y)==0
static func recta(q:Vector2,d:Vector2,L:float,an:=15.)->float: ## cuanta calzada libre hay en esa direccion
	var o:=d.orthogonal()*an;var s:=0.
	while s<L:
		s+=16.;var c:=q+d*s
		if not via(c) or not via(c+o) or not via(c-o):return s-16.
	return L
## ------------------------------------------------------------------ quien aparece y quien se va
static func tick()->void:
	var V:Array=M.vida;var yo:=M.yo;var ci:bool=M.map.ciudad
	if not ci:return
	if claxon>0:claxon-=1
	for x in V:x.upd()
	if M.n%12!=0:return
	var vi:=M.vista();var L:=vi.x*.5+190.;M.vida=V.filter(func(x):return not x.fin and x.p.distance_to(yo.p)<L*1.35)
	if G.cfg.cal<1 and M.vida.size()>8 or M.map.id!="r" or M.arena.size()>0:
		if M.map.id=="r" or M.vida.is_empty() or true:return
	var C:={}
	for x in M.vida:C[x.t]=int(C.get(x.t,0))+1
	var no:bool=M.noche();var ll:bool=M.lluv>.3 or M.est.fl.has("tormenta");var a:=randf()*TAU;var q:=yo.p+Vector2(cos(a)*(vi.x*.5+70.),sin(a)*(vi.y*.5+80.));var c:=Mapa.ce(q);var te:=M.map.te(c.x,c.y);var li:=M.map.c(c.x,c.y)==0
	if te==6 and li and int(C.get("coche",0))<(2 if no else 5):
		var me:=0.;var d:=Vector2.ZERO
		for i in 16:
			var u:=Vector2.from_angle(i*TAU/16.);var r:=recta(q,u,240.)
			if r>me and u.dot(yo.p-q)>-20.:me=r;d=u
		var g:bool=randf()<.12 and not M.vida.any(func(x):return x.sp=="bus")
		if me>=150. and not M.vida.any(func(x):return x.t=="coche" and x.p.distance_to(q)<90.):
			var x:=Vida.new("coche",q,"bus" if g else(["coche","coche","coche","furgo"][randi()%4]+""));x.f=d;x.esp=randi()%7 if x.sp=="coche" else randi()%2;x.ang_=d.angle();x.va=x.vm;M.vida.append(x)
	elif te in[7,17,18] and li and not no and not ll and int(C.get("paloma",0))<8 and randf()<.30:
		for i in 3+randi()%4:
			var o:=q+Vector2(randf_range(-30,30),randf_range(-22,22));var e:=Mapa.ce(o)
			if M.map.c(e.x,e.y)==0:var x:=Vida.new("paloma",o,"paloma");x.f=Vector2.from_angle(randf()*TAU);M.vida.append(x)
	elif te in[7,17,18,5,15,16,2] and li and int(C.get("gato",0))+int(C.get("perro",0))<3 and randf()<.16:
		var g:=randf()<.6 or no;var x:=Vida.new("gato" if g else "perro",q,("gato%d"%(randi()%3)) if g else("perro%d"%(randi()%2)));M.vida.append(x)
	if not no and not ll and int(C.get("gaviota",0))<3 and M.n%180==0:
		var u:=Vector2.from_angle(randf()*TAU);var x:=Vida.new("gaviota",yo.p-u*(vi.x*.5+110.)+u.orthogonal()*randf_range(-120,120),"gaviota");x.f=u.rotated(randf_range(-.3,.3));x.vm=randf_range(1.3,1.9);M.vida.append(x)
	if te==0 and int(C.get("barca",0))<2 and randf()<.2 and M.map.te(c.x+3,c.y)==0 and M.map.te(c.x-3,c.y)==0:var x:=Vida.new("barca",q,"barca%d"%(randi()%3));x.f=Vector2.RIGHT if q.x<yo.p.x else Vector2.LEFT;x.vm=.28;M.vida.append(x)
## el animal que hay a mano para acariciar
static func mimo(q:Vector2)->Vida:
	for x in M.vida:if x.t in["gato","perro"] and x.est!=2 and x.p.distance_to(q)<20.:return x
	return null
func acaricia()->void:
	am=130;est=1;f=(M.yo.p-p).normalized();son("miau" if t=="gato" else "guau",-6.);M.yo.nv=minf(M.yo.nmax(),M.yo.nv+1.);var c:int=int(M.est.fl.get("mimos",0))+1;M.est.fl["mimos"]=c
	for i in 3:M.fx("corazon",p+Vector2(randf_range(-7,7),-12-i*4))
	if c==1:M.hud.aviso("Acariciar recupera nervio. A los dos.")
## ------------------------------------------------------------------ cada cual a lo suyo
func upd()->void:
	n+=1;if bt>0:bt-=1
	match t:
		"coche":_coche()
		"paloma":_paloma()
		"gato","perro":_bicho()
		"gaviota":p+=f*vm;f=f.rotated(sin(n*.013+k)*.006);fr=[1,1,1,1,1,1,1,1,0,1,2,1,0,1,2,1][int((n+k)/9.)%16]
		"barca":
			var c:=Mapa.ce(p+f*52.)
			if M.map.te(c.x,c.y)!=0:
				va=lerpf(va,0.,.02)
				if va<.02:f=-f
			else:va=lerpf(va,vm,.01)
			p+=f*va
func _delante(L:float,an:float)->Ent:
	var o:=f.orthogonal()
	for A in[[M.yo,M.otro],M.com,M.N,M.vida,M.E.values()]:
		for x in A:
			if x==null or x==self or x.z>16. or x is Vida and not x.t in["coche","gato","perro"]:continue
			var d:Vector2=x.p-p;var a:=d.dot(f);if a>0. and a<L+(20. if x is Vida and x.t=="coche" else 0.) and absf(d.dot(o))<an+(6. if x is Vida and x.t=="coche" else 0.):return x
	return null
func _coche()->void:
	var lar:=34. if sp!="bus" else 54.
	if n%4==0: ## busca la calzada mas larga cerca de su rumbo
		var me:=-1.;var u:=f
		for i in 9:
			var d:=f.rotated((i-4)*.20);var r:=recta(p,d,150.)-absf(i-4)*7.
			if r>me:me=r;u=d
		ha=u;est=0 if me>40. else 1
	f=f.rotated(clampf(f.angle_to(ha),-.045,.045)*minf(1.,va)).normalized()
	var e:=_delante(lar+16.+va*22.,13.);var q:=0. if e!=null or est==1 else vm*(.62 if absf(f.angle_to(ha))>.15 else 1.)
	va=move_toward(va,q,.03 if q>va else .075);p+=f*va;pie+=va
	if e!=null and va<.1:
		esp_+=1
		if esp_==70 and (e is Heroe) and claxon<=0:
			claxon=420;son("claxon",-7.);boc=QUEJA[randi()%QUEJA.size()] if sp!="bus" else BUS_[randi()%2];bt=190
		if esp_>400 and not e is Heroe:est=1
	else:esp_=0
	if est==1 and va<.05:
		k+=1;if k>240 and p.distance_to(M.yo.p)>M.vista().x*.55:fin=true
		elif k%50==0:f=f.rotated(PI*.5);ha=f
	if n%7==0 and va>.4 and G.cfg.cal>1 and randf()<.4:M.fx("humito",p-f*lar*.7+Vector2(0,-3))
	apr=maxi(0,apr-1);blando-=1
	for x in[M.yo,M.otro]: ## la chapa no se atraviesa
		if x==null or x.z>14.:continue
		var d:Vector2=x.p-p;var o:=f.orthogonal();var a:=d.dot(f);var b:=d.dot(o);var A:=lar-7.;var B:=13.
		if absf(a)<A and absf(b)<B and blando<=0:
			var w:=o*signf(b)*(B-absf(b)) if B-absf(b)<A-absf(a) else f*signf(a)*(A-absf(a));x.mueve(w.limit_length(3.),x.modo())
			if x.eje.length()>.4 and x.eje.normalized().dot(w.normalized())<-.7: ## empujando contra la chapa se rodea el coche en vez de quedarse clavado
				var s_:=f*(signf(a) if absf(a)>2. else signf(x.eje.dot(f)+.01)) if absf(w.dot(o))>absf(w.dot(f)) else o*(signf(b) if absf(b)>2. else 1.)
				x.mueve(s_*1.5,x.modo());apr+=2
				if apr>150:apr=0;blando=150 ## ni un atasco puede encerrarte
static var ale_:=0
var esp_:=0;var apr:=0;var blando:=0
func _susto(r:float)->Vector2:
	for x in[M.yo,M.otro]:if x!=null and x.p.distance_to(p)<r*(1.7 if x.corre or x.est==Heroe.ATA or x.pat else 1.):return x.p
	for x in M.vida:if x.t in["coche","perro"] and x!=self and x.p.distance_to(p)<r*.9:return x.p
	return Vector2.INF
func _paloma()->void:
	if est==2:
		va+=.045;z+=1.5+va*.5;p+=f*(1.5+va);fr=4+[0,1,2,1][int(n/3.)%4]
		if z>240.:fin=true
		return
	var s:=_susto(30.)
	if s!=Vector2.INF or M.X.any(func(x):return x is Efe and x.t=="boom" and x.p.distance_to(p)<120.):
		est=2;f=((p-s) if s!=Vector2.INF else Vector2.from_angle(randf()*TAU)).normalized().rotated(randf_range(-.6,.6))+Vector2(0,-.35);va=0.;n=randi()%9
		if M.n-ale_>20:ale_=M.n;son("aletea",-8.,randf_range(.9,1.15))
		return
	k-=1
	if k<=0:k=40+randi()%120;est=randi()%3 if randf()<.8 else 0;f=Vector2.from_angle(randf()*TAU);est=mini(est,1)
	if est==1:
		var a:=p;p+=f*.22;fr=2+int(n/6.)%2
		if not cabe(p,AND):p=a;f=-f
	else:fr=1 if (n+k*3)%46<14 else 0
func _bicho()->void:
	if am>0:
		am-=1;fr=int(n/14.)%2;if am%40==20:M.fx("corazon",p+Vector2(randf_range(-5,5),-16))
		return
	k-=1;var pe:=M.cerca(p,64.);var s:=pe.p if pe else(_susto(17.) if t=="gato" and M.yo.corre else Vector2.INF)
	if s!=Vector2.INF:est=2;f=(p-s).normalized();k=50
	if k<=0:
		k=70+randi()%200;est=0 if randf()<.5 else 1;f=Vector2.from_angle(randf()*TAU)
		if t=="perro" and M.yo.p.distance_to(p)<120. and randf()<.5:est=3;k=260
	var w:=0.
	match est:
		1:w=.42
		2:w=1.9
		3: ## el perro se apunta al paseo
			var d:Vector2=M.yo.p-M.yo.f*26.-p;if d.length()>14.:f=d.normalized();w=clampf(d.length()*.03,.4,2.)
	if w>0.:
		var a:=p;if mueve(f*w,AND)!=Vector2.ZERO and est!=3:f=f.rotated(PI*.6)
		pie+=a.distance_to(p);fr=2+int(pie/4.)%6
	else:fr=int(n/26.)%2
## ------------------------------------------------------------------ dibujo
func dib(c:CanvasItem)->void:
	if t=="coche":_dib_coche(c);return
	if t=="barca":
		if SOM:return
		var a:Array=Vista.PD_(sp);var y:=sin(n*.04+k)*1.4;lam(c,_pro(),Rect2(a[0],a[1],a[2],a[3]),p+Vector2(0,y),Vector2(a[4],a[5]),f.x>0.)
		for i in 3:c.draw_line((p+Vector2(-f.x*(18+i*9),3+i)).round(),(p+Vector2(-f.x*(26+i*10),3+i)).round(),Color(.85,.97,1.,.5-.13*i)*minf(1.,va*5.),1.)
		return
	octa(f);var tx:Texture2D=G.tex("vida");var y0_:=int(J[sp][0])
	if t=="gaviota":
		var d:int=wrapi(2-oc,0,8);var q:=p+Vector2(0,-z)
		if SOM:c.draw_texture_rect_region(tx,Rect2((p+SV*70.-Vector2(20,18)).round(),Vector2(40,36)),Rect2(fr*40,(y0_+d)*36,40,36),Color(1,1,1,.5*Vista.SK));return
		c.draw_texture_rect_region(tx,Rect2((q-Vector2(20,18)).round(),Vector2(40,36)),Rect2(fr*40,(y0_+d)*36,40,36));return
	if SOM and z>30.:return
	lam(c,tx,Rect2(fr*40,(y0_+OF[oc])*36,40,36),p+Vector2(0,-z if not SOM else 0.),Vector2(20,29),OX[oc],tono(Color.WHITE))
	if not SOM and z>0. and z<60.:c.draw_rect(Rect2((p-Vector2(3,1)).round(),Vector2(6,2)),Color(0,0,.05,.25*(1.-z/60.)))
func _pro()->Texture2D:return G.tex("props_a" if M.map.id=="a" else "props")
func _dib_coche(c:CanvasItem)->void:
	var ho:=absf(f.x)>absf(f.y)*.92;var kk:=(sp if sp=="bus" else sp+str(esp))+("l" if ho else("f" if f.y>0. else "t"));var a:Array=Vista.PD_(kk);var q:=p+Vector2(0,(1. if int(pie/9.)%2 and va>.3 else 0.) if not SOM else 0.)
	lam(c,_pro(),Rect2(a[0],a[1],a[2],a[3]),q+Vector2(0,8 if ho else 14),Vector2(a[4],a[5]),ho and f.x>0.,tono(Color.WHITE))
	if SOM:return
	if va<.3 and n%60>0 and not ho and f.y<0.:for s in[-9.,9.]:c.draw_rect(Rect2((q+Vector2(s-1.5,2)).round(),Vector2(3,2)),Color(1,.25,.2))
	if bt>0:Gente.globo(c,p+Vector2(0,-34),boc)
