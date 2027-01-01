class_name Cabezon extends Node
## La cara del que habla, en vivo: la misma figura del juego vista de cerca, que mueve la boca, parpadea y pone el gesto de lo que dice
var vp:SubViewport;var cam:Camera3D;var x:MeshInstance3D;var t:ShaderMaterial;var A:=Anim.new();var fig:="";var uso:=0;var n:=0;var bo:=0.;var ca:=Vector4.ZERO;var ob:=Vector2.ZERO;var esc:=1.;var cue:=Vector3.ZERO;var sal:=0.;var lug:=Vector2(400,0)
func _ready()->void:
	vp=SubViewport.new();vp.size=Vector2i(384,384);vp.own_world_3d=true;vp.transparent_bg=true;vp.render_target_update_mode=SubViewport.UPDATE_DISABLED;vp.msaa_3d=Viewport.MSAA_4X if int(G.cfg.cal)>1 else Viewport.MSAA_2X;add_child(vp)
	cam=Camera3D.new();cam.fov=24.;vp.add_child(cam);var l:=DirectionalLight3D.new();vp.add_child(l);l.look_at_from_position(Vector3.ZERO,Vector3(-.55,-.55,-.85));l.light_color=Color(1.,.92,.76);l.light_energy=1.15
	t=ShaderMaterial.new();t.shader=load("res://shaders/figura.gdshader");t.set_shader_parameter("propia",Vector4(.27,.28,.46,1.));x=MeshInstance3D.new();x.material_override=t;vp.add_child(x)
## k: quien habla; que ropa lleva; hab: esta hablando; dice: la frase (de ahi sale el gesto)
func pide(k:String,fg:String,hab:bool,dice:String)->Texture2D:
	if fg!=fig:
		var d:=M3.lee(fg)
		if d.is_empty() or not d.has("fina"):return null
		fig=fg;x.mesh=d.fina;t.set_shader_parameter("hue",d.t);esc=d.esc;A.de(fg);cue=d.get("cue",Vector3(0,21,0))*esc*.0625;sal=1.;A.pon("idl",0.,true,0.);ca=Vector4.ZERO
	if uso<=0:sal=1.
	uso=3;n+=1;sal=move_toward(sal,0.,.07)
	var ce:=0.;var ri:=.12
	if "JA" in dice.to_upper() and ("jaj" in dice.to_lower() or "ja, ja" in dice.to_lower()):ri=1.
	elif "!" in dice:ce=.75 if dice.hash()%3>0 else -.9;ri=0. if ce>0. else .15
	elif "?" in dice:ce=-.55
	elif "…" in dice or "..." in dice:ce=-.25;ri=-.1
	elif dice.hash()%4==0:ri=.55
	if n%4==0:bo=randf_range(.15,1.) if hab else 0.
	if n%74==0:ob=Vector2([-.7,0.,0.,0.,.7][randi()%5],0.)
	var pa:=1. if n%167<5 or n%431<5 else 0.
	ca=Vector4(lerpf(ca.x,bo,.42),pa,lerpf(ca.z,ce,.12),lerpf(ca.w,clampf(ri,0.,1.),.10));A.pon("idl",n/21.,true,12.);A.ti.y=lerpf(A.ti.y,ob.x*.22+(.10*sin(n*.05) if hab else 0.),.07);A.ti.z=lerpf(A.ti.z,.05*sin(n*.09) if hab else 0.,.1)
	t.set_shader_parameter("cua",Vector4(A.fa.x,A.fa.y,A.fa.z,esc));t.set_shader_parameter("pre",A.fp);t.set_shader_parameter("tor",Vector4(0,A.ti.y,A.ti.z,A.rz));t.set_shader_parameter("cara",ca);t.set_shader_parameter("mir",ob);t.set_shader_parameter("vai",Vector4(-A.ti.y*3.+sin(n*.04)*.3,0.,0.,0.))
	var o:=cue+Vector3(0.,.20,.06);cam.look_at_from_position(o+Vector3(.50+.05*sin(n*.01),.06,2.55)*(1.+sal*.25),o);return vp.get_texture()
func _process(_d:float)->void:
	uso-=1;vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS if uso>0 else SubViewport.UPDATE_DISABLED
