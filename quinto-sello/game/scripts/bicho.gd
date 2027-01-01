class_name Bicho extends Ent
## Los cuarenta enemigos. La cabeza la pone quien manda (jugador 1); el otro movil solo los ve moverse
enum{VAGA,AVISO,ACTUA,RECUP,ATUR,OCULTO}
var d:Array;var hp:=1.;var mx:=1.;var st:=0;var k:=0;var f:=Vector2.DOWN;var flash:=0;var dir:=Vector2.ZERO;var cd:=60;var rem:=false;var gan:=Vector2.ZERO;var hijo:=false;var sala:="";var ini:=Vector2.ZERO;var par:={};var con:="";var nv:=1.;var alfa:=1.;var jefe:=false;var red:=false;var fr:=0;var robado:=0;var ult:="";var res:=0;var mision:="";var ale:=0;var pie_:=0;var harto:=0;var despi:=false;var tur:=0;var lad:=1.
var gor:=1.;var pd_:=0.;var ulp_:=Vector2.ZERO;var tum:=0.;var tud:=Vector2.RIGHT
func _init(kind:="",q:=Vector2.ZERO)->void:
	if kind=="":return
	t=kind;p=q;ini=q;gan=q;ulp_=q
	if Dat.B.has(kind):
		d=Dat.B[kind];par=d[5];con=d[4];mx=d[1]*M.dureza();hp=mx;nv=M.fiereza();hw=6.;hh=8.;k=randi()%60;f=Vector2.from_angle(randf()*TAU)
		if con in["estatua","entierra"]:st=OCULTO
func nom_()->String:return str(d[0]).capitalize() if jefe else str(d[0])
func modo()->int:
	if con in["pica","bombardea","vuela","ladron","gira"]:return AND|VUELA|NADA
	if con in["timido","teleporta"]:return AND|FANT|VUELA|NADA
	if t in["medusa","pez","charco","pulpo","estrella"]:return AND|NADA
	return AND
func toca_dano()->float: ## dano por contacto ahora mismo
	if st==OCULTO or st==ATUR or alfa<.4 or M.quieto():return 0.
	if int(G.cfg.dif)<2 and not self is Jefe and not con in["electrica","aplasta","gira"] and(not despi or st!=ACTUA and tur<=0):return 0. ## solo hace dano el que ataca, no el que pasea (en LEVANTE, cualquiera)
	return d[2]*nv
func intocable()->bool:return st==OCULTO or(con=="concha" and st==RECUP) or alfa<.35
var va_:=Vector2.ZERO;var vf_:=Vector2.ZERO;var sos:=0.;var bus:=0;var uvi:=Vector2.ZERO;var anda_n:=-9
func peso()->float:return .34 if con in["vuela","pica","gira","zigzag","ladron"] else(.17 if mx<12. else .11) ## lo que tarda en coger velocidad
func anda(u:Vector2,s:float)->Vector2: ## arranca, gira y frena con su peso; las embestidas salen de golpe
	if u!=Vector2.ZERO:f=f.slerp(u.normalized(),.24).normalized() if f.length()>.1 and absf(f.angle_to(u))<3.1 else u
	var w:=u*s/60.;anda_n=n;va_=w if st==ACTUA else va_.lerp(w,peso());vf_=va_;return mueve(va_,modo())
func upd()->void:
	_upd()
	if not red and not jefe and not M.map.ciudad and M.map.js.has("salas"): ## nadie se escapa de su sala: si no, no se podria acabar con todos
		var o:=Vector2(floorf(ini.x/320.)*320.,floorf(ini.y/192.)*192.);p=p.clamp(o+Vector2(32.+hw,32.+hh),o+Vector2(288.-hw,160.))
func _upd()->void:
	n+=1
	if anda_n<n-2 and va_!=Vector2.ZERO:va_=va_.move_toward(Vector2.ZERO,.14);if st!=OCULTO and v==Vector2.ZERO and not red:mueve(va_,modo())
	if flash>0:flash-=1
	if red:
		p=p.lerp(gan,.3) if p.distance_to(gan)<60. else gan;return
	if t=="ladrona":k+=1;Arranque.huye(self);return
	if v.length()>.15: ## un golpe no los mete en la pared
		if tej>0. and not jefe and v.length()>1.5 and _al_vacio():return
		var ch_:=mueve(v,modo()&~FANT if cabe(p,modo()&~FANT) else modo());v*=.8 if lan<=0 else .90
		if lan>0:_volando(ch_)
	else:v=Vector2.ZERO
	k+=1
	if cd>0:cd-=1
	if st==ATUR:
		z+=vz;vz-=.22
		if z<=0.:z=0.;vz=0.
		if k>70:st=VAGA;k=0
		return
	var h:=M.obj(p,tej)
	if h==null:_vaga(.5);return
	var D:Vector2=h.p-p;var L:=D.length();var u:=D/maxf(L,.01)
	if ale>0:ale-=1;f=u;return
	if pie_>0:pie_-=1
	if not despi: ## a lo suyo hasta que te ve
		if harto>0:harto-=1;_a_su_aire();return
		if M.map.ciudad and mision=="" and not hijo and not jefe:
			sos=clampf(sos+_nota(h,L,u),0.,1.)
			if sos>.34 and sos<1.:
				if sos<.5 and n%50==0:
					son("tac",-16.);if M.j.charla and randf()<.3:M.j.charla.pon("sigilo")
				f=f.slerp(u,.06) if absf(f.angle_to(u))<3.1 else u;bus=160;uvi=h.p;va_*=.9;return ## algo ha oido: se para y mira hacia alli
			if bus>0 and sos<=.34:
				bus-=1;var w_:=uvi-p;if w_.length()>16. and not con in["torreta","estatua","entierra"]:anda(w_.normalized(),d[3]*.5)
				return
		if mision!="" or hijo or(sos>=1. if M.map.ciudad and not jefe else L<_oido() and _ve(h)):
			sos=1.;despi=true;ale=(44 if M.map.ciudad else 30) if not hijo else 8;f=u;cd=maxi(cd,24);son("alerta",-9.);M.avisa_grupo(self);return
		_a_su_aire();return
	if M.map.ciudad and mision=="" and not hijo and(p.distance_to(ini)>140. or L>150.) and st==VAGA: ## se cansa y vuelve
		despi=false;sos=0.;pie_=40;harto=420;M.suelta_turno(self);return
	if st==VAGA and not con in["torreta","estatua","entierra","aplasta","electrica","mirame","timido"] and robado==0:
		if tur>0:
			tur-=1;if tur==0:M.suelta_turno(self);cd=maxi(cd,[150,110,60][int(G.cfg.dif)])
		elif L<112.:
			if cd<=0 and M.coge_turno(self):tur=210
			else: ## sin turno: ronda a distancia y amenaza
				if n%96==0:lad=-lad
				var q:=u.rotated(1.45*lad) if L>62. else(-u).rotated(.5*lad);if anda(q,d[3]*.62)!=Vector2.ZERO:lad=-lad
				f=u;if con in["pica","vuela","bombardea","gira","ladron"]:z=lerpf(z,16.+sin(n*.1)*3,.1)
				z=maxf(z,0.);return
	_cabeza(h,D,L,u)
	if tur>0 and st==RECUP:tur=0;M.suelta_turno(self);cd=maxi(cd,[130,90,40][int(G.cfg.dif)])
	z=maxf(z,0.)
func _oido()->float:return (84. if M.map.ciudad else 190.)*(.8 if M.yo and not M.yo.corre else 1.05)*[.8,1.,1.2][int(G.cfg.dif)]
func _nota(h:Heroe,L:float,u:Vector2)->float: ## cuanto se entera en este paso
	var R:=_oido();var ve:=L<R*1.45 and absf(f.angle_to(u))<1.05 and _ve(h);var ru:=0.
	if h.dis<4:ru=R*3. if h.lar_=="gun" else 0.
	elif h.pat and h.mot>0:ru=R*1.4
	elif h.corre:ru=R*.95
	elif h.sv.length()>.5:ru=R*.55
	if L<22.:return .09
	if ve:return lerpf(.055,.012,clampf(L/(R*1.45),0.,1.))*(1.5 if h.corre else 1.)
	if L<ru:return .022 if h.dis>=4 else .5
	return -.006
func _ve(h:Heroe)->bool: ## no ve a traves de los edificios
	if modo()&FANT or not M.map.ciudad:return true
	for i in range(1,7):var q:=Mapa.ce(p.lerp(h.p,i/7.));if M.map.c(q.x,q.y)==1 and M.map.te(q.x,q.y)==8:return false
	return true
func _a_su_aire()->void:
	if con in["torreta","estatua","entierra","aplasta"]:
		if st==ACTUA or st==AVISO:_pasa(VAGA if con!="entierra" else OCULTO)
		return
	if con in["pica","vuela","bombardea","gira","ladron","electrica","dispara"] and not t in["pulpo"]:z=lerpf(z,10.+sin(n*.08)*3,.08)
	if k%150==1:dir=Vector2.from_angle(randf()*TAU) if randf()<.5 else Vector2.ZERO
	if p.distance_to(ini)>46.:dir=(ini-p).normalized()
	if dir!=Vector2.ZERO and anda(dir,maxf(20.,d[3]*.42))!=Vector2.ZERO:dir=-dir
	st=VAGA if st!=OCULTO else st
func _vaga(s:=.6)->void:
	if k%70==1:dir=Vector2.from_angle(randf()*TAU) if randf()<.7 else Vector2.ZERO
	if p.distance_to(ini)>90.:dir=(ini-p).normalized()
	if anda(dir,d[3]*s)!=Vector2.ZERO:dir=-dir
func _pasa(s:int)->void:
	st=s;k=0
	if s==ACTUA and not red and M.yo!=null and M.yo.p.distance_to(p)<96. and con!="explota":Snd.sfx("tin",-13.,1.9,.03,p);M.X.append(Efe.new("brillo",p+Vector2(0,-Lapiz.alto("b_"+t)*.7),"",Color(1,1,.8))) ## el destello: ahi es cuando se para
func _cabeza(h:Heroe,D:Vector2,L:float,u:Vector2)->void:
	var vel:float=d[3]
	match con:
		"lanza","salta": ## avisa y se lanza en linea recta
			match st:
				VAGA:
					if L<150.:anda(u,vel)
					else:_vaga()
					if L<par.r and cd<=0:_pasa(AVISO);dir=u;f=u
				AVISO:
					if k>22:_pasa(ACTUA);dir=u;son("salto" if con=="salta" else "embiste",-8.)
				ACTUA:
					var ch:=anda(dir,par.v)
					if con=="salta":z=sin(k/24.*PI)*float(par.h)
					if k>24 or ch!=Vector2.ZERO:z=0.;_pasa(RECUP)
				RECUP:if k>28:_pasa(VAGA);cd=50+randi()%40
		"pica":
			match st:
				VAGA:
					z=lerpf(z,22.,.08);anda(u.rotated(.9) if L<90. else u,vel)
					if L<par.r and cd<=0 and k>50:_pasa(AVISO)
				AVISO:
					z=lerpf(z,30.,.1);if k>20:_pasa(ACTUA);dir=u;son("gaviota" if t=="gaviota" else "embiste",-6.)
				ACTUA:anda(dir,par.v);z=maxf(0.,z-1.6);if k>34:_pasa(RECUP)
				RECUP:z=minf(22.,z+.7);anda(dir,vel);if k>44:_pasa(VAGA);cd=60
		"bombardea":
			z=lerpf(z,20.+sin(n*.1)*3,.1);anda((u+Vector2.from_angle(n*.03)*.8).normalized(),vel)
			if L<24. and cd<=0:cd=95;M.tira("caca",p+Vector2(0,-14),Vector2(0,1.2),d[2]*nv,22)
		"zigzag":
			if L<170.:
				if k%16==0:dir=u.rotated(randf_range(-1.1,1.1)) if k%80<56 else Vector2.ZERO
				if anda(dir,vel)!=Vector2.ZERO:dir=dir.rotated(1.8)
			else:_vaga()
		"vuela":z=lerpf(z,9.+sin(n*.14)*5,.2);anda((u+Vector2.from_angle(n*.09+id)*.95).normalized(),vel) if L<190. else _vaga()
		"lado":
			if L>170.:_vaga();return
			if k%50==1:dir=Vector2(signf(D.x),0)
			if k%50<34:
				if anda(dir,vel)!=Vector2.ZERO:dir=-dir
			else:anda(Vector2(0,signf(D.y)),vel*.7)
			if cd<=0 and L<90.:cd=130;M.tira("gota_b",p+Vector2(0,-8),u*1.7,d[2]*nv)
		"electrica":z=4.+sin(n*.08)*3;anda(u,vel);st=ACTUA if n%150>95 else VAGA
		"divide":anda(u if k%40<24 else Vector2.ZERO,vel*1.5) if L<150. else _vaga()
		"puas":
			if L<140.:anda(u,vel)
			else:_vaga()
			if cd<=0 and L<110.:
				if st!=AVISO:_pasa(AVISO)
				elif k>26:
					_pasa(VAGA);cd=140;son("puas",-6.)
					for i in int(par.n):M.tira("pua",p+Vector2(0,-8),Vector2.from_angle(TAU*i/par.n+n*.1)*1.8,d[2]*nv)
		"dispara","torreta":
			if con=="dispara":
				if L<70.:anda(-u,vel)
				elif L<190.:anda(u.rotated(1.3 if id%2 else -1.3),vel*.7)
				else:_vaga()
				if t in["farolillo","ojo"]:z=6.+sin(n*.07)*3
			f=u
			if cd<=0 and L<par.r+50.:
				if st!=AVISO:_pasa(AVISO)
				elif k>[36,30,24][int(G.cfg.dif)]:
					_pasa(VAGA);cd=int(par.c*[1.7,1.35,1.][int(G.cfg.dif)]);son("escupe",-6.);var m:=int(par.get("n",1))
					for i in m:M.tira(par.k,p+Vector2(0,-9-z),u.rotated((i-(m-1)*.5)*.32)*2.1,d[2]*nv)
			if t=="planta" and L<24. and cd<60:M.tira("mordisco",p+u*8,u*1.5,d[2]*nv,9);cd=80
		"concha":
			if st==RECUP:
				if k>80:_pasa(VAGA)
			else:anda(u,vel)
		"gira":z=5.;anda((u+Vector2.from_angle(n*.06+id)*1.3).normalized(),vel*(1.35 if n%200>150 else .9))
		"entierra":
			match st:
				OCULTO:if L<140. and k>50 and cd<=0:p=h.p+h.eje*14;_pasa(AVISO);if not cabe(p,AND):p=ini
				AVISO:if k>30:_pasa(ACTUA);son("raiz",-5.)
				ACTUA:if k>75:_pasa(OCULTO);cd=30
				_:_pasa(OCULTO)
		"timido": ## solo avanza si no lo miras
			var mira:=h.f.dot(-u)>.55;alfa=lerpf(alfa,.25 if mira else 1.,.08);z=5+sin(n*.08)*2
			if not mira:anda(u,vel)
		"escudo":
			if L<150.:
				if st==VAGA:anda(u,vel);f=u
				if st==VAGA and L<34. and cd<=0:_pasa(AVISO)
				elif st==AVISO and k>24:_pasa(ACTUA);dir=u;son("tajo3",-6.)
				elif st==ACTUA:
					anda(dir,130.);if k>12:_pasa(RECUP)
				elif st==RECUP and k>40:_pasa(VAGA);cd=50
			else:_vaga()
		"estatua":
			if st==OCULTO:
				if L<58.:_pasa(AVISO);son("piedra")
			elif st==AVISO:
				if k>26:_pasa(VAGA)
			else:z=10.+sin(n*.12)*4;anda(u if n%110<70 else -u.rotated(.7),vel)
		"mirame":
			if h.f.dot(-u)<.35 or L>120.:anda(u,vel);if n%14==0:son("tac",-16.)
		"imita":
			var e:=h.eje if h.est==Heroe.LIB else Vector2.ZERO;anda(Vector2(-e.x,-e.y),vel*1.6)
			if e==Vector2.ZERO:anda(u,vel*.35)
			if cd<=0 and L<140.:cd=150;M.tira("orbev",p+Vector2(0,-9),u*1.9,d[2]*nv)
		"explota":
			if st==AVISO:
				if k%8==0:son("tac")
				anda(u,vel*.6)
				if k>54:M.explota(p,34.,d[2]*nv,"bicho");hp=0;M.muere(self,false)
			elif L<150.:
				anda(u,vel);if L<34.:_pasa(AVISO);son("alarma",-3.)
			else:_vaga()
		"rastro":
			anda(u,vel) if L<160. else _vaga()
			if n%48==0:M.tira("fuego",p,Vector2.ZERO,d[2]*nv,110)
		"rebota":
			if st==VAGA:
				if L<150.:
					anda(u,vel);if cd<=0:_pasa(AVISO);dir=u;f=u;son("bocina",-8.)
				else:_vaga()
			elif st==AVISO and k>26:_pasa(ACTUA);res=3
			elif st==ACTUA:
				var ch:=anda(dir,par.v)
				if ch.x!=0:dir.x=-dir.x
				if ch.y!=0:dir.y=-dir.y
				if ch!=Vector2.ZERO:res-=1;son("bote",-8.)
				if res<=0 or k>110:_pasa(RECUP)
			elif st==RECUP and k>50:_pasa(VAGA);cd=60
		"bomba":
			if L<80.:anda(-u,vel)
			elif L<180.:anda(u,vel*.6)
			f=u
			if cd<=0 and L<150.:cd=int(par.c);M.tira("bomba",p+Vector2(0,-10),D/46.,d[2]*nv,46);son("lanza",-5.)
		"escupe":
			if vel>0. and t!="grieta":
				if L<160.:anda(u,vel)
			if cd<=0 and L<170.:
				cd=170;var c:=0
				for q in M.E.values():if q is Bicho and q.t==par.k:c+=1
				if c<int(par.m)+1:var b:=M.cria(par.k,p+u*14);b.v=u*2.4;b.hijo=true;son("escupe")
		"ladron":
			z=10.+sin(n*.1)*4
			if robado>0:
				anda(-u,vel*1.25)
				if L>230.:hp=0;M.quita(self)
			else:anda(u,vel)
		"teleporta":
			if st==OCULTO:
				alfa=maxf(0.,alfa-.06)
				if k>50:
					var q:=h.p-h.f*30 ## si no encuentra suelo, a la espalda
					for i in 6:
						var w:=h.p+Vector2.from_angle(randf()*TAU)*46.;if cabe(w,AND|NADA|VUELA):q=w;break
					p=q;alfa=.1;_pasa(AVISO)
			elif st==AVISO:
				alfa=minf(1.,alfa+.05)
				if k>30:_pasa(ACTUA);dir=u;son("sombra",-6.)
			elif st==ACTUA:
				anda(dir,150.)
				if k>22:_pasa(RECUP)
			elif st==RECUP:
				if k>40:_pasa(OCULTO)
			else:
				anda(u,vel)
				if k>90 and L<140.:_pasa(OCULTO)
		"mago":
			if st==VAGA:
				anda(-u if L<60. else u.rotated(1.4),vel);f=u
				if cd<=0 and L<170.:_pasa(AVISO)
			elif st==AVISO and k>30:
				for i in 3:M.tira("orbe",p+Vector2(0,-14),u.rotated((i-1)*.4)*1.8,d[2]*nv)
				son("magia",-5.);_pasa(OCULTO)
			elif st==OCULTO:
				alfa=maxf(0.,1.-k*.05)
				if k==30:
					var q:=p+Vector2.from_angle(randf()*TAU)*70.;if cabe(q,AND):p=q
				if k>36:alfa=1.;_pasa(VAGA);cd=100
		"aplasta":
			match st:
				VAGA:
					if absf(D.x)<12. and L<120. or absf(D.y)<12. and L<120.:_pasa(AVISO);dir=Vector2(0,signf(D.y)) if absf(D.x)<absf(D.y) else Vector2(signf(D.x),0)
				AVISO:if k>16:_pasa(ACTUA);son("piedra",-4.)
				ACTUA:
					var ch:=anda(dir,par.v);if ch!=Vector2.ZERO or k>45:M.sacude(2.);son("mazazo",-8.);_pasa(RECUP)
				RECUP:if k>50:_pasa(VAGA)
var lan:=0;var lay:={} ## lan: va por los aires de un batazo de Jose
func _al_vacio()->bool: ## de un buen golpe, tejado abajo
	var u:=v.normalized();var q:=p+u*15.
	if M.map.te_en(q)>0. or M.azo.alto_casa(int(q.x)>>4,int(q.y)>>4)>tej-26.:return false
	var c:=Mapa.ce(p+u*26.);if M.map.c(c.x,c.y)==1:return false
	M.texto("¡AL VACÍO!",p+Vector2(0,-30),Color("ffe060"));son("esquiva",-4.,.6);M.suma_dos(.05);p+=u*18.;z=maxf(z,2.)+tej;tej=0.;v=u*maxf(3.4,v.length());hp=0.;M.muere(self,true);return true
func _volando(ch_:Vector2)->void:
	lan-=1;z=maxf(z,4.);if n%3==0:M.fx("polvo",p)
	var h:=M.de_nombre("jose")
	for o in M.E.values():
		if o==self or o.hp<=0. or o.intocable() or lay.has(o.id) or o.p.distance_to(p)>15.+(16. if o.jefe else 0.):continue
		lay[o.id]=1;M.golpea(o,(h.ata() if h else 2.)*1.3,v.normalized()*(5. if not(h and h.mej("j1")) else 9.),"choque" if not(h and h.mej("j1")) else "remate",h);son("golpe3",-4.)
	if ch_!=Vector2.ZERO and v.length()>3. and hp>0.:lan=0;M.rom.golpe(p+ch_*10.,12.,"cuerpo");M.sacude(3.);son("golpe3",-2.,.8);M.fx("polvo2",p);hp-=(h.ata() if h else 2.)*.9;v=-v*.3;flash=6;if hp<=0.:M.muere(self,true)
	if lan<=0:lay={}
## recibe un golpe (solo donde manda). Devuelve si ha hecho dano
func golpe(q:float,emp:Vector2,tipo:String)->bool:
	if hp<=0. or red:return false
	if intocable():
		if con=="estatua" and st==OCULTO and tipo in["mazazo","bomba"]:_pasa(VAGA)
		else:son("tin",-6.);return false
	if con=="escudo" and st in[VAGA,AVISO] and tipo in["tajo","amigo","piedra","chancla","remate"] and f.dot(-emp.normalized())>.35:v=emp*.4;son("para",-4.);M.fx("chispa",p+f*9+Vector2(0,-9));return false
	if con=="electrica" and st==ACTUA and tipo in["tajo","remate"]:M.nota_golpe(self);M.tira("chispazo",p+Vector2(0,-9),Vector2.ZERO,d[2]*nv,14);return false
	if not despi and not jefe and M.map.ciudad and tipo in["tajo","remate","escopeta","mazazo"]:q*=1.8;M.texto("¡POR SORPRESA!",p+Vector2(0,-66),Color("ffe080")) ## no te esperaba
	hp-=q;flash=7;harto=0;sos=1.;golpea_cuerpo(emp.limit_length(10.)*.030);va_*=.2;if not despi:despi=true;M.avisa_grupo(self)
	v=emp*(1. if con!="torreta" and con!="entierra" and mx<30. else .1);if emp.length()>6. and con!="torreta" and not jefe:z=maxf(z,1.);vz=1.6;z=maxf(z,0.);ult=tipo
	if tipo=="lanza" and not con in["torreta","entierra"] and mx<30.:lan=26 if not(M.de_nombre("jose") and M.de_nombre("jose").mej("j1")) else 40;lay={}
	if con=="concha":_pasa(RECUP)
	if tipo in["mazazo","empujon","chancla","cana","viento","remate","escopeta","lanza","pisoton","choque"] and con!="aplasta":_pasa(ATUR)
	elif tipo=="escudazo" and con!="aplasta":_pasa(ATUR);k=38
	elif st==AVISO:_pasa(RECUP if con in["lanza","salta","rebota","escudo"] else VAGA)
	if hp<=0.:M.muere(self,true)
	return true
func foto()->Array:return [id,p.x,p.y,z,cuadro(),flash,alfa,st]
func cuadro()->int: ## 0-5 andar, 6-7 aviso, 8-10 accion, 11 dolor
	if flash>3 or st==ATUR:return 11
	if con=="electrica" and st==ACTUA:return 8+int(n/3.)%3
	if st==AVISO:return 6+int(k/7.)%2
	if st==ACTUA:return 8+mini(2,int(k/6.))
	if con=="concha" and st==RECUP:return 8
	if con in["mirame"] and v==Vector2.ZERO:return 0
	return int(pd_)%6
func dib(e:Lapiz)->void:
	if t=="ladrona":Arranque.dib(self,e);return
	if st==OCULTO and con=="entierra":
		e.sombra(p,8.+sin(n*.2),.5);e.aro(p,.8,6.+sin(n*.2),2.,Color(.34,.24,.16,.7));return
	var mv_:=p-ulp_;ulp_=p;if mv_.length()>14.:mv_=Vector2.ZERO
	pd_+=mv_.length()/(4.6 if d[3]<50 else 6.2)+(.10 if z>3. or mv_.length()<.05 and con in["vuela","gira","pica","bombardea","electrica","dispara","mago","timido"] else .012)
	if not red:fr=cuadro()
	sv=sv.lerp(mv_,.3);var ac_:=sv-svp;svp=sv;muelle((ac_*1.3).limit_length(.24)+sv*.035,.15,.68);tum=lerpf(tum,1. if st==ATUR and k<48 and not jefe and mx<30. and z<20. and ult in["escopeta","mazazo","remate","empujon","bomba","lanza","pisoton","choque"] else 0.,.20 if st==ATUR and k<48 else .10)
	gira(f,.17);cuad(fr,.30 if st!=AVISO else .5);var x:=Vector2(sin(n*1.6)*1.,0) if st==AVISO else Vector2.ZERO;var m:=Color(1,1,1,alfa);var de:=Vector4.ZERO
	if flash>1:de=Vector4(1,.96,.9,.85)
	elif st==ATUR:m=Color(.72,.74,1.05,alfa)
	elif con=="estatua" and st==OCULTO:m=Color(.62,.62,.66)
	elif con=="electrica" and st==ACTUA and n%8<4:de=Vector4(1,1,.5,.5)
	elif con=="explota" and st==AVISO and n%10<5:de=Vector4(1,.25,.15,.55)
	elif st==AVISO and n%8<4:de=Vector4(1,.35,.2,.22)
	if z<60.:e.sombra(p,hw+4.,.42*alfa*(1.-z/60.))
	var ic_:=inc;if tum>.02:ic_=inc*(1.-tum)+(v.normalized() if v.length()>.3 else tud)*tum*1.35;if v.length()>.3:tud=v.normalized()
	e.fig("b_"+t,p+x,z+tum*2.,yaw,fa_,fb_,mz_,m,de,alfa,gor,ic_);var H:=e.alto("b_"+t)*gor+z
	if con=="concha" and st==RECUP:e.aro(p,8.,14.,2.,Color(.8,.95,1.,.7),true)
	if st==ATUR:for a in 3:e.mota(Lapiz.v3(p+Vector2(cos(n*.15+a*2.1),sin(n*.15+a*2.1))*9.,H+4.),4.5,Color("ffe060"),3)
	if st==AVISO and con!="entierra":_globo(e,"!",Color("ff5a48"),H+6.+mini(k,6))
	elif ale>0:_globo(e,"!",Color("ffc040"),H+6.+mini(30-ale,6))
	elif M.map.ciudad and not despi and sos>.34 and not red:_globo(e,"?",Color("ffe9a0").lerp(Color("ff9c40"),sos),H+6.)
	elif pie_>0:_globo(e,"?",Color("a8c0e0"),H+6.+mini(40-pie_,6))
	elif mx>9. and hp<mx and hp>0. and not jefe:e.barra(p,H+5.,18.,hp/mx,Color("e85048"))
	if mision!="":e.obj("o_marca",p,H+16.+sin(n*.1)*2.,n*.05)
func _globo(e:Lapiz,s:String,co:Color,h:float)->void:var q:=e.q(p,h);e.c.draw_circle(q,4.6,Color(.08,.04,.14,.9),true,-1.,true);e.c.draw_circle(q,3.8,co,true,-1.,true);T.s(e.c,s,q+Vector2(.1,2.9),Color(.1,.04,.12),0,false)
