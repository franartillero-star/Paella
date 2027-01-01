class_name Proy extends Ent
## Proyectiles, bombas y zonas de dano. de=0 enemigo, 1 jugador local, 2 el otro jugador
const K:={bote=["",0],plato=["",0],piedra=["piedra",1],tinta=["tinta",1],fuego=["fuego",3],papel=["papel",2],orbe=["orbe",2],orbev=["orbev",2],bala=["bala",1],pua=["piedra",1],hueso=["hueso",2],gota_b=["orbev",2],caca=["piedra",1],hielo_b=["cristal1",1],mordisco=["",0],chispazo=["orbe",2],rayo=["",0],aviso=["",0],reloj=["duro",4],onda=["",0],llama=["fuego",3],hoja=["mata",1],piedrag=["roca",1],corazon=["billete",1],garbanzo=["garbanzo",1]}
var de:=0;var dan:=1.;var vida:=150;var k:=0;var ang_:=0.;var due:Heroe=null;var tar:Ent=null;var yad:={};var mo:=0;var ref:=false;var r:=6.;var fase:=0;var arg_:=0.
func _init(kind:="",q:=Vector2.ZERO,w:=Vector2.ZERO,x:=1.,l:=150)->void:t=kind;p=q;v=w;dan=x;vida=l;hw=3;hh=4;y0=8;tej=M.nivel(q)
func upd()->void:
	k+=1
	match t:
		"bomba": ## vuela en arco y estalla
			z=sin(clampf(float(k)/vida,0,1)*PI)*34.;p+=v
			if k>=vida:fin=true;M.explota(p,30.,dan,"bicho" if de==0 else "jug")
			return
		"petardo":
			if v.length()>.1:mueve(v,AND);v*=.86
			if k%12==0:son("tac",-10.)
			if k>=84:fin=true;M.explota(p,38.,dan,"jug" if de==1 else "otro")
			return
		"aviso": ## sombra que avisa de lo que cae
			if k>=vida:fin=true;if de==0:M.explota(p,20.,dan,"bicho",false)
			return
		"onda": ## anillo que se abre por el suelo: se salta o se esquiva
			r+=2.2
			if r>230.:fin=true
			var J:=M.yo
			if J and J.mod==0 and J.z<5. and absf(J.p.distance_to(p)-r)<5. and not yad.has(1):
				if not(J.est==Heroe.ESQ or J.est==Heroe.DON and J.h in["joserra","fran"]):yad[1]=1;J.dano(dan,p,"suelo")
			return
		"rayo": ## linea recta: aviso y descarga
			if k<vida:return
			if k==vida:son("rayo");M.sacude(2.)
			if k>vida+22:fin=true
			var J:=M.yo
			if J and Geometry2D.get_closest_point_to_segment(J.p+Vector2(0,-6),p,p+v).distance_to(J.p+Vector2(0,-6))<8.:
				var a:=J.parando(p)
				if a>0 and J.h=="nacho":
					if not yad.has(1):yad[1]=1;J.dano(dan,p)
				else:J.dano(dan,p,"suelo")
			return
		"chancla":
			ang_+=1.
			if fase==0:
				var ch:=mueve(v,AND|VUELA|NADA|SALTO);if k>vida or ch!=Vector2.ZERO:fase=1;if ch!=Vector2.ZERO:son("tin",-8.)
			else:
				var o:=due.p+Vector2(0,-6)-p;p+=o.limit_length(5.2);if o.length()<9. or k>200:fin=true
			if k%8==0:son("fiu",-14.)
			if de==1:
				for i in M.X:if i is Cogido and i.p.distance_to(p)<14.:i.p=p
				M.pega_en(self,p,11.,1.6*due.dat.atk+due.eq("esp"),"chancla",2.6)
			return
		"anzuelo":
			if fase==0:
				p+=v
				if de==1:
					var o=M.gancho(p)
					if o is Cosa:fase=2;due.gan=M.junto(o,due.p);due._a(Heroe.GAN);son("engancha");M.avisa_gan();fin=true;return
					if o is Bicho:M.golpea(o,1.5,(due.p-o.p).normalized()*7.,"cana",due);fase=1
				if k>vida or not cabe(p,AND|VUELA|NADA|SALTO):fase=1
			else:
				p+=(due.p+Vector2(0,-8)-p).limit_length(8.);if p.distance_to(due.p+Vector2(0,-8))<9. or k>120:fin=true
			return
		"viento":
			p+=v;if de==1:M.pega_en(self,p,17.,1.5,"viento",7.);M.sopla(p)
			if k>vida or _muro():fin=true
			return
		"escarcha":
			p+=v;if de==1:M.pega_en(self,p,13.,2.5,"hielo",1.5)
			M.hiela(p);if k>vida or _muro():fin=true
			return
		"llamita":
			p+=v;v*=.9;if de==1:M.pega_en(self,p,12.,2.,"fuego",2.);M.quema(p)
			if k>vida:fin=true
			return
	p+=v
	if t=="bote": ## rueda hacia ti: se salta a un lado o se revienta de un golpe
		z=absf(sin(k*.16))*9.;var J:=M.yo
		if k%19==0:son("golpe1",-12.,.7)
		if J and J.est==Heroe.ATA and J.p.distance_to(p)<36. and J.f.dot(p-J.p)>-4. or J and J.est==Heroe.DON and J.p.distance_to(p)<26.:fin=true;M.fx("boom",p);son("rompe",-2.);M.sacude(2.);M.texto("¡ASÍ!",p+Vector2(0,-40),Color("ffe080"));return
	if t=="caca":z=0.
	if t=="hoja":v=v.rotated(.02)
	if k>vida:fin=true;return
	if v!=Vector2.ZERO and not cabe(p+Vector2(0,8),AND|VUELA|NADA|SALTO):
		if de==1:M.rompe(p,9.,"piedra")
		fin=true;M.fx("chispa",p);return
	if de==0:
		var J:=M.yo
		if J and J.mod==0 and absf(J.tej-tej)<26. and absf(J.p.x-p.x)<9. and absf(J.p.y-8-p.y)<12.:
			var pa:=J.parando(p)
			if pa>0 and J.est==Heroe.DON and not t in["chispazo","llama"]:refleja(J);return
			if v!=Vector2.ZERO and not t in["chispazo","llama"] and J._para_arma(p-v*4.):J.pcd=40;J.inv=maxi(J.inv,20);refleja(J);M.texto("¡DEVUELTO!",J.p+Vector2(0,-44),Color("ffe080"));J.son("choque7",-3.,1.2);return ## un buen batazo lo manda de vuelta
			if J.dano(dan,p-v*4) or pa>0:fin=v!=Vector2.ZERO
	elif de==1:
		if M.pega_en(self,p,9.,dan,"reflejo" if ref else("garbanzo" if t=="garbanzo" else "piedra"),3. if t!="garbanzo" else 1.7):fin=true
		if M.cristal(p):fin=true
func _muro()->bool:return not M.azo.pisa(floori(p.x/16),floori(p.y/16),VUELA,self) if tej>0. else M.map.c(floori(p.x/16),floori(p.y/16))==1
func refleja(J:Heroe)->void: ## Nacho devuelve el disparo hacia donde apunta (con algo de ayuda)
	de=1;ref=true;due=J;k=0;vida=110;dan=maxf(5.,J.ata()*1.8);v=M.apunta(J,J.f)*4.2;son("refleja");M.fx("aro",p);yad={};J.nv=minf(J.nmax(),J.nv+.5);M.avisa_ref(self)
func dib(e:Lapiz)->void:
	var s0:=p+Vector2(0,y0)
	match t:
		"bomba":e.sombra(p,5.,.4);e.obj("i_petardos",p,6.+z,k*.2);e.mota(Lapiz.v3(p,15.+z),5.+k%3,Color(1,.8,.3),3);return
		"petardo":
			var pr:=k>60 and k%8<4;e.sombra(p,4.,.4);e.obj("o_petardo%d"%(int(k/(8. if k<50 else 4.))%2),p,5.,0.,Color(2.6,1.4,1.) if pr else Color.WHITE);e.mota(Lapiz.v3(p,16.),4.+k%4,Color(1,.85,.4),3);e.halo(p,15.,16.,Color(1,.6,.2,.7));return
		"aviso":
			var q:=float(k)/vida;e.aro(p,1.,14.*(1.4-q*.4),1.4,Color(1,.3,.25,.5+.5*q),true);e.sombra(p,13.*q,.6*q)
			if q>.6:e.obj("o_roca",p,(1.-q)*300.,k*.15)
			return
		"onda":
			for i in 3:e.aro(p,2.+i*3.,maxf(1.,r-i*4),2.6-i*.6,Color(1,.9,.6,.9-i*.28),true)
			return
		"rayo":
			var a0:=Lapiz.v3(p,9.);var a1:=Lapiz.v3(p+v,9.)
			if k<vida:
				if k%6<4:e.cinta(a0,a1,1.4,Color(1,.3,.3,.7),true)
			else:var g:=10.-(k-vida)*.35;e.cinta(a0,a1,g*2.,Color(1,.7,.3,.5),true);e.cinta(a0,a1,g,Color(1,.95,.7));e.cinta(a0,a1,4.,Color.WHITE)
			return
		"chancla":e.sombra(s0,5.,.4);e.obj("o_chanclav0",p,11.,ang_*.45,Color.WHITE,1.2,PI*.5);return
		"anzuelo":e.cinta(Lapiz.v3(due.p,22.),Lapiz.v3(s0,9.),.8,Color(1,1,1,.85));e.obj("o_anzuelo",s0,9.,atan2(v.x,v.y));return
		"viento":
			for i in 5:var u:=v.normalized();var q:=s0+u.orthogonal()*(i*6-12.)-u*(4+(i*5+k*3)%14);var h:=6.+(i*7%4)*4.;e.aro(q,h,5.+i%2*2,1.5,Color(.75,1.,.95,.8),true,u.angle()-1.3,u.angle()+1.3,8);e.cinta(Lapiz.v3(q-u*16,h),Lapiz.v3(q,h),1.2,Color(.75,1.,.95,0.),true,Color(.75,1.,.95,.6))
			return
		"escarcha":e.obj("o_cristal1",s0,0.,k*.3,Color(1.1,1.4,1.6,.85),.9);e.halo(s0,9.,24.,Color(.5,.85,1.,.5));return
		"llamita":e.obj("o_fuego%d"%(int(k/3.)%3),s0,10.,k*.3,Color.WHITE,1.5);e.halo(s0,10.,26.,Color(1,.45,.12,.7));return
		"mordisco":return
	if t=="garbanzo":
		var c_:=Lapiz.v3(s0,y0+7.);e.cinta(Lapiz.v3(s0-v*1.6,y0+7.),c_,2.2,Color(1,.86,.5,0.),true,Color(1,.86,.5,.7));e.mota(c_,3.4,Color(1,.9,.62),1);return
	if t=="bote":e.sombra(p,8.,.42);e.obj("papelera",p,z+6.,atan2(v.x,v.y),Color(1.25,1.15,1.3),1.,k*.19);return
	if t=="plato":
		var h_:=y0+7.+sin(k*.25)*1.5;e.disco(s0,h_,6.,Color(.93,.95,1.,1.));e.aro(s0,h_+.3,5.6,1.3,Color(.45,.5,.8,.95));e.aro(s0,h_+.4,8.+sin(k*.5),1.2,Color(1.,.6,.9,.55),true);return
	var a:Array=K.get(t,["piedra",1]);if a[0]=="":return
	var n_:String="o_"+(a[0] if a[1]<=1 else a[0]+str(int(k/5.)%int(a[1])));if not M3.hay(n_):n_="i"+n_.substr(1);if not M3.hay(n_):n_="o_"+a[0]
	var bri:bool=t in["orbe","orbev","gota_b","chispazo","fuego","llama","corazon","reloj"];var base:bool=a[0] in["cristal1","roca","mata"]
	e.sombra(s0,5.,.35);e.obj(n_,s0,y0+(0. if not base else -5.)+4.,k*.22 if t in["hueso","piedra","hoja","papel","pua","bala"] else 0.,Color(.7,1.5,1.4) if ref else(Color(.55,.8,.4) if t=="pua" else Color.WHITE),1.25 if not base else .8,k*.17 if t in["hueso","piedra"] else 0.)
	if bri or ref:var co:=Color(.5,1.,.9) if ref else(Color(1,.5,.15) if t in["fuego","llama"] else(Color(.4,1.,.5) if t in["orbev","gota_b"] else Color(.65,.45,1.)));e.halo(s0,y0+4.,22.+2.*sin(k*.4),Color(co,.65 if t!="llama" else .24));e.cinta(Lapiz.v3(s0-v*4.,y0+4.),Lapiz.v3(s0,y0+4.),4.,Color(co,0.),true,Color(co,.5))
