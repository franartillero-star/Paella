extends SceneTree
# Captura sprites: -- modelo.glb anim.json salida px_por_m W H   (color + normales con profundidad, sin suavizar)
const FACES:={"calma":{"smile":.15},"feliz":{"smile":1.},"rie":{"smile":1.,"open":.6},"furia":{"angry":1.,"effort":.3},"grito":{"angry":.9,"open":1.},"esfuerzo":{"effort":1.,"angry":.6},"dolor":{"effort":1.,"open":.4},"sorpresa":{"surprise":1.,"open":.55},"habla":{"smile":.4,"open":.5},"serio":{"angry":.5}}
const S1="shader_type spatial;render_mode unshaded,cull_%s;uniform sampler2D ta:source_color,filter_linear_mipmap;void fragment(){ALBEDO=texture(ta,UV).rgb;}"
const S2="shader_type spatial;render_mode unshaded,cull_%s;uniform sampler2D tn:hint_normal,filter_linear_mipmap;void fragment(){vec3 m=texture(tn,UV).xyz*2.-1.;vec3 n=normalize(TANGENT*m.x*1.3+BINORMAL*m.y*1.3+NORMAL*max(m.z,.3));float d=(-VERTEX.z-4.)/4.;vec3 c=vec3(n.x*.5+.5,n.y*.5+.5,clamp(d,0.,1.));ALBEDO=mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}"
const PTS:=["head","chest","hips","handL","handR","footL","footR","foreL","foreR","shinL","shinR","toeL","toeR"]
var sk:Skeleton3D;var morphs:=[];var vps:=[];var B:=[]
func _init()->void: call_deferred("go")
func mat(src:Material,code:String)->ShaderMaterial:
	var s:=Shader.new();var b:=src as BaseMaterial3D;s.code=code%("disabled" if b and b.cull_mode==BaseMaterial3D.CULL_DISABLED else "back");var m:=ShaderMaterial.new();m.shader=s
	if b:m.set_shader_parameter("ta",b.albedo_texture);m.set_shader_parameter("tn",b.normal_texture)
	return m
func put(a:Dictionary,b:Dictionary,t:float)->void:
	for i in B.size():
		if B[i]>=0:
			var q:Array=a.q[i];var r:Array=b.q[i];sk.set_bone_pose_rotation(B[i],Quaternion(q[0],q[1],q[2],q[3]).slerp(Quaternion(r[0],r[1],r[2],r[3]),t))
	sk.set_bone_pose_position(B[0],Vector3(a.h[0],a.h[1],a.h[2]).lerp(Vector3(b.h[0],b.h[1],b.h[2]),t)*sk.motion_scale)
func go()->void:
	var A:=OS.get_cmdline_user_args();var J:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(A[1]));var pm:=float(A[3]);var W:=int(A[4]);var H:=int(A[5]);var SS:=4
	var gd:=GLTFDocument.new();var gs:=GLTFState.new();gd.append_from_file(A[0],gs);var r:=gd.generate_scene(gs) as Node3D;var pv:=Node3D.new();root.add_child(pv);pv.add_child(r);sk=r.find_children("*","Skeleton3D",true,false)[0];sk.motion_scale=sk.get_bone_global_rest(sk.find_bone("hips")).origin.y
	for n in J.bones:B.append(sk.find_bone(n))
	for m:MeshInstance3D in r.find_children("*","MeshInstance3D",true,false):
		var n:=m.duplicate() as MeshInstance3D;m.get_parent().add_child(n);m.layers=1;n.layers=2
		for i in m.mesh.get_surface_count():var o:=m.mesh.surface_get_material(i);m.set_surface_override_material(i,mat(o,S1));n.set_surface_override_material(i,mat(o,S2))
		if m.mesh.get_blend_shape_count()>0:morphs.append(m);morphs.append(n)
	var L:=[["hat1","hat2",.55,2.2,.35]]
	for h in["hairL","hairR","hairB"]:L.append([h+"1",h+"2",1.3,2.2,.55])
	for h in["F","B","L","R"]:L.append(["skirt"+h+"1","skirt"+h+"2",1.2,2.,.45])
	L=L.filter(func(a):return sk.find_bone(a[0])>=0 and sk.find_bone(a[1])>=0);var s:=SpringBoneSimulator3D.new();sk.add_child(s);s.setting_count=L.size()
	for i in L.size():
		s.set_root_bone_name(i,L[i][0]);s.set_end_bone_name(i,L[i][1]);s.set_extend_end_bone(i,true);s.set_end_bone_length(i,.12);s.set_end_bone_direction(i,SkeletonModifier3D.BONE_DIRECTION_FROM_PARENT);s.set_stiffness(i,L[i][2]);s.set_drag(i,L[i][4]);s.set_gravity(i,L[i][3]);s.set_gravity_direction(i,Vector3.DOWN);s.set_radius(i,.02)
	for k in 2:
		var v:=SubViewport.new();v.size=Vector2i(W,H)*SS;v.transparent_bg=true;v.msaa_3d=Viewport.MSAA_DISABLED;v.render_target_update_mode=SubViewport.UPDATE_DISABLED;root.add_child(v);v.world_3d=root.world_3d
		var c:=Camera3D.new();c.projection=Camera3D.PROJECTION_ORTHOGONAL;c.size=H/pm;c.keep_aspect=Camera3D.KEEP_HEIGHT;c.cull_mask=1<<k;c.near=.1;c.far=12.;v.add_child(c);var pit:=deg_to_rad(3.);var cy:=H/pm*.5-24./pm+(float(A[6]) if A.size()>6 else 0.);c.position=Vector3(0,cy+6.*sin(pit),6.*cos(pit));c.rotation.x=-pit;vps.append(v)
	var meta:=[];var fl:=FileAccess.open(A[2]+".bin",FileAccess.WRITE);var pr:Dictionary;var pc:=""
	for f in J.frames:
		pv.rotation.y=deg_to_rad(f.yaw);var want:Dictionary=FACES[f.e]
		for m:MeshInstance3D in morphs:
			for i in m.mesh.get_blend_shape_count():m.set_blend_shape_value(i,want.get(str(m.mesh.get_blend_shape_name(i)),0.)*1.35)
		if f.c!=pc:
			pc=f.c;pr=f
			for i in 16:put(f,f,0.);await process_frame
		var k:=clampi(int(f.d),1,6)
		for j in range(1,k+1):put(pr,f,float(j)/k);await process_frame
		pr=f
		for v in vps:v.render_target_update_mode=SubViewport.UPDATE_ONCE
		put(f,f,0.);await process_frame;await RenderingServer.frame_post_draw
		for v in vps:var im:Image=v.get_texture().get_image();im.convert(Image.FORMAT_RGBA8);fl.store_buffer(im.get_data().compress(FileAccess.COMPRESSION_ZSTD) if false else im.get_data())
		var c:Camera3D=vps[0].get_camera_3d();var o:={}
		for n in PTS:var u:=c.unproject_position(sk.global_transform*sk.get_bone_global_pose(sk.find_bone(n)).origin)/SS;o[n]=[snappedf(u.x,.1),snappedf(u.y,.1)]
		meta.append(o)
	fl.close();var j:=FileAccess.open(A[2]+".json",FileAccess.WRITE);j.store_string(JSON.stringify({"w":W*SS,"h":H*SS,"o":[W*.5,vps[0].get_camera_3d().unproject_position(Vector3.ZERO).y/SS],"f":meta}));j.close();print("OK ",meta.size());quit()
