class_name T
## Textos y marcos en pixel
static var F:Font=null;static var O:Font=null
const ORO:=Color("f4c050");const CRE:=Color("fff0d0");const GRI:=Color("a8a0c0")
static func ini()->void:
	if F==null:F=load("res://fonts/f.fnt");O=load("res://fonts/o.fnt")
static func w(t:String,z:=1)->float:
	ini();return F.get_string_size(t,HORIZONTAL_ALIGNMENT_LEFT,-1,10*z).x
## al: -1 izquierda, 0 centro, 1 derecha. p.y = linea base
static func s(c:CanvasItem,t:String,p:Vector2,col:=Color.WHITE,al:=-1,borde:=true,z:=1)->float:
	if Ent.SOM:return 0.
	ini();var W:=0. if al<0 else w(t,z)
	c.draw_string(O if borde else F,Vector2(roundf(p.x-(0. if al<0 else(W*.5 if al==0 else W))),roundf(p.y)),t,HORIZONTAL_ALIGNMENT_LEFT,-1,10*z,col);return W
static func lines(t:String,W:float)->Array:
	var o:=[];var l:=""
	for P in t.split("\n"):
		l=""
		for x in P.split(" "):
			var n:String=x if l=="" else l+" "+x
			if w(n)>W and l!="":
				o.append(l);l=x
			else:l=n
		o.append(l)
	return o
static func ml(c:CanvasItem,t:String,p:Vector2,W:float,col:=Color.WHITE,al:=-1,borde:=false,h:=11)->int:
	var L:=lines(t,W)
	for i in L.size():s(c,L[i],p+Vector2(0,i*h),col,al,borde)
	return L.size()*h
## marco con remate de azulejo melillense
static func marco(c:CanvasItem,r:Rect2,a:=Color("241a48"),b:=ORO)->void:
	c.draw_rect(r.grow(1),Color("0c0618"));c.draw_rect(r,b);c.draw_rect(r.grow(-1),Color("0c0618"));c.draw_rect(r.grow(-2),a)
	c.draw_rect(Rect2(r.position+Vector2(2,2),Vector2(r.size.x-4,2)),a.lightened(.16))
	for q in[r.position,Vector2(r.end.x-5,r.position.y),Vector2(r.position.x,r.end.y-5),r.end-Vector2(5,5)]:
		c.draw_rect(Rect2(q-Vector2(1,1),Vector2(7,7)),Color("0c0618"));c.draw_rect(Rect2(q,Vector2(5,5)),b);c.draw_rect(Rect2(q+Vector2(1,1),Vector2(3,3)),Color("2c9080"));c.draw_rect(Rect2(q+Vector2(2,2),Vector2.ONE),CRE)
