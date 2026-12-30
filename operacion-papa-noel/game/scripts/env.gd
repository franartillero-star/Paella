class_name StageEnv extends Node3D
## Carga un escenario horneado: materiales, luces, colisiones, clima, reflejos.
const TILES:={"window":1,"shop":1,"sign":1}
var cfg:Dictionary;var data:Dictionary;var lights:Array=[];var pool:Array[OmniLight3D]=[];var we:WorldEnvironment;var sun:DirectionalLight3D;var key:DirectionalLight3D;var rim:DirectionalLight3D
var fires:Array=[];var snowfx:GPUParticles3D;var q:=1;var focus:=Vector3.ZERO;var flick:=0.;var probes:Array=[]
static var _mats:={}
static func tex(n:String)->Texture2D:
	var p:="res://tex/%s.png"%n
	return load(p) if ResourceLoader.exists(p) else null
static func shader(n:String)->Shader: return load("res://shaders/%s.gdshader"%n)
func mat(n:String,lm:Texture2D,ld:Texture2D)->Material:
	var m:=ShaderMaterial.new()
	match n:
		"bulb":m.shader=shader("bulb")
		"lamp":m.shader=shader("lamp")
		"flat":m.shader=shader("flat")
		"window":m.shader=shader("win");m.set_shader_parameter("te",tex("window_e"));m.set_shader_parameter("em",1.5)
		"shop":m.shader=shader("win");m.set_shader_parameter("te",tex("shop_a"));m.set_shader_parameter("cell",Vector2(.25,.5));m.set_shader_parameter("em",1.5);m.set_shader_parameter("depth",.12)
		"stain":m.shader=shader("win");m.set_shader_parameter("te",tex("stain_e"));m.set_shader_parameter("cell",Vector2(1,1));m.set_shader_parameter("em",2.2);m.set_shader_parameter("depth",0.)
		"sign":m.shader=shader("win");m.set_shader_parameter("te",tex("sign_a"));m.set_shader_parameter("cell",Vector2(1,1./24));m.set_shader_parameter("em",1.1);m.set_shader_parameter("depth",0.);m.set_shader_parameter("ref",.4)
		"water":m.shader=shader("water");m.set_shader_parameter("tn",tex("water_n"));m.set_shader_parameter("amp",.0);return m
		_:
			m.shader=shader("leaf" if n in["fir","palm","iron"] else("env2" if n in["wood","metal","roof","bark"] else "env"))
			m.set_shader_parameter("ta",tex(n+"_a"));m.set_shader_parameter("tn",tex(n+"_n"));m.set_shader_parameter("tr",tex(n+"_r"));m.set_shader_parameter("sn",tex("snow_n"))
	if lm:m.set_shader_parameter("lm",lm);m.set_shader_parameter("ld",ld)
	return m
func build(id:String,c:Dictionary,quality:int)->void:
	cfg=c;q=quality;data=JSON.parse_string(FileAccess.get_file_as_string("res://levels/%s.json"%id))
	var lm:Texture2D=load("res://levels/%s_lm.png"%id);var ld:Texture2D=load("res://levels/%s_ld.png"%id)
	var sc:Node3D=(load("res://levels/%s.glb"%id) as PackedScene).instantiate();add_child(sc);var mats:={}
	for mi:MeshInstance3D in sc.find_children("*","MeshInstance3D",true,false):
		var n:=str(mi.name).get_slice("_",1).rstrip("0123456789")
		if not mats.has(n):mats[n]=mat(n,lm,ld)
		for s in mi.mesh.get_surface_count():mi.set_surface_override_material(s,mats[n])
		mi.layers=1;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;mi.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
		mi.lod_bias=1.6
		if n in["bulb","lamp"]:mi.visibility_range_end=[70.,110.,170.][q]
	_env();_lights();_collision();_extras()
func _env()->void:
	we=WorldEnvironment.new();var e:=Environment.new();we.environment=e;add_child(we)
	var sky:=Sky.new();var sm:=ShaderMaterial.new();sm.shader=load("res://shaders/sky.gdshader")
	for k in["top","hor","gnd","moon"]:sm.set_shader_parameter(k,cfg[k])
	sm.set_shader_parameter("mdir",(cfg.sun_dir as Vector3)*-1.);sm.set_shader_parameter("clouds",cfg.get("clouds",.5));sm.set_shader_parameter("stars",cfg.get("stars",1.));sm.set_shader_parameter("aurora",cfg.get("aurora",0.))
	sky.sky_material=sm;sky.radiance_size=Sky.RADIANCE_SIZE_128 if q>0 else Sky.RADIANCE_SIZE_64;sky.process_mode=Sky.PROCESS_MODE_QUALITY
	e.background_mode=Environment.BG_SKY;e.sky=sky;e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR;e.ambient_light_color=cfg.amb;e.ambient_light_energy=cfg.amb_e;e.reflected_light_source=Environment.REFLECTION_SOURCE_SKY
	e.tonemap_mode=Environment.TONE_MAPPER_ACES;e.tonemap_exposure=cfg.get("exp",1.1);e.tonemap_white=5.
	e.fog_enabled=true;e.fog_mode=Environment.FOG_MODE_DEPTH;e.fog_light_color=cfg.fog;e.fog_light_energy=1.;e.fog_depth_begin=cfg.get("fog0",14.);e.fog_depth_end=cfg.get("fog1",150.);e.fog_depth_curve=1.2;e.fog_density=cfg.get("fogd",.8);e.fog_sky_affect=cfg.get("fogsky",.25)
	e.glow_enabled=q>0;e.glow_intensity=.55;e.glow_strength=1.;e.glow_bloom=.02;e.glow_hdr_threshold=1.1;e.glow_blend_mode=Environment.GLOW_BLEND_MODE_ADDITIVE
	for i in 7:e.set_glow_level(i,[.0,.7,.9,.7,.35,.1,0.][i])
	e.adjustment_enabled=true;e.adjustment_contrast=1.06;e.adjustment_saturation=cfg.get("sat",1.12)
	key=DirectionalLight3D.new();rim=DirectionalLight3D.new()
	for l:DirectionalLight3D in[key,rim]:add_child(l);l.light_cull_mask=2;l.sky_mode=DirectionalLight3D.SKY_MODE_LIGHT_ONLY
	key.light_color=cfg.get("key",Color(1.,.90,.78));key.light_energy=cfg.get("key_e",1.15);key.light_specular=.35;rim.light_color=cfg.get("rim",Color(.62,.78,1.));rim.light_energy=cfg.get("rim_e",1.15);rim.light_specular=.8
	sun=DirectionalLight3D.new();add_child(sun);sun.look_at_from_position(Vector3.ZERO,cfg.sun_dir,Vector3.UP);sun.light_color=cfg.sun;sun.light_energy=cfg.sun_e;sun.shadow_enabled=q>0;sun.directional_shadow_mode=DirectionalLight3D.SHADOW_ORTHOGONAL;sun.directional_shadow_max_distance=[16.,22.,30.][q];sun.shadow_blur=1.4;sun.shadow_opacity=.85;sun.light_specular=.6;sun.directional_shadow_fade_start=.7
	RenderingServer.global_shader_parameter_set("wet",cfg.get("wet",0.));RenderingServer.global_shader_parameter_set("snow",cfg.get("snow",0.));RenderingServer.global_shader_parameter_set("gain",cfg.get("gain",1.));RenderingServer.global_shader_parameter_set("bulb",cfg.get("bulb",3.));var f:Color=cfg.amb;RenderingServer.global_shader_parameter_set("fill",Vector3(f.r*f.r,f.g*f.g,f.b*f.b)*cfg.amb_e*cfg.get("fillk",.55));RenderingServer.global_shader_parameter_set("tint",Vector3.ONE)
func _lights()->void:
	for l in data.lights:
		var c:=Vector3(l.c[0],l.c[1],l.c[2]);var e:=maxf(c.x,maxf(c.y,c.z));lights.append({p=Vector3(l.p[0],l.p[1],l.p[2]),c=Color(c.x/e,c.y/e,c.z/e),e=e,r=float(l.r)})
	for i in [3,5,7][q]:
		var o:=OmniLight3D.new();add_child(o);o.light_cull_mask=2;o.omni_attenuation=1.3;o.light_energy=0.;o.light_specular=.7;pool.append(o)
	if q==2:pool[0].shadow_enabled=false
func _process(dt:float)->void:
	flick+=dt
	# las luces navidenas mas cercanas al centro de la accion iluminan de verdad a los personajes
	if Engine.get_process_frames()%14==0:
		var a:=lights.duplicate();a.sort_custom(func(x,y):return x.p.distance_squared_to(focus)/(x.e+2.)<y.p.distance_squared_to(focus)/(y.e+2.));a.resize(mini(pool.size(),a.size()))
		for o in pool:
			var l=o.get_meta("l") if o.has_meta("l") else null
			if l!=null and a.has(l):a.erase(l)
			elif l==null or o.light_energy<.03:
				if a.size():o.set_meta("l",a.pop_front());o.set_meta("on",true)
				continue
			o.set_meta("on",l!=null and not a.has(l) and _near(l))
	for o in pool:
		if not o.has_meta("l"):continue
		var l:Dictionary=o.get_meta("l")
		if o.light_energy<.03:o.position=l.p;o.light_color=l.c;o.omni_range=l.r*1.05
		o.light_energy=move_toward(o.light_energy,minf(l.e*.34,7.) if o.get_meta("on",false) else 0.,dt*14.)
	for f in fires:
		var k:=1.+.25*sin(flick*13.+f.ph)+.15*sin(flick*23.7+f.ph*2.);f.n.scale=Vector3(f.s*(2.-k),f.s*k,f.s)
	if snowfx:snowfx.global_position=focus+Vector3(0,7,0)
func _near(l:Dictionary)->bool:
	var d:float=l.p.distance_squared_to(focus)/(l.e+2.);var n:=0
	for x in lights:
		if x.p.distance_squared_to(focus)/(x.e+2.)<d*.8:n+=1
	return n<pool.size()
func _collision()->void:
	var b:=StaticBody3D.new();b.collision_layer=1;b.collision_mask=0;add_child(b)
	var add:=func(c:Vector3,s:Vector3,yaw:=0.):
		var k:=CollisionShape3D.new();var x:=BoxShape3D.new();x.size=s;k.shape=x;k.position=c;k.rotation.y=yaw;b.add_child(k)
	var L:float=data.len;var W:float=data.w
	add.call(Vector3(L/2,-1,0),Vector3(L+80,2,90))
	for s in data.get("boxes",[]):add.call(Vector3(s[0],s[1],s[2]),Vector3(s[3],s[4],s[5]),s[6])
	var lim:=StaticBody3D.new();lim.collision_layer=8;lim.collision_mask=0;add_child(lim);b=lim
	for z in[-1,1]:add.call(Vector3(L/2,5,z*(W+1.3)),Vector3(L+60,10,1.))
	add.call(Vector3(-2.2,5,0),Vector3(1,10,W*2+6));add.call(Vector3(L+2.2,5,0),Vector3(1,10,W*2+6))
func _extras()->void:
	var s=data.get("sea",0)
	if s is Array:
		var m:=MeshInstance3D.new();var p:=PlaneMesh.new();p.size=Vector2(s[2]-s[0]+300,s[3]-s[1]+260);p.subdivide_width=[30,60,90][q];p.subdivide_depth=[24,40,60][q];m.mesh=p;m.position=Vector3((s[0]+s[2])/2.,s[4],s[3]-p.size.y/2.);var w:=ShaderMaterial.new();w.shader=shader("water");w.set_shader_parameter("tn",tex("water_n"));w.set_shader_parameter("glow",cfg.get("seaglow",Color(.1,.12,.18)));m.material_override=w;add_child(m)
	var fm:=ShaderMaterial.new();fm.shader=load("res://shaders/fire.gdshader");var qm:=QuadMesh.new();qm.size=Vector2(.75,1.1);qm.center_offset=Vector3(0,.45,0);qm.material=fm
	for f in data.get("fires",[]):
		var n:=MeshInstance3D.new();n.mesh=qm;n.position=Vector3(f[0],f[1],f[2]);n.set_instance_shader_parameter("col",Color(f[3],f[4],f[5]));add_child(n);fires.append({n=n,s=f[6],ph=randf()*9.})
	if q>0:
		var hm:=ShaderMaterial.new();hm.shader=load("res://shaders/halo.gdshader");var hq:=QuadMesh.new();hq.size=Vector2(2,2);hq.material=hm;var hs:Array=data.get("halos",[])
		for h in hs:
			var n:=MeshInstance3D.new();n.mesh=hq;n.position=Vector3(h[0],h[1],h[2]);n.scale=Vector3.ONE*h[6];n.set_instance_shader_parameter("col",Color(h[3],h[4],h[5],cfg.get("haze",.3)));n.visibility_range_end=60;add_child(n)
	for f in data.get("fountains",[]):
		var p:=GPUParticles3D.new();p.amount=[60,140,240][q];p.lifetime=1.1;var pm:=ParticleProcessMaterial.new();pm.emission_shape=ParticleProcessMaterial.EMISSION_SHAPE_RING;pm.emission_ring_radius=.5;pm.emission_ring_inner_radius=.2;pm.emission_ring_height=.05;pm.emission_ring_axis=Vector3.UP;pm.direction=Vector3.UP;pm.spread=14;pm.initial_velocity_min=3.4;pm.initial_velocity_max=4.6;pm.scale_min=.4;pm.scale_max=1.;p.process_material=pm;var d:=QuadMesh.new();d.size=Vector2(.05,.16);d.material=Fx.pmat(Color(.7,.85,1,.5),"soft");p.draw_pass_1=d;p.position=Vector3(f[0],3.0,f[2]);p.visibility_aabb=AABB(Vector3(-4,-4,-4),Vector3(8,8,8));add_child(p)
	if cfg.get("snowfall",0)>0:
		snowfx=GPUParticles3D.new();snowfx.amount=int(cfg.snowfall*[.3,.7,1.][q]);snowfx.lifetime=6.;snowfx.preprocess=6.;var pm:=ParticleProcessMaterial.new();pm.emission_shape=ParticleProcessMaterial.EMISSION_SHAPE_BOX;pm.emission_box_extents=Vector3(16,1.5,11);pm.direction=Vector3(cfg.get("wind",.3),-1,.1);pm.spread=12;pm.initial_velocity_min=1.1;pm.initial_velocity_max=2.4;pm.gravity=Vector3(cfg.get("wind",.3)*.6,-.12,0);pm.turbulence_enabled=q>1;pm.turbulence_noise_strength=.6;pm.turbulence_noise_scale=3.;pm.scale_min=.5;pm.scale_max=1.4;snowfx.process_material=pm;var d:=QuadMesh.new();d.size=Vector2(.05,.05);d.material=Fx.pmat(cfg.get("flake",Color(1,1,1,.85)),"soft");snowfx.draw_pass_1=d;snowfx.visibility_aabb=AABB(Vector3(-20,-12,-14),Vector3(40,24,28));snowfx.local_coords=false;add_child(snowfx)
	if q>0:
		var L:float=data.len;var n:=int(ceil(L/36.))
		for i in n:
			var r:=ReflectionProbe.new();r.size=Vector3(L/n+4,14,data.w*2+12);r.position=Vector3((i+.5)*L/n,5,0);r.origin_offset=Vector3(0,-3.2,0);r.update_mode=ReflectionProbe.UPDATE_ONCE;r.interior=false;r.box_projection=true;r.max_distance=70;r.cull_mask=1;r.intensity=1.;r.ambient_mode=ReflectionProbe.AMBIENT_DISABLED;r.blend_distance=3.;add_child(r);probes.append(r)

func aim(c:Camera3D)->void: ## luz principal y contraluz ligadas al plano: los personajes siempre se leen
	var b:=c.global_basis;var f:=-b.z;f.y=0.;f=f.normalized();var r:=b.x;key.look_at_from_position(Vector3.ZERO,(f*.75+r*.62-Vector3.UP*.72).normalized(),Vector3.UP);rim.look_at_from_position(Vector3.ZERO,(-f*.9+r*-.45-Vector3.UP*.55).normalized(),Vector3.UP)
