class_name Fiesta extends RefCounted
## Las fiestas de Melilla, cada una en su fecha (la del movil) o la que se elija en Ajustes
static var hoy:=""
const NOM:={navidad="Navidad",nochevieja="Nochevieja",reyes="Noche de Reyes",santa="Semana Santa",feria="Feria de Melilla",ramadan="Ramadán",aid="Aíd al-Fitr"}
const ORD:=["auto","no","navidad","nochevieja","reyes","santa","feria","ramadan","aid"]
## primer dia de Ramadan de cada ano (calculado: la luna puede moverlo un dia)
const RAM:={2025:[3,1],2026:[2,18],2027:[2,8],2028:[1,28],2029:[1,16],2030:[1,5],2031:[12,15],2032:[12,4]}
static func _dia(y:int,m:int,d:int)->int:return int(Time.get_unix_time_from_datetime_dict({year=y,month=m,day=d,hour=12,minute=0,second=0})/86400)
static func pascua(y:int)->int: ## domingo de Resurreccion
	var a:=y%19;var b:=y/100;var c:=y%100;var d:=b/4;var e:=b%4;var f:=(b+8)/25;var g:=(b-f+1)/3;var h:=(19*a+b-d-g+15)%30;var i:=c/4;var k:=c%4;var l:=(32+2*e+2*i-h-k)%7;var m:=(a+11*h+22*l)/451;var x:=h+l-7*m+114
	return _dia(y,x/31,x%31+1)
static func del(y:int,m:int,d:int)->String:
	var h:=_dia(y,m,d)
	if m==12 and d==31 or m==1 and d==1:return "nochevieja"
	if m==1 and d in[5,6]:return "reyes"
	if m==12 and d>=8 or m==1 and d<5:return "navidad"
	var p:=pascua(y);if h>=p-9 and h<=p:return "santa"
	if m==9 and d<=10:return "feria"
	for a in[y,y-1]:
		if RAM.has(a):
			var r:=_dia(a,RAM[a][0],RAM[a][1])
			if h>=r and h<r+30:return "ramadan"
			if h>=r+30 and h<r+33:return "aid"
	return ""
static func mira()->void: ## que fiesta es: la del dia o la elegida
	var q:String=ORD[clampi(int(G.cfg.get("fies",0)),0,ORD.size()-1)]
	if q=="no":hoy=""
	elif q!="auto":hoy=q
	else:var t:=Time.get_date_dict_from_system();hoy=del(t.year,t.month,t.day)
## ================================================================ lo que se monta en la calle
class Bulto extends Cosa: ## lo solido de un puesto o una atraccion: se dibuja aparte, aqui solo estorba y se usa
	func _init(q:Vector2,w:int,h:int,x:={})->void:super("fies",Vector2i(floori(q.x/16.)-w/2,floori(q.y/16.)-h/2),w,h,x)
	func solida(mo:int,_e:Ent)->bool:return not d.get("libre",false) and not mo&VUELA
	func dib(_e:Lapiz)->void:pass
var M:Mundo;var P:=[];var G_:=[];var D:=[];var fu:=[];var n:=0;var mu:=[];var ru:=PackedVector2Array();var cal:=0.;var cola:=[];var usados:=[];static var J:={}
const BO:=[Color("ff6a58"),Color("ffd458"),Color("70e088"),Color("6ab0ff"),Color("ff90d0")]
func _init(m:Mundo)->void:
	M=m;mira()
	if J.is_empty():J=JSON.parse_string(FileAccess.get_file_as_string("res://mapa/fiestas.json"))
	if hoy=="" or M.map.id!="r":return
	call("_"+hoy)
func px(a)->Vector2:return Vector2(float(a[0])*16.+8.,float(a[1])*16.+8.)
func pon(k:String,q:Vector2,yaw:=0.,es:=1.,w:=0,h:=0,x:={},z:=0.,R:=520.)->void: ## pieza que se ve de lejos; w h: casillas que ocupa
	P.append([k,q,z,yaw,es,R]);usados.append([q,maxf(w,h)*.5+1.])
	if w>0:
		if absf(sin(yaw))>.72:var c:=w;w=h;h=c
		M._pon(Bulto.new(q,w,h,x))
func hueco(r:float)->Vector2: ## siguiente sitio libre de la plaza
	for s in J.plaza:
		var q:=px(s);if float(s[2])>=r and usados.all(func(u):return u[0].distance_to(q)>(u[1]+r)*16.):return q
	return Vector2.INF
func cuelga(L:Array,t:String,cada:=1)->void:
	for i in range(0,L.size(),cada):var a:=Vector2(L[i][0],L[i][1])*16.;var b:=Vector2(L[i][2],L[i][3])*16.;G_.append([a,b,t,(a+b)*.5,atan2((b-a).y,(b-a).x),84.+(i%3)*5.])
	if t in["nav","far"] and cada<2:
		for i in L.size()-1: ## y otra por la acera de enfrente, que es la que se ve de cara
			var a:=Vector2(L[i][0],L[i][1])*16.;var b:=Vector2(L[i+1][0],L[i+1][1])*16.;a+=(Vector2(L[i][2],L[i][3])*16.-a).normalized()*26.;b+=(Vector2(L[i+1][2],L[i+1][3])*16.-b).normalized()*26.;var l:=a.distance_to(b)
			if l<60. or l>420.:continue
			var k:=maxi(1,roundi(l/150.))
			for m in k:var c:=a.lerp(b,float(m)/k);var d:=a.lerp(b,float(m+1)/k);G_.append([c,d,t+"_",(c+d)*.5,atan2((d-c).y,(d-c).x),70.])
func gente(sp:String,q:Vector2,f:Vector2,po:="",ge:=[])->Cine.Doble:
	var d:=Cine.Doble.new().pon(sp,M.cine._libre(q) if po!="sen" else q,D.size()+3);d.f=f;d.yaw=atan2(f.x,f.y);d.pose=po;d.set_meta("ge",ge);D.append(d);return d
const VEC:=["senor","chavala","chaval","raquel","abuela","nina","vijay","samuel","marga","toni","nora","dani","yas","ruben","mimuna","hamed","encarni","pepe"]
func publico(q:Vector2,r:float,k:int,ge:=["apl","sal","ris"])->void: ## corrillo mirando al centro
	for i in k:var a:=i*TAU/k+.4+.3*sin(i*7.);var w:=q+Vector2.from_angle(a)*(r+6.*sin(i*3.));gente(VEC[(i*5+int(q.x))%VEC.size()],w,q-w,"",ge)
func puesto(k:String,ac:String,ct:String,r:=3.)->Vector2:
	var q:=hueco(r);if q==Vector2.INF:return q
	pon(k,q,0.,1.,4,2,{ac=ac,ct=ct});return q
func _luces(t:String)->void:cuelga(J.ave,t);cuelga(J.odo,t);cuelga(J.cas,t,2)
func _navidad()->void:
	_luces("nav");mu.append([Vector2(803,868)*16.,760.,"f_navidad"]);var q:=hueco(5.);pon("f_arbol",q,0.,1.15,7,7,{},0.,900.)
	publico(q+Vector2(0,10),84.,5,["sal","apl"]);var b:=hueco(3.2)
	if b!=Vector2.INF:
		pon("f_belen",b,0.,1.,4,2,{ac="belen",ct="MIRAR"});for i in 4:gente(["nina","chavala","abuela","dani"][i],b+Vector2(-30+i*20,42),Vector2(0,1),"",["CANTA"])
	puesto("f_choza0","bola","COMPRAR");puesto("f_choza1","castanas","COMPRAR");puesto("f_choza2","turron","COMPRAR")
func _nochevieja()->void:
	_navidad();var q:=hueco(2.6);if q!=Vector2.INF:pon("f_luna",q+Vector2(0,-4),0.,1.4,1,1,{ac="uvas",ct="TOMAR LAS UVAS"},30.);publico(q,40.,5,["vic","apl","bai"])
func _reyes()->void:
	_navidad();_ruta();cal=.36
	for i in 3:
		var r:=gente("rey%d"%(i+1),ru[0],Vector2.DOWN,"",["sal"]);r.al=1.;cola.append({k="f_carroza%d"%i,s=-i*190.,d=r})
		for j in 2:cola.append({k="",s=-i*190.-88.,d=gente(["chaval","nina","chavala","ruben","yas","dani"][i*2+j],ru[0],Vector2.DOWN,"",["bai","vic"]),l=-14.+j*28.})
func _santa()->void:
	_ruta();cal=.17;cola.append({k="f_paso",s=0.,d=null});mu.append([Vector2.ZERO,620.,"f_santa"])
	for i in 7:for l in[-27.,27.]:cola.append({k="",s=74.+i*36.,d=gente("nazareno",ru[0],Vector2.DOWN,"",[]),l=l,v=true})
	for i in 3:cola.append({k="",s=-72.-i*26.,d=gente(["senor","marga","abuela"][i],ru[0],Vector2.DOWN,"",[]),l=-16.+i*16.})
func _feria()->void:
	cuelga(J.ave,"far");var o:=Vector2(726,1054)*16.;mu.append([o,900.,"f_feria"])
	pon("f_noria",o+Vector2(230,-190),0.,1.,8,3,{ac="noria",ct="SUBIR"},0.,1100.);pon("f_rueda",o+Vector2(230,-190),0.,1.,0,0,{},146.,1100.);pon("f_tiovivo",o+Vector2(-250,90),0.,1.,8,8,{ac="tiovivo",ct="SUBIR"},0.,900.)
	var T_:=[["f_caseta0","patos","TIRAR"],["f_caseta1","algodon","COMPRAR"],["f_caseta3","tombola","JUGAR"],["f_caseta2","bocata","COMPRAR"]]
	for i in 4:pon(T_[i][0],o+Vector2(-120+i*76,-130),0.,1.1,4,2,{ac=T_[i][1],ct=T_[i][2]})
	for i in 3:pon("f_caseta%d"%[1,0,2][i],o+Vector2(-60+i*80,150),PI,1.1,4,2,{ac=["algodon","patos","bocata"][i],ct=["COMPRAR","TIRAR","COMPRAR"][i]})
	for i in 7:var a:=o+Vector2(-150+i*60,-96);var b:=o+Vector2(-150+i*60,120);G_.append([a,b,"far",(a+b)*.5,PI*.5,92.])
	publico(o+Vector2(20,0),46.,8,["bai","bai","apl"]);publico(o+Vector2(-250,90),92.,5);publico(o+Vector2(190,-140),60.,4)
	for i in 3:gente(["encarni","paco","loli"][i],o+Vector2(-112+i*76,-142),Vector2(0,1),"",["sal"])
func _ramadan()->void:
	for k in["mar","ras","real","odo"]:cuelga(J[k],"ram")
	for z in J.iftar:
		var q:=px(z);mu.append([q,460.,"f_ramadan"])
		for s in 2:
			var w:=q+Vector2(0,-26+s*58);pon("f_mesa",w,0.,1.,5,1,{ac="iftar",ct="SENTARSE"})
			for i in 4:
				for l in[-1.,1.]:if (i+s+int(l))%3!=0:gente(["hamed","mimuna","abdel","yas","vijay","nora","samuel","raquel"][(i*2+s*3+int(l>0.))%8],w+Vector2(-30+i*20,l*17.),Vector2(0,-l),"sen",["IFTAR"])
	puesto("f_choza2","dulces","COMPRAR")
func _aid()->void:
	for k in["mar","ras","real","odo","ave"]:cuelga(J[k],"ram",2)
	var q:=hueco(4.);publico(q,40.,9,["sal","apl","vic","ris"]);puesto("f_choza2","dulces","COMPRAR");mu.append([q,620.,"f_ramadan"])
func _ruta()->void:
	for a in J.ruta:ru.append(px(a))
	_lar=PackedFloat32Array([0.]);for i in range(1,ru.size()):_lar.append(_lar[i-1]+ru[i].distance_to(ru[i-1]))
var _lar:=PackedFloat32Array();var av:=600.
func _en(s:float)->Array: ## punto y direccion a s pixeles del principio
	var L:=_lar[_lar.size()-1];s=fposmod(s,L);var i:=clampi(_lar.bsearch(s),1,ru.size()-1);var d:=(ru[i]-ru[i-1]);return [ru[i-1]+d*((s-_lar[i-1])/maxf(.01,_lar[i]-_lar[i-1])),d.normalized()]
func corta(q:Vector2)->bool: ## con la cabalgata o la procesion, la Avenida esta cortada al trafico
	for i in range(0,ru.size(),2):if ru[i].distance_squared_to(q)<32400.:return true
	return false
## ---------------------------------------------------------------- cada paso
func cerca_(q:Vector2,r:float)->bool:return M.yo!=null and M.yo.p.distance_squared_to(q)<r*r
func tick()->void:
	if hoy=="" or M.map==null or M.map.id!="r":return
	n+=1;var h:=float(M.est.hora);var noche:=h>19.5 or h<6.
	if cola.size()>0:
		av=fmod(float(Time.get_unix_time_from_system()),100000.)*60.*cal if Net.role!="" else av+cal
		for c in cola:
			var e:=_en(av+float(c.s));c.q=e[0];c.f=e[1];var d=c.d
			if d:
				if c.k!="":d.p=e[0]-e[1]*30.;d.z=52.;d.f=e[1]
				else:
					var w:Vector2=e[0]+Vector2(e[1].y,-e[1].x)*float(c.get("l",0.));d.p=w;d.f=e[1];if cerca_(w,620.) and d.ges=="":d.mar="and"
			if c.k!="" and cerca_(c.q,44.) and M.yo.est==Heroe.LIB and not M.quieto():var z:Vector2=(M.yo.p-c.q).normalized();M.yo.mueve(z*1.6,Ent.AND)
			if hoy=="reyes" and c.k!="" and n%50==0 and cerca_(c.q,300.):
				for i in 5:fu.append([Lapiz.v3(c.q,70.),Vector3(randf_range(-.09,.09),randf_range(.10,.17),randf_range(-.09,.09)),BO[i],90,false])
				if M.manda() and n%200==0 and M.X.size()<30:M.suelta("duro",c.q+Vector2(c.f.y,-c.f.x)*randf_range(40.,70.)*(1. if randf()<.5 else -1.))
	for d in D:
		if not cerca_(d.p,620.):continue
		var ge:Array=d.get_meta("ge")
		d.set_meta("v",true);d.paso();d.hab=false
		if ge.size()>0 and d.ges=="" and (n+d.ix*41)%170==0:
			var g:String=ge[randi()%ge.size()]
			if not g in["CANTA","IFTAR"]:d.gesto(g);d.ris=.8
		if ge.has("CANTA"):d.boca=.5+.5*sin(n*.16+d.ix);d.A.ca.x=maxf(0.,d.boca);d.ris=.5;if (n+d.ix*30)%110==0:M.nota_mus(d.p)
	if hoy in["nochevieja","feria"] and noche and n%(34 if hoy=="nochevieja" else 150)==0:_cohete()
	for f in fu:
		f[0]+=f[1];f[3]-=1;f[1]*=.965;f[1].y-=.0042 if not f[4] else 0.
		if f[4] and f[3]<=0:_revienta(f[0])
	fu=fu.filter(func(f):return f[3]>0)
func _cohete()->void:
	var w:=M.vis.w3;var u:=Vector2(sin(M.vis.giro),cos(M.vis.giro));var q:=M.yo.p-u*randf_range(230.,420.)+Vector2(u.y,-u.x)*randf_range(-260.,260.)
	if fu.size()<230:fu.append([Lapiz.v3(q,60.),Vector3(randf_range(-.02,.02),.62,randf_range(-.02,.02)),Color(1.,.9,.6),44,true])
	if w and randf()<.5:Snd.sfx("silba",-16.)
func _revienta(o:Vector3)->void:
	var c:Color=BO[randi()%5];var c2:Color=BO[randi()%5];var v:=randf_range(.11,.17)
	for i in 34:var y:=1.-2.*(i+.5)/34.;var r:=sqrt(1.-y*y);var a:=i*2.39996;fu.append([o,Vector3(cos(a)*r,y,sin(a)*r)*v*(1. if i%3 else .6),c if i%3 else c2,randi_range(52,84),false])
	Snd.sfx("boom",-15.,1.5)
func tema()->String: ## cancion propia si se esta donde la fiesta
	for m in mu:
		var q:Vector2=m[0] if m[0]!=Vector2.ZERO or cola.is_empty() else cola[0].get("q",Vector2.ZERO)
		if cerca_(q,m[1]):return m[2]
	return ""
func dib(e:Lapiz)->void:
	if hoy=="" or M.map.id!="r":return
	var t:=n*.05;var ce:=M.vis.ce;var R:float=maxf(340.,M.vis.alz*30.);var nb:=0
	for p in P:
		if p[1].distance_to(ce)>R+p[5]*.35:continue
		match p[0]:
			"f_rueda":
				var a:=n*.0032;e.obj("f_rueda",p[1],p[2],0.,Color.WHITE,1.,0.,a)
				for i in 8:var b:=a+i*PI/4.;e.obj("f_cabina%d"%(i%4),p[1]+Vector2(cos(b)*118.,0),p[2]+sin(b)*118.)
			"f_tiovivo":e.obj(p[0],p[1],0.,n*.008);e.halo(p[1],70.,110.,Color(1,.8,.4,.14))
			"f_arbol":
				e.obj(p[0],p[1],0.,0.,Color.WHITE,p[4])
				for i in 46:var h:=(i+.5)/46.;var a:=i*2.39996;var r:float=(66.-h*58.)*p[4];var k:=.35+.65*float((int(n/14.)+i)%3==0);e.mota(Lapiz.v3(p[1]+Vector2.from_angle(a)*r,(22.+h*178.)*p[4]),4.2,Color(BO[i%5],k),0,true)
				e.halo(p[1],214.*p[4],40.+4.*sin(t),Color(1,.9,.5,.8))
			"f_luna":e.obj(p[0],p[1],p[2]+10.+sin(t)*2.,t*.3,Color.WHITE,p[4]);e.halo(p[1],46.,36.,Color(1,.85,.4,.5))
			_:
				e.obj(p[0],p[1],p[2],p[3],Color.WHITE,p[4]);if p[0].begins_with("f_ca") or p[0].begins_with("f_ch"):e.halo(p[1]+Vector2(0,20).rotated(-p[3]),46.,40.,Color(1,.75,.35,.22))
	for g in G_:
		if nb>=(9 if g[2].length()<4 else 16) or g[3].distance_to(ce)>R*.95:continue
		nb+=1;_guir(e,g,t)
	for c in cola:
		if c.k=="" or not c.has("q") or c.q.distance_to(ce)>R+60.:continue
		e.sombra(c.q,46.,.5);e.obj(c.k,c.q,0. if c.k!="f_paso" else 2.+1.2*sin(n*.09),atan2(c.f.x,c.f.y)+(0. if c.k!="f_paso" else .012*sin(n*.09)))
		if c.k=="f_paso":for s in[-22.,22.]:for z in[-34.,0.,34.]:var w:Vector2=c.q+c.f*z+Vector2(c.f.y,-c.f.x)*s;e.halo(w,62.,20.+2.*sin(n*.3+z),Color(1,.7,.3,.55))
		else:e.halo(c.q+c.f*44.,55.,40.,Color(1,.8,.4,.35))
	for d in D:if d.p.distance_to(ce)<R:d.dib(e);if d.fig=="p_nazareno":e.halo(d.p+d.f*8.,30.,12.,Color(1,.75,.35,.5))
	for f in fu:e.mota(f[0],3.6 if not f[4] else 3.,Color(f[2],clampf(f[3]/26.,0.,1.)),0,true)
func _guir(e:Lapiz,g:Array,t:float)->void:
	var a:Vector2=g[0];var b:Vector2=g[1];var H:float=g[5];var L:=a.distance_to(b);var N:=clampi(int(L/13.),6,20);var pa:=14.+L*.05;var q0:=Lapiz.v3(a,H);var k:String=g[2];var no:float=M.vis.noc;var cu:=Color(.12,.11,.16,.9)
	for i in range(1,N+1):
		var u:=float(i)/N;var z:=H-pa*4.*u*(1.-u)+sin(t*1.3+i*.7+a.x)*.6*M.vis.viento;var q:=Lapiz.v3(a.lerp(b,u),z);e.cinta(q0,q,.8,cu);q0=q
		if i==N:break
		match k:
			"nav","nav_":var br:=.55+.45*float((i+int(n/22.))%2==0);var w:=a.lerp(b,u);e.mota(q-Vector3(0,.16,0),5.2,Color(BO[(i+int(a.x))%5],br),0,true);e.halo(w,z-2.,9.+4.*br,Color(BO[(i+int(a.x))%5],.30*br*(.35+.65*no)));if i%2==0:e.mota(q-Vector3(0,.55,0),2.4,Color(1.,.95,.75,1.-br*.5),0,true);e.mota(q-Vector3(0,.9,0),1.8,Color(1.,.95,.75,br),0,true)
			"far","far_":var c:Color=BO[i%5];e.mota(q-Vector3(0,.34,0),8.4,c.lerp(Color.WHITE,.12),2);e.mota(q-Vector3(0,.34,0),3.4,Color(1.,.95,.7,.5+.5*no),2,true)
			"ram":
				if i%3==1:e.obj("f_fanal",a.lerp(b,u),z-15.,t*.2+i,Color.WHITE,1.05)
				else:var c:Color=[Color("f0c040"),Color("38a890"),Color("e8e0d0"),Color("c04858")][i%4];var w:=(b-a).normalized()*4.;e.tri(q+Lapiz.v3(-w),q+Lapiz.v3(w),q-Vector3(0,.55,0),c,c,c.darkened(.2))
	var me:Vector2=g[3];var ya:float=-g[4]
	if k=="nav":var s:String="f_estrella" if int(a.x)%3!=0 else "f_luna";e.obj(s,me,H-pa-16.,ya,Color(.86,.66,.34),1.9);e.halo(me,H-pa-16.,26.,Color(1,.75,.3,.10+.12*no))
	elif k=="ram":e.obj("f_luna",me,H-pa-16.,ya,Color.WHITE,1.5);e.halo(me,H-pa-16.,26.,Color(1,.85,.45,.25+.25*no))
## ---------------------------------------------------------------- lo que se puede hacer
func _cobra(q:int)->bool:
	if int(M.est.duros)<q:M.hud.aviso("Cuesta %d duros. No os llega."%q);Snd.sfx("no");return false
	M.pide(["paga",q]);Snd.sfx("compra");return true
const LIB:=["1497. Pedro de Estopiñán desembarca en Melilla con la gente del duque de Medina Sidonia. Trajeron hasta las maderas para levantar la muralla en una noche.","De diciembre de 1774 a marzo de 1775, cien días de sitio. La gente se metió en las cuevas del Conventico y allí aguantó.","1862. Para saber hasta dónde llegaba la ciudad se disparó un cañón, el Caminante. Donde cayó la bala, allí se puso la raya.","1902. Se abre el parque Hernández sobre el cauce viejo del río. Las palmeras vinieron después. Las siestas, el mismo día.","1909. Llega a Melilla Enrique Nieto, arquitecto. Cuando acabó, el centro tenía más balcones con flores de piedra que geranios.","La capilla de Santiago está en Melilla la Vieja, pegada a la muralla. Es gótica. En África no hay muchas más que enseñar.","Cuatro plazas de armas, tres fosos y un acantilado. Quien diseñó Melilla la Vieja no quería visitas.","En una misma calle de Melilla se pueden oír cinco idiomas y oler ocho comidas. El archivo no recoge la receta de ninguna."]
func usa(c:Cosa)->void:
	var y:=M.yo;y.f=(c.p-Vector2(0,8)-y.p).normalized()
	match str(c.d.ac):
		"patos":if _cobra(5):M.j.mini.abre("patos")
		"tombola":if _cobra(10):M.j.mini.abre("tombola")
		"uvas":M.j.mini.abre("uvas")
		"noria":if _cobra(5):M.foto={c=c.p+Vector2(0,-40),g=deg_to_rad(20.),al=26.,y=9.,n=0,pi=.20,nom="LA NORIA",lin="Desde arriba se ve hasta Marruecos. Joserra no mira."}
		"tiovivo":if _cobra(5):M.foto={c=c.p+Vector2(0,-60),g=deg_to_rad(-20.),al=15.,y=3.,n=0,pi=.34,nom="EL TIOVIVO",lin="Nacho va en el caballo blanco. Dice que es por la espalda."}
		"leer":M.j.lee_cartel(LIB[(M.n/7)%LIB.size()])
		"belen":M.hud.aviso(["Falta un pastor. Dicen que está en el bar.","El buey es de Nador y la mula, de Cabrerizas. Se llevan bien.","Alguien ha puesto un camión de juguete. Queda mejor."][randi()%3])
		"iftar":
			if float(M.est.hora)>=19.5 or float(M.est.hora)<4.:y.cura(99.);y.sen=true;Snd.sfx("come");M.hud.aviso("Os hacen sitio. Harira, dátiles y té: como nuevos.")
			else:M.hud.aviso("Todo listo para cuando caiga el sol. Volved a esa hora: hay sitio para todos.")
		_ when Mini.JU.has(str(c.d.ac)):M.j.mini.abre(str(c.d.ac))
		_:
			var V:Array={bola=[6,"Una bola de Navidad para el coche. Brilla.",0.],castanas=[5,"Castañas asadas. Queman, pero de las buenas.",4.],turron=[6,"Turrón del duro. José lo parte con el codo.",4.],algodon=[4,"Algodón de azúcar. Fran lleva la barba rosa.",3.],bocata=[7,"Bocadillo de pinchitos. Esto sí que es una feria.",8.],dulces=[5,"Chuparquías con miel. Los dedos, para después.",5.]}[str(c.d.ac)]
			if _cobra(V[0]):M.hud.aviso(V[1]);if V[2]>0.:y.cura(V[2]);y.gesto("vic");M.j.charla.tras("tras_compra",120)
