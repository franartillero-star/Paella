class_name Efe extends Ent
## Efectos: particulas y estelas dibujadas al momento. bri = se suma a la luz (brillan)
const D:={chispa=14,humo=26,boom=34,aro=24,gota=26,polvo=20,zeta=40,tajo=16,txt=52,hojas=40,brillo=30,anillo=22,polvo2=30,luz=20,corazon=54,humito=34,fogon=9,corcho=9,tinta=26,zas=15,ono=44,nota=70}
var k:=0;var txt:="";var col:=Color.WHITE;var ex:=0;var bri:=false;var lu:=0.;var lc:=Color(1,.8,.5);var B:=[];var giro:=0.;var se:=1.;var ra:=30.;var du:=16;var due:Heroe=null;var ti_:="h" ## ti_: h de lado, v de arriba abajo, u de abajo arriba, t estocada, o vuelta entera
func _init(kind:="",q:=Vector2.ZERO,s:="",c:=Color.WHITE)->void:
	t=kind;p=q;txt=s;col=c;y0=12;tej=M.nivel(q) if M!=null else 0.;du=D.get(kind,20);bri=t in["chispa","boom","aro","tajo","brillo","anillo","luz","fogon","corcho","zas"]
	match t:
		"fogon":lu=150.;lc=Color(1,.78,.42);for i in 5:B.append([Vector2.ZERO,Vector2.ZERO,randf_range(.6,1.)])
		"tinta":for i in 12:B.append([Vector2.ZERO,Vector2(randf_range(-.6,1.9),randf_range(-2.4,-.3)),randf_range(1.2,3.)])
		"zas":lu=110.;lc=Color(1,.88,.55);giro=randf()*TAU;for i in 14:B.append([Vector2.ZERO,Vector2.from_angle(randf()*TAU)*randf_range(2.4,5.6),randf_range(.6,1.)])
		"ono":giro=randf_range(-.20,.20)
		"chispa":lu=44.;for i in 9:B.append([Vector2.ZERO,Vector2.from_angle(randf()*TAU)*randf_range(1.2,3.6),randf_range(.6,1.)])
		"humo":for i in 7:B.append([Vector2(randf_range(-5,5),randf_range(-4,3)),Vector2.from_angle(randf()*TAU)*randf_range(.15,.6)+Vector2(0,-.25),randf_range(3.,6.)])
		"polvo":for i in 3:B.append([Vector2(randf_range(-4,4),randf_range(-2,1)),Vector2(randf_range(-.3,.3),-.12),randf_range(1.6,3.)])
		"humito":B.append([Vector2.ZERO,Vector2(randf_range(-.1,.1),-.22),2.2])
		"polvo2":for i in 12:var a:=TAU*i/12.;B.append([Vector2(cos(a)*8,sin(a)*5),Vector2(cos(a)*1.5,sin(a)*.95),randf_range(2.5,4.5)])
		"boom":lu=130.;lc=Color(1,.72,.38);for i in 16:B.append([Vector2.ZERO,Vector2.from_angle(randf()*TAU)*randf_range(1.,4.4)+Vector2(0,-1.2),randf_range(1.,3.)])
		"aro":lu=60.;lc=Color(.7,.95,1.);for i in 10:B.append([Vector2.from_angle(TAU*i/10.)*8.,Vector2.from_angle(TAU*i/10.)*randf_range(.7,1.4)+Vector2(0,-.4),1.])
		"gota":for i in 11:B.append([Vector2.ZERO,Vector2(randf_range(-1.6,1.6),randf_range(-3.2,-1.4)),randf_range(1.,2.)])
		"hojas":for i in 8:B.append([Vector2(randf_range(-6,6),randf_range(-8,0)),Vector2(randf_range(-1.5,1.5),randf_range(-1.8,-.4)),randf()*TAU])
		"brillo":for i in 8:B.append([Vector2(randf_range(-9,9),randf_range(-10,8)),Vector2(0,randf_range(-.7,-.2)),randf()])
func lw()->float:return 1.-float(k)/du
func upd()->void:
	k+=1;fin=k>=du
	if t=="nota":p+=Vector2(sin(k*.12+giro)*.35,-.55);return
	if t=="ono":
		if k>26:p.y-=.5
		return
	if t=="txt":p.y-=.9*maxf(0.,1.-k/16.);return
	if t=="tajo" and due:p=due.p+Vector2(0,-13)
	for b in B:
		b[0]+=b[1]
		match t:
			"chispa","zas":b[1]*=.84
			"humo","polvo","polvo2","humito":b[1]*=.92
			"boom":b[1]=b[1]*.93+Vector2(0,.11)
			"gota","tinta":b[1]+=Vector2(0,.24)
			"hojas":b[1]=b[1]*.95+Vector2(sin(k*.2+b[2])*.07,.07)
## lo que flota se reparte en el plano que mira a la camara; lo que va por el suelo, tumbado
func _q(e:Lapiz,b:Vector2)->Vector3:return o_+(e.dr*b.x-e.da*b.y)*.0625
var o_:=Vector3.ZERO
func dib(e:Lapiz)->void:
	var u:=float(k)/du;var a:=1.-u;var s0:=p+Vector2(0,y0);o_=Lapiz.v3(s0,y0);var lz:=e.luz
	match t:
		"txt":var h:=40.;e.txt(txt,p+Vector2(0,h),h*1.15+(2. if k<4 else 0.),Color(col.r,col.g,col.b,minf(1.,a*3.)))
		"tajo":_tajo(e) if ti_ in["h","o"] else _tajo2(e)
		"ono":
			var s_:=(1.9-k*.18) if k<5 else 1.+.06*sin(k*.5)*maxf(0.,1.-k/16.);var q:=e.q(p,y0);var m_:=minf(1.,a*3.5);e.c.draw_set_transform(q,giro,Vector2(s_,s_));T.h(e.c,txt,Vector2(0,3),Color(col.r,col.g,col.b,m_),0,8.5);e.c.draw_set_transform(Vector2.ZERO)
		"nota":
			var P:=Lapiz.v3(s0,y0);var m:=Color(col.r,col.g,col.b,minf(1.,a*2.5));e.mota(P,4.4,m);e.cinta(P+(e.dr*1.7)*.0625,P+(e.dr*1.7+e.da*8.)*.0625,1.1,m);e.cinta(P+(e.dr*1.7+e.da*8.)*.0625,P+(e.dr*5.+e.da*5.6)*.0625,1.6,m)
		"zas": ## estrella de tebeo: blanca, amarilla y del color de quien pega
			if k<9:
				var r:float=[13.,25.,30.,28.,24.,19.,14.,9.,5.][k];var c_:=o_+e.w.ojo*.6
				for v_ in 2:
					var R0:=r*(1. if v_==0 else .62);var m:=Color(col.r,col.g*.9,col.b*.6,.95) if v_==0 else Color(1,1,.94);var q0:=c_+e.w.ojo*.05*v_;var N:=10
					for i in N*2:
						var g0:=giro+TAU*i/(N*2);var g1:=giro+TAU*(i+1)/(N*2);var l0:=R0*(1.+.35*sin(i*2.7+giro*3.)) if i%2==0 else R0*.42;var l1:=R0*(1.+.35*sin((i+1)*2.7+giro*3.)) if (i+1)%2==0 else R0*.42
						e.tri(q0,q0+(e.dr*cos(g0)+e.da*sin(g0))*l0*.0625,q0+(e.dr*cos(g1)+e.da*sin(g1))*l1*.0625,m,m,m)
			e.aro(s0,2.,8.+sqrt(u)*30.,2.6*a+.3,Color(col.r,col.g,col.b*.8,a*.8),true)
			for b in B:e.cinta(_q(e,b[0]),_q(e,b[0]-b[1]*3.4),1.7,Color(1,.92,.6,a*b[2]),true,Color(col.r,col.g*.5,col.b*.3,0.))
		"fogon":
			var d:=Vector2.from_angle(giro);var P:=Lapiz.v3(s0,y0+5.);var q0:=Lapiz.v3(d,0.)*16.
			if k<4:
				var L:float=ra*[17.,25.,18.,9.][k];e.mota(P+e.w.ojo*.3,L*1.5,Color(1,.93,.7),3,true);e.mota(P+q0*L*.018,L*.95,Color(1,.72,.3,.9),2,true)
				for i in 5:var g:=Lapiz.v3(d.rotated((i-2)*.24),0.)*16.;e.cinta(P,P+(g+Vector3(0,(i%2)*.18,0))*L*.055*B[i][2],3.*ra,Color(1,.9,.55),true,Color(1,.4,.1,0.))
			for i in 3:e.mota(P+q0*(.35+k*.12+i*.16)+Vector3(0,k*.02*i,0),(4.+k*1.6+i*2.)*ra,Color(.8*lz+.15,.76*lz+.14,.72*lz+.12,.42*a),1)
		"corcho":
			var d:=Vector2.from_angle(giro);var x1:=ra*minf(1.,(k+1)/4.);var x0:=ra*clampf((k-2)/5.,0.,1.);e.cinta(Lapiz.v3(s0+d*x0,y0+5.-x0*.05),Lapiz.v3(s0+d*x1,y0+5.-x1*.08),1.5,Color(1,.9,.6,0.),true,Color(1,.9,.6,.8*a))
			if k<5:e.mota(Lapiz.v3(s0+d*x1,y0+5.-x1*.08),3.,Color(.86*lz+.1,.62*lz+.07,.38*lz),1)
		"tinta":
			var d:=Vector2.from_angle(giro)
			for b in B:if b[0].y<10.:var w:Vector2=s0+d*b[0].x+d.orthogonal()*(b[2]-2.)*b[0].x*.5;e.mota(Lapiz.v3(w,maxf(.5,y0-b[0].y)),b[2]*1.5*(1.-u*.5),Color(.13,.07,.20,.95),1)
		"chispa":
			if k<5:
				var r:float=[15.,19.,12.,6.,3.][k];e.mota(o_+e.w.ojo*.4,r*2.,Color(1,.96,.8)*col,3);e.mota(o_+e.w.ojo*.4,r*2.6,Color(1,.8,.4,.9)*col,2,true)
			for b in B:var q:=_q(e,b[0]);e.cinta(q,_q(e,b[0]-b[1]*3.),1.3,Color(col.r,col.g*.86,col.b*.5,a*b[2]),true,Color(col.r,col.g*.5,col.b*.2,0.))
		"corazon":
			var q:=_q(e,Vector2(sin(k*.13+p.x)*3.,-k*.5-4.));var m:=Color(1,.30,.42,minf(1.,a*2.5));for w in[[-1.6,-1.,4.],[1.6,-1.,4.],[0.,.8,3.6],[0.,2.4,2.]]:e.mota(q+(e.dr*w[0]-e.da*w[1])*.0625,w[2],m,1)
		"humito":e.mota(_q(e,B[0][0]),4.+u*9.,Color(.62*lz,.62*lz,.68*lz,.34*a),1)
		"humo","polvo","polvo2":
			for b in B:
				var s:float=b[2]*(.6+u*1.2)*(1.-maxf(0.,u-.6)*2.);if s<.5:continue
				var g:=Color(.93*lz,.90*lz,.95*lz,.58*a+.10)*col if t=="humo" else Color(.84*lz,.74*lz,.60*lz,.50*a);e.mota(_q(e,b[0]) if t!="polvo2" else Lapiz.v3(p+Vector2(b[0].x,b[0].y*1.5),2.+u*5.),s*2.,g,1)
		"boom":
			if k<7:e.mota(o_+e.w.ojo*.5,(12.+k*4.6)*2.,Color(1,.85,.45,1.-k*.1),2,true);e.mota(o_+e.w.ojo*.5,(5.+k*2.)*2.,Color(1,1,.92),1)
			e.halo(s0,y0,44.,Color(1,.5,.15,.8*a));e.aro(s0,1.5,10.+u*48.,4.*a+.8,Color(1,.65,.25,a*.8),true)
			for i in B.size():
				var b:Array=B[i]
				if i%2:var g:=lerpf(.55,.16,u)*lz;e.mota(_q(e,b[0]*.8+Vector2(0,-u*10.)),(4.+b[2]*3.5)*(1.-u*.3),Color(g*1.1,g,g,.75*a),1)
				else:var m:=Color(1,.9,.5).lerp(Color(.9,.2,.1),u);m.a=minf(1.,a*1.6);e.mota(_q(e,b[0]),b[2]*(2.4-u),m,0,true)
		"aro":
			e.aro(s0,2.,6.+sqrt(u)*32.,2.6*a+.4,Color(col.r*.8,col.g,col.b,a),true);e.aro(s0,10.,3.+u*20.,1.4,Color(col.r*.7,col.g*.9,col.b,a*.6),true)
			for b in B:e.mota(_q(e,b[0]),2.,Color(1,1,1,a),0,true)
		"anillo":e.aro(s0,2.,4.+sqrt(u)*(ra if ra>0. else 90.),2.4,Color(col.r,col.g,col.b,a),true)
		"gota":
			e.aro(s0,1.,3.+u*17.,1.5,Color(.85,.97,1.,a*.8))
			for b in B:if b[0].y<8.:e.mota(_q(e,b[0]),b[2]*1.3,Color(.72,.90,1.,minf(1.,a*1.6)))
		"hojas":for b in B:var c_:Color=[Color("7c9a44"),Color("98a850"),Color("586c34")][int(b[2]*9)%3];e.mota(_q(e,b[0]),2.8 if int(k*.3+b[2])%2 else 1.8,Color(c_.r*lz,c_.g*lz,c_.b*lz,minf(1.,a*2.)))
		"brillo":for b in B:var h:=sin(clampf(u*1.6-b[2]*.6,0.,1.)*PI);if h>.05:e.mota(_q(e,b[0]),h*8.,Color(col,1.),3)
		"zeta":e.obj("o_zeta",p+Vector2(sin(k*.12)*3,y0),14.+k*.4,0.,Color(1,1,1,a))
func _tajo(e:Lapiz)->void: ## media luna que barre a la altura de la cintura y se deshace
	var v:=clampf(float(k)/(du*.55),0.,1.);v=1.-(1.-v)*(1.-v);var ap:=(1.30 if ti_=="h" else 2.9) if not ex else 2.6;var a1:=giro-ap*se;var a2:=giro+(-ap+2.*ap*v)*se;var d:=clampf(1.-(float(k)-du*.4)/(du*.6),0.,1.);if d<=0.:return
	var co:=lerpf(a1,a2,1.-d);var N:=18;var A0:=Vector3.ZERO;var B0:=Vector3.ZERO;var K0:=0.;var o:=p+Vector2(0,13)
	for i in N+1:
		var h:=float(i)/N;var an:=lerpf(co,a2,h);var g:=sin(h*PI*.62+.10)*ra*.60*(.4+.6*d);var w:=Vector2.from_angle(an);var al:=15.+3.*sin((an-giro)*1.2)*se;var A:=Lapiz.v3(o+w*(ra+3.),al);var b:=Lapiz.v3(o+w*maxf(4.,ra+3.-g),al-2.);var q:=h*h*.95*d
		if i>0:
			var c1:=Color(col.r,col.g,col.b,q);var c0:=Color(col.r,col.g,col.b,K0);var z0:=Color(col.r*.5,col.g*.6,col.b,0.);e.tri(A0,A,b,c0,c1,z0,true);e.tri(A0,b,B0,c0,z0,z0,true);e.cinta(A0,A,1.5,Color(1,1,1,K0*.95))
		A0=A;B0=b;K0=q
func _tajo2(e:Lapiz)->void: ## la media luna de pie (de arriba abajo o al reves) y la estocada
	var v:=clampf(float(k)/(du*.5),0.,1.);v=1.-(1.-v)*(1.-v);var d:=clampf(1.-(float(k)-du*.4)/(du*.6),0.,1.);if d<=0.:return
	var o:=p+Vector2(0,13);var w:=Vector2.from_angle(giro)
	if ti_=="t": ## un chorro recto con tres hebras
		var L1:=ra*1.35*v;var L0:=ra*1.35*(1.-d)*.9+4.;var s_:=w.orthogonal()
		for i in 5:
			var x:=(i-2)*3.2*d;var q:=1.-.18*absf(i-2.);e.cinta(Lapiz.v3(o+w*L0+s_*x*1.5,15.+absf(x)*.3),Lapiz.v3(o+w*L1*q+s_*x*.3,15.),(3.4-absf(i-2.))*d+.4,Color(col.r,col.g,col.b,0.),true,Color(1,1,1,.95*d) if i==2 else Color(col.r,col.g,col.b,.7*d))
		e.aro(o+w*L1*.72,14.,3.+k*.8,1.4,Color(col.r,col.g,col.b,d*.7),true);return
	var a1:=2.0;var a2:=-.45;if ti_=="u":a1=-.55;a2=1.9
	var co:=lerpf(a1,lerpf(a1,a2,v),1.-d);var fi:=lerpf(a1,a2,v);var N:=16;var A0:=Vector3.ZERO;var B0:=Vector3.ZERO;var K0:=0.
	for i in N+1:
		var h:=float(i)/N;var an:=lerpf(co,fi,h);var g:=sin(h*PI*.62+.10)*ra*.60*(.4+.6*d);var r1:=ra+2.;var r0:=maxf(4.,r1-g);var A:=Lapiz.v3(o+w*cos(an)*r1,maxf(1.,14.+sin(an)*r1));var b:=Lapiz.v3(o+w*cos(an)*r0,maxf(1.,14.+sin(an)*r0));var q:=h*h*.95*d
		if i>0:
			var c1:=Color(col.r,col.g,col.b,q);var c0:=Color(col.r,col.g,col.b,K0);var z0:=Color(col.r*.5,col.g*.6,col.b,0.);e.tri(A0,A,b,c0,c1,z0,true);e.tri(A0,b,B0,c0,z0,z0,true);e.cinta(A0,A,2.2,Color(1,1,1,K0*.95),true)
		A0=A;B0=b;K0=q
