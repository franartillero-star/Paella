class_name Hud extends CanvasLayer
## Interfaz arcade dibujada: vida, combo, jefe, controles tactiles, dialogos y rotulos.
signal pause
const INK:=Color(.05,.03,.08);const CREAM:=Color(1,.97,.88)
var st;var d:=Control.new();var stick:=Vector2.ZERO;var tch:={};var pr:={};var btn:={};var jo:=Vector2.ZERO;var jp:=Vector2.ZERO;var jid:=-1;var touch:=true;var S:=Vector2(1920,1080);var safe:=0.;var t:=0.
var boss:Fighter=null;var bh:=1.;var hv:=1.;var hurt:=0.;var gow:=false;var warn_s:="";var warn_t:=0.;var pra:="";var pra_t:=0.;var card_a:=[];var card_t:=0.;var vs_f:Fighter=null;var vs_t:=0.;var cut_f:Fighter=null;var cut_t:=0.;var tcut:=[];var tcut_t:=0.;var win_t:=0.;var crk:=[];var bars:=0.
var lines:=[];var li:=-1;var ch:=0.;var adv:=false;var skip:=false;var tx:={};var cpop:=0.;var lastc:=0;var bv:=0;var held_skip:=0.
func _init(s)->void: st=s
func _ready()->void:
	layer=5;d.set_anchors_preset(Control.PRESET_FULL_RECT);d.mouse_filter=Control.MOUSE_FILTER_IGNORE;add_child(d);d.draw.connect(_dr);touch=not G.pads
func T(p:String)->Texture2D:
	if not tx.has(p):tx[p]=load(p) if ResourceLoader.exists(p) else null
	return tx[p]
func por(id:String,e:="habla")->Texture2D: var x:=T("res://retratos/%s_%s.webp"%[id,e]);return x if x else T("res://retratos/%s_habla.webp"%id)
func _layout()->void:
	S=d.size;var k:=float(G.cfg.btn)*.84;safe=0.;var ws:=DisplayServer.window_get_size()
	if OS.has_feature("mobile") and ws.x>0:var sa:=DisplayServer.get_display_safe_area();safe=minf(maxf(float(sa.position.x),float(ws.x-sa.end.x))*S.x/ws.x,120.)
	var R:=S.x-40.-safe;var B:=S.y-34.
	btn={atk=[Vector2(R-330*k,B-130*k),92.*k],str=[Vector2(R-128*k,B-150*k),86.*k],jump=[Vector2(R-240*k,B-318*k),74.*k],grab=[Vector2(R-516*k,B-92*k),68.*k],dodge=[Vector2(R-66*k,B-330*k),62.*k],block=[Vector2(R-430*k,B-272*k),64.*k],spec=[Vector2(R-96*k,B-480*k),70.*k],team=[Vector2(R-286*k,B-482*k),64.*k],pause=[Vector2(R-40,62),40.]}
func pressed(a:String)->bool:
	if pr.has(a):pr.erase(a);return true
	return false
func down(a:String)->bool: return a in tch.values()
func _input(e:InputEvent)->void:
	if e.is_action_pressed("mic") and Net.role!="":Voz.toggle();return
	if e.is_action_pressed("pause"):get_viewport().set_input_as_handled();pause.emit();return
	if li>=0 and (e.is_action_pressed("atk") or e.is_action_pressed("jump") or e.is_action_pressed("ui_accept")):adv=true
	if li>=0 and e.is_action_pressed("str"):skip=true
	if e is InputEventScreenTouch:
		touch=true;var p:Vector2=d.get_global_transform_with_canvas().affine_inverse()*e.position
		if e.pressed:_dn(e.index,p)
		else:_up(e.index)
	elif e is InputEventScreenDrag:
		var p:Vector2=d.get_global_transform_with_canvas().affine_inverse()*e.position
		if e.index==jid:_stk(p)
		elif tch.has(e.index): ## deslizar de un boton a otro
			for b in btn:
				if b!="pause" and b!=tch[e.index] and p.distance_to(btn[b][0])<btn[b][1]*.8:tch[e.index]=b;pr[b]=1;break
	elif e is InputEventJoypadButton or e is InputEventJoypadMotion and absf(e.axis_value)>.4:touch=false
func _mp()->Vector2: return Vector2(S.x*.52,56.)
func _mic()->void: ## boton del micro y quien habla (solo en linea)
	var c:=_mp();var on:bool=Voz.mic;var h:bool=on and Voz.talking(Net.pid);var k:=Color(.16,.62,.30,.9) if on else Color(.45,.12,.14,.75)
	if h:d.draw_circle(c,46.+minf(Voz.nivel*90.,14.),Color(.4,1,.5,.55))
	d.draw_circle(c,42,INK);d.draw_circle(c,37,k);var w:=Color(1,1,1,1. if on else .7);d.draw_circle(c-Vector2(0,13),8,w);d.draw_rect(Rect2(c.x-8,c.y-13,16,15),w);d.draw_circle(c+Vector2(0,2),8,w);d.draw_arc(c+Vector2(0,1),14,0,PI,16,w,4.,true);d.draw_line(c+Vector2(0,15),c+Vector2(0,23),w,4.);d.draw_line(c+Vector2(-8,23),c+Vector2(8,23),w,4.)
	if not on:d.draw_line(c+Vector2(-22,-22),c+Vector2(22,22),Color(1,.3,.3),7.,true)
	var x:=c.x+64.
	for q in Net.players:
		if q.pid!=Net.pid and Voz.talking(q.pid):pic(por(q.hero),Rect2(x,26,58,59));_wv(Vector2(x+66,58));x+=100.
	if Voz.deny:tt(c+Vector2(56,10),"SIN PERMISO DE MICRO",26,Color(1,.6,.4))
func _wv(p:Vector2)->void: for i in 3:var h:=8.+10.*absf(sin(t*11.+i*1.3));d.draw_line(p+Vector2(i*9,-h),p+Vector2(i*9,h),Color(.5,1,.6),5.)
func _dn(i:int,p:Vector2)->void:
	if Net.role!="" and p.distance_to(_mp())<62.:Voz.toggle();return
	if li>=0:
		if p.x>S.x-260.-safe and p.y<150.:skip=true
		else:adv=true
		return
	for b in btn:
		if p.distance_to(btn[b][0])<btn[b][1]*1.22+(16. if b=="pause" else 0.):
			if b=="pause":pause.emit()
			else:tch[i]=b;pr[b]=1
			return
	if p.x<S.x*.46 and jid<0:jid=i;jo=Vector2(clampf(p.x,170.+safe,S.x*.40),clampf(p.y,S.y*.45,S.y-170.));_stk(p)
func _up(i:int)->void:
	if i==jid:jid=-1;stick=Vector2.ZERO
	tch.erase(i)
func _stk(p:Vector2)->void:
	var v:=(p-jo)/118.;stick=v.limit_length(1.);if v.length()>1.5:jo+=(p-jo)*(1.-1.5/v.length())
	jp=jo+v.limit_length(1.)*118.
func release_all()->void: tch.clear();pr.clear();jid=-1;stick=Vector2.ZERO
# ---------------------------------------------------------------- rotulos
func _n(f:String,a:Array)->void: ## repite el rotulo en los demas moviles
	if Net.on:Net.rev(["hud",f,a])
func go(b:bool)->void: _n("go",[b]);gow=b
func warn(s:String)->void: _n("warn",[s]);warn_s=s;warn_t=2.;Snd.ui("warn")
func praise(s:String)->void: pra=s;pra_t=1.5
func card(a:String,b:String,c:String)->void: _n("card",[a,b,c]);card_a=[a,b,c];card_t=2.6;Snd.ui("card")
func vs(f:Fighter)->void:
	if f==null:return
	if Net.on:Net.rev(["vs",f.nid])
	vs_f=f;vs_t=2.2;Snd.ui("card")
func cutin(f:Fighter)->void: cut_f=f;cut_t=.75
func team_cut(L:Array)->void: tcut_ids(L.map(func(f):return f.id))
func tcut_ids(L:Array)->void: _n("tcut_ids",[L]);tcut=L;tcut_t=1.
func win_msg()->void: _n("win_msg",[]);win_t=2.6
func crack(p:Vector2)->void:
	var o:=[]
	for i in 13:
		var a:=i*.483+randf()*.2;var q:=[p];for j in 5:q.append(q[-1]+Vector2.from_angle(a+randf_range(-.5,.5))*randf_range(50,130))
		o.append(PackedVector2Array(q))
	crk=o;get_tree().create_timer(1.6).timeout.connect(func():crk=[])
func talk(L:Array)->void: ## dialogo: toca para avanzar, SALTAR para omitir
	release_all();lines=L;skip=false;if Net.on:Net.rev(["tk",L])
	for i in L.size():
		li=i;ch=0.;adv=false;if Net.on:Net.rev(["tl",i])
		var s:String=L[i][2];var v:=float((Data.CH.get(L[i][0],Data.BOSS.get(L[i][0],{}))).get("voz",1.));bv=0;var hold:=0.
		while true:
			await get_tree().process_frame
			if not is_inside_tree():return
			var dt:=get_process_delta_time();ch+=dt*46.
			if ch<s.length() and int(ch)/4>bv:bv=int(ch)/4;Snd.talk_blip(v)
			if ch>=s.length():hold+=dt
			if adv:
				adv=false
				if ch<s.length():
					ch=s.length()+1.;if Net.on:Net.rev(["tc"])
				else:break
			if skip or hold>4.5+s.length()*.03:break
		if skip:break
	li=-1;lines=[];release_all();if Net.on:Net.rev(["te"])
# ---------------------------------------------------------------- dibujo
func _process(dt:float)->void:
	var r:=dt/maxf(Engine.time_scale,.05);t+=r;_layout();warn_t-=r;pra_t-=r;card_t-=r;vs_t-=r;cut_t-=r;tcut_t-=r;win_t-=r;hurt=maxf(0.,hurt-r*2.4);cpop=maxf(0.,cpop-r*6.);bars=move_toward(bars,1. if st.cine and not st.bot else 0.,r*4.)
	if st.cl and li>=0: ## el dialogo lo pasa la sala; tocar aqui avisa a la sala
		ch+=r*46.;if li<lines.size() and ch<lines[li][2].length() and int(ch)/4>bv:bv=int(ch)/4;Snd.talk_blip(float((Data.CH.get(lines[li][0],Data.BOSS.get(lines[li][0],{}))).get("voz",1.)))
		if adv:adv=false;Net.tell(["adv"])
		if skip:skip=false;Net.tell(["skip"])
	if st.player:hv=lerpf(hv,st.player.hp/st.player.mhp,1.-exp(-7.*r))
	if boss and is_instance_valid(boss):bh=lerpf(bh,boss.hp/boss.mhp,1.-exp(-6.*r))
	if st.player and st.player.combo!=lastc:lastc=st.player.combo;cpop=1.
	d.queue_redraw()
func tt(p:Vector2,s:String,sz:int,c:Color,f:="b",al:=0,out:=-1)->float: ## texto con contorno
	var F:=G.font(f);var w:=F.get_string_size(s,HORIZONTAL_ALIGNMENT_LEFT,-1,sz).x;var q:=p-Vector2(w*[0.,.5,1.][al],0);d.draw_string_outline(F,q,s,HORIZONTAL_ALIGNMENT_LEFT,-1,sz,out if out>=0 else int(sz*.28),INK);d.draw_string(F,q,s,HORIZONTAL_ALIGNMENT_LEFT,-1,sz,c);return w
func sk(p:Vector2,w:float,h:float,c:Color,s:=.35)->void: ## barra inclinada
	if w>1.:d.draw_colored_polygon(PackedVector2Array([p+Vector2(h*s,0),p+Vector2(w+h*s,0),p+Vector2(w,h),p+Vector2(0,h)]),c)
func bar(p:Vector2,w:float,h:float,k:float,c:Color,g:=-1.)->void:
	sk(p-Vector2(7,5),w+14,h+10,INK);sk(p,w,h,Color(.22,.12,.20))
	if g>k:sk(p,w*clampf(g,0,1),h,Color(1,.95,.8))
	sk(p,w*clampf(k,0,1),h,c);sk(p+Vector2(h*.24,0),w*clampf(k,0,1),h*.34,Color(1,1,1,.30))
func pic(tex:Texture2D,r:Rect2,m:=Color.WHITE,flip:=false)->void:
	if tex==null:return
	if flip:r=Rect2(r.position,Vector2(-r.size.x,r.size.y)) ## Godot voltea sin mover la esquina
	d.draw_texture_rect(tex,r,false,m)
func _dr()->void:
	var p:Fighter=st.player;if p==null:return
	if hurt>0.:d.draw_rect(Rect2(Vector2.ZERO,S),Color(.9,.05,.05,hurt*.16))
	if not st.cine and li<0:_play(p)
	for q in crk:d.draw_polyline(q,Color(1,1,1,.9),5.);d.draw_polyline(q,INK,2.)
	if bars>0.:var h:=S.y*.085*bars;d.draw_rect(Rect2(0,0,S.x,h),Color.BLACK);d.draw_rect(Rect2(0,S.y-h,S.x,h),Color.BLACK)
	if warn_t>0.:var a:=minf(1.,warn_t*3.);d.draw_set_transform(Vector2(0,S.y*.30));sk(Vector2(-60,-62),S.x+120,92,Color(.8,.08,.12,.88*a),0.);d.draw_set_transform(Vector2.ZERO);tt(Vector2(S.x*.5,S.y*.30+14),warn_s,72,Color(1,.92,.5,a),"b",1)
	if card_t>0.:_card()
	if vs_t>0. and is_instance_valid(vs_f):_vs()
	if cut_t>0. and is_instance_valid(cut_f):_cut()
	if tcut_t>0.:_tcut()
	if win_t>0.:var k:=minf(1.,(2.6-win_t)*4.);d.draw_set_transform(Vector2(S.x*.5,S.y*.36),-.05,Vector2.ONE*(2.-k));tt(Vector2.ZERO,"¡FASE SUPERADA!",128,Color(1,.86,.25),"b",1);d.draw_set_transform(Vector2.ZERO)
	if li>=0 and li<lines.size():_talk()
	if Net.role!="":_mic()
func _play(p:Fighter)->void:
	var X:=36.+safe;var c:Color=p.d.col;d.draw_colored_polygon(PackedVector2Array([Vector2(X,24),Vector2(X+150,24),Vector2(X+118,176),Vector2(X-20,176)]),INK);d.draw_colored_polygon(PackedVector2Array([Vector2(X+8,32),Vector2(X+140,32),Vector2(X+111,168),Vector2(X-10,168)]),c.darkened(.25));pic(por(p.id,"grito" if hurt>.2 else("sorpresa" if p.hp<p.mhp*.25 else "habla")),Rect2(X-14,18,150,153))
	tt(Vector2(X+160,62),p.d.n.to_upper(),38,CREAM);tt(Vector2(X+760,62),"%08d"%st.score,38,Color(1,.86,.35),"b",2)
	var hc:=Color(.95,.75,.15) if p.hp>p.mhp*.3 else Color(1,.25,.18);bar(Vector2(X+148,76),560.,36.,p.hp/p.mhp,hc,hv);bar(Vector2(X+136,124),360.,18.,p.en/100.,Color(.25,.85,1) if p.en>=40. else Color(.35,.45,.65));for q in[.4,.8]:var ax=X+136+360.*q;d.draw_line(Vector2(ax+6,122),Vector2(ax,144),INK,4.)
	pic(Sheet.ob("vida"),Rect2(X+530,116,54,40));tt(Vector2(X+592,152),"x%d"%maxi(0,st.lives),36,CREAM)
	if p.wp!="":pic(p.ws.texture,Rect2(X+666,118,96,36));tt(Vector2(X+770,150),str(p.wu),28,CREAM)
	var y:=196.
	for f in st.team(0):
		if f==p:continue
		pic(por(f.id),Rect2(X-6,y-16,56,57),Color(.35,.35,.4) if f.hp<=0. else Color.WHITE);bar(Vector2(X+58,y+6),150.,14.,f.hp/f.mhp,f.d.col if f.hp>0. else Color.GRAY);if f.hp<=0.:tt(Vector2(X+134,y+22),"¡LEVÁNTALO!",22,Color(1,.6,.4),"b",1)
		y+=50.
	bar(Vector2(X+58,y+8),230.,20.,st.team_g/100.,Color(1,.45,.15) if st.team_g<100. else Color(1,.9,.2).lerp(Color(1,.3,.1),.5+.5*sin(t*12.)));tt(Vector2(X+66,y+26),("¡EQUIPO LISTO!" if st.np>1 else "¡FURIA LISTA!") if st.team_g>=100. else("ATAQUE EN EQUIPO" if st.np>1 else "FURIA"),20,CREAM,"b",0,6)
	if boss and is_instance_valid(boss):
		var w:=minf(900.,S.x*.46);var bx:=S.x*.47-w*.5;bar(Vector2(bx,S.y-66),w,30.,boss.hp/boss.mhp,Color(.9,.12,.2),bh);tt(Vector2(bx+10,S.y-76),String(boss.d.n).to_upper(),44,CREAM)
		for i in range(1,int(boss.d.get("ph",1))):var q:=bx+w*i/float(boss.d.ph);d.draw_line(Vector2(q+10,S.y-68),Vector2(q,S.y-34),INK,5.)
	elif p.tgt_t>0. and is_instance_valid(p.tgt):
		var o:Fighter=p.tgt;var x:=S.x-620.-safe;tt(Vector2(x+470,62),String(o.d.n).to_upper(),32,CREAM,"b",2);bar(Vector2(x+90,76),380.,22.,o.hp/o.mhp,Color(.9,.2,.25))
	if st.np>1:_tags(p)
	if p.hp<=0. and p.state=="ko":tt(Vector2(S.x*.5,S.y*.30),"KO",150,Color(1,.3,.25),"b",1);tt(Vector2(S.x*.5,S.y*.36),"UN AMIGO PUEDE LEVANTARTE CON «AGARRAR»" if st.np>1 else "¡ARRIBA!",38,CREAM,"b",1)
	if p.combo>1:
		var k:=1.+cpop*.35;d.draw_set_transform(Vector2(S.x-300.-safe,270),-.07,Vector2.ONE*k);var cc:=Color(1,.86,.2) if p.combo<20 else(Color(1,.5,.15) if p.combo<50 else Color(1,.25,.45));tt(Vector2.ZERO,str(p.combo),118,cc,"b",2);tt(Vector2(12,-6),"GOLPES",44,CREAM);sk(Vector2(10,12),170.*clampf(p.combo_t/2.4,0,1),10,cc);d.draw_set_transform(Vector2.ZERO)
	if pra_t>0.:tt(Vector2(S.x-150.-safe,350),pra,58,Color(1,.95,.5,minf(1.,pra_t*2.)),"b",2)
	if gow and int(t*2.4)%2==0:var a:=Sheet.ob("avanza");d.draw_texture_rect(a,Rect2(S.x-300-safe,S.y*.40,220,140),false);tt(Vector2(S.x-190-safe,S.y*.40-8),"¡VAMOS!",60,Color(1,.9,.3),"b",1)
	if touch:_pad(p)
	else:var b:Array=btn.pause;pic(Sheet.ob("i_pause"),Rect2(b[0]-Vector2(26,26),Vector2(52,52)),Color(1,1,1,.8))
func _tags(p:Fighter)->void: ## nombre sobre cada jugador
	for f in st.team(0):
		if not f.visible:continue
		var q:Vector2=(f.head()-Vector2(st.cx_,st.cam.y))*st.Z+S*.5;var c:Color=f.d.col;c.a=1. if f!=p else .75;tt(Vector2(clampf(q.x,70.,S.x-70.),maxf(q.y+14.,40.)),String(f.d.n).to_upper(),24,c.lightened(.25),"b",1);if f==p:d.draw_colored_polygon(PackedVector2Array([Vector2(q.x-10,q.y+20),Vector2(q.x+10,q.y+20),Vector2(q.x,q.y+34)]),c)
func _friend(p:Fighter)->bool: return st.team(0).any(func(f):return f!=p and f.state=="ko" and f.position.distance_to(p.position)<130.)
const NM:={atk="GOLPE",str="FUERTE",jump="SALTO",grab="AGARRAR",dodge="ESQUIVA",block="BLOQUEO",spec="ESPECIAL",team="EQUIPO"}
func _pad(p:Fighter)->void:
	var b0:=jo if jid>=0 else Vector2(220.+safe,S.y-220.);var b1:=jp if jid>=0 else b0;d.draw_circle(b0,122,Color(0,0,0,.25));d.draw_arc(b0,122,0,TAU,48,Color(1,1,1,.45),5.,true);d.draw_circle(b1,56,Color(1,.95,.85,.60));d.draw_arc(b1,56,0,TAU,32,INK,5.,true)
	for b in btn:
		var c:Vector2=btn[b][0];var r:float=btn[b][1];var on:bool=down(b);var col:Color={"atk":Color(.92,.20,.16),"str":Color(1,.55,.10),"jump":Color(.20,.62,.95),"grab":Color(.55,.35,.85),"dodge":Color(.15,.70,.62),"block":Color(.30,.42,.70),"spec":Color(1,.80,.12),"team":Color(1,.35,.55),"pause":Color(.2,.2,.3)}[b];var al:=.46
		if b=="spec" and p.en<40. or b=="team" and st.team_g<100.:col=Color(.35,.35,.4);al=.45
		elif b in["spec","team"]:r*=1.+.05*sin(t*9.)
		if on:r*=.9;col=col.lightened(.35)
		d.draw_circle(c,r+6.,Color(INK.r,INK.g,INK.b,al));d.draw_circle(c,r,Color(col.r,col.g,col.b,al));d.draw_circle(c-Vector2(0,r*.12),r*.80,Color(1,1,1,.10));var i:=r*1.25;var n:String=b
		if b=="grab" and(st.near_item(p)!=null or _friend(p)):d.draw_arc(c,r+10,0,TAU,32,Color(1,1,.4),6.,true)
		pic(Sheet.ob("i_"+n),Rect2(c-Vector2(i,i)*.5,Vector2(i,i)),Color(1,1,1,.95 if al>.5 else .5))
		if NM.has(b):tt(c+Vector2(0,r+4),NM[b] if b!="team" or st.np>1 else "FURIA",int(19*float(G.cfg.btn)),Color(1,1,1,.75),"b",1,6)
func _card()->void:
	var k:=clampf((2.6-card_t)*4.,0,1);var o:=clampf(card_t*4.,0,1);var y:=S.y*.42;var x:=(1.-k)*-S.x+(1.-o)*S.x;d.draw_colored_polygon(PackedVector2Array([Vector2(x-80,y-120),Vector2(x+S.x+80,y-190),Vector2(x+S.x+80,y+120),Vector2(x-80,y+170)]),INK);d.draw_colored_polygon(PackedVector2Array([Vector2(x-80,y-100),Vector2(x+S.x+80,y-170),Vector2(x+S.x+80,y+94),Vector2(x-80,y+144)]),Color(.82,.12,.18));d.draw_set_transform(Vector2(S.x*.5-x*.4,y),-.03);tt(Vector2(0,-66),card_a[0],58,Color(1,.88,.35),"b",1);tt(Vector2(0,46),card_a[1],122,CREAM,"b",1);tt(Vector2(0,104),card_a[2],46,Color(1,.92,.75),"l",1);d.draw_set_transform(Vector2.ZERO)
func _vs()->void:
	var k:=clampf((2.2-vs_t)*5.,0,1);var o:=clampf(vs_t*5.,0,1);d.draw_rect(Rect2(Vector2.ZERO,S),Color(0,0,0,.55*o*k));var y:=S.y*.5;d.draw_colored_polygon(PackedVector2Array([Vector2(0,y-150),Vector2(S.x,y-300),Vector2(S.x,y+230),Vector2(0,y+330)]),Color(.75,.08,.16,o*k))
	for i in 9:var yy:=y-200+i*56;d.draw_line(Vector2(0,yy+40),Vector2(S.x,yy-60),Color(1,1,1,.07*o),10.)
	var x:=T("res://retratos/%s_pose.webp"%vs_f.id)
	if x:var h:=S.y*.98;var w:=h*x.get_width()/float(x.get_height());pic(x,Rect2(S.x*.72-w*.5+(1.-k)*900.,S.y-h+60,w,h),Color(1,1,1,o),true)
	d.draw_set_transform(Vector2(S.x*.34-(1.-k)*900.,y+20),-.06);var F:=G.font("b");var nm:String=vs_f.d.n;var sz:=int(minf(130.,130.*S.x*.56/F.get_string_size(nm,HORIZONTAL_ALIGNMENT_LEFT,-1,130).x));tt(Vector2.ZERO,nm,sz,Color(1,.9,.35,o),"b",1);tt(Vector2(0,76),vs_f.d.sub,48,Color(1,.97,.88,o),"l",1);d.draw_set_transform(Vector2.ZERO)
func _cut()->void:
	var k:=clampf((.75-cut_t)*7.,0,1);var o:=clampf(cut_t*6.,0,1);var c:Color=cut_f.d.col;var y:=S.y*.40;d.draw_colored_polygon(PackedVector2Array([Vector2(0,y-150*k),Vector2(S.x,y-210*k),Vector2(S.x,y+120*k),Vector2(0,y+190*k)]),Color(c.r*.7,c.g*.7,c.b*.7,o));for i in 8:d.draw_line(Vector2(fmod(i*310.+t*2600.,S.x+400.)-200,y-140*k),Vector2(fmod(i*310.+t*2600.,S.x+400.)-420,y+140*k),Color(1,1,1,.18*o),9.)
	pic(por(cut_f.id,"grito"),Rect2(S.x*.08+(1.-k)*-600.,y-250,430,440),Color(1,1,1,o));tt(Vector2(S.x*.60,y+20),String(cut_f.d.sn).to_upper(),104,Color(1,1,1,o),"b",1)
func _tcut()->void:
	var o:=clampf(tcut_t*5.,0,1);var k:=clampf((1.-tcut_t)*6.,0,1);var n:=tcut.size();var w:=S.x/maxf(1,n)
	for i in n:var c:Color=Data.CH[tcut[i]].col;var y0:=(S.y+60)*(1.-k)*(1 if i%2==0 else -1);d.draw_colored_polygon(PackedVector2Array([Vector2(w*i+50,y0+S.y*.14),Vector2(w*(i+1)+50,y0+S.y*.14),Vector2(w*(i+1)-50,y0+S.y*.78),Vector2(w*i-50,y0+S.y*.78)]),Color(c.r*.75,c.g*.75,c.b*.75,o));pic(por(tcut[i],"grito"),Rect2(w*(i+.5)-230,y0+S.y*.78-470,460,470),Color(1,1,1,o));d.draw_line(Vector2(w*i+50,y0+S.y*.14),Vector2(w*i-50,y0+S.y*.78),Color(INK,o),12.)
	tt(Vector2(S.x*.5,S.y*.92),"¡ATAQUE EN EQUIPO!" if tcut.size()>1 else "¡FURIA!",120,Color(1,.9,.3,o),"b",1)
func _talk()->void:
	var L:Array=lines[li];var who:String=L[0];var h:=Data.HERO.has(who);var x0:=60.+safe;var w:=S.x-x0*2.;var y:=S.y-330.;var c:Color=Data.CH[who].col if h else Color(.85,.15,.25);var pt:=por(who,L[1]);var bob:=absf(sin(t*13.))*6. if ch<String(L[2]).length() else 0.
	d.draw_colored_polygon(PackedVector2Array([Vector2(x0-8,y+8),Vector2(x0+w+20,y-14),Vector2(x0+w+6,y+272),Vector2(x0-22,y+262)]),INK);d.draw_colored_polygon(PackedVector2Array([Vector2(x0+4,y+20),Vector2(x0+w+7,y-1),Vector2(x0+w-6,y+259),Vector2(x0-8,y+250)]),Color(1,.985,.93))
	pic(pt,Rect2(x0-14. if h else S.x-x0-396.,y-158-bob,410,419),Color.WHITE,not h)
	var nm:String=G.hname(who).to_upper();var F:=G.font("b");var nw:=F.get_string_size(nm,HORIZONTAL_ALIGNMENT_LEFT,-1,46).x+60.;var nx:=x0+410. if h else x0+60.;sk(Vector2(nx-8,y-26),nw+16,66,INK);sk(Vector2(nx,y-19),nw,52,c.darkened(.15));tt(Vector2(nx+38,y+24),nm,46,CREAM)
	d.draw_multiline_string(G.font("o"),Vector2(x0+(420. if h else 60.),y+104),String(L[2]).left(int(ch)),HORIZONTAL_ALIGNMENT_LEFT,w-500,48,3,Color(.08,.05,.12))
	if ch>=String(L[2]).length() and int(t*3.)%2==0:pic(Sheet.ob("flecha"),Rect2(x0+w-92 if h else x0+w-480,y+196,54,38))
	sk(Vector2(S.x-250-safe,40),190,64,Color(INK,.8));tt(Vector2(S.x-150-safe,86),"SALTAR",38,CREAM,"b",1)
