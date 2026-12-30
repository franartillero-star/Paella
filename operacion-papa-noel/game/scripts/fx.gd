class_name Fx
## Efectos: chispas, polvo, ondas, numeros de dano, explosiones.
static var _m:={}
static func soft()->GradientTexture2D:
	if not _m.has("tx"):
		var t:=GradientTexture2D.new();var g:=Gradient.new();g.set_color(0,Color(1,1,1,1));g.set_color(1,Color(1,1,1,0));t.gradient=g;t.fill=GradientTexture2D.FILL_RADIAL;t.fill_from=Vector2(.5,.5);t.fill_to=Vector2(.5,.0);t.width=64;t.height=64;_m.tx=t
	return _m.tx
static func pmat(c:Color,kind:="soft",add:=false,energy:=1.)->StandardMaterial3D:
	var k:="%s%s%s%s"%[c,kind,add,energy]
	if not _m.has(k):
		var m:=StandardMaterial3D.new();m.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED;m.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA;m.albedo_color=Color(c.r*energy,c.g*energy,c.b*energy,c.a);m.billboard_mode=BaseMaterial3D.BILLBOARD_PARTICLES;m.billboard_keep_scale=true;m.vertex_color_use_as_albedo=true;m.cull_mode=BaseMaterial3D.CULL_DISABLED;m.no_depth_test=false;m.disable_fog=add
		if add:m.blend_mode=BaseMaterial3D.BLEND_MODE_ADD
		if kind=="soft":m.albedo_texture=soft()
		_m[k]=m
	return _m[k]
static func _burst(s:Node,p:Vector3,c:Color,n:int,life:float,v:float,size:float,grav:float,spread:=180.,dir:=Vector3.UP,add:=true,mesh:Mesh=null)->CPUParticles3D:
	if s.fxn>s.fxmax:return null
	s.fxn+=1;var e:=CPUParticles3D.new();e.amount=maxi(1,n);e.one_shot=true;e.explosiveness=.95;e.lifetime=life;e.direction=dir;e.spread=spread;e.initial_velocity_min=v*.35;e.initial_velocity_max=v;e.gravity=Vector3(0,-grav,0);e.scale_amount_min=.5;e.scale_amount_max=1.2;e.damping_min=1.;e.damping_max=2.5
	var cv:=Curve.new();cv.add_point(Vector2(0,1));cv.add_point(Vector2(1,0.));e.scale_amount_curve=cv
	if mesh==null:var q:=QuadMesh.new();q.size=Vector2(size,size);q.material=pmat(c,"soft",add,2.2 if add else 1.);e.mesh=q
	else:e.mesh=mesh;e.color=c;e.particle_flag_rotate_y=true;e.angle_min=0;e.angle_max=360;e.angular_velocity_min=-500;e.angular_velocity_max=500
	e.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;s.add_child(e);e.global_position=p;e.emitting=true;_free(s,e,life+.15);return e
static func _free(s:Node,e:Node,t:float)->void: s.get_tree().create_timer(t).timeout.connect(func():
	if is_instance_valid(s):s.fxn-=1
	if is_instance_valid(e):e.queue_free())
static func spark(s:Node,p:Vector3,c:Color,n:=8,v:=4.)->void: _burst(s,p,c,n,.35,v,.10,6.)
static func dust(s:Node,p:Vector3,n:=4,k:=1.)->void:
	var e:=_burst(s,p+Vector3(0,.08,0),Color(.75,.78,.85,.30),n,.55,1.3*k,.55*k,-.3,75.,Vector3.UP,false)
	if e:e.scale_amount_curve=null
static func shards(s:Node,p:Vector3,c:Color,n:=8,v:=4.5)->void:
	var k:="shard%s"%c
	if not _m.has(k):var b:=BoxMesh.new();b.size=Vector3(.09,.05,.07);var m:=StandardMaterial3D.new();m.albedo_color=c;m.roughness=.4;b.material=m;_m[k]=b
	_burst(s,p,Color.WHITE,n,.9,v,.1,12.,70.,Vector3.UP,false,_m[k])
static func _quad(s:Node,p:Vector3,size:float,c:Color,sh:String,t:float,flat:=false)->MeshInstance3D:
	if s.fxn>s.fxmax:return null
	s.fxn+=1;var k:="q"+sh
	if not _m.has(k):var m:=ShaderMaterial.new();m.shader=load("res://shaders/%s.gdshader"%sh);var q0:=QuadMesh.new();q0.size=Vector2(2,2);q0.material=m;_m[k]=q0
	var q:=MeshInstance3D.new();q.mesh=_m[k];q.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;s.add_child(q);q.global_position=p;q.scale=Vector3.ONE*size;if flat:q.rotation.x=-PI/2.
	q.set_instance_shader_parameter("col",c);q.set_instance_shader_parameter("k",0.);var tw:=q.create_tween();tw.tween_method(func(v):q.set_instance_shader_parameter("k",v),0.,1.,t);_free(s,q,t+.02);return q
static func hit(s:Node,p:Vector3,dir:Vector3,big:bool,c:Color)->void:
	_quad(s,p,.75 if big else .42,c,"star",.16 if not big else .24);_burst(s,p,c,14 if big else 7,.32,6. if big else 4.,.09,8.,60.,(dir+Vector3(0,.5,0)).normalized())
	if big:_quad(s,p,1.3,Color(c.r,c.g,c.b,.6),"ring",.28)
	if big or s.q>1:light(s,p,c,2.5 if big else 1.2,.14,4.)
static func light(s:Node,p:Vector3,c:Color,e:float,t:float,r:=5.)->void:
	if s.fxl>=3:return
	s.fxl+=1;var l:=OmniLight3D.new();l.light_color=c;l.light_energy=e;l.omni_range=r;l.light_specular=.3;s.add_child(l);l.global_position=p;var tw:=l.create_tween();tw.tween_property(l,"light_energy",0.,t);tw.finished.connect(func():s.fxl-=1;l.queue_free())
static func ring(s:Node,p:Vector3,c:Color,size:=1.,t:=.35)->void: _quad(s,p,size,c,"ring",t)
static func wave(s:Node,p:Vector3,c:Color,size:float,t:=.5)->void: _quad(s,p+Vector3(0,.07,0),size,c,"ring",t,true)
static func boom(s:Node,p:Vector3,r:float,c:=Color(1,.55,.15))->void:
	_quad(s,p,r*1.1,c,"boom",.42);_burst(s,p,Color(1,.75,.3),22,.7,9.,.12,9.);_burst(s,p,Color(.18,.16,.17,.6),9,1.1,2.2,1.3,-1.,120.,Vector3.UP,false);wave(s,Vector3(p.x,0.,p.z),c,r*1.3);light(s,p+Vector3(0,.6,0),c,7.,.35,r*3.5);s.shake(clampf(r*.22,.2,.7));Snd.sfx("boom",p,-2.)
static func poof(s:Node,p:Vector3,c:Color)->void: _burst(s,p,c,16,.7,2.6,.16,-1.5);_quad(s,p,.9,c,"ring",.4)
static func flash(s:Node,p:Vector3,size:float,c:Color,t:=.25)->void: _quad(s,p,size,c,"star",t)
static func bolt(s:Node,a:Vector3,b:Vector3,c:Color,t:=.3)->void:
	var m:=MeshInstance3D.new();var im:=ImmediateMesh.new();m.mesh=im;var mt:=pmat(c,"line",true,3.5).duplicate();mt.billboard_mode=0;s.add_child(m);im.surface_begin(Mesh.PRIMITIVE_TRIANGLES,mt)
	var cam:=s.get_viewport().get_camera_3d() as Camera3D;var vd:=(cam.global_position-a).normalized() if cam else Vector3.UP
	for k in 2:
		var pr:=a;var n:=9
		for i in range(1,n+1):
			var q:=a.lerp(b,float(i)/n)+(Vector3(randf()-.5,randf()-.5,randf()-.5)*.55 if i<n else Vector3.ZERO);var w:=(q-pr).cross(vd).normalized()*(.05 if k==0 else .025)
			for v in[pr-w,pr+w,q+w,pr-w,q+w,q-w]:im.surface_set_color(Color.WHITE);im.surface_add_vertex(v)
			pr=q
	im.surface_end();var tw:=m.create_tween()
	for i in 4:tw.tween_property(m,"visible",i%2==1,t/4.)
	tw.finished.connect(m.queue_free)
static func num(s:Node,p:Vector3,d:float,c:Color,big:=false)->void:
	if G.cfg.get("nums",true):text(s,p,str(int(round(maxf(d,1.)))),c,.85 if big else .6)
static func text(s:Node,p:Vector3,t:String,c:Color,k:=.8)->void:
	if s.fxt>14:return
	s.fxt+=1;var l:=Label3D.new();l.text=t;l.font=G.font("b");l.font_size=int(90*k);l.outline_size=22;l.modulate=c;l.outline_modulate=Color(.05,.02,.08,.95);l.billboard=BaseMaterial3D.BILLBOARD_ENABLED;l.no_depth_test=true;l.pixel_size=.0052;l.render_priority=5;s.add_child(l);l.global_position=p;l.scale=Vector3.ONE*.4
	var tw:=l.create_tween();tw.tween_property(l,"scale",Vector3.ONE,.10).set_trans(Tween.TRANS_BACK);tw.parallel().tween_property(l,"global_position",p+Vector3(randf()*.6-.3,.9,0),.7).set_ease(Tween.EASE_OUT);tw.tween_property(l,"modulate:a",0.,.2);tw.parallel().tween_property(l,"outline_modulate:a",0.,.2);tw.finished.connect(func():s.fxt-=1;l.queue_free())
static func warn(s:Node,p:Vector3,r:float,t:float,c:=Color(1,.15,.08,.8))->void: ## telegrafia un area de peligro
	_quad(s,Vector3(p.x,.06,p.z),r,c,"warn",t,true)
