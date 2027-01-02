class_name Coloso extends Jefe
## 7.0: el Faro de Melilla la Vieja, que se ha levantado. Doce metros de piedra: se le pega en los pies, en el puno cuando lo deja clavado
## y, si se le tira, en la linterna. Desde una azotea se le puede saltar encima. Cada movil lo mueve a la vez; decide quien manda.
const U:=3.57 ## pixeles por cada unidad del modelo
const CEN:=Vector2(848.5,755.5)*16.
const PUN:=Vector2(15.,25.);const LIN:=162.;const ALB:=136.;const ALL:=212. ## puno clavado (derecha, delante) · linterna cuando esta tumbado · altura del balcon y de la linterna
const ATS:=["","pisa","luz","gira","salto","llama"]
class Parte extends Bicho: ## por donde se le puede dar: 0 y 1 los pies, 2 el puno, 3 la linterna
	var due:Coloso;var i:=0;var on:=false
	func _init(c:Coloso=null,q:=0)->void:super("");t="parte";due=c;i=q;jefe=true;d=["Faro",1.,0.,0.,"parte",{}];con="parte";despi=true;id=60000+q;hw=10.
	func intocable()->bool:return not on
	func toca_dano()->float:return 0.
	func nom_()->String:return "Faro"
	func upd()->void:
		n+=1;if flash>0:flash-=1
		if M.jefe!=due:M.E.erase(id);return
		on=due.hp>0. and due.abre(i);p=due.sitio(i);tej=0.
	func golpe(q:float,emp:Vector2,tipo:String)->bool:return due.toca(i,q,emp,tipo)
	func dib(e:Lapiz)->void:
		if on and i>=2:var g:=3.*sin(n*.12);e.obj("o_marca",p,(56. if i==2 else 92.)+g,n*.05,Color(1.7,1.3,.4));e.aro(p,1.,(30. if i==2 else 34.)+g,2.2,Color(1.,.85,.3,.8),true)
var pa:=[];var agu:=0.;var agm:=1.;var dado:=false;var mont:=0;var tran:=1.;var sg:=1.;var paso_:=-1;var entra:=86;var gir:=0.;var ulh:=0;var ulk:=""
static func empieza(m:Mundo)->void: ## quien manda: cae la noche y baja el Faro
	if float(m.est.hora)>5.5 and float(m.est.hora)<20.6:m.est.hora=21.6;m.toca_est()
	m.hud.av.clear();m.arena=[CEN,384.];Net.game(["are",CEN.x,CEN.y,384.])
	for h in m.jugs():if h.p.distance_to(CEN)>330.:h.p=CEN+Vector2(0,60)
	for b in m.E.values():if b is Bicho and not b.jefe:m.E.erase(b.id);Net.game(["mue",b.id,1])
	m.vida=m.vida.filter(func(v):return v.p.distance_to(CEN)>430.);var b:=m._pon_jefe("farazo",CEN+Vector2(0,-120),"");b.cen=CEN
func _init(kind:="",q:=Vector2.ZERO)->void:super(kind,q);hw=30.;mx*=.95+.33*float(mini(10,int(M.est.cap)));hp=mx;agm=mx*.17;agu=agm;esp=0;cd=70;f=Vector2.DOWN
func modo()->int:return AND|NADA|VUELA|FANT
func intocable()->bool:return true
func toca_dano()->float:return 0.
func golpe(_q:float,_e:Vector2,_t:String)->bool:return false
func de_(o:Vector2)->Vector2:var y:=atan2(f.x,f.y);return p+(Vector2(cos(y),-sin(y))*o.x+Vector2(sin(y),cos(y))*o.y)*U ## del modelo al suelo
func sitio(i:int)->Vector2:
	if st==ATUR or hp<=0.:return p+f*LIN if i==3 else(de_(Vector2(15. if i==0 else -15.,-12.)) if i<2 else de_(Vector2(18.,40.)))
	match i:
		0,1:var s:=1. if i==0 else -1.;return de_(Vector2(s*7.6,3.+(cos(n*.1047)*5.*s if st==VAGA else 0.)))
		2:return de_(PUN)
	return p+f*60.
func abre(i:int)->bool:
	if entra>0 or mont>0:return i==3 and mont>0
	if st==ATUR:return i==3
	if i==2:return st==RECUP and at=="pisa" or st==RECUP and at=="gira"
	return i<2 and z<12.
## ---------------------------------------------------------------- lo que le hacen
func toca(i:int,q:float,_emp:Vector2,tipo:String)->bool:
	if hp<=0. or red:return false
	if tipo=="linterna":
		hp=maxf(1. if hp>mx*.12 else 0.,hp-mx*.115);flash=8;agu=0.;mont=0;M.sacude(7.)
		if hp>0.:_tumba()
		else:_muere()
		return true
	var m:float=[.46,.46,.95,2.0][i];if tipo=="bomba":m*=1.5
	hp=maxf(0.,hp-q*m);flash=5;son("golpe2",-3.,.7)
	if i<3:
		agu-=q*(1. if i<2 else 1.9)
		if agu<=0. and hp>0. and st!=ATUR and st!=ACTUA:_tumba()
	if hp<=0.:_muere()
	return true
func _muere()->void:st=ATUR;k=0;mu=0;alfa=1.;z=0.;M.jefe_cae(self)
func _tumba()->void: ## se cae de bruces: hacia donde haya sitio
	if p.distance_to(cen)>50.:f=(cen-p).normalized()
	z=0.;agu=agm;_dice("cae",Vector2.ZERO)
func monta_(_h:Heroe)->void:mont=130;st=VAGA;k=0;cd=70;z=0. ## alguien le ha saltado encima: se queda clavado buscandolo
func alcanza(h:Heroe)->bool:return hp>0. and entra<=0 and mont<=0 and st!=ATUR and z<6. and h.tej>0. and h.p.distance_to(p)<250. ## desde esta azotea se llega
## ---------------------------------------------------------------- lo que decide
func _dice(a:String,q:Vector2)->void:
	sg=1. if randf()<.5 else -1.;var v:=["col",a,q.x,q.y,sg,f.x,f.y];Net.game(v);haz(v)
func haz(v:Array)->void: ## todos los moviles a la vez
	at=str(v[1]);tg=Vector2(v[2],v[3]);sg=float(v[4]);f=Vector2(v[5],v[6]);k=0;dado=false
	if at=="monta":monta_(null);return
	if at=="cae":st=ATUR;M.texto("¡QUE SE CAE!",p+Vector2(0,-150),Color("ffe060"));son("rompe",0.,.6);return
	st=AVISO;son({pisa="ruge",luz="faro_luz",gira="chapa",salto="ruge",llama="invoca"}.get(at,"ruge"),-3.,.62)
func _piensa(h:Heroe)->void:
	var A:Array=[["pisa","pisa","luz"],["pisa","gira","luz","pisa","llama"],["pisa","salto","gira","luz","salto","llama"]][fas-1];var a:String=A[randi()%A.size()]
	if a==ulk:a=A[randi()%A.size()]
	if a=="llama" and M.E.values().filter(func(x):return x is Bicho and not x.jefe).size()>2:a="pisa"
	if h.tej>0. and a in["gira","salto","pisa"]:a="luz" if randf()<.6 else "llama"
	ulk=a;var q:=h.p+h.vel_*16.;if a=="salto":q=cen+(q-cen).limit_length(120.)
	_dice(a,q)
func upd()->void:
	n+=1;if flash>0:flash-=1
	if pa.is_empty():for i in 4:var x:=Parte.new(self,i);pa.append(x);M.E[x.id]=x
	if red:p=p.lerp(gan,.3) if p.distance_to(gan)<160. else gan
	if entra>0:_entra();return
	k+=1
	if mont>0:mont-=1;return
	if hp<=0.:
		mu+=1;if mu==34:_planta(p+f*98.,70.)
		if mu%9==1 and mu<150:var q:=p+f*randf_range(-20.,170.)+Vector2(randf_range(-30,30),randf_range(-30,10));M.fx("boom",q);son("boom",-5.,.8)
		if mu>190 and not red:M.jefe_muerto(self)
		return
	fas=1 if hp>mx*.66 else(2 if hp>mx*.33 else 3);var h:=M.obj(p)
	if h==null:return
	match st:
		VAGA:_anda(h)
		AVISO:_avisa(h)
		ACTUA:_hace(h)
		RECUP:
			if k>={pisa=[118,98,80],gira=[96,84,70],salto=[64,54,44]}.get(at,[30,24,18])[fas-1] and not red:st=VAGA;k=0;cd=[74,54,36][fas-1]
		ATUR:
			if k==34:_planta(p+f*98.,70.);son("boom",0.,.6)
			if k>[410,380,350][fas-1] and not red:st=VAGA;k=0;cd=60;agu=agm;son("ruge",0.,.55);M.sacude(5.)
func _entra()->void: ## cae del cielo
	entra-=1;var u:=1.-maxf(0.,entra-24.)/62.;z=(1.-u*u)*620.;f=Vector2.DOWN
	if entra==24:z=0.;_planta(p,110.);son("boom",0.,.5);M.onda_(p,150.,Color(1.,.85,.5));G.vib(160)
	if entra==0:son("ruge",2.,.5);M.sacude(6.)
func _anda(h:Heroe)->void:
	var D:=h.p-p;var L:=D.length();f=f.slerp(D/maxf(L,.01),.028).normalized() if absf(f.angle_to(D))<3.1 else f.rotated(.03)
	if not red:
		var w:Vector2=p+f*([.46,.58,.72][fas-1] if L>105. else 0.);p=cen+(w-cen).limit_length(150.);if cd>0:cd-=1
		if cd<=0:_piensa(h)
	var z_:=int(n/30.)
	if z_!=paso_ and L>60.:paso_=z_;var q:=sitio(z_%2);son("mazazo",-7.,.5);M.fx("polvo2",q);if M.near_(p,300.):M.sacude(1.8);if not red:M.rom.golpe(q,18.,"jefe")
func _avisa(h:Heroe)->void:
	match at:
		"pisa": ## se coloca para que el puno caiga en la marca
			if k<26 and not red:tg=tg.lerp(h.p+h.vel_*10.,.10)
			var d:=tg-p;if d.length()>20.:f=f.slerp(d.rotated(atan2(PUN.x,PUN.y)).normalized(),.12).normalized()
			if not red:p=p.lerp(p+(tg-de_(PUN)).limit_length(5.),.55)
			if k>[58,48,40][fas-1]:_ya()
		"luz":
			if k==1:dir=(h.p-p).normalized().rotated(-sg*.85)
			f=f.slerp(dir,.08).normalized();if k>46:_ya()
		"gira":if k>44:gir=atan2(f.x,f.y);_ya()
		"salto":if k>30:cen=cen;ini=p;_ya()
		_:if k>26:_ya()
func _ya()->void:st=ACTUA;k=0
func _fin()->void:st=RECUP;k=0
func _dana(q:Vector2,r:float,m:float,ti:="suelo")->void: ## cada movil mira si le ha dado al suyo
	var J:=M.yo;if J and J.mod==0 and J.tej<=0. and not J.est in[Heroe.SUB,Heroe.SAL] and J.p.distance_to(q)<r:J.dano(d[2]*m,q,ti)
func _planta(q:Vector2,r:float)->void: ## algo enorme toca el suelo
	M.sacude(8.);son("mazazo",2.,.55);G.vib(90);M.X.append(Efe.new("anillo",q,"",Color(1,.8,.45)));M.onda_(q,r*1.1,Color(1.,.8,.5))
	for i in 7:M.fx("polvo2",q+Vector2.from_angle(i*.9)*r*.7)
	for i in 5:M.mancha(q+Vector2.from_angle(i*1.3)*r*.35,7.+i*2.)
	M.rom._cachos(q,4.,18,[Color(.42,.40,.42),Color(.30,.28,.30),Color(.56,.52,.48)],3.2,Vector2.ZERO,Vector3(3.,2.,3.))
	if not red:for i in 7:M.rom.golpe(q+(Vector2.from_angle(i*1.047)*r*.8 if i<6 else Vector2.ZERO),30.,"jefe")
func _hace(h:Heroe)->void:
	match at:
		"pisa":
			if k>=8 and not dado:dado=true;var q:=de_(PUN);_planta(q,54.);_dana(q,54.,1.);if fas>1 and not red:M.tira("onda",q,Vector2.ZERO,d[2]*.6,200)
			if k>18:_fin()
		"luz":
			if k==1:son("faro_luz",0.,1.1)
			dir=dir.rotated(sg*[.0165,.019,.0215][fas-1]);f=dir
			for a in(1 if fas<3 else 2):var u:=dir if a==0 else -dir;if _haz_da(u):M.yo.dano(d[2]*.7,p,"");M.yo.lento=40
			if k>[112,126,140][fas-1]:_fin()
		"gira":
			gir+=.05+.17*minf(1.,k/16.)*(1.-smoothstep(62.,84.,k));f=Vector2(sin(gir),cos(gir));z=0.
			if k%16==1:son("embiste",-3.,.6);M.sacude(2.5)
			if k>6 and k<72:
				var J:=M.yo;var D:=J.p.distance_to(p);if D>58.:_dana(p,165.,.9,"")
				if k%5==0:M.fx("polvo2",p+f.orthogonal()*146.);if not red:for s in[-1.,1.]:M.rom.golpe(p+f.orthogonal()*s*136.,32.,"jefe")
			if k>84:_fin()
		"salto":
			var u:=clampf(k/52.,0.,1.);z=sin(u*PI)*150.;if not red:p=ini.lerp(tg,smoothstep(0.,1.,u))
			if k==1:son("salto",0.,.5);M.fx("polvo2",p)
			if k>=52:z=0.;_planta(p,74.);_dana(p,74.,1.15);if not red:M.tira("onda",p,Vector2.ZERO,d[2]*.7,200)
			if k>=52:_fin()
		"llama":
			if k==8:
				son("invoca");if not red:for i in[1,2,2][fas-1]:var q:=p+Vector2.from_angle(randf()*TAU)*90.;var b:=M.cria("farolillo",q);b.hijo=true
			if k>26:_fin()
		_:_fin()
func _haz_da(u:Vector2)->bool:
	var J:=M.yo;if J==null or J.mod!=0 or J.est in[Heroe.SUB,Heroe.SAL]:return false
	var D:=J.p-p;var L:=D.length();return L>46. and L<largo(u) and absf(D.dot(u.orthogonal()))<9.+L*.045 and D.dot(u)>0.
func largo(u:Vector2)->float: ## hasta donde alumbra: los edificios lo cortan, salvo que estes subido en uno
	if M.yo.tej>0.:return 340.
	var s:=40.
	while s<340.:s+=8.;var c:=Mapa.ce(p+u*s);if M.map.c(c.x,c.y)==1 and M.map.te(c.x,c.y)==8:break
	return s
## ---------------------------------------------------------------- subirse
func salta_a(h:Heroe)->void: ## del tejado al balcon
	M.pide(["col","monta"]);mont=130;h.cruza(["balcon",h.p,p+f*24.,h.tej,ALB,34,46.]);M.texto("¡A LA LINTERNA!",h.p+Vector2(0,-46),Color("ffe060"));M.est.fl.faro_s=1
func llega(h:Heroe,v:Array)->void: ## balcon -> linterna -> porrazo -> a la calle
	h.tej=0.
	if v[0]=="balcon":M.fx("polvo2",h.p);h.cruza(["torre",p+f*26.,p+f*17.,ALB,ALL-22.,30,0.]);return
	var x:Parte=pa[3];h.cta=0;if h.mod==0:M.golpea(x,40.,f*4.,"linterna",h)
	M.golpe_final(p,.20,46);M.rom._cachos(p,ALL,26,Rotos.VID,3.4,f*1.5,Vector3(1.8,.5,1.8));Snd.sfx("vidrio",1.,.8);Snd.sfx("golpe3",0.,.7);M.voz(h.h,"vic",1.)
	var q:=p-f*70.;for i in 16:
		var w:Vector2=p-f.rotated((i%8-4)*.4)*(66.+i*3.);if h.cabe(w,Ent.AND):q=w;break
	h.cruza(["cae",p,q,ALL-20.,0.,40,8.])
## ---------------------------------------------------------------- dibujo
func cuadro()->int:
	if st==ATUR or hp<=0.:return 12+int(n/20.)%2 if k>34 or mu>34 else 7
	if mont>0:return 7 if int(n/8.)%2 else 6
	if st==AVISO:return {pisa=6+int(k>12),gira=6,salto=10,luz=0}.get(at,7)
	if st==ACTUA:return {pisa=8+mini(3,int(k/4.)),gira=10,salto=0 if k<46 else 10,luz=0}.get(at,7)
	if st==RECUP:return {pisa=11,gira=11,salto=10}.get(at,0)
	return int(n/10.)%6
func dib(e:Lapiz)->void:
	if not red or fr==0:fr=cuadro()
	fr=cuadro();gira(f,.14 if at!="gira" or st!=ACTUA else .8);cuad(fr,.17 if st!=ACTUA else .34);var x:=Vector2(sin(n*1.1)*1.2,0) if st==AVISO or st==ATUR and k<34 else Vector2.ZERO;var de:=Vector4.ZERO
	if flash>2:de=Vector4(1,.96,.9,.26)
	elif st==AVISO and n%10<5:de=Vector4(1,.4,.2,.22)
	elif hp<=0. and n%8<4:de=Vector4(1,1,1,.5)
	var uc:=Vector2(sin(M.vis.giro),cos(M.vis.giro));var D:=M.yo.p-p;var tapa:bool=D.dot(uc)<12. and D.dot(uc)>-210. and absf(D.dot(uc.orthogonal()))<46. and M.yo.z+M.yo.tej<30. and st!=ATUR and hp>0. ## si te tapa, se transparenta
	tran=lerpf(tran,.34 if tapa else 1.,.12)
	e.sombra(p,76.-z*.04,.55*clampf(1.-z/500.,.25,1.));if st==ATUR or hp<=0.:e.sombra(p+f*84.,64.,.45);e.sombra(p+f*156.,38.,.4)
	e.fig("j_farazo",p+x,z,yaw,fa_,fb_,mz_,Color(1,1,1,1),de,tran)
	if entra>24:e.aro(p,1.2,110.*(1.-(entra-24.)/62.)+12.,3.,Color(1.,.3,.2,.9),true);return
	_linterna(e)
	if hp<=0.:return
	match st:
		AVISO,ACTUA:_marcas(e)
		ATUR:for a in 6:e.mota(Lapiz.v3(p+f*LIN+Vector2.from_angle(n*.1+a*1.05)*26.,72.),7.,Color("ffe060"),3)
func _pl()->Vector3:return Lapiz.v3(p+f*LIN,52.) if st==ATUR or hp<=0. else Lapiz.v3(p-f*3.,ALL+z) ## la linterna
func _linterna(e:Lapiz)->void:
	var c:=Color(1.,.86,.5);var P:=_pl()+e.w.ojo*1.3;var v:=.5+.25*sin(n*.1);if st==ATUR:v=.25+.25*float(sin(n*.9)*sin(n*.31)>0.)
	if hp<=0.:v*=maxf(0.,1.-mu/120.)
	e.mota(P,70.,Color(c,v*.7),2,true);e.mota(P,30.,Color(1,1,.9,v),2,true)
func _marcas(e:Lapiz)->void:
	var ro:=Color(1.,.28,.18)
	match at:
		"pisa":
			if st==AVISO:var q:=de_(PUN) if k>30 else tg;var u:=minf(1.,k/[58.,48.,40.][fas-1]);e.disco(q,1.,54.,Color(ro,.16+.14*u),true);e.aro(q,1.2,54.,2.6,Color(ro,.9),true);e.aro(q,1.3,54.*u,2.2,Color(1,.7,.3,.9),true)
		"gira":if st==AVISO or k<72:e.aro(p,1.2,165.,2.8,Color(ro,.9),true);e.aro(p,1.2,58.,2.8,Color(.4,1.,.7,.9),true);e.aro(p,1.,111.,107.,Color(ro,.13+.06*sin(n*.3)),true)
		"salto":var u:=minf(1.,k/30.) if st==AVISO else 1.;e.disco(tg,1.,74.,Color(ro,.14+.12*u),true);e.aro(tg,1.2,74.,2.8,Color(ro,.9),true);if st==ACTUA:e.aro(tg,1.3,74.*minf(1.,k/52.),2.4,Color(1,.7,.3,.9),true)
		"luz":
			for a in(1 if fas<3 else 2):
				var u:=dir if a==0 else -dir;var L:=largo(u);var o:=u.orthogonal();var al:=.10+.05*sin(n*.5) if st==AVISO else .42;var b0:=M.yo.tej if M.yo.tej>0. else 0.
				var A_:=Lapiz.v3(p+u*40.-o*10.,2.+b0);var B_:=Lapiz.v3(p+u*40.+o*10.,2.+b0);var C_:=Lapiz.v3(p+u*L-o*(9.+L*.05),2.+b0);var D_:=Lapiz.v3(p+u*L+o*(9.+L*.05),2.+b0);var c:=Color(1.,.88,.5,al);var c2:=Color(1.,.8,.4,al*.6)
				e.tri(A_,B_,C_,c,c,c2,true);e.tri(B_,D_,C_,c,c2,c2,true);e.aro(p+u*L,2.+b0,12.+L*.03,3.,Color(1,.95,.7,al),true)
				if st==ACTUA:var Q:=_pl();var w:=Color(1.,.9,.6,.20);var w2:=Color(1.,.85,.5,.05);e.tri(Q,C_,D_,w,w2,w2,true);e.tri(Q,D_,C_,w,w2,w2,true)
func luces(L:Array)->void: ## la que da de verdad a la calle
	L.append([p,230.,230.,Color(.80,.84,1.),.62]);L.append([p+f*60.,120.,120.,Color(1,.84,.55),.55]);if hp>0. and st==ATUR:L.append([p+f*LIN,110.,110.,Color(1,.85,.5),.8])
	if at=="luz" and st==ACTUA:for a in(1 if fas<3 else 2):var u:=dir if a==0 else -dir;var R_:=largo(u);for i in range(1,6):L.append([p+u*R_*i/5.,34.+i*6.,34.+i*6.,Color(1,.9,.62),.9])
