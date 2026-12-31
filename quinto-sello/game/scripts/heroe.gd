class_name Heroe extends Ent
## Uno de los cinco. mod: 0 jugador de este movil, 1 amigo que sigue, 2 jugador del otro movil
enum{LIB,ATA,CAR,DON,ESQ,DOL,OBJ,ENS,GAN,CAI,MUE,FUE}
var h:="fran";var mod:=0;var f:=Vector2.DOWN;var est:=LIB;var k:=0;var b:=0;var pb:=0;var eje:=Vector2.ZERO;var hp:=6.;var nv:=8.;var combo:=0;var buf:=0;var inv:=0;var carga:=0;var paso:=0.;var cd:=0;var tx:Texture2D;var dat:Dictionary;var ens:="";var gan:=Vector2.ZERO;var seg:=Vector2.ZERO;var rast:=[];var ix:=0;var gol:={};var cont:=0;var sobre:=false;var para:=0;var corre:=false;var agua:=false;var aire:=0;var emp:=0;var susto:=0;var fuera:=0;var nom:="";var fr:=0;var fl:=false;var fila:=0;var ulp:=Vector2.ZERO;var hielo:=0;var rev:=0.;var red_f:=0;var lento:=0;var tq:=0
func _init(quien:="fran",m:=0)->void:pon(quien);mod=m;hw=5;hh=7
func pon(q:String)->void:h=q;dat=Dat.H[q];tx=G.tex("p_"+q)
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
	if cd>0:cd-=1
	if cont>0:cont-=1
	if susto>0:susto-=1
	if lento>0:lento-=1
	if est!=CAI and est!=MUE:
		if n%70==0 and est!=DON:nv=minf(nmax(),nv+(1. if eq("anillo")!=3 else 2.))
		if eq("anillo")==2 and n%540==0:hp=minf(vmax(),hp+1.)
	if eje.length()>.2 and est in[LIB,CAR]:f=eje.normalized() if est==LIB else f
	k+=1
	match est:
		LIB:_libre()
		ATA:_ataca()
		CAR:_carga()
		DON:_don()
		ESQ:
			if k<10:mueve(f*4.4,modo(),true)
			elif k>13:_a(LIB)
		DOL:
			mueve(v,modo());v*=.82
			if k>11:_a(LIB)
		OBJ:if k>16:_a(LIB)
		ENS:if k>62:_a(LIB)
		GAN: ## arrastrado por la cana
			var d:=gan-p
			if d.length()<7. or k>90:p=gan;_a(LIB);Snd.sfx("cae")
			else:p+=d.normalized()*6.5
		CAI:_caido()
		FUE:
			if k>34:p=seg;_a(LIB);inv=70
	z=maxf(0.,z)
	_suelo();_pisa();pb=b
	if p.distance_to(ulp)>.3:paso+=p.distance_to(ulp);if paso>17. and est==LIB and z<=0.:paso=0.;Snd.sfx("agua" if agua else "paso",-14.)
	ulp=p;_rastro()
func _rastro()->void: ## camino que siguen los amigos
	if rast.is_empty() or rast[0][0].distance_to(p)>3.:
		rast.push_front([p,f]);if rast.size()>64:rast.pop_back()
func _a(q:int)->void:est=q;k=0;gol={};sobre=false
func _suelo()->void:
	var c:=Mapa.ce(p-Vector2(0,3));var q:=M.map.c(c.x,c.y);agua=q in[2,3] and est!=GAN;var ice:=M.hielo.has(c)
	if q==0 and est in[LIB,ATA,CAR,OBJ] and M.map.oc.get(c)==null and not ice:seg=p if M.map.te(c.x,c.y)!=19 else seg
	if est in[GAN,FUE,MUE,CAI] or ice:return
	if q==4 or q==5 or(q in[2,3] and not modo()&NADA):
		if est==DON and h=="joserra":return
		if est==ESQ and k<12:return
		cae(q!=4)
func cae(ag:bool)->void:
	_a(FUE);Snd.sfx("chapuzon" if ag else "caida");M.fx("gota" if ag else "aro",p);hp-=1.;M.nota("caida",self);_rev()
func _rev()->void:
	if hp<=0.:hp=0.;_a(CAI);M.cae_heroe(self)
func _pisa()->void:pass
func _libre()->void:
	if M.quieto():return
	if cd<=0 and pul(G.ESQ):_a(ESQ);cd=22;inv=maxi(inv,13);Snd.sfx("esquiva",-5.);return
	if pul(G.ATQ) or buf>0:
		buf=0
		if pul(G.ATQ) and M.accion(self):return
		if eq("esp")>0:_a(ATA);combo=0;_tajo();return
	if pul(G.DON) and _ini_don():return
	if pul(G.OBJ) and M.usa(self):return
	if pul(G.REL):M.relevo(1);return
	if pul(G.ANT):M.relevo(-1);return
	if pul(G.SIG):M.sig_obj();return
	corre=b&G.ESQ!=0 and eje.length()>.6;var s:=vel()*(1.45 if corre else 1.)*(.62 if agua else 1.)*(.5 if lento>0 else 1.)/60.
	var d:=eje*s
	if hielo>0 and M.hielo.has(Mapa.ce(p-Vector2(0,3))):d=d*1.1
	if d!=Vector2.ZERO:
		var o=M.map.oc.get(Mapa.ce(p+(Vector2(signf(eje.x),0) if absf(eje.x)>absf(eje.y) else Vector2(0,signf(eje.y)))*12.+Vector2(0,-3)));var ch:=mueve(d,modo(),o==null or not o.t in["bloque","bloqueg","puerta","entrada","casa"])
		if ch!=Vector2.ZERO:
			emp+=1
			if emp>13:emp=0;M.empuja(self,Vector2i(int(ch.x),0) if absf(eje.x)>absf(eje.y) else Vector2i(0,int(ch.y)))
		else:emp=0
	else:emp=0
func _tajo()->void:Snd.sfx("tajo%d"%(1+combo%3),-4.);M.voz(h,"ata",.28 if combo<2 else .7);gol={};M.tajo(self)
func alcance()->float:return 27.+eq("esp")*1.5+(4. if combo==2 else 0.)
func _ataca()->void:
	var T:int=dat.t
	if k<T*.6:mueve(f*(1.2 if k<5 else .3),modo(),true)
	if k>=2 and k<=int(T*.75):M.pega(self,p+Vector2(0,-7),alcance(),1.25 if combo<2 else 1.6,ata()*[1.,1.,1.7][combo],"tajo",3.2 if combo<2 else 6.5)
	if pul(G.ATQ):buf=1
	if k>=T:
		if buf and combo<2:
			buf=0;combo+=1;if eje.length()>.2:f=eje.normalized()
			k=0;_tajo()
		elif b&G.ATQ and combo==0:_a(CAR)
		else:buf=0;_a(LIB)
func _carga()->void:
	mueve(eje*vel()*.45/60.,modo(),true);var L:=26 if eq("anillo")==5 else 40
	if k==L:Snd.sfx("cargado");M.fx("aro",p+Vector2(0,-10))
	if not b&G.ATQ:
		if k>=L and nv>=1.:nv-=1.;_a(DON);aire=1;Snd.sfx("giro");M.voz(h,"car",1.)
		else:_a(LIB)
## ------------------------------------------------------------ dones
func _ini_don()->bool:
	aire=0;var c:=1. if h!="fran" else 1.5
	if nv<c:Snd.sfx("no");M.hud.tiembla=12;return false
	if h!="nacho" and h!="joaquin":nv-=c
	_a(DON);para=0;Snd.sfx({fran="alza",jose="embiste",joserra="esquiva",nacho="escudo",joaquin="esprint"}[h]);M.voz(h,"don",.6)
	if h=="joserra":inv=maxi(inv,30)
	return true
func _don()->void:
	if aire==1: ## golpe cargado: remolino
		inv=maxi(inv,2);M.pega(self,p+Vector2(0,-7),40.+eq("esp")*2,7.,ata()*2.2,"giro",7.)
		if k%5==1:M.fx("chispa",p+Vector2.from_angle(k*.5)*24+Vector2(0,-8))
		if k>22:_a(LIB)
		return
	match h:
		"fran":
			z=sin(minf(1.,k/14.)*PI)*13.
			if k<13:mueve(eje*1.1,modo(),true)
			if k==14:M.sacude(6.);Snd.sfx("mazazo");M.fx("boom",p+f*17+Vector2(0,-4));M.pega(self,p+f*17+Vector2(0,-4),34.,7.,ata()*2.3,"mazazo",8.);M.rompe(p+f*17+Vector2(0,-4),30.,"mazazo")
			if k>26:_a(LIB)
		"jose":
			inv=maxi(inv,2)
			if k<26:
				var ch:=mueve(f*3.4,modo(),true);M.pega(self,p+Vector2(0,-6),20.,7.,ata()*1.3,"empujon",10.)
				if k%4==0:M.fx("humo",p)
				if ch!=Vector2.ZERO:M.empuja(self,Vector2i(int(ch.x),0) if absf(f.x)>absf(f.y) else Vector2i(0,int(ch.y)));M.sacude(3.);Snd.sfx("golpe3");k=26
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
	if est==DON and h=="joserra" and aire==0 and cont<=0:cont=110;M.fx("aro",p+Vector2(0,-10));Snd.sfx("contra");M.cong=5;M.texto("¡CONTRA!",p+Vector2(0,-34),Color("80ffb0"));return false
	if inv>0:return false
	var pa:=parando(desde) if tipo!="suelo" else 0
	if pa>0:
		Snd.sfx("para");M.fx("chispa",p+(desde-p).normalized()*10+Vector2(0,-9));v=(p-desde).normalized()*1.6;inv=10
		if pa==2:nv=minf(nmax(),nv+1.);M.cong=4;M.texto("¡PERFECTO!",p+Vector2(0,-34),Color("ffe080"))
		return false
	d*=dat.def*[1.,.85,.7,.55][eq("ropa")]*(.85 if eq("anillo")==6 else 1.)*[.6,1.,1.35][int(G.cfg.dif)]
	hp-=maxf(.5,snappedf(d,.5));inv=78;v=(p-desde).normalized()*3.6;_a(DOL);M.cong=4;M.sacude(3.);Snd.sfx("dolor");M.voz(h,"dol",.8);G.vib(45);M.fx("chispa",p+Vector2(0,-9));M.nota("dolor",self);_rev();return true
func cura(q:float)->void:hp=minf(vmax(),hp+q)
func _caido()->void:
	if M.solo():
		if k==70:M.derrota()
	elif rev>=1.:rev=0.;hp=ceilf(vmax()*.4);_a(LIB);inv=120;Snd.sfx("levanta")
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
			if cd<=0:f=d.normalized();est=ATA;k=0;combo=n%3;M.tajo(self);Snd.sfx("tajo1",-12.)
		else:f=d.normalized();mueve(f*vel()*1.05/60.,AND,true)
	else:
		var i:=5+ix*5
		if i>=J.rast.size():i=J.rast.size()-1 if p.distance_to(J.p)>44. else -1
		if i>=0:
			var q:Vector2=J.rast[i][0];var d:=q-p
			if d.length()>130.:p=q
			elif d.length()>1.:
				p+=d.limit_length(maxf(2.1,d.length()*.12));f=d.normalized() if d.length()>2. else f
			elif J.eje==Vector2.ZERO and n%200==ix*40:f=(J.p-p).normalized()
		z=J.z if J.est==DON and J.h=="fran" else 0.
	var c:=Mapa.ce(p-Vector2(0,3));agua=M.map.c(c.x,c.y)in[2,3];eje=(p-ant)*.8;ulp=ant
func _red()->void: ## el otro jugador: se acerca a la ultima posicion recibida
	p=p.lerp(gan,.35) if p.distance_to(gan)<70. else gan
	if inv>0:inv-=1
	var c:=Mapa.ce(p-Vector2(0,3));agua=M.map.c(c.x,c.y)in[2,3];_rastro()
## ------------------------------------------------------------ dibujo
func pose()->void: ## elige cuadro
	fila=2 if absf(f.x)>=absf(f.y)*.9 else(0 if f.y>0 else 1);fl=fila==2 and f.x<0;var an:=eje.length()>.12
	match est:
		LIB,CAR:
			fr=(2+int(n/(5. if corre else 7.))%4) if an else(0 if n%64<34 else 1)
			if est==LIB and emp>5:fr=15+int(n/8.)%2
			if susto>0 and mod==1:fr=11
		ATA:fr=6+clampi(int(k*3./dat.t),0,2)
		DON:
			if aire==1:fr=7;fila=[0,2,1,2][int(k/2.)%4];fl=int(k/2.)%4==3
			else:fr={fran=12 if k<13 else 8,jose=15+int(k/4.)%2,joserra=17+int(k/3.)%4,nacho=11,joaquin=2+int(n/2.)%4}[h]
		ESQ:fr=17+int(k/3.)%4
		DOL,GAN:fr=9
		OBJ:fr=8
		ENS:fr=13+int(n/12.)%2;fila=0;fl=false
		CAI,MUE:fr=10;fila=2
		FUE:fr=9
	if susto>0 and mod==1 and est==LIB and not an:fr=11
func dib(c:CanvasItem)->void:
	if mod!=2:pose()
	if est==FUE:
		if k<18:var s:=1.-k/18.;c.draw_texture_rect_region(tx,Rect2((p-Vector2(16*s,20*s)).round(),Vector2(32,40)*s),Rect2(fr*32,fila*40,32,40))
		return
	if inv>14 and est!=DON and est!=ESQ and n%6<3 and mod!=1:return
	var q:=(p+Vector2(0,-z)).round()
	if not agua:sombra(c)
	var m:=Color.WHITE
	if est==DOL and k<4:m=Color(0,0,0)
	if est==CAR and k>38 and n%8<4:m=Color(1.3,1.3,.9)
	if cont>0 and n%10<5:m=Color(.7,1.3,.9)
	var det:=f.y<-.3 and fila==1
	if est==ATA and det:_arma(c,q)
	if est==DON and h=="joaquin" and aire==0:
		for i in range(1,4):c.draw_texture_rect_region(tx,Rect2(q-f*i*9-Vector2(16,36),Vector2(-32 if fl else 32,40)),Rect2(fr*32,fila*40,32,40),Color(.7,.4,1,.4-i*.1))
	if agua:
		c.draw_texture_rect_region(tx,Rect2(q-Vector2(16,28),Vector2(-32 if fl else 32,26)),Rect2(fr*32,fila*40,32,26),m);cosa(c,"flotador" if M.est.inv.has("flotador") and est!=GAN else "gota1",q+Vector2(0,-4))
	else:c.draw_texture_rect_region(tx,Rect2(q-Vector2(16,36),Vector2(-32 if fl else 32,40)),Rect2(fr*32,fila*40,32,40),m)
	if est==ATA and not det:_arma(c,q)
	if est==CAR:cosa(c,"esp%d_%d"%[maxi(0,eq("esp")-1),wrapi(roundi(f.angle()/(PI/4)),0,8)],q+f*5+Vector2(0,-9))
	if est==DON and h=="nacho" and aire==0:
		var r:=17.+sin(n*.3);c.draw_arc(q+Vector2(0,-10),r,0,TAU,20,Color(1,.85,.4,.55),2.);cosa(c,"escudo%d"%maxi(1,eq("esc")),q+f*12+Vector2(0,-10))
	if est==ENS and ens!="":cosa(c,ens,q+Vector2(0,-44+minf(k,8)*.4))
	if susto>0 and mod==1 and susto%30>12:cosa(c,"susto",q+Vector2(0,-42))
	if est==CAI and not M.solo():
		c.draw_rect(Rect2(q+Vector2(-12,-30),Vector2(24,4)),Color("180828"));c.draw_rect(Rect2(q+Vector2(-11,-29),Vector2(22*rev,2)),Color("60ffa0"));T.s(c,"¡LEVÁNTAME!",q+Vector2(0,-34),Color("ffd060"),0)
	if nom!="":T.s(c,nom,q+Vector2(0,-40),dat.col.lightened(.4),0)
func _arma(c:CanvasItem,q:Vector2)->void:
	if eq("esp")<=0:return
	var T0:float=dat.t;var a:=f.angle()+lerpf(-1.25,1.25,clampf(k/(T0*.6),0,1))*(1. if combo%2==0 else -1.);cosa(c,"esp%d_%d"%[eq("esp")-1,wrapi(roundi(a/(PI/4)),0,8)],q+Vector2.from_angle(a)*7+Vector2(0,-9))
