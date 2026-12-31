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
	if mie>0:mie-=1
	var pe:=M.cerca(p,74.)
	if pe:
		if mie<=0 and randf()<.6:M.X.append(Efe.new("txt",p+Vector2(0,-46),["¡Ay, ay!","¡Que viene!","¡Socorro!","¡Mi madre!"][randi()%4],Color("fff0a0")))
		mie=90;cha=null;f=(p-pe.p).normalized();d=f*3.4
	if mie>0:
		if mueve(d*.55,AND)!=Vector2.ZERO:d=d.rotated(PI*.45);f=d.normalized()
		return
	if bt>0:d=Vector2.ZERO;return
	if cha!=null: ## de charla con otro
		d=Vector2.ZERO;f=cha.p-p;ct_-=1;if ct_<=0 or cha.cha!=self:cha.cha=null;cha=null
		return
	if k%16==0 and ct_<=0:
		for g in M.N:if g!=self and not g.fijo and g.cha==null and g.ct_<=0 and g.mie<=0 and g.p.distance_to(p)<30. and g.p.distance_to(p)>14.:cha=g;g.cha=self;ct_=300+randi()%500;g.ct_=ct_;return
	if ct_>-1 and cha==null and k%8==0:ct_=maxi(0,ct_-8)
	if k%90==0 or d==Vector2.ZERO and k%30==0:
		if randf()<.16:d=Vector2.ZERO
		else: ## sigue la acera; cruza solo si no hay mas remedio
			var me:=-9.;var b:=d
			for i in 8:
				var u:=Vector2.from_angle(i*PI/4);var x:=Mapa.ce(p+u*22.);var x2:=Mapa.ce(p+u*52.);var v_:=(1.6 if M.map.te(x.x,x.y)!=6 else 0.)+(.9 if M.map.te(x2.x,x2.y)!=6 else 0.)+(1.2 if M.pasa(x2.x,x2.y,AND,self) else -1.)+u.dot(f.normalized())*.9+randf()*.9
				if not M.pasa(x.x,x.y,AND,self):v_-=5.
				if v_>me:me=v_;b=u
			d=b*ri_
	if d!=Vector2.ZERO:
		if mueve(d*.62,AND)!=Vector2.ZERO:d=Vector2.ZERO;k=29
		f=d if d!=Vector2.ZERO else f
var cha:Gente=null;var ct_:=0;var ri_:=randf_range(.8,1.25)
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
		globo(c,p+Vector2(0,-50),boc)
	elif not fijo and cha!=null and int(n/70.+k)%2==0:cosa(c,"bocadillo",p+Vector2(0,-56+sin(n*.1)))
static func globo(c:CanvasItem,q:Vector2,t_:String)->void: ## bocadillo de tebeo
	var L:=T.lines(t_,118.);var w:=0.
	for l in L:w=maxf(w,T.F.get_string_size(l,0,-1,10).x)
	var r:=Rect2((q+Vector2(-w*.5-6,-L.size()*10-8)).round(),Vector2(w+12,L.size()*10+7));var N_:=Color("180c28");var B_:=Color("fff8e8")
	c.draw_rect(Rect2(r.position+Vector2(1,-1),r.size+Vector2(-2,2)),N_);c.draw_rect(Rect2(r.position+Vector2(-1,1),r.size+Vector2(2,-2)),N_);c.draw_rect(r,N_);c.draw_rect(Rect2(r.position+Vector2(1,0),r.size-Vector2(2,0)),B_);c.draw_rect(Rect2(r.position+Vector2(0,1),r.size-Vector2(0,2)),B_);c.draw_rect(Rect2(r.position+Vector2(1,r.size.y-2),Vector2(r.size.x-2,1)),Color("d8c8b8"))
	c.draw_colored_polygon(PackedVector2Array([Vector2(q.x-5,r.end.y),Vector2(q.x+4,r.end.y),Vector2(q.x-1,r.end.y+7)]),N_);c.draw_colored_polygon(PackedVector2Array([Vector2(q.x-4,r.end.y-1),Vector2(q.x+3,r.end.y-1),Vector2(q.x-1,r.end.y+5)]),B_)
	for i in L.size():T.s(c,L[i],r.position+Vector2(6,10+i*10),Color("302040"),-1,false)
