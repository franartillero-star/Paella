class_name Mando extends Control
# Mandos tactiles: cruceta flotante y ocho botones que se pueden recolocar
const B:=[["PUÑO",16,"e84a5a",-150,-88,19],["PUÑO+",32,"b81838",-106,-104,21],["PATADA",64,"4a90f0",-134,-44,19],["PATADA+",128,"1c50c0",-88,-58,21],["ESPECIAL",256,"f0a020",-58,-108,20],["SÚPER",512,"a030d0",-34,-66,20],["BLOQUEO",1024,"2aa878",-46,-24,20],["AGARRE",2048,"c86a30",-98,-18,16]]
var oy:=0.;var st:={};var ed:=false;var sel:=-1;var orig:=Vector2.ZERO;var stick:=-1;var cur:=Vector2.ZERO;var home:=Vector2(74,292);var act:=true;signal toca(b:int)
func _ready()->void:set_anchors_preset(PRESET_FULL_RECT);mouse_filter=MOUSE_FILTER_IGNORE;orig=base()
func vw()->float:return get_viewport_rect().size.x
func base()->Vector2:var q=G.cfg.pos.get("X");return Vector2(q[0],360.+q[1]) if q else home
func pos_(i:int)->Vector2:var q=G.cfg.pos.get(B[i][0]);return Vector2(vw()+(q[0] if q else B[i][3]),360.+(q[1] if q else B[i][4]))
func rad(i:int)->float:return B[i][5]*float(G.cfg.bs)
func hitb(p:Vector2)->int:
	var b:=-1;var m:=1e9
	for i in B.size():
		var d:=p.distance_to(pos_(i))-rad(i)
		if d<9. and d<m:m=d;b=i
	return b
func _input(e:InputEvent)->void:
	if not act or not visible:return
	if oy!=0. and(e is InputEventScreenTouch or e is InputEventScreenDrag):e=e.duplicate();e.position.y-=oy
	if e is InputEventScreenTouch:
		G.used_touch=true
		if e.pressed:
			if ed:
				sel=hitb(e.position)
				if sel<0 and e.position.distance_to(base())<60:sel=100
				return
			var b:=hitb(e.position)
			if b>=0:st[e.index]=b;G.vib(8)
			elif e.position.x<vw()*.45 and e.position.y>90 and stick<0:stick=e.index;orig=e.position if e.position.distance_to(base())>38. else base();cur=e.position
		else:
			if ed:sel=-1;G.save();return
			st.erase(e.index)
			if e.index==stick:stick=-1;orig=base()
		_calc()
	elif e is InputEventScreenDrag:
		if ed:
			if sel==100:G.cfg.pos["X"]=[clampf(e.position.x,40,vw()*.45),clampf(e.position.y,120,320)-360.];orig=base()
			elif sel>=0:G.cfg.pos[B[sel][0]]=[clampf(e.position.x,vw()*.45,vw()-14)-vw(),clampf(e.position.y,60,346)-360.]
			queue_redraw();return
		if e.index==stick:
			cur=e.position
			if cur.distance_to(orig)>44.:orig=cur+(orig-cur).normalized()*44.
			_calc()
		elif st.has(e.index):
			var b:=hitb(e.position)
			if b>=0 and b!=st[e.index]:st[e.index]=b;G.vib(6);_calc()
func _calc()->void:
	var v:=0
	for i in st.values():v|=B[i][1]
	if stick>=0:
		var d:=cur-orig
		if d.length()>11.:
			var a:=wrapi(roundi(d.angle()/(PI/4)),0,8);v|=[8,10,2,6,4,5,1,9][a]
	G.touch=v;queue_redraw()
func off()->void:st={};stick=-1;G.touch=0;orig=base();queue_redraw()
func _draw()->void:
	var a:=1. if ed else float(G.cfg.op);var o:=orig;var v:=G.touch
	draw_circle(o,38,Color(.05,.03,.1,a*.45));draw_arc(o,38,0,TAU,32,Color(1,.8,.4,a*.7),1.)
	for i in 4:
		var q:=Vector2.from_angle(i*PI/2);var on:=bool(v&[8,2,4,1][i]);var n:=q.orthogonal();draw_colored_polygon(PackedVector2Array([o+q*33,o+q*21+n*9,o+q*21-n*9]),Color(1,.75,.3,a) if on else Color(1,1,1,a*.55))
	draw_circle((o+(cur-o).limit_length(18.)) if stick>=0 else o,13,Color(.95,.6,.2,a*.8))
	for i in B.size():
		var p:=pos_(i);var r:=rad(i);var on:=bool(v&B[i][1]);var c:=Color(B[i][2]);var k:=c.lightened(.35) if on else c;k.a=a*(1. if on else .8);draw_circle(p,r+1,Color(.03,.02,.06,a*.8));draw_circle(p,r-(1 if not on else 0),k);draw_arc(p,r-3,PI*1.1,PI*1.7,12,Color(1,1,1,a*.6),1.)
		_ico(i,p,Color(1,1,1,minf(1.,a*1.3)));T.s(self,"mini",B[i][0],p+Vector2(0,r-1),8,Color(1,1,1,minf(1.,a*1.2)),0,1)
func _ico(i:int,p:Vector2,c:Color)->void:
	p=p.round()-Vector2(0,3)
	match i:
		0,1:
			var k:=1. if i==0 else 1.35
			for j in 4:draw_rect(Rect2(p+Vector2(-7+j*3.6,-5)*k,Vector2(3,6)*k),c)
			draw_rect(Rect2(p+Vector2(-7,1)*k,Vector2(12,4)*k),c)
		2,3:
			var k:=1. if i==2 else 1.35
			draw_rect(Rect2(p+Vector2(-5,-7)*k,Vector2(5,9)*k),c);draw_rect(Rect2(p+Vector2(-5,1)*k,Vector2(12,4)*k),c)
		4:T.star8(self,p,8,c);draw_circle(p,3,Color(.94,.62,.12,c.a))
		5:for j in 3:draw_colored_polygon(PackedVector2Array([p+Vector2(-8+j*5,6),p+Vector2(-5.5+j*5,-6 if j==1 else -2),p+Vector2(-3+j*5,6)]),c)
		6:draw_colored_polygon(PackedVector2Array([p+Vector2(-7,-7),p+Vector2(7,-7),p+Vector2(7,0),p+Vector2(0,8),p+Vector2(-7,0)]),c)
		7:draw_arc(p+Vector2(-3,0),5,PI*.5,PI*1.9,10,c,2.);draw_arc(p+Vector2(4,0),5,-PI*.5,PI*.9,10,c,2.)
