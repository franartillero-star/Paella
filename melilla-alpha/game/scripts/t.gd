class_name T
# Textos y piezas de interfaz en pixel
static var F:={}
static func font(k:String)->FontFile:
	if not F.has(k):
		var f:=(load("res://fonts/%s.woff2"%k) as FontFile).duplicate() as FontFile;f.antialiasing=TextServer.FONT_ANTIALIASING_NONE;f.hinting=TextServer.HINTING_NONE;f.subpixel_positioning=TextServer.SUBPIXEL_POSITIONING_DISABLED;f.force_autohinter=false;F[k]=f
	return F[k]
static func w(k:String,t:String,z:int)->float:
	if k=="txt":k="dia";z=z*5/4 ## la letra de botones es la de dialogos: se distinguen bien 2, 8, Z, 5 y S
	return font(k).get_string_size(t,HORIZONTAL_ALIGNMENT_LEFT,-1,z).x
# al: -1 izquierda, 0 centro, 1 derecha
static func s(c:CanvasItem,k:String,t:String,p:Vector2,z:int,col:=Color.WHITE,al:=-1,ol:=0,olc:=Color(.05,.03,.09))->float:
	if k=="txt":k="dia";z=z*5/4
	var f:=font(k);var W:=w(k,t,z);var q:=Vector2(roundf(p.x-(0. if al<0 else(W*.5 if al==0 else W))),roundf(p.y))
	if ol>0:
		for d in[Vector2(1,0),Vector2(-1,0),Vector2(0,1),Vector2(0,-1),Vector2(1,1),Vector2(-1,1),Vector2(1,-1),Vector2(-1,-1)]:c.draw_string(f,q+d*ol,t,HORIZONTAL_ALIGNMENT_LEFT,-1,z,olc)
		if ol>1:c.draw_string(f,q+Vector2(0,ol+1),t,HORIZONTAL_ALIGNMENT_LEFT,-1,z,olc)
	c.draw_string(f,q,t,HORIZONTAL_ALIGNMENT_LEFT,-1,z,col);return W
static func lines(k:String,t:String,z:int,W:float)->Array:
	var o:=[];var l:=""
	for x in t.split(" "):
		var n:=x if l=="" else l+" "+x
		if w(k,n,z)>W and l!="":o.append(l);l=x
		else:l=n
	if l!="":o.append(l)
	return o
static func ml(c:CanvasItem,k:String,t:String,p:Vector2,z:int,W:float,col:=Color.WHITE,lh:=0,al:=-1,ol:=0)->int:
	var L:=lines(k,t,z,W);var h:=lh if lh else z+3
	for i in L.size():s(c,k,L[i],p+Vector2(0,i*h),z,col,al,ol)
	return L.size()*h
# marco inclinado con remate de azulejo
static func panel(c:CanvasItem,r:Rect2,a:=Color("1c1230"),b:=Color("e8a030"),sk:=6.)->void:
	var P:=PackedVector2Array([r.position+Vector2(sk,0),r.position+Vector2(r.size.x,0),r.end-Vector2(sk,0),Vector2(r.position.x,r.end.y)]);var Q:=PackedVector2Array()
	for x in P:Q.append(x+(x-r.get_center()).sign()*2.)
	c.draw_colored_polygon(Q,Color(.03,.02,.06));var q:=PackedVector2Array()
	for x in P:q.append(x+(x-r.get_center()).sign())
	c.draw_colored_polygon(q,b);c.draw_colored_polygon(P,a)
static func star8(c:CanvasItem,p:Vector2,r:float,col:Color)->void:
	for a in 2:
		var P:=PackedVector2Array()
		for i in 4:P.append(p+Vector2.from_angle(PI*.25*a+PI*.5*i+PI*.25)*r)
		c.draw_colored_polygon(P,col)
static func grad(c:CanvasItem,r:Rect2,a:Color,b:Color,n:=0)->void:
	var m:=n if n else int(r.size.y)
	for i in m:c.draw_rect(Rect2(r.position.x,r.position.y+r.size.y*i/m,r.size.x,ceilf(r.size.y/m)),a.lerp(b,float(i)/maxi(1,m-1)))
