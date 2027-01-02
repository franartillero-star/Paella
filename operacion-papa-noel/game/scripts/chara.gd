class_name Chara extends Node3D
## Modelo animado de un personaje: esqueleto, biblioteca de captura, cara, fisica secundaria y ragdoll.
static var MATS:={};static var LIB:AnimationLibrary;static var PATH:={}
var id:="";var root:Node3D;var sk:Skeleton3D;var ap:AnimationPlayer;var pose:Pose;var hip:=1.;var clip:="";var _t:=0.;var length:=0.;var morphs:Array=[];var face:={};var want:={};var _bl:=1.;var talk:=0.
var bones:={};var meshes:Array=[];var height:=1.75;var rag:PhysicalBoneSimulator3D;var att:={};var mscale:=1.;var hurt:=0.
const FACES:={"calma":{"smile":.15},"feliz":{"smile":1.},"rie":{"smile":1.,"open":.6},"furia":{"angry":1.,"effort":.3},"grito":{"angry":.9,"open":1.},"esfuerzo":{"effort":1.,"angry":.6},"dolor":{"effort":1.,"open":.4},"sorpresa":{"surprise":1.,"open":.55}}
func setup(cid:String,quality:=2,sc:=1.)->void:
	id=cid;mscale=sc
	if LIB==null:LIB=load("res://anim/lib.res");PATH=LIB.get_meta("path")
	root=(load("res://chars/%s.glb"%cid) as PackedScene).instantiate();add_child(root);root.scale=Vector3.ONE*sc;sk=root.find_children("*","Skeleton3D",true,false)[0]
	hip=sk.get_bone_global_rest(sk.find_bone("hips")).origin.y;sk.motion_scale=hip;hip*=sc
	ap=AnimationPlayer.new();sk.get_parent().add_child(ap);ap.root_node=ap.get_path_to(sk.get_parent());ap.add_animation_library("",LIB);ap.callback_mode_process=AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_PHYSICS
	sk.physics_interpolation_mode=Node.PHYSICS_INTERPOLATION_MODE_INHERIT
	for i in sk.get_bone_count():bones[sk.get_bone_name(i)]=i
	height=(sk.get_bone_global_rest(bones.head).origin.y+.22)*sc
	pose=Pose.new();sk.add_child(pose);pose.init(sk)
	for m:MeshInstance3D in root.find_children("*","MeshInstance3D",true,false):
		m.layers=2;meshes.append(m);m.gi_mode=GeometryInstance3D.GI_MODE_DISABLED;m.extra_cull_margin=.6;m.lod_bias=[.7,1.2,2.][quality]
		for i in m.mesh.get_surface_count():m.set_surface_override_material(i,_mat(m.mesh.surface_get_material(i)))
		if m.mesh.get_blend_shape_count()>0:
			morphs.append(m)
			for i in m.mesh.get_blend_shape_count():face[str(m.mesh.get_blend_shape_name(i))]=0.
	if quality>0:_springs(quality)
	_blob();expr("calma");play("idle",0.)
var blob:MeshInstance3D;var bm:ShaderMaterial;var ground:=0.
func _blob()->void:
	blob=MeshInstance3D.new();var pm:=PlaneMesh.new();pm.size=Vector2(2.4,2.4)*mscale;blob.mesh=pm;bm=ShaderMaterial.new();bm.shader=load("res://shaders/blob.gdshader");blob.material_override=bm;blob.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;blob.top_level=true;blob.layers=2;add_child(blob)
func _shadow()->void: ## sombra de contacto que sigue cadera y pies
	var h:=bone("hips");var a:=bone("footL");var b:=bone("footR");blob.global_position=Vector3(h.x,ground+.025,h.z);var up:=clampf(1.-(h.y-ground-hip)*.55,0.,1.) if h.y>ground else 1.
	bm.set_shader_parameter("feet",Vector4(a.x-h.x,a.z-h.z,b.x-h.x,b.z-h.z)/mscale);bm.set_shader_parameter("k",Vector3(.46*up,.62*clampf(1.35-(a.y-ground)*3.2,0,1),.62*clampf(1.35-(b.y-ground)*3.2,0,1)))
func _springs(q:int)->void:
	var L:=[["hat1","hat2",.55,2.2,.35]]
	for h in["hairL","hairR","hairB"]:L.append([h+"1",h+"2",1.2,2.5,.4])
	if q>1:
		for h in["F","B","L","R"]:L.append(["skirt"+h+"1","skirt"+h+"2",1.4,2.,.5])
	var s:=SpringBoneSimulator3D.new();sk.add_child(s);L=L.filter(func(a):return bones.has(a[0]) and bones.has(a[1]));s.setting_count=L.size()
	for i in L.size():
		s.set_root_bone_name(i,L[i][0]);s.set_end_bone_name(i,L[i][1]);s.set_extend_end_bone(i,true);s.set_end_bone_length(i,.12);s.set_end_bone_direction(i,SkeletonModifier3D.BONE_DIRECTION_FROM_PARENT)
		s.set_stiffness(i,L[i][2]);s.set_drag(i,L[i][4]);s.set_gravity(i,L[i][3]);s.set_gravity_direction(i,Vector3.DOWN);s.set_radius(i,.02)
func play(c:String,blend:=.12,speed:=1.,from:=0.)->void:
	if not LIB.has_animation(c):push_error("clip "+c);return
	if clip==c and LIB.get_animation(c).loop_mode!=Animation.LOOP_NONE:ap.speed_scale=speed;return
	clip=c;length=LIB.get_animation(c).length;ap.speed_scale=speed;ap.stop(true) if ap.current_animation==c else null;ap.play(c,blend);_t=from
	if from>0.:ap.seek(from,false)
func time()->float: return ap.current_animation_position if ap.is_playing() else length
func done()->bool: return not ap.is_playing() or (ap.current_animation_position>=length-.02 and LIB.get_animation(clip).loop_mode==Animation.LOOP_NONE)
func _samp(t:float)->Vector2:
	var p:PackedVector2Array=PATH[clip];var x:=clampf(t*30.,0,p.size()-1);var i:=int(x);return p[i].lerp(p[mini(i+1,p.size()-1)],x-i)
func rootstep()->Vector2: ## desplazamiento (x,z) del clip desde la ultima llamada, en metros
	if not PATH.has(clip):return Vector2.ZERO
	var t:=time();var d:=_samp(t)-_samp(_t)
	if t<_t:d=_samp(length)-_samp(_t)+_samp(t)-_samp(0)
	_t=t;return d*hip
func expr(e:String)->void: want=FACES.get(e,{})
func bone(b:String)->Vector3: return sk.global_transform*sk.get_bone_global_pose(bones[b]).origin
func attach(b:String,n:Node3D)->BoneAttachment3D:
	var a:=BoneAttachment3D.new();a.bone_name=b;sk.add_child(a);a.add_child(n);return a
func _process(dt:float)->void:
	_bl-=dt;_shadow()
	if _bl<-.13:_bl=randf_range(1.6,5.)
	var bk:=clampf(1.-absf(_bl+.065)/.065,0,1) if _bl<0. else 0.;talk=maxf(0.,talk-dt);var tk:=(absf(sin(Time.get_ticks_msec()*.014))*.75) if talk>0. else 0.
	pose.jaw=maxf(float(face.get("open",0.)),tk)
	for k in face:
		var v:float=bk if k=="blink" else float(want.get(k,0.))
		if k=="open":v=maxf(v,tk)
		face[k]=v if k=="blink" else lerpf(face[k],v,1.-exp(-12.*dt))
	for m:MeshInstance3D in morphs:
		for i in m.mesh.get_blend_shape_count():m.set_blend_shape_value(i,face[str(m.mesh.get_blend_shape_name(i))])
	if hurt>0.:
		hurt=maxf(0.,hurt-dt*5.);_tint(Color(1,.85,.7),hurt*.55)
var _ov:StandardMaterial3D
func _tint(c:Color,a:float)->void:
	if _ov==null:_ov=StandardMaterial3D.new();_ov.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED;_ov.blend_mode=BaseMaterial3D.BLEND_MODE_ADD;_ov.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA
	_ov.albedo_color=Color(c.r*a,c.g*a,c.b*a,1.)
	for m in meshes:m.material_overlay=_ov if a>.01 else null
func glow(c:Color,a:float)->void: hurt=0.;_tint(c,a)
const RB:=[["hips",.15,.20,14.,""],["chest",.15,.26,16.,"hips"],["head",.11,.22,5.,"chest"],["armL",.055,0.,2.5,"chest"],["foreL",.045,0.,1.8,"armL"],["armR",.055,0.,2.5,"chest"],["foreR",.045,0.,1.8,"armR"],["thighL",.08,0.,7.,"hips"],["shinL",.06,0.,4.,"thighL"],["thighR",.08,0.,7.,"hips"],["shinR",.06,0.,4.,"thighR"]]
const NX:={"armL":"foreL","foreL":"handL","armR":"foreR","foreR":"handR","thighL":"shinL","shinL":"footL","thighR":"shinR","shinR":"footR"}
func ragdoll(vel:Vector3)->void: ## cuerpo fisico completo (11 huesos, Jolt)
	if rag:return
	rag=PhysicalBoneSimulator3D.new();sk.add_child(rag)
	for r in RB:
		var b:=PhysicalBone3D.new();b.name="PB_"+r[0];b.bone_name=r[0];b.mass=r[3];b.collision_layer=0;b.collision_mask=1|8;b.linear_damp=.15;b.angular_damp=1.6;b.friction=.9;b.bounce=.12
		var c:=CollisionShape3D.new();var s:=CapsuleShape3D.new();s.radius=r[1];var off:=Vector3.ZERO;var dir:=Vector3.UP
		var p0:=sk.get_bone_global_rest(bones[r[0]]).origin
		if NX.has(r[0]):var v:=sk.get_bone_global_rest(bones[NX[r[0]]]).origin-p0;s.height=v.length()+r[1];off=v*.5;dir=v.normalized()
		else:s.height=maxf(r[2]+r[1]*2.,r[1]*2.01);off=Vector3(0,r[2]*.5,0)
		c.shape=s;c.basis=Basis(Quaternion(Vector3.UP,dir)) if dir.dot(Vector3.UP)>-.999 else Basis(Vector3.RIGHT,PI);b.add_child(c);b.body_offset=Transform3D(Basis.IDENTITY,off);c.position=Vector3.ZERO;b.joint_offset=Transform3D(Basis.IDENTITY,-off)
		b.joint_type=PhysicalBone3D.JOINT_TYPE_CONE if r[4]!="" else PhysicalBone3D.JOINT_TYPE_NONE
		rag.add_child(b)
		if r[4]!="":b.set("joint_constraints/swing_span",[28.,40.,70.][0 if r[0] in["head","chest"] else (1 if r[0].begins_with("shin") or r[0].begins_with("fore") else 2)]);b.set("joint_constraints/twist_span",15.)
	ap.pause();pose.active=false;rag.active=true;rag.physical_bones_start_simulation()
	for b:PhysicalBone3D in rag.get_children():b.linear_velocity=vel*randf_range(.85,1.1)+Vector3(0,randf()*.6,0);b.angular_velocity=Vector3(randf_range(-3,3),randf_range(-2,2),randf_range(-3,3))
static func _mat(b:Material)->Material:
	if not b is BaseMaterial3D:return b
	if not MATS.has(b):
		var n:=ShaderMaterial.new();n.shader=load("res://shaders/char_d.gdshader" if b.cull_mode==BaseMaterial3D.CULL_DISABLED else "res://shaders/char.gdshader");n.set_shader_parameter("ta",b.albedo_texture);n.set_shader_parameter("tn",b.normal_texture);n.set_shader_parameter("tr",b.roughness_texture);MATS[b]=n
	return MATS[b]
func vanish(t:=.8)->Tween: ## se deshace en chispas
	var tw:=create_tween();tw.set_parallel()
	blob.visible=false
	for m:MeshInstance3D in meshes:
		m.material_overlay=null
		for i in m.mesh.get_surface_count():
			var o:=m.get_surface_override_material(i) as ShaderMaterial
			if o==null:continue
			var n:=o.duplicate() as ShaderMaterial;n.shader=load("res://shaders/char_x.gdshader");m.set_surface_override_material(i,n);tw.tween_method(func(v:float):n.set_shader_parameter("gone",v),0.,1.02,t)
	return tw
