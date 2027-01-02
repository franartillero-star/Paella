class_name Ent extends RefCounted
## Cualquier cosa que vive en el mundo. p = pies en pixeles, z = altura
static var M:Mundo=null
var id:=0;var t:="";var p:=Vector2.ZERO;var z:=0.;var vz:=0.;var v:=Vector2.ZERO;var hw:=5.;var hh:=6.;var fin:=false;var n:=0;var tej:=0.;var y0:=0. ## tej: a que altura esta el suelo que pisa (azoteas) · y0: lo que va en el aire se apunta con la altura ya restada de p.y; y0 la devuelve al suelo
enum{AND=1,NADA=2,VUELA=4,FANT=8,SALTO=16}
func upd()->void:pass
func son(n_:String,vol:=0.,pit:=1.,pv:=.05)->void:Snd.sfx(n_,vol,pit,pv,p)
func dib(_e:Lapiz)->void:pass
func cabe(q:Vector2,mo:int)->bool:
	var x0:=floori((q.x-hw)/16.);var x1:=floori((q.x+hw-.01)/16.);var ya:=floori((q.y-hh)/16.);var yb:=floori((q.y-.01)/16.)
	for y in range(ya,yb+1):
		for x in range(x0,x1+1):
			if not M.pasa(x,y,mo,self):return false
	return true
## avanza resbalando por las paredes y ayudando a doblar esquinas. Devuelve los ejes en los que ha chocado
func mueve(d:Vector2,mo:=AND,ayuda:=false)->Vector2:
	var ch:=Vector2.ZERO;var L:=maxf(absf(d.x),absf(d.y));var k:=maxi(1,ceili(L/5.));var s:=d/k
	for i in k:
		if s.x!=0.:
			if cabe(p+Vector2(s.x,0),mo):p.x+=s.x
			else:
				ch.x=signf(s.x)
				if ayuda and absf(s.y)<absf(s.x)*.4:
					for e in[-1.,1.]:
						if cabe(p+Vector2(s.x,e*7.),mo) and cabe(p+Vector2(0,e*1.),mo):p.y+=e*minf(1.,absf(s.x));break
		if s.y!=0.:
			if cabe(p+Vector2(0,s.y),mo):p.y+=s.y
			else:
				ch.y=signf(s.y)
				if ayuda and absf(s.x)<absf(s.y)*.4:
					for e in[-1.,1.]:
						if cabe(p+Vector2(e*7.,s.y),mo) and cabe(p+Vector2(e*1.,0),mo):p.x+=e*minf(1.,absf(s.y));break
	return ch
## ------------------------------------------------------------ figura: giro continuo y paso suave entre cuadros
var yaw:=0.;var fa_:=0;var fb_:=-1;var mz_:=1.
func gira(f:Vector2,k:=.30)->void:
	if f.length()>.05:yaw=lerp_angle(yaw,atan2(f.x,f.y),k)
func cuad(f:int,k:=.34)->void: ## pide un cuadro: se llega a el mezclando con el anterior
	if fb_<0:fa_=f;fb_=f;mz_=1.
	elif f!=fb_:fa_=fb_ if mz_>.45 else fa_;fb_=f;mz_=0.
	mz_=minf(1.,mz_+k)
static func ang(a:Vector2,b:Vector2)->float:return absf(a.angle_to(b))

## ------------------------------------------------------------ andar de verdad: las piernas van hacia donde vas y el tronco hacia donde miras
var A:Anim=null;var sv:=Vector2.ZERO;var svp:=Vector2.ZERO;var inc:=Vector2.ZERO;var iv:=Vector2.ZERO;var ras:=false;var gir_:=false;var mar:="idl";var cab:=0.;var rum:=Vector2.DOWN
func golpea_cuerpo(d:Vector2)->void:iv+=d ## el cuerpo acusa el golpe y vuelve solo
func muelle(obj:=Vector2.ZERO,k:=.10,am:=.72)->void:iv=(iv+(obj-inc)*k)*am;inc+=iv;inc=inc.limit_length(.9)
## mv: lo que se ha movido en este paso. f: adonde mira. cor: va a la carrera. Deja en mar la marcha que toca ("" parado)
func zanca(mv:Vector2,f:Vector2,cor:=false,vmx:=2.)->void:
	if mv.length()>22.:mv=Vector2.ZERO
	sv=sv.lerp(mv,.34);var s:=sv.length();var ac:=sv-svp;svp=sv;muelle((ac*1.5).limit_length(.20)+sv*.012,.16,.66);var fy:=atan2(f.x,f.y) if f.length()>.05 else yaw
	if s>.16:
		gir_=false;rum=rum.lerp(sv/s,.07);var my:=atan2(sv.x,sv.y);var di:=absf(angle_difference(fy,my));ras=di>(1.75 if ras else 2.0);var ob:=my+(PI if ras else 0.);var g:=angle_difference(yaw,ob);yaw+=clampf(g*.24,-.30,.30)
		if cor and s>1.55 and not ras:mar="cor"
		elif s>(.72 if mar in["tro","cor"] else .90):mar="tro"
		else:mar="and"
		A.anda(s*(-1. if ras else 1.),mar)
	else:
		var g:=angle_difference(yaw,fy)
		if absf(g)>.62 or gir_ and absf(g)>.07:gir_=true;var q:=clampf(g*.17,-.15,.15);yaw+=q;A.ph=fposmod(A.ph+absf(q)*.16+.006,1.);mar="pas"
		else:gir_=false;mar=""
	yaw=wrapf(yaw,-PI,PI);var tw:=clampf(angle_difference(yaw,fy),-1.25,1.25);A.ti.x=lerpf(A.ti.x,tw if s>.16 or absf(tw)>.05 else 0.,.30)
var bo_:=0.
func gesticula(habla:bool,ri:=0.,ce:=0.)->void: ## la cara mientras se juega: parpadea, mueve la boca al hablar y pone gesto
	var i:=int(get_instance_id()%97);if n%4==0:bo_=randf_range(.15,1.) if habla else 0.
	A.ca=Vector4(lerpf(A.ca.x,bo_,.42),1. if (n+i*53)%(170+i%7*23)<5 else 0.,lerpf(A.ca.z,ce,.12),lerpf(A.ca.w,ri,.12))
func mira_a(q:Vector2,f:Vector2,k:=.09)->void: ## la cabeza busca un punto sin descolgarse del cuerpo
	var d:=q-p;var a:=0.
	if d.length()>6.:a=angle_difference(yaw+A.ti.x,atan2(d.x,d.y));a=0. if absf(a)>2.1 else clampf(a,-1.05,1.05)
	A.ti.y=lerpf(A.ti.y,a,k)
