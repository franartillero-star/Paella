class_name Heroe extends Ent
## Uno de los cinco. mod: 0 jugador de este movil, 1 amigo que sigue, 2 jugador del otro movil
enum{LIB,ATA,CAR,DON,ESQ,DOL,OBJ,ENS,GAN,CAI,MUE,FUE,SUB,SAL} ## SUB trepa, SAL salta entre azoteas
var h:="fran";var mod:=0;var pid:=0;var lejos:=false;var f:=Vector2.DOWN;var est:=LIB;var k:=0;var b:=0;var pb:=0;var eje:=Vector2.ZERO;var hp:=6.;var nv:=8.;var combo:=0;var buf:=0;var inv:=0;var carga:=0;var paso:=0.;var cd:=0;var dat:Dictionary;var ens:="";var gan:=Vector2.ZERO;var seg:=Vector2.ZERO;var rast:=[];var ix:=0;var gol:={};var cont:=0;var sobre:=false;var para:=0;var corre:=false;var agua:=false;var aire:=0;var emp:=0;var empd:=Vector2i.ZERO;var susto:=0;var fuera:=0;var nom:="";var fr:=0;var fl:=false;var fila:=0;var ulp:=Vector2.ZERO;var hielo:=0;var rev:=0.;var red_f:=0;var lento:=0;var tq:=0;var vel_:=Vector2.ZERO;var pd:=0.;var perf:=0;var bufe:=0;var psu:=0.;var pie:=0;var pat:=false
var apu:=false;var man:=false;var tap_:=0;var cdf:=0;var dis:=99;var fue_:=0;var des:=0;var lar_:="esp";var sen:=false;var reg:=0;var abu:=0;var fid:=-1;var sit:=Vector2.ZERO;var sitk:=0;var tra:=0;var atas:=0;var cob:=false;var mot:=0;var paq:=-1;var gas:=0.;var vira:=0.;var der:=0.;var bot_:=0. ## apunta, dispara, desenvaina, se sienta, rebusca, se aburre… y moto
func _init(quien:="fran",m:=0)->void:pon(quien);mod=m;hw=5;hh=7
func pon(q:String)->void:h=q;dat=Dat.H[q];var A0:=A;A=Anim.new().de("p_"+q);if A0:A.ph=A0.ph
func e()->Dictionary:return M.est
func eq(s:String)->int:return int(M.est.eq.get(s,0))
func vel()->float:return dat.vel*(1.12 if M.est.inv.has("botas") else 1.)
func ata()->float:return Dat.ESP[eq("esp")]*dat.atk*(2. if M.j.mas.mod("cris") else 1.)*(1.25 if eq("anillo")==1 else 1.)*(1.15 if M.est.inv.has("guantes") else 1.)*(2. if cont>0 else 1.)
func pul(q:int)->bool:return b&q!=0 and pb&q==0
func vmax()->float:return float(M.est.vmax)
func nmax()->float:return float(M.est.nmax)
func modo()->int:return AND|(NADA if M.est.inv.has("flotador") and M.map.ciudad else 0)
func caido()->bool:return est==CAI or est==MUE
func upd()->void:
	n+=1;tq+=1;dis+=1
	if mod==0 and b&G.ATQ and b&G.DON and M.dos>=1.:b|=G.DUO
	if des>0:des-=1
	if mod==1:_sigue();_cuerpo();return
	if mod==2:_red();_cuerpo();return
	if cdf>0:cdf-=1
	if inv>0:inv-=1
	if perf>0:perf-=1
	if sor>0:sor-=1
	if bufd>0:bufd-=1
	if bufe>0:bufe-=1
	if bufo>0:bufo-=1
	if cd>0:cd-=1
	if cont>0:cont-=1
	if cta>0:cta-=1
	if pcd>0:pcd-=1
	if susto>0:susto-=1
	if lento>0:lento-=1
	if est!=CAI and est!=MUE:
		if n%70==0 and est!=DON:nv=minf(nmax(),nv+(1. if eq("anillo")!=3 else 2.))
		if eq("anillo")==2 and n%540==0:hp=minf(vmax(),hp+1.)
	_mira()
	if eje.length()>.2 and est==LIB and not apu and not sen:f=eje.normalized()
	if cgk>0:
		cgk-=1
		if cg==null or cg.hp<=0. or not M.E.has(cg.id):cgk=0;cg=null
		elif pul(G.ATQ) and est in[LIB,ESQ,ATA,DON]:_devuelve()
	k+=1
	if est!=LIB and est!=CAR and est!=ATA:vel_=vel_.move_toward(Vector2.ZERO,.35)
	if est!=LIB:sen=false;reg=0
	if tej>0. and not est in[SUB,SAL]:_arriba()
	match est:
		SUB,SAL:_cruza()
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
	if tej<=0. and not est in[SUB,SAL]:_suelo()
	_pisa();pb=b
	var av:=p.distance_to(ulp)
	if av>.05 and av<40.:
		pd+=av;paso+=av
		if paso>(26. if corre else 19.) and est==LIB and z<=0. and not pat:
			paso=0.;Snd.paso(self)
			if corre:M.fx("polvo",p+Vector2(randf_range(-3,3),0))
	elif av<=.05 and est==LIB:pd=0.
	_cuerpo();_rastro()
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
	var moj_:=agua;var c:=Mapa.ce(p-Vector2(0,3));var q:=M.map.c(c.x,c.y);agua=q in[2,3] and est!=GAN;if moj_ and not agua and self==M.yo and M.map.ciudad:M.j.charla.tras("tras_bano",80)
	var ice:=M.hielo.has(c)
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
	if M.jue and M.jue.boton(self):b&=~(G.ATQ|G.DON|G.OBJ|G.REL|G.ANT|G.SIG|(G.ESQ if pat else 0))
	if pat and(pul(G.ATQ) or pul(G.ESQ) or pul(G.DON) or pul(G.OBJ)):
		if not(pul(G.ATQ) and M.accion(self)):baja()
		return
	if tej>0. and pul(G.ESQ) and M.azo.salta(self,true):return
	if cd<=0 and(pul(G.ESQ) or bufe>0):bufe=0;_a(ESQ);cd=24;inv=maxi(inv,13);son("esquiva",-5.);return
	if (pul(G.DUO) or bufd>0) and M.duo_ya():bufd=0;return
	if pul(G.ATQ) or buf>0:
		buf=0
		if pul(G.ATQ) and M.accion(self):return
		if eq("esp")>0:_a(ATA);combo=0;_tajo();return
	if (pul(G.DON) or bufo>0) and _ini_don():bufo=0;return
	bufo=0
	if _dispara():return
	if pul(G.REL):M.relevo(1);return
	if pul(G.ANT):M.relevo(-1);return
	if pul(G.SIG):M.sig_obj();return
	corre=not apu and(b&G.ESQ!=0 and eje.length()>.6 or bool(G.cfg.cor) and eje.length()>.93 and k>26 and M.cerca(p,120.)==null)
	if pat:
		if mot>0:_moto()
		else:_patin()
		return
	if sen:
		if eje.length()>.3:sen=false
		else:vel_=Vector2.ZERO;return
	if reg>0:reg-=1;vel_=Vector2.ZERO;_rebusca();return
	var s:=vel()*1.26*(1.52 if corre else 1.)*(.62 if agua else 1.)*(.5 if lento>0 else 1.)*(.60 if apu else 1.)/60.;var hie:=hielo>0 and M.hielo.has(Mapa.ce(p-Vector2(0,3)));var q:=eje*s
	if ras and not apu:q*=.9
	vel_=vel_.move_toward(q,(.20 if q.length()>=vel_.length() else .26)*(1. if not hie else .2));if eje==Vector2.ZERO and vel_.length()<.10:vel_=Vector2.ZERO
	if vel_!=Vector2.ZERO:
		var o=M.map.oc.get(Mapa.ce(p+(Vector2(signf(eje.x),0) if absf(eje.x)>absf(eje.y) else Vector2(0,signf(eje.y)))*12.+Vector2(0,-3)));_puerta();var ch:=mueve(vel_,modo(),o==null or not o.t in["bloque","bloqueg","puerta","entrada","casa"])
		if ch.x!=0.:vel_.x*=.3
		if ch.y!=0.:vel_.y*=.3
		if tej>0.: ## arriba no se empuja nada: si se aprieta contra el borde, se salta al tejado de enfrente
			if ch!=Vector2.ZERO and eje.length()>.7:
				M.azo.bor+=2 if corre else 1
				if M.azo.bor>12:M.azo.bor=0;M.azo.salta(self,false)
			else:M.azo.bor=0
		elif ch!=Vector2.ZERO and eje.length()>.3:
			var D_:=Vector2i(int(ch.x),0) if absf(eje.x)>absf(eje.y) else Vector2i(0,int(ch.y)) ## solo cuenta apretar de frente y siempre hacia el mismo lado
			if D_!=empd or D_==Vector2i.ZERO or eje.normalized().dot(Vector2(D_))<.86 or apu:emp=0
			empd=D_;emp+=1
			if emp>21:emp=0;M.empuja(self,D_)
		else:emp=0
	else:emp=0
func _patin()->void: ## en patinete: rapido, con inercia y sin pegar
	A.ti.x*=.8
	var q:=eje*(vel()*.012+3.1);vel_=vel_.move_toward(q,.085 if eje!=Vector2.ZERO else .06);corre=false
	if vel_.length()>.2:
		f=vel_.normalized();var ch:=mueve(vel_,AND,true)
		if ch!=Vector2.ZERO:
			if vel_.length()>2.6:M.sacude(3.);son("golpe3",-6.);M.rom.golpe(p+f*10.+Vector2(0,-4),10.,"choque");M.fx("chispa",p+ch*7+Vector2(0,-8));G.vib(30)
			if ch.x!=0.:vel_.x*=-.25
			if ch.y!=0.:vel_.y*=-.25
		if n%9==0 and vel_.length()>2.2:M.fx("polvo",p-f*8)
	if agua or not M.map.ciudad:baja()
## ------------------------------------------------------------ apuntar en redondo y disparar
const REG:=46
func _mira()->void:
	apu=false;fue_=0
	if G.tapo>0:G.tapo-=1;b|=G.OBJ
	if mod!=0 or not est in[LIB,OBJ] or pat or agua or sen or M.quieto():G.tsol=0;return
	var q:=G.mira()
	if G.tsol>0:G.tsol-=1;q=G.tdir;fue_=1
	if not M.est.obj in G.TIRO or q.length()<.2:fue_=0;return
	apu=true;var d:=M.vis.a_mundo(q).normalized() if G.bot==null else q.normalized();d=M.apunta(self,d,.13);f=f.slerp(d,.45).normalized() if f.dot(d)>-.95 else d
	if q.length()>.86 or fue_:fue_=1
	if fue_ and f.angle_to(d)<.2:f=d
	des=maxi(des,120);lar_="gun" if M.est.obj in["escopeta","garbancera"] else "esp"
func _dispara()->bool: ## con la mira, al borde; con un toque, al de delante
	var o:String=M.est.obj;var ar:=o in["escopeta","garbancera"]
	if apu and fue_ and cdf<=0:
		if ar:return _tiro(o)
		cdf=26;return M.usa(self)
	if ar and(pul(G.OBJ) or b&G.OBJ and o=="garbancera" and lar_=="gun"):
		if cdf>0:return false
		if not apu:
			var x:=_blanco()
			if x:f=(x.p-p).normalized()
		return _tiro(o)
	if pul(G.OBJ) and not ar and M.usa(self):return true
	return false
func _blanco()->Bicho: ## el mejor al que tirarle sin apuntar: cerca y de cara
	var o:Bicho=null;var m:=1e9
	for x in M.E.values():
		if x.hp<=0. or x.intocable() or x.p.distance_to(p)>185. or not M.a_tiro(p,x.p):continue
		var L:float=x.p.distance_to(p)*(1.+.45*absf(f.angle_to(x.p-p)));if L<m:m=L;o=x
	return o
func _tiro(o:String)->bool:
	if agua or pat:son("no",-8.);cdf=20;return false
	if int(M.est.mun)<=0:son("clic",-3.);cdf=34;M.hud.aviso("Sin corchos. Rebusca en los contenedores.");return false
	dis=0;des=230;lar_="gun";yaw=lerp_angle(yaw,atan2(f.x,f.y)-A.ti.x,.5)
	if o=="escopeta":cdf=44;vel_-=f*2.1;golpea_cuerpo(-f*.085);M.est.mun=int(M.est.mun)-1
	else:
		cdf=6;vel_-=f*.35;golpea_cuerpo(-f*.022);rafa+=1
		if rafa%4==0:M.est.mun=int(M.est.mun)-1
	M.dispara(self,o,f);return false ## sin soltar el paso: se tira andando
var rafa:=0
func boca()->Vector2:return p+f*17.+f.orthogonal()*2.5
func _mirilla(e:Lapiz)->void: ## donde va a dar
	var o:String=M.est.obj;var L:float={escopeta=96.,garbancera=190.,tirachinas=170.,chancla=120.,petardos=52.,cana_p=150.,farol=52.,levante=120.,poniente=64.}.get(o,120.);var l:=M.rayo_(p+f*8.,f,L);var u:=f.orthogonal();var co:=Color(1,.86,.45,.75)
	if o=="escopeta":
		for s in[-1.,1.]:
			var g:=f.rotated(s*.36);for i in range(2,8):e.cinta(Lapiz.v3(p+g*(i*13.),1.2),Lapiz.v3(p+g*(i*13.+7.),1.2),1.3,Color(co,.55-.06*i),true)
		e.aro(p,1.2,96.,1.6,Color(co,.5),true,f.angle()-.36,f.angle()+.36,14)
	else:for i in range(2,int(l/13.)):e.cinta(Lapiz.v3(p+f*(i*13.),1.2),Lapiz.v3(p+f*(i*13.+6.5),1.2),1.4,Color(co,.6),true)
	var q:=p+f*(l+8.);e.aro(q,1.4,5.5+sin(n*.2),1.5,co,true);e.cinta(Lapiz.v3(q-u*9.,1.4),Lapiz.v3(q-u*4.,1.4),1.5,co,true);e.cinta(Lapiz.v3(q+u*9.,1.4),Lapiz.v3(q+u*4.,1.4),1.5,co,true)
func _rebusca()->void: ## con las manos en la basura
	des=0
	if reg%11==0:son("coge" if reg%2 else "tac",-9.);M.fx("humito",p+f*9.+Vector2(randf_range(-4,4),-6))
	if reg==0:M.rebuscado(self)
## ------------------------------------------------------------ el Vespino
func _moto()->void: ## pesa, resbala y se tumba en las curvas
	corre=false;var q:=eje
	if q.length()>.15:
		var g:=angle_difference(der,atan2(q.x,q.y));var s:=clampf(absf(gas)*.55+.25,0.,1.);var fr:=absf(g)>2.3 and gas>1.2
		vira=lerpf(vira,clampf(g*1.5,-1.,1.)*s,.16);der+=vira*(.070 if gas<3.4 else .052);gas=move_toward(gas,0. if fr else(5.9 if M.est.fl.has("moto_r") else 5.3)*q.length()*(1.-minf(.55,absf(g)*.33)),.13 if fr else .062)
	else:gas=move_toward(gas,0.,.045);vira=lerpf(vira,0.,.12);der+=vira*.05*minf(1.,gas*.4)
	var d:=Vector2(sin(der),cos(der));var w:=d*gas;var dl:=(vel_-w).length();vel_=vel_.lerp(w,.15 if dl>.8 else .30);f=d
	if dl>1.05 and gas>1.6:
		if n%2==0:M.huella(p-d*9.,d)
		if n%9==0:M.fx("polvo",p-d*10.)
		if n%26==0:son("frena",-9.)
	var ch:=mueve(vel_,AND,true)
	if ch!=Vector2.ZERO:
		if vel_.length()>2.4:M.sacude(4.);son("golpe3",-4.);M.rom.golpe(p+d*11.+Vector2(0,-4),13.,"moto");M.fx("chispa",p+ch*9.+Vector2(0,-8));G.vib(35);bot_=3.
		gas*=-.22 if absf(ch.dot(d))>.6 else .7
		if ch.x!=0.:vel_.x*=-.2
		if ch.y!=0.:vel_.y*=-.2
	if gas>2.2:
		for x in M.E.values():
			if x.hp>0. and not x.intocable() and not x.jefe and x.p.distance_to(p+d*6.)<17. and not gol.has(x.id):gol[x.id]=1;M.golpea(x,ata()*1.4,d.rotated(randf_range(-.4,.4))*gas*1.9,"mazazo",self);gas*=.8;M.sacude(3.)
	if n%40==0:gol={}
	if n%maxi(5,int(13.-gas*1.6))==0:son("motor",-17.+gas*.9,.72+gas*.16,.02)
	bot_*=.85
	if agua or not M.map.ciudad:baja()
func monta(i:int)->void:
	var m:Array=M.motos[i];p=m[0];der=m[1];yaw=der;gas=0.;vel_=Vector2.ZERO;M.motos.remove_at(i);pat=true;mot=1;sen=false;son("esprint",-6.);son("motor",-8.,.8);var k_:=0
	if self==M.yo and M.j.charla:M.j.charla.pon("moto")
	for c in M.com:
		if M.otro!=null:break
		k_+=1;c.mot=2 if k_==1 else 1;c.gas=0.;c.der=der;c.pat=true
	M.hud.aviso("Vespino arrancado. Atacar o esquivar para bajarte.")
func _escolta(J:Heroe)->void:
	if mot==2:p=J.p-J.f*7.;f=J.f;yaw=J.yaw;vel_=J.vel_;der=J.der;vira=J.vira;gas=J.gas;return ## de paquete
	var o:Vector2=[Vector2(-17,24),Vector2(17,27),Vector2(-15,52),Vector2(18,55)][ix%4];var fj:=J.f;var q:=J.p-fj*o.y+fj.orthogonal()*o.x
	if not _paso_libre(q) and J.rast.size()>8:q=J.rast[mini(5+ix*5,J.rast.size()-1)][0]
	var d:=q-p;var D:=d.length()
	if D>230.:p=J.rast[mini(8+ix*5,J.rast.size()-1)][0] if J.rast.size()>0 else J.p;vel_=Vector2.ZERO;return
	var w:=d.normalized()*minf(6.2,D*.11) if D>5. else Vector2.ZERO;vel_=vel_.move_toward(w,.16);var a0:=p
	if mueve(vel_,AND,true)!=Vector2.ZERO:p+=vel_ if J.rast.size()>0 and p.distance_to(J.rast[0][0])<90. and a0.distance_to(p)<.2 else Vector2.ZERO
	gas=vel_.length()
	if gas>.5:
		var g:=angle_difference(der,atan2(vel_.x,vel_.y));der+=clampf(g*.2,-.09,.09);vira=lerpf(vira,clampf(g*2.,-1.,1.)*minf(1.,gas*.4),.12)
	else:der=lerp_angle(der,atan2(fj.x,fj.y),.04);vira=lerpf(vira,0.,.1)
	f=Vector2(sin(der),cos(der))
var mga:=0 ## golpe desde la moto
func _pose_moto(mv:Vector2)->void:
	sv=sv.lerp(mv.limit_length(8.),.3);muelle(-Vector2(sin(yaw),cos(yaw))*bot_*.02,.14,.7);mga=maxi(0,mga-1);A.arriba("a1" if mga>0 else "",(16-mga)/16.*A.lar("a1"),false,1.,3.);A.ti.y=lerpf(A.ti.y,clampf(vira*.7,-.6,.6),.1);A.ti.x=lerpf(A.ti.x,0.,.2)
	if mot>0:yaw=der;A.pon("mon",1. if mot==1 else 2.,false,8.);A.ti.z=lerpf(A.ti.z,-.10+gas*.03,.1)
	else:gira(f,.2);A.pon("emp" if false else "com",n/24.,true,8.);A.ti.z=lerpf(A.ti.z,clampf(sv.length()*.05,0.,.22),.1)
func _dib_moto(e:Lapiz)->void:
	var la:=-vira*.42;e.obj(M.vespino(),p,sin(n*.9)*.18*float(absf(gas)<.6),der,Color.WHITE,1.,-maxf(0.,bot_)*.05,la);e.sombra(p,11.,.42)
	if M.vis.noc>.2:var d:=Vector2(sin(der),cos(der));e.halo(p+d*13.,17.,16.,Color(1,.92,.7,M.vis.noc));e.halo(p-d*13.,11.,9.,Color(1,.15,.1,.8*M.vis.noc))
	if n%11==0 and absf(gas)>.3 and G.cfg.cal>0:M.fx("humito",p-Vector2(sin(der),cos(der))*14.)
func baja()->void:
	if not pat:return
	pat=false;son("salto",-10.);M.fx("polvo",p)
	if self==M.yo and M.map.ciudad and not agua and M.jue.on=="":M.j.charla.tras("tras_moto",100)
	if mot==0 or mod==2:mot=0;return
	var d:=Vector2(sin(der),cos(der))
	for h_ in[self]+(M.com if mod==0 else []):
		if h_.mot==1:M.motos.append([h_.p,h_.der])
		if h_.mot>0 and h_!=self:h_.pat=false;h_.mot=0;h_.sit=Vector2.ZERO
	mot=0;vel_=Vector2.ZERO
	for o in[d.orthogonal()*12.,-d.orthogonal()*12.,-d*16.]:if cabe(p+o,AND):p+=o;break
func _encara()->void: ## si hay alguien cerca y mas o menos delante, el golpe va hacia el
	if not bool(G.cfg.auto):return
	var o:Bicho=null;var m:=1e9
	for b_ in M.E.values():
		if b_.hp<=0. or b_.intocable():continue
		var d:Vector2=b_.p-p;var L:=d.length()-(16. if b_.jefe else 0.);if L>alcance()+22.:continue
		var g:=absf(f.angle_to(d));if g>1.5:continue
		if L*(1.+g)<m:m=L*(1.+g);o=b_
	if o:f=(o.p-p).normalized()
func _tajo()->void:_encara();des=230;lar_="esp";var g_:=go();son("tajo%d"%(1+combo%3),-4.,{fran=.82,jose=.70,joserra=1.10,nacho=.95,joaquin=1.28}[h]);M.voz(h,"ata",.28 if combo<lis().size()-1 else .7);gol={};M.tajo(self);if g_[9]=="escudazo":son("embiste",-10.,1.4)
func lis()->Array: ## sus golpes
	var m:Dictionary=M.est.get("mej",{});if li_.is_empty() or lih!=h+str(m.size()):li_=Dat.golpes(h,m);lih=h+str(m.size())
	return li_
var li_:=[];var lih:=""
func mej(k:String)->bool:return M.est.get("mej",{}).has(k)
func go()->Array:var L:=lis();return L[clampi(combo,0,L.size()-1)]
func alcance()->float:return 30.+eq("esp")*1.6+float(go()[5])
func _ataca()->void: ## amago, golpe y recuperacion; se corta con una esquiva
	var g_:=go();var T:int=g_[1];var ult_:=combo>=lis().size()-1;vel_=vel_.move_toward(eje*vel()*(.70 if T<16 else .45)/60.,.13);var em:=k>=int(g_[2])-1 and k<=int(g_[2])+4
	if h=="joserra" and combo==2 and k<9:inv=maxi(inv,3) ## se cuela por debajo
	if k<T*.62:
		mueve(f*(float(g_[4]) if em else .2)+vel_*(.8 if T<22 else .5),modo(),true)
		if h=="jose" and combo==1 and em and k%3==0:M.fx("polvo",p)
	else:mueve(vel_,modo(),true)
	if k>=int(g_[2]) and k<=int(g_[3]):M.pega(self,p+Vector2(0,-8),alcance(),float(g_[6]),ata()*float(g_[7])*(1.6 if perf>0 and cta<=0 else 1.)*(2. if sor>0 else 1.)*(2.6 if cta>0 else 1.),str(g_[9]),float(g_[8]))
	if h=="fran" and k==int(g_[2])+1 and combo>0:M.sacude(2.5 if combo<2 else 5.);M.fx("polvo2",p+f*22.);son("mazazo",-10.,1.25)
	if k==int(g_[3]) and sor>0 and gol.size()>1:sor=0
	if pul(G.ATQ) and k>3:buf=1
	if pul(G.ESQ):bufe=8
	if pul(G.DON) and not b&G.ATQ:bufo=20 ## pedido a media estocada: sale en cuanto acabe
	if pul(G.DUO):bufd=12
	if bufe>0 and k>T*.45 and cd<=0:
		if eje.length()>.2:f=eje.normalized()
		buf=0;_a(LIB);return
	if k>=T+(3 if ult_ else 0):
		if h=="joserra" and combo==2:f=-f if eje.length()<.2 else eje.normalized()
		if buf and not ult_:
			buf=0;combo+=1;if eje.length()>.2:f=eje.normalized()
			k=0;_tajo()
		elif b&G.ATQ and combo==0:_a(CAR)
		else:buf=0;_a(LIB)
var bufo:=0;var sor:=0;var bufd:=0 ## sor: golpe por sorpresa despues de esquivar
func lcar()->int:return 24 if eq("anillo")==5 else(30 if mej("g3") else 40)
func _carga()->void:
	des=230;lar_="esp";vel_=vel_.move_toward(eje*vel()*.62/60.,.14);mueve(vel_,modo(),true);if eje.length()>.3 and M.cerca(p,90.)==null:f=eje.normalized()
	var L:=lcar()
	if k==L:son("cargado");M.fx("aro",p+Vector2(0,-13));G.vib(18)
	if not b&G.ATQ:
		if k>=L and nv>=1.:
			nv-=1.;_a(DON);aire=1;cad_=[];son({fran="giro",jose="alza",joserra="esquiva",nacho="lanza",joaquin="esprint"}[h]);M.voz(h,"car",1.);M.texto(Dat.CARG[h]+"!",p+Vector2(0,-46),dat.col.lightened(.45));M.difunde_car(self)
		else:_a(LIB)
## ------------------------------------------------------------ dones
func _ini_don()->bool:
	aire=0;var c:=1. if h!="fran" else 1.5
	if nv<c:son("no");M.hud.tiembla=12;return false
	if h!="nacho" and h!="joaquin":nv-=c
	_a(DON);para=0;son({fran="alza",jose="embiste",joserra="esquiva",nacho="escudo",joaquin="esprint"}[h]);M.voz(h,"don",.6)
	if h=="joserra":inv=maxi(inv,30)
	return true
var cad_:=[];var ca0:=Vector2.ZERO;var ca1:=Vector2.ZERO
func _sig_blanco(L:float)->Bicho: ## el siguiente al que no le ha tocado todavia
	var o:Bicho=null
	for x in M.E.values():
		if x.hp<=0. or x.intocable() or x.id in cad_:continue
		var D:float=x.p.distance_to(p);if D<L and M.a_tiro(p,x.p):L=D;o=x
	return o
func _cargado()->void: ## el golpe cargado de cada uno
	inv=maxi(inv,2)
	match h:
		"fran": ## molinete: dos vueltas con todo el peso
			if k==14:gol={};son("giro",-3.,.8)
			mueve(eje*.9,modo(),true);M.pega(self,p+Vector2(0,-7),43.+eq("esp")*2,7.,ata()*1.5,"giro",7.)
			if k in[1,8,15,22]:M.anillo_(self)
			if k>28:_a(LIB)
		"jose": ## pisoton: tiembla la acera
			if k==13:M.sacude(8.);son("mazazo",0.,.7);G.vib(45);M.fx("polvo2",p);M.onda_(p,70.,dat.col);M.pega(self,p+Vector2(0,-4),64.,7.,ata()*2.1,"pisoton",9.)
			if k==14 and mej("j1"):gol={};M.pega(self,p+Vector2(0,-4),88.,7.,ata()*.8,"pisoton",8.)
			if k>30:_a(LIB)
		"joserra": ## culebreo: pasa por detras de uno, de otro y de otro
			var m:=6 if mej("r3") else 3;var i:=(k-1)%8
			if i==0:
				var x:=_sig_blanco(118.) if cad_.size()<m else null
				if x==null:
					if cad_.is_empty():f=eje.normalized() if eje.length()>.2 else f;ca0=p;ca1=p+f*64.;cad_.append(-1)
					else:_a(LIB);inv=maxi(inv,16);return
				else:
					cad_.append(x.id);var d:=(x.p-p).normalized();ca0=p;ca1=x.p+d*17.;f=d;gol={}
			p=_hasta(ca0.lerp(ca1,minf(1.,(i+1)/5.)))
			if i==2:M.pega(self,p+Vector2(0,-7),32.,7.,ata()*1.35,"remate",4.);son("tajo1",-5.,1.2);M.fx("polvo",p)
		"nacho": ## la tapa sale volando y vuelve
			if k==7:M.rebota_(self,6 if mej("n3") else 3);son("tin",-3.,.8)
			if k>24:_a(LIB)
		"joaquin": ## mil manos
			mueve(f*1.05,modo(),true);if eje.length()>.3:f=f.slerp(eje.normalized(),.12).normalized()
			if k%4==1 and k<36:gol={};M.pega(self,p+f*8.+Vector2(0,-8),38.,1.3,ata()*.56,"tajo",.9);son("tajo%d"%(1+(k/4)%3),-7.,1.35);combo=(k/4)%4;M.tajo(self)
			if k==38:gol={};combo=99;M.tajo(self);M.pega(self,p+Vector2(0,-8),44.,1.4,ata()*1.5,"remate",8.);son("tajo3")
			if k>46:combo=0;_a(LIB)
func _hasta(q:Vector2)->Vector2: ## avanza hacia alli sin atravesar paredes
	var o:=p;mueve(q-p,modo()|SALTO,true);if not cabe(p,modo()|SALTO):p=o
	return p
func _don()->void:
	if aire==2:return ## ataque de dos: lo lleva Duo
	if aire==1:_cargado();return
	match h:
		"fran":
			z=sin(minf(1.,k/14.)*PI)*13.
			if k<13:mueve(eje*1.1,modo(),true)
			if k==14:M.sacude(7.);son("mazazo");M.fx("boom",p+f*17+Vector2(0,-4));M.fx("polvo2",p+f*17);G.vib(40);M.pega(self,p+f*17+Vector2(0,-4),34.,7.,ata()*2.3,"mazazo",8.);M.rompe(p+f*17+Vector2(0,-4),30.,"mazazo");if mej("f2"):M.grieta_(self)
			if k>26:_a(LIB)
		"jose":
			inv=maxi(inv,2)
			if k<(26 if not mej("j2") else 50):
				var ch:=mueve(f*3.4,modo(),true);M.pega(self,p+Vector2(0,-6),20.,7.,ata()*1.3,"empujon",10.)
				if k%4==0:M.fx("humo",p)
				if ch!=Vector2.ZERO:M.empuja(self,Vector2i(int(ch.x),0) if absf(f.x)>absf(f.y) else Vector2i(0,int(ch.y)));M.sacude(3.);son("golpe3");k=60
				if k==50:k=60
			elif k<60:k=60
			if k>68:_a(LIB)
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
			if para%(26 if not mej("q1") else 52)==0:nv-=1.
			if mej("q3") and para%7==0:M.brasa_(p-f*6.,ata()*.5)
			if (not b&G.DON and k>8) or nv<=0.:_a(LIB)
func parando(desde:Vector2)->int: ## 0 no, 1 bloqueo, 2 parada perfecta
	if est==DON and h=="nacho" and aire==0:return 2 if para<11 else 1
	if est==ATA and h=="nacho" and combo==0 and k<12 and ang(f,desde-p)<1.1:return 1 ## pega con la tapa por delante
	if M.cubre(self):return 1
	if est==LIB and eq("esc")>0 and eje.length()<.9 and ang(f,desde-p)<.9:return 1 if not corre else 0
	return 0
## ------------------------------------------------------------ el instante justo (7.0): parar o esquivar en el ultimo momento abre un hueco para devolverla
var cg:Bicho=null;var cgk:=0;var cta:=0;var pcd:=0
func _ocasion(desde:Vector2,tx:String,co:Color)->void:
	var o:Bicho=null;var L:=150.
	for x in M.E.values():
		if x.hp<=0. or x.intocable():continue
		var D:float=x.p.distance_to(desde)-(18. if x.jefe else 0.);if D<L:L=D;o=x
	M.texto(tx,p+Vector2(0,-46),co);M.fx("aro",p+f*9.+Vector2(0,-13));G.vib(35)
	if o==null:return
	cg=o;cgk=46;son("tiempo7",-7.);M.X.append(Efe.new("zas",p.lerp(o.p,.5)+Vector2(0,-10),"",Color(1,.95,.7)))
	if M.solo():M.lento_=60;M.vis.asoma(p.lerp(o.p,.5),.08,60.)
	if not o.jefe:M.golpea(o,.4,(o.p-p).normalized()*2.2,"escudazo",self)
	M.est.fl.paradas=int(M.est.fl.get("paradas",0))+1
	if int(M.est.fl.paradas)==1:M.hud.aviso("¡AHORA! Mientras el tiempo va despacio, pulsa ATACAR y se la devuelves doblada.")
func _devuelve()->void: ## cruza de un salto y suelta el ultimo golpe de su lista, con todo
	var o:=cg;cg=null;cgk=0;buf=0;f=(o.p-p).normalized() if o.p.distance_to(p)>1. else f;var q:=o.p-f*(21.+(17. if o.jefe else 0.));var a0:=p
	for i in range(8,0,-1):
		var w:=p.lerp(q,i/8.);if cabe(w,modo()) and M.a_tiro(p,w):p=w;break
	for i in 5:M.fx("polvo",a0.lerp(p,i/5.))
	est_=[];for i in 9:est_.append([p.lerp(a0,i/9.),z,int(A.fa.x),atan2(f.x,f.y)])
	inv=maxi(inv,50);yaw=atan2(f.x,f.y);cta=40;_a(ATA);combo=lis().size()-1;_tajo();son("tiempo7b",-6.);son("choque7",-6.,1.2);M.texto("¡CONTRAATAQUE!",p+Vector2(0,-50),Color("ffe060"));M.voz(h,"vic",.6)
	if M.solo():M.lento_=14
	nv=minf(nmax(),nv+1.);M.suma_dos(.10)
func _para_arma(desde:Vector2)->bool: ## el arma contra lo que venga, recien empezado el golpe
	return est==ATA and combo==0 and k<=([14,10,8][clampi(int(G.cfg.dif),0,2)]) and pcd<=0 and eq("esp")>0 and ang(f,desde-p)<1.35
## ------------------------------------------------------------ azoteas (7.0)
var vi:=[];var ip:=-1;var esp_:=0;var sin_:=0 ## vi: [como, desde, hasta, altura de salida, de llegada, pasos, arco]
func _arriba()->void: ## sigue el suelo del tejado; si le han puesto en la calle (un viaje, una puerta), ya no esta arriba
	var a:=M.map.te_en(p-Vector2(0,3)) if M.map.ciudad else 0.
	if a>0.:tej=lerpf(tej,a,.3) if absf(a-tej)<40. else a;sin_=0
	else:sin_+=1;if sin_>6 or not M.map.ciudad:tej=0.;sin_=0
func cruza(v:Array)->void:
	vi=v;_a(SUB if v[0] in["sube","baja","torre"] else SAL);vel_=Vector2.ZERO;inv=maxi(inv,int(v[5])+12);apu=false;sen=false;reg=0;cgk=0;emp=0;f=(v[2]-v[1]).normalized() if v[0]!="baja" else (v[1]-v[2]).normalized();z=tej;tej=0.
	if self==M.yo:M.azo.anota(v)
	if est==SAL:son("esquiva",-5.,.8);M.fx("polvo",p)
func _cruza()->void:
	if vi.is_empty():_a(LIB);return
	var u:=minf(1.,k/float(vi[5]));var a:Vector2=vi[1];var b_:Vector2=vi[2]
	match vi[0]:
		"sube","torre":
			var c:=smoothstep(.88,1.,u);p=p.lerp(a,.35) if c<=0. else a.lerp(b_,c);z=lerpf(float(vi[3]),float(vi[4]),clampf(u/.88,0.,1.))+sin(c*PI)*6.
			if k%13==3 and c<=0.:son("trepa",-9.)
		"baja":
			var c:=smoothstep(0.,.16,u);p=a.lerp(b_,c);z=float(vi[3])*(1.-smoothstep(.12,1.,u))
			if k%7==3:son("trepa",-12.,1.2)
		_:p=a.lerp(b_,u);z=maxf(0.,lerpf(vi[3],vi[4],u if vi[0]!="cae" else u*u)+float(vi[6])*4.*u*(1.-u))
	if u>=1.:p=b_;tej=vi[4];z=0.;var w:=vi;vi=[];_a(LIB);M.azo.llega(self,w)
## ------------------------------------------------------------ dano
func dano(d:float,desde:Vector2,tipo:="")->bool:
	if mod!=0 or M.quieto() or est in[GAN,FUE,CAI,MUE,ENS]:return false
	if est==DON and h=="joserra" and aire==0 and cont<=0:
		cont=110 if not mej("r2") else 210;M.fx("aro",p+Vector2(0,-10));son("contra");M.cong=5;M.texto("¡CONTRA!",p+Vector2(0,-42),Color("80ffb0"))
		if mej("r2"):nv=minf(nmax(),nv+1.5)
		return false
	if est==ESQ and k<12 and perf<=0 and tipo!="suelo":
		perf=110;nv=minf(nmax(),nv+1.);son("contra",-4.);M.fx("aro",p+Vector2(0,-13));G.vib(25)
		if mej("r1") and h=="joserra":sor=150
		if M.solo():M.lento_=42
		_ocasion(desde,"¡POR LOS PELOS!",Color("9cf0ff"));return false
	if inv>0:return false
	if tipo!="suelo" and _para_arma(desde):
		pcd=70;inv=34;f=(desde-p).normalized() if desde.distance_to(p)>1. else f;v=-f*1.2;M.cong=5;M.sacude(3.);son("choque7",-1.);M.fx("chispa",p+f*12.+Vector2(0,-12));_ocasion(desde,"¡PARADA!",Color("ffe080"));_a(LIB)
		if self==M.yo and randf()<.12:M.j.charla.tras("parada",80)
		return false
	baja();var pa:=parando(desde) if tipo!="suelo" else 0
	if pa>0:
		son("para");M.fx("chispa",p+(desde-p).normalized()*10+Vector2(0,-9));v=(p-desde).normalized()*1.6;inv=10
		if h=="nacho" and mej("n1"):for x in M.E.values():if x.p.distance_to(desde)<20. and x.hp>0.:M.golpea(x,ata()*.9,(x.p-p).normalized()*5.,"escudazo",self)
		if pa==2:nv=minf(nmax(),nv+1.);M.cong=4;_ocasion(desde,"¡PERFECTO!",Color("ffe080"))
		return false
	if est==ATA and h=="fran" and mej("f3"):hp-=maxf(.5,snappedf(d*.5*dat.def,.5));inv=50;M.cong=4;M.sacude(3.);M.vis.rojo=.7;son("dolor",-4.);M.nota("dolor",self);_rev();return true
	d*=dat.def*[1.,.85,.7,.55][eq("ropa")]*(.85 if eq("anillo")==6 else 1.)*[.6,1.,1.35][int(G.cfg.dif)]
	if G.arg.has("robot"):print("DANO %.1f hp %.1f %s"%[d,hp,M.jefe.at+" st%d k%d fas%d"%[M.jefe.st,M.jefe.k,M.jefe.fas] if M.jefe else ""])
	hp-=maxf(.5,snappedf(d,.5));inv=78;v=(p-desde).normalized()*3.6;_a(DOL);M.cong=6;M.sacude(4.);M.vis.rojo=1.;golpea_cuerpo(v*.07);son("dolor");M.voz(h,"dol",.8);G.vib(60);M.fx("chispa",p+Vector2(0,-14),Color(1,.5,.45));M.nota("dolor",self);_rev();return true
func cura(q:float)->void:hp=minf(vmax(),hp+q)
func _caido()->void:
	if M.solo():
		if k==70:M.derrota()
	elif rev>=1.:rev=0.;hp=ceilf(vmax()*.4);_a(LIB);inv=120;son("levanta")
## ------------------------------------------------------------ amigos que siguen
const FOR:=[Vector2(-15,18),Vector2(16,21),Vector2(-4,38),Vector2(26,42)] ## sitio de cada uno: a un lado y detras
func _sigue()->void: ## cada uno anda por su cuenta: guarda su sitio, arranca, frena, se para a charlar y pelea
	var J:=M.yo
	if J==null:return
	if susto>0:susto-=1
	k+=1;if cd>0:cd-=1
	if est==DON and aire==2:return ## esta en un ataque de dos
	if est in[SUB,SAL]:_cruza();return
	if M.map.ciudad and not M.map.tj.is_empty() and M.azo.amigo(self):return
	if tej>0.:tej=lerpf(tej,M.map.te_en(p-Vector2(0,3)),.3) if M.map.te_en(p-Vector2(0,3))>0. else tej
	var ant:=p;var pe:Bicho=null;var L:=p.distance_to(J.p)
	if sen and not J.sen:sen=false
	if M.otro==null and est in[LIB,ATA] and not M.quieto() and J.est!=ENS and not J.sen and not J.pat and ix<3:pe=_presa(J)
	if pe or M.cerca(p,120.)!=null and M.hay_pelea():des=maxi(des,90);lar_="esp"
	if M.jue and M.jue.amigo(self):pass
	elif M.jefe and M.jefe.co!="" and M.jefe.ayuda(self):pass
	elif J.pat and mot>0:_escolta(J)
	elif est==ATA:
		vel_*=.8;mueve(vel_,AND)
		if k==int(go()[2])+1 and pe and pe.p.distance_to(p)<34.:M.golpea(pe,ata()*.45,(pe.p-p).normalized()*3.,"amigo",self)
		if k>int(go()[1]):_a(LIB);cd=30+ix*14
	elif pe and L<118.:
		var d:=pe.p-p;var q:=Vector2.ZERO
		if d.length()<24.:
			if cd<=0:f=d.normalized();_a(ATA);combo=n%lis().size();M.tajo(self);son("tajo1",-12.)
			else:q=d.orthogonal().normalized()*(.5 if (n/90+ix)%2 else -.5) ## ronda al bicho mientras espera su golpe
		else:q=d.normalized()*vel()*1.16/60.
		vel_=vel_.move_toward(q+_aparte(),.16);f=d.normalized();mueve(vel_,AND,true)
	elif J.sen:_al_fuego(J)
	else:_forma(J,L)
	z=J.z if J.est==DON and J.h=="fran" and false else 0.
	var c:=Mapa.ce(p-Vector2(0,3));agua=M.map.c(c.x,c.y)in[2,3];var av:=p.distance_to(ant);eje=(p-ant)*.8;corre=av>1.9;if av<.05:pd=0.
	else:pd+=av if av<30. else 0.
func _presa(J:Heroe)->Bicho: ## a quien ayuda: cada amigo, a uno distinto si se puede
	var o:Bicho=null;var m:=1e9
	for b_ in M.E.values():
		if b_.hp<=0. or b_.intocable() or not b_.despi and not b_.jefe:continue
		var L:float=b_.p.distance_to(J.p);if L>92.+(20. if b_.jefe else 0.):continue
		L=b_.p.distance_to(p)+(60. if b_.id%3!=ix else 0.);if L<m:m=L;o=b_
	return o
func _aparte()->Vector2: ## nadie se sube encima de nadie
	var o:=Vector2.ZERO
	for x in[M.yo]+M.com:
		if x==self or x==null:continue
		var d:Vector2=p-x.p;var L:=d.length();if L<13. and L>.1:o+=d/L*(13.-L)*.07
	return o
func _paso_libre(q:Vector2)->bool: ## se puede ir en linea recta?
	var d:=q-p;var m:=ceili(d.length()/8.)
	for i in range(1,mini(m,14)+1):if not cabe(p+d*float(i)/m,AND):return false
	return true
func _forma(J:Heroe,L:float)->void:
	var s:=J.sv.length();sitk-=1;var q:=sit
	if s>.25 or sit==Vector2.ZERO or L>90.: ## en marcha: su hueco en el grupo, que respira un poco
		var o:Vector2=FOR[ix%4]*(1.+.12*sin(n*.011+ix*2.))*(1. if s<2. else 1.15)*(.72 if not M.map.ciudad else 1.);q=J.p-J.rum.normalized()*o.y+J.rum.normalized().orthogonal()*o.x;sit=q;sitk=70+ix*23;abu=0
	elif sitk<=0: ## parados: se recolocan alrededor, cada uno cuando le parece
		sitk=260+randi()%420;var a_:=J.rum.angle()+PI*.5+ix*PI*.5+randf_range(-.5,.5);var w:=J.p+Vector2.from_angle(a_)*randf_range(20.,34.);sit=w if cabe(w,AND) else p
	abu+=1
	if n%7==ix or tra<=0:cob=_paso_libre(q)
	if atas>26:tra=50;atas=0
	if tra>0:tra-=1
	if(not cob or tra>0) and J.rast.size()>0: ## hay algo en medio: por donde ha pasado el
		var i:=mini(5+ix*5,J.rast.size()-1)
		if s>.1 or L>46.:q=J.rast[i][0]
		else:q=p
	var d:=q-p;var D:=d.length()
	if L>190. or D>190.:
		p=J.rast[mini(6+ix*6,J.rast.size()-1)][0] if J.rast.size()>0 else J.p;vel_=Vector2.ZERO;sit=p;tej=J.tej;return
	var vm:=maxf(vel()*1.2/60.,s*1.1)*(1.3 if D>34. else 1.);var w:=Vector2.ZERO
	if D>(3.5 if s>.25 else 6.):w=d/D*minf(vm,D*.085)
	vel_=vel_.move_toward(w+_aparte(),.15);if w==Vector2.ZERO and vel_.length()<.12:vel_=Vector2.ZERO
	var a0:=p
	if tra>0 or not cob:p+=vel_ if vel_.length()<D or D<1. else d
	else:mueve(vel_,AND,true)
	if w.length()>.4 and a0.distance_to(p)<w.length()*.25:atas+=1
	else:atas=maxi(0,atas-1)
	if vel_.length()>.3:f=vel_.normalized()
	elif n%170==ix*31:
		var x:=_quien();f=((x if x!=Vector2.INF else J.p)-p).normalized().rotated(randf_range(-.4,.4))
func _quien()->Vector2: ## quien esta hablando
	var c=M.j.charla.act if M.j.charla else null
	if c==null:return Vector2.INF
	for x in[M.yo]+M.com:if x and x.h==c[0]:return x.p if x!=self else Vector2.INF
	return Vector2.INF
func habla_()->bool:var c=M.j.charla.act if M.j.charla else null;return c!=null and c[0]==h and mod<2
func _al_fuego(J:Heroe)->void: ## cada uno a su sitio alrededor de la hoguera
	var o:Vector2=M.fuego;var a_:float=(J.p-o).angle()+[1.15,-1.15,2.2,-2.2][ix%4];var q:=o+Vector2.from_angle(a_)*25.;var d:=q-p
	if sen:vel_=Vector2.ZERO;f=(o-p).normalized();return
	if d.length()<3. or k>260:p=q if cabe(q,AND) and d.length()<40. else p;sen=true;vel_=Vector2.ZERO;return
	vel_=vel_.move_toward(d.normalized()*minf(1.1,d.length()*.1),.12);f=d.normalized();if mueve(vel_,AND,true)!=Vector2.ZERO and k%30==29:sen=d.length()<30.
var ges:="";var gek:=0;var fija:="";var fijaq:=0. ## ges: gesto en marcha; gek: por donde va (negativo: se lo esta pensando)
const GD:={sal=[9.,100,true],ris=[6.,130,true],bai=[6.5,960,true],ind=[16.,110,true],que=[10.,150,true],apl=[6.,120,true],chc=[6.,42,false],vic=[9.,110,false]} ## pasos por cuadro, cuanto dura, se repite
func gesto(g:String,esp:=0)->void:
	if GD.has(g):ges=g;gek=-esp;sen=false;fid=-1
func _gesto(mo:bool)->bool: ## true si manda el gesto
	if ges=="":return false
	gek+=1
	if gek<0:return false
	var D_:Array=GD[ges]
	if est!=LIB or agua or pat or reg>0 or apu or mo and gek>6 or gek>int(D_[1]):ges="";return false
	if mo:return false
	des=0;A.pon(ges,gek/float(D_[0]),D_[2],9. if ges!="chc" else 3.);A.ti.z=lerpf(A.ti.z,0.,.2)
	if ges=="bai" and gek%26==0 and M.near_(p,260.):M.nota_mus(p+Vector2(randf_range(-8,8),0))
	if gek==2 and not M.quieto():Snd.grito(h,ges if ges!="apl" else "ris")
	return true
func _red()->void: ## otro jugador: se acerca a la ultima posicion recibida
	p=p.lerp(gan,.35) if p.distance_to(gan)<70. else gan;pd+=minf(8.,p.distance_to(ulp))
	if inv>0:inv-=1
	if M.cerca(p,110.)!=null:des=maxi(des,60)
	if est==ATA:des=200;lar_="esp"
	var c:=Mapa.ce(p-Vector2(0,3));agua=M.map.c(c.x,c.y)in[2,3];_rastro()
## ------------------------------------------------------------ dibujo
func _golpe()->float: ## la pose va con el golpe: cae justo cuando da
	var g_:=go();var T0:=float(g_[1]);var a_:=(float(g_[2])+float(g_[3]))*.5/T0;var u:=clampf(k/T0,0.,1.);var L_:=A.lar(str(g_[0]))-1.;return L_*(u/a_*.56 if u<a_ else .56+(u-a_)/(1.-a_)*.44)
const GES:={fran="maz"}
func _cuerpo()->void: ## que hacen las piernas, el tronco y la cabeza en este paso
	var mv:=p-ulp;ulp=p
	var gi:=aire==1 and est==DON and h=="fran" or h=="joserra" and est==DON and aire==0
	if pat:_pose_moto(mv);return
	zanca(mv,f,corre)
	if gi:yaw+=.42
	elif est==ATA and combo==3 and h=="joserra" and k>3 and k<3+15:yaw+=TAU/15.
	elif est in[ESQ,DON,CAR,ATA] and sv.length()<.5 or est==ESQ or est==DON and h!="nacho":
		var g_:=angle_difference(yaw,atan2(f.x,f.y));yaw+=g_*(.45 if est!=CAR else .2);A.ti.x*=.5
	var mo:=mar!="" and mar!="pas";var ar:="";var aq:=0.;var ab:=false;var aw:=1.;var ad:=6.
	if fija!="":A.pon(fija,fijaq,true,0.);A.uw=0.;A.fs.w=0.;return
	var gs:=_gesto(mo)
	match est:
		SUB:A.pon("tre",z/5.6,true,6.)
		SAL:var u_:=k/maxf(1.,float(vi[5])) if vi.size()>0 else .5;A.pon("sal",0. if u_<.10 else(1. if u_<.34 else(2. if u_<.66 else(3. if u_<.96 else 4.))),false,7.)
		LIB:
			if gs:pass
			elif sen:A.pon("sen",n/34.,true,14.)
			elif reg>0:A.pon("reg",n/8.,true)
			elif agua:A.pon("nad",n/5.,true,10.)
			elif susto>0 and mod==1 and not mo:A.pon("sus",n/7.,true)
			elif emp>5:A.pon("emp",n/5.,true)
			elif mo:A.pon(mar,A.cic(mar),true,9.);fid=-1
			elif mar=="pas":A.pon("pas",A.cic("pas"),true,6.)
			elif des>0 or apu:A.pon("com",n/18.,true,11.)
			else:
				if mod==0:abu+=1
				if fid<0 and abu>420+ix*130 and abu%760==(h.length()*90)%760 and not M.quieto():fid=0
				if fid>=0:
					fid+=1;A.pon("fid",fid/22.,false,12.);if fid>190:fid=-1
				else:A.pon("idl",(n+ix*37)/21.,true,12.)
			if not agua and not sen and reg<=0 and emp<=5 and not gs:
				if apu or dis<46:
					var arma:bool=lar_=="gun"
					if arma:
						if dis<9:ar="dis";aq=dis/3.;ad=2.
						elif dis>=14 and dis<38 and M.est.obj=="escopeta":ar="bom";aq=(dis-14)/6.
						else:ar="apu";aq=n/20.;ab=true
					elif apu:ar="hon" if M.est.obj in["tirachinas"] else "lan";aq=n/14.;ab=true
				elif lar_=="gun" and des>0:ar="pog";aw=.88;ad=10.
				elif habla_() and not mo and not des>0:ar="hab";aq=n/11.;ab=true;aw=.9;ad=12.
			if not mo and A.a in["idl","com"] and ar=="":A.ti.z=lerpf(A.ti.z,0.,.1)
		CAR:
			if mo:A.pon(mar,A.cic(mar));ar="car";aq=n/7.;ab=true
			else:A.pon("car",n/7.,true,5.)
		ATA:
			if mo and sv.length()>.55:A.pon(mar,A.cic(mar),true,6.);ar=str(go()[0]);aq=_golpe();ad=3.
			else:A.pon(str(go()[0]),_golpe(),false,3.)
		DON:
			if aire==1:
				match h:
					"fran":A.pon("a1",3.,false,3.)
					"jose":A.pon("c1",k/5. if k<10 else(2.+(k-10)/3. if k<13 else 3.+(k-13)/9.),false,3.)
					"joserra":A.pon("a3",1.+float((k-1)%8)/3.,false,2.)
					"nacho":A.pon("a1",k/3.5,false,3.)
					"joaquin":A.pon("a%d"%(1+(k/4)%4) if k<37 else "a5",.8+float(k%4)*.5 if k<37 else 2.+(k-37)/5.,false,1.)
			else:
				match h:
					"fran":A.pon("maz",k/5. if k<5 else(1.+(k-5)/6. if k<11 else(2.+(k-11)/3. if k<14 else 3.+(k-14)/4.)),false,4.)
					"jose":A.pon("emb",k/3.5,true,4.)
					"joserra":A.pon("esq",k*8/15.,true,3.)
					"nacho":A.pon(mar,A.cic(mar)) if mo else A.pon("gua",n/16.,true,5.);ar="gua" if mo else "";aq=n/16.;ab=true
					"joaquin":A.pon("cor",A.cic("cor"),true,4.)
		ESQ:A.pon("esq",k*8/15.,false,3.)
		DOL,GAN,FUE:A.pon("dol",k/7.,false,3.)
		OBJ:
			if mo:A.pon(mar,A.cic(mar));ar="obj";aq=k/4.5;ad=3.
			else:A.pon("obj",k/4.5,false,4.)
		ENS:A.pon("ens",k/9.,false,7.)
		CAI,MUE:A.pon("cai",k/8.,false,5.)
	if est!=LIB:fid=-1;abu=0
	A.arriba(ar,aq,ab,aw,ad)
	gesticula(habla_() and Snd.hablando(),.9 if ges in["ris","vic","bai","sal"] and gs else 0.,1. if est in[ATA,CAR,DON] or apu else(-.9 if est in[DOL,CAI] or susto>0 else .0))
	# la cabeza
	var q:=Vector2.INF;var pe:=M.cerca(p,120.) if n%6==0 or M.quieto() else null
	if n%6==0:ojo_=pe
	if ojo_ and is_instance_valid(ojo_) and ojo_.hp>0.:q=ojo_.p
	elif mod<2:q=_quien()
	if q==Vector2.INF and mod==1 and M.yo and not mo and n%900<420:q=M.yo.p
	if est in[LIB,CAR] and q!=Vector2.INF and not pat:mira_a(q,f)
	else:
		var va_:=clampf(angle_difference(yaw+A.ti.x,atan2(f.x,f.y))*.8,-.8,.8) if mo else(.42*sin(n*.013+ix)*float(sin(n*.0041+ix*2.)>.2) if est==LIB and not apu else 0.)
		A.ti.y=lerpf(A.ti.y,va_,.06)
var ojo_=null
var est_:=[]
const TEC:={G.ESQ:"MAYÚS",G.DON:"L",G.ATQ:"J"}
func dib(e:Lapiz)->void:
	if M.jue and M.jue.esconde(self):return
	if est==FUE:
		if k<18:var s:=1.-k/18.;e.cuerpo(M.ropa(h),p,-k*.9,yaw+k*.12,A,Color(s,s,s),Vector4.ZERO,1.,maxf(.05,s))
		return
	var al:=.5 if inv>14 and inv<9999 and est!=DON and est<SUB and est!=ESQ and n%10<5 and mod!=1 and not sen else 1. ## recien golpeado: se transparenta a pulsos, pero no se deja de ver
	var de:=Vector4.ZERO;var H:=e.alto(M.ropa(h))+z;var zz:=z
	if est==DOL and k<6:de=Vector4(1,.25,.2,.75)
	if est==CAR and k>lcar()-2 and n%8<4:de=Vector4(1,.85,.4,.45)
	if(cont>0 or perf>0) and n%10<5:de=Vector4(.3,1.,.85,.4)
	if est==ESQ or est==DON and(h in["joaquin","jose","joserra"] and aire==0 or aire==2 or aire==1 and h=="joserra") or est==ATA and h=="joserra" and combo==2: ## estela
		est_.push_front([p,z,int(A.fa.x),yaw]);if est_.size()>9:est_.pop_back()
	elif est_.size()>0:est_.pop_back()
	var co:Color=dat.col.lightened(.2)
	for i in range(est_.size()-1,1,-3):var a:Array=est_[i];e.fig(M.ropa(h),a[0],a[1],a[3],a[2],a[2],1.,Color.WHITE,Vector4(co.r,co.g,co.b,.9),.55*(1.-i/10.))
	if not agua and mot==0:e.sombra(p,7.,.45*(1.-minf(1.,z/50.)))
	if pat and mot==0:e.obj("patin",p,0.,yaw,Color.WHITE,1.25);zz+=5.
	if mot==1:_dib_moto(e)
	if agua and not pat:
		zz=-13.+sin(n*.09)*1.2;e.aro(p,1.2,8.+2.*sin(n*.07),1.3,Color(.85,.97,1.,.55));e.aro(p,1.2,12.+fposmod(n*.08,6.),1.,Color(.85,.97,1.,.30))
		if M.est.inv.has("flotador") and est!=GAN:e.obj("i_flotador",p,4.+sin(n*.09)*1.2,yaw)
	if cgk>0 and cg!=null and self==M.yo: ## a quien devolversela
		var g_:=cgk/46.;e.aro(cg.p,1.4,14.+30.*g_,2.6,Color(1,.90,.35,.95),true);e.aro(cg.p,1.2,13.,1.6,Color(1,1,.85,.8),true);e.c.draw_set_transform(e.q(cg.p,e.alto("b_"+cg.t)+22.),0.,Vector2.ONE*(1.+.12*sin(n*.5)));T.h(e.c,"¡ATACA!",Vector2(0,0),Color("ffe060"),0,8.5);e.c.draw_set_transform(Vector2.ZERO)
	var ic:=inc if est!=ESQ and est!=CAI else Vector2.ZERO
	if mot>0:var r_:=Vector2(cos(der),-sin(der));ic=r_*vira*.42;zz+=0.
	e.cuerpo(M.ropa(h),p,zz,yaw,A,Color.WHITE,de,al,1.,ic)
	# armas: en la mano si hay pelea, a la espalda si no
	var gun:String=M.est.obj if M.est.obj in["escopeta","garbancera"] and mod!=1 else "";var ve:=eq("esp");var ma:bool=(est in[ATA,CAR] or est==DON and(aire==1 or h=="fran") or des>0 and est in[LIB,DOL] and A.a in["idl","com","and","tro","cor","pas","dol"]) and not agua and not pat or mga>0
	var en_gun:bool=ma and lar_=="gun" and gun!="" and est in[LIB,DOL] or gun!="" and(apu or dis<46) and lar_=="gun" and est==LIB
	if est==CAI or est==MUE or est==FUE:pass
	else:
		if gun!="":e.cuerpo("%s_%s%d"%["w" if en_gun else "e",h,5 if gun=="escopeta" else 6],p,zz,yaw,A,Color(1.1,1.08,1.05),de,al,1.,ic)
		if ve>0:e.cuerpo("%s_%s%d"%["w" if ma and not en_gun else "e",h,clampi(ve,1,4)],p,zz,yaw,A,Color(1.15,1.12,1.1),de,al,1.,ic)
	if apu and mod==0:_mirilla(e)
	if reg>0 and mod==0:e.aro(p,2.,15.,2.2,Color(1,.9,.5,.9),true,-PI/2,-PI/2+TAU*(1.-reg/float(REG)),30)
	if est==DON and h=="nacho" and aire==0:
		var r:=20.+sin(n*.3);var g:=f.angle();e.aro(p,2.,r,2.,Color(1,.85,.4,.45),true)
		for j in 3:e.aro(p,7.+j*9.,r+1.,2.4,Color(1,.92,.6,.9-.2*j),true,g-.95,g+.95,16)
		for j in 7:var an:=g-.95+j*.317;e.cinta(Lapiz.v3(p+Vector2.from_angle(an)*(r+1.),3.),Lapiz.v3(p+Vector2.from_angle(an)*(r+1.),27.),1.1,Color(1,.9,.5,.55),true)
	if est==CAR and k>6:var L:=float(lcar());e.aro(p,2.,17.,2.2,Color(1,.9,.5,.9) if k<L else Color(.7,1,1),true,-PI/2,-PI/2+TAU*clampf(k/L,0,1),30);if k>=L:e.halo(p,20.,24.,Color(1,.9,.5,.5))
	if est==ENS and ens!="":e.obj(("i_" if M3.hay("i_"+ens) else "o_")+ens,p,H+8.+minf(k,8)*.4,n*.05,Color.WHITE,1.1);e.halo(p,H+8.,30.,Color(1,.85,.5,.5))
	if susto>0 and mod==1 and susto%30>12:e.obj("o_susto",p,H+6.,e.w.giro)
	if est==CAI and not M.solo():
		e.barra(p,26.,28.,rev,Color("60ffa0"));e.txt("¡LEVÁNTAME!",p,34.,Color("ffd060"))
	if mod==0 and not G.used_touch and M.j.mando.pul.size()>0: ## con teclado no hay boton que lata: la tecla, encima de la cabeza
		for t_ in TEC:
			if M.j.mando.pul.has(t_):
				var q_:=e.q(p,H+12.+1.5*sin(n*.2));var w_:=T.w(TEC[t_])+9.;e.c.draw_rect(Rect2(q_-Vector2(w_*.5+1.,9.),Vector2(w_+2.,13.)),Color(.05,.06,.1,.9));e.c.draw_rect(Rect2(q_-Vector2(w_*.5,8.),Vector2(w_,10.)),Color(1.,.95,.82));T.s(e.c,TEC[t_],q_+Vector2(0,.5),Color(.16,.12,.2),0,false);break
	if nom!="":e.txt(nom,p,H+6.,dat.col.lightened(.4))
