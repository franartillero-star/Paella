class_name Fotos extends RefCounted
## Modo foto: se para el juego, se coloca a los cinco, se elige gesto, luz y marco, y se manda por el movil
const GE:=[["Tan tranquilo","idl",.05,-1],["¡Victoria!","vic",.11,-1],["Partidos de risa","ris",.16,-1],["Saludando","sal",.11,-1],["Bailando","bai",.15,-1],["Señalando","ind",.06,3],["Quejándose","que",.10,-1],["Aplaudiendo","apl",.16,-1],["Chócala","chc",.1,2],["Pegando","a3",.1,3],["Mazazo","maz",.1,2],["En guardia","gua",.1,1],["Apuntando","apu",.1,1],["Con el móvil","fid",.045,-1],["Sentado","sen",.04,-1],["Presumiendo","ens",.1,2],["Por los suelos","cai",.1,4],["Corriendo","cor",.20,-1]]
const MA:=["SIN MARCO","POSTAL","CINE","AZULEJO","PERIÓDICO","VERBENA","CARRETE"]
const HO:=[["DE DÍA",13.],["ATARDECER",19.6],["DE NOCHE",22.5],["AMANECER",7.3]]
const TIT:=["CINCO AMIGOS SALVAN LA NOCHE Y NADIE LES INVITA","VECINOS: «LLEGAN TARDE, PERO LLEGAN»","JOSERRA SE QUEDA HASTA EL FINAL. FUENTES LO DUDAN","DETENIDA UNA SOMBRA CON UN JAMÓN","EL LEVANTE SE LLEVA TRES GORRAS Y UNA DIGNIDAD","«ESTO CON VEINTE AÑOS NO PASABA», DECLARAN","SE BUSCA CAMARERO. LLEVAN PIDIENDO DESDE LAS DIEZ"]
var j:Node;var m:Mundo;var L:=[];var sel:=0;var marco:=0;var hor:=-1;var h0:=12.;var c0:=0;var al:=9.;var g:=0.;var pi:=.36;var c:=Vector2.ZERO;var y:=1.2;var n:=0;var dispara:=0;var ult:="";var tx:Texture2D=null;var tit:=0;var modo:=-1;var solo:=false;var ded:={};var pel_:=0.
func abre(j_:Node)->void:
	j=j_;m=j.m;h0=float(m.est.hora);c0=int(G.cfg.cal);G.cfg.cal=3;m.vis.mide();g=m.vis.giro;c=m.yo.p;tit=randi()%TIT.size();L=[]
	var u:=Vector2(sin(g),cos(g));var r_:=Vector2(u.y,-u.x);var O:=[m.yo.h]+Dat.HE.filter(func(h):return h!=m.yo.h)
	for i in 5: ## en fila y mirando a la camara; quien va delante, en medio
		var x:float=[0.,-17.,17.,-34.,34.][i];var q:=m.yo.p+r_*x-u*absf(x)*.22;if _mal(q):for w in[u*14.,u*26.,r_*(-x*.5)+u*12.,r_*(-x*.5)+u*26.,-r_*x+u*(10.+i*5.)]:if not _mal(q+w):q+=w;break
		
		L.append({h=O[i],p=q,yaw=atan2(u.x,u.y),q=randf()*8.,g=[1,0,2,3,10][i],on=m.est.grupo.has(O[i]) or true,A=Anim.new().de(m.ropa(O[i]))})
	al=5.6;pi=.24;y=1.15;_cam();m.vis.cam(true)
func _mal(q:Vector2)->bool:return m.map.c(int(q.x)>>4,int(q.y)>>4)!=0
func cierra()->void:
	G.cfg.cal=c0;m.est.hora=h0;m.foto={};m.posa=null;m.vis.mide();m.vis.cam(true)
func _cam()->void:
	m.foto={n=100,nom="",lin="",c=c,g=g-sin(1.2)*.05,al=al,y=y,pi=pi};m.posa=self;if hor>=0:m.est.hora=HO[hor][1]
func paso()->void:
	n+=1;_cam();m.vis.cam()
	for f in L:
		var G_:Array=GE[f.g];f.q+=G_[2];var A:Anim=f.A;A.pon(G_[1],f.q if G_[3]<0 else float(G_[3]),G_[3]<0,10.);A.fs.w=0.;A.uw=0.
		A.ca=A.ca.lerp({1:Vector4(.5,0,0,1.),2:Vector4(.8,.7,0,1.),3:Vector4(.2,0,0,1.),4:Vector4(.3,0,0,1.),6:Vector4(.3,0,.8,-.6),9:Vector4(.5,0,1.,0.),10:Vector4(.7,0,1.,0.),11:Vector4(0,0,.9,0.),16:Vector4(.1,1.,-.4,0.)}.get(f.g,Vector4(0,1. if fmod(n*.013+f.q,3.7)<.08 else 0.,0,.45)),.15)
	if dispara>0:
		dispara-=1
		if dispara==0:dispara=-1;_guarda() ## sigue sin botones hasta que este hecha
func dib(e:Lapiz)->void:
	for f in L:
		if not f.on:continue
		var nm:=m.ropa(f.h);e.sombra(f.p,7.,.45);e.cuerpo(nm,f.p,0.,f.yaw,f.A);var s:=int(m.est.eq.esp)
		if s>0 and not f.g in[13,14,16]:e.cuerpo("%s_%s%d"%["w" if f.g in[1,9,10,11] else "e",f.h,clampi(s,1,4)],f.p,0.,f.yaw,f.A,Color(1.15,1.12,1.1))
	if dispara==0 and j.menu.sel!="" and sel>=0 and L[sel].on and modo<0:e.aro(L[sel].p,.6,11.+sin(n*.1),1.,Color(1,.85,.35,.8))
func cual(q:Vector2)->int: ## a quien se ha tocado
	var k:=-1;var D:=30.
	for i in L.size():
		if not L[i].on:continue
		var o:Vector2=m.vis.a_pan(L[i].p);var d:=Vector2((q.x-o.x)*1.4,(q.y-o.y)*.7).length();if d<D:D=d;k=i
	return k
func toca(e:InputEvent)->bool: ## un dedo sobre alguien lo mueve; fuera, gira la camara; dos dedos, acercan
	if e is InputEventScreenTouch:
		if e.pressed:
			ded[e.index]=e.position;if ded.size()==1:modo=cual(e.position);if modo>=0:sel=modo
			if ded.size()==2:pel_=(ded.values()[0] as Vector2).distance_to(ded.values()[1]);modo=-2
		else:
			ded.erase(e.index);if ded.is_empty():modo=-1
	elif e is InputEventScreenDrag:
		ded[e.index]=e.position
		if ded.size()>=2:
			var d:float=(ded.values()[0] as Vector2).distance_to(ded.values()[1]);if pel_>4.:zoom(pel_/maxf(4.,d))
			pel_=d
		elif modo>=0:mueve(modo,e.relative)
		elif modo==-1:g-=e.relative.x*.008;pi=clampf(pi+e.relative.y*.005,.06,1.1)
		return true
	return false
func zoom(k:float)->void:al=clampf(al*k,3.2,26.);y=lerpf(1.1,3.5,clampf((al-4.)/20.,0.,1.))
func mueve(i:int,r:Vector2)->void:
	var V:Vector2=m.vis.size;var e:=al*16./V.y;var d:=m.vis.a_mundo(Vector2(r.x*e,r.y*e/maxf(.25,sin(pi))));var q:Vector2=L[i].p+d
	if not _mal(q) and q.distance_to(m.yo.p)<170.:L[i].p=q
## ---------------------------------------------------------------- el disparo
func clic()->void:dispara=3;Snd.sfx("clic")
func _guarda()->void:
	for i_ in 2:await RenderingServer.frame_post_draw
	var i:=j.get_viewport().get_texture().get_image();var ro:Rect2=Rect2(j.ui.position,j.ui.size);var k:=Vector2(i.get_size())/j.get_viewport().get_visible_rect().size;i=i.get_region(Rect2i(Rect2(ro.position*k,ro.size*k)));dispara=0;j.destello(.8)
	var t:=Time.get_datetime_string_from_system().replace(":","").replace("-","").replace("T","_");DirAccess.make_dir_recursive_absolute("user://fotos");ult="user://fotos/melilla_%s.jpg"%t
	if i.save_jpg(ult,.93)!=OK:ult="";j.avisa("No hay sitio para guardar la foto.");return
	tx=ImageTexture.create_from_image(i);Album.ini();Album.d.fot+=1;Album.graba();j.menu.sel=""
static func comparte_foto(r:String,j_:Node)->void: ## la hoja de compartir del movil: WhatsApp, correo, lo que haya
	var p:=ProjectSettings.globalize_path(r)
	if Engine.has_singleton("AndroidRuntime"):
		var a=Engine.get_singleton("AndroidRuntime").getActivity();var I=JavaClassWrapper.wrap("android.content.Intent");var S=JavaClassWrapper.wrap("android.provider.MediaStore$Images$Media");var U=JavaClassWrapper.wrap("android.net.Uri")
		if a and I and S and U:
			var s=S.insertImage(a.getContentResolver(),p,r.get_file(),"Las Cronicas del Quinto Sello")
			if s is String and s!="":
				var it=I.Intent();it.setAction("android.intent.action.SEND");it.setType("image/jpeg");it.putExtra("android.intent.extra.STREAM",U.parse(s));it.addFlags(1);a.startActivity(I.createChooser(it,"Mandar la foto"));j_.avisa("También está en la galería del móvil.");return
	var d:=OS.get_system_dir(OS.SYSTEM_DIR_PICTURES)
	if d!="" and DirAccess.copy_absolute(p,d.path_join(r.get_file()))==OK:j_.avisa("Guardada en Imágenes: %s."%r.get_file())
	else:j_.avisa("Guardada en el juego. El móvil no ha dejado sacarla a la galería.")
static func comparte_texto(t:String,j_:Node)->void:
	if Engine.has_singleton("AndroidRuntime"):
		var a=Engine.get_singleton("AndroidRuntime").getActivity();var I=JavaClassWrapper.wrap("android.content.Intent")
		if a and I:
			var it=I.Intent();it.setAction("android.intent.action.SEND");it.setType("text/plain");it.putExtra("android.intent.extra.TEXT",t);a.startActivity(I.createChooser(it,"Mandar el informe"))
			if JavaClassWrapper.get_exception()==null:return
	DisplayServer.clipboard_set(t);j_.avisa("Copiado. Ya se puede pegar en un mensaje.")
## ---------------------------------------------------------------- marcos: se pintan encima y salen en la foto
func pinta(k:Control)->void:
	var V:=k.size
	match marco:
		1:
			var o:=Color("fbf4e2");for r in[Rect2(0,0,V.x,7),Rect2(0,V.y-27,V.x,27),Rect2(0,0,7,V.y),Rect2(V.x-7,0,7,V.y)]:k.draw_rect(r,o)
			k.draw_rect(Rect2(7,7,V.x-14,V.y-34),Color("b89858"),false,.6);_h(k,"Recuerdo de Melilla",Vector2(14,V.y-9),Color("a03830"),-1,13.);k.draw_string(T.J,Vector2(V.x-150,V.y-10),_donde(),HORIZONTAL_ALIGNMENT_RIGHT,138,10,Color("5c4a3c"))
			var s:=Rect2(V.x-44,12,32,38);k.draw_rect(s,o);k.draw_rect(s.grow(-2.5),Color("3a7ca0"));T.ico(k,"sello5",s.get_center()-Vector2(0,3),22.);k.draw_string(T.J,s.position+Vector2(3,35),"5 DUROS",HORIZONTAL_ALIGNMENT_CENTER,26,6,Color.WHITE);k.draw_arc(Vector2(V.x-48,44),13.,0,TAU,32,Color(.1,.1,.2,.5),.8,true);k.draw_arc(Vector2(V.x-48,44),10.,0,TAU,32,Color(.1,.1,.2,.4),.5,true)
		2:
			var b:=V.y*.115;for r in[Rect2(0,0,V.x,b),Rect2(0,V.y-b,V.x,b)]:k.draw_rect(r,Color(.01,.01,.015))
			_h(k,"LAS CRÓNICAS DEL QUINTO SELLO",Vector2(V.x*.5,V.y-b*.32),T.ORO,0,8.);k.draw_string(T.J,Vector2(0,b*.68),"PRÓXIMAMENTE, SI JOSERRA NO SE VA",HORIZONTAL_ALIGNMENT_CENTER,V.x,9,Color(1,1,1,.8))
		3:
			var t:=13.;var nx:=int(ceil(V.x/t));var ny:=int(ceil(V.y/t));t=V.x/nx
			for x in nx:for y_ in[0.,V.y-t]:_azul(k,Rect2(x*t,y_,t,t),x)
			for i in range(1,ny):for x in[0.,V.x-t]:_azul(k,Rect2(x,i*t,t,t),i)
			k.draw_rect(Rect2(t,t,V.x-2*t,V.y-2*t),Color("e8c060"),false,1.)
		4:
			var o:=Color("efe6d2");for r in[Rect2(0,0,V.x,33),Rect2(0,V.y-26,V.x,26),Rect2(0,0,9,V.y),Rect2(V.x-9,0,9,V.y)]:k.draw_rect(r,o)
			var t:=Color("221c18");k.draw_string(T.B,Vector2(0,15),"EL GANSO DE MELILLA",HORIZONTAL_ALIGNMENT_CENTER,V.x,13,t);k.draw_line(Vector2(9,18),Vector2(V.x-9,18),t,.8);k.draw_line(Vector2(9,31),Vector2(V.x-9,31),t,.5);k.draw_string(T.J,Vector2(12,28),"%s · Año MMXXVII · 25 pesetas"%_donde(),HORIZONTAL_ALIGNMENT_LEFT,-1,9,t);k.draw_string(T.J,Vector2(0,28),"Edición de madrugada",HORIZONTAL_ALIGNMENT_RIGHT,V.x-12,9,t)
			k.draw_rect(Rect2(9,33,V.x-18,V.y-59),t,false,1.);var z:=12
			while z>7 and T.B.get_string_size(TIT[tit],0,-1,z).x>V.x-26.:z-=1
			k.draw_string(T.B,Vector2(0,V.y-9),TIT[tit],HORIZONTAL_ALIGNMENT_CENTER,V.x,z,t)
		5:
			for r in[Rect2(0,0,V.x,9),Rect2(0,V.y-9,V.x,9),Rect2(0,0,9,V.y),Rect2(V.x-9,0,9,V.y)]:k.draw_rect(r,Color("7c1c2c"))
			k.draw_rect(Rect2(9,9,V.x-18,V.y-18),Color("f0c050"),false,1.);var N:=int(V.x/11.)
			for i in N:for y_ in[4.5,V.y-4.5]:_bom(k,Vector2((i+.5)*V.x/N,y_),i)
			var M_:=int(V.y/11.);for i in range(1,M_-1):for x in[4.5,V.x-4.5]:_bom(k,Vector2(x,(i+.5)*V.y/M_),i)
			T.caja(k,Rect2(V.x*.5-62,V.y-22,124,17),Color("7c1c2c"),Color("f0c050"),5.,2.);_h(k,"NOCHE DE VERBENA",Vector2(V.x*.5,V.y-9.5),Color("ffe9a0"),0,9.)
		6:
			for y_ in[0.,V.y-16.]:
				k.draw_rect(Rect2(0,y_,V.x,16),Color("15110e"));for i in int(V.x/12.)+1:T.caja(k,Rect2(i*12.+2.,y_+4.5,7,7),Color("efe6d2"),Color.TRANSPARENT,1.5,0.)
			for x in[0.,V.x-5.]:k.draw_rect(Rect2(x,0,5,V.y),Color("15110e"))
			k.draw_string(T.J,Vector2(12,V.y-19),"%d ▸ QS 400"%(12+tit),HORIZONTAL_ALIGNMENT_LEFT,-1,8,Color("ff9838"))
func _h(k:Control,t:String,q:Vector2,co:Color,al_:int,z:float)->void:T.h(k,t,q,co,al_,z)
func _donde()->String:return str(Dat.RN.get(m.zona_n,"Melilla")).capitalize() if m.map.ciudad else "Melilla"
func _bom(k:Control,q:Vector2,i:int)->void:var co:=Color("ffe9a0") if i%2==0 else Color("ff9848");k.draw_circle(q,4.,Color(co,.35));k.draw_circle(q,2.5,co);k.draw_circle(q-Vector2(.6,.6),1.,Color.WHITE)
func _azul(k:Control,r:Rect2,i:int)->void: ## azulejo de portal modernista
	var a:=Color("f4efe0");var b:=[Color("2c6ca8"),Color("c8803c")][i%2] as Color;var v:=Color("3c8c6c");var c_:=r.get_center();var s:=r.size.x*.5;k.draw_rect(r,a)
	for q in[r.position,Vector2(r.end.x,r.position.y),r.end,Vector2(r.position.x,r.end.y)]:
		var d:Vector2=(c_-q).sign()*s*.62;k.draw_colored_polygon(PackedVector2Array([q,q+Vector2(d.x,0),q+Vector2(0,d.y)]),v)
	k.draw_colored_polygon(PackedVector2Array([c_+Vector2(0,-s*.72),c_+Vector2(s*.72,0),c_+Vector2(0,s*.72),c_+Vector2(-s*.72,0)]),b);k.draw_circle(c_,s*.28,Color("f0c850"));k.draw_rect(r,Color(.2,.2,.25,.25),false,.4)
