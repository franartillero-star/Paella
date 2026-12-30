class_name Fx extends Node2D
## Efectos de comic: estrellas de impacto, humo, ondas, onomatopeyas, numeros.
const ONO:=["¡ZAS!","¡PUM!","¡TOMA!","¡CRACK!","¡PLAF!","¡PIMBA!","¡CATACROC!","¡ÑACA!","¡BOFETÓN!","¡CHÍSPUN!"]
var st;var n:=0
func _init(s)->void: st=s;z_index=50
func _sp(k:String,p:Vector2,sc:float,rot:=0.)->Sprite2D:
	var s:=Sheet.spr(k,sc);s.position=p;s.rotation=rot;add_child(s);n+=1;s.tree_exited.connect(func():n-=1);return s
func hit(p:Vector2,k:float,dir:int)->void:
	if Net.on:Net.ev(["hit",p,k,dir])
	_hit(p,k,dir)
func ono(p:Vector2)->void:
	if Net.on:Net.ev(["ono",p])
	_ono(p)
func block(p:Vector2)->void:
	if Net.on:Net.ev(["block",p])
	_block(p)
func dust(p:Vector2,k:float)->void:
	if Net.on:Net.ev(["dust",p,k])
	_dust(p,k)
func puff(k:String,p:Vector2,sc:float)->void:
	if Net.on:Net.ev(["puff",k,p,sc])
	_puff(k,p,sc)
func wave(p:Vector2,k:float,c:=Color(1,1,1))->void:
	if Net.on:Net.ev(["wave",p,k,c])
	_wave(p,k,c)
func bolt(p:Vector2)->void:
	if Net.on:Net.ev(["bolt",p])
	_bolt(p)
func fly(k:String,p:Vector2,v:Vector2,life:float,sc:=.8)->void:
	if Net.on:Net.ev(["fly",k,p,v,life,sc])
	_fly(k,p,v,life,sc)
func burst(p:Vector2,k:String,c:int)->void:
	if Net.on:Net.ev(["burst",p,k,c])
	_burst(p,k,c)
func txt(p:Vector2,s:String,c:Color,sz:=40)->void:
	if Net.on:Net.ev(["txt",p,s,c,sz])
	_txt(p,s,c,sz)
func num(p:Vector2,v:float,team:int)->void:
	if Net.on:Net.ev(["num",p,v,team])
	_num(p,v,team)
func _hit(p:Vector2,k:float,dir:int)->void:
	if n>70:return
	var s:=_sp("golpe%d"%(randi()%3),p,.25*k,randf()*6.);var t:=s.create_tween();t.tween_property(s,"scale",Vector2.ONE*.78*k,.05);t.tween_property(s,"scale",Vector2.ONE*.62*k,.05);t.tween_property(s,"scale",Vector2(.9*k,.02),.05);t.tween_callback(s.queue_free)
	for i in int(3*k):_fly("estrella",p,Vector2(dir*randf_range(120,520),-randf_range(60,460)),.45,.26+.14*randf())
	if k>=1.4 and randf()<.55:_ono(p)
func _ono(p:Vector2)->void: _txt(p+Vector2(randf_range(-50,50),-70),ONO.pick_random(),[Color(1,.85,.2),Color(1,.45,.2),Color(.4,.9,1)].pick_random(),58)
func _block(p:Vector2)->void: var s:=_sp("bloqueo",p,.2,randf()*6.);var t:=s.create_tween();t.tween_property(s,"scale",Vector2.ONE*.55,.06);t.tween_property(s,"modulate:a",0.,.10);t.tween_callback(s.queue_free)
func _dust(p:Vector2,k:float)->void:
	if n>70:return
	var s:=_sp("polvo0",p,.42*k);s.z_index=-10;var t:=s.create_tween();s.scale.x*=[-1,1].pick_random()
	for i in range(1,4):t.tween_callback(func():s.texture=Sheet.ob("polvo%d"%i);s.offset=-Sheet.piv("polvo%d"%i)).set_delay(.07)
	t.parallel().tween_property(s,"position:y",p.y-26*k,.28);t.tween_property(s,"modulate:a",0.,.08);t.tween_callback(s.queue_free)
func _puff(k:String,p:Vector2,sc:float)->void: var s:=_sp(k,p,.4*sc);var t:=s.create_tween();t.tween_property(s,"scale",Vector2.ONE*sc,.14).set_trans(Tween.TRANS_BACK);t.parallel().tween_property(s,"rotation",.4,.5);t.tween_property(s,"modulate:a",0.,.25);t.tween_callback(s.queue_free)
func _wave(p:Vector2,k:float,c:=Color(1,1,1))->void: var s:=_sp("onda",p,.15);s.z_index=-51;s.modulate=c;var t:=s.create_tween();t.tween_property(s,"scale",Vector2.ONE*k*1.1,.28).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD);t.parallel().tween_property(s,"modulate:a",0.,.34);t.tween_callback(s.queue_free)
func arc(f:Fighter,m:Dictionary)->void:
	if Net.on:Net.ev(["arc",f.nid,m.a,m.k])
	_arc(f,m)
func _arc(f:Fighter,m:Dictionary)->void:
	var s:=_sp("arco",Vector2(f.face*18,-150-f.z if m.a!="smash" else -110),.1);remove_child(s);f.add_child(s);s.z_index=2;var c:Color=f.d.get("col",Color(1,.9,.7));s.modulate=Color(c.r*.5+.5,c.g*.5+.5,c.b*.5+.5,.85);var r:=.62 if m.a!="spin" else .74;s.scale=Vector2(f.face*r*.6,r*.4);s.rotation=f.face*(-.9 if m.k!="u" else .8);var t:=s.create_tween();t.tween_property(s,"rotation",f.face*(.35 if m.k!="u" else -.9),.12);t.parallel().tween_property(s,"scale",Vector2(f.face*r,r),.09);t.tween_property(s,"modulate:a",0.,.09);t.tween_callback(s.queue_free)
func _bolt(p:Vector2)->void: var s:=_sp("rayo",p,1.5);s.scale.x*=[-1,1].pick_random();var t:=s.create_tween();t.tween_interval(.07);t.tween_property(s,"modulate:a",.3,.03);t.tween_property(s,"modulate:a",1.,.03);t.tween_property(s,"modulate:a",0.,.1);t.tween_callback(s.queue_free);_dust(p,.7)
func _fly(k:String,p:Vector2,v:Vector2,life:float,sc:=.8)->void:
	if n>90:return
	var s:=_sp(k,p,sc,randf()*6.);var t:=s.create_tween();t.set_parallel();t.tween_property(s,"position:x",p.x+v.x*life,life);t.tween_method(func(u:float):s.position.y=p.y+v.y*u+850.*u*u,0.,life,life);t.tween_property(s,"rotation",s.rotation+randf_range(-9,9)*life,life);t.tween_property(s,"modulate:a",0.,.12).set_delay(life-.12);t.chain().tween_callback(s.queue_free)
func _burst(p:Vector2,k:String,c:int)->void:
	for i in c:_fly("trozo_"+k,p+Vector2(randf_range(-30,30),randf_range(-40,30)),Vector2(randf_range(-420,420),-randf_range(120,620)),.75,randf_range(.5,1.1))
func _lab(s:String,sz:int,c:Color)->Label:
	var l:=Label.new();var ls:=LabelSettings.new();ls.font=G.font("b");ls.font_size=sz;ls.font_color=c;ls.outline_size=int(sz*.32);ls.outline_color=Color(.05,.03,.08);l.label_settings=ls;l.text=s;l.horizontal_alignment=HORIZONTAL_ALIGNMENT_CENTER;add_child(l);l.reset_size();l.pivot_offset=l.size*.5;return l
func _txt(p:Vector2,s:String,c:Color,sz:=40)->void:
	if s=="":return
	var l:=_lab(s,sz,c);l.position=p-l.size*.5-Vector2(0,20);l.position.x=clampf(l.position.x,st.cam.x-st.hw+20.,st.cam.x+st.hw-l.size.x-20.);l.rotation=randf_range(-.12,.12);l.scale=Vector2.ONE*.3;var t:=l.create_tween();t.tween_property(l,"scale",Vector2.ONE,.12).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT);t.tween_interval(.42);t.tween_property(l,"modulate:a",0.,.2);t.parallel().tween_property(l,"position:y",l.position.y-40,.2);t.tween_callback(l.queue_free)
func _num(p:Vector2,v:float,team:int)->void:
	if n>80:return
	var l:=_lab(str(int(ceil(v))),30 if team==1 else 34,Color(1,.95,.7) if team==1 else Color(1,.35,.3));l.position=p-l.size*.5;var t:=l.create_tween();t.tween_property(l,"position:y",l.position.y-54,.35).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD);t.tween_property(l,"modulate:a",0.,.2);t.tween_callback(l.queue_free)
