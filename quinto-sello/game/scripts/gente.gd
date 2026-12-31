class_name Gente extends Ent
## Vecinos: los fijos (con historia o misiones) y los que pasean
var id_:="";var sp:="";var nom:="";var fijo:=true;var habla:="";var f:=Vector2.DOWN;var d:=Vector2.ZERO;var k:=0;var fr:=0;var boc:="";var bt:=0;var qi:="";var marca:=false;var ini:=Vector2.ZERO;var alf:=1.;var ult:=-1
func _init(i:="",s:="",q:=Vector2.ZERO,fij:=true)->void:id_=i;sp=s;p=q;ini=q;fijo=fij;habla=i;hw=4;hh=5;t="gente";k=randi()%100
func upd()->void:
	n+=1;if bt>0:bt-=1
	if fijo:
		if M.yo and M.yo.p.distance_to(p)<40. and bt<=0:f=M.yo.p-p
		elif n%180==0:f=[Vector2.DOWN,Vector2.LEFT,Vector2.RIGHT][randi()%3]
		return
	k+=1
	if bt>0:d=Vector2.ZERO;return
	if k%110==0:d=Vector2.from_angle(randi()%4*PI/2) if randf()<.7 else Vector2.ZERO
	var pe:=M.cerca(p,50.)
	if pe:d=(p-pe.p).normalized()*1.8
	if d!=Vector2.ZERO:
		if mueve(d*.55,AND)!=Vector2.ZERO:d=d.rotated(PI/2)
		f=d
func mira(q:Vector2)->void:f=q-p
func frase()->void:
	var L:Array=Guion.TX.vec.get(sp,[]);if L.is_empty():return
	ult=(ult+1+randi()%maxi(1,L.size()-1))%L.size();boc=L[ult];bt=210;Snd.dice(sp,boc)
func dib(c:CanvasItem)->void:
	var fila:=2 if absf(f.x)>=absf(f.y) else(0 if f.y>0 else 1);var fl:=fila==2 and f.x<0;fr=(2+int(n/8.)%4) if d.length()>.1 and bt<=0 else(0 if n%64<34 else 1);sombra(c,false,alf)
	if sp=="gato":c.draw_texture_rect_region(G.tex("bichos"),Rect2((p-Vector2(12,22)).round(),Vector2(24,24)),Rect2(int(Bicho.IX.gato)*24,(int(n/20.)%2)*24,24,24))
	else:c.draw_texture_rect_region(G.tex("p_"+sp),Rect2((p-Vector2(16,36)).round(),Vector2(-32 if fl else 32,40)),Rect2(fr*32,fila*40,32,40),Color(1,1,1,alf) if alf==1. else Color(.7,.95,1,alf))
	if marca:cosa(c,"marca",p+Vector2(0,-44+sin(n*.12)*2))
	if bt>0 and boc!="":
		var L:=T.lines(boc,130.);var w:=0.
		for l in L:w=maxf(w,T.w(l))
		var r:=Rect2((p+Vector2(-w*.5-5,-44-L.size()*10-5)).round(),Vector2(w+10,L.size()*10+7));c.draw_rect(r.grow(1),Color("180c28"));c.draw_rect(r,Color("fff4dc"));c.draw_colored_polygon(PackedVector2Array([Vector2(p.x-4,r.end.y),Vector2(p.x+4,r.end.y),Vector2(p.x,r.end.y+6)]),Color("fff4dc"))
		for i in L.size():T.s(c,L[i],r.position+Vector2(5,10+i*10),Color("302040"),-1,false)
