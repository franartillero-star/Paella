class_name Mando extends Control
## Mandos tactiles: palanca flotante y botones que se pueden mover y agrandar
const B:=[["ATACAR",16,"d84848",-34,-36,19],["OBJETO",32,"4878d8",-76,-22,14],["DON",64,"e0a030",-70,-58,14],["ESQUIVA",128,"38a070",-30,-78,14],["RELEVO",256,"a050d0",-106,-44,11],["OTRO",512,"3c5c98",-108,-16,9],["MENÚ",1024,"4c3c78",-13,13,10],["MAPA",2048,"4c3c78",-38,13,10]]
var j:Node;var st:={};var ed:=false;var sel:=-1;var orig:=Vector2.ZERO;var stick:=-1;var cur:=Vector2.ZERO;var home:=Vector2(46,132);var man:=0
func _ready()->void:set_anchors_preset(PRESET_FULL_RECT);mouse_filter=MOUSE_FILTER_IGNORE;orig=home
func base()->Vector2:var q=G.cfg.pos.get("X");return Vector2(q[0],size.y-180.+q[1]) if q else Vector2(home.x,size.y-48)
func pos_(i:int)->Vector2:
	var q=G.cfg.pos.get(B[i][0]);var y:float=q[1] if q else B[i][4];return Vector2(size.x+(q[0] if q else B[i][3]),y if i>=6 else size.y+y)
func rad(i:int)->float:return B[i][5]*float(G.cfg.bs)
func hitb(p:Vector2)->int:
	var b:=-1;var m:=1e9
	for i in B.size():
		var d:=p.distance_to(pos_(i))-rad(i)
		if d<7. and d<m:m=d;b=i
	return b
func on()->bool:return ed or j.jugando and G.used_touch and not j.menu.abierto() and not j.dlg.act
func toque(e:InputEvent)->bool: ## true si lo ha usado
	if not on():return false
	if e is InputEventScreenTouch:
		if e.pressed:
			if ed:
				sel=hitb(e.position)
				if sel<0 and e.position.distance_to(base())<40:sel=100
				return sel>=0
			var b:=hitb(e.position)
			if b>=0:st[e.index]=b;G.vib(8)
			elif e.position.x<size.x*.48 and stick<0:stick=e.index;orig=e.position;cur=e.position
		else:
			if ed:sel=-1;G.save();return true
			st.erase(e.index)
			if e.index==stick:stick=-1;orig=base()
		_calc();return true
	if e is InputEventScreenDrag:
		if ed:
			if sel==100:G.cfg.pos["X"]=[clampf(e.position.x,26,size.x*.42),clampf(e.position.y,70,size.y-26)-(size.y-180.)]
			elif sel>=0:var y:=clampf(e.position.y,10,size.y-10);G.cfg.pos[B[sel][0]]=[clampf(e.position.x,size.x*.45,size.x-9)-size.x,y if sel>=6 else y-size.y]
			return true
		if e.index==stick:
			cur=e.position
			if cur.distance_to(orig)>26.:orig=cur+(orig-cur).normalized()*26.
			_calc()
		elif st.has(e.index):
			var b:=hitb(e.position)
			if b>=0 and b!=st[e.index] and b<6:st[e.index]=b;_calc()
		return true
	return false
func _calc()->void:
	var v:=0
	for i in st.values():v|=B[i][1]
	G.teje=Vector2.ZERO
	if stick>=0:
		var d:=cur-orig;if d.length()>5.:G.teje=d.normalized()*clampf(d.length()/15.,.35,1.);v|=G.dirb(d.normalized())
	G.touch=v
func off()->void:st={};stick=-1;G.touch=0;G.teje=Vector2.ZERO;orig=base()
func _process(_d:float)->void:
	visible=on();if not visible and(st.size()>0 or stick>=0):off()
	if stick<0:orig=base()
	queue_redraw()
func _draw()->void:
	var a:=1. if ed else float(G.cfg.op);var o:=orig
	draw_circle(o,25,Color(.05,.03,.1,a*.4));draw_arc(o,25,0,TAU,32,Color(1,.8,.4,a*.7),1.)
	for i in 4:var q:=Vector2.from_angle(i*PI/2);var m:=q.orthogonal();draw_colored_polygon(PackedVector2Array([o+q*22,o+q*16+m*5,o+q*16-m*5]),Color(1,1,1,a*.5))
	draw_circle((o+(cur-o).limit_length(15.)) if stick>=0 else o,9,Color(.95,.6,.2,a*.85))
	for i in B.size():
		var p:=pos_(i).round();var r:=rad(i);var on_:=bool(G.touch&B[i][1]);var c:=Color(B[i][2]);var k:=c.lightened(.35) if on_ else c;k.a=a*(1. if on_ else .82);draw_circle(p,r+1,Color(.03,.02,.06,a*.8));draw_circle(p,r-(0 if not on_ else 1),k);draw_arc(p,r-2,PI*1.1,PI*1.7,10,Color(1,1,1,a*.5),1.);_ico(i,p,minf(1.,a*1.5))
		if ed:T.s(self,B[i][0],p+Vector2(0,r+8),Color.WHITE,0)
func _ico(i:int,p:Vector2,a:float)->void:
	var C:=Color(1,1,1,a);var M:Mundo=j.m
	match i:
		0:
			if M and M.ctx!="":Ent.cosa(self,"bocadillo" if M.ctx in["HABLAR","LEER"] else "marca",p,false,C)
			else:Ent.cosa(self,"espada%d"%maxi(1,int(M.est.eq.esp) if M and M.est else 1),p,false,C)
		1:if M and M.est and M.est.obj!="":
				Ent.cosa(self,M.est.obj,p,false,C);if M.est.obj=="petardos" or int(M.est.inv.get(M.est.obj,1))>1:T.s(self,str(int(M.est.pet) if M.est.obj=="petardos" else int(M.est.inv[M.est.obj])),p+Vector2(10,12),C,0)
		2:
			var h:=M.yo.h if M and M.yo else "fran"
			match h:
				"fran":draw_rect(Rect2(p+Vector2(-6,-4),Vector2(12,7)),C);for q in 4:draw_rect(Rect2(p+Vector2(-6+q*3,-6),Vector2(2,4)),C)
				"jose":draw_rect(Rect2(p+Vector2(-7,-6),Vector2(4,12)),C);draw_colored_polygon(PackedVector2Array([p+Vector2(-1,-6),p+Vector2(7,0),p+Vector2(-1,6)]),C)
				"joserra":draw_arc(p,6,0,PI*1.6,14,C,2.);draw_colored_polygon(PackedVector2Array([p+Vector2(1,-9),p+Vector2(7,-6),p+Vector2(1,-2)]),C)
				"nacho":Ent.cosa(self,"escudo3",p,false,C)
				"joaquin":Ent.cosa(self,"nervio",p,false,C)
		3:for q in 2:draw_polyline(PackedVector2Array([p+Vector2(-5+q*6,-5),p+Vector2(q*6,0),p+Vector2(-5+q*6,5)]),C,2.)
		4:draw_circle(p+Vector2(-3,-2),2.5,C);draw_circle(p+Vector2(4,-2),2.5,C);draw_rect(Rect2(p+Vector2(-6,1),Vector2(6,4)),C);draw_rect(Rect2(p+Vector2(1,1),Vector2(6,4)),C)
		5:draw_arc(p,4,-PI*.3,PI*1.2,10,C,1.5);draw_rect(Rect2(p+Vector2(2,-6),Vector2(3,3)),C)
		6:for q in 3:draw_rect(Rect2(p+Vector2(-5,-4+q*4),Vector2(10,2)),C)
		7:Ent.cosa(self,"plano",p,false,C)
