class_name Jefe extends Bicho
## Quince jefes con fases, ataques propios y un punto debil cada uno
## mov: como se mueve; deb: golpe que lo deja vendido; bala; a1/a2/a3: ataques de cada fase
const T_:={
anguila={mov="orbita",deb="fuego",bala="gota_b",v=46,a=[["abanico","embiste"],["abanico","circulo","embiste"],["espiral","embiste","circulo"]],pista="Abre la boca para rugir. Dale luz, que lleva siglos a oscuras."},
ficus={mov="fijo",deb="chancla",bala="hoja",v=0,a=[["lluvia","abanico"],["lluvia","raices","abanico"],["raices","circulo","lluvia","invoca"]],inv="hoja",pista="Con raíces no corre. Una chancla a tiempo lo deja tonto."},
canon={mov="lado",deb="bomba",bala="bala",v=52,a=[["abanico","canonazo"],["canonazo","embiste","abanico"],["canonazo","embiste","lluvia"]],pista="Traga pólvora por la boca. Dale un petardo de los tuyos."},
percebe={mov="lado",deb="cana",bala="gota_b",v=80,a=[["abanico","salta"],["salta","embiste","abanico"],["salta","circulo","embiste","invoca"]],inv="cangrejo",pista="Se agarra a todo. Tírale de la caña y verás qué descoque."},
coronel={mov="persigue",deb="piedra",bala="hueso",v=44,a=[["embiste","abanico"],["embiste","rayos","abanico"],["rayos","embiste","espiral","invoca"]],inv="soldado",pista="La cabeza la lleva en la mano. Con un tirachinas no se falla."},
marea={mov="orbita",deb="hielo",bala="gota_b",v=40,a=[["olas","circulo"],["olas","lluvia","circulo"],["olas","espiral","lluvia"]],pista="El agua no se pega. El hielo, sí."},
reflejo={mov="flota",deb="viento",bala="orbev",v=50,a=[["copias","abanico"],["copias","rayos","circulo"],["copias","espiral","rayos"]],pista="Hay tres y solo una es de verdad. Ventila un poco."},
ladron={mov="persigue",deb="fuego",bala="orbe",v=58,a=[["embiste","abanico"],["apaga","embiste","abanico"],["apaga","circulo","embiste"]],pista="Vive de la oscuridad. Enciéndele el farol en la cara."},
perro={mov="persigue",deb="empujon",bala="fuego",v=62,a=[["embiste","abanico"],["embiste","salta","abanico"],["embiste","embiste","salta","circulo"]],pista="Pesa más que José. Casi. Que lo empuje él."},
toro={mov="persigue",deb="pared",bala="piedra",v=48,a=[["embiste"],["embiste","embiste","salta"],["embiste","salta","embiste","lluvia"]],pista="Haz que se dé contra la barrera. No hace falta nada más."},
farero={mov="fijo",deb="reflejo",bala="fuego",v=0,a=[["faro","abanico"],["faro","circulo"],["faro","espiral","invoca"]],inv="farolillo",pista="Todo lo que lanza se lo puede devolver un buen escudo."},
prisa={mov="persigue",deb="esprint",bala="orbe",v=104,a=[["embiste"],["embiste","embiste","abanico"],["embiste","circulo","embiste"]],pista="Solo la alcanza quien corre más que ella."},
mohamed={mov="flota",deb="reflejo",bala="orbe",v=56,a=[["abanico","lluvia"],["olas","rayos","abanico"],["espiral","canonazo","rayos","copias"]],pista="Usa los cinco sellos. Lo que lanza vuelve si se lo devuelves."},
relojero={mov="flota",deb="espalda",bala="reloj",v=46,a=[["agujas","abanico"],["para","agujas","circulo"],["para","espiral","agujas","invoca"]],inv="reloj",pista="Siempre mira la hora. Nunca mira detrás."},
umbral={mov="fijo",deb="ojo",bala="orbe",v=0,a=[["abanico","lluvia"],["rayos","espiral","lluvia"],["espiral","agujas","rayos","olas","invoca"]],inv="sombra",pista="Cinco ojos. A cada uno solo le duele quien dejó de mirar."}}
var c:Dictionary;var fas:=1;var at:="";var cen:=Vector2.ZERO;var esp:=0;var ojo_:=0;var cop:=0;var cdb:=0;var tg:=Vector2.ZERO;var ncop:=[];var sola:=false;var mu:=0;var dorado:=false;var pared:=0
func _init(kind:="",q:=Vector2.ZERO)->void:
	t=kind;p=q;ini=q;gan=q;cen=q;c=T_[kind];var a:Array=Dat.J[kind];d=[a[0],a[2],a[3],c.v,"jefe",{}];con="jefe";mx=a[2]*M.dureza_j()*(1.-.07*mini(4,int(M.est.fl.get("cae_"+kind,0))));hp=mx;jefe=true;hw=16.;hh=20.;esp=90;nv=1.
func modo()->int:return AND|NADA|(VUELA if c.mov in["flota"] or t in["anguila","marea","reflejo"] else 0)
func intocable()->bool:return alfa<.4
func toca_dano()->float:return 0. if st==ATUR or hp<=0. or esp>0 or M.quieto() else d[2]
func upd()->void:
	n+=1
	if flash>0:flash-=1
	if red:
		p=p.lerp(gan,.3) if p.distance_to(gan)<90. else gan;return
	if hp<=0.:
		mu+=1
		if mu%9==1:M.fx("boom",p+Vector2(randf_range(-28,28),randf_range(-50,0)));Snd.sfx("boom",-4.)
		if mu>100:M.jefe_muerto(self)
		return
	if esp>0:esp-=1;return
	k+=1;if cd>0:cd-=1
	if cdb>0:cdb-=1
	fas=1 if hp>mx*.66 else(2 if hp>mx*.33 else 3)
	if t=="umbral":
		if n%420==0:ojo_=(ojo_+1)%5
	var h:=M.obj(p)
	if h==null:return
	var D:=h.p-p;var L:=D.length();var u:=D/maxf(L,.01)
	if st==ATUR:
		z=maxf(0.,z-1.5);alfa=1.
		if k>150:st=VAGA;k=0;cd=30
		return
	if st==VAGA:
		_mov(u,L)
		if cd<=0:
			var A:Array=c.a[fas-1];at=A[randi()%A.size()];st=AVISO;k=0;dir=u;tg=h.p;Snd.sfx("ruge",-7.,randf_range(.85,1.15)) if randf()<.4 else null
	elif st==AVISO:
		if k>[34,28,22][fas-1]:st=ACTUA;k=0;dir=u;tg=h.p
	elif st==ACTUA:_atq(h,u)
	elif st==RECUP:
		z=maxf(0.,z-1.)
		if k>[60,46,34][fas-1]:st=VAGA;k=0;cd=[46,34,20][fas-1]
func _mov(u:Vector2,L:float)->void:
	var s:float=c.v*(1.+.15*(fas-1))/60.
	match c.mov:
		"orbita":f=u;mueve((cen+Vector2(cos(n*.012)*84,sin(n*.024)*26)-p).limit_length(s*1.4),modo())
		"lado":
			if n%120<60:mueve(Vector2(s,0),modo())
			else:mueve(Vector2(-s,0),modo())
			f=u;mueve(Vector2(0,signf(cen.y-p.y)*.3),modo())
		"persigue":
			f=u;if L>34.:mueve(u*s,modo())
		"flota":
			z=6.+sin(n*.06)*4;f=u;mueve((u*(1. if L>90. else -.7)+u.orthogonal()*sin(n*.02)).limit_length(1.)*s,modo())
		"fijo":f=u;z=sin(n*.05)*2+2 if t=="umbral" else 0.
func _fin()->void:st=RECUP;k=0
func _b(dd:Vector2,s:=1.9,kk:="")->void:M.tira(kk if kk!="" else c.bala,p+Vector2(0,-18)+dd*14,dd*s,d[2]*.75,170)
func _atq(h:Heroe,u:Vector2)->void:
	match at:
		"abanico":
			if k%16==1:
				var m:=2+fas
				for i in m:_b(u.rotated((i-(m-1)*.5)*.26),1.8+fas*.15)
				Snd.sfx("escupe",-3.,.8)
			if k>16*fas:_fin()
		"circulo":
			if k%26==1:
				var m:=8+fas*2
				for i in m:_b(Vector2.from_angle(TAU*i/m+k*.05),1.5)
				Snd.sfx("magia",-3.)
			if k>26*maxi(1,fas-1):_fin()
		"espiral":
			if k%5==0:
				_b(Vector2.from_angle(k*.21),1.6)
				if fas>2:_b(Vector2.from_angle(k*.21+PI),1.6)
			if k%20==0:Snd.sfx("magia",-6.)
			if k>110:_fin()
		"embiste":
			var ch:=mueve(dir*(3.1+fas*.35),modo())
			if k%5==0:M.fx("humo",p)
			if k==1:Snd.sfx("embiste")
			if ch!=Vector2.ZERO and k>4:
				M.sacude(5.);Snd.sfx("mazazo",-3.)
				if c.deb=="pared":_debil()
				else:_fin()
			elif k>46:_fin()
		"salta":
			z=sin(clampf(k/44.,0,1)*PI)*70.;mueve((tg-p).limit_length(3.),modo())
			if k==1:Snd.sfx("salto")
			if k>=44:z=0.;M.sacude(6.);Snd.sfx("mazazo");M.tira("onda",p,Vector2.ZERO,d[2]*.7,200);_fin()
		"lluvia":
			if k%[14,11,8][fas-1]==1:M.tira("aviso",h.p+h.eje*18+Vector2(randf_range(-34,34),randf_range(-26,26))*(1. if k%3 else .2),Vector2.ZERO,d[2]*.75,48)
			if k>90:_fin()
		"raices":
			if k%12==1:M.tira("aviso",p+u*(18.+k*2.4),Vector2.ZERO,d[2]*.75,26);M.tira("aviso",p+u.rotated(.5)*(18.+k*2.4),Vector2.ZERO,d[2]*.75,26)
			if k>84:_fin()
		"canonazo":
			if k%34==1:M.tira("bomba",p+Vector2(0,-24),(h.p+h.eje*20-p)/50.,d[2]*.9,50);Snd.sfx("canon")
			if k>34*fas:_fin()
		"rayos":
			if k==1:
				for i in fas:M.tira("rayo",p+Vector2(0,-20),u.rotated((i-(fas-1)*.5)*.42)*240.,d[2]*.8,46)
			if k>84:_fin()
		"agujas": ## aguja de reloj que gira
			if k%9==1:M.tira("rayo",p+Vector2(0,-20),Vector2.from_angle(dir.angle()+k*.018)*210.,d[2]*.7,40)
			if k>[60,90,120][fas-1]:_fin()
		"faro":
			if k%8==1:
				M.tira("rayo",p+Vector2(0,-36),Vector2.from_angle(dir.angle()-.6+k*.02)*260.,d[2]*.7,34)
				if fas>1:M.tira("rayo",p+Vector2(0,-36),Vector2.from_angle(dir.angle()+PI-.6+k*.02)*260.,d[2]*.7,34)
			if k>80:_fin()
		"olas":
			if k%[52,42,32][fas-1]==1:M.tira("onda",p,Vector2.ZERO,d[2]*.7,220);Snd.sfx("chapuzon",-2.,.7)
			if k>120:_fin()
		"copias":
			if k==1:cop=2;Snd.sfx("magia");M.fx("aro",p+Vector2(0,-20))
			if k==20:
				for i in 3:var q:=cen+Vector2((i-1)*88,-20 if i==1 else 14);M.tira(c.bala,q+Vector2(0,-18),(h.p-q).normalized()*1.7,d[2]*.7,170)
				p=cen+Vector2((randi()%3-1)*88,0)
			if k>30:_fin()
		"apaga":
			if k==1:M.apagon=300;Snd.sfx("apagon")
			if k==26:p=h.p-h.f*46;if not cabe(p,AND):p=cen
			if k>40:_fin()
		"para":
			if k==1:
				Snd.sfx("tiempo");M.fx("aro",h.p);M.difunde(["lento",80])
			if k%14==0:_b(u,2.2)
			if k>70:_fin()
		"invoca":
			if k==10:
				var m:=0
				for e in M.E.values():if not e is Jefe and e is Bicho:m+=1
				for i in 2 if m<4 else 0:var b:=M.cria(c.inv,cen+Vector2(-60+120*i,30));b.hijo=true
				Snd.sfx("invoca")
			if k>30:_fin()
		_:_fin()
func _debil()->void:
	if st==ATUR or cdb>0:return
	st=ATUR;k=0;cdb=420;cop=0;Snd.sfx("rompe");M.texto("¡VENDIDO!",p+Vector2(0,-70),Color("ffe060"));M.sacude(4.);M.apagon=0
func golpe(q:float,emp:Vector2,tipo:String)->bool:
	if hp<=0. or red or intocable() or esp>0:return false
	if tipo==c.deb and hp>0.:_debil()
	if c.deb=="espalda" and tipo in["tajo","giro"] and f.dot(emp.normalized())>.5:_debil()
	var m:=1.5 if st==ATUR else .62
	if t=="umbral":
		var bien:bool=M.golpeador==Dat.HE[ojo_];m=1.15 if bien else .3
		if bien and randf()<.06:_debil()
	if tipo in["chancla","viento","hielo","fuego","cana"]:m*=.8
	if tipo=="bomba":m*=2.
	hp=maxf(0.,hp-q*m);flash=5;Snd.sfx("golpe2",-3.)
	if hp<=0.:st=RECUP;mu=0;alfa=1.;M.jefe_cae(self)
	return true
func cuadro()->int:return int(n/(7. if st==ACTUA else 11.))%4
func dib(ci:CanvasItem)->void:
	if not red:fr=cuadro()
	var i:=0 if t!="prisa" else -1;i=int(Bicho.IX.get("J"+t,i));var x:=sin(n*1.3)*2. if st==AVISO or(hp<=0. and n%2==0) else 0.
	var m:=Color(0,0,0) if flash>2 else Color(1,1,1,alfa)
	if flash<=2:
		if st==ATUR:m=Color(.75,.75,1.05)
		elif st==AVISO and n%8<4:m=Color(1.35,1.1,.9)
		elif dorado:m=Color(1.3,1.1,.6)
		elif hp<=0. and n%6<3:m=Color(1.5,1.5,1.5)
	if t=="prisa": ## la sombra de Joaquin, en grande
		sombra(ci,true);var fl_:=f.x<0;var fi:=2 if absf(f.x)>absf(f.y) else(0 if f.y>0 else 1)
		for a in(4 if st==ACTUA else 1):ci.draw_texture_rect_region(G.tex("p_joaquin"),Rect2((p-dir*a*12+Vector2(-32+x,-76-z)).round(),Vector2(-64 if fl_ else 64,80)),Rect2((2+(n/3)%4)*32,fi*40,32,40),Color(0,0,0) if flash>2 else Color(.35,.15,.6,.95-a*.22))
		_est(ci);return
	if cop>0 and st!=ATUR:
		for a in cop:var q:=cen*2-p+Vector2((a*2-1)*70,sin(n*.05+a)*10);ci.draw_texture_rect_region(G.tex("jefes"),Rect2((q+Vector2(-40,-72-z)).round(),Vector2(80,80)),Rect2(i*80,fr*80,80,80),Color(1,1,1,.55))
	sombra(ci,true);ci.draw_texture_rect_region(G.tex("jefes"),Rect2((p+Vector2(-40+x,-74-z)).round(),Vector2(80,80)),Rect2(i*80,fr*80,80,80),m)
	if t=="umbral" and hp>0.:
		var a:=-PI/2+ojo_*PI*.4+fr*.1;var o:=(p+Vector2(cos(a)*15,-34-z+sin(a)*15)).round();ci.draw_arc(o,7.+sin(n*.2),0,TAU,14,Dat.H[Dat.HE[ojo_]].col.lightened(.3),2.)
	_est(ci)
func _est(ci:CanvasItem)->void:
	if st==ATUR:for a in 5:ci.draw_rect(Rect2((p+Vector2(cos(n*.12+a*1.26)*26,-72-z+sin(n*.12+a*1.26)*6)).round(),Vector2(3,3)),Color("ffe060"))
