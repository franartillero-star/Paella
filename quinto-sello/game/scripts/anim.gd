class_name Anim extends RefCounted
## Lo que hace un cuerpo: una animacion para todo el, lo que hacia antes (se funde poco a poco) y otra para el tronco si va a lo suyo
var T:Dictionary;var rz:=-1;var L:={};var a:="";var q:=0.;var bu:=true;var fa:=Vector4.ZERO;var fp:=Vector4.ZERO;var vf:=.12;var u:="";var fs:=Vector4.ZERO;var uw:=0.;var ph:=0. ## ph: vueltas de zancada dadas
var ca:=Vector4.ZERO ## la cara: boca, parpados, cejas, sonrisa
var ti:=Vector3.ZERO ## giro del tronco, de la cabeza e inclinacion
var va:=Vector3.ZERO;var vv:=Vector3.ZERO;var lp:=Vector3(1e9,0,0);var ly:=0.;var lf:=-1 ## lo que cuelga (pelo, faldones, panuelos): donde va, a que velocidad, y donde estaba el cuerpo
func cuelga(p:Vector2,z:float,yaw:float)->Vector4: ## un muelle: se queda atras al arrancar y se pasa al frenar
	var k:=Engine.get_process_frames()
	if k!=lf:
		var P:=Vector3(p.x,z,p.y);var d:=P-lp
		if d.length()>40. or k-lf>12:d=Vector3.ZERO;va=Vector3.ZERO;vv=Vector3.ZERO;ly=yaw
		lf=k;lp=P;var g:=wrapf(yaw-ly,-PI,PI);ly=yaw;var o:=Basis(Vector3.UP,-yaw)*(-d*Vector3(1.5,1.1,1.5));o.x-=g*9.;o.y+=absf(d.x)+absf(d.z)*.5;o=o.limit_length(5.5)
		vv=(vv+(o-va)*.11)*.84;va=(va+vv).limit_length(7.)
	return Vector4(va.x,va.y,va.z,0.)
func de(n:String)->Anim:var F:=M3.lee(n);T=F.get("an",{});rz=int(F.get("rz",-1));L=F.get("paso",{});return self
func hay(n:String)->bool:return T.has(n)
func lar(n:String)->int:return int(T[n][1]) if T.has(n) else 1
## n animacion, f cuadro con decimales, bucle; d: cuanto tarda en fundirse con la anterior (pasos)
func pon(n:String,f:float,bucle:=true,d:=8.)->void:
	if not T.has(n):n="idl"
	var v:=_v(n,f,bucle)
	if n!=a:
		if a!="" and d>0.:fp=Vector4(fa.x,fa.y,fa.z,1.-fp.w*.35);vf=1./d
		a=n
	fa=v;fp.w=move_toward(fp.w,0.,vf)
func arriba(n:String,f:float,bucle:=false,w:=1.,d:=7.)->void: ## el tronco
	if n=="" or not T.has(n):uw=move_toward(uw,0.,1./d)
	else:var v:=_v(n,f,bucle);fs=v;u=n;uw=move_toward(uw,w,1./d)
	fs.w=uw*uw*(3.-2.*uw)
func _v(n:String,f:float,bucle:bool)->Vector4:
	var s:int=int(T[n][0]);var c:int=int(T[n][1]);var i:=floori(f);var m:=f-i
	if bucle:return Vector4(s+posmod(i,c),s+posmod(i+1,c),m,0.)
	if i>=c-1:return Vector4(s+c-1,s+c-1,0.,0.)
	return Vector4(s+maxi(i,0),s+clampi(i+1,0,c-1),m if i>=0 else 0.,0.)
func anda(d:float,n:String)->void:ph=fposmod(ph+d/maxf(8.,float(L.get(n,36.))),1.)
func cic(n:String)->float:return ph*lar(n)
