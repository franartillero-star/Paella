class_name FxV extends Node2D
# Efectos y proyectiles
var J:Dictionary;var tex:Texture2D;var L:=[];var N:=[];var ox:=Vector2.ZERO
func _ready()->void:J=StageV.js("res://ui/fx.json");tex=load("res://ui/fx.png")
func add(n:String,p:Vector2,s:=1.,d:=1,co:=Color.WHITE,rot:=0.)->void:L.append([n,p,0,s,d,co,rot])
func num(t:String,p:Vector2,co:Color)->void:N.append([t,p,0,co])
func upd(o:Vector2)->void:
	ox=o
	for a in L:a[2]+=1
	L=L.filter(func(a):return a[2]<J[a[0]].f.size()*int(J[a[0]].t) if not J[a[0]].l else a[2]<200)
	for a in N:a[2]+=1
	N=N.filter(func(a):return a[2]<44);queue_redraw()
func put(n:String,i:int,p:Vector2,s:=1.,d:=1,co:=Color.WHITE,rot:=0.)->void:
	var F:Array=J[n].f;var a:Array=F[i%F.size()];draw_set_transform(p.round(),rot,Vector2(d,1)*s);draw_texture_rect_region(tex,Rect2(a[4],a[5],a[2],a[3]),Rect2(a[0],a[1],a[2],a[3]),co)
func _draw()->void:
	for a in L:put(a[0],a[2]/int(J[a[0]].t),a[1]+ox,a[3],a[4],a[5],a[6])
	draw_set_transform(Vector2.ZERO)
	for a in N:T.s(self,"num",a[0],a[1]+ox+Vector2(0,-a[2]*.6),8,a[3],0,1)
