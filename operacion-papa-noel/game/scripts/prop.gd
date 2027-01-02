class_name Prop extends RigidBody3D
## Objetos fisicos rompibles, armas, comida y proyectiles (mallas procedurales).
static var _c:={}
var kind:="";var stage;var broken:=false;var drop:=""
static func mt(c:Color,r:=.55,m:=0.,e:=0.,tex:="",uv:=1.)->StandardMaterial3D:
	var k:=str(c,r,m,e,tex,uv)
	if not _c.has(k):
		var x:=StandardMaterial3D.new();x.albedo_color=c;x.roughness=r;x.metallic=m
		if e>0.:x.emission_enabled=true;x.emission=c;x.emission_energy_multiplier=e
		if tex!="":x.albedo_texture=StageEnv.tex(tex+"_a");x.normal_enabled=true;x.normal_texture=StageEnv.tex(tex+"_n");x.uv1_scale=Vector3.ONE*uv
		_c[k]=x
	return _c[k]
static func add(p:Node3D,m:Mesh,mat:Material,pos:=Vector3.ZERO,rot:=Vector3.ZERO,sc:=Vector3.ONE)->MeshInstance3D:
	var i:=MeshInstance3D.new();i.mesh=m;i.material_override=mat;i.position=pos;i.rotation=rot;i.scale=sc;i.layers=2;p.add_child(i);return i
static func bx(x:float,y:float,z:float)->BoxMesh: var b:=BoxMesh.new();b.size=Vector3(x,y,z);return b
static func cy(r0:float,r1:float,h:float,n:=14)->CylinderMesh: var b:=CylinderMesh.new();b.bottom_radius=r0;b.top_radius=r1;b.height=h;b.radial_segments=n;b.rings=1;return b
static func sp(r:float,n:=14)->SphereMesh: var b:=SphereMesh.new();b.radius=r;b.height=r*2;b.radial_segments=n;b.rings=n/2;return b
static func to(r0:float,r1:float,n:=16)->TorusMesh: var b:=TorusMesh.new();b.inner_radius=r0;b.outer_radius=r1;b.rings=n;b.ring_segments=8;return b
static func weapon_mesh(w:String)->Node3D: ## apunta en +Y desde la mano
	var n:=Node3D.new();var g:=Node3D.new();n.add_child(g);g.rotation=Vector3(PI/2.,0,0);g.position=Vector3(0,-.07,.02)
	match w:
		"baston":
			for i in 11:add(g,cy(.028,.028,.075,10),mt(Color(.85,.05,.08) if i%2 else Color(.96,.95,.92),.25),Vector3(0,-.1+i*.075,0))
			for i in 8:var a:=PI-i*PI/7.;add(g,sp(.030,10),mt(Color(.85,.05,.08) if i%2 else Color(.96,.95,.92),.25),Vector3(.10+cos(a)*.10,.72+sin(a)*.11,0))
		"barra":
			var c:=CapsuleMesh.new();c.radius=.045;c.height=.85;add(g,c,mt(Color(.78,.48,.20),.8),Vector3(0,.32,0))
			for i in 6:add(g,bx(.07,.012,.05),mt(Color(.95,.78,.5),.9),Vector3(0,.05+i*.11,.03),Vector3(.0,0,.6))
		"llave":
			add(g,bx(.05,.62,.022),mt(Color(.72,.73,.76),.3,.8),Vector3(0,.25,0));add(g,to(.045,.085),mt(Color(.72,.73,.76),.3,.8),Vector3(0,-.10,0),Vector3(PI/2,0,0))
			for s in[-1,1]:add(g,bx(.045,.15,.03),mt(Color(.72,.73,.76),.3,.8),Vector3(s*.055,.62,0),Vector3(0,0,s*-.25))
		"abeto":
			add(g,cy(.04,.03,.4),mt(Color(.35,.22,.12),.9))
			for i in 4:add(g,cy(.30-i*.06,.02,.36,10),mt(Color(.08,.32,.13),.95),Vector3(0,.32+i*.20,0))
			for i in 12:add(g,sp(.028,6),mt([Color(1,.2,.15),Color(1,.8,.2),Color(.2,.5,1)][i%3],.3,0.,2.),Vector3(cos(i*2.4)*(.26-i*.017),.25+i*.065,sin(i*2.4)*(.26-i*.017)))
		"sarten":
			add(g,cy(.24,.27,.06,24),mt(Color(.12,.12,.13),.35,.7),Vector3(0,.42,0),Vector3(PI/2,0,0));add(g,cy(.235,.235,.02,24),mt(Color(.95,.68,.12),.7),Vector3(0,.42,.032),Vector3(PI/2,0,0))
			for i in 9:add(g,sp(.024,8),mt([Color(.9,.25,.12),Color(.15,.5,.15),Color(.95,.5,.3)][i%3],.5),Vector3(cos(i*2.4)*.16*sqrt(i/9.),.42+sin(i*2.4)*.16*sqrt(i/9.),.045))
			for s in[-1,1]:add(g,to(.035,.055,10),mt(Color(.8,.1,.1),.4,.3),Vector3(0,.42+s*.29,0),Vector3(PI/2,0,0))
			add(g,cy(.02,.02,.22),mt(Color(.12,.12,.13),.4,.6),Vector3(0,.05,0))
	for m in g.get_children():m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON
	return n
static func item_mesh(k:String)->Node3D:
	var n:=Node3D.new()
	match k:
		"polvoron":add(n,cy(.13,.12,.09),mt(Color(.93,.85,.70),.95));add(n,cy(.17,.05,.05),mt(Color(.9,.9,1),.4),Vector3(0,-.05,0));add(n,sp(.05,8),mt(Color(.6,.35,.15),.9),Vector3(0,.05,0),Vector3.ZERO,Vector3(1,.4,1))
		"churros":
			add(n,cy(.10,.12,.17),mt(Color(.95,.95,.97),.2),Vector3(-.08,0,0));add(n,cy(.108,.108,.01),mt(Color(.20,.09,.04),.25),Vector3(-.08,.085,0));add(n,to(.035,.055,10),mt(Color(.95,.95,.97),.2),Vector3(-.21,0,0),Vector3(PI/2,0,0))
			for i in 3:add(n,to(.05,.085,12),mt(Color(.82,.52,.20),.8),Vector3(.12,-.04+i*.05,.03*i),Vector3(PI/2-.3,.4*i,0),Vector3(1,1,1.4))
		"roscon":
			add(n,to(.11,.25,22),mt(Color(.85,.55,.22),.6))
			for i in 12:add(n,sp(.03,7),mt([Color(.85,.1,.12),Color(.15,.6,.2),Color(1,.85,.4)][i%3],.3),Vector3(cos(i*.5236)*.18,.06,sin(i*.5236)*.18),Vector3.ZERO,Vector3(1.2,.5,.8))
		"paella":
			add(n,cy(.30,.34,.07,26),mt(Color(.12,.12,.13),.35,.7));add(n,cy(.32,.32,.02,26),mt(Color(1,.72,.12),.7),Vector3(0,.035,0))
			for i in 16:add(n,sp(.03,8),mt([Color(.92,.32,.15),Color(.12,.5,.14),Color(.12,.10,.16),Color(.95,.12,.1)][i%4],.5),Vector3(cos(i*2.4)*.25*sqrt(i/16.),.055,sin(i*2.4)*.25*sqrt(i/16.)),Vector3.ZERO,Vector3(1.4,.7,1))
			for s in[-1,1]:add(n,to(.04,.06,10),mt(Color(.8,.1,.1),.4),Vector3(s*.37,.03,0))
		"estrella":
			for i in 5:var a:=i*TAU/5.;add(n,cy(.07,.0,.22,4),mt(Color(1,.82,.25),.2,.3,1.6),Vector3(sin(a)*.13,cos(a)*.13,0),Vector3(0,0,-a))
			add(n,sp(.10,10),mt(Color(1,.82,.25),.2,.3,1.6),Vector3.ZERO,Vector3.ZERO,Vector3(1,1,.6))
	return n
static func proj_mesh(k:String)->Node3D:
	var n:=Node3D.new()
	match k:
		"especias":add(n,sp(.13,10),mt(Color(.75,.50,.28),.95),Vector3.ZERO,Vector3.ZERO,Vector3(1,.9,1));add(n,cy(.04,.09,.09,8),mt(Color(.85,.2,.1),.9),Vector3(0,.13,0))
		"babucha":add(n,sp(.10,10),mt(Color(.85,.65,.15),.6),Vector3.ZERO,Vector3.ZERO,Vector3(.7,.5,1.6));add(n,cy(.05,.0,.12,8),mt(Color(.85,.65,.15),.6),Vector3(0,.03,.17),Vector3(1.,0,0))
		"estrella":
			for i in 4:var a:=i*PI/2.;add(n,cy(.035,.0,.17,4),mt(Color(.8,.85,.95),.2,.8),Vector3(sin(a)*.09,0,cos(a)*.09),Vector3(PI/2,a,0))
		"petardo":add(n,cy(.045,.045,.22,10),mt(Color(.85,.08,.08),.5));add(n,cy(.048,.048,.04,10),mt(Color(1,.8,.2),.4),Vector3(0,.05,0));add(n,sp(.03,6),mt(Color(1,.8,.3),.3,0.,5.),Vector3(0,.15,0))
		"bola":add(n,sp(.15,18),mt(Color(.2,.55,1),.12,.75,.5));add(n,cy(.03,.03,.05,8),mt(Color(1,.8,.3),.2,.8),Vector3(0,.165,0));add(n,to(.13,.158,20),mt(Color(1,1,1),.3,0.,.6))
		"tableta":add(n,bx(.42,.07,.26),mt(Color(.85,.66,.38),.6));for i in 8:add(n,sp(.035,6),mt(Color(.55,.32,.14),.7),Vector3(-.16+.1*(i%4),.03,-.06+.12*(i/4)),Vector3.ZERO,Vector3(1.3,.6,.8))
		"carambano":add(n,cy(.075,.0,.55,6),mt(Color(.65,.9,1,1),.08,.1,.35),Vector3.ZERO,Vector3(-PI/2,0,0))
		"carbon":add(n,sp(.15,6),mt(Color(.05,.045,.05),.6));add(n,sp(.125,6),mt(Color(1,.3,.05),.5,0.,3.),Vector3(.03,.03,.02),Vector3(.5,.4,0));add(n,sp(.10,5),mt(Color(.04,.04,.04),.7),Vector3(.09,-.04,.05))
		"canon":add(n,sp(.24,14),mt(Color(.09,.09,.10),.35,.6));add(n,sp(.20,8),mt(Color(1,.4,.1),.4,0.,3.),Vector3(0,.10,0))
	return n
static func make(s,k:String,p:Vector3,d:="")->Prop:
	var o:=Prop.new();o.kind=k;o.stage=s;o.drop=d;o.collision_layer=4;o.collision_mask=1|2|4|8;o.linear_damp=.4;o.angular_damp=1.2;o.can_sleep=true;var c:=CollisionShape3D.new();var sh:Shape3D;var y:=.4
	var rng:=RandomNumberGenerator.new();rng.seed=hash(p)
	match k:
		"caja":var b:=BoxShape3D.new();b.size=Vector3(.8,.8,.8);sh=b;y=.4;add(o,bx(.76,.76,.76),mt(Color(1,.85,.7),.8,0.,0.,"wood",1.));for i in 4:add(o,bx(.82,.09,.09),mt(Color(.6,.4,.26),.8),Vector3(0,(.37 if i<2 else -.37),(.37 if i%2 else -.37)));add(o,bx(.09,.8,.09),mt(Color(.6,.4,.26),.8),Vector3((.37 if i<2 else -.37),0,(.37 if i%2 else -.37)));o.mass=9.
		"regalo":
			var b:=BoxShape3D.new();b.size=Vector3(.65,.6,.65);sh=b;y=.3;var C:Array=[[Color(.72,.06,.10),Color(1,.8,.3)],[Color(.06,.42,.2),Color(1,.95,.9)],[Color(.12,.25,.7),Color(.95,.95,1)],[Color(.45,.12,.55),Color(1,.75,.3)]][rng.randi()%4];add(o,bx(.64,.58,.64),mt(C[0],.35));add(o,bx(.655,.59,.13),mt(C[1],.3,.3));add(o,bx(.13,.59,.655),mt(C[1],.3,.3))
			for q in[-1,1]:add(o,to(.05,.10,12),mt(C[1],.3,.3),Vector3(q*.09,.36,0),Vector3(PI/2,0,q*.5))
			o.mass=4.
		"barril":
			var b:=CylinderShape3D.new();b.radius=.34;b.height=.95;sh=b;y=.475;add(o,cy(.33,.33,.94,18),mt(Color(.16,.30,.55),.45,.4))
			for q in[-.30,0.,.30]:add(o,to(.30,.355,20),mt(Color(.10,.2,.38),.45,.5),Vector3(0,q,0))
			o.mass=14.
		"cesta":
			var b:=CylinderShape3D.new();b.radius=.36;b.height=.5;sh=b;y=.25;add(o,cy(.28,.36,.5,14),mt(Color(.65,.45,.24),.9))
			for i in 9:add(o,sp(.09,8),mt(Color(1,.52,.08),.55),Vector3(cos(i*2.4)*.26*sqrt(i/9.),.27,sin(i*2.4)*.26*sqrt(i/9.)))
			o.mass=6.
	c.shape=sh;o.add_child(c);s.add_child(o);o.global_position=p+Vector3(0,y+.02,0);o.rotation.y=rng.randf()*6.;o.add_to_group("rompible");return o
func smash(dir:Vector3,by)->void:
	if broken:return
	broken=true;var p:=global_position;Snd.sfx("crate" if kind in["caja","cesta"] else("metal" if kind=="barril" else "gift"),p);stage.shake(.12)
	Fx.shards(stage,p,{"caja":Color(.55,.36,.2),"regalo":Color(.8,.15,.2),"barril":Color(.2,.35,.6),"cesta":Color(1,.55,.1)}[kind],14,5.);Fx.dust(stage,p,5,1.)
	if stage.q>0 and stage.debris<18: # trozos con fisica real
		for i in 5:
			var b:=RigidBody3D.new();stage.debris+=1;b.collision_layer=0;b.collision_mask=1;var c:=CollisionShape3D.new();var sh:=BoxShape3D.new();sh.size=Vector3(.32,.07,.16);c.shape=sh;b.add_child(c);add(b,bx(.32,.05,.16),mt(Color(.62,.42,.27),.8) if kind=="caja" else(mt(Color(.75,.08,.12),.4) if kind=="regalo" else mt(Color(.2,.33,.55),.5)));stage.add_child(b);b.global_position=p+Vector3(randf()-.5,randf()*.5,randf()-.5)*.5;b.linear_velocity=dir*3.+Vector3(randf()*4-2,2.+randf()*3,randf()*4-2);b.angular_velocity=Vector3(randf()*12-6,randf()*12-6,randf()*12-6)
			var st=stage;get_tree().create_timer(3.+randf()).timeout.connect(func():
				if is_instance_valid(st):st.debris-=1
				if is_instance_valid(b):b.queue_free())
	if kind=="barril":
		Fx.boom(stage,p,2.3);
		for e:Fighter in stage.fighters.duplicate():
			if e.hittable() and e.global_position.distance_to(p)<2.4:e.take(24.,"k",(e.global_position-p).normalized(),by if by and is_instance_valid(by) and by.team!=e.team else null,6.)
	if by and is_instance_valid(by) and by.team==0:stage.score+=50
	if drop!="":stage.drop(drop,Vector3(p.x,0,p.z))
	queue_free()
