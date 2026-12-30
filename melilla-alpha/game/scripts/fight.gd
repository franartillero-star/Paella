class_name Fight extends Node2D
# Pantalla de combate: mueve la simulacion y la convierte en imagen, sonido y vibracion
signal done(r:Dictionary)
signal pausa
var o:Dictionary;var sim:=Sim.new();var st:StageV;var fv:=[];var fx:FxV;var hud:Hud;var mando:Mando;var tick:=0;var cam:=Vector2.ZERO;var shk:=0;var ai:=[null,null];var sup:Node2D;var supk:=0.;var supc:=["",0,0,0];var sombra:Node2D;var fin:=false;var paused:=false;var dark:=0.;var seen:={};var roll=null;var bub:=[];var vend:=-1;var ops:Array;var hold:=0;var info:=false;var log_in:=[]
func nom(p:int)->String:return o.get("nom",["",""])[p] if o.get("nom",["",""])[p]!="" else Data.get_f(ids()[p]).p.name
func ids()->Array:return[o.a,o.b]
func pts(p:int)->int:return sim.s[Sim.GN+p*Sim.PN+Sim.SCO]+int(o.get("pts",[0,0])[p])
func setup(op:Dictionary)->Fight:
	o=op;sim.setup(o.a,o.b,int(o.get("seed",randi()%99999)),int(o.get("need",2)),int(o.get("time",99)));o.merge({ra=0,rb=0,stage="plaza",ctl=["p0","ai"],modo=""});if o.a==o.b and o.ra==o.rb:o.rb=(int(o.ra)+1)%4
	if o.has("hp"):
		for p in 2:sim.s[Sim.GN+p*Sim.PN+Sim.HP]=o.hp[p]
	if o.has("role"):
		for p in 2:sim.s[Sim.GN+p*Sim.PN+Sim.ROLE]=o.role[p]
	if o.has("sm"):
		for p in 2:sim.s[Sim.GN+p*Sim.PN+Sim.SM]=o.sm[p]
	if o.get("train",false):sim.s[Sim.TRN]=1;sim.s[Sim.G17]=60000;sim.s[Sim.TM]=60000
	return self
func _ready()->void:
	st=StageV.new().setup(o.stage);add_child(st);sup=StageV.Sub.new();sup.f=_sup;var sm:=ShaderMaterial.new();sm.shader=load("res://shaders/super.gdshader");sup.material=sm;add_child(sup)
	var dk:=StageV.Sub.new();dk.f=_dark;add_child(dk);sombra=dk
	for p in 2:var v:=FView.new().setup(ids()[p],[o.ra,o.rb][p]);v.z_as_relative=true;fv.append(v)
	add_child(fv[1]);add_child(fv[0]);fx=FxV.new();fx.z_index=5;add_child(fx);var cl:=CanvasLayer.new();cl.layer=2;add_child(cl);hud=Hud.new().setup(self,ids(),[o.ra,o.rb]);hud.modo=o.modo;cl.add_child(hud);var bb:=StageV.Sub.new();bb.f=_bub;bb.name="B";cl.add_child(bb)
	for p in 2:
		if str(o.ctl[p]).begins_with("ai"):ai[p]=AI.new(ids()[p],int(o.get("dif",G.cfg.dif)) if not o.ctl[p].contains(":") else int(o.ctl[p].get_slice(":",1)),hash([o.get("seed",0),p]))
	var tl:=CanvasLayer.new();tl.layer=3;add_child(tl);mando=Mando.new();tl.add_child(mando);mando.visible=G.used_touch and(o.ctl[0]=="p0" or o.ctl[1]=="p0");mando.act=mando.visible
	Snd.music(o.get("music",o.stage));st.ronda(1);cam=Vector2(0,0);_camara(true)
	var L:Array=o.get("frases",[])
	for i in L.size():bub.append([L[i][0],L[i][1],20+i*96,92])
	draw_all()
func input_for(p:int)->int:
	var c:String=o.ctl[p]
	if c=="p0":return G.bits(0,o.ctl[1-p]=="p1")
	if c=="p1":return G.bits(1,true)
	if ai[p]:return ai[p].think(sim,p)
	return 0
func _physics_process(_d:float)->void:
	if paused:return
	if roll!=null:
		roll.frame(self);hud.ping=Net.ping();hud.aviso="ESPERANDO AL RIVAL…" if roll.stall>30 else ""
		if roll.fin and not fin:fin=true;_end()
	else:one(input_for(0),input_for(1))
	draw_all()
func one(a:int,b:int)->void:
	sim.step(a,b);events()
	if o.get("train",false):_train()
	if sim.s[Sim.PH]==4 and not fin:fin=true;_end()
func _train()->void:
	for p in 2:
		var q:=Sim.GN+p*Sim.PN
		if sim.s[q+Sim.ST] in[Sim.S.IDLE,Sim.S.CROUCH,Sim.S.WALK,Sim.S.BACK] and sim.s[Sim.GN+(1-p)*Sim.PN+Sim.CMB]==0:
			if sim.s[q+Sim.T]>20:sim.s[q+Sim.HP]=mini(1000,sim.s[q+Sim.HP]+25);sim.s[q+Sim.GG]=1000
			if o.get("inf",true) and sim.s[q+Sim.T]>20:sim.s[q+Sim.SM]=mini(3000,sim.s[q+Sim.SM]+60)
func _end()->void:
	await get_tree().create_timer(.5).timeout
	var s:=sim.s;done.emit({win=0 if s[Sim.W0]>s[Sim.W1] else 1,w=[s[Sim.W0],s[Sim.W1]],pts=[pts(0),pts(1)],hp=[s[Sim.GN+Sim.HP],s[Sim.GN+Sim.PN+Sim.HP]],sm=[s[Sim.GN+Sim.SM],s[Sim.GN+Sim.PN+Sim.SM]],maxc=[s[Sim.GN+Sim.MAXC],s[Sim.GN+Sim.PN+Sim.MAXC]],frames=s[Sim.FR]})
func events()->void:
	for e in sim.ev:
		if roll!=null and e[0] in[Sim.E.KO,Sim.E.WIN,Sim.E.ROUND,Sim.E.FIGHT,Sim.E.TIME]:roll.crit.append([roll.cur,e]);continue ## lo importante, solo cuando es seguro
		if roll!=null: ## al rehacer pasos no se repiten efectos ya vistos
			var k:=[sim.s[Sim.FR],e[0],e[1]]
			if seen.has(k):continue
			seen[k]=sim.s[Sim.FR]
		on_ev(e)
	sim.ev.clear()
	if roll!=null and tick%120==0:
		for k in seen.keys():
			if seen[k]<sim.s[Sim.FR]-200:seen.erase(k)
func P(x:int,y:int)->Vector2:return Vector2(x/256.,-y/256.)
func own(p:int)->bool:return o.ctl[p]=="p0"
func on_ev(e:Array)->void:
	var p:int=e[1];var s:=sim.s;var q:=Sim.GN+clampi(p,0,1)*Sim.PN;var v:=clampi(p,0,1);var id:String=ids()[v];var at:=P(s[q+Sim.X],s[q+Sim.Y]);var dir:=s[q+Sim.DIR]
	match e[0]:
		Sim.E.HIT:
			var big:bool=e[2]>=10;var k:int=e[2]%10;var h:=P(e[3],e[4]);var n:String=["luz","fuerte","corte","electrico","fuego","ladrillo"][k] if not big or k>0 else "fuerte"
			if e.size()>7 and e[7]==1:fx.add("contra",h,1.);hud.note(p,"¡A LA CONTRA!");Snd.sfx("contra",-2.)
			fx.add(n,h,1. if not big else 1.15,dir)
			if big:shk=maxi(shk,9);fx.add("carga",h,.7)
			Snd.sfx("h_"+["flojo","fuerte","corte","rayo","fuego","ladrillo"][k if k>1 else(1 if big or k==1 else 0)]);hud.face(1-p,3,40);fv[1-p].flash(.7 if big else .45)
			if own(1-p):G.vib(26 if big else 14)
			if big or s[Sim.GN+p*Sim.PN+Sim.CMB]>4:st.anima(50)
			if big and randi()%2==0:grito(1-p,"dolor")
			if s[Sim.GN+p*Sim.PN+Sim.CMB]==8:Snd.dice("combo");hud.note(p,"¡MENUDA SOMANTA!")
		Sim.E.BLOCK:fx.add("bloqueo",P(e[3],e[4]),.8 if e[2]==0 else 1.05,-s[Sim.GN+p*Sim.PN+Sim.DIR]*-1);Snd.sfx("bloqueo",0.,1. if e[2]==0 else .85)
		Sim.E.JUMP:Snd.sfx("salto",-7.);fx.add("polvo",at,.6)
		Sim.E.LAND:Snd.sfx("cae",-9.);fx.add("polvo",at,.7)
		Sim.E.DASH:Snd.sfx("dash",-5.);fx.add("polvo",at,.8)
		Sim.E.STEP:Snd.sfx("paso",-20.)
		Sim.E.MOVE:
			var M:Data.Move=Data.get_f(id).mv[e[2]]
			if M.cost==0:
				if M.sf!="":Snd.sfx(M.sf,-5.)
				if e[2]>=17:grito(p,M.vo if M.vo!="" else "ataque")
				elif e[2] in[1,3,12] and randi()%2==0:grito(p,"golpe")
				if e[2]==16:grito(p,"burla");hud.face(p,2,60)
		Sim.E.FLASH:
			var M:Data.Move=Data.get_f(id).mv[e[2]];supc=[id,p,M.cost,tick,M.flash,M.nm];fx.add("destello",at+Vector2(10*dir,-120),1.2);Snd.sfx("super",0.,1.1-M.cost*.08);shk=6;hud.face(p,1,90);st.anima(90)
			if M.cost>0:grito(p,"super" if M.cost<3 else "ulti")
			if M.cost==0:hud.note(p,"¡CONTRAGUARDIA!")
		Sim.E.PROJ:Snd.sfx("proyectil",-4.);fx.add("luz",P(e[3],e[4]),.6)
		Sim.E.PDIE:fx.add(["luz","fuerte","corte","electrico","fuego","ladrillo"][mini(e[5] if e.size()>5 else 0,5)],P(e[3],e[4]),.8);Snd.sfx("h_flojo",-6.)
		Sim.E.BOOM:fx.add("explosion",P(e[3],e[4]),1.);shk=9;Snd.sfx("boom")
		Sim.E.WALL:fx.add("onda_suelo",P(e[3],e[4]),.8,1,Color.WHITE,PI/2);fx.add("cascotes",P(e[3],e[4]));shk=10;Snd.sfx("pared");st.golpea(e[3]/256.)
		Sim.E.GROUND:
			fx.add("onda_suelo",Vector2(e[3]/256.,0),.75);fx.add("polvo",Vector2(e[3]/256.,0),1.1);Snd.sfx("suelo");shk=maxi(shk,5)
			if p<2:st.golpea(e[3]/256.)
		Sim.E.TECH:fx.add("bloqueo",at+Vector2(24*dir,-100),1.1);Snd.sfx("bloqueo",0.,1.3);hud.note(p,"¡SUÉLTAME!")
		Sim.E.CATCH:fx.add("super",P(e[3],e[4]),1.);Snd.sfx("contra");hud.note(p,"¡TE PILLÉ!")
		Sim.E.ARMOR:fx.add("luz",P(e[3],e[4]),1.);Snd.sfx("bloqueo",0.,.7);fv[p].flash(.6,Color("ffb040"))
		Sim.E.DIZZY:Snd.sfx("mareo");hud.note(p,"¡GROGUI!")
		Sim.E.CRUSH:fx.add("bloqueo",P(e[3],e[4]),1.8);Snd.sfx("cristal");shk=12;hud.note(p,"¡GUARDIA ROTA!");Snd.dice("guardia")
		Sim.E.REFL:fx.add("bloqueo",P(e[3],e[4]),1.2);Snd.sfx("contra",-3.);hud.note(p,"¡DEVUELTO!")
		Sim.E.SHAKE:shk=maxi(shk,e[2]);Snd.sfx("suelo",-2.,.8)
		Sim.E.THROW:Snd.sfx("agarre")
		Sim.E.RECOV:Snd.sfx("dash",-4.,1.2)
		Sim.E.BUFF:fv[p].aura=600;Snd.sfx("super",-6.,1.4)
		Sim.E.KO:
			shk=20;hud.say("¡A DORMIR!" if e[1]<2 else "¡DOBLE SIESTA!",90,56,Color("ffe040"));Snd.sfx("ko");Snd.dice("ko");st.anima(200)
			if e[1]<2:grito(1-e[1],"ko")
			G.vib(70)
		Sim.E.ROUND:
			var last_:bool=s[Sim.W0]==s[Sim.NEED]-1 and s[Sim.W1]==s[Sim.NEED]-1 and s[Sim.NEED]>1;hud.say("ASALTO FINAL" if last_ else "ASALTO %d"%e[2],58,44);Snd.dice("final" if last_ else "asalto%d"%mini(e[2],3));st.ronda(e[2]);if last_:Snd.fast(1.06)
		Sim.E.FIGHT:hud.say("¡AL LÍO!",42,60,Color("ff7040"));Snd.dice("lio");Snd.sfx("gong",-3.)
		Sim.E.TIME:hud.say("¡SE ACABÓ EL TIEMPO!",90,40,Color("ffd040"));Snd.dice("tiempo");Snd.sfx("gong")
		Sim.E.WIN:
			if e[1]<2:
				vend=e[1];hud.say("%s GANA"%nom(e[1]),140,38,Color("fff0c0"),"¡SIN DESPEINARSE!" if e[2] else("¡POR LOS PELOS!" if s[Sim.GN+e[1]*Sim.PN+Sim.HP]<150 else ""));hud.face(e[1],2,200);grito(e[1],"victoria")
				if e[2]:Snd.dice("perfecto")
			else:hud.say("EMPATE TÉCNICO",140,38,Color("fff0c0"),"Que es como perder, pero los dos")
func grito(p:int,k:String)->void:
	var id:String=ids()[p];var n:="v_%s_%s"%[id,k]
	if ResourceLoader.exists("res://audio/%s.ogg"%n):Snd.voz(p,n)
	else:Snd.voz(p,"v_%s_ataque"%id)
func _camara(now:=false)->void:
	var s:=sim.s;var a:=Sim.GN;var b:=Sim.GN+Sim.PN;var w:=get_viewport_rect().size.x;var m:=maxf(0.,500.-w*.5);var x:=clampf((s[a+Sim.X]+s[b+Sim.X])/512.,-m,m);var y:=clampf((maxi(s[a+Sim.Y],s[b+Sim.Y])/256.-60.)*.62,0.,80.);var t:=Vector2(x,y)
	if now:cam=t
	else:cam.x=lerpf(cam.x,t.x,.22);cam.y=lerpf(cam.y,t.y,.16)
	# nunca dejar a nadie fuera
	var x0:=minf(s[a+Sim.X],s[b+Sim.X])/256.;var x1:=maxf(s[a+Sim.X],s[b+Sim.X])/256.;cam.x=clampf(cam.x,minf(x1+34.-w*.5,m),maxf(x0-34.+w*.5,-m));cam.x=clampf(cam.x,-m,m)
func draw_all()->void:
	tick+=1;_camara();var s:=sim.s;var w:=get_viewport_rect().size;var H:=maxf(0.,(w.y-360.)*.5);position.y=floorf(H);mando.oy=floorf(H);var sh:=Vector2.ZERO
	shk=maxi(shk-1,0)
	if shk>0 and G.cfg.shake:sh=Vector2((tick%2*2-1)*mini(shk,6)*.5,((tick/2)%2*2-1)*mini(shk,7)*.6)
	var C:=cam+sh;C.y=maxf(C.y,0.);st.upd(C,w.x);var org:=Vector2(w.x*.5-C.x,319.+C.y).round()
	var frz:=s[Sim.FZ]>0;var big:=false
	for p in 2:
		var q:=Sim.GN+p*Sim.PN
		if s[q+Sim.ST]==Sim.S.ATK and s[q+Sim.MV]>=0:
			var M:Data.Move=Data.get_f(ids()[p]).mv[s[q+Sim.MV]]
			if M.cine or M.cost>=2 and frz:big=true
	supk=move_toward(supk,1. if big and supc[2]>=2 else 0.,.14);dark=move_toward(dark,.62 if frz else 0.,.12);sup.visible=supk>0.;sup.queue_redraw();sombra.queue_redraw()
	var tint:=st.amb;tint=Color.WHITE.lerp(tint,.8*(1.-supk))
	for p in 2:
		var q:=Sim.GN+p*Sim.PN;var tr:=false
		if s[q+Sim.ST]==Sim.S.ATK and s[q+Sim.MV]>=0:tr=Data.get_f(ids()[p]).mv[s[q+Sim.MV]].trail>0
		elif s[q+Sim.ST]==Sim.S.DASHF or s[q+Sim.ST]==Sim.S.FLIP:tr=true
		var hs:=s[q+Sim.STOP]>0 and s[q+Sim.ST] in[Sim.S.HSTUN,Sim.S.AHIT];fv[p].vis=not(s[q+Sim.INVT]>0 and tick%4<2 and s[q+Sim.ST]!=Sim.S.DASHB);fv[p].upd(s[q+Sim.FRM],s[q+Sim.DIR],org+P(s[q+Sim.X],s[q+Sim.Y]).round(),tr,2 if hs else 0,tint)
	var front:=0
	for p in 2:
		if s[Sim.GN+p*Sim.PN+Sim.ST]==Sim.S.ATK and s[Sim.GN+(1-p)*Sim.PN+Sim.ST]!=Sim.S.ATK:front=p;fv[p].z_index=2;fv[1-p].z_index=1
	fx.upd(org);hud.position.y=0;hud.upd();get_node_or_null("B");for c in get_children():
		if c is CanvasLayer:
			c.offset.y=floorf(H)
			if c.has_node("B"):c.get_node("B").queue_redraw()
func _sup(n:Node2D)->void:
	if supk<=0. or supc[0]=="":return
	var w:=get_viewport_rect().size.x;var c:Array=FView.COL[supc[0]];var m:ShaderMaterial=n.material;m.set_shader_parameter("a",Color(c[0]));m.set_shader_parameter("b",Color(c[1]).darkened(.25));m.set_shader_parameter("t",tick/60.);m.set_shader_parameter("tipo",Data.IDS.find(supc[0])%4);m.set_shader_parameter("c",Vector2(w*.5,190));var h:=360.*supk;n.draw_rect(Rect2(0,180-h*.5,w,h),Color(1,1,1,1))
func _dark(n:Node2D)->void:
	var w:=get_viewport_rect().size.x
	if dark>0. and supk<1.:n.draw_rect(Rect2(0,0,w,360),Color(.03,.0,.1,dark))
	var s:=sim.s;var org:=Vector2(w*.5-cam.x,319.+cam.y)
	for p in 2:
		var q:=Sim.GN+p*Sim.PN;var y:=s[q+Sim.Y]/256.;var r:=maxf(14.,34.-y*.1);var a:=org+Vector2(s[q+Sim.X]/256.,2)
		for i in 5:var u:=r*sqrt(1.-pow((i-2)/2.7,2));n.draw_rect(Rect2(roundf(a.x-u),roundf(a.y-4+i*2),roundf(u*2),2),Color(.04,.02,.10,.5))
	for i in Sim.QM:
		var q:=Sim.Q0+i*Sim.QZ
		if s[q+Sim.QON]:
			var a:=org+Vector2(s[q+Sim.QX]/256.,2)
			for j in 3:n.draw_rect(Rect2(roundf(a.x-14+absi(j-1)*3),roundf(a.y-2+j*2),28-absi(j-1)*6,2),Color(.04,.02,.10,.35))
	# proyectiles
	for i in Sim.QM:
		var q:=Sim.Q0+i*Sim.QZ
		if s[q+Sim.QON] and s[q+Sim.QB]<10:
			var K:Dictionary=Data.get_f(ids()[s[q+Sim.QT]]).pj[s[q+Sim.QTY]];var d:=1 if s[q+Sim.QVX]>0 or(s[q+Sim.QVX]==0 and s[Sim.GN+s[q+Sim.QOW]*Sim.PN+Sim.DIR]>0) else -1;var F:Dictionary=fx.J.get(K.sp,fx.J.bola);var a:Array=F.f[(tick/int(F.t))%F.f.size()];n.draw_set_transform((org+P(s[q+Sim.QX],s[q+Sim.QY])).round(),0,Vector2(d,1));n.draw_texture_rect_region(fx.tex,Rect2(a[4],a[5],a[2],a[3]),Rect2(a[0],a[1],a[2],a[3]))
	n.draw_set_transform(Vector2.ZERO)
func _bub(n:Node2D)->void:
	var w:=get_viewport_rect().size.x;var s:=sim.s;var org:=Vector2(w*.5-cam.x,319.+cam.y);var a:int=tick-supc[3]
	for p in 2:
		var q:=Sim.GN+p*Sim.PN
		if s[q+Sim.ST]==Sim.S.DIZZY:var F:Array=fx.J.mareo.f;var c:PackedInt32Array=Data.get_f(ids()[p]).fr[s[q+Sim.FRM]];var h:=org+P(s[q+Sim.X],s[q+Sim.Y])+Vector2(c[26]*s[q+Sim.DIR],c[27]-20);var z:Array=F[(tick/4)%F.size()];n.draw_texture_rect_region(fx.tex,Rect2(h.round()+Vector2(z[4],z[5]),Vector2(z[2],z[3])),Rect2(z[0],z[1],z[2],z[3]))
	if supc[2]>0 and a<supc[4]+34 and supc[0]!="": ## nombre del super y retrato que cruza
		var p:int=supc[1];var k:=clampf(a/8.,0.,1.)*clampf((supc[4]+34-a)/8.,0.,1.);var c:Array=FView.COL[supc[0]];var y:=236.;var sg:=1 if p==0 else -1
		if supc[2]>=2:
			var X:=(lerpf(-240.,10.,k) if p==0 else lerpf(w+240.,w-10.,k));var P_:=PackedVector2Array([Vector2(0,98),Vector2(w,84),Vector2(w,84+130*k),Vector2(0,98+130*k)])
			if a<supc[4]:n.draw_colored_polygon(P_,Color(Color(c[0]),.86));n.draw_line(Vector2(0,98),Vector2(w,84),Color(c[1]),2.);n.draw_line(Vector2(0,98+130*k),Vector2(w,84+130*k),Color(c[1]),2.);_retrato(n,supc[0],[o.ra,o.rb][p],1,Vector2(X,228),sg)
			y=206.
		T.s(n,"tit",supc[5],Vector2(w*.5+(70*sg if supc[2]>=2 else 0)+(1.-k)*-300*sg,y),22 if T.w("tit",supc[5],22)<w-(220 if supc[2]>=2 else 60) else 15,Color(c[1]).lightened(.4),0,2,Color("200818"))
	for b in bub:
		var t:int=tick-b[2]
		if t>0 and t<b[3]:
			var p:int=b[0];var q:=Sim.GN+p*Sim.PN;var h:=org+Vector2(s[q+Sim.X]/256.,-205);var tw:=minf(T.w("dia",b[1],20),190.);var L:=T.lines("dia",b[1],20,190);var r:=Rect2(clampf(h.x-tw*.5-8,6,w-tw-22),h.y-L.size()*15-2,tw+16,L.size()*15+8);n.draw_rect(r.grow(2),Color("180818"));n.draw_rect(r,Color("fff8e8"));n.draw_colored_polygon(PackedVector2Array([Vector2(h.x-5,r.end.y),Vector2(h.x+5,r.end.y),Vector2(h.x,r.end.y+8)]),Color("fff8e8"))
			for i in L.size():T.s(n,"dia",L[i],Vector2(r.position.x+8,r.position.y+15+i*15),20,Color("301020"))
static var pc:={}
static func _retrato(n:Node2D,id:String,row:int,ex:int,p:Vector2,d:int,k:=1.)->void: ## retrato en color normal (se convierte una vez)
	var key:="%s%d"%[id,row]
	if not pc.has(key):
		var a:Image=(load("res://ui/r_%s.png"%id) as Texture2D).get_image();var b:Image=(load("res://ui/r_%s_pal.png"%id) as Texture2D).get_image();a.decompress();b.decompress();a.convert(Image.FORMAT_L8);b.convert(Image.FORMAT_RGBA8);var D:=a.get_data();var B:=b.get_data();var u:=PackedByteArray();u.resize(D.size()*4);var off:=row*b.get_width()*4
		for i in D.size():
			var v:=D[i];var bx:=i%230 ## los bordes se deshacen en trama para no cortar el brazo a cuchillo
			if bx>204 and [0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5][((i/920)&3)*4+(bx&3)]<(bx-204)*16/26:v=0
			if v:u[i*4]=B[off+v*4];u[i*4+1]=B[off+v*4+1];u[i*4+2]=B[off+v*4+2];u[i*4+3]=255
		pc[key]=ImageTexture.create_from_image(Image.create_from_data(a.get_width(),a.get_height(),false,Image.FORMAT_RGBA8,u))
	n.draw_set_transform(p.round(),0,Vector2(d,1)*k);n.draw_texture_rect_region(pc[key],Rect2(0,-220,230,220),Rect2(230*ex,0,230,220));n.draw_set_transform(Vector2.ZERO)
func _unhandled_input(e:InputEvent)->void:
	if (e is InputEventKey and e.pressed and not e.echo and e.physical_keycode in[KEY_ESCAPE,KEY_P]) or(e is InputEventJoypadButton and e.pressed and e.button_index==JOY_BUTTON_START) or(e is InputEventScreenTouch and e.pressed and e.position.y<66+position.y and absf(e.position.x-get_viewport_rect().size.x*.5)<34):pausa.emit()
