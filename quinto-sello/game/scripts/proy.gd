class_name Proy extends Ent
## Proyectiles, bombas y zonas de dano. de=0 enemigo, 1 jugador local, 2 el otro jugador
const K:={piedra=["piedra",1],tinta=["tinta",1],fuego=["fuego",3],papel=["papel",2],orbe=["orbe",2],orbev=["orbev",2],bala=["bala",1],pua=["piedra",1],hueso=["hueso",2],gota_b=["orbev",2],caca=["piedra",1],hielo_b=["cristal1",1],mordisco=["",0],chispazo=["orbe",2],rayo=["",0],aviso=["",0],reloj=["duro",4],onda=["",0],llama=["fuego",3],hoja=["mata",1],piedrag=["roca",1],corazon=["billete",1]}
var de:=0;var dan:=1.;var vida:=150;var k:=0;var ang_:=0.;var due:Heroe=null;var tar:Ent=null;var yad:={};var mo:=0;var ref:=false;var r:=6.;var fase:=0;var arg_:=0.
func _init(kind:="",q:=Vector2.ZERO,w:=Vector2.ZERO,x:=1.,l:=150)->void:t=kind;p=q;v=w;dan=x;vida=l;hw=3;hh=4;y0=8
func upd()->void:
	k+=1
	match t:
		"bomba": ## vuela en arco y estalla
			z=sin(clampf(float(k)/vida,0,1)*PI)*34.;p+=v
			if k>=vida:fin=true;M.explota(p,30.,dan,"bicho" if de==0 else "jug")
			return
		"petardo":
			if v.length()>.1:mueve(v,AND);v*=.86
			if k%12==0:Snd.sfx("tac",-10.)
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
			if k==vida:Snd.sfx("rayo");M.sacude(2.)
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
				var ch:=mueve(v,AND|VUELA|NADA|SALTO);if k>vida or ch!=Vector2.ZERO:fase=1;if ch!=Vector2.ZERO:Snd.sfx("tin",-8.)
			else:
				var o:=due.p+Vector2(0,-6)-p;p+=o.limit_length(5.2);if o.length()<9. or k>200:fin=true
			if k%8==0:Snd.sfx("fiu",-14.)
			if de==1:
				for i in M.X:if i is Cogido and i.p.distance_to(p)<14.:i.p=p
				M.pega_en(self,p,11.,1.6*due.dat.atk+due.eq("esp"),"chancla",2.6)
			return
		"anzuelo":
			if fase==0:
				p+=v
				if de==1:
					var o=M.gancho(p)
					if o is Cosa:fase=2;due.gan=M.junto(o,due.p);due._a(Heroe.GAN);Snd.sfx("engancha");M.avisa_gan();fin=true;return
					if o is Bicho:M.golpea(o,1.5,(due.p-o.p).normalized()*7.,"cana",due);fase=1
				if k>vida or not cabe(p,AND|VUELA|NADA|SALTO):fase=1
			else:
				p+=(due.p+Vector2(0,-8)-p).limit_length(8.);if p.distance_to(due.p+Vector2(0,-8))<9. or k>120:fin=true
			return
		"viento":
			p+=v;if de==1:M.pega_en(self,p,17.,1.5,"viento",7.);M.sopla(p)
			if k>vida or M.map.c(floori(p.x/16),floori(p.y/16))==1:fin=true
			return
		"escarcha":
			p+=v;if de==1:M.pega_en(self,p,13.,2.5,"hielo",1.5)
			M.hiela(p);if k>vida or M.map.c(floori(p.x/16),floori(p.y/16))==1:fin=true
			return
		"llamita":
			p+=v;v*=.9;if de==1:M.pega_en(self,p,12.,2.,"fuego",2.);M.quema(p)
			if k>vida:fin=true
			return
	p+=v
	if t=="caca":z=0.
	if t=="hoja":v=v.rotated(.02)
	if k>vida:fin=true;return
	if v!=Vector2.ZERO and not cabe(p+Vector2(0,8),AND|VUELA|NADA|SALTO):
		if de==1:M.rompe(p,9.,"piedra")
		fin=true;M.fx("chispa",p);return
	if de==0:
		var J:=M.yo
		if J and J.mod==0 and absf(J.p.x-p.x)<9. and absf(J.p.y-8-p.y)<12.:
			var pa:=J.parando(p)
			if pa>0 and J.est==Heroe.DON and not t in["chispazo","llama"]:refleja(J);return
			if J.dano(dan,p-v*4) or pa>0:fin=v!=Vector2.ZERO
	elif de==1:
		if M.pega_en(self,p,9.,dan,"reflejo" if ref else "piedra",3.):fin=true
		if M.cristal(p):fin=true
func refleja(J:Heroe)->void: ## Nacho devuelve el disparo hacia donde apunta (con algo de ayuda)
	de=1;ref=true;due=J;k=0;vida=110;dan=maxf(5.,J.ata()*1.8);v=M.apunta(J,J.f)*4.2;Snd.sfx("refleja");M.fx("aro",p);yad={};J.nv=minf(J.nmax(),J.nv+.5);M.avisa_ref(self)
func dib(c:CanvasItem)->void:
	match t:
		"bomba":sombra(c);cosa(c,"petardos",p+Vector2(0,-6-z));return
		"petardo":cosa(c,"petardo%d"%(int(k/(8. if k<50 else 4.))%2),p+Vector2(0,-7),false,Color(0,0,0) if k>60 and k%8<4 else Color.WHITE);return
		"aviso":
			var q:=float(k)/vida;c.draw_arc(p,14.*(1.4-q*.4),0,TAU,18,Color(1,.3,.25,.4+.4*q),1.);cosa(c,"sombra",p,false,Color(1,1,1,q))
			if q>.6:cosa(c,"roca",p+Vector2(0,-4-(1.-q)*300.))
			return
		"onda":
			for i in 2:c.draw_arc(p,r-i*4,0,TAU,48,Color(1,.9,.6,.9-i*.5),2.)
			return
		"rayo":
			if k<vida:
				if k%6<4:c.draw_line(p,p+v,Color(1,.4,.4,.55),1.)
			else:c.draw_line(p,p+v,Color(1,.95,.7),10.-(k-vida)*.35);c.draw_line(p,p+v,Color.WHITE,4.)
			return
		"chancla":sombra(c);cosa(c,"chanclav%d"%(int(ang_/3.)%4),p+Vector2(0,-4));return
		"anzuelo":c.draw_line((due.p+Vector2(0,-14)).round(),p.round(),Color(1,1,1,.8),1.);cosa(c,"anzuelo",p);return
		"viento":
			for i in 4:var u:=v.normalized();var q:=p+u.orthogonal()*(i*7-10.)-u*(4+(i*5+k*3)%14);c.draw_arc(q,5.+i%2*2,u.angle()-1.3,u.angle()+1.3,8,Color(.75,1.,.95,.8),1.5);c.draw_line((q-u*14).round(),q.round(),Color(.75,1.,.95,.45),1.)
			return
		"escarcha":cosa(c,"cristal1",p,false,Color(1,1,1,.8));return
		"llamita":cosa(c,"fuego%d"%(int(k/3.)%3),p+Vector2(0,-4));return
		"mordisco":return
	var a:Array=K.get(t,["piedra",1]);if a[0]=="":return
	cosa(c,a[0] if a[1]<=1 else a[0]+str(int(k/5.)%int(a[1])),p,v.x<0,Color(.8,1.3,1.2) if ref else(Color(.55,.8,.4) if t=="pua" else Color.WHITE))
