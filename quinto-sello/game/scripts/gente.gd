class_name Gente extends Ent
## Vecinos: los fijos (con historia o misiones) y los que pasean
var id_:="";var sp:="";var nom:="";var fijo:=true;var habla:="";var f:=Vector2.DOWN;var d:=Vector2.ZERO;var k:=0;var fr:=0;var boc:="";var bt:=0;var qi:="";var marca:=false;var ini:=Vector2.ZERO;var alf:=1.;var ult:=-1;var pd:=0.;var ulp_:=Vector2.ZERO;var mie:=0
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
const AN:={"idl":[0,4],"and":[4,8],"hab":[12,4],"bra":[16,2],"sus":[18,2],"cor":[20,8],"ens":[28,3],"dol":[31,2],"cai":[33,3]}
func _an(a:String,i:int)->int:return AN[a][0]+posmod(i,AN[a][1])
func dib(c:CanvasItem)->void:
	octa(f);var mo:=p.distance_to(ulp_)>.05 if not SOM else false
	if not SOM:
		pd+=p.distance_to(ulp_);ulp_=p;fr=_an("sus",int(n/8.)) if mie>0 and not mo else(_an("cor",int(pd/7.4)) if mo and mie>0 else(_an("and",int(pd/4.9)) if mo else(_an("hab",int(n/9.)) if bt>0 else(_an("bra",int(n/20.)) if fijo and n%700>560 else _an("idl",int(n/16.))))))
	sombra(c,false,alf)
	if sp=="gato":var ce:Array=Bicho.IX.gato;lam(c,G.tex("bichos"),Rect2(ce[0]+(int(n/24.)%2)*56,ce[1]+OF[oc]*56,56,56),p,Vector2(28,48),OX[oc],tono(Color.WHITE))
	else:lam(c,G.tex("p_"+sp),Rect2(fr*48,OF[oc]*54,48,54),p,Vector2(24,48),OX[oc],tono(Color.WHITE) if alf==1. else Color(.7,.95,1,alf))
	if SOM:return
	if marca:cosa(c,"marca",p+Vector2(0,-54+sin(n*.12)*2))
	if bt>0 and boc!="":
		var L:=T.lines(boc,130.);var w:=0.
		for l in L:w=maxf(w,T.w(l))
		var r:=Rect2((p+Vector2(-w*.5-5,-52-L.size()*10-5)).round(),Vector2(w+10,L.size()*10+7));c.draw_rect(r.grow(1),Color("180c28"));c.draw_rect(r,Color("fff4dc"));c.draw_colored_polygon(PackedVector2Array([Vector2(p.x-4,r.end.y),Vector2(p.x+4,r.end.y),Vector2(p.x,r.end.y+6)]),Color("fff4dc"))
		for i in L.size():T.s(c,L[i],r.position+Vector2(5,10+i*10),Color("302040"),-1,false)
