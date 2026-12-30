extends SceneTree
# Captura fotogramas de un personaje: pasada de color y pasada de normales+profundidad.
# uso: -- modelo.glb salida.json escala(px/m) W H yaw  clip:fps[:t0:t1:yaw:expr] ...
var A:PackedStringArray;var sk:Skeleton3D;var ap:AnimationPlayer;var morphs:=[];var face:={};var pv:Node3D
const FACES:={"calma":{"smile":.15},"feliz":{"smile":1.},"rie":{"smile":1.,"open":.6},"furia":{"angry":1.,"effort":.3},"grito":{"angry":.9,"open":1.},"esfuerzo":{"effort":1.,"angry":.6},"dolor":{"effort":1.,"open":.4},"sorpresa":{"surprise":1.,"open":.55},"habla":{"smile":.4,"open":.5},"serio":{"angry":.5}}
const S1="shader_type spatial;render_mode unshaded,cull_%s;uniform sampler2D ta:source_color,filter_linear_mipmap;uniform sampler2D tr:filter_linear_mipmap;void fragment(){ALBEDO=texture(ta,UV).rgb*1.;}"
const S2="shader_type spatial;render_mode unshaded,cull_%s;uniform sampler2D tn:hint_normal,filter_linear_mipmap;uniform sampler2D tr:filter_linear_mipmap;void fragment(){vec3 m=texture(tn,UV).xyz*2.-1.;m.y=-m.y*-1.;vec3 n=normalize(TANGENT*m.x*1.3+BINORMAL*m.y*1.3+NORMAL*max(m.z,.3));float d=(-VERTEX.z-4.)/4.;vec3 c=vec3(n.x*.5+.5,n.y*.5+.5,clamp(d,0.,1.));ALBEDO=mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}"
var vps:=[]
func _init()->void: call_deferred("go")
func mat(src:Material,code:String)->ShaderMaterial:
	var s:=Shader.new();var b:=src as BaseMaterial3D;s.code=code%("disabled" if b and b.cull_mode==BaseMaterial3D.CULL_DISABLED else "back");var m:=ShaderMaterial.new();m.shader=s
	if b:m.set_shader_parameter("ta",b.albedo_texture);m.set_shader_parameter("tn",b.normal_texture);m.set_shader_parameter("tr",b.orm_texture if b.get("orm_texture") else (b.ao_texture if b.ao_texture else b.roughness_texture))
	return m
var HY:=0.;var SY:=0.
var CUR:="";var HP0:=Vector3.ZERO
func rot(b:String,ax:Vector3,deg:float)->void:
	var i:=sk.find_bone(b);var g:=sk.get_bone_global_pose(i);sk.set_bone_pose_rotation(i,sk.get_bone_pose_rotation(i)*Quaternion((g.basis.inverse()*ax).normalized(),deg_to_rad(deg)))
var PIT:=0.;var EXG:=1.
func pose(t:float)->void: ## aplica el clip y gira la cabeza hacia la camara para que se reconozca la cara
	ap.seek(t,true)
	for b in["spine","neck","head"]:
		var i:=sk.find_bone(b);var g:=sk.get_bone_global_pose(i);var ax:=(g.basis.inverse()*Vector3.UP).normalized();sk.set_bone_pose_rotation(i,sk.get_bone_pose_rotation(i)*Quaternion(ax,deg_to_rad(SY if b=="spine" else HY*(.35 if b=="neck" else .65))))
	if PIT!=0.:rot("neck",Vector3.RIGHT,-PIT*.4);rot("head",Vector3.RIGHT,-PIT*.6)
	if CUR.begins_with("sit"): ## sentado a la mesa (brindis en sit2)
		for x in["L","R"]:rot("thigh"+x,Vector3.RIGHT,-84.);rot("shin"+x,Vector3.RIGHT,84.);rot("foot"+x,Vector3.RIGHT,2.)
		rot("armR",Vector3.RIGHT,-38. if CUR=="sit" else -70.);rot("foreR",Vector3.RIGHT,-62.);rot("armL",Vector3.RIGHT,-30.);rot("foreL",Vector3.RIGHT,-60.)
		var h:=sk.find_bone("hips");sk.set_bone_pose_position(h,sk.get_bone_pose_position(h)+Vector3(0,-.36,0)*sk.motion_scale)
func go()->void:
	A=OS.get_cmdline_user_args();PIT=float(OS.get_environment("PITCH"));EXG=maxf(1.,float(OS.get_environment("EXG")));var pm:=float(A[2]);var W:=int(A[3]);var H:=int(A[4]);var yaw0:=float(A[5]);var SS:=3
	var gd:=GLTFDocument.new();var gs:=GLTFState.new();gd.append_from_file(A[0],gs);var r:=gd.generate_scene(gs) as Node3D;pv=Node3D.new();root.add_child(pv);pv.add_child(r);sk=r.find_children("*","Skeleton3D",true,false)[0]
	var hip:float=sk.get_bone_global_rest(sk.find_bone("hips")).origin.y;sk.motion_scale=hip;var LIB:AnimationLibrary=load("res://lib.res")
	ap=AnimationPlayer.new();sk.get_parent().add_child(ap);ap.root_node=ap.get_path_to(sk.get_parent());ap.add_animation_library("",LIB);ap.callback_mode_process=AnimationMixer.ANIMATION_CALLBACK_MODE_PROCESS_MANUAL
	for m:MeshInstance3D in r.find_children("*","MeshInstance3D",true,false):
		var n:=m.duplicate() as MeshInstance3D;m.get_parent().add_child(n);m.layers=1;n.layers=2
		for i in m.mesh.get_surface_count():var o:=m.mesh.surface_get_material(i);m.set_surface_override_material(i,mat(o,S1));n.set_surface_override_material(i,mat(o,S2))
		if m.mesh.get_blend_shape_count()>0:morphs.append(m);morphs.append(n)
	var L:=[["hat1","hat2",.55,2.2,.35]]
	for h in["hairL","hairR","hairB"]:L.append([h+"1",h+"2",1.0,2.5,.35])
	for h in["F","B","L","R"]:L.append(["skirt"+h+"1","skirt"+h+"2",1.4,2.,.5])
	L=L.filter(func(a):return sk.find_bone(a[0])>=0 and sk.find_bone(a[1])>=0);var s:=SpringBoneSimulator3D.new();sk.add_child(s);s.setting_count=L.size()
	for i in L.size():
		s.set_root_bone_name(i,L[i][0]);s.set_end_bone_name(i,L[i][1]);s.set_extend_end_bone(i,true);s.set_end_bone_length(i,.12);s.set_end_bone_direction(i,SkeletonModifier3D.BONE_DIRECTION_FROM_PARENT);s.set_stiffness(i,L[i][2]);s.set_drag(i,L[i][4]);s.set_gravity(i,L[i][3]);s.set_gravity_direction(i,Vector3.DOWN);s.set_radius(i,.02)
	for k in 2:
		var v:=SubViewport.new();v.size=Vector2i(W,H)*SS;v.transparent_bg=true;v.msaa_3d=Viewport.MSAA_DISABLED;v.render_target_update_mode=SubViewport.UPDATE_DISABLED;root.add_child(v);v.world_3d=root.world_3d
		var c:=Camera3D.new();c.projection=Camera3D.PROJECTION_ORTHOGONAL;c.size=H/pm;c.keep_aspect=Camera3D.KEEP_HEIGHT;c.cull_mask=1<<k;c.near=.1;c.far=12.;v.add_child(c);var pit:=deg_to_rad(9.);var cy:=H/pm*.5-24./pm;c.position=Vector3(0,cy+6.*sin(pit),6.*cos(pit));c.rotation.x=-pit;vps.append(v)
	var out:={};var strip:=[];var meta:=[]
	for a in A.slice(6):
		var q:=a.split(":");var an:=LIB.get_animation(q[0]);var fps:=float(q[1]);var t0:=float(q[2]) if q.size()>2 and q[2]!="" else 0.;var t1:=float(q[3]) if q.size()>3 and q[3]!="" else an.length;var yw:=float(q[4]) if q.size()>4 and q[4]!="" else yaw0;var ex:=q[5] if q.size()>5 else "serio"
		pv.rotation.y=deg_to_rad(yw);HY=-yw*.6;CUR=q[6] if q.size()>6 and q[6]!="" else q[0];SY=(-14. if q[0] in["idle","walk","calm","run","jog","stun"] else 4.) if yw<100. else 0.;var want:Dictionary=FACES[ex]
		for m:MeshInstance3D in morphs:
			for i in m.mesh.get_blend_shape_count():m.set_blend_shape_value(i,want.get(str(m.mesh.get_blend_shape_name(i)),0.)*EXG)
		ap.play(q[0]);ap.speed_scale=0.;var lp:=an.loop_mode!=Animation.LOOP_NONE;var n:=maxi(1,int(round((t1-t0)*fps)));if not lp and n>1:n+=1
		for i in 14:pose(t0 if not lp else fposmod(t0+(i-14)/30.,an.length));await process_frame
		var pt:=t0
		for i in n:
			var t:=t0+(i/fps if lp else (t1-t0)*i/maxf(1,n-1));var k:=maxi(1,int(round((t-pt)*60.)))
			for j in range(1,k+1):pose(minf(lerpf(pt,t,float(j)/k),an.length));await process_frame
			pt=t;for v in vps:v.render_target_update_mode=SubViewport.UPDATE_ONCE
			pose(minf(t,an.length));await process_frame;await RenderingServer.frame_post_draw
			strip.append([vps[0].get_texture().get_image(),vps[1].get_texture().get_image()])
			var hp:=sk.global_transform*sk.get_bone_global_pose(sk.find_bone("hips")).origin;var hr:=sk.global_transform*sk.get_bone_global_pose(sk.find_bone("handR")).origin;var hl:=sk.global_transform*sk.get_bone_global_pose(sk.find_bone("handL")).origin;var hd:=sk.global_transform*sk.get_bone_global_pose(sk.find_bone("head")).origin
			var c:Camera3D=vps[0].get_camera_3d();var f:=func(p:Vector3)->Array:var u:=c.unproject_position(p)/SS;return [snappedf(u.x,.1),snappedf(u.y,.1)]
			var hb:=sk.global_transform*sk.get_bone_global_pose(sk.find_bone("handR"));meta.append([CUR,i,f.call(hr),f.call(hl),f.call(hd),f.call(hp),f.call(hr+hb.basis.y.normalized()*.5),f.call(hr+hb.basis.x.normalized()*.5),f.call(hr+hb.basis.z.normalized()*.5),fps,1 if lp else 0,snappedf(t,.001)])
	# tira de imagenes sin comprimir
	var fl:=FileAccess.open(A[1]+".bin",FileAccess.WRITE)
	for p in strip:
		for im:Image in p:im.convert(Image.FORMAT_RGBA8);fl.store_buffer(im.get_data())
	fl.close();var j:=FileAccess.open(A[1]+".json",FileAccess.WRITE);j.store_string(JSON.stringify({"w":W*SS,"h":H*SS,"o":[W*.5,vps[0].get_camera_3d().unproject_position(Vector3.ZERO).y/SS],"f":meta}));j.close();print("OK ",meta.size());quit()
