class_name Mando extends Control
## Mandos tactiles: palanca flotante y botones que se pueden mover y agrandar
const B:=[["ATACAR",16,"d84848",-34,-34,20],["OBJETO",32,"4878d8",-78,-22,14.5],["DON",64,"e0a030",-72,-58,14.5],["ESQUIVA",128,"38a070",-30,-78,14.5],["RELEVO",256,"a050d0",-108,-44,11.5],["OTRO",512,"3c5c98",-110,-15,9.5],["MENÚ",1024,"4c3c78",-14,14,10],["MAPA",2048,"4c3c78",-39,14,10],["GIRAR",8192,"4c3c78",-64,14,10],["GESTOS",0,"4c3c78",-89,14,10],["DE DOS",32768,"c04890",-68,-97,15]]
var j:Node;var st:={};var ed:=false;var sel:=-1;var orig:=Vector2.ZERO;var stick:=-1;var gi:=-1;var cur:=Vector2.ZERO;var home:=Vector2(46,132);var man:=0;var ap:=-1;var ao:=Vector2.ZERO;var ac:=Vector2.ZERO ## ap: dedo que apunta con el boton de objeto
const APR:=30.;var pul:={} ## botones que laten: bit -> pasos que les quedan
var rue:=0;var rup:=-1 ## rueda de gestos abierta (pasos que le quedan) y el que se esta tocando
const GE:=[["sal","HOLA"],["ris","RISA"],["bai","BAILE"],["ind","MIRA"],["que","QUEJA"],["chc","CHOCA"]]
func gpos(i:int)->Vector2:return Vector2(size.x*.5+(i-2.5)*34.,52.)
func gesto(i:int)->void:
	rue=0;rup=i;if j.m and j.m.gesto(GE[i][0]):Snd.sfx("menu",-6.)
func _rueda(p:Vector2)->bool:
	if rue<=0:return false
	for i in 6:if p.distance_to(gpos(i))<18.:gesto(i);return true
	rue=0;return false
func _tira()->bool:return j.m!=null and j.m.est is Dictionary and j.m.est.get("obj","") in G.TIRO
func _ready()->void:set_anchors_preset(PRESET_FULL_RECT);mouse_filter=MOUSE_FILTER_IGNORE;orig=home
func base()->Vector2:var q=G.cfg.pos.get("X");return Vector2(q[0],size.y-180.+q[1]) if q else Vector2(home.x,size.y-48)
func pos_(i:int)->Vector2:
	var q=G.cfg.pos.get(B[i][0]);var y:float=q[1] if q else B[i][4];return Vector2(size.x+(q[0] if q else B[i][3]),y if i>=6 and i!=10 else size.y+y)
var gx:=0.
func rad(i:int)->float:return B[i][5]*float(G.cfg.bs)
func hitb(p:Vector2)->int:
	var b:=-1;var m:=1e9
	for i in B.size():
		if i==10 and not ed and not dos_():continue
		var d:=p.distance_to(pos_(i))-rad(i)
		if d<7. and d<m:m=d;b=i
	return b
func dos_()->bool:return j.m!=null and j.m.yo!=null and j.m.dos>=1. and j.m.est.grupo.size()>1
func on()->bool:return ed or j.jugando and G.used_touch and not j.menu.abierto() and not j.dlg.act and (j.m==null or j.m.foto.is_empty())
func toque(e:InputEvent)->bool: ## true si lo ha usado
	if not on():return false
	if e is InputEventScreenTouch:
		if e.pressed:
			if ed:
				sel=hitb(e.position)
				if sel<0 and e.position.distance_to(base())<40:sel=100
				return sel>=0
			if not ed and _rueda(e.position):return true
			var b:=hitb(e.position)
			if b==9 and not ed:rue=0 if rue>0 else 420;G.vib(8);Snd.sfx("menu",-8.);return true
			if b==1 and ap<0 and _tira():ap=e.index;ao=pos_(1);ac=e.position;ao=e.position;G.vib(8)
			elif b>=0:st[e.index]=b;G.vib(8)
			elif e.position.x<size.x*.48 and stick<0:stick=e.index;orig=e.position;cur=e.position
			elif e.position.x>=size.x*.48 and gi<0:gi=e.index;gx=0.
		else:
			if ed:sel=-1;G.save();return true
			st.erase(e.index)
			if e.index==gi:gi=-1
			if e.index==ap: ## soltar despues de apuntar dispara; un toque corto apunta solo
				if G.taim.length()>.2:G.tdir=G.taim;G.tsol=3
				else:G.tapo=1
				ap=-1;G.taim=Vector2.ZERO
			if e.index==stick:stick=-1;orig=base()
		_calc();return true
	if e is InputEventScreenDrag:
		if ed:
			if sel==100:G.cfg.pos["X"]=[clampf(e.position.x,26,size.x*.42),clampf(e.position.y,70,size.y-26)-(size.y-180.)]
			elif sel>=0:var y:=clampf(e.position.y,10,size.y-10);G.cfg.pos[B[sel][0]]=[clampf(e.position.x,size.x*.45,size.x-9)-size.x,y if sel>=6 and sel!=10 else y-size.y]
			return true
		if e.index==ap:
			ac=e.position;var w:=ac-ao;G.taim=w.limit_length(APR)/APR if w.length()>7. else Vector2.ZERO
		elif e.index==gi: ## un dedo en lo despejado de la derecha gira la camara
			gx+=e.relative.x
			if absf(gx)>16. and int(G.cfg.gir)>0 and j.m and j.m.vis:j.m.vis.gira(-e.relative.x*.012) ## solo si se ha elegido en Ajustes, y arrastrando de verdad
		elif e.index==stick:
			cur=e.position
			if cur.distance_to(orig)>26.:orig=cur+(orig-cur).normalized()*26.
			_calc()
		elif st.has(e.index):
			var b:=hitb(e.position)
			if b>=0 and b!=st[e.index] and(b<6 or b==10):st[e.index]=b;_calc()
		return true
	return false
func _calc()->void:
	var v:=0
	for i in st.values():v|=int(B[i][1])
	G.teje=Vector2.ZERO
	if stick>=0:
		var d:=cur-orig;if d.length()>5.:G.teje=d.normalized()*clampf(d.length()/15.,.35,1.);v|=G.dirb(d.normalized())
	G.touch=v
func off()->void:gi=-1;st={};stick=-1;ap=-1;G.taim=Vector2.ZERO;G.touch=0;G.teje=Vector2.ZERO;orig=base()
func _process(_d:float)->void:
	visible=on();if not visible and(st.size()>0 or stick>=0 or ap>=0):off()
	if stick<0:orig=base()
	if rue>0:rue-=1
	for k in pul.keys():pul[k]-=1;if pul[k]<=0:pul.erase(k)
	queue_redraw()
func _draw()->void:
	var a:=1. if ed else float(G.cfg.op);var o:=orig;var M:Mundo=j.m;var tq:=stick>=0
	# palanca
	draw_circle(o,27,Color(0.049,0.066,0.108,a*(.42 if tq else .28)),true,-1.,true);draw_arc(o,27,0,TAU,48,Color(1,.9,.7,a*.55),.9,true);draw_arc(o,18,0,TAU,40,Color(1,1,1,a*.13),.6,true)
	for i in 4:var q:=Vector2.from_angle(i*PI/2);var m:=q.orthogonal();var on_:=tq and G.teje.normalized().dot(q)>.6;draw_colored_polygon(PackedVector2Array([o+q*24.5,o+q*20+m*3.6,o+q*20-m*3.6]),Color(1,.85,.4,a) if on_ else Color(1,1,1,a*.45))
	var k:=(o+(cur-o).limit_length(17.)) if tq else o;draw_circle(k+Vector2(0,1.4),11.6,Color(0.015,0.024,0.045,a*.45),true,-1.,true);draw_circle(k,11,Color(.96,.90,.78,a*.92),true,-1.,true);draw_circle(k-Vector2(0,1.2),9.4,Color(1,.97,.90,a*.9),true,-1.,true);T.rombo(self,k,4.6,Color(.85,.45,.2,a*.75));T.rombo(self,k,2.8,Color(1,.78,.35,a*.95))
	if ap>=0:_aro_mira(minf(1.,a*1.5))
	if rue>0:
		var k_:=minf(1.,rue/20.)*minf(1.,(420-rue)/8.)
		for i in 6:
			var p:=gpos(i);draw_circle(p+Vector2(0,1.6),15.6,Color(.02,.03,.05,.6*k_),true,-1.,true);draw_circle(p,14.6,Color(Color("2c4a70"),.95*k_),true,-1.,true);draw_arc(p,14.6,0,TAU,40,Color(1,.85,.45,.9*k_),1.1,true)
			if j.m and j.m.yo:_muneco(i,p,Color(1,1,1,k_))
			T.s(self,GE[i][1],p+Vector2(0,25),Color(1,.95,.8,k_),0)
	for i in B.size():
		if i==1 and ap>=0:continue
		var p:=pos_(i);var r:=rad(i);var on_:=bool(G.touch&B[i][1]);var c:=Color(B[i][2]);var y:=0. if not on_ else 1.2;var gr:=i<6
		if i==8 and M and M.map and not M.map.ciudad and not ed:continue
		if i==9 and rue>0:on_=true
		if i==10:_dos(p,r,a,y);continue
		if i==4 and M and M.est and M.est.grupo.size()<2 and not ed or i==5 and M and M.est and M.est.inv.size()<2 and not ed:continue
		draw_circle(p+Vector2(0,1.8),r+1.1,Color(0.018,0.029,0.054,a*.62),true,-1.,true);draw_circle(p+Vector2(0,y),r,Color(c.darkened(.35),a*.95),true,-1.,true);draw_circle(p+Vector2(0,y-.9),r-1.1,Color(c.lightened(.25) if on_ else c,a*.95),true,-1.,true)
		if pul.get(B[i][1],0)>0:var la:=fposmod(Engine.get_process_frames()*.03,1.);draw_arc(p,r+2.+la*12.,0,TAU,40,Color(1,.9,.45,(1.-la)*minf(1.,a*1.8)),2.6,true);draw_circle(p+Vector2(0,y),r+1.5,Color(1,.88,.4,.40+.30*sin(Engine.get_process_frames()*.25)),true,-1.,true)
		if gr:draw_circle(p+Vector2(0,y-r*.30),r*.62,Color(1,1,1,a*.13),true,-1.,true)
		draw_arc(p+Vector2(0,y-.6),r-1.8,PI*1.12,PI*1.88,20,Color(1,1,1,a*.62),.9,true)
		if i==2 and M and M.yo:var f:=clampf(M.yo.nv/M.yo.nmax(),0.,1.);draw_arc(p+Vector2(0,y),r+1.4,-PI/2,-PI/2+TAU*f,36,Color(1,.85,.3,minf(1.,a*1.5)),1.6,true)
		_ico(i,p+Vector2(0,y-.4),minf(1.,a*1.6),r)
		if ed:T.s(self,B[i][0],p+Vector2(0,r+9),Color.WHITE,0)
func _dos(p:Vector2,r:float,a:float,y:float)->void: ## aparece al llenarse: las dos caras y a repartir
	var M:Mundo=j.m;var v:float=M.dos if M else 1.
	if ed:T.s(self,B[10][0],p+Vector2(0,r+9),Color.WHITE,0)
	elif M==null or M.yo==null or M.est.grupo.size()<2 or v<.02:return
	if v<1. and not ed:draw_arc(p,r*.52,0,TAU,30,Color(.05,.07,.12,a*.5),2.6,true);draw_arc(p,r*.52,-PI/2,-PI/2+TAU*v,30,Color(1,.55,.8,a),2.,true);return
	var t:=.5+.5*sin(Engine.get_process_frames()*.14);draw_circle(p,r+3.+2.5*t,Color(1,.5,.8,a*.35),true,-1.,true);draw_circle(p+Vector2(0,y),r,Color("7c2460"),true,-1.,true);draw_circle(p+Vector2(0,y-.8),r-1.2,Color("d0509c"),true,-1.,true)
	var o:Heroe=M.pareja_() if M and M.yo else null
	if o:
		for s_ in 2:var h:String=[M.yo.h,o.h][s_];T.cara(self,h,p+Vector2(-r*1.02+s_*r*.66,-r*.72+y),r*1.4,1,Color(1,1,1,minf(1.,a*1.6)),s_==1)
	draw_arc(p+Vector2(0,y),r+1.,0,TAU,40,Color(1,.85,.45,minf(1.,a*1.6)),1.5,true)
func _aro_mira(a:float)->void: ## el boton de objeto hace de segunda palanca
	var p:=ao;var t:=G.taim;var f:=t.length()>.86
	draw_circle(p,APR+3.,Color(.05,.07,.12,a*.42),true,-1.,true);draw_arc(p,APR+1.,0,TAU,52,Color(1,.55,.3,a) if f else Color(1,.9,.7,a*.7),1.6,true);draw_arc(p,APR*.86,0,TAU,48,Color(1,.5,.3,a*.35),.7,true)
	if t!=Vector2.ZERO:var g:=t.angle();draw_arc(p,APR+1.,g-.35,g+.35,14,Color(1,.85,.4,a),3.,true)
	draw_circle(p+t*APR*.8,10.5,Color("ff8048") if f else Color(.96,.90,.78,a*.95),true,-1.,true)
	var M:Mundo=j.m;if M and M.est:T.ico(self,M.est.obj,p+t*APR*.8,18.,Color.WHITE)
const MU:=[ ## monigotes: cabeza, tronco, brazos y piernas de cada gesto
	[[0,-3.5,-4.5,1.5,-4.,5.],[0,-3.5,5.,-9.5,0,0]],[[0,-3.,-3.5,1.5,1.5,2.],[0,-3.,3.5,1.5,-1.5,2.]],[[0,-3.5,-5.5,-7.,-3.,-10.],[0,-3.5,5.5,-1.,4.,3.5]],[[0,-3.5,-4.,2.,-3.,5.],[0,-3.5,9.,-4.5,0,0]],[[0,-3.5,-5.,0.,-1.5,3.],[0,-3.5,5.,0.,1.5,3.]],[[0,-3.5,-4.,2.,-4.,5.],[0,-3.5,4.5,-5.,7.5,-9.5]]]
func _muneco(i:int,p:Vector2,m:Color)->void:
	var s_:=1.+.05*sin(Engine.get_process_frames()*.12+i);var q:=p+Vector2(0,1.);var li:=func(L:Array)->void:draw_polyline(PackedVector2Array(L.map(func(x):return q+x*s_)),m,1.9,true)
	draw_circle(q+Vector2(0,-7.4 if i!=1 else -6.6)*s_,2.9,m,true,-1.,true);li.call([Vector2(0,-4.),Vector2(0,3.)]);li.call([Vector2(-3.4,9.5),Vector2(0,3.),Vector2(3.4,9.5)] if i!=2 else [Vector2(-5.,7.5),Vector2(-2.6,5.),Vector2(0,3.),Vector2(3.,9.5)])
	for L in MU[i]:li.call([Vector2(L[0],L[1]),Vector2(L[2],L[3])]+([Vector2(L[4],L[5])] if L[4]!=0 or L[5]!=0 else []))
	if i==2:draw_circle(q+Vector2(8.,-7.),1.5,m,true,-1.,true);draw_line(q+Vector2(9.2,-7.),q+Vector2(9.2,-11.),m,1.,true)
func _ico(i:int,p:Vector2,a:float,r:float)->void:
	var C:=Color(1,1,1,a);var N_:=Color(0.055,0.076,0.126,a*.6);var M:Mundo=j.m
	match i:
		0:
			if M and M.ctx!="":T.ico(self,"bocadillo" if M.ctx in["HABLAR","LEER"] else "marca",p,r*1.25,C)
			else:T.ico(self,"espada%d"%maxi(1,int(M.est.eq.esp) if M and M.est else 1),p,r*1.45,C)
		1:if M and M.est and M.est.obj!="":
				T.ico(self,M.est.obj,p,r*1.45,C);if M.cuantos(M.est.obj)!=1:T.s(self,str(M.cuantos(M.est.obj)),p+Vector2(r*.62,r*.78),C,0)
		2:
			var h:=M.yo.h if M and M.yo else "fran"
			for b in 2:
				var c:=N_ if b==0 else C;var q:=p+Vector2(0,1.2 if b==0 else 0.)
				match h:
					"fran":T.caja(self,Rect2(q+Vector2(-6,-3),Vector2(12,8)),c,Color.TRANSPARENT,2.5,0.);for k in 4:T.caja(self,Rect2(q+Vector2(-6+k*3.05,-6),Vector2(2.7,6)),c,Color.TRANSPARENT,1.2,0.)
					"jose":T.caja(self,Rect2(q+Vector2(-7.5,-6),Vector2(3.4,12)),c,Color.TRANSPARENT,1.,0.);for k in 2:draw_polyline(PackedVector2Array([q+Vector2(-2+k*4.6,-5.5),q+Vector2(3+k*4.6,0),q+Vector2(-2+k*4.6,5.5)]),c,2.,true)
					"joserra":draw_arc(q,5.6,PI*.1,PI*1.75,24,c,2.1,true);draw_colored_polygon(PackedVector2Array([q+Vector2(1,-9),q+Vector2(8.4,-5),q+Vector2(2.4,-1)]),c)
					"nacho":draw_colored_polygon(PackedVector2Array([q+Vector2(-6,-6),q+Vector2(0,-7.6),q+Vector2(6,-6),q+Vector2(6,.6),q+Vector2(3.4,5),q+Vector2(0,7.6),q+Vector2(-3.4,5),q+Vector2(-6,.6)]),c)
					"joaquin":draw_colored_polygon(PackedVector2Array([q+Vector2(2.4,-8),q+Vector2(-5.4,1.4),q+Vector2(-.6,1.4),q+Vector2(-2.4,8),q+Vector2(5.4,-1.6),q+Vector2(.7,-1.6)]),c)
		3:for b in 2:for q in 2:draw_polyline(PackedVector2Array([p+Vector2(-5.5+q*5.6,-5+1.2*(1-b)),p+Vector2(-.5+q*5.6,1.2*(1-b)),p+Vector2(-5.5+q*5.6,5+1.2*(1-b))]),N_ if b==0 else C,2.1,true)
		4:
			var h:=""
			if M and M.est and M.yo:
				var g:Array=M.est.grupo;var k:=g.find(M.yo.h);for q in range(1,g.size()):if not M.lleva(g[(k+q)%g.size()]):h=g[(k+q)%g.size()];break
			if h!="":T.cara(self,h,p-Vector2(r,r)*.92,r*1.84,0,C)
		5:draw_arc(p,3.8,-PI*.35,PI*1.25,18,C,1.4,true);draw_colored_polygon(PackedVector2Array([p+Vector2(.6,-6.2),p+Vector2(5.4,-3),p+Vector2(.8,-.8)]),C)
		6:for q in 3:T.caja(self,Rect2(p+Vector2(-5,-4.6+q*3.6),Vector2(10,1.9)),C,Color.TRANSPARENT,1.,0.)
		7:T.ico(self,"plano",p,r*1.5,C)
		9:
			draw_circle(p,5.6,C,true,-1.,true);var K_:=Color(B[9][2]).darkened(.3);for s in[-1,1]:draw_circle(p+Vector2(s*2.1,-1.4),.95,K_,true,-1.,true)
			draw_arc(p+Vector2(0,.2),3.2,.35,PI-.35,14,K_,1.2,true)
		8:
			draw_arc(p,5.2,-PI*.80,PI*.45,20,C,1.7,true);var e_:=p+Vector2.from_angle(-PI*.80)*5.2;draw_colored_polygon(PackedVector2Array([e_+Vector2(-3.2,-1.2),e_+Vector2(2.6,-2.6),e_+Vector2(-.2,3.)]),C);draw_circle(p,1.5,C,true,-1.,true)
