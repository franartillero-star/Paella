class_name Juegos extends RefCounted
## Lo que se juega entre los cinco por la ciudad: carreras de Vespino, futbito en la arena y el escondite de Melilla la Vieja.
## Los amigos que no lleva nadie los mueve el juego. Con varios moviles, la pelota, los rivales y los resultados son cosa de quien manda
static var J:={};static var ron:=0
var M:Mundo;var on:="";var t:=0;var cu:=0;var fin_:=0;var res:=[];var ti:="";var ix:=0;var pq:=-999;var sem:=0;var av_:="";var avk:=0;var au:=false
func _init(m:Mundo)->void:
	M=m
	if J.is_empty():
		J=JSON.parse_string(FileAccess.get_file_as_string("res://mapa/juegos.json"))
		for c in J.cir+[J.bus]:var q:=PackedVector2Array();for a in c.p:q.append(Vector2(a[0],a[1])*16.);c.q=q
	if M.map.id!="r":return
	for i in J.cir.size():_cartel("moto",i,px(J.cir[i].s),"CARRERA")
	var k:Array=J.campo;_cartel("fut",0,Vector2(k[0]-3.,k[1]+k[3]*.5)*16.,"FUTBITO");_cartel("esc",0,px(J.esc.c)+Vector2(-20,0),"ESCONDITE")
	if int(M.est.cap)>=1:_cartel("faro",0,Coloso.CEN+Vector2(0,150),"EL FARO");_cartel("bus",0,px(J.bus.s),"PARADA DE LA 13")
static func px(a)->Vector2:return Vector2(float(a[0])*16.+8.,float(a[1])*16.+8.)
var car:=[]
func _cartel(k:String,i:int,q:Vector2,ct:String)->void:
	q=M.cine._libre(q);var b:=Fiesta.Bulto.new(q,1,1,{jue=k,i=i,ct=ct,libre=true});M._pon(b);car.append([k,i,q])
func heroe(h:String)->Heroe:
	if M.yo.h==h:return M.yo
	for o in M.ots:if o.h==h:return o
	for c in M.com:if c.h==h:return c
	return null
func humano(h:String)->bool:return M.yo.h==h or M.ots.any(func(o):return o.h==h)
func eq()->Array:return Dat.HE.filter(func(h):return heroe(h)!=null)
## ---------------------------------------------------------------- empezar y acabar
func propone(d:Dictionary)->void:
	if on!="" or M.jefe or M.arena.size()>0:return
	var k:String=d.jue;var i:=int(d.i)
	if k=="faro" and not M.manda():M.hud.aviso("Al Faro lo despierta quien ha montado la partida.");return
	if M.n-pq>420 or ix!=i or av_!=k:
		pq=M.n;ix=i;av_=k;Snd.sfx("menu");var r:=int(M.est.fl.get("rec_%s%d"%[k,i],0))
		match k:
			"moto":M.hud.aviso("CARRERA DE VESPINOS: %s, %s.%s Púlsalo otra vez para salir."%[J.cir[i].nom,"dos vueltas" if int(J.cir[i].v)==2 else "de punta a punta"," Vuestro récord: %s."%reloj(r) if r>0 else ""])
			"faro":M.hud.aviso("EL FARO se ha levantado. Baja aquí por las noches y pisa lo que pilla. %sPúlsalo otra vez para esperarlo."%("" if M.noche() else "Aún es de día: os quedáis hasta que oscurezca. "))
			"bus":M.hud.aviso("LA LÍNEA 13. No para desde 1994, y lleva gente dentro. Se la persigue en Vespino por el Paseo hasta que pare.%s Púlsalo otra vez para salir."%(" Vuestro récord: %s."%reloj(r) if r>0 else ""))
			"fut":M.hud.aviso("FUTBITO EN LA ARENA contra Los del Real. Dos minutos. Abdel se pone de portero con el trapo. Púlsalo otra vez para jugar.")
			"esc":M.hud.aviso("EL ESCONDITE. Unos se hacen pasar por macetas y cubos y otro busca. %s Púlsalo otra vez para empezar."%("Esta vez buscas tú." if M.ots.is_empty() and ron%2==0 else("Esta vez te escondes." if M.ots.is_empty() else "Os vais turnando.")))
		return
	pq=-999;M.pide(["juego",k,i])
func pon(k:String,i:int,ro:=-1)->void: ## quien manda: arranca para todos
	if on!="" or M.jefe or M.arena.size()>0 or M.trans or M.map.id!="r":return
	if k=="faro":Coloso.empieza(M);return
	if ro>=0:ron=ro
	var a:=["jue","ini",k,i,randi()&0xffff,ron];Net.game(a);rec(a);if k=="esc":ron+=1
func deja()->void: ## alguien lo deja a medias
	if on=="":return
	var a:=["jue","nada"];Net.game(a);rec(a)
func _pinta(x:String,d:=110)->void:av_=x;avk=d
func di(a:Array)->void: ## lo que ha pasado en este movil: se cuenta a todos
	a=["jue"]+a;Net.game(a);rec(a)
func rec(a:Array)->void:
	match a[1]:
		"ini":_ini(str(a[2]),int(a[3]),int(a[4]),int(a[5]))
		"nada":M.hud.aviso("Lo dejáis para otro rato.");_limpia()
		"fin":res=a[2];ti=str(a[3]);fin_=1;Snd.sfx("victoria_c");_celebra(int(a[4]))
		"bs","ba","bp","bc","bx" when on=="bus":li.rec(a)
		"s" when on=="moto":for i in mini(bo.size(),a[2].size()):bo[i].s=lerpf(bo[i].s,float(a[2][i]),.5)
		"ll" when on=="moto":
			if not lle.has(a[2]):
				lle[a[2]]=int(a[3]);var h:=heroe(str(a[2]))
				if h==M.yo:_pinta("¡%dº!"%lle.size(),150);Snd.sfx("capitulo")
				elif h:M.hud.aviso("%s ya ha llegado."%Guion.NOM.get(h.h,h.h))
		"ch" when on=="fut" and M.manda():var b=cu_.get(str(a[2]));if b:_chuta(b,Vector2(a[3],a[4]),int(a[5]))
		"f" when on=="fut" and not M.manda():_fut_rx(a)
		"c" when on=="fut":_pinta("BALÓN AL CENTRO",70);_saque(int(a[2]))
		"g" when on=="fut":_gol(int(a[2]),str(a[3]))
		"pi" when on=="esc":_pillado(str(a[2]))
		"ro" when on=="esc":_rompe(int(a[2]))
func _ini(k:String,i:int,s:int,ro:int)->void:
	on=k;ix=i;sem=s;ron=ro;t=0;cu=230;fin_=0;res=[];au=false
	for b in M.E.values():
		if b is Bicho and not b.jefe:M.E.erase(b.id)
	M.P=[];M.vida=M.vida.filter(func(v):return v.t!="coche");if M.manda():M.hor_=maxi(M.hor_,7200)
	for h in eq():var x:=heroe(h);x.ges="";x.sen=false;x.gas=0.;x.vel_=Vector2.ZERO;if x!=M.yo or x.est==Heroe.LIB:x.pat=false;x.mot=0
	M.yo._a(Heroe.LIB);M.yo.rast=[];call("_i_"+k);M.toca_est()
func _limpia()->void:
	if on=="":return
	for h in eq():
		var x:=heroe(h);if x.mod!=2:x.sit=Vector2.ZERO;x.ges=""
		if on=="esc" and x.mod==1:x.p=M.cine._libre(M.yo.p+Vector2(randf_range(-26,26),randf_range(-26,26)))
	if on=="moto" or on=="bus":
		li=null;if M.yo.pat:M.yo.baja()
		for c in M.com:c.pat=false;c.mot=0
	on="";fin_=0;M.vis.gman=M.vis.n-999;M.j.musica()
func _celebra(g:int)->void:
	if g>0 and M.manda():M.duros(g)
	var i:=0
	for h in eq():var x:=heroe(h);if x.mod!=2 and not x.pat and x.est==Heroe.LIB:x.gesto(["vic","apl","bai","ris","vic"][i%5],i*9);i+=1
	if M.j.charla:M.j.charla.tras({moto="tras_carrera",fut="tras_futbol",esc="tras_escondite",bus="tras_bus"}[on],60)
func para()->bool:return on!="" and(cu>50 and not(on=="esc") or on=="esc" and bus==M.yo.h and cu>0 or fin_>0)
var rum_:=3000
func _rumor()->void: ## alguien lo ha visto: asi se entera uno de que estan
	var E:Dictionary=M.est.fl;if M.n<rum_ or int(M.est.cap)<1 or M.map.id!="r" or M.quieto() or M.jefe or M.arena.size()>0 or M.yo.pat or M.cerca(M.yo.p,260.)!=null or Guion.M()==null:return
	if not E.has("pis_bus") and not E.has("bus"):E.pis_bus=1;rum_=M.n+15000;M.hud.aviso("Dicen que por el Paseo sigue pasando la 13. La quitaron en 1994. Su parada sale en el mapa, en amarillo.")
	elif not E.has("pis_faro") and not E.has("farazo") and int(M.est.cap)>=2:E.pis_faro=1;rum_=M.n+15000;M.hud.aviso("Esta noche el Faro no da luz: da pasos. Lo han visto en la explanada de debajo de Melilla la Vieja. Sale en el mapa, en amarillo.")
static func reloj(k:int)->String:return "%d:%02d,%d"%[k/3600,(k/60)%60,(k%60)/6]
func tick()->void:
	if avk>0:avk-=1
	if on=="":
		if M.n%300==0:_rumor()
		return
	if fin_>0:
		fin_+=1;if fin_>420 or fin_>90 and G.bits()&G.ATQ:_limpia()
		return
	if cu>0:
		cu-=1
		if on!="esc" and cu in[200,150,100]:Snd.sfx("tin",0.,.7)
		if cu==50 and on!="esc":Snd.sfx("tin",2.,1.4)
	if cu<=50 or on=="esc":t+=1
	call("_t_"+on)
func amigo(h:Heroe)->bool: ## true si a este amigo lo mueve el juego
	if on=="":return false
	match on:
		"moto":_a_moto(h)
		"bus":li.amigo(h)
		"fut":_a_fut(h)
		"esc":_a_esc(h)
	return true
func musica()->String:return {bus="j_g_joaquin",moto="moto",fut="f_feria",esc="vieja2"}.get(on,"")
## ================================================================ CARRERA
var bo:=[];var lle:={};var pro:={};var R:PackedVector2Array;var tot:=0.;var vu_:=1;var malo:=0;var atas_:=0;var resc:=-1;var cer:=true;var li:Linea13=null
func _i_moto()->void:
	var c:Dictionary=J.cir[ix];R=c.q;vu_=int(c.v);cer=c.cierra;tot=float(R.size()*vu_-(0 if c.cierra else 1));lle={};pro={};bo=[];malo=0;atas_=0;resc=-1;var d:=(R[2]-R[0]).normalized();var y:=atan2(d.x,d.y);var i:=0
	for h in eq():
		var x:=heroe(h);var q:=R[0]-d*(10.+22.*(i/2))+d.orthogonal()*(-11. if i%2 else 11.);pro[h]=0.
		if x.mod==2:i+=1;continue
		x.p=q if x.cabe(q,Ent.AND) else R[0]-d*8.*i;x.pat=true;x.mot=1;x.der=y;x.yaw=y;x.f=d;x.vira=0.
		if x.mod==1:bo.append({h=h,s=-.2-.45*(i/2),l=-11. if i%2 else 11.,v=0.,k=.094+.011*float((sem>>(i*2))&3)/3.,f=float((sem>>i)%7)})
		i+=1
	M.vis.cam(true);Snd.sfx("motor",-4.,.8);_pinta("",0)
func _i_bus()->void: ## la persecucion: todos a la moto y el autobus, delante
	R=J.bus.q;cer=true;vu_=1;tot=1e6;lle={};pro={};bo=[];malo=0;atas_=0;resc=-1;li=null;var i:=0
	for h in eq():
		var x:=heroe(h);var a:=_en(-.3-.45*(i/2),-13. if i%2 else 13.);pro[h]=0.
		if x.mod==2:i+=1;continue
		x.p=a[0] if x.cabe(a[0],Ent.AND) else _en(-.4*i)[0];x.pat=true;x.mot=1;x.der=atan2(a[1].x,a[1].y);x.yaw=x.der;x.f=a[1];x.vira=0.;i+=1
	li=Linea13.new(self);M.vis.cam(true);Snd.sfx("motor",-4.,.8);_pinta("",0)
func _t_bus()->void:li.tick()
func _d_bus(e:Lapiz)->void:li.dib(e)
func _en(s:float,l:=0.)->Array: ## punto y direccion del circuito en s
	var n_:=R.size();var c:=cer;var i:=floori(s);var u:=s-i;var g:=func(k:int)->Vector2:return R[posmod(k,n_)] if c else R[clampi(k,0,n_-1)]
	var a:Vector2=g.call(i);var b:Vector2=g.call(i+1);var d:Vector2=(g.call(i+2)-g.call(i-1)).normalized();if s<0. and not c:a=R[0]+d*s*48.;b=a
	return [a.lerp(b,u)+d.orthogonal()*l,d]
func _t_moto()->void:
	if cu>50:return
	var mx:=_avance()
	for b in bo:
		if lle.has(b.h):b.v=move_toward(b.v,.02,.002);b.s+=b.v;continue
		var d0:Vector2=_en(b.s)[1];var d1:Vector2=_en(b.s+2.4)[1];var cur:=absf(d0.angle_to(d1));var go:=clampf((mx-b.s)*.010,-.030+.008*float(G.cfg.dif),.020)*(.6+.4*float(G.cfg.dif))
		var w:float=(float(b.k)+.004*float(G.cfg.dif)+go)*(1.-minf(.42,cur*.34));b.v=move_toward(b.v,w,.0016);b.s+=b.v;b.l=lerpf(b.l,8.*sin(b.s*.23+b.f)+b.f-3.,.02)
		if b.s>=tot:if M.manda():di(["ll",b.h,t])
		pro[b.h]=b.s
	if M.manda():
		if t%30==0 and bo.size()>0 and not M.ots.is_empty():Net.game(["jue","s",bo.map(func(b):return snappedf(b.s,.01))])
		var hu:=eq().filter(humano);var fa:=hu.filter(func(h):return not lle.has(h)).size()
		if fa==0 and(lle.size()==eq().size() or t%60==0) or lle.size()>0 and hu.size()>fa and t-int(lle[hu.filter(func(h):return lle.has(h))[0]])>1500 or t>18000 or lle.size()==eq().size()-1 and t-int(lle.values().max())>2700:_f_moto()
func _avance()->float: ## por donde va cada persona
	var n_:=R.size();var mx:=0.
	for h in eq():
		if not humano(h):continue
		var x:=heroe(h)
		for k in range(6,0,-1):
			if pro[h]+k<=tot+.5 and x.p.distance_to(R[posmod(int(pro[h])+k,n_)])<62.:pro[h]=floorf(pro[h])+k;break
		mx=maxf(mx,pro[h])
		if x==M.yo and not lle.has(h):
			if pro[h]>=tot-.6:di(["ll",h,t])
			var d:Vector2=_en(pro[h])[1];malo=malo+1 if x.f.dot(d)<-.45 and absf(x.gas)>1. else 0
			atas_=atas_+1 if absf(x.gas)<.9 or x.vel_.length()<.5 else 0 ## contra una pared un rato
			if x.p.distance_to(R[posmod(int(pro[h]),n_)])>330. and t%20==0 or atas_>(150 if on!="bus" else 60):
				if int(pro[h])==resc:pro[h]=minf(tot,pro[h]+1.)
				resc=int(pro[h]);atas_=0;x.p=R[posmod(int(pro[h]),n_)];x.der=atan2(d.x,d.y);x.gas=0.;x.vel_=Vector2.ZERO;M.hud.aviso("De vuelta al circuito.")
	return mx
func _f_moto()->void:
	var O:=puestos();var L:=[];var pr:=[25,15,10,6,4];var g:=0
	for i in O.size():
		if humano(O[i]):g=maxi(g,pr[mini(i,4)])
		L.append([O[i],"%dº"%(i+1),reloj(int(lle[O[i]])) if lle.has(O[i]) else "sin llegar"])
	var m:=999999;for h in lle:if humano(h):m=mini(m,int(lle[h]))
	var k:="rec_moto%d"%ix;var re:bool=m<999999 and(not M.est.fl.has(k) or m<int(M.est.fl[k]));if re:M.est.fl[k]=m;M.toca_est()
	di(["fin",L,"¡RÉCORD! "+reloj(m) if re else "CARRERA TERMINADA",g])
func puestos()->Array:
	var O:=eq();O.sort_custom(func(a,b):
		if lle.has(a)!=lle.has(b):return lle.has(a)
		return lle[a]<lle[b] if lle.has(a) else pro[a]>pro[b]);return O
func _a_moto(h:Heroe)->void:
	for b in bo:
		if b.h!=h.h:continue
		var a:=_en(b.s,b.l);var ant:=h.p;h.p=h.p.lerp(a[0],.25) if h.p.distance_to(a[0])<120. else a[0];var y:=atan2(a[1].x,a[1].y);var g:=angle_difference(h.der,y);h.der+=clampf(g*.2,-.1,.1);h.vira=lerpf(h.vira,clampf(g*2.4,-1.,1.),.1);h.f=Vector2(sin(h.der),cos(h.der));h.vel_=h.p-ant;h.gas=h.vel_.length();h.pat=true;h.mot=1
		var D:=M.yo.p-h.p;if M.yo.pat and D.length()<15. and D.length()>.1:M.yo.mueve(D.normalized()*1.6,Ent.AND);b.v*=.97;if M.n%20==0:M.fx("chispa",h.p+D*.5+Vector2(0,-8));Snd.sfx("golpe2",-10.)
		if M.n%maxi(5,int(14.-h.gas*1.6))==0:h.son("motor",-22.+h.gas*.7,.7+h.gas*.16,.03)
func _d_moto(e:Lapiz)->void:
	_flechas(e)
	for z in([0.] if cer else[0.,tot]):var a:=_en(z);if a[0].distance_to(M.yo.p)<620.:e.obj("g_meta",a[0],0.,atan2(a[1].x,a[1].y),Color.WHITE,1.)
	for k in range(0,R.size(),20):
		if k==0 or R[k].distance_to(M.yo.p)>420.:continue
		var a:=_en(k);for l in[-26.,26.]:e.obj("g_cono",a[0]+a[1].orthogonal()*l,0.,k)
func _flechas(e:Lapiz)->void:
	var s:float=pro.get(M.yo.h,0.);var co:=Color(1.,.80,.25)
	for k in range(1,15): ## flechas en el suelo: por ahi
		var i:=int(s)+k;if i>=tot:break
		if i%2:continue
		var a:=_en(i);var q:Vector2=a[0];var d:Vector2=a[1]*7.;var o:=d.orthogonal();var al:=(1.-k/15.)*(.55+.35*sin(M.n*.15-k));var P:=func(v:Vector2)->Vector3:return Lapiz.v3(v,1.4)
		e.tri(P.call(q+d),P.call(q-d*.5+o),P.call(q-d*.1),Color(co,al),Color(co,al*.5),Color(co,al),true);e.tri(P.call(q+d),P.call(q-d*.1),P.call(q-d*.5-o),Color(co,al),Color(co,al),Color(co,al*.5),true)
## ================================================================ FUTBITO: cinco contra cinco y porteros
class Cu: ## un cuerpo en el campo
	var k:="";var e:Ent;var eq:=0;var po:=Vector2.ZERO;var cd:=0;var hu:=false;var gk:=false;var gan:=Vector2.ZERO;var ve:=1.
var cu_:={};var F:Rect2;var b:=Vector2.ZERO;var bv:=Vector2.ZERO;var bz:=0.;var bvz:=0.;var due:="";var go:=[0,0];var sa:=0;var ult:="";var rod:=Vector2.ZERO;const TP:=7200
const RIV:=["chaval","toni","samuel","ruben"]
func _i_fut()->void:
	var k:Array=J.campo;F=Rect2(Vector2(k[0]+1,k[1]+1)*16.,Vector2(k[2]-2,k[3]-2)*16.);cu_={};go=[0,0];var i:=0
	for h in eq():
		var c:=Cu.new();c.k=h;c.e=heroe(h);c.hu=humano(h);c.po=[Vector2(.5,.60),Vector2(.24,.68),Vector2(.76,.68),Vector2(.36,.82),Vector2(.66,.84)][i];c.ve=heroe(h).vel()/108.;cu_[h]=c;i+=1
	for r in 4:var c:=Cu.new();c.k="r%d"%r;c.eq=1;c.e=Cine.Doble.new().pon(RIV[r],Vector2.ZERO,r+5);c.po=[Vector2(.5,.38),Vector2(.25,.28),Vector2(.75,.28),Vector2(.5,.16)][r];c.ve=.98;cu_[c.k]=c
	for r in 2:var c:=Cu.new();c.k="p%d"%r;c.eq=r;c.gk=true;c.e=Cine.Doble.new().pon("abdel" if r==0 else "pepe",Vector2.ZERO,r+9);c.po=Vector2(.5,.965 if r==0 else .035);c.ve=.95;cu_[c.k]=c
	_saque(0)
func en(u:Vector2)->Vector2:return F.position+u*F.size
func _saque(q:int)->void: ## todos a su sitio
	b=F.get_center();bv=Vector2.ZERO;bz=0.;bvz=0.;due="";sa=70;ult=""
	for c in cu_.values():
		c.gan=en(c.po);c.cd=0
		if c.hu and c.e!=M.yo:continue
		c.e.p=c.gan+(Vector2(0,-34) if c.k==eq()[0] and q==0 else Vector2.ZERO);if c.e is Heroe:c.e.f=Vector2.UP;c.e.vel_=Vector2.ZERO;c.e.rast=[]
		else:c.e.f=Vector2.DOWN if c.eq else Vector2.UP;c.e.yaw=atan2(c.e.f.x,c.e.f.y)
func _t_fut()->void:
	M.vis.gm=lerp_angle(M.vis.gm,PI*.5+deg_to_rad(27.),.06);M.vis.gman=M.vis.n;M.vis.gob=INF
	if M.yo.est==Heroe.LIB:M.yo.p=M.yo.p.clamp(F.position-Vector2(9,-3),F.end+Vector2(9,-3))
	for c in cu_.values():if c.e is Cine.Doble:c.e.paso()
	if cu>50:return
	if sa>0:sa-=1
	if M.manda():
		for c in cu_.values():
			if c.cd>0:c.cd-=1
			if not c.hu:_piensa(c)
		_bola()
		if b.distance_to(bq)>30. or sa>0:bq=b;bqt=0
		else:
			bqt+=1
			if bqt>360:bqt=0;di(["c",randi()%2]) ## nadie la saca de ahi: bote neutral
		if t%6==0 and not M.ots.is_empty():
			var q:=[];for c in cu_.values():q.append_array([int(c.e.p.x),int(c.e.p.y)])
			Net.game(["jue","f",int(b.x),int(b.y),int(bz),snappedf(bv.x,.01),snappedf(bv.y,.01),due,q])
		if t>=TP and(go[0]!=go[1] or t>=TP+2400) or go[0]>=5 or go[1]>=5:_f_fut()
	else:b+=bv;bv*=.975;if due!="" and cu_.has(due):b=b.lerp(cu_[due].e.p+cu_[due].e.f.normalized()*9.,.4)
	rod+=bv
func _fut_rx(a:Array)->void:
	var q:=Vector2(a[2],a[3]);b=b.lerp(q,.5) if b.distance_to(q)<60. else q;bz=float(a[4]);bv=Vector2(a[5],a[6]);due=str(a[7]);var i:=0
	for c in cu_.values():
		if a[8].size()<i+2:break
		c.gan=Vector2(a[8][i],a[8][i+1]);i+=2
		if c.e is Cine.Doble:c.e.va=c.gan;c.e.vel=clampf(c.e.p.distance_to(c.gan)/6.,.3,3.2);c.e.cor=c.e.vel>1.5
func _corre(c:Cu,w:Vector2,v:float)->void: ## llevarlo hacia un sitio
	w=w.clamp(F.position-Vector2(6,-3),F.end+Vector2(6,-3));c.gan=w
	if c.e is Heroe:
		var h:Heroe=c.e;var d:=w-h.p;var s:=d.normalized()*minf(v,d.length()*.2) if d.length()>2. else Vector2.ZERO;h.vel_=h.vel_.move_toward(s,.16);h.mueve(h.vel_,Ent.AND,true)
		if h.vel_.length()>.25:h.f=h.vel_.normalized()
		elif due!=c.k:h.f=(b-h.p).normalized()
	else:
		var x:Cine.Doble=c.e;x.va=w if x.p.distance_to(w)>2.5 else Vector2.INF;x.vel=v;x.cor=v>1.5;if x.va==Vector2.INF:x.f=b-x.p
func _a_fut(h:Heroe)->void:
	var c=cu_.get(h.h);if c==null:return
	if not M.manda():
		var d:Vector2=c.gan-h.p;h.vel_=d*.18 if d.length()<80. else Vector2.ZERO
		if d.length()>=80.:h.p=c.gan
		else:h.p+=h.vel_
		if d.length()>2.:h.f=d.normalized()
func meta_(e_:int)->Vector2:return Vector2(F.get_center().x,F.position.y if e_==0 else F.end.y) ## donde mete gol cada equipo
func _piensa(c:Cu)->void:
	var p:Vector2=c.e.p;var di_:=int(G.cfg.dif);var v:=(1.55 if c.eq==0 else 1.34+.16*di_)*c.ve;var M_:=meta_(c.eq)
	if sa>0 and t<80:return
	if c.gk:
		var y:=en(c.po).y;var x:=clampf(lerpf(F.get_center().x,b.x,.62),F.get_center().x-30.,F.get_center().x+30.);var w:=Vector2(x,y)
		if due==c.k:
			if c.cd<=0:_chuta(c,Vector2.ZERO,0)
			return
		if b.distance_to(p)<46. and bv.length()<2.4 and due=="":w=b
		_corre(c,w,(1.5+.25*di_) if c.eq==1 else 1.25);return
	if due==c.k:
		var d:=M_-p;var pe:=_rival(c,26.);var L:=d.length()
		if L<150. and(randf()<.035 or pe and randf()<.08):_chuta(c,(M_+Vector2(randf_range(-44,44)*(1.-.18*di_*c.eq),0)-p),1);return
		if pe and randf()<.05 or randf()<.006:_chuta(c,Vector2.ZERO,0);return
		var w:=p+d.normalized()*40.;var r=_rival(c,44.);if r:var o:Vector2=p-r.e.p;w+=o.normalized()*26.
		_corre(c,w,v*.86);return
	var mio:bool=due!="" and cu_[due].eq==c.eq;var ce:=_cerca_b(c.eq)
	if not mio and(ce==c or _cerca_b(c.eq,1)==c and due!=""):_corre(c,b+bv*9.,v*(1.06 if due!="" else 1.));return
	var q:=en(c.po);var ad:=(b.y-F.get_center().y)*.62+(-46. if c.eq==0 else 46.)*(1. if mio else -.35);q+=Vector2((b.x-F.get_center().x)*.30+10.*sin(M.n*.01+c.po.x*9.),ad);_corre(c,q,v*.8)
func _rival(c:Cu,r:float)->Cu:
	var o:Cu=null
	for x in cu_.values():if x.eq!=c.eq:var d:float=x.e.p.distance_to(c.e.p);if d<r:r=d;o=x
	return o
func _cerca_b(e_:int,k:=0)->Cu:
	var L:=cu_.values().filter(func(x):return x.eq==e_ and not x.gk and(not x.hu or k==0));L.sort_custom(func(x,y):return x.e.p.distance_squared_to(b)<y.e.p.distance_squared_to(b));return L[k] if L.size()>k else null
var bq:=Vector2.ZERO;var bqt:=0
func _para(c:Cu)->void: ## el portero la tiene: nadie se la quita de las manos y saca con sitio
	for x in cu_.values():if x.eq!=c.eq and x.e.p.distance_to(c.e.p)<70.:x.cd=maxi(x.cd,75)
func _bola()->void:
	if sa>0 and t<80:return
	if due!="":
		var c:Cu=cu_[due];var f:Vector2=c.e.f.normalized() if c.e.f.length()>.01 else Vector2.UP;var q:Vector2=c.e.p+f*(9.+2.*sin(M.n*.35));bv=(q-b)*.5;b+=bv;bz=0.
		for x in cu_.values(): ## se la quitan
			if x.eq==c.eq or x.cd>0 or c.gk or x.e.p.distance_to(b)>(13. if not x.gk else 17.):continue
			if c.hu and heroe(due) and heroe(due).est==Heroe.ESQ:continue ## un regate a tiempo
			if randf()<(.030+.012*float(G.cfg.dif) if x.eq==1 else .05)*(2. if x.hu or x.gk else 1.):
				c.cd=40;due=x.k;x.cd=6;ult=x.k;M.fx("polvo",b);Snd.sfx("golpe1",-10.)
				if x.gk:x.cd=40;_para(x)
				break
	else:
		b+=bv;bz+=bvz;bvz-=.16
		if bz<=0.:bz=0.;bvz=-bvz*.55 if absf(bvz)>.5 else 0.;bv*=.972
		else:bv*=.994
		for x in cu_.values():
			if x.cd>0 or bz>(15. if not x.gk else 24.) or x.e.p.distance_to(b)>(11. if not x.gk else 15.):continue
			if bv.length()>4.6 and not x.gk and randf()<.5:continue
			if x.gk and bv.length()>3. and randf()<(.17 if x.eq==1 else .20)-.04*float(G.cfg.dif)*(1. if x.eq==0 else -1.)*(1. if x.eq==0 else -1.):x.cd=40;_pinta("¡SE LE ESCAPA!" if x.eq==1 else "",50);continue
			due=x.k;ult=x.k;bz=0.;bvz=0.;if x.gk:x.cd=46;Snd.sfx("coge",-4.);_para(x)
			break
	var m:=F.get_center().x
	for s in 2:
		var fu:bool=b.y<F.position.y if s==0 else b.y>F.end.y
		if fu and absf(b.x-m)<33. and bz<26.:di(["g",s,ult]);return
		if fu:b.y=F.position.y if s==0 else F.end.y;bv.y*=-.6;if due!="":cu_[due].cd=20;due=""
	if b.x<F.position.x or b.x>F.end.x:b.x=clampf(b.x,F.position.x,F.end.x);bv.x*=-.7
func chuta_yo(ti_:int)->void: ## el boton, desde este movil
	var c:Cu=cu_.get(M.yo.h);if c==null or cu>50:return
	M.yo.golpea_cuerpo(M.yo.f*.16);var f:=M.yo.f
	if M.manda():_chuta(c,f,ti_+10)
	else:Net.game(["jue","ch",M.yo.h,snappedf(f.x,.01),snappedf(f.y,.01),ti_+10])
func _chuta(c:Cu,f:Vector2,k:int)->void: ## k: 0 pase, 1 tiro; +10: lo ha mandado una persona
	var per:=k>=10;k=k%10;var p:Vector2=c.e.p
	if due!=c.k:
		if per and b.distance_to(p)<26. and bz<18. and due=="":pass ## de primeras
		elif per and due!="" and cu_[due].eq!=c.eq and cu_[due].e.p.distance_to(p)<30. and c.cd<=0: ## entrada
			c.cd=24;M.fx("polvo",p+f*10.);if randf()<.62:cu_[due].cd=46;due=c.k;ult=c.k;c.cd=0;Snd.sfx("golpe2",-6.)
			return
		else:return
	var G0:=meta_(c.eq);var d:=G0-p;var w:=f
	if per:
		var ang_:=absf(f.angle_to(d));if k==1 or ang_<.62 and d.length()<235.:k=1;w=(G0+Vector2(clampf((f.x/maxf(.25,absf(f.y)))*absf(d.y)+p.x-G0.x,-40.,40.),0)-p) if ang_<1. else f
	if k==0: ## al companero mejor colocado hacia donde se apunta
		var me:Cu=null;var m:=-1e9
		for x in cu_.values():
			if x.eq!=c.eq or x==c or x.gk:continue
			var q:Vector2=x.e.p-p;var L:=q.length();if L<24.:continue
			var s:float=-L*.35+(f.normalized().dot(q/L)*120. if per else 0.)+(-(x.e.p.y) if c.eq==0 else x.e.p.y)*.5-(50. if _rival(x,24.) else 0.);if s>m:m=s;me=x
		if me:w=me.e.p+(me.e.vel_*12. if me.e is Heroe else Vector2.ZERO)-p
		bv=w.normalized()*clampf(w.length()*.030+1.5,2.,6.);bvz=.9 if w.length()>130. else 0.
	else:bv=w.normalized()*(6.9+randf()*.7);bvz=randf_range(.5,1.9)
	due="";c.cd=16;ult=c.k;b=p+w.normalized()*12.;bz=2.;Snd.sfx("golpe3" if k==1 else "golpe1",-7.,1.2);M.fx("polvo",b);if k==1 and c.e==M.yo:G.vib(25);M.sacude(1.5)
func _gol(e_:int,q:String)->void:
	go[e_]=int(go[e_])+1;_pinta("¡GOOOL!" if e_==0 else "Gol de Los del Real",130);Snd.sfx("victoria_c" if e_==0 else "no");M.sacude(4.)
	if e_==0:
		var h:=heroe(q);if h:M.hud.aviso("Gol de %s."%Guion.NOM.get(q,q));if h.mod!=2:h.gesto("vic")
		if G.cfg.flash:for i in 16:M.fx("chispa",Vector2(F.get_center().x+randf_range(-40,40),F.position.y+randf_range(-6,24)))
	_saque(1-e_)
func _f_fut()->void:
	var k:int=go[0]-go[1];if k>0:M.est.fl["gan_fut"]=int(M.est.fl.get("gan_fut",0))+1
	di(["fin",[["","LOS CINCO",str(go[0])],["","LOS DEL REAL",str(go[1])]],"¡HABÉIS GANADO!" if k>0 else("EMPATE" if k==0 else "GANAN ELLOS"),24 if k>0 else(10 if k==0 else 4)])
func _d_fut(e:Lapiz)->void:
	var W:=Color(.10,.34,.78,.92);var q:=[F.position,Vector2(F.end.x,F.position.y),F.end,Vector2(F.position.x,F.end.y)]
	var P:=func(v:Vector2)->Vector3:return Lapiz.v3(v,.7)
	for i in 4:e.cinta(P.call(q[i]),P.call(q[(i+1)%4]),1.6,W)
	var m:=F.get_center();e.cinta(P.call(Vector2(F.position.x,m.y)),P.call(Vector2(F.end.x,m.y)),1.4,W);e.aro(m,.7,38.,1.4,W)
	for s in 2:
		var y:=F.position.y if s==0 else F.end.y;var d:=1. if s==0 else -1.;e.obj("g_porteria",Vector2(m.x,y),0.,0. if s==0 else PI);var A_:=[Vector2(m.x-56,y),Vector2(m.x-56,y+d*44),Vector2(m.x+56,y+d*44),Vector2(m.x+56,y)];for i in 3:e.cinta(P.call(A_[i]),P.call(A_[i+1]),1.3,W)
	for i in 4:e.obj("g_bandera",q[i]+(q[i]-m).normalized()*5.,0.,i)
	e.sombra(b,4.2,.5);e.obj("g_balon",b,bz,rod.x*.12,Color.WHITE,1.,rod.y*.14)
	for c in cu_.values():
		if c.e is Cine.Doble:c.e.dib(e)
		if c.eq==1:e.aro(c.e.p,.8,7.5,1.8,Color(.90,.16,.10,.8))
		elif c.e==M.yo:e.aro(c.e.p,.9,9.5,2.6,Color(1.,.62,.05,1.))
		else:e.aro(c.e.p,.8,7.5,1.8,Color(.08,.36,.90,.8))
	if due=="" and bz>4.:e.aro(b,.9,5.+bz*.2,1.2,Color(1,1,1,.5))
## ================================================================ ESCONDITE: hacerse pasar por una maceta
var bus:="";var pz:=[];var pil:={};var qui:={};var ult_:={};var ag:AStarGrid2D=null;var ruta:=[];var ob:=-1;var vis_:={};var ceg:=0;var esp_:=0;var ries:=0;const TE:=4800;const CO:=760
const PZ_:=["o_olla","pita","cubo_i","papelera","cajas_m","macetero"];const QN:=["una olla","una pita","un cubo","una papelera","unas cajas","un macetero"]
func _i_esc()->void:
	var E_:=eq();var hu:=E_.filter(humano);var C:=px(J.esc.c);cu=CO;pz=[];pil={};qui={};ult_={};ruta=[];ob=-1;vis_={};ceg=0;ries=0
	if hu.size()>1:bus=hu[ron%hu.size()]
	else:
		bus=M.yo.h
		if ron%2==1:var L:=E_.filter(func(h):return not humano(h));bus=L[sem%L.size()] if L.size()>0 else M.yo.h
	var g:=RandomNumberGenerator.new();g.seed=sem;var S:Array=J.esc.p.duplicate()
	for i in range(S.size()-1,0,-1):var k:=g.randi()%(i+1);var v=S[i];S[i]=S[k];S[k]=v
	var n_:=0
	for h in E_:if h!=bus and not humano(h):pz.append({p=px(S[n_]),k=g.randi()%PZ_.size(),q=h,r=0,s=0,y=g.randf()*6.});n_+=1
	for i in range(n_,mini(S.size(),30)):pz.append({p=px(S[i]),k=g.randi()%PZ_.size(),q="",r=0,s=0,y=g.randf()*6.})
	var i:=0
	for h in E_:
		var x:=heroe(h);if x.mod==2:continue
		x.p=M.cine._libre(C+Vector2.from_angle(i*1.3)*(0. if h==bus else 22.));x.gan=x.p;x.rast=[];i+=1;if x.mod==1:x.vel_=Vector2.ZERO
	M.vis.cam(true)
	if bus==M.yo.h:_pinta("CUENTA HASTA DOCE",200)
	else:_pinta("¡ESCÓNDETE!",200);M.hud.aviso("Quédate quieto y serás %s. Busca %s."%[QN[_mi(M.yo.h)],Guion.NOM.get(bus,bus)])
func _mi(h:String)->int:return (Dat.HE.find(h)*3+sem)%PZ_.size()
func es_cosa(h:Heroe)->bool:return on=="esc" and fin_==0 and h.h!=bus and not pil.has(h.h) and h.mod!=1 and int(qui.get(h.h,0))>34
func _t_esc()->void:
	for o in M.jugs(): ## los que se esconden de verdad
		var d:float=o.p.distance_to(ult_.get(o.h,o.p));ult_[o.h]=o.p;qui[o.h]=int(qui.get(o.h,0))+1 if d<.12 else 0
		if int(qui[o.h])==35 and es_cosa(o):M.fx("humo",o.p);o.son("aletea",-8.)
	for z in pz:
		if z.s>0:z.s-=1
		if z.q!="" and z.r==0 and cu<=0 and(M.n+int(z.y*90.))%maxi(150,460-t/16)==0:z.s=34;if z.p.distance_to(M.yo.p)<230.:M.X.append(Efe.new("txt",z.p+Vector2(0,-26),["ji, ji","¡chist!","achís","…ja"][randi()%4],Color("ffe9a0")));Snd.sfx("aletea",-14.,1.4,.05,z.p)
	if esp_>0:esp_-=1
	if cu>0:
		if cu%60==0 and bus==M.yo.h:Snd.sfx("tac",-6.)
		if cu==1:_pinta("¡YA VOY!" if bus==M.yo.h else "¡Viene %s!"%Guion.NOM.get(bus,bus),110);Snd.sfx("fiu");t=0
		return
	var Y:=M.yo
	if bus==Y.h and Y.est==Heroe.ATA and Y.k==6 and esp_<=0:
		esp_=12;var q:=Y.p+Y.f*15.;var me:=-1;var m:=25.
		for i in pz.size():if pz[i].r==0:var d:float=pz[i].p.distance_to(q);if d<m:m=d;me=i
		for o in M.ots:if not pil.has(o.h) and o.h!=bus and o.p.distance_to(q)<m+3.:di(["pi",o.h]);me=-1;break
		if me>=0:
			if pz[me].q!="":di(["pi",pz[me].q])
			else:di(["ro",me])
	if M.manda():
		var fa:=eq().filter(func(h):return h!=bus and not pil.has(h))
		if fa.is_empty() or t>=TE:_f_esc(fa)
func _pillado(h:String)->void:
	if pil.has(h):return
	pil[h]=t;var x:=heroe(h);Snd.sfx("cofre");var p:=x.p if x else M.yo.p
	for z in pz:if z.q==h:z.r=1;p=z.p
	if x and x.mod==1:x.p=p;x.gesto("ris")
	M.fx("humo",p);M.fx("aro",p);_pinta("¡%s, PILLADO!"%Guion.NOM.get(h,h).to_upper() if h!=M.yo.h else "TE HAN PILLADO",100)
func _rompe(i:int)->void:
	if i<0 or i>=pz.size() or pz[i].r:return
	pz[i].r=1;M.fx("humo",pz[i].p);Snd.sfx("rompe",-4.,1.,.05,pz[i].p);if bus==M.yo.h:_pinta("Solo era %s. −4 s"%QN[pz[i].k],70);t+=240
func _f_esc(fa:Array)->void:
	var L:=[];var g:=0
	for h in eq():if h!=bus:L.append([h,"escondido hasta el final" if h in fa else "pillado",reloj(int(pil.get(h,0))) if pil.has(h) else ""])
	if humano(bus):g+=5*pil.size()
	for h in fa:if humano(h):g+=12
	di(["fin",L,"%s ENCUENTRA A TODOS"%Guion.NOM.get(bus,bus).to_upper() if fa.is_empty() else "QUEDAN %d ESCONDIDOS"%fa.size(),g])
func _a_esc(h:Heroe)->void:
	if h.h==bus:
		if cu>0:h.vel_=Vector2.ZERO;h.f=Vector2.UP;return
		_busca_ia(h);return
	if pil.has(h.h): ## ya pillado: se va con quien busca
		var d:=M.yo.p-h.p;h.vel_=h.vel_.move_toward(d.normalized()*1.4 if d.length()>34.+h.ix*9. else Vector2.ZERO,.14);h.mueve(h.vel_,Ent.AND,true);if h.vel_.length()>.2:h.f=h.vel_.normalized()
		if d.length()>210.:h.p=M.yo.rast[0][0] if M.yo.rast.size()>0 else M.yo.p
		return
	for z in pz:if z.q==h.h:h.p=z.p
func _camino(a:Vector2,c:Vector2)->Array:
	if ag==null:
		ag=AStarGrid2D.new();var o:=Vector2i(int(J.esc.c[0]),int(J.esc.c[1]));var r:=int(J.esc.r)+6;ag.region=Rect2i(o-Vector2i(r,r),Vector2i(r*2,r*2));ag.diagonal_mode=AStarGrid2D.DIAGONAL_MODE_ONLY_IF_NO_OBSTACLES;ag.update()
		for y in range(o.y-r,o.y+r):for x in range(o.x-r,o.x+r):if M.map.c(x,y)!=0:ag.set_point_solid(Vector2i(x,y))
	var A_:=Mapa.ce(a);var B_:=Mapa.ce(c);if not ag.is_in_boundsv(A_) or not ag.is_in_boundsv(B_):return []
	return Array(ag.get_id_path(A_,B_,true)).map(func(q):return Vector2(q)*16.+Vector2(8,11))
func _busca_ia(h:Heroe)->void: ## un amigo busca: mira rincones y, si te ve correr, va a por ti
	var V:=M.yo;var q:Vector2;var vi:bool=not pil.has(V.h) and not es_cosa(V) and V.p.distance_to(h.p)<150. and M.a_tiro(h.p+Vector2(0,-4),V.p+Vector2(0,-4));ceg=90 if vi else maxi(0,ceg-1)
	if h.est==Heroe.ATA:
		h.vel_*=.8;if h.k>18:h._a(Heroe.LIB)
		return
	if ceg>0 and(vi or not es_cosa(V)):
		q=V.p;if M.n%20==0 or ruta.is_empty():ruta=_camino(h.p,q)
		if h.p.distance_to(V.p)<19. and not pil.has(V.h):h.f=(V.p-h.p).normalized();h._a(Heroe.ATA);h.combo=0;di(["pi",V.h]);return
	else:
		if ob==-1 or ruta.is_empty() and h.p.distance_to(_ob())>30.: ## otro rincon: los cercanos antes
			var m:=1e9;ob=-2
			for i in pz.size():if not vis_.has(i) and pz[i].r==0:var d:float=pz[i].p.distance_to(h.p)*(.6+.8*Mundo.dado(i,sem,t/400));if d<m:m=d;ob=i
			if es_cosa(V) and not vis_.has(99) and t>900:var d:float=V.p.distance_to(h.p)*(.9+.9*Mundo.dado(7,sem,t/400))*(1.25-.15*float(G.cfg.dif));if d<m:m=d;ob=99
			if ob==-2:vis_={};ob=-1;return
			ruta=_camino(h.p,_ob());if ruta.is_empty():vis_[ob]=1;ob=-1;return
		if h.p.distance_to(_ob())<25.:
			h.f=(_ob()-h.p).normalized();ries+=1;h.vel_=Vector2.ZERO
			if ries>34: ## se lo piensa... y le da, o pasa de largo
				ries=0;vis_[ob]=1;var da:=randf()<(.62 if ob!=99 else .50+.12*float(G.cfg.dif))
				if da:
					h._a(Heroe.ATA);h.combo=0;h.son("tajo1",-8.)
					if ob==99:
						if es_cosa(V) and V.p.distance_to(h.p)<32.:di(["pi",V.h])
					elif pz[ob].q!="":di(["pi",pz[ob].q])
					else:di(["ro",ob]);t-=240
				elif ob==99:vis_.erase(99);vis_[99]=1;M.hud.aviso("Te ha mirado… y ha pasado de largo.")
				ob=-1;ruta=[]
			return
	while ruta.size()>0 and h.p.distance_to(ruta[0])<9.:ruta.pop_front()
	var w:Vector2=(ruta[0]-h.p).normalized()*(1.62 if ceg>0 else 1.22) if ruta.size()>0 else Vector2.ZERO;h.vel_=h.vel_.move_toward(w,.16);if h.mueve(h.vel_,Ent.AND,true)!=Vector2.ZERO and M.n%40==0:ruta=_camino(h.p,_ob() if ceg<=0 else V.p)
	if h.vel_.length()>.2:h.f=h.vel_.normalized()
func _ob()->Vector2:return M.yo.p if ob==99 else(pz[ob].p if ob>=0 else Vector2(-999,-999))
func _pieza(e:Lapiz,k:int,p:Vector2,y:float,s:int)->void:e.obj(PZ_[k],p,0.,y+(sin(s*1.3)*.16 if s>0 else 0.),Color.WHITE,1.,0.,sin(s*1.7)*.10 if s>0 else 0.)
func _d_esc(e:Lapiz)->void:
	for z in pz:if z.r==0:_pieza(e,z.k,z.p,z.y,z.s)
	for o in M.jugs():if es_cosa(o):_pieza(e,_mi(o.h),o.p,Dat.HE.find(o.h)*1.1,0);if o==M.yo:e.aro(o.p,.9,11.,1.5,Color(1.,.85,.3,.6+.3*sin(M.n*.1)),true)
	if bus!=M.yo.h and heroe(bus) and cu<=0:var h:=heroe(bus);e.aro(h.p,.9,13.,1.6,Color(1.,.35,.25,.8),true)
func esconde(h:Heroe)->bool: ## no se dibuja: es una maceta
	if on!="esc" or fin_>0:return false
	if h.mod==1:return h.h!=bus and not pil.has(h.h)
	return es_cosa(h)
## ================================================================ dibujo comun
func dib(e:Lapiz)->void:
	for c in car:
		if on!="" or M.jefe!=null or c[2].distance_to(M.yo.p)>330.:continue
		var s:float=sin(M.n*.06)*2.;e.obj({moto="g_bandera",fut="g_balon",esc="o_olla",faro="g_faro",bus="g_bus"}[c[0]],c[2],0. if c[0]!="fut" else 4.+absf(s)*2.,M.n*.012 if c[0]=="fut" else .4,Color.WHITE,1.35 if c[0] in["moto","fut"] else 1.);e.obj("o_marca",c[2],34.+s,M.n*.04,Color(1.3,1.1,.5));e.aro(c[2],.8,12.,1.6,Color(1.,.82,.3,.5+.2*sin(M.n*.08)),true)
	if on!="":call("_d_"+on,e)
func hud(H:Control)->void:
	var V:=H.size;if on=="":return
	if on=="esc" and bus==M.yo.h and cu>0 and fin_==0:
		H.draw_rect(Rect2(Vector2.ZERO,V),Color(.02,.02,.05,.97));T.h(H,str(ceili(cu/63.)),V*.5+Vector2(0,10),T.ORO,0,46.);T.s(H,"Con los ojos tapados. Nada de mirar.",Vector2(V.x*.5,V.y*.5+34),T.CRE,0);return
	if fin_>0:
		var a:=minf(1.,fin_/16.);var h_:=46.+res.size()*17.;var r:=Rect2(V.x*.5-118.,V.y*.5-h_*.5,236.,h_);T.marco(H,r,Color(.10,.12,.20,.94*a),T.ORO);T.h(H,ti,Vector2(V.x*.5,r.position.y+18.),T.ORO,0,15.)
		for i in res.size():
			var y:=r.position.y+31.+i*17.;var q:Array=res[i];if fin_<16+i*10:break
			if q[0]!="":T.disco(H,q[0],Vector2(r.position.x+18,y+5),7.,Dat.H[q[0]].col);T.s(H,Guion.NOM.get(q[0],""),Vector2(r.position.x+30,y+9),T.CRE);T.s(H,q[1],Vector2(V.x*.5+(6 if on!="esc" else -16),y+9),T.ORO if on!="esc" else T.GRI);T.s(H,q[2],Vector2(r.end.x-10,y+9),T.CRE,1)
			else:T.h(H,q[1],Vector2(r.position.x+16,y+10),T.CRE,-1,13.);T.h(H,q[2],Vector2(r.end.x-22,y+10),T.ORO,0,17.)
		return
	if on!="esc" and cu>0:
		var k:=ceili((cu-50)/50.) if cu>50 else 0;var x:="¡YA!" if k<=0 else(str(k) if k<=3 else "");var z:=(cu%50)/50.;if x!="":T.h(H,x,V*.5+Vector2(0,-16),Color(T.ORO,1. if cu>50 else cu/50.),0,34.+14.*z)
	elif avk>0 and av_!="":
		var z:=24.;while z>11. and T.B.get_string_size(av_,0,-1,int(z)).x>V.x-150.:z-=1.
		T.h(H,av_,Vector2(V.x*.5,V.y*.34),Color(T.ORO,minf(1.,avk/20.)),0,z)
	match on:
		"bus":li.hud(H)
		"moto":
			var O:=puestos();var p_:=O.find(M.yo.h);var s:float=pro.get(M.yo.h,0.);T.caja(H,Rect2(V.x*.5-62,4,124,24),Color(.07,.09,.15,.82),Color(1,.85,.4,.5));T.h(H,"%dº"%(p_+1),Vector2(V.x*.5-42,23),T.ORO,0,19.);T.s(H,reloj(int(lle.get(M.yo.h,t))),Vector2(V.x*.5+56,14),T.CRE,1)
			T.s(H,"VUELTA %d DE %d"%[mini(vu_,1+int(s/R.size())),vu_] if vu_>1 else "%d%%"%int(100.*clampf(s/tot,0,1)),Vector2(V.x*.5+56,25),T.GRI,1)
			for i in O.size():var q:=Vector2(12,84+i*14);T.disco(H,O[i],q,5.4,Dat.H[O[i]].col);T.s(H,"%dº"%(i+1),q+Vector2(9,3.5),T.ORO if O[i]==M.yo.h else T.CRE)
			if malo>40 and M.n%30<20:T.h(H,"¡ES PARA EL OTRO LADO!",Vector2(V.x*.5,V.y*.30),Color("ff8060"),0,18.)
		"fut":
			var r:=Rect2(V.x*.5-78,4,156,22);T.caja(H,r,Color(.07,.09,.15,.84),Color(1,.85,.4,.5));T.s(H,"LOS CINCO",Vector2(r.position.x+8,18),Color("80c8ff"));T.h(H,"%d - %d"%[go[0],go[1]],Vector2(V.x*.5,21),Color.WHITE,0,16.);T.s(H,"EL REAL",Vector2(r.end.x-8,18),Color("ff9a88"),1);var q:=maxi(0,TP-t)
			T.s(H,"%d:%02d"%[q/3600,(q/60)%60] if q>0 else "GOL DE ORO",Vector2(V.x*.5,37),T.ORO if q<1200 else T.CRE,0);if t<700:T.s(H,"ATACAR: pasar, tirar o robar · DON: trallazo · ESQUIVAR: regate" if not G.used_touch else "Botón grande: pasar, tirar o robar. El del don: trallazo.",Vector2(V.x*.5,V.y-8.),T.CRE,0)
		"esc":
			var fa:=eq().filter(func(h):return h!=bus and not pil.has(h)).size();var q:=maxi(0,TE-t) if cu<=0 else cu;T.caja(H,Rect2(V.x*.5-70,4,140,24),Color(.07,.09,.15,.84),Color(1,.85,.4,.5));T.h(H,"%d:%02d"%[q/3600,(q/60)%60],Vector2(V.x*.5-44,23),T.ORO if q>900 else Color("ff8060"),0,17.)
			T.s(H,"BUSCAS TÚ" if bus==M.yo.h else("ESCÓNDETE" if cu>0 else("ERES "+QN[_mi(M.yo.h)].to_upper() if es_cosa(M.yo) else("PILLADO" if pil.has(M.yo.h) else "¡QUE TE VEN!"))),Vector2(V.x*.5+64,14),T.CRE,1);T.s(H,"Quedan %d"%fa,Vector2(V.x*.5+64,25),T.GRI,1)
func boton(h:Heroe)->bool: ## true: el juego se queda con los botones
	if on=="" or fin_>0:return false
	if on=="fut":
		if h.pul(G.ATQ):chuta_yo(0)
		elif h.pul(G.DON):chuta_yo(1)
		if h.pul(G.ESQ) and h.cd<=0:return false
		if h.pul(G.ATQ) or h.pul(G.DON) or h.b&(G.OBJ|G.REL|G.ANT|G.SIG):return true
	elif on=="bus":return li.boton(h)
	elif on=="moto":
		if h.pul(G.ATQ) or h.pul(G.ESQ) or h.pul(G.DON) or h.pul(G.OBJ) or h.pul(G.REL) or h.pul(G.ANT):return true
	elif on=="esc":
		if h.b&(G.DON|G.OBJ|G.REL|G.ANT):return true
		if h.pul(G.ATQ) and h.h!=bus:return true
		if h.pul(G.ATQ) and h.eq("esp")<=0:h._a(Heroe.ATA);h.combo=0;return true
	return false
