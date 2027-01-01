class_name Figurin extends Node
## Los cinco en volumen para los menus: una sola imagen con una casilla por cabeza
const CX:=104;const CY:=130;const U_:=40.
var vp:SubViewport;var F:={};var n:=0;var uso:=0
func _ready()->void:
	vp=SubViewport.new();vp.size=Vector2i(CX*5,CY);vp.own_world_3d=true;vp.transparent_bg=true;vp.render_target_update_mode=SubViewport.UPDATE_DISABLED;add_child(vp)
	var c:=Camera3D.new();c.projection=Camera3D.PROJECTION_ORTHOGONAL;c.keep_aspect=Camera3D.KEEP_HEIGHT;c.size=CY/U_;vp.add_child(c);c.look_at_from_position(Vector3(0,4.5,12),Vector3(0,1.32,0))
	var l:=DirectionalLight3D.new();vp.add_child(l);l.look_at_from_position(Vector3.ZERO,Vector3(.75,-.75,-.9));l.light_color=Color(1.,.90,.62);l.light_energy=1.25;l.shadow_enabled=false
	var sh:Shader=load("res://shaders/figura.gdshader")
	for i in 5:
		var h:String=Dat.HE[i];var d:=M3.lee("p_"+h);var x:=MeshInstance3D.new();x.mesh=d.m;var t:=ShaderMaterial.new();t.shader=sh;t.set_shader_parameter("hue",d.t);t.set_shader_parameter("propia",Vector4(.24,.26,.52,1.));x.material_override=t;x.position=Vector3((i-2)*CX/U_,0,0);vp.add_child(x);F[h]=[x,t,"idl",d.esc,Anim.new().de("p_"+h),"p_"+h]
func viste(h:String)->void: ## la ropa que lleve en la partida
	var n_:String=Ent.M.ropa(h) if Ent.M and Ent.M.j and Ent.M.j.jugando else "p_"+h
	if F[h][5]==n_:return
	var d:=M3.lee(n_);F[h][0].mesh=d.m;F[h][1].set_shader_parameter("hue",d.t);F[h][3]=d.esc;F[h][4].de(n_);F[h][5]=n_
func pide(h:String,an:String)->Texture2D:viste(h);F[h][2]=an;uso=3;return vp.get_texture()
func cua(h:String)->Rect2:return Rect2(Dat.HE.find(h)*CX,0,CX,CY)
func _process(_d:float)->void:
	uso-=1;vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS if uso>0 else SubViewport.UPDATE_DISABLED
	if uso<=0:return
	n+=1
	for h in F:
		var a:Array=F[h];var A:Anim=a[4];var i_:int=Dat.HE.find(h);var q:=n/20.+i_*1.3;A.pon(a[2],q if a[2]=="idl" else minf(q,A.lar(a[2])-1.),a[2]=="idl",12.);A.ti.y=.30*sin(n*.013+i_*2.)
		a[1].set_shader_parameter("cua",Vector4(A.fa.x,A.fa.y,A.fa.z,a[3]));a[1].set_shader_parameter("pre",A.fp);a[1].set_shader_parameter("tor",Vector4(0,A.ti.y,0,A.rz));a[0].rotation.y=.35+.30*sin(n*.018+i_)
