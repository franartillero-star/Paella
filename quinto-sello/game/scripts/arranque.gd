class_name Arranque
## Los primeros diez minutos: el susto en el bar, la persecucion del jamon y el camarero. Se aprende jugando, sin un solo cartel
const RU:=[742.4,820.8,738.5,820.4,734.5,819.4,730.5,818.2,727.9,815.5,728.4,811.5,728.8,807.5,728.5,803.5,728.5,799.5,729.9,795.6,733.4,792.8,735.4,789.5,735.5,785.5,734.1,781.5,730.9,777.5,729.5,773.5,728.6,769.5,725.9,766.1,725.4,762.5,727.6,759.4,725.9,761.5,725.4,765.2,728.1,768.6,729.5,772.5,730.4,776.5,733.5,779.5,737.5,782.5,741.5,786.5,745.5,789.9,749.1,793.5,753.5,796.1,757.5,798.1,761.2,800.9,764.6,804.5,768.5,807.9,772.5,810.8,776.1,814.5,776.6,818.5,774.6,822.5,773.6,826.5,773.5,830.5,772.9,834.5,772.9,838.5,774.8,842.5,777.6,846.1,781.5,847.2,785.5,846.9,789.5,847.1,793.5,846.6,797.5,846.4]
static var R_:=PackedVector2Array();static var i_:=0;static var tir:=0;static var gri:=0;static var sus:=false;static var nac:=0;static var ata_:=0;static var tie_:=0;static var est_:=0
static func ruta()->PackedVector2Array:
	if R_.is_empty():for k in RU.size()/2:R_.append(Vector2(RU[k*2],RU[k*2+1])*16.)
	return R_
static func lad(m:Mundo)->Bicho:
	for b in m.E.values():if b.t=="ladrona":return b
	return null
## ---------------------------------------------------------------- en todos los moviles
static func mira(m:Mundo)->void: ## el susto al apagarse la luz, y que boton late
	var es:=m.est;var pas:=int(es.pas)
	if pas==1 and m.map.id=="casas" and m.sala=="bar" and not sus and m.n>50 and G.bot==null and m.j.hud.con.is_empty():sus=true;m.apagon=170;m.X.append(Susto.new(m));m.j.charla.pon("susto",true)
	if pas>3 or pas<1:return
	if pas==2 and m.map.id=="r":
		for p in m.P:
			if p.t=="bote" and p.de==0 and p.p.distance_to(m.yo.p)<64. and m.yo.est==Heroe.LIB:late(m,G.ESQ)
	if pas==3 and m.jefe==null and m.yo.est==Heroe.LIB: ## las sombras: de lejos late el corcho; de cerca, el palo
		var o:=m.cerca(m.yo.p,150.)
		if o:
			if o.p.distance_to(m.yo.p)<36.:
				if ata_<5:late(m,G.ATQ)
			elif o.p.distance_to(m.yo.p)>70. and tie_<3 and m.est.inv.has("escopeta"):late(m,G.OBJ)
	if m.yo.est!=est_:
		est_=m.yo.est
		if est_==Heroe.ATA:ata_+=1
		elif est_==Heroe.OBJ:tie_+=1
	var b:=m.jefe
	if b!=null and b.t=="camarero" and b.hp>0.:
		if b.st!=Bicho.ATUR:
			m.yo.nv=minf(m.yo.nmax(),m.yo.nv+.008)
			if m.yo.nv>=1. and m.yo.est==Heroe.LIB and b.esp<=0:late(m,G.DON)
			gri+=1
			if gri==200 or gri>200 and gri%720==0:m.j.charla.pon("don_"+m.yo.h,true)
		else:late(m,G.ATQ)
static func late(m:Mundo,b:int)->void:m.j.mando.pul[b]=10
static func suelta(m:Mundo)->void: ## quien manda: la ladrona aparece delante del bar
	if m.est.fl.has("jam") or lad(m)!=null:return
	i_=0;tir=70;gri=0;nac=m.n;var R:=ruta();var b:=m.cria("ladrona",R[4]);b.mision="ladrona";b.f=(R[5]-R[4]).normalized();i_=5;m.j.charla.pon("persec",true);Snd.sfx("sombra")
static func ataja(b:Bicho)->void:
	var R:=ruta()
	if i_<R.size()-10:i_=R.size()-10;b.p=R[i_] ## si alguien llega antes a la fuente, aparece por la otra esquina
static func huye(b:Bicho)->void:
	var M:Mundo=Ent.M;var R:=ruta();var h:=M.obj(b.p)
	if h==null:return
	var D:=b.p-h.p;var d:=D.length();var yo:=M.yo;var s:=0.
	if d<70.:s=3.1
	elif d<125.:s=2.35
	elif d<190.:s=1.25
	if i_>=R.size()-11:s=maxf(s,2.1) ## la recta de la fuente la hace sin esperar a nadie
	if b.st==Bicho.ATUR:
		if b.k>40:b.st=Bicho.VAGA
		return
	var a:=Vector2.ZERO
	while i_<R.size() and R[i_].distance_to(b.p)<14.:i_+=1
	if i_>=R.size():
		M.est.fl.jam=1;M.fx("gota",b.p);M.fx("gota",b.p+Vector2(6,-6));Snd.sfx("chapuzon");M.difunde(["son","chapuzon"]) if M.ots.size()>0 else null;M.E.erase(b.id);Net.game(["mue",b.id,1]);M.toca_est();return
	a=(R[i_]-b.p).normalized()
	if s>0.:
		b.p+=a*s;b.f=b.f.slerp(a,.2).normalized() if absf(b.f.angle_to(a))<3. else a;b.z=absf(sin(b.n*.22))*3.;if b.n%9==0:M.fx("polvo",b.p)
	else: ## si te quedas atras, te espera y se rie
		b.f=-D.normalized();b.z=absf(sin(b.n*.12))*8.;if b.n%70==0:M.texto("¡Ji, ji!",b.p+Vector2(0,-46),Color("c8a8ff"));b.son("magia",-9.,1.7)
	tir-=1
	if tir<=0 and s>0. and d>56. and d<185. and i_<R.size()-6:
		tir=int(randf_range(95,140));var w:=(h.p+h.eje*26.-b.p).normalized();M.tira("bote",b.p+w*10.,w*1.95,.5,170);b.son("empuja",-4.);if randi()%2==0:M.j.charla.pon("bote")
static func dib(b:Bicho,e:Lapiz)->void: ## la misma sombra que luego saldra de la fuente, con el jamon a cuestas
	b.gira(b.f,.2);var q:float=b.n*.2;var fr:=int(q)%6;e.sombra(b.p,10.,.42);e.fig("j_camarero",b.p,b.z,b.yaw,fr,(fr+1)%6,fposmod(q,1.),Color.WHITE,Vector4(1,.96,.9,.8) if b.flash>1 else Vector4(.30,.2,.55,.06),1.,.80)
	e.halo(b.p,16.,26.,Color(.55,.35,1.,.14));e.obj("o_marca",b.p,58.+sin(b.n*.1)*2.,b.n*.05)
## ---------------------------------------------------------------- el susto
class Susto extends Ent:
	var k:=0;var A_:=Vector2.ZERO;var B_:=Vector2.ZERO
	func _init(m:Mundo)->void:
		var o:Dictionary=m.map.js.salas["bar"];B_=Vector2(int(o.x)*16+152,int(o.y)*16+150);A_=Vector2(int(o.x)*16+250,int(o.y)*16+62);p=A_;m.sacude(3.);Snd.sfx("apagon");Snd.sfx("ruge",-10.,1.6)
	func upd()->void:
		n+=1;k+=1
		if k<46:return
		var c:=clampf((k-46)/52.,0.,1.);c=c*c*(3.-2.*c);p=A_.lerp(B_,c);z=sin(c*PI)*18.
		if k==46:Snd.sfx("embiste")
		if k%6==0:M.fx("humo",p)
		if k==98:Snd.sfx("puerta") if Snd.st("puerta") else null;M.sacude(4.);fin=true;M.apagon=mini(M.apagon,24)
	func dib(e:Lapiz)->void:
		gira(B_-p if k>=46 else Vector2.DOWN,.2);e.halo(p,20.,40.,Color(.6,.4,1.,.45));e.sombra(p,10.,.4)
		var fr:=6 if k<46 else int(k*.3)%6;e.fig("j_camarero",p,z,yaw,fr,fr,1.,Color(1.5,1.4,1.7),Vector4(.5,.3,1.,.25),minf(1.,k/10.),.9)
