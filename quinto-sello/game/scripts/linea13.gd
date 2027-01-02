class_name Linea13 extends RefCounted
## 7.0: la Linea 13. Un autobus que no para desde 1994, y se le persigue en Vespino Paseo abajo hasta que pare.
## Cada movil lo mueve a la vez a partir de lo que dice quien manda: por donde va, cuanto aguanta y que esta haciendo.
const LAR:=73.;const ANC:=20.;const AG:=130.;const CAR:=[-19.,0.,19.];const TE:=18000 ## medio largo y medio ancho, aguante, carriles y lo que da tiempo
var M:Mundo;var Q:Juegos;var S:=3.7;var V:=0.;var L:=0.;var hp:=AG;var mx:=AG;var jv:=1.;var p:=Vector2.ZERO;var d:=Vector2.DOWN;var C:=Ent.new();var gy:=0.;var sg:=1.
var at:="";var k:=0;var ar:=[];var cd:=170;var fas:=1;var ult:="";var IT:=[];var n:=0;var cae:=0;var golp:={};var gan:=false;var fl:=0;var am:={};var gen:=[];var D:=3.7;var ay:={};var lej:=0;var vivo:=true
var cg:=0;var tur:=0;var lat:=0;var lsg:=1.;var cal:=0;var cur_:=0.;var par:=0 ## lo de quien juega en este movil: golpe, aceleron, quiebro y caida
func _init(q:Juegos)->void:
	Q=q;M=q.M;var h_:=q.eq().filter(q.humano).size();mx=AG*(.55+.45*h_)*[.8,1.,1.2][int(G.cfg.dif)];hp=mx;sg=1. if Q.sem%2 else -1.;_sitio(true);_mira(1.)
	for h in q.eq():golp[h]=0.
func _sitio(ya:=false)->void: ## los dos ejes pisan el recorrido: asi dobla las esquinas como un autobus
	var A:Array=Q._en(S+.93,L);var B:Array=Q._en(S-.93,L);var q:Vector2=(A[0]+B[0])*.5;var w:Vector2=(A[0]-B[0]).normalized()
	p=q if ya else p.lerp(q,.35);d=w if ya else d.lerp(w,.20).normalized();C.p=p;C.yaw=atan2(d.x,d.y)
func avz(h:Heroe)->float: ## por donde va alguien, con decimales
	var s:=float(Q.pro.get(h.h,0.));var a:Array=Q._en(s);return s+clampf((h.p-a[0]).dot(a[1])/48.,-.6,1.6)
func roza(q:Vector2)->Array: ## a cuanto queda de la chapa, y por que lado
	var o:=q-p;var u:=o.dot(d);var v:=o.dot(d.orthogonal());return [Vector2(maxf(0.,absf(u)-LAR),maxf(0.,absf(v)-ANC)).length(),u,v]
func calado()->bool:return at=="freno" and k>=75
func tras(x:float,y:=0.)->Vector2:return p+d*x+d.orthogonal()*y
## ---------------------------------------------------------------- cada paso
func tick()->void:
	n+=1;if fl>0:fl-=1
	if Q.cu>50:
		_mira(1.)
		if n%16==0:Snd.sfx("bus",-9.,.9,.03,p)
		if n==70:Snd.sfx("claxon13",-2.,1.,.02,p)
		return
	if Q.cu==50:Snd.sfx("claxon13",1.,1.,.02,p);V=.06;M.j.charla.jefe("bus")
	if cae>0:_cae()
	else:
		Q._avance();var m:=-9.
		for h in Q.eq():if Q.humano(h):m=maxf(m,avz(Q.heroe(h)))
		D=S-m;var cu:float=absf(Q._en(S)[1].angle_to(Q._en(S+2.4)[1]));var w:=(.093+.002*float(G.cfg.dif)+clampf((3.1-D)*.012,-.042,.019))*(1.-minf(.40,cu*.34))
		if D>11.:w=.030
		if at=="freno" and k>=42:w=.010 if k<75 else .044
		V=move_toward(V,w,.0024 if at!="freno" else .0065);S+=V;var lq:=12.*sin(n*.011)
		if at=="inter" and k>=52 and k<84:lq=34.*float(ar[0])
		L=lerpf(L,lq,.045 if at!="inter" else .14);_sitio()
		if at!="":k+=1;call("_at_"+at)
		elif M.manda():
			cd-=1;if cd<=0 and D<8.5 and Q.t>100:_elige()
		if M.manda():
			if n%5==0:M.rom.golpe(tras(62.),34.,"jefe");M.rom.golpe(tras(0.),26.,"jefe")
			if n%10==0 and not M.ots.is_empty():Net.game(["jue","bs",snappedf(S,.01),snappedf(V,.001),snappedf(L,.1),snappedf(hp,.1)])
			if hp<=0. and vivo:vivo=false;Q.di(["bx"])
			elif Q.t>TE and vivo:vivo=false;_acaba(false)
		if n%maxi(5,int(15.-V*90.))==0:Snd.sfx("bus",-5.,.75+V*4.,.03,p)
		if n%7==0:M.fx("humo",tras(-LAR-6.,-13.)+Vector2(0,-4))
	_cosas();_yo();_mira(.03)
var mr:=INF ## rumbo de la camara
func _mira(u:float)->void: ## la camara, detras: la calle siempre hacia arriba
	var h:=atan2(-d.x,-d.y)+deg_to_rad(27.)
	if int(G.cfg.gir)<2: ## dobla las esquinas de una vez y no culebrea con cada curva: solo se mueve si la calle cambia de verdad
		if mr==INF:mr=h
		elif cae<=0:
			var s:Vector2=Q._en(S+3.)[1];var h2:=atan2(-s.x,-s.y)+deg_to_rad(27.)
			if absf(angle_difference(mr,h2))>.62 and absf(angle_difference(mr,h))>.30:mr=h2
		h=mr
	M.vis.gm=lerp_angle(M.vis.gm,h,u);M.vis.gman=M.vis.n;M.vis.gob=INF;M.vis.gv=0.
## ---------------------------------------------------------------- lo que hace el
func _elige()->void:
	var O:=["maletas","inter"] if fas==1 else(["maletas","inter","freno","billetes"] if fas==2 else ["maletas","billetes","inter","freno","maletas"]);O=O.filter(func(x):return x!=ult);if ult=="inter" and fas>1 or golp.size()>0 and fas>1 and randf()<.25:O=["freno"]
	var a:String=O[randi()%O.size()];var r:=[]
	match a:
		"maletas":var l:=[0,1,2];l.shuffle();r=[l.slice(0,1 if fas==1 and randf()<.5 else 2),[l[2]] if fas<3 else [l[1],l[2]]]
		"billetes":
			for h in Q.eq():if Q.humano(h) and r.size()<3:r.append(clampf(_lado_de(Q.heroe(h)),-26.,26.))
			if r.size()<2:r.append(-r[0] if absf(r[0])>8. else 20.)
		"inter":
			var s:=0.;for h in Q.eq():if Q.humano(h):var z:=roza(Q.heroe(h).p);if absf(z[1])<LAR+30.:s+=signf(z[2])
			r=[signf(s) if s!=0. else(1. if randf()<.5 else -1.)]
	ult=a;Q.di(["ba",a,r])
func _lado_de(h:Heroe)->float:var a:Array=Q._en(avz(h));return (h.p-a[0]).dot(a[1].orthogonal())
func _fuera()->void:at="";cd=int([0,128,104,84][fas]*[1.3,1.,.82][int(G.cfg.dif)])
func _at_maletas()->void:
	if k==48 or fas>1 and k==92:
		Snd.sfx("escupe",1.,.8,.05,p);M.sacude(2.)
		for i in ar[0 if k==48 else 1]:for j in(1 if fas<3 else 2):_echa("m",S-1.66-j*.35,CAR[i],V*.50,2.4+j*.5)
	if k>(70 if fas==1 else 112):_fuera()
func _at_billetes()->void:
	if k>=42 and k<78 and k%6==0:
		Snd.sfx("lanza",-5.,1.3,.08,p);for l in ar:_echa("b",S-1.62,float(l)+5.*sin(k*1.7),-.040,0.)
	if k>92:_fuera()
func _at_inter()->void:
	if k<52 and k%13==1:Snd.sfx("tac",0.,1.5,.0,p)
	if k==52:Snd.sfx("frena",2.,.8,.05,p);Snd.sfx("claxon13",-1.,1.1,.03,p)
	if k>=54 and k<80:
		var z:=roza(M.yo.p);if M.yo.pat and z[2]*float(ar[0])>0. and absf(z[1])<LAR+6. and z[0]<11.:_toma(1.7,d.orthogonal()*float(ar[0])*6.,"¡VOLANTAZO!")
	if k>104:_fuera()
func _at_freno()->void:
	if k<42 and k%10==1:Snd.sfx("alarma",-9.,1.5,.0,p)
	if k==42:Snd.sfx("frena",3.,.62,.03,p);Snd.sfx("frena",0.,.9,.03,p);M.sacude(4.)
	if k>=42 and k<72 and n%2==0:for s in[-15.,15.]:M.huella(tras(-45.,s),d);if n%6==0:M.fx("humo",tras(-45.,s))
	if k==76:M.texto("¡SE HA CALADO!",p+Vector2(0,-64),Color("ffe080"));Snd.sfx("motor",0.,.5,.02,p)
	if k>76 and k<170 and k%22==0:Snd.sfx("motor",-2.,.5+k*.001,.05,p);M.fx("humo",tras(50.,0.)+Vector2(0,-20))
	if k>176:_fuera();V=.06
func _echa(t:String,s:float,l:float,v:float,vz:float)->void:IT.append({t=t,s=s,l=l,v=v,z=16. if t=="m" else 9.,vz=vz,k=0,y=randf()*TAU,p=Q._en(s,l)[0],q=IT.size()%3,no=false})
func _cosas()->void:
	var Y:=M.yo;if IT.is_empty():return
	for i in IT:
		i.k+=1;i.s+=i.v
		if i.t=="m":
			i.v*=.984;i.z+=i.vz;i.vz-=.21
			if i.z<=0.:
				i.z=0.;if absf(i.vz)>.8:Snd.sfx("tablas",-9.,1.2,.1,i.p);M.fx("polvo",i.p)
				i.vz=-i.vz*.5 if absf(i.vz)>.8 else 0.
		i.p=Q._en(i.s,i.l)[0]
		if Y.pat and not i.no and i.z<20. and i.p.distance_to(Y.p+Y.f*4.)<(15. if i.t=="m" else 11.):
			i.no=true
			if lat>0:_libra()
			elif _toma(1.2 if i.t=="m" else .7,Vector2.ZERO,"¡MALETAZO!" if i.t=="m" else "¡BILLETE, POR FAVOR!"):i.k=9999;_astilla(i)
	IT=IT.filter(func(i):return i.k<(560 if i.t=="m" else 150) and i.s>S-17.)
func _astilla(i:Dictionary)->void:
	if i.t!="m":M.fx("zas",i.p+Vector2(0,-10));return
	Snd.sfx("tablas",-2.,1.,.08,i.p);M.fx("polvo2",i.p);M.rom._cachos(i.p,8.,7,[Color("8a4a2c"),Color("c8a060"),Color("4868a8"),Color("e8dcc0")],1.6,Q._en(i.s)[1],Vector3(2.6,2.,1.6))
## ---------------------------------------------------------------- quien juega aqui
func _libra()->void:
	M.texto("¡POR LOS PELOS!",M.yo.p+Vector2(0,-40),Color("9cf0ff"));M.yo.nv=minf(M.yo.nmax(),M.yo.nv+.8);Snd.sfx("contra",-6.)
func _toma(q:float,emp:Vector2,tx:String)->bool: ## le dan: pierde vida y carrera, pero no se baja de la Vespino
	var Y:=M.yo;if Y.inv>0 or cal>0 or not Y.pat or Y.mod!=0:return false
	if lat>0:_libra();Y.inv=20;return false
	if G.arg.has("dios"):q=0.
	q*=(1.+.09*float(M.est.cap))*Y.dat.def*[1.,.85,.7,.55][Y.eq("ropa")]*[.6,1.,1.35][int(G.cfg.dif)];Y.hp-=maxf(.5,snappedf(q,.5)) if q>0. else 0.;Y.inv=75;Y.gas*=.35;par+=1
	if emp!=Vector2.ZERO:Y.mueve(emp,Ent.AND);Y.vel_=emp
	Y.bot_=5.;Y.vira=1. if randf()<.5 else -1.;M.sacude(5.);M.vis.rojo=1.;Y.son("golpe3",-2.);Y.son("dolor",-2.);M.voz(Y.h,"dol",.8);G.vib(60);M.fx("chispa",Y.p+Vector2(0,-12),Color(1,.5,.45));if tx!="":M.texto(tx,Y.p+Vector2(0,-42),Color("ff9a70"))
	if Y.hp<=.5:cal=120;Y.gas=0.;Y.hp=maxf(1.,Y.vmax()*.45);M.hud.aviso("¡Al suelo! Levantas la Vespino… y él coge aire.");Q.di(["bc",.07])
	return true
func _yo()->void:
	var Y:=M.yo;if not Y.pat:
		if cae<=0 and Y.mod==0 and Y.est==Heroe.LIB:Y.pat=true;Y.mot=1
		return
	if cg>0:cg-=1
	if cal>0:cal-=1;Y.gas=0.;Y.vira=sin(cal*.3)*.9*cal/120.;if cal%12==0:M.fx("polvo",Y.p)
	if lat!=0:
		lat-=1;if lat>0:Y.mueve(Y.f.orthogonal()*lsg*3.6*(lat/14.),Ent.AND);Y.vira=lerpf(Y.vira,-lsg*.9,.4)
		elif lat<-24:lat=0
	if tur>0:tur-=1;Y.gas=move_toward(Y.gas,8.6,.55);if n%2==0:M.fx("fuego" if false else "chispa",Y.p-Y.f*14.+Vector2(0,-4),Color(1,.7,.3))
	if cae<=0 and cal<=0:_choca(Y)
	lej=lej+1 if D>12. and cae<=0 and avz(Y)>=S-D-.5 else 0
	if lej>130: ## se ha quedado muy atras: por un atajo
		lej=0;var s:=floorf(S-5.);var a:Array=Q._en(s);Q.pro[Y.h]=s;Y.p=a[0];Y.der=atan2(a[1].x,a[1].y);Y.gas=4.;Y.vel_=a[1]*4.;Y.inv=40;M.vis.cam(true);M.hud.aviso("Un atajo de los de Fran: otra vez detrás de él.")
func _choca(Y:Heroe)->void:
	var r:=roza(Y.p);var u:float=r[1];var v:float=r[2];if r[0]>7.:return
	if tur>0 and(u<0. or absf(v)>ANC-4.):
		tur=0;M.texto("¡EMBESTIDA!",Y.p+Vector2(0,-44),Color("ffd040"));_da(Y,8.,Y.p+Y.f*10.);Y.gas=1.;Y.bot_=6.;M.sacude(7.);Snd.sfx("boom",-4.);M.fx("boom",Y.p+Y.f*12.+Vector2(0,-10));Y.inv=30
	var o:=d.orthogonal();var pu:=LAR+7.-absf(u);var pv:=ANC+7.-absf(v)
	if pv<pu:
		Y.mueve(o*signf(v)*minf(pv,6.),Ent.AND);if n%10==0:M.fx("chispa",Y.p-o*signf(v)*6.+Vector2(0,-8));Snd.sfx("golpe2",-12.,1.,.1,Y.p)
	else:
		Y.mueve(d*signf(u)*minf(pu,7.),Ent.AND)
		if u>0.:_toma(1.8,d*5.+o*(5. if v>0. else -5.),"¡POR DELANTE NO!")
		elif at=="freno" and k>=42 and k<78:_toma(1.5,-d*4.,"¡FRENAZO!")
		else:Y.gas=minf(Y.gas,V*46.)
func boton(h:Heroe)->bool: ## golpe, quiebro y aceleron
	if Q.cu>50 or cal>0 or cae>0:return true
	if h.pul(G.ATQ):pega(h)
	elif h.pul(G.ESQ) and lat==0:
		var s:=h.eje.dot(h.f.orthogonal());if absf(s)<.25:s=-_lado_de(h);if absf(s)<4.:s=1.
		lsg=signf(s);lat=14;h.son("esquiva",-3.);M.fx("polvo",h.p)
	elif h.pul(G.DON) and tur<=0:
		if h.nv<2.5:h.son("no",-6.);M.texto("Sin fuelle",h.p+Vector2(0,-40),Color("c0c8d8"))
		else:h.nv-=2.5;tur=50;h.son("esprint",0.);h.son("motor",0.,1.5);M.texto("¡A TODO GAS!",h.p+Vector2(0,-42),Color("ffb040"));M.voz(h.h,"don",1.)
	return true
func pega(h:Heroe)->void:
	if cg>0 or cae>0:return
	cg=17;h.mga=16;h.son("tajo1",-5.,1.05);var q:=h.p+h.f*14.
	for i in IT:
		if i.t=="m" and i.p.distance_to(q)<30.:i.no=true;i.k=9999;_astilla(i);h.nv=minf(h.nmax(),h.nv+.5);M.texto("¡FUERA!",i.p+Vector2(0,-26),Color("ffe9a0"));return
	var r:=roza(h.p+h.f*6.);if r[0]>30.:return
	_da(h,(2.1 if r[1]<-50. else 1.5)*(1.7 if calado() else 1.),h.p+(p-d*r[1]*0.-h.p).limit_length(20.))
func _da(h:Heroe,q:float,w:Vector2)->void:
	M.fx("chispa",w+Vector2(0,-14));M.fx("zas",w+Vector2(0,-14));Snd.sfx("golpe2",-1.,.9,.08,w);Snd.sfx("chapa",-4.,.9,.1,w);M.sacude(2.5);G.vib(25);h.nv=minf(h.nmax(),h.nv+.3);M.voz(h.h,"ata",.25);Q.di(["bp",h.h,q])
## ---------------------------------------------------------------- lo que se cuentan los moviles
func rec(a:Array)->void:
	match a[1]:
		"bs":
			if M.manda():return
			var s:=float(a[2]);S=s if absf(S-s)>1.5 else lerpf(S,s,.3);V=float(a[3]);L=lerpf(L,float(a[4]),.3);hp=float(a[5]);_fase()
		"ba":
			if cae>0:return
			at=str(a[2]);k=0;ar=a[3];M.fx("aro",p);Snd.sfx("ruge" if at in["maletas","billetes"] else "alerta",-3.,.8,.04,p)
			var x:String={maletas="¡VAN MALETAS!",billetes="¡EL REVISOR!",inter="¡VOLANTAZO A LA VISTA!",freno="¡QUE FRENA!"}[at];Q._pinta(x,62)
		"bp":
			golp[a[2]]=float(golp.get(a[2],0.))+float(a[3]);fl=6;if M.manda():hp=maxf(0.,hp-float(a[3]));_fase()
		"bc":if M.manda():hp=minf(mx,hp+mx*float(a[2]))
		"bx":cae=1;at="";Q._pinta("¡SE VA, SE VA…!",120);Snd.sfx("frena",3.,.55,.02,p);if M.solo():M.lento_=70
func _fase()->void:
	var f:=1 if hp>mx*.66 else(2 if hp>mx*.33 else 3)
	if f<=fas:return
	fas=f;Snd.sfx("claxon13",1.,.85,.02,p);M.sacude(6.);M.fx("boom",tras(-70.)+Vector2(0,-20));Q._pinta("SE LE HA CALENTADO EL MOTOR" if f==2 else "¡ÚLTIMA PARADA!",100)
## ---------------------------------------------------------------- vuelca
func _cae()->void:
	cae+=1;V=move_toward(V,0.,.00085);S+=V;_sitio();var z:=clampf(cae/105.,0.,1.);gy=sg*1.15*z*z*(3.-2.*z)
	if V>.01 and n%2==0:for s in[-15.,15.]:M.huella(tras(-45.,s),d)
	if cae<104:
		if n%4==0:M.fx("humo",tras(randf_range(-60,60),sg*16.));M.fx("chispa",tras(randf_range(-60,60),sg*18.)+Vector2(0,-4))
		if cae%26==5:Snd.sfx("frena",1.,.6,.1,p);if M.manda():M.rom.golpe(p,44.,"jefe")
	if cae==100:
		M.sacude(13.);G.vib(140);Snd.sfx("boom",3.);Snd.sfx("rompe",2.,.7);Snd.sfx("cristal",0.);for i in 9:M.fx("polvo2",tras(-64.+16.*i,sg*randf_range(18,34)));M.fx("humo",tras(-64.+16.*i,sg*randf_range(10,30)))
		M.rom._cachos(tras(0.,sg*24.),12.,26,[Color("a83434"),Color("e8dcc0"),Color("88b8d0"),Color("d8d8e0")],2.4,d,Vector3(3.4,2.4,1.8))
		if M.manda():M.rom.golpe(tras(40.,sg*26.),40.,"jefe");M.rom.golpe(tras(-40.,sg*26.),40.,"jefe")
	if cae==150:
		var i:=0
		for h in["encarni","paco","loli","pepe","mimuna"]:var x:=Cine.Doble.new().pon(h,tras(44.-i*9.,-sg*(24.+7.*(i%2))),i);x.va=M.cine._libre(tras(30.-i*26.,-sg*(52.+12.*(i%3))));x.vel=.75;x.f=-d.orthogonal()*sg;gen.append(x);i+=1
	for x in gen:x.paso()
	if cae>170 and cae%62==40 and gen.size()>0:
		var i:int=(cae-170)/62;var F_:=["¡Yo solo iba al mercado!","Me subí con un billete en pesetas.","¿Esto es Cabrerizas?","Me he leído el periódico del 94… entero.","Y encima, sin calefacción."]
		if i<gen.size():M.texto(F_[i],gen[i].p+Vector2(0,-40),Color("fff0c0"));gen[i].gesto("bra" if i%2 else "hab");Snd.sfx("texto",-4.)
	if cae==480 and M.manda():_acaba(true)
func _acaba(si:bool)->void:
	gan=si;var T:=0.;for h in golp:T+=golp[h]
	var O:=Q.eq();O.sort_custom(func(a,b):return float(golp.get(a,0.))>float(golp.get(b,0.)));var R_:=[];for h in O:R_.append([h,"%d%%"%roundi(100.*float(golp.get(h,0.))/maxf(1.,T)),"de los golpes"])
	var g:=12
	if si:
		var v:=int(M.est.fl.get("bus",0));M.est.fl.bus=v+1;g=260 if v==0 else 110
		if v==0:M.est.vmax=int(M.est.vmax)+2;M.yo.hp=M.yo.vmax()
		var b:=int(M.est.fl.get("rec_bus0",0));if b==0 or Q.t<b:M.est.fl.rec_bus0=Q.t
		M.toca_est()
	Q.di(["fin",R_,"LA 13 HA PARADO · "+Juegos.reloj(Q.t) if si else "SE HA ESCAPADO",g])
## ---------------------------------------------------------------- los amigos
func amigo(h:Heroe)->void:
	var a=am.get(h.h);if a==null:var i:=am.size();a={s=-.3-.45*(i/2),l=-13. if i%2 else 13.,v=0.,i=i};am[h.h]=a
	h.pat=true;h.mot=1
	if Q.cu<=50:
		var c:int=(n+a.i*41)%164;var gp:float=2.15+.34*a.i;if c<60 and at!="maletas" and cae<=0:gp=1.68
		if cae>0:gp=3.2+.4*a.i
		a.v=move_toward(a.v,clampf(V+(S-gp-a.s)*.045,0.,.145),.0052);a.s+=a.v;var l:float=[-15.,15.,-6.,7.][a.i%4]+4.*sin(n*.02+a.i)
		if at=="maletas" and k<96:
			var pe:Array=ar[0]+([] if k<50 else ar[1]);var b_:=1e9;for j in 3:if not j in pe and absf(CAR[j]-l)<b_:b_=absf(CAR[j]-l);l=CAR[j]+float(a.i%2)*6.-3.
		for o in IT:if o.t=="m" and o.s>a.s and o.s-a.s<1.8 and absf(o.l-a.l)<15.:l=o.l+(24. if a.l>=o.l else -24.)
		a.l=lerpf(a.l,clampf(l,-30.,30.),.07)
		if c==46 and S-a.s<2.1 and cae<=0:
			h.mga=16;h.son("tajo1",-10.);M.fx("chispa",h.p+h.f*14.+Vector2(0,-14));Snd.sfx("chapa",-9.,1.,.1,h.p);if randf()<.3:M.voz(h.h,"ata",1.)
			var tu:=0.;for w in M.jugs():tu+=float(golp.get(w.h,0.)) ## los amigos ayudan, no lo hacen por ti
			if M.manda():
				var q_:=.38 if tu*5.>float(Q.t)/60. else .17
				hp=maxf(0.,hp-q_);golp[h.h]=float(golp.get(h.h,0.))+q_;_fase()
	var e:Array=Q._en(a.s,a.l);var ant:=h.p;h.p=h.p.lerp(e[0],.25) if h.p.distance_to(e[0])<120. else e[0];var y:=atan2(e[1].x,e[1].y);var g:=angle_difference(h.der,y);h.der+=clampf(g*.2,-.1,.1);h.vira=lerpf(h.vira,clampf(g*2.4,-1.,1.),.1);h.f=Vector2(sin(h.der),cos(h.der));h.vel_=h.p-ant;h.gas=h.vel_.length()
	if n%maxi(5,int(14.-h.gas*1.6))==0:h.son("motor",-22.+h.gas*.7,.7+h.gas*.16,.03)
## ---------------------------------------------------------------- dibujo
func _cuadro()->int:
	if cae>0:return 8+(n/5)%4 if cae<66 else 13
	if calado():return 12
	if at in["maletas","billetes"]:return 6+(n/6)%2 if k<46 else 8+(n/4)%4
	if at=="freno" or at=="inter":return 6+(n/6)%2
	return int(n*(.05+V*2.2))%6
func dib(e:Lapiz)->void:
	var tum:=cae>=66;C.cuad(_cuadro(),.26 if not tum else .030);var mo:=Vector2(sin(n*1.3)*.8,0.) if at!="" and k<46 else Vector2.ZERO;var de:=Vector4.ZERO
	if fl>2:de=Vector4(1,.96,.9,.45)
	elif at!="" and k<46 and n%10<4:de=Vector4(1,.4,.2,.22)
	var ya:=C.yaw+gy;var dd:=Vector2(sin(ya),cos(ya));for i in[-52.,-26.,0.,26.,52.]:e.sombra(p+dd*i,31.,.62)
	e.fig("j_autobus",p+mo,absf(sin(n*.31))*V*9.,ya,C.fa_,C.fb_,C.mz_,Color.WHITE,de)
	var no:float=M.vis.noc;var o:=dd.orthogonal();if not tum:
		if no>.2:for s in[-13.,13.]:e.halo(p+dd*(LAR+3.)+o*s,15.,19.,Color(1,.92,.7,no));e.halo(p-dd*(LAR+2.)+o*s,18.,12.,Color(1,.15,.1,.7*no))
		if at=="freno" and k<72 and n%8<5:for s in[-16.,16.]:e.halo(p-dd*(LAR+3.)+o*s,21.,34.,Color(1,.12,.06,1.));e.halo(p-dd*(LAR+3.)+o*s,21.,15.,Color(1,.7,.5,1.))
		if at=="inter" and k<80 and k%13<8:for x in[-LAR-2.,0.,LAR+2.]:e.halo(p+dd*x+o*18.*float(ar[0]),18.,32.,Color(1,.55,.06,1.));e.halo(p+dd*x+o*18.*float(ar[0]),18.,13.,Color(1,.9,.5,1.))
	if calado():for i in 5:e.mota(Lapiz.v3(p-dd*50.+Vector2(cos(n*.12+i*1.26),sin(n*.12+i*1.26))*24.,66.),8.,Color("ffe060"),3)
	if at=="maletas" and k<48:_franjas(e,ar[0].map(func(i):return CAR[i]),k/48.)
	elif at=="maletas" and fas>1 and k>=54 and k<92:_franjas(e,ar[1].map(func(i):return CAR[i]),(k-54)/38.)
	elif at=="billetes" and k<44:_franjas(e,ar,k/44.)
	elif at=="inter" and k<56: ## por ahi va a caer
		var a:=.25+.35*absf(sin(k*.24));for x in 6:var q:=p+dd*(-60.+24.*x)+o*float(ar[0])*26.;var w:=o*float(ar[0])*13.;e.tri(Lapiz.v3(q+w,1.5),Lapiz.v3(q+dd*8.,1.5),Lapiz.v3(q-dd*8.,1.5),Color(1,.55,.1,a),Color(1,.55,.1,a*.4),Color(1,.55,.1,a*.4),true)
	elif at=="freno" and k<60:_franjas(e,[0.,-17.,17.],k/60.,8)
	for i in IT:
		var r:float=i.y+(i.k*.22 if i.z>0. else 0.)
		if i.t=="m":e.obj("g_maleta%d"%i.q,i.p,i.z,r,Color.WHITE,1.15,i.k*.2 if i.z>0. else 0.);e.sombra(i.p,11.,.5);e.aro(i.p,.9,12.,1.7,Color(1.,.32,.15,.75),true)
		else:e.obj("g_billete",i.p,i.z+2.*sin(i.k*.3),i.k*.3,Color(1.25,1.2,1.1),1.3,.5);e.sombra(i.p,6.,.4)
	for x in gen:x.dib(e)
	if Q.cu<=0 and cae<=0:Q._flechas(e)
	if tur>0:e.halo(M.yo.p-M.yo.f*15.,8.,26.,Color(1,.55,.15,.9))
func _franjas(e:Lapiz,Lx:Array,u:float,m:=15)->void: ## carriles por los que va a venir algo
	for l in Lx:
		for j in m:
			var s:=S-1.72-j*.40;var A:Vector2=Q._en(s,float(l))[0];var B:Vector2=Q._en(s-.26,float(l))[0];var a:=(1.-j/float(m+1))*(.18+.5*u)*(.6+.4*sin(n*.35-j*.8));e.cinta(Lapiz.v3(A,1.3),Lapiz.v3(B,1.3),13.,Color(1.,.22,.10,a),true)
func hud(H:Control)->void:
	var W:=H.size;var w:=minf(180.,W.x-150.);var x:=W.x*.5-w*.5;var y:=W.y-13. if not G.used_touch else 32.;jv=lerpf(jv,hp/mx,.12);T.h(H,"LA LÍNEA 13",Vector2(W.x*.5,y-3.),Color("ffdca0"),0,10.);T.barra(H,Rect2(x,y+1,w,6),clampf(hp/mx,0.,1.),Color("e83848"),clampf(jv,0.,1.))
	for s in[-1,1]:T.rombo(H,Vector2(W.x*.5+s*(w*.5+3),y+4),5.,T.NOC);T.rombo(H,Vector2(W.x*.5+s*(w*.5+3),y+4),3.6,T.ORO)
	for f in[.33,.66]:H.draw_rect(Rect2(x+w*f,y+1,1.2,6),Color(0,0,0,.6))
	if cae>0:return
	var yy:=y-14. if not G.used_touch else y+20.;var q:=TE-Q.t
	if Q.t<620 and H.av.is_empty():T.s(H,"ATACAR: golpe · ESQUIVAR: quiebro · DON: acelerón" if not G.used_touch else "Botón grande: golpe. Esquivar: quiebro. El del don: acelerón.",Vector2(W.x*.5,yy),Color(T.CRE,minf(1.,(620-Q.t)/40.)),0)
	elif D>6.5 and n%40<30:T.s(H,"Va %d metros por delante. ¡Dale gas!"%int(D*3.),Vector2(W.x*.5,yy),Color("ffb080"),0)
	elif q<3600:T.s(H,"Se escapa en %d:%02d"%[q/3600,(q/60)%60],Vector2(W.x*.5,yy),Color("ff8060") if n%40<28 else T.CRE,0)
	elif calado():T.s(H,"¡Ahora! Está calado: pega el doble.",Vector2(W.x*.5,yy),T.ORO,0)
## ---------------------------------------------------------------- el robot de pruebas
func robot(bo)->void:
	var Y:=M.yo;var s:=avz(Y);var l:=-14. if (n/400)%2 else 14.
	if at=="maletas" or at=="billetes" and k<60:
		var pe:Array=(ar[0]+(ar[1] if k>50 else [])).map(func(i):return CAR[i]) if at=="maletas" else ar;var b_:=-1.
		for c in CAR:
			var m:=1e9
			for z in pe:m=minf(m,absf(c-float(z)))
			if m>b_:b_=m;l=c
	elif at=="freno" and k<80:l=36.*signf(_lado_de(Y)+.1)
	elif at=="inter":l=-30.*float(ar[0]) if k<84 else 0.
	for o in IT:if o.t=="m" and o.s>s and o.s-s<2.4 and absf(o.l-l)<16.:l=o.l+(24. if l>=o.l else -24.)
	bo.eje=(Q._en(s+1.5,l)[0]-Y.p).normalized();bo.b=0
	if roza(Y.p+Y.f*6.)[0]<28. and n%19==0 or IT.any(func(o):return o.t=="m" and o.p.distance_to(Y.p+Y.f*14.)<28.) and n%3==0:bo.b=G.ATQ
	elif n%7==0 and lat==0 and IT.any(func(o):return o.p.distance_to(Y.p+Y.f*16.)<22. and not o.no):bo.b=G.ESQ
	elif Y.nv>3. and roza(Y.p)[0]<90. and at=="" and n%60==0:bo.b=G.DON
