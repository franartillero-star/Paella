class_name Final extends CanvasLayer
## Escena final: los cinco alrededor de la mesa, la cuenta y el ultimo chiste.
signal done
var P:=Data.HERO;var TX:=[]
var d:=Control.new();var S:={};var TT:={};var t:=0.;var li:=-1;var ch:=0.;var adv:=false;var skip:=false;var L:=[];var flash:=0.;var fr:=false;var tot:=0.
const TX5:=[["veterano","rie","Por fin. Doce horas, diez calles y dos muelas. Pero aquí estamos."],["rockero","rie","Brindo por las muelas."],["tanque","habla","Pastas. Hay pastas. Que nadie me hable."],["rubio","rie","¿Veis? Cinco minutitos."],["profe","habla","Reconozco que la organización ha sido… estadísticamente insultante, pero el té está bueno."],["veterano","habla","Bueno, ¿quién paga?"],["*","silencio",""],["*","mira",""],["hassan","habla","Buenas tardes. La cuenta."],["hassan","rie","Después de todo lo que me habéis hecho pasar, el té lo pagáis vosotros."],["rockero","sorpresa","¿Novecientos noventa y nueve euros?"],["hassan","habla","Cinco tés, una docena de pastas, tres lunas de escaparate, un atún, y la fianza de la chaqueta."],["profe","grito","¡El IVA está mal calculado!"],["veterano","grito","¡Que pague el que lo organizó!"],["rubio","grito","¡Yo puse la IDEA! ¡Las ideas no pagan!"],["rockero","grito","¡A mí me debes una ronda desde el noventa y tres!"],["tanque","habla","Pago yo."],["*","silencio",""],["veterano","sorpresa","¿Tú? ¿Desde cuándo llevas tú cartera?"],["tanque","habla","Desde que se le cayó a este cuando lo tiré contra la barra."],["hassan","sorpresa","¡ESA ES MI CARTERA!"],["rubio","rie","¡Pues quédate con el cambio, campeón!"],["camarero","habla","Perdonen, señores… ¿les ha gustado el poleo menta?"],["profe","sorpresa","¿Cómo que poleo menta?"],["camarero","habla","Es que té no queda. Se acabó ayer."],["*","silencio",""],["*","mira",""],["rubio","habla","…Hay otra tetería aquí al lado. A cinco minutitos."],["*","bronca",""]]
func _ready()->void:
	TX=TX5 if P.size()==5 else Dlg.fin(P)
	layer=4;d.set_anchors_preset(Control.PRESET_FULL_RECT);d.mouse_filter=Control.MOUSE_FILTER_IGNORE;add_child(d);d.draw.connect(_dr);Snd.music("teteria");Snd.ambience("teteria");for h in Data.HERO+["hassan","camarero"]:S[h]=Sheet.get_c(h)
	_run()
func _input(e:InputEvent)->void:
	if e is InputEventScreenTouch and e.pressed:
		if e.position.x>get_window().size.x*.84 and e.position.y<get_window().size.y*.15:skip=true
		else:adv=true
	elif e.is_action_pressed("atk") or e.is_action_pressed("ui_accept") or e.is_action_pressed("jump"):adv=true
func _run()->void:
	await get_tree().create_timer(1.2).timeout
	for i in TX.size():
		if not is_inside_tree():return
		li=i;ch=0.;adv=false;var q:Array=TX[i];var h:=0.;var bv:=0
		if q[1]=="silencio":Snd.music("");Snd.sfx("crickets",960.)
		if q[1]=="mira":Snd.sfx("whoosh",960.)
		if i==10 or i==26 or i==13:Snd.music("teteria")
		if q[1]=="bronca":flash=1.;fr=true;Snd.sfx("slam",960.);Snd.sfx("kiai1",700.,0.,.0,"Voces",.9);Snd.music("creditos")
		var v:=float(Data.CH.get(q[0],Data.BOSS.get(q[0],{})).get("voz",1.1))
		while not skip:
			await get_tree().process_frame;if not is_inside_tree():return
			var dt:=get_process_delta_time();ch+=dt*46.;h+=dt
			if ch<q[2].length() and int(ch)/4>bv:bv=int(ch)/4;Snd.talk_blip(v)
			if q[0]=="*":
				if h>{"silencio":2.4,"mira":1.7,"bronca":5.}[q[1]]:break
			elif adv:
				adv=false
				if ch<q[2].length():ch=q[2].length()+1.
				else:break
			elif h>3.6+q[2].length()*.055:break
			if G.test.has("fast") and h>.4:break
		if skip:break
	done.emit()
func _process(dt:float)->void: t+=dt;flash=maxf(0.,flash-dt*2.);d.queue_redraw()
func spr(id:String,a:String,p:Vector2,face:int,sc:float,k:=0.)->void:
	var A:Dictionary=S[id].a[a];var i=int(t*float(A.fps)+k)%A.f.size();var f:Array=A.f[i];var o:=Vector2(f[4],f[5])*sc;var z:=Vector2(f[2],f[3])*sc;var r:=Rect2(p.x+o.x,p.y+o.y,z.x,z.y);if face<0:r=Rect2(p.x-o.x-z.x,p.y+o.y,-z.x,z.y)
	d.draw_texture_rect_region(S[id].tex,r,Rect2(f[0],f[1],f[2],f[3]),Color(1,.93,.88))
func ob(n:String,p:Vector2,sc:float,rot:=0.)->void: var a:=Sheet.ob(n);d.draw_set_transform(p,rot,Vector2.ONE*sc);d.draw_texture(a,-Sheet.piv(n));d.draw_set_transform(Vector2.ZERO)
func _dr()->void:
	var Z:=d.size;var c:=Z.x*.5;d.draw_texture_rect(T_("res://fondos/f10_p1.webp"),Rect2(c-Z.x*.62,-Z.y*.18,Z.x*1.24,Z.x*1.24*.5625),false);var y:=Z.y*.71;var tp:String=TX[li][1] if li>=0 else "";var who:String=TX[li][0] if li>=0 else "";var has_h:=li>=7;var look:=li==7 or li==26
	if has_h:var hx:=c+705.-maxf(0.,1.-minf(1.,(ch if li==7 else 99.)/70.))*-700.;spr("hassan","scared" if li in[20,21,22] else("laugh" if who=="hassan" and tp=="rie" else("calm" if li<28 else "stun")),Vector2(hx,y+110),-1,1.85)
	if li>=22:spr("camarero","calm",Vector2(c-720,y+100),1,1.75)
	var so:=PackedVector2Array([Vector2(c-600,y-250),Vector2(c+600,y-250),Vector2(c+640,y+90),Vector2(c-640,y+90)]);d.draw_colored_polygon(so,Color(.05,.03,.08));d.draw_colored_polygon(PackedVector2Array([Vector2(c-590,y-240),Vector2(c+590,y-240),Vector2(c+622,y-80),Vector2(c-622,y-80)]),Color(.16,.42,.46));d.draw_colored_polygon(PackedVector2Array([Vector2(c-624,y-70),Vector2(c+624,y-70),Vector2(c+632,y+80),Vector2(c-632,y+80)]),Color(.11,.31,.36))
	for i in 6:var x:=c-590.+i*236.;d.draw_line(Vector2(x,y-240),Vector2(x*1.05-c*.05,y-80),Color(.05,.03,.08),6.);d.draw_circle(Vector2(x if i<5 else x-4.,y-240),13.,Color(.95,.72,.25))
	var O:=["rubio","rockero","veterano","profe","tanque"].filter(func(h):return P.has(h));var m:=O.size()
	for j in m:
		var px:=(j-(m-1)*.5)*(200. if m>3 else 300.);var i:int=["rubio","rockero","veterano","profe","tanque"].find(O[j])
		var id:String=O[j];var a:="sit";var fc:=1 if px<=0. else -1
		if fr:a=["shout","cross","round","hook","bash"][i] if S[id].a.has(["shout","cross","round","hook","bash"][i]) else "win"
		elif who==id:a="sit2" if tp in["rie","grito"] else("sit3" if tp=="sorpresa" else "sit")
		elif tp in["silencio","mira"]:a="sit3" if i%2==1 else "sit"
		elif li in range(12,16):a="sit3" if int(t*3.+i)%2==0 else "sit2"
		if look:fc=1
		if fr:fc=1 if px>0. or m==1 else -1
		var bob:=absf(sin(t*9.+i))*(8. if who==id and ch<TX[li][2].length() else 0.);spr(id,a,Vector2(c+px*1.1,y+66.-bob-(30. if fr else 0.)),fc,1.85,[0.,2.,1.,3.,2.][i])
	if li in range(8,21):ob("factura",Vector2(c+560,y-150),2.1,sin(t*3.)*.08)
	d.draw_colored_polygon(_el(c,y-56,640,84),Color(.05,.03,.08));d.draw_colored_polygon(_el(c,y-60,628,76),Color(.62,.34,.16));d.draw_colored_polygon(_el(c,y-66,590,62),Color(.78,.46,.22));d.draw_colored_polygon(PackedVector2Array([Vector2(c-630,y-56),Vector2(c+630,y-56),Vector2(c+560,y+250),Vector2(c-560,y+250)]),Color(.05,.03,.08));d.draw_colored_polygon(PackedVector2Array([Vector2(c-618,y-40),Vector2(c+618,y-40),Vector2(c+548,y+250),Vector2(c-548,y+250)]),Color(.55,.10,.20))
	d.draw_colored_polygon(_el(c,y-60,628,76),Color(.62,.34,.16));d.draw_colored_polygon(_el(c,y-66,590,62),Color(.80,.48,.24))
	for i in 9:var x:=c-520.+i*130.;d.draw_colored_polygon(PackedVector2Array([Vector2(x,y+60),Vector2(x+34,y+100),Vector2(x,y+140),Vector2(x-34,y+100)]),Color(.95,.72,.25))
	ob("bandeja",Vector2(c-20,y-34),1.7);for i in m:ob("te",Vector2(c+[[-190],[-250,150],[-440,-250,150],[-440,-250,150,450],[-440,-250,150,280,450]][m-1][i],y-38-(absf(sin(t*4.+i))*70. if fr else 0.)),1.05)
	ob("churros",Vector2(c+345,y-30),1.);if li>=16 and li<=22:ob("cartera",Vector2(c+250,y-20),1.3)
	if tp=="silencio":
		var n:=mini(int(ch/26.)+1,3);txt(Vector2(c,Z.y*.20),". ".repeat(n),160,Color(1,.95,.8))
		if li==25:txt(Vector2(c,Z.y*.33),"(se oye una cucharilla)",44,Color(1,.95,.8),"l")
	if fr:txt(Vector2(c,Z.y*.235),"¡A POR ÉL!",130,Color(1,.86,.25));for i in 5:ob("golpe%d"%(i%3),Vector2(c-420+i*210,Z.y*.36+sin(t*11.+i*2.)*50.),.5+.2*sin(t*13.+i))
	if flash>0.:d.draw_rect(Rect2(Vector2.ZERO,Z),Color(1,1,1,flash))
	d.draw_rect(Rect2(0,0,Z.x,Z.y*.07),Color.BLACK);d.draw_rect(Rect2(0,Z.y*.93,Z.x,Z.y*.07),Color.BLACK)
	if li>=0 and who!="*":
		var s:String=TX[li][2];var h:=Data.HERO.has(who);var col:Color=Data.CH[who].col if h else(Color(.85,.15,.25) if who=="hassan" else Color(.4,.5,.6));var x0:=110.;var w:=Z.x-220.;var yy:=Z.y-262.;d.draw_colored_polygon(PackedVector2Array([Vector2(x0-8,yy-4),Vector2(x0+w+18,yy-18),Vector2(x0+w+6,yy+208),Vector2(x0-20,yy+200)]),Color(.05,.03,.08));d.draw_colored_polygon(PackedVector2Array([Vector2(x0+4,yy+8),Vector2(x0+w+6,yy-6),Vector2(x0+w-6,yy+196),Vector2(x0-8,yy+188)]),Color(1,.985,.93))
		var tx:=x0+300. if h else x0+56.;var pt:Texture2D=T_("res://retratos/%s_%s.webp"%[who,tp if who!="camarero" else "habla"]);d.draw_texture_rect(pt,Rect2(x0-10 if h else x0+w-330,yy-140,340 if h else -340,348),false);txt(Vector2(tx,yy+24),("EL CAMARERO" if who=="camarero" else G.hname(who).to_upper()),46,col.lightened(.2),"b",0);d.draw_multiline_string(G.font("o"),Vector2(tx,yy+82),s.left(int(ch)),HORIZONTAL_ALIGNMENT_LEFT,w-400,44,2,Color(.08,.05,.12))
	txt(Vector2(Z.x-150,84),"SALTAR",38,Color(1,.97,.88))
func T_(p:String)->Texture2D: ## guarda la textura: si se suelta en el mismo fotograma sale en blanco
	if not TT.has(p):TT[p]=load(p)
	return TT[p]
func _el(x:float,y:float,a:float,b:float)->PackedVector2Array:
	var o:=PackedVector2Array();for i in 40:o.append(Vector2(x+a*cos(i*TAU/40.),y+b*sin(i*TAU/40.)))
	return o
func txt(p:Vector2,s:String,z:int,c:Color,f:="b",al:=1)->void: var F:=G.font(f);var q:=p-Vector2(F.get_string_size(s,HORIZONTAL_ALIGNMENT_LEFT,-1,z).x*.5*al,0);d.draw_string_outline(F,q,s,HORIZONTAL_ALIGNMENT_LEFT,-1,z,int(z*.28),Color(.05,.03,.08));d.draw_string(F,q,s,HORIZONTAL_ALIGNMENT_LEFT,-1,z,c)
