class_name Cuerpo extends Ent
## Un bicho vencido: sale despedido, da con el suelo, rueda, se queda un rato y se deshace en un charco de tinta
var k:=0;var nf:="";var fr:=0;var ca:=0.;var vc:=0.;var ro:=Vector2.RIGHT;var gi:=0.;var esc:=1.;var pu:=false;var al_:=30.;var A_:Anim=null
func _init(b:Bicho)->void:
	t="cuerpo";nf="b_"+b.t;p=b.p;yaw=b.yaw;z=b.z;tej=b.tej;fr=11;hw=4.;hh=5.;var e:Vector2=b.v;v=(e*1.15).limit_length(11.) if e.length()>.5 else -b.f*1.6
	vz=clampf(1.2+v.length()*.22,1.2,3.4);ro=v.normalized();vc=.10+v.length()*.022;gi=randf_range(-.07,.07);al_=maxf(12.,Lapiz.alto(nf))
func upd()->void:
	k+=1
	if z>0. or vz>0.:z+=vz;vz-=.21
	if z<=0.:
		if vz<-.9:
			vz=-vz*.34;v*=.62;son("cae" if al_>24. else "golpe2",-12.);M.fx("polvo",p)
			if not pu:pu=true;M.mancha(p,clampf(al_*.24,4.,11.));M.mancha(p+ro*8.,clampf(al_*.15,3.,7.))
		else:vz=0.
		z=0.;v*=.86
	if v.length()>.12:
		var c_:=mueve(v,AND|VUELA|NADA)
		if c_!=Vector2.ZERO:
			if v.length()>1.6:M.rom.golpe(p+c_*10.,12.,"cuerpo")
			v*=-.25;M.sacude(1.) if k<14 else null
		if z<=.1 and k%3==0 and v.length()>1.:M.mancha(p,randf_range(2.,4.))
	yaw+=gi*minf(1.,v.length()*.4);ca=minf(PI*.5,ca+vc) if ca<PI*.5 else ca
	if k==390:M.mancha(p,clampf(al_*.36,6.,15.),randi()%2)
	if k>390:esc=maxf(.02,1.-(k-390)/60.)
	fin=k>450
func dib(e:Lapiz)->void:
	var g:=sin(minf(1.,ca/(PI*.5))*PI)*2.;e.sombra(p,7.*esc+2.,.34*esc)
	e.fig(nf,p,z+1.5*ca+g-(1.-esc)*2.,yaw,fr,fr,1.,Color(.86,.84,.95).lerp(Color(.25,.18,.36),1.-esc),Vector4(1,.96,.9,.8) if k<4 else Vector4.ZERO,1.,lerpf(.45,1.,esc),ro*ca*.94)
