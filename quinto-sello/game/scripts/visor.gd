extends Node
## banco de figuras (no va en el APK): godot res://visor.tscn -- figuras=p_fran,p_jose cuadro=0 modo=cara|cuerpo|giro cara=0,0,0,0 w=1600 h=800 out=...
var n:=0;var A:={}
func _ready()->void:
	for a in OS.get_cmdline_user_args():
		var k:=a.split("=");A[k[0]]=k[1] if k.size()>1 else ""
	var R=load("res://scripts/m3.gd");G.cfg.cal=int(A.get("cal","2"))
	var gs:=RenderingServer;gs.global_shader_parameter_set("m_luz",ImageTexture.create_from_image(Image.create(4,4,false,Image.FORMAT_RGB8)));gs.global_shader_parameter_set("m_amb",Vector4(.24,.26,.46,0));gs.global_shader_parameter_set("m_sala",Vector4(0,0,-1,0))
	var e:=WorldEnvironment.new();var en:=Environment.new();en.background_mode=Environment.BG_COLOR;en.background_color=Color(.36,.42,.5);en.ambient_light_source=Environment.AMBIENT_SOURCE_DISABLED;e.environment=en;add_child(e)
	var l:=DirectionalLight3D.new();add_child(l);l.look_at_from_position(Vector3.ZERO,Vector3(.62,-.9,-.62));l.light_color=Color(1.,.90,.68);l.light_energy=1.25;l.shadow_enabled=true;l.directional_shadow_mode=DirectionalLight3D.SHADOW_ORTHOGONAL;l.directional_shadow_max_distance=12.;l.shadow_bias=.03;l.shadow_normal_bias=.6
	RenderingServer.directional_shadow_atlas_set_size(4096,true)
	var L:PackedStringArray=A.get("figuras","p_fran").split(",");var mo:String=A.get("modo","cuerpo");var W:=float(A.get("w","1600"));var H:=float(A.get("h","800"));var sh:Shader=load("res://shaders/figura.gdshader");var v:PackedStringArray=str(A.get("yaws","0.35")).split(",");var N:int=L.size()*v.size();var c:=Camera3D.new();add_child(c);c.fov=20.;var paso:=float(A.get("paso","1.05" if mo=="cara" else "2.1"));var x0:=-paso*(N-1)*.5;var i:=0
	for f in L:
		var d:Dictionary=R.lee(f)
		for y in v:
			for q in [f]+(Array(A.get("con","").split(",")) if A.has("con") else []):
				var D:Dictionary=R.lee(q);var x:=MeshInstance3D.new();x.mesh=D.fina if D.has("fina") and not A.has("baja") else D.m;var t:=ShaderMaterial.new();t.shader=sh;t.set_shader_parameter("hue",D.t);var an:String=A.get("an","idl");var c0:=int(A.get("cuadro","0"));var c1:int=(int(D.an[an][0])+c0%int(D.an[an][1]) if D.an.has(an) else c0);t.set_shader_parameter("cua",Vector4(c1,c1,0,D.esc));t.set_shader_parameter("tor",Vector4(0,0,0,D.rz))
				var ca:PackedStringArray=A.get("cara","0,0,0,0").split(",");t.set_shader_parameter("cara",Vector4(float(ca[0]),float(ca[1]),float(ca[2]),float(ca[3])));x.material_override=t;x.position=Vector3(x0+i*paso,0,0);x.rotation.y=float(y);add_child(x)
			i+=1
	var g:=MeshInstance3D.new();var pm:=PlaneMesh.new();pm.size=Vector2(60,60);g.mesh=pm;var sm:=StandardMaterial3D.new();sm.albedo_color=Color(.40,.38,.36);g.material_override=sm;add_child(g)
	var al:=float(A.get("alto","1.72" if mo=="cara" else "1.15"));var dist:=float(A.get("dist",str(paso*N*.5/tan(deg_to_rad(10.))/(W/H)*1.03)));var el:=float(A.get("el",".12" if mo=="cara" else ".30"));c.look_at_from_position(Vector3(0,al+sin(el)*dist,cos(el)*dist),Vector3(0,al,0))
func _process(_d:float)->void:
	n+=1
	if n==6:get_tree().root.get_texture().get_image().save_png(A.get("out","/tmp/v.png"));get_tree().quit()
