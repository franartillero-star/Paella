class_name Lapiz extends Node3D
## Dibuja en volumen todo lo que se mueve. Cada cuadro se vuelve a pedir entero y los nodos se reutilizan.
## Las posiciones van en pixeles de juego (p = pies, z = altura): 16 px son una unidad de la escena
var mio:="";var w:Mundo3;var c:CanvasItem;var esc:=Vector2.ONE;var U:={};var K:={};var mb:=[];var bu:=[PackedFloat32Array(),PackedFloat32Array()];var cv:=[PackedVector3Array(),PackedVector3Array()];var cc:=[PackedColorArray(),PackedColorArray()];var ci:=[];var dr:=Vector3.RIGHT;var da:=Vector3.UP;var luz:=1.;var sf:Shader;var sp:Shader
var ss:Shader
func _init(m:Mundo3)->void:w=m
func _ready()->void:
	ss=load("res://shaders/silueta.gdshader");sf=load("res://shaders/figura.gdshader");sp=load("res://shaders/pieza3.gdshader")
	for i in 2:
		var q:=QuadMesh.new();q.size=Vector2.ONE;var u:=MultiMeshInstance3D.new();u.multimesh=MultiMesh.new();u.multimesh.transform_format=MultiMesh.TRANSFORM_3D;u.multimesh.use_colors=true;u.multimesh.use_custom_data=true;u.multimesh.mesh=q;u.multimesh.instance_count=420;u.multimesh.visible_instance_count=0;u.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;var t:=ShaderMaterial.new();t.shader=load("res://shaders/chispa3%s.gdshader"%["","b"][i]);t.render_priority=i+1;u.material_override=t;u.custom_aabb=AABB(Vector3(-9999,-99,-9999),Vector3(19999,199,19999));add_child(u);mb.append(u)
		var x:=MeshInstance3D.new();x.mesh=ArrayMesh.new();x.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;t=ShaderMaterial.new();t.shader=load("res://shaders/cinta3%s.gdshader"%["","b"][i]);t.render_priority=i;x.material_override=t;x.custom_aabb=AABB(Vector3(-9999,-99,-9999),Vector3(19999,199,19999));add_child(x);ci.append(x)
func limpia()->void: ## mapa nuevo: fuera nodos viejos
	for k in U:for x in U[k]:x.queue_free()
	U={};K={}
func empieza(ca:CanvasItem,e:Vector2)->void:
	c=ca;esc=e;K={};luz=clampf(.30+M3.LU*.9,.30,1.);var b:=w.cam.global_transform.basis;dr=b.x;da=b.y
	for i in 2:bu[i].clear();cv[i].clear();cc[i].clear()
func acaba()->void:
	for k in U:
		var n:int=K.get(k,0);var L:Array=U[k]
		for i in range(n,L.size()):if L[i].visible:L[i].visible=false
	for i in 2:
		var n:int=mini(420,bu[i].size()/20);var mm:MultiMesh=mb[i].multimesh;mm.visible_instance_count=n
		if n>0:bu[i].resize(420*20);mm.buffer=bu[i]
		var me:ArrayMesh=ci[i].mesh;me.clear_surfaces()
		if cv[i].size()>2:var A:=[];A.resize(Mesh.ARRAY_MAX);A[Mesh.ARRAY_VERTEX]=cv[i];A[Mesh.ARRAY_COLOR]=cc[i];me.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A)
static var bas:=0. ## altura del suelo de lo que se esta dibujando
static func v3(p:Vector2,z:=0.)->Vector3:return Vector3(p.x*.0625,(z+bas)*.0625,p.y*.0625)
func q(p:Vector2,z:=0.)->Vector2:return w.cam.unproject_position(v3(p,z))*esc ## del mundo a la capa de letras
func _nodo(k:String,me:Mesh)->MeshInstance3D:
	if not U.has(k):U[k]=[]
	var L:Array=U[k];var i:int=K.get(k,0);K[k]=i+1
	if i<L.size():L[i].visible=true;return L[i]
	var x:=MeshInstance3D.new();x.mesh=me;add_child(x);L.append(x);return x
## figura animada: fa y fb son cuadros, mz la mezcla; des destello (rgb, fuerza). ic: cuanto se vence el cuerpo (en el suelo, hacia donde)
func fig(n:String,p:Vector2,z:float,yaw:float,fa:int,fb:int,mz:=1.,m:=Color.WHITE,des:=Vector4.ZERO,al:=1.,es:=1.,ic:=Vector2.ZERO,pe:=Vector4.ZERO)->void:
	var F:=M3.lee(n)
	if F.is_empty():return
	_fi(n,F,p,z,yaw,Vector4(clampi(fa,0,F.nc-1),clampi(fb,0,F.nc-1),mz,F.esc*es),pe,Vector4.ZERO,Vector4(0,0,0,-1),m,des,al,ic)
## figura con su Anim: piernas, tronco y cabeza por separado
func cuerpo(n:String,p:Vector2,z:float,yaw:float,A:Anim,m:=Color.WHITE,des:=Vector4.ZERO,al:=1.,es:=1.,ic:=Vector2.ZERO)->void:
	var F:=M3.lee(n)
	if F.is_empty():return
	_fi(n,F,p,z,yaw,Vector4(A.fa.x,A.fa.y,A.fa.z,F.esc*es),A.fp,A.fs,Vector4(A.ti.x,A.ti.y,A.ti.z,F.rz),m,des,al,ic,A.ca,A.cuelga(p,z,yaw),Vector2(clampf(A.ti.y*1.1,-.9,.9),0.))
func _fi(n:String,F:Dictionary,p:Vector2,z:float,yaw:float,cu:Vector4,pe:Vector4,su:Vector4,to:Vector4,m:Color,des:Vector4,al:float,ic:Vector2,ca:=Vector4.ZERO,va:=Vector4.ZERO,mi:=Vector2.ZERO)->void:
	var x:=_nodo(n,F.m);if x.mesh!=F.m:x.mesh=F.m
	if x.material_override==null:var t:=ShaderMaterial.new();t.shader=sf;t.set_shader_parameter(&"hue",F.t);x.material_override=t
	var t:ShaderMaterial=x.material_override;t.set_shader_parameter(&"cua",cu);t.set_shader_parameter(&"cara",ca);t.set_shader_parameter(&"vai",va);t.set_shader_parameter(&"mir",mi);t.set_shader_parameter(&"pre",pe);t.set_shader_parameter(&"sup",su);t.set_shader_parameter(&"tor",to);t.set_shader_parameter(&"tin",Vector4(m.r,m.g,m.b,1));t.set_shader_parameter(&"des",des);t.set_shader_parameter(&"alfa",al*m.a)
	var si:bool=al*m.a>.6 and w.map!=null and w.map.ciudad and w.hh.size()>0 and n.left(2)!="v_" and w.oculto(p,(bas+z)*.0625)
	if si:
		var s:ShaderMaterial=t.next_pass
		if s==null:s=ShaderMaterial.new();s.shader=ss;s.render_priority=3;s.set_shader_parameter(&"hue",F.t);t.next_pass=s
		s.set_shader_parameter(&"cua",cu);s.set_shader_parameter(&"pre",pe);s.set_shader_parameter(&"sup",su);s.set_shader_parameter(&"tor",to);s.set_shader_parameter(&"sil",Color(1.,.30,.26,.80) if n.left(2)=="b_" else Color(1.,.84,.20,1.) if n.substr(2).get_slice("_",0)==mio else(Color(.20,.95,1.,1.) if n.left(2) in["w_","e_"] or n.substr(2).get_slice("_",0) in Dat.HE else Color(.92,.92,1.,1.)))
	elif t.next_pass:t.next_pass=null
	var b:=Basis(Vector3.UP,yaw);var L:=ic.length()
	if L>.004:b=Basis(Vector3(ic.y,0.,-ic.x)/L,L)*b
	x.transform=Transform3D(b,v3(p,z));var so:bool=al*m.a>.6;var dos:bool=F.has("lig") and F.lig!=F.m
	x.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if so and not dos else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	if dos and x.get_child_count()==0:var u:=MeshInstance3D.new();u.mesh=F.lig;u.material_override=t;u.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY;x.add_child(u) ## la sombra, con la figura ligera
	if x.get_child_count()>0:x.get_child(0).visible=so and dos
static func alto(n:String)->float:var F:=M3.lee(n);return F.alto*F.esc if not F.is_empty() else 30.
## pieza fija (objetos o_, iconos i_ o mobiliario)
func obj(n:String,p:Vector2,z:=0.,yaw:=0.,m:=Color.WHITE,es:=1.,incl:=0.,ladeo:=0.)->void:
	if not M3.hay(n):
		if M3.hay("o_"+n):n="o_"+n
		elif M3.hay("i_"+n):n="i_"+n
		else:return
	var li:=m==Color.WHITE;var x:=_nodo(n if li else n+"*",M3.pieza(n))
	if not li:
		if x.get_surface_override_material(0)==null:var t:=ShaderMaterial.new();t.shader=sp;t.set_shader_parameter("mur",M3.muro_t());t.set_shader_parameter("ver",0.);x.set_surface_override_material(0,t)
		var t:ShaderMaterial=x.get_surface_override_material(0);t.set_shader_parameter("tin",Vector4(m.r,m.g,m.b,1));t.set_shader_parameter("alfa",m.a)
	var b:=Basis(Vector3.UP,yaw)
	if incl!=0.:b=b*Basis(Vector3.RIGHT,incl)
	if ladeo!=0.:b=b*Basis(Vector3.BACK,ladeo)
	x.transform=Transform3D(b.scaled(Vector3.ONE*es),v3(p,z))
func obj_b(n:String,p:Vector2,z:float,b:Basis)->void: ## con un giro cualquiera
	if M3.hay(n):_nodo(n,M3.pieza(n)).transform=Transform3D(b,v3(p,z))
## mota: P en la escena, s tamano en pixeles de juego
func mota(P:Vector3,s:float,m:Color,ti:=0,bri:=false)->void:
	var k:=s*.0625;var e:=w.ojo;var i:=int(bri)
	if bu[i].size()>=8400:return
	bu[i].append_array(PackedFloat32Array([dr.x*k,da.x*k,e.x*k,P.x,dr.y*k,da.y*k,e.y*k,P.y,dr.z*k,da.z*k,e.z*k,P.z,m.r,m.g,m.b,m.a,ti,0,0,0]))
func halo(p:Vector2,z:float,r:float,m:Color)->void:mota(v3(p,z)+w.ojo*.35,r*2.,m,2,true)
func tri(a:Vector3,b:Vector3,d:Vector3,ca:Color,cb:Color,cd:Color,bri:=false)->void:
	var i:=int(bri);cv[i].append_array([a,b,d]);cc[i].append_array([ca,cb,cd])
func cinta(a:Vector3,b:Vector3,g:float,m:Color,bri:=false,m2=null)->void: ## linea con grosor en pixeles de juego
	var u:=(b-a).cross(w.ojo).normalized()*g*.03125;var m_:Color=m if m2==null else m2;tri(a-u,a+u,b+u,m,m,m_,bri);tri(a-u,b+u,b-u,m,m_,m_,bri)
func aro(p:Vector2,z:float,r:float,g:float,m:Color,bri:=false,a0:=0.,a1:=TAU,n:=0)->void: ## aro tumbado en el suelo
	var N:=n if n>0 else clampi(int(r*.8),12,48);var o:=v3(p,z);var r0:=maxf(0.,r-g*.5)*.0625;var r1:=(r+g*.5)*.0625
	for i in N:
		var a:=lerpf(a0,a1,float(i)/N);var b:=lerpf(a0,a1,float(i+1)/N);var ua:=Vector3(cos(a),0,sin(a));var ub:=Vector3(cos(b),0,sin(b));tri(o+ua*r0,o+ua*r1,o+ub*r1,m,m,m,bri);tri(o+ua*r0,o+ub*r1,o+ub*r0,m,m,m,bri)
func disco(p:Vector2,z:float,r:float,m:Color,bri:=false)->void:aro(p,z,r*.5,r,m,bri)
func sombra(p:Vector2,r:float,k:float)->void: ## mancha suave bajo los pies
	if k<.02:return
	var o:=v3(p,.6);var c0:=Color(.03,.02,.07,k);var c1:=Color(.03,.02,.07,0.);var R:=r*.0625*1.5
	for i in 10:tri(o,o+Vector3(cos(i*.62832),0,sin(i*.62832))*R,o+Vector3(cos((i+1)*.62832),0,sin((i+1)*.62832))*R,c0,c1,c1)
func txt(t:String,p:Vector2,z:float,m:Color)->void:T.s(c,t,q(p,z),m,0)
func barra(p:Vector2,z:float,an:float,v:float,m:Color)->void:
	var o:=q(p,z).round();c.draw_rect(Rect2(o+Vector2(-an*.5-1,-1),Vector2(an+2,4)),Color(.06,.03,.10,.85));c.draw_rect(Rect2(o+Vector2(-an*.5,0),Vector2(roundf(an*clampf(v,0.,1.)),2)),m)
