extends CanvasLayer
## Interfaz de juego dibujada a mano: vidas, energia, combo, jefe, controles tactiles, dialogos.
var stage;var stick:=Vector2.ZERO;var blocking:=false;var d:Control;var tch:={};var jo:=Vector2.ZERO;var jp:=Vector2.ZERO;var jid:=-1;var cid:=-1;var btn:={};var press:={};var S:=Vector2(1600,720);var ps:={}
var _ban:="";var _banc:=Color.WHITE;var _bant:=0.;var _banm:=1.;var _tip:="";var _tipt:=0.;var _toast:="";var _toastt:=0.;var _line:=["","",Color.WHITE];var _linet:=0.;var _bars:=0.;var _barsw:=0.;var _title:=0;var _titlet:=0.;var _card:=["",""];var _cardt:=0.;var _go:=0.;var _big:="";var _bigt:=0.;var says:=[];var bosshp:=1.;var hpv:=1.;var t:=0.;var touch:=true;var sw:=[];var safe:=0.
signal pause
func _ready()->void:
	layer=5;d=Control.new();d.set_anchors_preset(Control.PRESET_FULL_RECT);d.mouse_filter=Control.MOUSE_FILTER_IGNORE;add_child(d);d.draw.connect(_draw_all)
	for h in Data.HERO:ps[h]=load("res://ui/por_%s.png"%h)
	for i in["atk","str","jump","dodge","block","spec","grab","swap","team","pause"]:ps["i_"+i]=load("res://ui/i_%s.png"%i)
	touch=not G.pads
func _layout()->void:
	S=d.size;var k:=float(G.cfg.btn);var sa:=DisplayServer.get_display_safe_area();var ws:=DisplayServer.window_get_size();safe=0.
	if OS.has_feature("mobile") and ws.x>0:safe=maxf(float(sa.position.x),float(ws.x-sa.end.x))*S.x/ws.x
	safe=minf(safe,90.);var R:=S.x-34.-safe;var B:=S.y-26.
	btn={atk=[Vector2(R-108*k,B-104*k),78.*k],str=[Vector2(R-270*k,B-72*k),56.*k],jump=[Vector2(R-62*k,B-262*k),54.*k],dodge=[Vector2(R-226*k,B-200*k),54.*k],block=[Vector2(R-398*k,B-58*k),50.*k],spec=[Vector2(R-186*k,B-334*k),56.*k],grab=[Vector2(R-352*k,B-186*k),46.*k],team=[Vector2(R-58*k,B-396*k),50.*k],pause=[Vector2(S.x-46-safe,44),30.]}
func _process(dt:float)->void:
	var r:=dt/maxf(Engine.time_scale,.1);t+=r;_layout();_bant-=r;_tipt-=r;_toastt-=r;_linet+=r;_barsw=move_toward(_barsw,_bars,r*3.);_titlet-=r;_cardt-=r;_go-=r;_bigt-=r
	for s in says:s[2]-=r
	says=says.filter(func(s):return s[2]>0. and is_instance_valid(s[0]) and s[0].is_inside_tree())
	if stage.boss and is_instance_valid(stage.boss):bosshp=lerpf(bosshp,stage.boss.hp/stage.boss.hpm,1.-exp(-6.*r))
	if is_instance_valid(stage.player):hpv=lerpf(hpv,stage.player.hp/stage.player.hpm,1.-exp(-8.*r))
	if G.pads and touch and stick==Vector2.ZERO and Input.is_anything_pressed() and tch.is_empty():touch=false
	d.queue_redraw()
func _input(e:InputEvent)->void:
	if e.is_action_pressed("pause"):pause.emit();return
	if e is InputEventScreenTouch:
		touch=true;var p:Vector2=d.get_global_transform_with_canvas().affine_inverse()*e.position
		if e.pressed:_down(e.index,p)
		else:_up(e.index)
	elif e is InputEventScreenDrag:
		var p:Vector2=d.get_global_transform_with_canvas().affine_inverse()*e.position
		if e.index==jid:_stick(p)
		elif e.index==cid:stage.cam.drag(e.relative)
		elif tch.get(e.index,"")=="block" and p.distance_to(btn.block[0])>btn.block[1]*2.2:blocking=false
func _down(i:int,p:Vector2)->void:
	if stage.cine:
		if p.distance_to(btn.pause[0])<48:pause.emit()
		else:stage.skip=true
		return
	for b in btn:
		if p.distance_to(btn[b][0])<btn[b][1]*1.18+(10. if b=="pause" else 0.):
			tch[i]=b;press[b]=1.
			match b:
				"pause":pause.emit();tch.erase(i)
				"block":blocking=true
				"team":stage.team_attack()
				_:stage.press(b)
			return
	for a in sw:
		if a[0].has_point(p):stage.swap(a[1]);return
	if p.x<S.x*.45 and jid<0:jid=i;jo=Vector2(clampf(p.x,120.+safe,S.x*.4),clampf(p.y,S.y*.4,S.y-120.));_stick(p)
	elif cid<0:cid=i
func _up(i:int)->void:
	if i==jid:jid=-1;stick=Vector2.ZERO
	if i==cid:cid=-1
	if tch.has(i):
		if tch[i]=="block":blocking=false
		tch.erase(i)
func release_all()->void: jid=-1;cid=-1;stick=Vector2.ZERO;blocking=false;tch.clear()
func _stick(p:Vector2)->void:
	var v:=(p-jo)/92.;stick=v.limit_length(1.);if stick.length()<.14:stick=Vector2.ZERO
	if v.length()>1.5:jo+=(p-jo)*(1.-1.5/v.length())
	jp=jo+v.limit_length(1.)*92.
# mensajes
func banner(s:String,c:Color,tm:=1.2)->void: _ban=s;_banc=c;_bant=tm;_banm=tm
func toast(s:String)->void: _toast=s;_toastt=1.6
func tip(s:String)->void: _tip=s;_tipt=6.
func line(n:String,s:String,c:Color)->void: _line=[n,s,c];_linet=0.
func bars(b:bool)->void: _bars=1. if b else 0.;if b:release_all()
func title(p:int)->void: _title=p;_titlet=3.4
func boss_card(n:String,s:String)->void: _card=[n,s];_cardt=2.8;bosshp=1.
func go()->void: _go=4.
func big(s:String)->void: _big=s;_bigt=5.
func say(f,s:String)->void: if s!="…" and s!="":says.append([f,s,2.6])
# dibujo
func _tx(f:Font,p:Vector2,s:String,sz:int,c:Color,al:=0,o:=6,oc:=Color(.04,.02,.08,.9))->void:
	var w:=f.get_string_size(s,HORIZONTAL_ALIGNMENT_LEFT,-1,sz).x;p.x-=w*(.5 if al==1 else(1. if al==2 else 0.));oc.a*=c.a
	if o>0:d.draw_string_outline(f,p,s,HORIZONTAL_ALIGNMENT_LEFT,-1,sz,o,oc)
	d.draw_string(f,p,s,HORIZONTAL_ALIGNMENT_LEFT,-1,sz,c)
func _bar(p:Vector2,s:Vector2,v:float,c:Color,v2:=-1.)->void:
	var sk:=s.y*.45;var P:=func(a:float,b:float)->PackedVector2Array:return PackedVector2Array([p+Vector2(a*s.x+sk,0),p+Vector2(b*s.x+sk,0),p+Vector2(b*s.x,s.y),p+Vector2(a*s.x,s.y)])
	var o:=PackedVector2Array([p+Vector2(sk-4,-4),p+Vector2(s.x+sk+5,-4),p+Vector2(s.x+3,s.y+4),p+Vector2(-7,s.y+4)]);d.draw_colored_polygon(o,Color(.03,.03,.07,.78))
	if v2>v and v2>.005:d.draw_colored_polygon(P.call(0.,clampf(v2,0,1)),Color(1,.95,.8,.75))
	if v>.004:d.draw_polygon(P.call(0.,clampf(v,0.,1.)),PackedColorArray([c.lightened(.35),c.lightened(.35),c.darkened(.1),c.darkened(.1)]))
func _circ(p:Vector2,r:float,id:String,rc:Color,al:=1.)->void:
	d.draw_circle(p,r+5,Color(.03,.03,.07,.85*al));d.draw_circle(p,r+1,Color(rc.r*.45,rc.g*.45,rc.b*.45,al));var T:Texture2D=ps.get(id)
	if T:
		var pts:=PackedVector2Array();var uv:=PackedVector2Array();for i in 28:var a:=i*TAU/28.;pts.append(p+Vector2(cos(a),sin(a))*r);uv.append(Vector2(.5+cos(a)*.5,.5+sin(a)*.5))
		d.draw_colored_polygon(pts,Color(1,1,1,al),uv,T)
	d.draw_arc(p,r+2.,0,TAU,40,Color(rc,al),4.,true)
func _draw_all()->void:
	if btn.is_empty():_layout()
	var fb:Font=G.font("b");var fo:Font=G.font("o");var ft:Font=G.font("t");var x0:=26.+safe;var P=stage.player;var play:=1.-_barsw
	if play>.02 and P and is_instance_valid(P):
		d.draw_set_transform(Vector2(0,-140.*(1.-play)));_circ(Vector2(x0+52,64),46,P.id,P.def.col);_tx(fb,Vector2(x0+112,42),G.hname(P.id),30,Color(1,.95,.85));var hc:=Color(.25,.9,.35) if P.hp>P.hpm*.5 else(Color(1,.75,.15) if P.hp>P.hpm*.25 else Color(1,.2,.15).lerp(Color.WHITE,.3+.3*sin(t*10)))
		_bar(Vector2(x0+112,52),Vector2(300,22),P.hp/P.hpm,hc,hpv);_bar(Vector2(x0+108,84),Vector2(230,12),P.en/100.,Color(.25,.65,1) if P.en<50 else Color(.45,.9,1));d.draw_line(Vector2(x0+108+118,82),Vector2(x0+108+113,98),Color(1,1,1,.7),2)
		sw=[];var i:=0
		for h in stage.heroes:
			if h==P:continue
			var p:=Vector2(x0+30+i*70,146);sw.append([Rect2(p-Vector2(34,34),Vector2(68,68)),h]);var a:=1. if h.alive() else .4;_circ(p,24,h.id,h.def.col,a);d.draw_arc(p,30,-PI/2,-PI/2+TAU*clampf(h.hp/h.hpm,0,1),32,Color(.3,1,.4) if h.hp>h.hpm*.35 else Color(1,.3,.2),4.,true);if not h.alive():_tx(fb,p+Vector2(0,9),"KO",26,Color(1,.3,.25),1)
			i+=1
		_tx(fb,Vector2(S.x-96-safe,50),str(stage.score),34,Color(1,.93,.75),2);var n:int=stage._foes()
		if stage.combat and n>0:_tx(fo,Vector2(S.x-96-safe,80),"Enemigos: %d"%n,20,Color(1,.7,.6),2,5)
		elif not stage.combat and stage.ai<stage.arenas.size():_tx(fo,Vector2(S.x-96-safe,80),"Zona %d de %d"%[stage.ai+1,stage.arenas.size()],20,Color(.8,.9,1),2,5)
		d.draw_set_transform(Vector2.ZERO)
		if stage.boss and is_instance_valid(stage.boss):_bossbar(stage.boss,fb)
		elif stage.elites.size()>0:
			var k:=0
			for e in stage.elites:
				if is_instance_valid(e) and e.alive():var w:=330.;var px=S.x/2-w/2+(k-(stage.elites.size()-1)/2.)*(w+40);_tx(fb,Vector2(px+w/2,38),"CABECILLA · "+e.def.n,24,Color(1,.8,.4),1);_bar(Vector2(px,46),Vector2(w,14),e.hp/e.hpm,Color(1,.45,.2));k+=1
		if stage.combo>2:
			var k:=clampf(stage.combo_t/2.4,0,1);var z:=1.+.25*maxf(0.,(stage.combo_t-2.2)*5.);var c:=Color(1,.9,.4).lerp(Color(1,.25,.2),clampf(stage.combo/40.,0,1));_tx(fb,Vector2(S.x-60-safe,190),str(stage.combo),int(76*z),c,2,12);_tx(fb,Vector2(S.x-62-safe,222),"GOLPES",28,Color(1,.95,.85),2);d.draw_rect(Rect2(S.x-180-safe,232,118*k,5),c)
		if touch:_controls()
		else:_pad_hint(fo)
		if _go>0. and not stage.combat:var a:=.5+.5*sin(t*7);var c:=Color(1,.8,.25,.5+.5*a);var gx:=S.x-190.-safe+18*a;_tx(fb,Vector2(gx,S.y*.42),"¡ADELANTE!",44,c,1,10);for q in 3:var ax:=gx-50+q*36;d.draw_colored_polygon(PackedVector2Array([Vector2(ax,S.y*.42+18),Vector2(ax+30,S.y*.42+38),Vector2(ax,S.y*.42+58),Vector2(ax+10,S.y*.42+38)]),c)
		_arrows()
	var cam:Camera3D=stage.cam
	for s in says:
		var wp:Vector3=s[0].global_position+Vector3(0,s[0].ch.height+.35,0)
		if cam.is_position_behind(wp):continue
		var p:=cam.unproject_position(wp)*S/Vector2(get_viewport().get_visible_rect().size);var w:=fo.get_string_size(s[1],0,-1,22).x+30;var a:=clampf(s[2]*3,0,1);p.x=clampf(p.x,w/2+8,S.x-w/2-8);p.y=clampf(p.y,60,S.y-60);d.draw_style_box(_sb(Color(1,.99,.95,.94*a)),Rect2(p-Vector2(w/2,40),Vector2(w,38)));d.draw_colored_polygon(PackedVector2Array([p+Vector2(-8,-3),p+Vector2(8,-3),p+Vector2(0,9)]),Color(1,.99,.95,.94*a));d.draw_string(fo,p+Vector2(-w/2+15,-13),s[1],0,-1,22,Color(.1,.05,.1,a))
	if _barsw>.01:var h:=70.*_barsw;d.draw_rect(Rect2(0,0,S.x,h),Color.BLACK);d.draw_rect(Rect2(0,S.y-h,S.x,h),Color.BLACK)
	if _titlet>0.:var a:=clampf(minf(_titlet,3.4-_titlet)*2.5,0,1);var off:=(1.-a)*60.;_tx(fo,Vector2(x0+60-off,S.y*.40),"FASE %d"%_title,34,Color(1,.8,.35,a));_tx(ft,Vector2(x0+56-off,S.y*.40+92),Data.ph(_title).n,92,Color(1,.97,.9,a),0,16,Color(.55,.03,.06,1));_tx(fo,Vector2(x0+62+off,S.y*.40+136),Data.ph(_title).sub,32,Color(.85,.92,1,a))
	if _cardt>0.:var a:=clampf(minf(_cardt,2.8-_cardt)*4.,0,1);d.draw_rect(Rect2(0,S.y*.585,S.x*a,96),Color(.45,.02,.04,.75*a));d.draw_rect(Rect2(0,S.y*.585,S.x*a,5),Color(1,.75,.3,a));_tx(fb,Vector2(S.x/2,S.y*.585+58),_card[0],64,Color(1,.95,.85,a),1,14);_tx(fo,Vector2(S.x/2,S.y*.585+86),_card[1],24,Color(1,.85,.6,a),1)
	if _line[1]!="":
		var w:=minf(1000.,S.x-120.);var r:=Rect2(S.x/2-w/2,S.y-166,w,104);d.draw_style_box(_sb(Color(.03,.04,.10,.88)),r);d.draw_rect(Rect2(r.position,Vector2(7,r.size.y)),_line[2]);var n:=int(_linet*46.);if _line[0]!="":_tx(fb,r.position+Vector2(28,34),_line[0],28,_line[2])
		d.draw_multiline_string(fo,r.position+Vector2(28,66),(_line[1] as String).substr(0,n),0,w-56,26,2,Color(1,.98,.94))
	if _bant>0.:var k:=1.-_bant/_banm;var z:=1.+.8*maxf(0.,1.-k*7.);_tx(fb,Vector2(S.x/2,S.y*.31),_ban,int(66*z),Color(_banc,clampf(_bant*4.,0,1)),1,16)
	if _toastt>0.:_tx(fb,Vector2(S.x/2,S.y*.40),_toast,34,Color(1,1,1,clampf(_toastt*2.,0,1)),1,8)
	if _tipt>0. and _barsw<.1:var a:=clampf(minf(_tipt,6.-_tipt)*3.,0,1);var w:=fo.get_string_size(_tip,0,-1,24).x+50;d.draw_style_box(_sb(Color(.03,.04,.10,.75*a)),Rect2(S.x/2-w/2,104,w,44));_tx(fo,Vector2(S.x/2,134),_tip,24,Color(1,.95,.8,a),1,0)
	if _bigt>0.:var a:=clampf(minf(_bigt,5.-_bigt)*2.,0,1);_tx(ft,Vector2(S.x/2,S.y*.26),_big,int(104+4*sin(t*3)),Color(1,.9,.5,a),1,20,Color(.6,.02,.05,1))
var _sbc:={}
func _sb(c:Color)->StyleBoxFlat:
	var k:=c.to_html()
	if _sbc.size()>60:_sbc.clear()
	if not _sbc.has(k):var s:=StyleBoxFlat.new();s.bg_color=c;s.set_corner_radius_all(12);_sbc[k]=s
	return _sbc[k]
func _bossbar(b,fb:Font)->void:
	var w:=minf(620.,S.x*.42);var x:=S.x/2-w/2;var y:=48.;_tx(fb,Vector2(S.x/2,y-8),b.def.n,32,Color(1,.86,.6),1,9);_bar(Vector2(x,y),Vector2(w,20),b.hp/b.hpm,Color(.95,.12,.10),bosshp);var n:=int(b.def.get("ph",1))
	for i in range(1,n):var q:=x+w*i/n;d.draw_line(Vector2(q+9,y-3),Vector2(q-1,y+23),Color(1,.9,.6),3)
	_bar(Vector2(x+w*.2,y+30),Vector2(w*.6,6),clampf(b.posture/(b.hpm*.11),0,1),Color(1,.85,.3))
func _icon(b:String,c:Color,on:=true,fill:=-1.)->void:
	var p:Vector2=btn[b][0];var r:float=btn[b][1];press[b]=maxf(0.,float(press.get(b,0.))-.08);var held:=tch.values().has(b) or Input.is_action_pressed(b);var z:=1.-(.10 if held else 0.);var a:=.92 if on else .38;r*=z
	d.draw_circle(p,r,Color(.04,.05,.12,.50*a));d.draw_circle(p,r*.93,Color(c.r,c.g,c.b,(.62 if held else .30)*a))
	if fill>=0.:d.draw_arc(p,r*.95,-PI/2,-PI/2+TAU*clampf(fill,0,1),40,Color(c.lightened(.35),a),7.,true)
	else:d.draw_arc(p,r*.95,0,TAU,40,Color(c.lightened(.3),.8*a),3.5,true)
	var T:Texture2D=ps["i_"+b]
	if T:d.draw_texture_rect(T,Rect2(p-Vector2(r,r)*.66,Vector2(r,r)*1.32),false,Color(1,1,1,a))
func _controls()->void:
	var P=stage.player;_icon("atk",Color(1,.25,.2));_icon("str",Color(1,.6,.15));_icon("jump",Color(.25,.75,1));_icon("dodge",Color(.4,1,.6));_icon("block",Color(.5,.6,1));_icon("spec",Color(.8,.4,1),P.en>=50.,P.en/100.);var cg:bool=stage.can_pick(P)!=null or P.st==Fighter.S.GRAB or(P.st==Fighter.S.MOVE and P.tgt and is_instance_valid(P.tgt) and P._can_grab(false));_icon("grab",Color(1,.85,.4),cg)
	_icon("team",Color(1,.8,.2),stage.team_e>=100.,stage.team_e/100.)
	if stage.team_e>=100.:d.draw_arc(btn.team[0],btn.team[1]*(1.1+.12*sin(t*8.)),0,TAU,40,Color(1,.85,.3,.9),5.,true)
	_icon("pause",Color(.6,.65,.8));var b:=jo if jid>=0 else Vector2(170+safe,S.y-160);var k:=jp if jid>=0 else b;d.draw_circle(b,96,Color(.04,.05,.12,.35));d.draw_arc(b,96,0,TAU,48,Color(1,1,1,.35),3.,true);d.draw_circle(k,42,Color(1,1,1,.32 if jid<0 else .55));d.draw_arc(k,42,0,TAU,32,Color(1,1,1,.8),3.,true)
func _pad_hint(fo:Font)->void:
	var P=stage.player;_tx(fo,Vector2(S.x-40-safe,S.y-28),"X golpe  Y fuerte  A salto  B esquiva  LB bloqueo  RB especial  RT equipo  ↓ coger  ↑ cambiar",18,Color(1,1,1,.7),2,4);_icon("spec",Color(.8,.4,1),P.en>=50.,P.en/100.);_icon("team",Color(1,.8,.2),stage.team_e>=100.,stage.team_e/100.)
func _arrows()->void: ## indicadores de enemigos fuera de pantalla
	var cam:Camera3D=stage.cam;var k:=S/Vector2(get_viewport().get_visible_rect().size)
	for e in stage.fighters:
		if e.team==0 or not e.alive() or e==stage.runner:continue
		var bh:=cam.is_position_behind(e.center());var p:=cam.unproject_position(e.center())*k
		if bh:p=S-p
		if not bh and p.x>0 and p.x<S.x and p.y>0 and p.y<S.y:
			if e.hp<e.hpm and not e.boss and not e.elite:var q:=cam.unproject_position(e.global_position+Vector3(0,e.ch.height+.12,0))*k;d.draw_rect(Rect2(q-Vector2(27,4),Vector2(54,7)),Color(.03,.02,.05,.75));d.draw_rect(Rect2(q-Vector2(26,3),Vector2(52*e.hp/e.hpm,5)),Color(1,.3,.2))
			continue
		var c:=S/2;var v:=(p-c).normalized();var m:=minf(absf((S.x/2-46-safe)/(v.x if absf(v.x)>.01 else .01)),absf((S.y/2-46)/(v.y if absf(v.y)>.01 else .01)));var q:=c+v*m;var u:=v.orthogonal();d.draw_colored_polygon(PackedVector2Array([q+v*20,q-v*12+u*15,q-v*5,q-v*12-u*15]),Color(1,.25,.15,.85))
