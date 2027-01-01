class_name Gente extends Ent
## Vecinos: los fijos (con historia o misiones) y los que pasean
var id_:="";var sp:="";var nom:="";var fijo:=true;var habla:="";var f:=Vector2.DOWN;var d:=Vector2.ZERO;var k:=0;var fr:=0;var boc:="";var bt:=0;var qi:="";var marca:=false;var ini:=Vector2.ZERO;var alf:=1.;var ult:=-1;var pd:=0.;var ulp_:=Vector2.ZERO;var mie:=0
var vg:=Vector2.ZERO;var qn_:=-1;var pl:="";var pi:=0;var via:={};var si:={};var ca_:=[];var dentro:=false;var es_:=0;var ge_:="";var gk_:=0;var gn_:=0
func responde(g:String,h:Heroe,esp:int)->void: ## alguien le hace un gesto: contesta como le sale
	ge_={sal="sal",ris="ris",bai="bai",que="que",ind="idl",chc="apl"}.get(g,"idl");gk_=-esp;gn_=160 if g!="bai" else 420;f=h.p-p
	if randf()<.62 and bt<=0:var L:Array=Guion.GS.get(g,[]);if L.size()>0:boc=L[randi()%L.size()];bt=170+esp
func anda_(w:Vector2)->Vector2: ## coge y pierde velocidad poco a poco
	vg=vg.move_toward(w,.07 if mie<=0 else .30);return mueve(vg,AND) if vg.length()>.03 else Vector2.ZERO
func _init(i:="",s:="",q:=Vector2.ZERO,fij:=true)->void:id_=i;sp=s;p=q;ini=q;fijo=fij;habla=i;hw=4;hh=5;t="gente";k=randi()%100
func upd()->void:
	n+=1;if bt>0:bt-=1
	if ge_!="":
		gk_+=1;if gk_>gn_ or mie>0:ge_=""
		elif gk_>=0:d=Vector2.ZERO;anda_(d);return
	if fijo:
		if Barrio.vive(self) or dentro:return
		vg=Vector2.ZERO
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
		if anda_(d*.55)!=Vector2.ZERO:d=d.rotated(PI*.45);f=d.normalized()
		return
	if bt>0:d=Vector2.ZERO;anda_(d);return
	if cha!=null: ## de charla con otro
		d=Vector2.ZERO;anda_(d);f=cha.p-p;ct_-=1;if ct_<=0 or cha.cha!=self:cha.cha=null;cha=null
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
		if anda_(d*.62)!=Vector2.ZERO:d=Vector2.ZERO;k=29
		f=vg if vg.length()>.1 else f
	else:anda_(Vector2.ZERO)
var cha:Gente=null;var ct_:=0;var ri_:=randf_range(.8,1.25)
func mira(q:Vector2)->void:f=q-p
func frase()->void:
	var L:Array=Guion.TX.vec.get(sp,[]).duplicate();var X_:=[] ## lo de siempre y lo del dia: la hora, el tiempo y la fiesta
	for q in M.j.charla.temas():X_+=Guion.TX.vec.get(sp+"+"+q[0],[])
	X_+=Barrio.debe(M,sp,Barrio.animo(M,M.zona_n)) if M.map.id=="r" else([] if Barrio.abierto(M.sala,float(M.est.hora)) else Guion.TX.vec.get(sp+"+cerrado",[]))
	L+=X_;if L.is_empty():return
	var D:Array=DI.get(sp,[]);var N_:=L.filter(func(x):return not x in D)
	if N_.is_empty():DI[sp]=D.slice(-2);N_=L.filter(func(x):return not x in DI[sp]);if N_.is_empty():N_=L
	var Y_:=N_.filter(func(x):return x in X_);if Y_.size()>0 and randf()<.6:N_=Y_
	di(N_[randi()%N_.size()])
	if not DI.has(sp):DI[sp]=[]
	DI[sp].append(boc)
func di(t_:String)->void:boc=t_;bt=210+maxi(0,boc.length()-60);Snd.dice(sp,boc)
static var DI:={} ## lo que cada vecino ya ha contado
func dib(e:Lapiz)->void:
	if dentro:return
	e.sombra(p,6.5,.42*alf);var H:=42.
	if sp=="gato":gira(f,.16);e.fig("b_gato",p,0.,yaw,int(n/24.)%2,int(n/24.+1)%2,fposmod(n/24.,1.));H=22.
	else:
		if A==null:A=Anim.new().de("p_"+sp);ulp_=p
		if qn_!=M.n or M.quieto():
			qn_=M.n;zanca(p-ulp_,f,false);ulp_=p;var mo:=mar in["and","tro","cor"]
			if mo:A.pon("tro" if mar!="and" else "and",A.cic("tro" if mar!="and" else "and"),true,10.)
			elif ge_!="" and gk_>=0:A.pon(ge_,gk_/7.,true,9.)
			elif mie>0:A.pon("sus",n/7.,true,6.)
			elif mar=="pas":A.pon("pas",A.cic("pas"),true,8.)
			elif bt>0:A.pon("hab",n/10.,true,12.)
			elif cha!=null:A.pon("hab" if int((n+k)/170.)%2==int(get_instance_id()%2) else "idl",n/12.,true,16.)
			elif fijo and Barrio.come(self):A.pon("hab",n/16.,true,16.)
			elif n%700>560 and fijo:A.pon("bra",n/24.,true,16.)
			else:A.pon("idl",(n+k)/21.,true,14.)
			var q:=Vector2.INF
			if cha!=null:q=cha.p
			elif M.yo and M.yo.p.distance_to(p)<74.:q=M.yo.p
			if q!=Vector2.INF:mira_a(q,f,.07)
			else:A.ti.y=lerpf(A.ti.y,.45*sin(n*.009+k)*float(sin(n*.0031+k)>0.),.05)
		gesticula(bt>0 or A.a=="hab",.8 if ge_ in["ris","sal","bai","apl"] and gk_>=0 else .15,-1. if mie>0 else 0.)
		e.cuerpo("p_"+sp,p,0.,yaw,A,Color.WHITE,Vector4.ZERO if alf==1. or M.map.id=="r" else Vector4(.5,.9,1.,.35),alf,1.,inc)
		if fijo and Barrio.come(self):e.obj("i_bocata",p+Vector2(sin(yaw),cos(yaw))*6.5,23.+2.*maxf(0.,sin(n*.045)),yaw,Color.WHITE,.8)
		H=e.alto("p_"+sp)
	if marca:e.obj("o_marca",p,H+13.+sin(n*.12)*2.,n*.05)
	if bt>0 and boc!="":globo(e.c,e.q(p,H+4.),boc,e.q(M.yo.p,12.))
	elif not fijo and cha!=null and int(n/70.+k)%2==0:e.obj("o_bocadillo",p,H+9.+sin(n*.1),e.w.giro)
static func globo(c:CanvasItem,q:Vector2,t_:String,yo:=Vector2(-999,-999))->void: ## bocadillo; se aparta a un lado si iba a tapar al protagonista
	var K:=T.gr();var L:=T.lines(t_,112.*K);var w:=0.
	for l in L:w=maxf(w,T.w(l)*.834)
	var r:=Rect2(q+Vector2(-w*.5-6,-L.size()*9.*K-10.),Vector2(w+12,L.size()*9.*K+6.));var V_:=c.get_viewport_rect().size;r.position.x=clampf(r.position.x,3.,maxf(3.,V_.x-r.size.x-3.));r.position.y=maxf(3.,r.position.y)
	if r.grow_individual(8,12,8,14).has_point(yo):r.position.x=yo.x+10. if (yo.x<=q.x or yo.x-10.-r.size.x<3.) and yo.x+10.+r.size.x<V_.x-3. else yo.x-10.-r.size.x
	T.caja(c,r,Color(1.,.975,.92,.97),Color("2a1c38"),4.,2.5);var x:=clampf(q.x,r.position.x+8.,r.end.x-8.);c.draw_colored_polygon(PackedVector2Array([Vector2(x-4,r.end.y-.6),Vector2(x+4,r.end.y-.6),Vector2(x,r.end.y+4.6)]),Color("2a1c38"));c.draw_colored_polygon(PackedVector2Array([Vector2(x-2.8,r.end.y-1.2),Vector2(x+2.8,r.end.y-1.2),Vector2(x,r.end.y+2.8)]),Color(1.,.975,.92))
	for i in L.size():T.s(c,L[i],r.position+Vector2(6,.4+(1.+i)*9.*K),Color("302040"),-1,false)
	T.gr(false)
