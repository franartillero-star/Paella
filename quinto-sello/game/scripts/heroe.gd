class_name Heroe extends Ent
## Uno de los cinco. mod: 0 jugador de este movil, 1 amigo que sigue, 2 jugador del otro movil
enum{LIB,ATA,CAR,DON,ESQ,DOL,OBJ,ENS,GAN,CAI,MUE,FUE}
var h:="fran";var mod:=0;var f:=Vector2.DOWN;var est:=LIB;var k:=0;var b:=0;var pb:=0;var eje:=Vector2.ZERO;var hp:=6.;var nv:=8.;var combo:=0;var buf:=0;var inv:=0;var carga:=0;var paso:=0.;var cd:=0;var dat:Dictionary;var ens:="";var gan:=Vector2.ZERO;var seg:=Vector2.ZERO;var rast:=[];var ix:=0;var gol:={};var cont:=0;var sobre:=false;var para:=0;var corre:=false;var agua:=false;var aire:=0;var emp:=0;var susto:=0;var fuera:=0;var nom:="";var fr:=0;var fl:=false;var fila:=0;var ulp:=Vector2.ZERO;var hielo:=0;var rev:=0.;var red_f:=0;var lento:=0;var tq:=0;var vel_:=Vector2.ZERO;var pd:=0.;var perf:=0;var bufe:=0;var psu:=0.;var pie:=0;var pat:=false
func _init(quien:="fran",m:=0)->void:pon(quien);mod=m;hw=5;hh=7
const AN:={"idl":[0,4],"and":[4,8],"cor":[12,8],"a1":[20,6],"a2":[26,6],"a3":[32,7],"car":[39,2],"maz":[41,5],"emb":[46,4],"esq":[50,6],"dol":[56,2],"gua":[58,2],"emp":[60,4],"obj":[64,3],"ens":[67,3],"cai":[70,3],"sus":[73,2],"nad":[75,4]}
func pon(q:String)->void:h=q;dat=Dat.H[q]
func e()->Dictionary:return M.est
func eq(s:String)->int:return int(M.est.eq.get(s,0))
func vel()->float:return dat.vel*(1.12 if M.est.inv.has("botas") else 1.)
func ata()->float:return Dat.ESP[eq("esp")]*dat.atk*(1.25 if eq("anillo")==1 else 1.)*(1.15 if M.est.inv.has("guantes") else 1.)*(2. if cont>0 else 1.)
func pul(q:int)->bool:return b&q!=0 and pb&q==0
func vmax()->float:return float(M.est.vmax)
func nmax()->float:return float(M.est.nmax)
func modo()->int:return AND|(NADA if M.est.inv.has("flotador") and M.map.ciudad else 0)
func caido()->bool:return est==CAI or est==MUE
func upd()->void:
	n+=1;tq+=1
	if mod==1:_sigue();return
	if mod==2:_red();return
	if inv>0:inv-=1
	if perf>0:perf-=1
	if bufe>0:bufe-=1
	if cd>0:cd-=1
	if cont>0:cont-=1
	if susto>0:susto-=1
	if lento>0:lento-=1
	if est!=CAI and est!=MUE:
		if n%70==0 and est!=DON:nv=minf(nmax(),nv+(1. if eq("anillo")!=3 else 2.))
		if eq("anillo")==2 and n%540==0:hp=minf(vmax(),hp+1.)
	if eje.length()>.2 and est in[LIB,CAR]:f=eje.normalized() if est==LIB else f
	k+=1
	if est!=LIB and est!=CAR:vel_=vel_.move_toward(Vector2.ZERO,.35)
	match est:
		LIB:_libre()
		ATA:_ataca()
		CAR:_carga()
		DON:_don()
		ESQ:
			if k<12:mueve(f*lerpf(6.2,2.6,k/12.),modo(),true)
			if k==1:M.fx("polvo",p)
			if pul(G.ATQ):buf=1
			if k>15:_a(LIB);vel_=f*1.6
		DOL:
			mueve(v,modo());v*=.82
			if k>11:_a(LIB)
		OBJ:if k>16:_a(LIB)
		ENS:if k>62:_a(LIB)
		GAN: ## arrastrado por la cana
			var d:=gan-p
			if d.length()<7. or k>90:p=gan;_a(LIB);son("cae")
			else:p+=d.normalized()*6.5
		CAI:_caido()
		FUE:
			if k>34:p=seg;_a(LIB);inv=70
	z=maxf(0.,z)
	_suelo();_pisa();pb=b
	var av:=p.distance_to(ulp)
	if av>.05 and av<40.:
		pd+=av;paso+=av
		if paso>(26. if corre else 19.) and est==LIB and z<=0. and not pat:
			paso=0.;Snd.paso(self)
			if corre:M.fx("polvo",p+Vector2(randf_range(-3,3),0))
	elif av<=.05 and est==LIB:pd=0.
	ulp=p;_rastro()
func _rastro()->void: ## camino que siguen los amigos
	if rast.is_empty() or rast[0][0].distance_to(p)>3.:
		rast.push_front([p,f]);if rast.size()>64:rast.pop_back()
func _a(q:int)->void:est=q;k=0;gol={};sobre=false
## si aprietas hacia arriba con una puerta a medio cuerpo, te lleva al centro en vez de resbalar por la esquina
func _puerta()->void:
	if eje.y>-.5 or absf(eje.x)>.5:return
	for e in[-1.,1.]:
		var q=M.map.oc.get(Mapa.ce(p+Vector2(e*(hw+3.),-15.)))
		if q==null or not q.t in["entrada","casa"]:continue
		if p.x<q.c.x*16.-3. or p.x>(q.c.x+q.a)*16.+3.:continue ## solo si vas hacia ella, no si pasas al lado
		var x0:float=q.c.x*16.+hw+1.;var x1:float=(q.c.x+q.a)*16.-hw-1.;var t:=clampf(p.x,x0,x1)-p.x
		if absf(t)<.05:return
		var u:=clampf(t,-1.6,1.6)
		if signf(vel_.x)!=signf(t):vel_.x=0.
		if cabe(p+Vector2(u,0),modo()):p.x+=u
		return
func _suelo()->void:
	var c:=Mapa.ce(p-Vector2(0,3));var q:=M.map.c(c.x,c.y);agua=q in[2,3] and est!=GAN;var ice:=M.hielo.has(c)
	if q==0 and est in[LIB,ATA,CAR,OBJ] and M.map.oc.get(c)==null and not ice:seg=p if M.map.te(c.x,c.y)!=19 else seg
	if est in[GAN,FUE,MUE,CAI] or ice:return
	if q==4 or q==5 or(q in[2,3] and not modo()&NADA):
		if est==DON and h=="joserra":return
		if est==ESQ and k<12:return
		cae(q!=4)
func cae(ag:bool)->void:
	_a(FUE);son("chapuzon" if ag else "caida");M.fx("gota" if ag else "aro",p);hp-=1.;M.nota("caida",self);_rev()
func _rev()->void:
	if hp<=0.:hp=0.;_a(CAI);M.cae_heroe(self)
func _pisa()->void:pass
func _libre()->void:
	if M.quieto():return
	if pat and(pul(G.ATQ) or pul(G.ESQ) or pul(G.DON) or pul(G.OBJ)):
		if not(pul(G.ATQ) and M.accion(self)):baja()
		return
	if cd<=0 and(pul(G.ESQ) or bufe>0):bufe=0;_a(ESQ);cd=24;inv=maxi(inv,13);son("esquiva",-5.);return
	if pul(G.ATQ) or buf>0:
		buf=0
		if pul(G.ATQ) and M.accion(self):return
		if eq("esp")>0:_a(ATA);combo=0;_tajo();return
	if pul(G.DON) and _ini_don():return
	if pul(G.OBJ) and M.usa(self):return
	if pul(G.REL):M.relevo(1);return
	if pul(G.ANT):M.relevo(-1);return
	if pul(G.SIG):M.sig_obj();return
	corre=b&G.ESQ!=0 and eje.length()>.6 or bool(G.cfg.cor) and eje.length()>.93 and k>26 and M.cerca(p,120.)==null
	if pat:_patin();return
	var s:=vel()*1.26*(1.52 if corre else 1.)*(.62 if agua else 1.)*(.5 if lento>0 else 1.)/60.;var hie:=hielo>0 and M.hielo.has(Mapa.ce(p-Vector2(0,3)));var q:=eje*s
	vel_=vel_.move_toward(q,(.30 if q.length()>=vel_.length() else .42)*(1. if not hie else .2));if eje==Vector2.ZERO and vel_.length()<.12:vel_=Vector2.ZERO
	if vel_!=Vector2.ZERO:
		var o=M.map.oc.get(Mapa.ce(p+(Vector2(signf(eje.x),0) if absf(eje.x)>absf(eje.y) else Vector2(0,signf(eje.y)))*12.+Vector2(0,-3)));_puerta();var ch:=mueve(vel_,modo(),o==null or not o.t in["bloque","bloqueg","puerta","entrada","casa"])
		if ch.x!=0.:vel_.x*=.3
		if ch.y!=0.:vel_.y*=.3
		if ch!=Vector2.ZERO and eje.length()>.3:
			emp+=1
			if emp>19:emp=0;M.empuja(self,Vector2i(int(ch.x),0) if absf(eje.x)>absf(eje.y) else Vector2i(0,int(ch.y)))
		else:emp=0
	else:emp=0
func _patin()->void: ## en patinete: rapido, con inercia y sin pegar
	var q:=eje*(vel()*.012+3.1);vel_=vel_.move_toward(q,.085 if eje!=Vector2.ZERO else .06);corre=false
	if vel_.length()>.2:
		f=vel_.normalized();var ch:=mueve(vel_,AND,true)
		if ch!=Vector2.ZERO:
			if vel_.length()>2.6:M.sacude(3.);son("golpe3",-6.);M.fx("chispa",p+ch*7+Vector2(0,-8));G.vib(30)
			if ch.x!=0.:vel_.x*=-.25
			if ch.y!=0.:vel_.y*=-.25
		if n%9==0 and vel_.length()>2.2:M.fx("polvo",p-f*8)
	if agua or not M.map.ciudad:baja()
func baja()->void:
	if pat:pat=false;son("salto",-10.);M.fx("polvo",p)
func _tajo()->void:son("tajo%d"%(1+combo%3),-4.);M.voz(h,"ata",.28 if combo<2 else .7);gol={};M.tajo(self)
func alcance()->float:return 31.+eq("esp")*1.6+(6. if combo==2 else 0.)
func _ataca()->void: ## amago, golpe y recuperacion; se corta con una esquiva
	var T:int=dat.t
	if k<T*.62:mueve(f*([1.5,1.5,2.7][combo] if k>=2 and k<6 else .25),modo(),true)
	if k>=2 and k<=int(T*.7):M.pega(self,p+Vector2(0,-8),alcance(),1.25 if combo<2 else 1.7,ata()*[1.,1.05,1.9][combo]*(1.6 if perf>0 else 1.),"tajo" if combo<2 else "remate",2.6 if combo<2 else 7.5)
	if pul(G.ATQ) and k>3:buf=1
	if pul(G.ESQ):bufe=8
	if bufe>0 and k>T*.45 and cd<=0:
		if eje.length()>.2:f=eje.normalized()
		buf=0;_a(LIB);return
	if k>=T+(4 if combo==2 else 0):
		if buf and combo<2:
			buf=0;combo+=1;if eje.length()>.2:f=eje.normalized()
			k=0;_tajo()
		elif b&G.ATQ and combo==0:_a(CAR)
		else:buf=0;_a(LIB)
func _carga()->void:
	mueve(eje*vel()*.55/60.,modo(),true);var L:=26 if eq("anillo")==5 else 40
	if k==L:son("cargado");M.fx("aro",p+Vector2(0,-13));G.vib(18)
	if not b&G.ATQ:
		if k>=L and nv>=1.:nv-=1.;_a(DON);aire=1;son("giro");M.voz(h,"car",1.)
		else:_a(LIB)
## ------------------------------------------------------------ dones
func _ini_don()->bool:
	aire=0;var c:=1. if h!="fran" else 1.5
	if nv<c:son("no");M.hud.tiembla=12;return false
	if h!="nacho" and h!="joaquin":nv-=c
	_a(DON);para=0;son({fran="alza",jose="embiste",joserra="esquiva",nacho="escudo",joaquin="esprint"}[h]);M.voz(h,"don",.6)
	if h=="joserra":inv=maxi(inv,30)
	return true
func _don()->void:
	if aire==1: ## golpe cargado: remolino
		inv=maxi(inv,2);M.pega(self,p+Vector2(0,-7),40.+eq("esp")*2,7.,ata()*2.2,"giro",7.)
		if k==1 or k==11:M.anillo_(self)
		if k>22:_a(LIB)
		return
	match h:
		"fran":
			z=sin(minf(1.,k/14.)*PI)*13.
			if k<13:mueve(eje*1.1,modo(),true)
			if k==14:M.sacude(7.);son("mazazo");M.fx("boom",p+f*17+Vector2(0,-4));M.fx("polvo2",p+f*17);G.vib(40);M.pega(self,p+f*17+Vector2(0,-4),34.,7.,ata()*2.3,"mazazo",8.);M.rompe(p+f*17+Vector2(0,-4),30.,"mazazo")
			if k>26:_a(LIB)
		"jose":
			inv=maxi(inv,2)
			if k<26:
				var ch:=mueve(f*3.4,modo(),true);M.pega(self,p+Vector2(0,-6),20.,7.,ata()*1.3,"empujon",10.)
				if k%4==0:M.fx("humo",p)
				if ch!=Vector2.ZERO:M.empuja(self,Vector2i(int(ch.x),0) if absf(f.x)>absf(f.y) else Vector2i(0,int(ch.y)));M.sacude(3.);son("golpe3");k=26
			if k>34:_a(LIB)
		"joserra":
			var ab:=M.hueco(p-Vector2(0,3))
			if ab:sobre=true
			if k<27:mueve(f*3.2,modo()|SALTO)
			if (sobre and not ab and cabe(p,AND)) or k>=27:_a(LIB);inv=maxi(inv,6)
		"nacho":
			if eje.length()>.2:f=eje.normalized()
			mueve(eje*vel()*.5/60.,modo(),true);para+=1
			if para%46==0:nv-=1.
			if not b&G.DON or nv<=0.:_a(LIB);cd=6
		"joaquin":
			if eje.length()>.2:f=eje.normalized()
			mueve(f*4.5,modo(),true);inv=maxi(inv,1);M.pega(self,p+Vector2(0,-6),16.,7.,ata()*.6,"esprint",4.);para+=1
			if para%3==0:M.fx("polvo",p)
			if para%26==0:nv-=1.
			if (not b&G.DON and k>8) or nv<=0.:_a(LIB)
func parando(desde:Vector2)->int: ## 0 no, 1 bloqueo, 2 parada perfecta
	if est==DON and h=="nacho" and aire==0:return 2 if para<11 else 1
	if est==LIB and eq("esc")>0 and eje.length()<.9 and ang(f,desde-p)<.9:return 1 if not corre else 0
	return 0
## ------------------------------------------------------------ dano
func dano(d:float,desde:Vector2,tipo:="")->bool:
	if mod!=0 or M.quieto() or est in[GAN,FUE,CAI,MUE,ENS]:return false
	if est==DON and h=="joserra" and aire==0 and cont<=0:cont=110;M.fx("aro",p+Vector2(0,-10));son("contra");M.cong=5;M.texto("¡CONTRA!",p+Vector2(0,-42),Color("80ffb0"));return false
	if est==ESQ and k<12 and perf<=0 and tipo!="suelo":
		perf=110;nv=minf(nmax(),nv+1.);M.texto("¡POR LOS PELOS!",p+Vector2(0,-42),Color("9cf0ff"));son("contra",-4.);M.fx("aro",p+Vector2(0,-13));G.vib(25)
		if M.solo():M.lento_=42
		return false
	if inv>0:return false
	baja();var pa:=parando(desde) if tipo!="suelo" else 0
	if pa>0:
		son("para");M.fx("chispa",p+(desde-p).normalized()*10+Vector2(0,-9));v=(p-desde).normalized()*1.6;inv=10
		if pa==2:nv=minf(nmax(),nv+1.);M.cong=4;M.texto("¡PERFECTO!",p+Vector2(0,-42),Color("ffe080"))
		return false
	d*=dat.def*[1.,.85,.7,.55][eq("ropa")]*(.85 if eq("anillo")==6 else 1.)*[.6,1.,1.35][int(G.cfg.dif)]
	hp-=maxf(.5,snappedf(d,.5));inv=78;v=(p-desde).normalized()*3.6;_a(DOL);M.cong=6;M.sacude(4.);M.vis.rojo=1.;son("dolor");M.voz(h,"dol",.8);G.vib(60);M.fx("chispa",p+Vector2(0,-14),Color(1,.5,.45));M.nota("dolor",self);_rev();return true
func cura(q:float)->void:hp=minf(vmax(),hp+q)
func _caido()->void:
	if M.solo():
		if k==70:M.derrota()
	elif rev>=1.:rev=0.;hp=ceilf(vmax()*.4);_a(LIB);inv=120;son("levanta")
## ------------------------------------------------------------ amigos que siguen
func _sigue()->void:
	var J:=M.yo
	if J==null:return
	if susto>0:susto-=1
	var ant:=p;var pe:Bicho=null
	if ix==0 and M.otro==null and est in[LIB,ATA] and not M.quieto() and J.est!=ENS:pe=M.cerca(J.p,76.)
	if est==ATA:
		k+=1
		if k==5 and pe:M.golpea(pe,ata()*.45,(pe.p-p).normalized()*3.,"amigo",self)
		if k>16:est=LIB;cd=34
	elif pe and p.distance_to(J.p)<110.:
		if cd>0:cd-=1
		var d:=pe.p-p
		if d.length()<22.:
			if cd<=0:f=d.normalized();est=ATA;k=0;combo=n%3;M.tajo(self);son("tajo1",-12.)
		else:f=d.normalized();mueve(f*vel()*1.05/60.,AND,true)
	else:
		var i:=5+ix*5
		if i>=J.rast.size():i=J.rast.size()-1 if p.distance_to(J.p)>44. else -1
		if i>=0:
			var q:Vector2=J.rast[i][0];var d:=q-p
			if d.length()>130.:p=q
			elif d.length()>1.:
				p+=d.limit_length(maxf(2.6,d.length()*.12));f=d.normalized() if d.length()>2. else f
			elif J.eje==Vector2.ZERO and n%200==ix*40:f=(J.p-p).normalized()
		z=J.z if J.est==DON and J.h=="fran" else 0.
	var c:=Mapa.ce(p-Vector2(0,3));agua=M.map.c(c.x,c.y)in[2,3];var av:=p.distance_to(ant);if av<30.:pd+=av
	eje=(p-ant)*.8;corre=av>2.;ulp=ant;if av<.05:pd=0.
func _red()->void: ## el otro jugador: se acerca a la ultima posicion recibida
	var ant:=p;p=p.lerp(gan,.35) if p.distance_to(gan)<70. else gan;pd+=minf(8.,p.distance_to(ant))
	if inv>0:inv-=1
	var c:=Mapa.ce(p-Vector2(0,3));agua=M.map.c(c.x,c.y)in[2,3];_rastro()
## ------------------------------------------------------------ dibujo
func _an(a:String,i:int,bucle:=false)->int:var q:Array=AN[a];return q[0]+(posmod(i,q[1]) if bucle else clampi(i,0,q[1]-1))
func pose()->void: ## elige cuadro; andar y correr avanzan con lo recorrido, para que los pies no patinen
	var mo:=eje.length()>.12;var T0:int=dat.t
	match est:
		LIB:
			if pat:fr=_an("idl",0)
			elif agua:fr=_an("nad",int(n/9.),true)
			elif susto>0 and mod==1 and not mo:fr=_an("sus",int(n/7.),true)
			elif emp>5:fr=_an("emp",int(n/8.),true)
			elif pd>.3 and(mo or vel_.length()>.3):fr=_an("cor",int(pd/7.4),true) if corre else _an("and",int(pd/4.9),true)
			else:fr=_an("idl",int((n+ix*9)/15.),true)
		CAR:fr=_an("car",int(n/5.),true)
		ATA:var A:String=["a1","a2","a3"][combo];fr=_an(A,int(float(k)*AN[A][1]/(T0+(4 if combo==2 else 0))))
		DON:
			if aire==1:fr=AN["a1"][0]+3
			else:
				match h:
					"fran":fr=_an("maz",0 if k<5 else(1 if k<11 else(2 if k<14 else(3 if k<20 else 4))))
					"jose":fr=_an("emb",int(k/4.),true)
					"joserra":fr=_an("esq",int(k/3.),true)
					"nacho":fr=_an("gua",int(n/12.),true)
					"joaquin":fr=_an("cor",int(pd/9.),true)
		ESQ:fr=_an("esq",int(k*6/15.))
		DOL,GAN,FUE:fr=_an("dol",0 if k<5 else 1)
		OBJ:fr=_an("obj",int(k/5.))
		ENS:fr=_an("ens",int(k/6.))
		CAI,MUE:fr=_an("cai",int(k/7.))
var est_:=[]
func dib(e:Lapiz)->void:
	pose();var giz:=aire==1 and est==DON or h=="joserra" and est==DON
	if est==FUE:
		if k<18:var s:=1.-k/18.;e.fig("p_"+h,p,-k*.9,yaw+k*.12,fr,fr,1.,Color(s,s,s),Vector4.ZERO,1.,maxf(.05,s))
		return
	if inv>14 and est!=DON and est!=ESQ and n%6<3 and mod!=1:return
	if giz:yaw+=.55
	else:gira(f,.5 if est in[ATA,DON,ESQ] else .28)
	var m:=Color.WHITE;var de:=Vector4.ZERO;var H:=e.alto("p_"+h)+z;var zz:=z
	if est==DOL and k<6:de=Vector4(1,.25,.2,.75)
	if est==CAR and k>38 and n%8<4:de=Vector4(1,.85,.4,.45)
	if(cont>0 or perf>0) and n%10<5:de=Vector4(.3,1.,.85,.4)
	cuad(fr,.62 if est in[ATA,DON,ESQ] else .34)
	if est==ESQ or est==DON and h in["joaquin","jose","joserra"] and aire==0: ## estela
		est_.push_front([p,z,fr,yaw]);if est_.size()>9:est_.pop_back()
	elif est_.size()>0:est_.pop_back()
	var co:Color=dat.col.lightened(.2)
	for i in range(est_.size()-1,1,-3):var a:Array=est_[i];e.fig("p_"+h,a[0],a[1],a[3],a[2],a[2],1.,Color.WHITE,Vector4(co.r,co.g,co.b,.9),.55*(1.-i/10.))
	if not agua:e.sombra(p,7.,.45*(1.-minf(1.,z/50.)))
	if pat:e.obj("patin",p,0.,yaw,Color.WHITE,1.25);zz+=5.
	if agua and not pat:
		zz=-13.+sin(n*.09)*1.2;e.aro(p,1.2,8.+2.*sin(n*.07),1.3,Color(.85,.97,1.,.55));e.aro(p,1.2,12.+fposmod(n*.08,6.),1.,Color(.85,.97,1.,.30))
		if M.est.inv.has("flotador") and est!=GAN:e.obj("i_flotador",p,4.+sin(n*.09)*1.2,yaw)
	var fx_:=fa_;var fy:=fb_;var mk:=mz_
	if est==LIB and not agua and not pat and(fr>=4 and fr<20) and emp<=5:
		var A:="cor" if corre else "and";var fq:=pd/(7.4 if corre else 4.9);fx_=_an(A,int(fq),true);fy=_an(A,int(fq)+1,true);mk=fposmod(fq,1.)
	e.fig("p_"+h,p,zz,yaw,fx_,fy,mk,m,de)
	var w0:=fx_>=20 and fx_<46;var w1:=fy>=20 and fy<46
	if eq("esp")>0 and w1:e.fig("w_%s%d"%[h,clampi(eq("esp"),1,4)],p,zz,yaw,(fx_ if w0 else fy)-20,fy-20,mk,Color(1.15,1.12,1.1),de)
	if est==DON and h=="nacho" and aire==0:
		var r:=20.+sin(n*.3);var g:=f.angle();e.aro(p,2.,r,2.,Color(1,.85,.4,.45),true)
		for j in 3:e.aro(p,7.+j*9.,r+1.,2.4,Color(1,.92,.6,.9-.2*j),true,g-.95,g+.95,16)
		for j in 7:var an:=g-.95+j*.317;e.cinta(Lapiz.v3(p+Vector2.from_angle(an)*(r+1.),3.),Lapiz.v3(p+Vector2.from_angle(an)*(r+1.),27.),1.1,Color(1,.9,.5,.55),true)
	if est==CAR and k>6:var L:=26. if eq("anillo")==5 else 40.;e.aro(p,2.,17.,2.2,Color(1,.9,.5,.9) if k<L else Color(.7,1,1),true,-PI/2,-PI/2+TAU*clampf(k/L,0,1),30);if k>=L:e.halo(p,20.,24.,Color(1,.9,.5,.5))
	if est==ENS and ens!="":e.obj(("i_" if M3.hay("i_"+ens) else "o_")+ens,p,H+8.+minf(k,8)*.4,n*.05,Color.WHITE,1.1);e.halo(p,H+8.,30.,Color(1,.85,.5,.5))
	if susto>0 and mod==1 and susto%30>12:e.obj("o_susto",p,H+6.,e.w.giro)
	if est==CAI and not M.solo():
		e.barra(p,26.,28.,rev,Color("60ffa0"));e.txt("¡LEVÁNTAME!",p,34.,Color("ffd060"))
	if nom!="":e.txt(nom,p,H+6.,dat.col.lightened(.4))
