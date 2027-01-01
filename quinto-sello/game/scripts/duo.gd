class_name Duo extends Ent
## Ataques de dos en dos. Lo ve todo el mundo; el dano solo lo hace el movil de quien lo lanza.
## a: el que manda en la jugada, b: el otro. Diez parejas, ocho maneras.
var a:Heroe;var b:Heroe;var k:=0;var key:="";var mo:="";var f:=Vector2.DOWN;var mia:=false;var ini_:=Vector2.ZERO;var inb:=Vector2.ZERO;var ya:={};var w:=Vector2.ZERO;var fa:=0;var D:=1.;var tg:=Vector2.ZERO;var ha:=64
func _init(K:String,A_:Heroe,B_:Heroe,q:Vector2,fr_:Vector2,yo_:bool)->void:
	key=K;a=A_;b=B_;p=q;f=fr_.normalized() if fr_.length()>.1 else Vector2.DOWN;mia=yo_;mo=Dat.DUO[K][1];ini_=q;inb=b.p;tg=q+f*90.;D=(a.ata()+b.ata())*.5
	if a.eq("esp")<=0:D=2.
	ha={carga=52,bolo=92,cubre=66,ondas=70,giro=88,lanza=48,cadena=90,caida=62}[mo]
	for h in[a,b]:_coge(h)
func _coge(h:Heroe)->void:
	if h.mod==2:return
	h._a(Heroe.DON);h.aire=2;h.vel_=Vector2.ZERO;h.baja();h.sen=false;h.reg=0
func _pos(h:Heroe,q:Vector2,z_:=0.)->void: ## sin meter a nadie en una pared
	h.z=z_
	if h.cabe(q,AND|NADA|VUELA if z_>3. else h.modo()|SALTO):h.p=q
	elif z_<=3.:h.mueve((q-h.p).limit_length(9.),h.modo()|SALTO,true)
	h.gan=h.p
func _pose(h:Heroe,an:String,q:float,cara:=Vector2.ZERO)->void:
	h.fija=an;h.fijaq=q;if cara.length()>.05:h.f=cara.normalized();h.yaw=lerp_angle(h.yaw,atan2(h.f.x,h.f.y),.5)
func da(q:Vector2,r:float,m:float,emp:float,tipo:="remate",uno:=false)->void: ## uno: a cada bicho, una vez
	if not mia:return
	for x in M.E.values():
		if x.hp<=0. or x.intocable() or uno and ya.has(x.id) or x.p.distance_to(q)>r+(20. if x.jefe else 5.):continue
		ya[x.id]=1;var d:Vector2=x.p-q;M.golpea(x,D*m,(d.normalized() if d.length()>2. else f)*emp,tipo,M.yo)
	M.rompe(q,r*.6,"remate")
func _prox(q:Vector2,L:float,lib:=true)->Bicho:
	var o:Bicho=null
	for x in M.E.values():
		if x.hp<=0. or x.intocable() or lib and ya.has(x.id):continue
		var g:float=x.p.distance_to(q);if g<L:L=g;o=x
	return o
func _corro(q:Vector2,L:float)->Vector2: ## donde hay mas juntos
	var o:=Vector2.INF;var m:=0
	for x in M.E.values():
		if x.hp<=0. or x.intocable() or x.p.distance_to(q)>L:continue
		var c:=0;for y in M.E.values():if y.hp>0. and y.p.distance_to(x.p)<58.:c+=1+int(y.jefe)*4
		if c>m:m=c;o=x.p
	return o
func upd()->void:
	k+=1
	if not is_instance_valid(a) or not is_instance_valid(b) or M.trans or k>ha or a.h+"+"+b.h!=key:_acaba();return
	for h in[a,b]:
		if h.mod!=2:
			if h.est!=Heroe.DON:_acaba();return
			h.aire=2;h.k=mini(k,200);h.inv=maxi(h.inv,20);h.vel_=Vector2.ZERO
	var o:=f.orthogonal()
	match mo:
		"carga": ## los dos en linea, y quien este en medio que se aparte
			var L:=12. if key=="fran+jose" else 15.
			if k<9:_pos(a,a.p.lerp(ini_-o*L,.4));_pos(b,b.p.lerp(ini_+o*L,.4));_pose(a,"com",1.,f);_pose(b,"com",1.,f);return
			if k==9:son("embiste",0.,.8);M.sacude(3.)
			if k<42:
				for h in[a,b]:h.mueve(f*5.1,h.modo()|SALTO,true);h.gan=h.p;_pose(h,"emb",k/3.,f)
				p=(a.p+b.p)*.5;da(p+f*9.,31.,1.25,10.5,"empujon",true)
				if k%3==0:M.fx("humo",a.p);M.fx("humo",b.p)
			elif k==42:ya={};M.sacude(7.);son("mazazo");M.onda_(p+f*12.,60.,Color(1,.85,.5));da(p+f*12.,56.,1.9,9.);M.fx("boom",p+f*14.+Vector2(0,-6))
			else:_pose(a,"a2",5.,f);_pose(b,"a2",5.,f)
		"bolo": ## Joserra se hace una bola y Fran lo batea
			if k<14:_pos(b,b.p.lerp(a.p+f*17.,.35));_pose(b,"esq",2.,f);_pose(a,"a1",k/7.,f);w=a.p+f*17.;return
			if k==14:son("tajo3",0.,.7);son("mazazo",-4.,1.3);M.fx("zas",w+Vector2(0,-8),Color(1,.9,.5));M.sacude(4.);fa=0
			_pose(a,"a1" if k<26 else "vic",2.+(k-14)/4. if k<26 else (k-26)/9.,f);_pose(b,"esq",k*.9,f)
			var x:=_prox(w,170.)
			if fa==0 and(x==null or k>ha-16):fa=1
			var q_:Vector2=x.p if fa==0 and x else a.p+f*12.;var d:=q_-w;w+=d.limit_length(8.2);if d.length()>1.:f=f if fa==1 else d.normalized()
			_pos(b,w,5.+absf(sin(k*.45))*9.)
			if x and w.distance_to(x.p)<15.+(18. if x.jefe else 0.):son("golpe3",-3.,1.3);da(x.p,20.,1.35,6.5,"remate",true)
			if k%4==0:M.fx("polvo",w)
			if fa==1 and w.distance_to(a.p)<20. and k<ha-10:k=ha-10
		"cubre": ## Nacho pone la tapa y Fran trabaja
			var q_:=ini_;_pos(b,b.p.lerp(q_,.3));_pos(a,b.p+Vector2.from_angle(k*.10+f.angle())*17.);_pose(a,"gua",k/12.,a.p-b.p)
			var t_:=k%20;_pose(b,"maz",t_/3.4 if t_<14 else 4.,f);b.z=sin(minf(1.,t_/13.)*PI)*12.
			if t_==14 and k<64:ya={};var r:=46.+(k/20)*17.;M.sacude(4.+k*.05);son("mazazo",-1.,1.-k*.004);M.onda_(b.p,r,Dat.H.fran.col);M.fx("polvo2",b.p);da(b.p,r,1.15,8.,"mazazo")
			if k==64:M.cub={fran=M.n+420,nacho=M.n+420}
		"ondas": ## Fran a la guitarra del aire, Joaquin a los platos
			_pos(a,ini_-o*9.);_pos(b,ini_+o*9.);_pose(a,"bai",k/4.,f);_pose(b,"bai",k/3.,f);p=ini_
			if k%6==0:M.nota_mus(ini_+Vector2(randf_range(-22,22),randf_range(-8,8)))
			if k%15==9:ya={};var r:=48.+k*.95;M.onda_(ini_,r,[Color("ffd860"),Color("80e8ff"),Color("ff90b0"),Color("a8f080")][(k/15)%4]);da(ini_,r,.85,5.5,"pisoton");son("magia",0.,.7+k*.008);M.sacude(3.)
		"giro": ## Jose lo coge de las manos y a dar vueltas
			if k<10:_pos(b,b.p.lerp(a.p+f*16.,.4));_pose(a,"hon",0.,f);_pose(b,"com",1.,-f);p=a.p;return
			if k<66:
				var an:=f.angle()+(k-10)*(.16+.0035*k);var r:=minf(28.,12.+(k-10)*1.2);var u:=Vector2.from_angle(an);_pose(a,"emp",0.,u);a.yaw=atan2(u.x,u.y);var x:=_prox(a.p,200.,false)
				if x and x.p.distance_to(a.p)>30.:a.mueve((x.p-a.p).normalized()*1.7,a.modo(),true);a.gan=a.p
				p=a.p;b.p=a.p+u*r;b.gan=b.p;b.z=7.+minf(9.,(k-10)*.4);_pose(b,"a3",2.,u);b.yaw=atan2(u.x,u.y)+PI
				if (k-10)%11==5:ya={};da(a.p,50.,.75,6.,"giro");son("giro",-3.,.8+k*.006)
				if k%5==0:M.fx("polvo",a.p+u*r)
				w=u;return
			if k==66:son("lanza",0.,.7);tg=_corro(a.p,190.);if tg==Vector2.INF:tg=a.p+w*80.
			_pose(a,"vic",(k-66)/8.,tg-a.p);_pose(b,"esq",k*.8,tg-a.p);var t:=minf(1.,(k-66)/12.);_pos(b,a.p.lerp(tg,t),sin(t*PI)*34.)
			if k==78:ya={};_cae(tg,52.,1.9)
		"lanza": ## Jose levanta a Joaquin y lo manda de viaje
			if k==1:tg=_corro(ini_,230.);if tg==Vector2.INF:tg=ini_+f*110.
			var u:=(tg-ini_).normalized() if tg.distance_to(ini_)>4. else f
			if k<16:var t:=minf(1.,k/9.);_pos(b,b.p.lerp(a.p+u*3.,.35),t*30.);_pose(a,"ens",1.,u);_pose(b,"esq",0.,u);return
			if k==16:son("lanza",0.,.6);M.voz("joaquin","esc" if false else "ris",1.);w=a.p
			_pose(a,"obj",(k-14)/5.,u)
			if k<=31:var t:=(k-16)/15.;b.p=w.lerp(tg,t);b.gan=b.p;b.z=30.*(1.-t)+sin(t*PI)*52.;_pose(b,"a5",3.,u);if k%2==0:M.fx("brillo",b.p+Vector2(0,-b.z))
			if k==31:b.z=0.;_cae(tg,66.,3.1)
			if k>31:b.z=sin(minf(1.,(k-31)/12.)*PI)*16.;_pose(b,"esq",(k-31)*.6,-u);_pos(b,b.p.lerp(w+u*24.,.10),b.z)
		"cadena": ## uno, otro, otro y otro
			var i:=(k-1)%9;var nac:=key=="joserra+nacho"
			if i==0:
				var x:=_prox(p,160.)
				if x==null or fa>=8:
					if fa==0 and k<2:tg=p+f*70.
					else:k=maxi(k,ha-8);tg=ini_
				else:tg=x.p;ya[x.id]=1
				fa+=1;w=p;f=(tg-p).normalized() if tg.distance_to(p)>2. else f
			var t:=minf(1.,(i+1)/6.);var q_:=w.lerp(tg,t);p=q_
			if nac:
				_pose(b,"obj" if k<14 else "com",k/4.,tg-b.p);_pos(a,q_,7.);_pose(a,"sen",0.,f)
			else:
				var s_:=18.*(1. if fa%2 else -1.);_pos(a,q_+f.orthogonal()*s_*(1.-t)+f*12.*t);_pos(b,q_-f.orthogonal()*s_*(1.-t)-f*12.*t);_pose(a,"a3",1.+i*.4,f);_pose(b,"a5",1.+i*.5,f)
			if i==5 and k<ha-8:
				if mia:
					for y in M.E.values():if y.hp>0. and not y.intocable() and y.p.distance_to(tg)<24.+(18. if y.jefe else 0.):M.golpea(y,D*1.25,f.rotated(randf_range(-.6,.6))*5.5,"remate" if fa%2 else "escudazo",M.yo)
				son("tajo%d"%(1+fa%3),-2.,1.+fa*.05);M.fx("zas",tg+Vector2(0,-10),Dat.H[(a if fa%2 else b).h].col.lightened(.4))
		"caida": ## Nacho agachado con la tapa arriba; Joaquin salta, sube y baja
			if k==1:tg=_corro(ini_,210.);if tg==Vector2.INF:tg=ini_+f*90.
			var u:=(tg-ini_).normalized() if tg.distance_to(ini_)>4. else f;_pose(a,"gua",1.,u)
			if k<12:_pos(b,inb.lerp(a.p-u*8.,k/12.));_pose(b,"cor",k/2.,u);return
			if k==12:son("salto",0.,1.2);M.fx("aro",a.p+Vector2(0,-16));w=a.p
			if k<=46:
				var t:=(k-12)/34.;b.p=w.lerp(tg,t*t*(3.-2.*t));b.gan=b.p;b.z=18.*(1.-t)+sin(t*PI)*120.*(1. if t<.5 else 1.);_pose(b,"maz" if t>.5 else "esq",1.6 if t>.5 else k*.5,u)
				if k>26:tg=tg
			if k==46:b.z=0.;_cae(tg,80.,3.3)
			if k>46:_pose(b,"maz",4.,u)
func _cae(q:Vector2,r:float,m:float)->void:
	ya={};M.sacude(8.);son("mazazo",1.,.8);son("boom",-4.);M.fx("boom",q+Vector2(0,-6));M.fx("polvo2",q);M.onda_(q,r+12.,b.dat.col.lightened(.2));da(q,r,m,9.5,"pisoton");G.vib(50)
func _acaba()->void:
	if fin:return
	fin=true
	for h in[a,b]:
		if not is_instance_valid(h):continue
		h.fija="";h.z=0.;h.aire=0
		if h.mod==2:continue
		if h.est==Heroe.DON:h._a(Heroe.LIB)
		h.inv=45
		if not h.cabe(h.p,h.modo()):
			h.p=ini_ if h==a or not h.cabe(inb,h.modo()) else inb
		h.rast=[];h.gan=h.p;M.fx("polvo",h.p)
	if mia and M.est.get("mej",{}).has("g2"):M.pide(["cura2",a.h,b.h])
func dib(e:Lapiz)->void:
	var t:=minf(1.,k/8.)*minf(1.,(ha-k)/8.);var ca:Color=a.dat.col.lightened(.3);var cb:Color=b.dat.col.lightened(.3)
	for h in[[a,ca],[b,cb]]:e.aro(h[0].p,1.2,11.+2.*sin(k*.5),2.2,Color(h[1],.8*t),true);e.halo(h[0].p,16.+h[0].z,26.,Color(h[1],.4*t))
	if mo in["lanza","caida"] and tg!=Vector2.INF:var g:=.5+.5*sin(k*.5);e.aro(tg,1.4,30.+6.*g,2.4,Color(1,.85,.4,.8*t),true);e.disco(tg,1.,28.,Color(1,.8,.3,.16*t),true)
	if mo=="cubre":
		for j in 4:e.aro(b.p,3.+j*9.,26.-j*j*1.6,2.,Color(1,.9,.5,.55*t),true)
	if key=="joserra+nacho" and mo=="cadena":_tapa(e,a.p,5.,k)
	if mo=="giro" and k>10 and k<66:e.cinta(Lapiz.v3(a.p,20.),Lapiz.v3(b.p,16.+b.z),2.4,Color(.95,.8,.65))
static func _tapa(e:Lapiz,q:Vector2,z_:float,n_:int)->void:
	var l:=clampi(int(M.est.eq.get("esc",1)),1,3);e.aro(q,z_+1.,10.5,3.2,Color("c8ccd8") if l==1 else(Color("e04838") if l==2 else Color("c89a4c")));e.disco(q,z_+1.6,9.,Color("8a90a4") if l==1 else(Color("f4f0e8") if l==2 else Color("8c5c30")));for i in 3:var u:=Vector2.from_angle(n_*.5+i*2.094);e.cinta(Lapiz.v3(q+u*3.,z_+2.2),Lapiz.v3(q+u*8.5,z_+2.2),1.6,Color(1,1,1,.85))
	e.halo(q,z_+3.,18.,Color(1,.9,.5,.4))
## ------------------------------------------------------------------ la tapa de Nacho: rebota y vuelve
class Tapa extends Ent:
	var due:Heroe;var mia:=false;var quedan:=3;var ya:={};var ob:Bicho=null;var fa:=0;var d_:=Vector2.RIGHT;var k:=0
	func _init(h:Heroe,m:int,yo_:bool)->void:due=h;quedan=m;mia=yo_;p=h.p+h.f*12.;d_=h.f
	func _busca()->Bicho:
		var o:Bicho=null;var L:=135.
		for x in M.E.values():
			if x.hp<=0. or x.intocable() or ya.has(x.id):continue
			var g:float=x.p.distance_to(p)*(1.+(.5*absf(d_.angle_to(x.p-p)) if ya.is_empty() else 0.));if g<L and M.a_tiro(p,x.p):L=g;o=x
		return o
	func upd()->void:
		k+=1
		if k>260 or not is_instance_valid(due):fin=true;return
		if fa==0:
			if ob==null or not is_instance_valid(ob) or ob.hp<=0.:ob=_busca() if quedan>0 else null;if ob==null and(not ya.is_empty() or k>15):fa=1
			if ob:d_=(ob.p-p).normalized()
			p+=d_*7.2
			if ob and p.distance_to(ob.p)<12.+(18. if ob.jefe else 0.):
				ya[ob.id]=1;quedan-=1;son("para",-2.,1.2+.1*ya.size());M.fx("zas",p+Vector2(0,-10),Color(1,.9,.5))
				if mia:M.golpea(ob,due.ata()*1.7,d_*5.,"escudazo",due)
				if ob.jefe and quedan>0:ya.erase(ob.id)
				ob=null if not(ya.is_empty()) else ob;if ob:p-=d_*22.
				if quedan<=0:fa=1
		else:
			var o:Vector2=due.p-p;p+=o.limit_length(8.);if o.length()<10.:fin=true;son("tin",-6.,.9)
	func dib(e:Lapiz)->void:Duo._tapa(e,p,11.,k)
## ------------------------------------------------------------------ onda que se abre por el suelo (solo se ve) y brasas
class Onda extends Ent:
	var r:=60.;var c:=Color.WHITE;var k:=0
	func _init(q:Vector2,r_:float,c_:Color)->void:p=q;r=r_;c=c_;tej=M.nivel(q)
	func upd()->void:k+=1;fin=k>20
	func dib(e:Lapiz)->void:var u:=1.-pow(1.-k/20.,2.4);var a_:=1.-k/20.;e.aro(p,1.6,maxf(3.,r*u),9.*a_+1.,Color(c.r,c.g,c.b,.75*a_),true);e.aro(p,1.9,maxf(2.,r*u*.72),4.*a_+.5,Color(1,1,1,.5*a_),true)
class Brasa extends Ent:
	var k:=0;var dn:=1.
	func _init(q:Vector2,d:float)->void:p=q;dn=d
	func upd()->void:
		k+=1;fin=k>84
		if k%22==5:for x in M.E.values():if x.hp>0. and not x.intocable() and x.p.distance_to(p)<13.+(16. if x.jefe else 0.):M.golpea(x,dn,(x.p-p).normalized()*1.5,"brasa",M.yo)
	func dib(e:Lapiz)->void:e.obj("o_fuego%d"%(int(k/4.)%3),p,0.,0.,Color.WHITE,.8*minf(1.,(84-k)/20.));e.halo(p,5.,16.,Color(1,.5,.2,.45*minf(1.,(84-k)/20.)))
