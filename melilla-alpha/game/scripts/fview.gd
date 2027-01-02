class_name FView extends Node2D
# Dibuja un luchador con su paleta, sombra de velocidad y temblor al recibir
const COL:={fran=["7a1020","ff8a30"],joserra=["101848","50a0ff"],nacho=["4a2408","ffc040"],jose=["06301c","40e090"],joaquin=["082858","ffe040"],mimoun=["043820","ffd850"],habiba=["400828","ff70b0"],joni=["082038","40f0f8"],issa=["401808","ff9838"],samuel=["0c1448","f0d070"],vijay=["28084a","ffb850"],casero=["082818","ffd040"]}
var c:Data.Fighter;var tex:Texture2D;var pal:Texture2D;var f:=0;var d:=1;var tr:=[];var gh:Node2D;var sh:=0;var fl:=0.;var flc:=Color.WHITE;var aura:=0;var tick:=0;var vis:=true
static var tc:={}
static func tx(p:String)->Texture2D:
	if not tc.has(p):tc[p]=load(p)
	return tc[p]
func setup(id:String,row:int)->FView:
	c=Data.get_f(id);tex=tx("res://chars/%s.png"%id);pal=tx("res://chars/%s_pal.png"%id);var m:=ShaderMaterial.new();m.shader=load("res://shaders/luchador.gdshader");m.set_shader_parameter("pal",pal);m.set_shader_parameter("row",float(row));material=m
	gh=StageV.Sub.new();gh.f=_g;var g:=ShaderMaterial.new();g.shader=load("res://shaders/ghost.gdshader");gh.material=g;gh.z_index=-1;add_child(gh);return self
func upd(sf:int,dir:int,p:Vector2,trail:bool,shake:int,tint:Color)->void:
	tick+=1
	if trail:tr.append([f,d,position,tick])
	tr=tr.filter(func(a):return tick-a[3]<14)
	f=sf;d=dir;position=p+Vector2((shake if tick%4<2 else -shake),0);fl=maxf(0.,fl-.12);var q:=flc;q.a=fl
	if aura>0:
		aura-=1
		if tick%6<3 and fl<=0.:q=Color(COL[c.id][1]);q.a=.35
	material.set_shader_parameter("flash",q);material.set_shader_parameter("tint",tint);queue_redraw();gh.queue_redraw()
func flash(k:float,co:=Color.WHITE)->void:fl=k;flc=co
func _draw()->void:
	if vis:put(self,f,d)
func put(n:Node2D,i:int,s:int,o:=Vector2.ZERO,co:=Color.WHITE)->void:
	var F:PackedInt32Array=c.fr[i];n.draw_set_transform(o,0,Vector2(s,1));n.draw_texture_rect_region(tex,Rect2(F[4],F[5],F[2],F[3]),Rect2(F[0],F[1],F[2],F[3]),co)
func _g(n:Node2D)->void:
	var co:=Color(COL[c.id][1])
	for a in tr:
		if (tick-a[3])%3==0:co.a=.5*(1.-(tick-a[3])/14.);put(n,a[0],a[1],(a[2]-position).round(),co)
