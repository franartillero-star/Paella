class_name Hud extends Control
## Marcadores, avisos y nombres de zona
var j:Node;var M:Mundo;var tiembla:=0;var av:=[];var zo:="";var zt:=0;var zp:=false;var ca:="";var ct:=0;var jf:Jefe=null;var jv:=1.;var jt:=0;var ot:=0;var con:=[];var ct2:=0;var n:=0;var cap:="";var capt:=0;var cap_n:=0
func _ready()->void:set_anchors_preset(PRESET_FULL_RECT);mouse_filter=MOUSE_FILTER_IGNORE
func aviso(t:String)->void:
	if av.size()>0 and av[-1][0]==t:av[-1][1]=0;return
	av.append([t,0]);if av.size()>3:av.pop_front()
func zona(t:String,_a:bool)->void:zo=t;zt=0 if M==null or M.jue==null or M.jue.on=="" else 999
func calle(t:String)->void:ca=t;ct=0 if M==null or M.jue==null or M.jue.on=="" else 999
func jefe(b)->void:jf=b;jt=0;jv=1.
func obj()->void:ot=0
var du2:=[];var dut:=99 ## banda del ataque de dos
func duo(a:String,b:String,t:String)->void:du2=[a,b,t];dut=0
func _duo(V:Vector2)->void:
	if dut>=64 or du2.is_empty():return
	var k:=1.-pow(1.-minf(1.,dut/9.),3.);var s:=maxf(0.,(dut-50)/14.);var y:=V.y*.20;var x0:=-V.x*(1.-k)+V.x*1.2*s*s;var al:=1.-s;var ca_:Color=Dat.H[du2[0]].col;var cb_:Color=Dat.H[du2[1]].col
	draw_colored_polygon(PackedVector2Array([Vector2(x0-20,y-13),Vector2(x0+V.x*.52,y-13),Vector2(x0+V.x*.48,y+13),Vector2(x0-20,y+13)]),Color(ca_.darkened(.25),.88*al));draw_colored_polygon(PackedVector2Array([Vector2(V.x-x0+20,y-13),Vector2(V.x-x0-V.x*.48,y-13),Vector2(V.x-x0-V.x*.52,y+13),Vector2(V.x-x0+20,y+13)]),Color(cb_.darkened(.25),.88*al))
	for i in 9:var q:=fposmod(i*47.+dut*9.,V.x+60.)-30.;draw_line(Vector2(q,y-12),Vector2(q+26.,y-12),Color(1,1,1,.5*al),.7);draw_line(Vector2(V.x-q,y+12),Vector2(V.x-q-26.,y+12),Color(1,1,1,.5*al),.7)
	T.cara(self,du2[0],Vector2(x0+V.x*.5-108.,y-24.),40.,1,Color(1,1,1,al));T.cara(self,du2[1],Vector2(V.x-x0-V.x*.5+68.,y-24.),40.,1,Color(1,1,1,al),true)
	var z:=14.;while z>8. and T.B.get_string_size(du2[2],0,-1,int(z)).x>140.:z-=1.
	T.h(self,du2[2],Vector2(V.x*.5,y+5),Color(1,.95,.78,al),0,z*(1.+.5*maxf(0.,1.-dut/7.)))
func consigue(ic:String,nm:String,tx:String)->void:con=[ic,nm,tx];ct2=0
func _physics_process(_d:float)->void:
	n+=1;dut+=1;zt+=1;ct+=1;jt+=1;ot+=1;ct2+=1;capt+=1
	if tiembla>0:tiembla-=1
	for a in av:a[1]+=1
	av=av.filter(func(a):return a[1]<190);queue_redraw()
func ico(k:String,q:Vector2,m:=Color.WHITE,t:=16.)->void:T.ico(self,k,q,t,m)
func pild(r:Rect2,a:=.72)->void:T.caja(self,r,Color(0.061,0.080,0.126,a),Color(1,.85,.5,.28*a),r.size.y*.5,2.)
var hv_:=0.;var hg:=0.;var nv_:=0.;var du_:=0.;var pl_:=0.
func _postal(V:Vector2)->void: ## nombre del sitio, en la franja de abajo
	var f:Dictionary=M.foto;var a:=smoothstep(0.,1.,minf(f.n/34.,(M.FT-f.n)/34.));var z:=15.
	if int(G.cfg.gir)<2 and M.posa==null: ## la postal entra y sale por corte, como una foto: la camara no da la vuelta
		var k:=minf(1.,f.n/14.) if f.n<34 else(1.-smoothstep(34.,50.,f.n) if f.n<100 else smoothstep(M.FT-32.,M.FT-18.,f.n)*(1.-smoothstep(M.FT-13.,M.FT-1.,f.n)));draw_rect(Rect2(Vector2.ZERO,V),Color(.02,.03,.05,k))
	draw_rect(Rect2(0,0,V.x,12*a),Color(.02,.03,.05));draw_rect(Rect2(0,V.y-31*a,V.x,31*a),Color(.02,.03,.05));draw_rect(Rect2(0,V.y-31*a-1.,V.x,1.),Color(1,.8,.3,a))
	while z>9. and T.B.get_string_size(f.nom,0,-1,int(z)).x>V.x-40.:z-=1.
	T.h(self,f.nom,Vector2(V.x*.5,V.y-15.+(1.-a)*20.),Color(1,.93,.72,a),0,z);T.s(self,f.lin,Vector2(V.x*.5,V.y-4.5+(1.-a)*20.),Color(.86,.90,.95,a),0);T.rombo(self,Vector2(V.x*.5,V.y-31*a-.5),3.,Color(1,.8,.3,a))
func _draw()->void:
	if M==null or M.yo==null or M.map==null or not j.jugando or j.menu.abierto():return
	var V:=size;var h:=M.yo;var e:=M.est
	if not M.foto.is_empty():_postal(V);return
	if capt<230 and cap!="":
		var a:=clampf(minf(capt/30.,(230-capt)/30.),0,1);var k:=1.-pow(1.-minf(1.,capt/40.),3.);draw_rect(Rect2(0,0,V.x,26*a),Color(0.027,0.038,0.063,a));draw_rect(Rect2(0,V.y-26*a,V.x,26*a),Color(0.027,0.038,0.063,a));draw_rect(Rect2(0,V.y*.5-30,V.x,60),Color(0.042,0.057,0.090,.72*a))
		for s in[-1,1]:draw_rect(Rect2(V.x*.5-V.x*.42*k,V.y*.5+s*29.-.5,V.x*.84*k,1),Color(1,.8,.3,a))
		T.rombo(self,Vector2(V.x*.5,V.y*.5-29.5),4.,Color(1,.8,.3,a));T.rombo(self,Vector2(V.x*.5,V.y*.5+29.),4.,Color(1,.8,.3,a));T.h(self,"CAPÍTULO %d"%cap_n,Vector2(V.x*.5,V.y*.5-10),Color(.45,.95,.85,a),0,10.);var z:=20.
		while z>9. and T.B.get_string_size(cap,0,-1,int(z)).x>V.x-24:z-=1.
		T.h(self,cap,Vector2(V.x*.5,V.y*.5+15),Color(1,.92,.70,a),0,z)
	if j.dlg.act:return
	if M.jue:M.jue.hud(self);if M.jue.fin_>0 or M.jue.on=="esc" and M.jue.bus==M.yo.h and M.jue.cu>0:return
	# vida y nervio
	var vm:=float(h.vmax());hv_=clampf(h.hp/vm,0.,1.);if hg<hv_:hg=hv_
	else:hg=lerpf(hg,hv_,.05)
	nv_=lerpf(nv_,clampf(h.nv/h.nmax(),0,1),.25);var baja:=h.hp<=vm*.25;var gol:=h.inv>0 and n%6<3 and hg>hv_+.02;var o:=Vector2(19,18)
	T.disco(self,h.h,o,14.5,h.dat.col,1 if hg>hv_+.03 else(2 if n%210<7 else 0),Color(1,.6,.6) if gol else Color.WHITE);var W:=clampf(34.+vm*4.6,60.,minf(140.,V.x*(.34 if e.mapa!="des" else .24)));var vc:=Color("f05050") if baja and n%30<18 else Color("58d068") if not baja else Color("c83838")
	var jg:bool=M.jue!=null and M.jue.on!="";if jg:W=clampf(V.x*.5-124.,30.,W) ## jugando, sitio para el marcador
	T.barra(self,Rect2(38,8,W,6.5),hv_,vc,hg)
	if not jg:for i in range(1,int(vm/2.)):draw_rect(Rect2(38+W*i*2./vm-.25,8.5,.5,5.5),Color(0,0,0,.35))
	ico("cana2",Vector2(36.5,11),Color.WHITE,14.);var sx:=sin(n*2.)*2 if tiembla>0 else 0.;var W2:=minf(W*.8,30.+float(h.nmax())*3.)
	T.barra(self,Rect2(38+sx,19,W2,4),nv_,Color("f8c838") if tiembla%6<3 else Color("ff5040"));ico("nervio",Vector2(37+sx,21),Color.WHITE,11.)
	if e.grupo.size()>1 and M.dos>.01 and not jg: ## la fuerza de dos
		var W3:=W2*.8;T.barra(self,Rect2(38,25.5,W3,2.6),M.dos,Color("ff70b8") if M.dos<1. or n%16<8 else Color("ffd0ec"))
		if M.dos>=1. and not G.used_touch:T.s(self,"DE DOS",Vector2(42+W3,29.5),Color(1,.75,.9,.6+.4*sin(n*.15)))
	_duo(V)
	# bolsillo
	var yy:=35.;du_=lerpf(du_,float(e.duros),.2) if absf(du_-float(e.duros))>.6 else float(e.duros);var tx:=str(int(roundf(du_)));var L0:=[["duro0",tx]]
	if e.inv.has("petardos"):L0.append(["petardos",str(int(e.pet))])
	if int(e.llaves.get(M.map.id,0))>0:L0.append(["llave",str(int(e.llaves[M.map.id]))])
	if e.llavon.has(M.map.id):L0.append(["llavon",""])
	var xx:=5.
	for q in L0:var w:=T.w(q[1])+15.;pild(Rect2(xx,yy,w+(2. if q[1]!="" else 0.),11));ico(q[0],Vector2(xx+7,yy+5.5),Color.WHITE,12.);T.s(self,q[1],Vector2(xx+14,yy+9),T.CRE,-1,false);xx+=w+5.
	# la fila de amigos
	var i0:=0
	for q in e.grupo:
		if M.lleva(q):continue
		T.disco(self,q,Vector2(11+i0*15,56),5.6,Dat.H[q].col,0,Color(1,1,1,.92));i0+=1
	if not G.used_touch and e.obj!="":
		pild(Rect2(V.x-28,5,23,23),.8)
		if e.obj!="":
			ico(e.obj,Vector2(V.x-16.5,16.5),Color.WHITE,19.);var c:=M.cuantos(e.obj);if c!=1:T.s(self,str(c),Vector2(V.x-5,28),Color.WHITE,1)
	_plano(V,e)
	# lo de los demas jugadores
	if M.ots.size()>0:
		var y0:=74. if i0>0 else 58.
		for i in M.ots.size():
			var o2:=M.ots[i];var q:=Vector2(13+(i%2)*64,y0+(i/2)*19) if M.ots.size()>1 else Vector2(19,y0);var R:=7. if M.ots.size()>1 else 8.5;var an:=36. if M.ots.size()>1 else 46.
			var l:Net.Link=Net.links.get(o2.pid);var mu:=l!=null and l.mudo>90
			T.disco(self,o2.h,q,R,o2.dat.col,2 if o2.hp<=0. else 0,Color(.5,.5,.55) if mu or o2.lejos else Color.WHITE);T.s(self,_corto(Net.nombre_de(o2.pid)) if M.ots.size()>1 else Net.nombre_de(o2.pid).left(12),q+Vector2(R+3,-1),o2.dat.col.lightened(.45));T.barra(self,Rect2(q.x+R+3,q.y+2,an,3.2),clampf(o2.hp/float(e.vmax),0,1),Color("58d068") if o2.hp>2 else Color("f05050"))
			if Voz.talking(o2.pid):draw_arc(q,R+1.6,0,TAU,20,Color("60ffd0"),1.2,true)
		if Net.role=="cl" and Net.mudo_>90:T.s(self,"RECONECTANDO…",Vector2(V.x*.5,44),Color("ff9060"),0)
	# objetivo
	if ot<330 and not(M.jue and M.jue.on!="") and not M.quieto() and jf==null and M.map.id!="des":
		var a:=clampf(minf(ot/20.,(330-ot)/30.),0,1);var K:=T.gr();var L:=T.lines(Guion.paso()[1],minf(210.,V.x-46.-W-26.-(84. if G.used_touch else 0.)));var w:=0.
		for l in L:w=maxf(w,T.w(l))
		var r:=Rect2(V.x*.5-w*.5-9,6.-(1.-a)*16.,w+22,L.size()*11.*K+6.);if r.position.x<46+W:r.position.x=46+W
		T.caja(self,r,Color(0.070,0.092,0.144,.82*a),Color(1,.8,.35,.55*a),5.,3.);T.rombo(self,Vector2(r.position.x,r.get_center().y),5.,Color(0.049,0.066,0.108,a));T.rombo(self,Vector2(r.position.x,r.get_center().y),3.6,Color(1,.8,.3,a))
		for i in L.size():T.s(self,L[i],r.position+Vector2(11,.5+(1.+i)*11.*K),Color(1,.95,.82,a),-1,false)
		T.gr(false)
	# zona y calle
	if zt<170 and zo!="":
		var a:=clampf(minf(zt/18.,(170-zt)/24.),0,1);var z:=17.;var k:=1.-pow(1.-minf(1.,zt/32.),3.)
		while z>9. and T.B.get_string_size(zo,0,-1,int(z)).x>V.x-172.:z-=1.
		var w:=T.h(self,zo,Vector2(V.x*.5,V.y*.27),Color(1,.92,.70,a),0,z)*.5
		for s in[-1.,1.]:var x0:float=V.x*.5+s*(w*.15);var x1:float=V.x*.5+s*(w+12)*k;draw_line(Vector2(x0,V.y*.27+7),Vector2(x1,V.y*.27+7),Color(1,.8,.3,a),.8);T.rombo(self,Vector2(x1,V.y*.27+7),2.,Color(1,.8,.3,a))
		T.rombo(self,Vector2(V.x*.5,V.y*.27+7),3.4,Color(.25,.78,.70,a))
	if ct<150 and ca!="" and zt>150 and jf==null:var a:=clampf(minf(ct/12.,(150-ct)/30.),0,1);var w:=T.w(ca)+16.;var cx:=V.x*.5;T.caja(self,Rect2(cx-w*.5,V.y-16.+(1.-a)*8.,w,12),Color(.10,.22,.42,.9*a),Color(1,1,1,.75*a),2.5,2.);T.s(self,ca,Vector2(cx,V.y-6.7+(1.-a)*8.),Color(1,1,1,a),0,false)
	# jefe
	if jf and jf.hp>=0.:
		jv=lerpf(jv,jf.hp/jf.mx,.12);var w:=minf(180.,V.x-150);var x:=V.x*.5-w*.5;var y2:=V.y-13. if not G.used_touch else 32.
		var ds:Array=Dat.J[jf.t];var ap:=clampf(jt/50.,0.,1.);T.h(self,ds[0],Vector2(V.x*.5,y2-3),Color("ffdca0"),0,10.);T.barra(self,Rect2(V.x*.5-w*.5*ap,y2+1,w*ap,6),clampf(jf.hp/jf.mx,0,1),Color("e83848"),clampf(jv,0,1))
		for s in[-1,1]:T.rombo(self,Vector2(V.x*.5+s*(w*.5*ap+3),y2+4),5.,T.NOC);T.rombo(self,Vector2(V.x*.5+s*(w*.5*ap+3),y2+4),3.6,T.ORO)
		if jt<200:T.s(self,ds[1],Vector2(V.x*.5,y2+18 if G.used_touch else y2-15),Color(1,1,1,clampf((200-jt)/30.,0,1)),0)
		elif jt>1000 and jt%1100<200:T.s(self,Jefe.T_[jf.t].pista,Vector2(V.x*.5,V.y*.5-52),Color("80ffe0"),0)
	if int(M.est.mis.get("encarni",{s=0}).s)==1 and int(M.est.mis.encarni.get("t",0))>0 and int(M.est.mis.encarni.n)<2:
		var t_:=int(M.est.mis.encarni.t);T.s(self,"CHURROS  %d:%02d"%[t_/60,t_%60],Vector2(V.x*.5,V.y-6.),Color("ff9040") if t_<60 and n%30<15 else T.ORO,0)
	if M.prisa_t>0:
		T.barra(self,Rect2(V.x*.5-40,34,80,4),M.prisa_t/205.,Color("ff9030"))
	# avisos
	var s13:bool=jf==null and not(M.jue and M.jue.on=="bus") ## la 13 tambien lleva su barra abajo
	var bj:=0. if s13 or G.used_touch else(24. if jf!=null and jt>=200 else 40.) ## con mando, la barra del jefe va abajo: lo demas, por encima
	var ys:=V.y-19.-bj;var K:=T.gr();var oc:=[] ## lo ya ocupado: los letreros de los botones se ponen donde no pisen nada
	for i in range(av.size()-1,-1,-1):
		var a:Array=av[i];var al:=clampf(minf(a[1]/10.,(190-a[1])/24.),0,1);var L:=T.lines(a[0],V.x-(206 if G.used_touch else 60));var w:=0.;var cx:=V.x*.5-(21. if G.used_touch else 0.)
		for l in L:w=maxf(w,T.w(l))
		ys-=L.size()*11.*K;var y3:=ys;ys-=6.5;var r:=Rect2(cx-w*.5-5,y3,w+10,L.size()*11.*K+4.);oc.append(r);T.caja(self,r.grow(1.5),Color(0.079,0.098,0.144,.86*al),Color(.35,.85,.78,.5*al),5.,2.)
		for k in L.size():T.s(self,L[k],Vector2(cx,y3+(1.+k)*11.*K),Color(.75,1,.92,al),0,false)
	# conversacion que surge sola
	var c=j.charla.act if j.charla else null
	var pel:=en_faena();if pel and int(G.cfg.boca)==1:c=null
	var qh=_quien(c[0]) if c!=null and jt>0 and G.cfg.sub and not pel else null
	if c!=null and jt>0 and G.cfg.sub and pel and not(G.used_touch and V.x<380.): ## con faena entre manos, la frase va abajo, pequena y sin marco: la accion se ve entera
		var co:Color=Dat.H[c[0]].col.lightened(.5) if Dat.H.has(c[0]) else Color("a0e8dc");var a:=clampf(minf(j.charla.k/7.,(c[3]-j.charla.k)/12.),0.,1.);var hu:=V.x-(196. if G.used_touch else 120.);var L:=T.lines(c[2],minf(hu-22.,250.));var w:=0.
		for l in L:w=maxf(w,T.w(l))
		var cx:=(76.+hu*.5+11.) if G.used_touch else V.x*.5+9.;var y3:=V.y-3.-bj-L.size()*10.5*K if av.is_empty() else ys-L.size()*10.5*K-2.;ys=minf(ys,y3)
		oc.append(Rect2(cx-w*.5-20.,y3-2.,w+25.,L.size()*10.5*K+4.));T.caja(self,oc[-1],Color(.03,.04,.08,.46*a),Color.TRANSPARENT,5.,0.);T.disco(self,c[0],Vector2(cx-w*.5-11.,y3+L.size()*5.25*K),6.5,co,1 if n%12<6 else 0,Color(1,1,1,a))
		for i in L.size():T.s(self,L[i],Vector2(cx,y3+(1.+i)*10.5*K-2.5),Color(co,a),0)
	elif qh!=null: ## la frase, encima de quien la dice
		var co:Color=Dat.H[c[0]].col.lightened(.55);var L:=T.lines(c[2],minf(168.*K,V.x*.5));var w:=0.;var a:=clampf(minf(j.charla.k/7.,(c[3]-j.charla.k)/12.),0.,1.)
		for l in L:w=maxf(w,T.w(l))
		var oq:Vector2=M.vis.a_pan(qh.p+Vector2(0,-qh.z));var x:=clampf(oq.x,w*.5+6.,V.x-w*.5-6.);var y3:=clampf(oq.y-15.-L.size()*10.5*K+(1.-a)*4.,(52. if jf!=null else 30.),V.y-30.-L.size()*10.5*K)
		oc.append(Rect2(x-w*.5-5,y3-1.,w+10,L.size()*10.5*K+4.5));T.caja(self,oc[-1],Color(.04,.05,.09,.50*a),Color(co,.0),4.,0.)
		if absf(oq.x-x)<w*.5:draw_colored_polygon([Vector2(oq.x-3,y3+L.size()*10.5*K+3.4),Vector2(oq.x+3,y3+L.size()*10.5*K+3.4),Vector2(oq.x,y3+L.size()*10.5*K+7.5)],Color(.04,.05,.09,.50*a))
		for i in L.size():T.s(self,L[i],Vector2(x,y3+(1.+i)*10.5*K-1.5),Color(co,a),0)
	elif c!=null and jt>0 and G.cfg.sub:
		var ta:=G.used_touch;var arr:=ta and V.x<380. ## en el movil, entre la cruceta y los botones; si no cabe, arriba
		var L:=T.lines(c[2],minf(V.x-(228. if ta and not arr else 90.),230.));var w:=0.
		for l in L:w=maxf(w,T.w(l))
		w=maxf(w,T.w(Guion.NOM[c[0]]));var hh:=13.+L.size()*11.*K;var x:=roundf(V.x*.5-(w+34)*.5);var y3:=V.y-hh-8. if s13 or G.used_touch else 8. ## con un jefe delante, arriba: abajo se pelea
		if av.size()>0 and (s13 or ta):y3=minf(y3,ys-hh-3.)
		if arr:y3=44. if ct2>=190 or con.is_empty() else 38.+20.+T.lines(con[2],minf(250.,V.x-24)-40).size()*11.*K
		elif ta:x=roundf(76.+(V.x-194.-w-34.)*.5)
		var co:Color=Dat.H[c[0]].col if Dat.H.has(c[0]) else Color("60c0b0")
		if not arr and (s13 or ta):ys=minf(ys,y3)
		oc.append(Rect2(x-2,y3-1,w+40,hh+2));T.caja(self,oc[-1],Color(0.097,0.122,0.180,.90),Color(co.lightened(.2),.75),6.,3.);T.disco(self,c[0],Vector2(x+13,y3+hh*.5),11.,co,1 if n%12<6 else 0);T.s(self,Guion.NOM[c[0]],Vector2(x+30,y3+10),co.lightened(.45))
		for i in L.size():T.s(self,L[i],Vector2(x+30,y3+10.+(1.+i)*11.*K),T.CRE,-1,false)
	# objeto conseguido
	if ct2<190 and con.size()>0:
		var a:=clampf(minf(ct2/12.,(190-ct2)/20.),0,1);var w:=minf(250.,V.x-24);var L:=T.lines(con[2],w-40);var hh:=20.+L.size()*11.*K;var r:=Rect2(V.x*.5-w*.5,minf(V.y*.5+22.,ys-hh-7.) if not G.used_touch else 32.,w,hh);r.position.y+=(1.-a)*14;oc.append(r);T.marco(self,r);ico(con[0],r.position+Vector2(18,hh*.5+sin(n*.1)),Color.WHITE,24.);T.s(self,con[1],r.position+Vector2(34,14),T.ORO)
		for i in L.size():T.s(self,L[i],r.position+Vector2(34,14.+(1.+i)*11.*K),T.CRE,-1,false)
	T.gr(false)
	if e.mapa=="des" and j.des.size()>0:
		T.h(self,"OLEADA %d"%j.des.ola,Vector2(V.x*.5,14),T.ORO,0,12.);T.s(self,j.reloj(j.des.t if not j.mas.mod("rap") else maxf(0.,j.des.lim)),Vector2(V.x*.5,25),Color.WHITE if not j.mas.mod("rap") or j.des.lim>15. else Color("ff6060"),0);if j.des.has("ret"):for i in 3:var me_:bool=int(j.des.ola)>int(j.des.ret.met[i]);draw_circle(Vector2(V.x*.5+(i-1)*13.,33),4.6,Color(.05,.07,.12,.8));draw_circle(Vector2(V.x*.5+(i-1)*13.,33),3.4,Mas.COM[i] if me_ else Color(.3,.33,.42))
	if M.ctx!="" and not M.quieto():
		if G.used_touch:T.s(self,M.ctx,j.mando.pos_(0)+Vector2(0,-j.mando.rad(0)-5),T.ORO,0)
		else:
			var w:=T.w(M.ctx)+24.;var q:=_hueco(w,V.y-34. if s13 else V.y-62.,oc);T.caja(self,Rect2(q,Vector2(w,14)),Color(0.070,0.092,0.144,.85),T.ORO,7.,3.);draw_circle(q+Vector2(9,7),4.6,Color("d84848"),true,-1.,true);T.s(self,"A" if G.pad_seen else "J",q+Vector2(9,10.4),Color.WHITE,0,false);T.s(self,M.ctx,q+Vector2(17,10.6),T.CRE,-1,false)
	var co_:=M.azo.col();var alc:bool=co_!=null and co_.alcanza(M.yo)
	if M.yo.tej>0. and(M.azo.ob.size()>0 or alc) and not M.quieto():
		var tx_:="¡A LA LINTERNA!" if alc else("SALTAR" if M.azo.ob[1]>0. else "¡ABAJO!")
		if G.used_touch:T.s(self,tx_,j.mando.pos_(3)+Vector2(0,-j.mando.rad(3)-4),Color("9cf0ff"),0)
		elif M.ctx=="":var w:=T.w(tx_)+24.;var q:=_hueco(w,V.y-34. if s13 else V.y-62.,oc);T.caja(self,Rect2(q,Vector2(w,14)),Color(0.070,0.092,0.144,.85),Color("9cf0ff"),7.,3.);draw_circle(q+Vector2(9,7),4.6,Color("38a070"),true,-1.,true);T.s(self,"B" if G.pad_seen else "L",q+Vector2(9,10.4),Color.WHITE,0,false);T.s(self,tx_,q+Vector2(17,10.6),T.CRE,-1,false)
func _hueco(w:float,y:float,oc:Array)->Vector2: ## centrado y abajo, pero por encima de lo que ya haya escrito
	var r:=Rect2(size.x*.5-w*.5,y,w,14.)
	for k in 4:
		for o:Rect2 in oc:if r.grow(1.5).intersects(o):r.position.y=o.position.y-16.5
	return r.position
## plano redondo con el objetivo (arriba a la derecha)
var pm:PackedVector2Array=[];var pu:PackedVector2Array=[]
var fa_:=PI*.5 ## hacia donde miras, suavizado
func _plano(V:Vector2,e:Dictionary)->void:
	if not G.cfg.mini or not M.map.ciudad or jf!=null or V.x<300.:return
	var r:=21.;var o:=Vector2(V.x-r-8.-(0. if G.used_touch else 30.),r+8.+(21. if G.used_touch else 0.));var t:=M.map.dibuja_mini();var c:=M.yo.p/16.;var R:=42.;var tam:=Vector2(M.map.w,M.map.h);var gi:float=M.vis.giro;pm.clear();pu.clear()
	draw_circle(o+Vector2(0,1),r+2.4,Color(0.018,0.029,0.054,.45),true,-1.,true);draw_circle(o,r+1.8,T.NOC,true,-1.,true);draw_circle(o,r+1.,T.ORO,true,-1.,true)
	for a in 32:var u:=Vector2.from_angle(a*TAU/32.);pm.append(o+u*r);pu.append((c+u.rotated(-gi)*R)/tam)
	draw_colored_polygon(pm,Color.WHITE if M.map.id=="r" else Color(.82,.64,1.),pu,t);draw_arc(o,r-.6,0,TAU,40,Color(0.015,0.024,0.045,.35),1.4,true)
	var P:=func(q:Vector2)->Vector2:return o+((q-c)*r/R).rotated(gi)
	if M.yo.f.length()>.1:fa_=lerp_angle(fa_,M.yo.f.angle(),.35)
	var d2:=Vector2.from_angle(fa_+gi)
	for k in e.par:var sq=M.map.js.sitios.get(k);if sq!=null:var q:Vector2=P.call(Vector2(sq[0],sq[1]));if q.distance_to(o)<r-3:draw_circle(q,1.8,T.NOC);draw_circle(q,1.2,Color("58b8f0"))
	for w in M.ots:if not w.lejos:var q:Vector2=P.call(w.p/16.);q=o+(q-o).limit_length(r-1);T.flecha(self,q,(w.f.normalized() if w.f.length()>.1 else Vector2.DOWN).rotated(gi),4.,w.dat.col)
	if M.jue:
		for z in M.jue.car:var q:Vector2=P.call(z[2]/16.);if q.distance_to(o)<r-3:draw_circle(q,2.2,T.NOC);draw_circle(q,1.5,Color("ffd040"))
		if M.jue.on=="bus" and M.jue.li:var q:Vector2=P.call(M.jue.li.p/16.);q=o+(q-o).limit_length(r-2.);draw_circle(q,3.6,T.NOC);draw_circle(q,2.7,Color("ff4838"))
		if M.jue.on in["moto","bus"]:
			var s0:=int(M.jue.pro.get(M.yo.h,0.));var ant=null
			for i in range(s0,mini(s0+40,int(M.jue.tot)),2):
				var q:Vector2=P.call(M.jue._en(i)[0]/16.);if q.distance_to(o)>r-2.:break
				if ant!=null:draw_line(ant,q,Color("ffe060"),1.8,true)
				ant=q
	var no:=o+Vector2(0,-r-.5).rotated(gi);draw_circle(no,4.4,T.NOC,true,-1.,true);T.s(self,"N",no+Vector2(0,3.4),Color("ffb0a0"),0,false)
	var g:=Guion.meta()
	if g.size()>1 and g[1]!=null:
		var q:Vector2=P.call(g[1]/16.);var f:=(q-o).length()>r-2.;q=o+(q-o).limit_length(r-1.);var b:=1.+.25*sin(n*.12);T.rombo(self,q,4.4*b,T.NOC);T.rombo(self,q,3.2*b,Color("ff5868"));T.rombo(self,q,1.2*b,Color.WHITE)
		if f:var d:=roundi(g[1].distance_to(M.yo.p)/16.);T.s(self,"%d m"%d,o+Vector2(0,r+10),T.CRE,0)
	T.cono(self,o,d2,r-2.,Color(1,.97,.80));T.flecha(self,o,d2,8.,Color.WHITE)
func en_faena()->bool: ## peleando, jugando o con un jefe delante: nada de bocadillos en medio
	if jf!=null or M.arena.size()>0 or M.jue and M.jue.on!="":return true
	if n%10==0:fae_=M.cerca(M.yo.p,130.)!=null
	return fae_
var fae_:=false
func _quien(k:String): ## el personaje que habla, si esta a la vista
	for h in M.jugs()+M.com:
		if h!=null and h.h==k:
			var o:Vector2=M.vis.a_pan(h.p);var V:=size;return h if o.x>8. and o.x<V.x-8. and o.y>34. and o.y<V.y-4. else null
	return null
static func _corto(s:String)->String:return s if s.length()<=8 else s.get_slice(" ",0).left(8)
