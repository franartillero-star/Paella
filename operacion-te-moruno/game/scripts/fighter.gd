class_name Fighter extends Node2D
## Luchador 2D: animacion por hojas, maquina de estados, golpes, agarres, armas y reacciones.
signal died(f:Fighter)
const G_:=1750.
var id:="";var d:={};var team:=0;var lead:=false;var st;var brain
var sh:={};var anim:="";var ft:=0.;var aspd:=1.;var fr:=-1;var done:=false
var state:="free";var tm:=0.;var z:=0.;var vz:=0.;var vx:=0.;var vy:=0.;var face:=1
var hp:=100.;var mhp:=100.;var en:=0.;var mv:={};var mn:="";var hits:={};var sw:=false;var landed:=false;var ci:=0;var ct0:=0.;var buf:="";var mt:=0.
var inv:=0.;var hs:=0.;var fl:=0.;var poise:=0.;var hold:Fighter=null;var by:Fighter=null;var wp:="";var wu:=0;var move:=Vector2.ZERO;var run:=false;var look:=0;var thrown:Fighter=null;var bn:=0;var slow:=0.;var buff:=0.;var last:Fighter=null
var body:=Node2D.new();var sp:=Sprite2D.new();var ws:=Sprite2D.new();var sw_:=Sprite2D.new();var mat:=ShaderMaterial.new();var sq:=Vector2.ONE;var kn:=0;var nid:=0;var slot:=0;var pid:=0;var ctl:={};var combo:=0;var combo_t:=0.;var tgt:Fighter=null;var tgt_t:=0.;var elite:=false;var pup:=false;var boss:=false;var idle_t:=0.;var stepf:=-1;var cam_kill:=false;var tag:="";var jug:=0;var say_t:=0.
func setup(i:String,t:int,data:Dictionary,s)->void:
	id=i;team=t;d=data;st=s;mhp=float(d.hp);hp=mhp;sh=Sheet.get_c(i);boss=Data.BOSS.has(i)
	sw_.texture=sh.tex;sw_.region_enabled=true;sw_.centered=false;sw_.modulate=Color(.05,.02,.10,.42);sw_.z_index=-1;add_child(sw_);add_child(body);body.add_child(sp);body.add_child(ws)
	sp.texture=sh.tex;sp.region_enabled=true;sp.centered=false;mat.shader=preload("res://shaders/pj.gdshader");sp.material=mat;var c:Color=s.info.tint;mat.set_shader_parameter("tint",Vector3(c.r,c.g,c.b));ws.visible=false
	if d.get("wp","")!="":give(d.wp,999)
	play("idle");ft=randf()*3.;upd(0.)
func net_show(e:Dictionary,dt:float)->void: ## mirador en linea: dibuja lo que manda la sala
	var K:Array=Net.anims(id);anim=K[clampi(e.a,0,K.size()-1)];face=e.fc;z=e.z;state=Net.STN[clampi(e.s,0,Net.STN.size()-1)];hp=e.hp;mhp=e.mhp;fl=maxf(fl,e.fl);buff=1. if e.bf else 0.;hs=1. if e.hs else 0.;visible=e.vis;modulate.a=e.al
	if elite!=e.el:elite=e.el
	if wp!=e.wp:
		if e.wp=="":wp="";ws.visible=false
		else:give(e.wp,e.wu)
	wu=e.wu;tm=e.tm;_draw_fr(clampi(e.f,0,sh.a[anim].f.size()-1));_pose(dt);mat.set_shader_parameter("aura",Color(1,.8,.2,.75) if buff>0. else Color(0,0,0,0))
func has(a:String)->bool: return sh.a.has(a)
func play(a:String,v:=1.,re:=false)->void:
	if not sh.a.has(a):a=ALT.get(a,"idle") if sh.a.has(ALT.get(a,"idle")) else "idle"
	aspd=v
	if a==anim and not re:return
	anim=a;ft=0.;fr=-1;done=false
const ALT:={"run":"walk","roll":"hitC","block":"hitA","jump":"idle","fall":"hitB","land":"idle","laugh":"calm","calm":"idle","shout":"idle","win":"idle","grab":"idle","pickup":"idle","scared":"hitB","stun":"hitC","pose":"laugh","throw":"body","swing":"hook","swing2":"hook","smash":"bash","roar":"shout"}
func clip()->float: ## tiempo dentro del clip original
	var f:Array=sh.a[anim].f;var i:=clampi(int(ft),0,f.size()-1);var j:=mini(i+1,f.size()-1);return lerpf(f[i][16],f[j][16],ft-i)-float(f[0][16])
func head()->Vector2: return position+Vector2(0,-z-285.*body.scale.y)
func mid()->Vector2: return position+Vector2(0,-z-150)
func alive()->bool: return hp>0. and state!="dead"
func can()->bool: return state=="free" and hs<=0.
func busy()->bool: return state in["hit","air","down","getup","held","dead","ko","stun","cine","thrown"]
func set_state(s:String)->void: state=s;tm=0.
func upd(dt:float)->void: ## avance de animacion y dibujo
	var A:Dictionary=sh.a[anim];var n:int=A.f.size()
	if hs<=0.:
		ft+=dt*float(A.fps)*aspd
		if int(A.loop)==1:ft=fposmod(ft,n)
		elif ft>=n-.02:ft=n-.02;done=true
	var i:=clampi(int(ft),0,n-1)
	if state=="air":i=clampi(2+int(clampf((300.-vz)/220.,0,3)),1,5)
	if i!=fr or true:
		_draw_fr(i)
	sq=sq.lerp(Vector2.ONE,1.-exp(-14.*dt));_pose(dt)
func _draw_fr(i:int)->void:
	if true:
		fr=i;var A:Dictionary=sh.a[anim];var f:Array=A.f[i];var r:=Rect2(f[0],f[1],f[2],f[3]);sp.region_rect=r;sp.offset=Vector2(f[4],f[5]);sw_.region_rect=r;sw_.offset=sp.offset
		if wp!="":
			ws.visible=state!="down" and state!="getup";ws.position=Vector2(f[6],f[7]);var t:=Vector2(f[14]-f[6],f[15]-f[7]);ws.rotation=t.angle();ws.scale.x=clampf(t.length()/80.,.6,1.)
func _pose(dt:float)->void:
	var es:=1.1 if elite else 1.;body.scale=Vector2(face*sq.x,sq.y)*es;body.position=Vector2(randf_range(-7,7) if hs>0. and state in["hit","air","held"] else 0.,-z)
	var S:Vector2=st.info.sh;sw_.transform=Transform2D(Vector2(face,0),Vector2(-S.x,-S.y),Vector2(z*S.x,z*S.y));fl=maxf(0.,fl-dt*7.);mat.set_shader_parameter("flash",clampf(fl,0,1)*.75)
	if anim in["walk","run"] and state=="free" and fr!=stepf and fr%5==1:
		stepf=fr
		if anim=="run":st.fx._dust(position,.35);Snd.sfx("step",position.x,-14.,.08,"Efectos",1.,true)
func _process(dt:float)->void:
	if pup:return
	dt=minf(dt,.05);if st==null:return
	if hs>0.:hs-=dt;upd(dt);return
	tm+=dt;inv=maxf(0.,inv-dt);slow=maxf(0.,slow-dt);buff=maxf(0.,buff-dt);poise=maxf(0.,poise-dt*14.);say_t-=dt
	if brain and not st.cine and alive() and not busy():brain.tick(dt)
	elif st.cine and state=="free" and not tag=="act":move=Vector2.ZERO
	# salto y caida
	if z>0. or vz>0.:
		vz-=G_*dt;z+=vz*dt
		if z<=0.:z=0.;var v:=vz;vz=0.;_land(v)
	call("_s_"+state,dt);_bounds();upd(dt)
	var ac:=Color(0,0,0,0)
	if buff>0.:ac=Color(1,.8,.2,.75)
	mat.set_shader_parameter("aura",ac)
func _bounds()->void:
	if state!="cine":
		position.y=clampf(position.y,Data.Y0,Data.Y1);var b:Vector2=st.lim(self)
		if state=="air" and (position.x<b.x or position.x>b.y) and absf(vx)>260. and thrown:vx*=-.45;Snd.sfx("wall",position.x);st.shake(5.);hp=maxf(hp-4.,1. if hp>0. else 0.)
		position.x=clampf(position.x,b.x,b.y)
func _land(v:float)->void:
	if state=="air":
		st.fx.dust(position,1.);Snd.sfx("fall",position.x,-2.);sq=Vector2(1.18,.8)
		if thrown or v<-620.:st.shake(6.)
		if v<-430. and bn<1 and hp>0.:bn+=1;vz=210.;vx*=.45;return
		thrown=null;set_state("down");play("knock",1.2,true);ft=6.
	elif state=="jump":set_state("land");play("land",1.8,true);sq=Vector2(1.12,.88);st.fx.dust(position,.5);Snd.sfx("land",position.x,-8.)
	elif state=="atk" and mv.has("quake"):_quake()
	elif state=="atk" and mn=="jumpkick" and lead:set_state("land");play("land",1.8,true)
func _quake()->void:
	if hits.has("q"):return
	hits["q"]=1;st.shake(float(mv.quake));st.fx.wave(position,.7);Snd.sfx("slam",position.x);st.fx.dust(position+Vector2(face*80,0),1.4)
# ================================================== estados
func _s_free(dt:float)->void:
	var m:=move.limit_length(1.)
	if m.length()>.15:
		idle_t=0.;var s:float=float(d.spd)*(1.62 if run else 1.)*(.55 if slow>0. else 1.)*(1.2 if buff>0. else 1.);position+=Vector2(m.x,m.y*.62)*s*dt;var rev:=1.
		if look!=0:face=look;rev=1. if signf(m.x)==float(face) or absf(m.x)<.2 else -1.
		elif absf(m.x)>.12:face=1 if m.x>0 else -1
		play("run" if run and has("run") else "walk",rev*m.length()*s/(500. if run and has("run") else 235.))
	else:
		if look!=0:face=look
		idle_t+=dt;play("idle")
func _s_atk(dt:float)->void:
	var c:=clip();var h:Array=mv.h
	if c>=float(h[0]) and not sw:
		sw=true;Snd.sfx("whoosh",position.x,-7.);sq=Vector2(1.10,.94)
		if mv.get("arc",false) or mv.k in["k","u"]:st.fx.arc(self,mv)
		if mv.has("quake") and not mv.has("hop"):_quake()
	if sw and c<=float(h[1])+.02:
		if mv.has("adv") and z<=0. or mv.has("hop"):position.x+=face*float(mv.adv if mv.has("adv") else 0.)/maxf(.08,float(h[1])-float(h[0]))*aspd*dt*(.35 if landed and not mv.has("hop") else 1.)
		mt+=dt*aspd
		if mv.has("multi") and mt>=float(mv.multi):mt=0.;hits.clear()
		_scan()
	if buf!="" and c>=float(mv.e) and z<=0.:_chain()
	elif done and z<=0.:set_state("free");if ci>0:ct0=.45
func _chain()->void:
	var b:=buf;buf="";set_state("free");do(b)
func _scan()->void:
	var r:=float(mv.r)*Data.M*(1.+float(d.get("rx",0.)))+(float(Data.WP[wp].r)*Data.M if wp!="" and mv.get("wp",false) else 0.)
	for o:Fighter in st.foes(team):
		if hits.has(o) or not o.alive() or o.state in["dead","ko","cine"]:continue
		var dx:float=(o.position.x-position.x)*face;var dy:=absf(o.position.y-position.y)
		if mv.get("arc",false):dx=absf(dx)
		if dx>-34. and dx<r+34. and dy<(58. if mv.get("arc",false) or mv.has("quake") else 48.) and o.z-z<230. and z-o.z<200.:
			if o.state=="down" and not mv.has("quake"):continue
			hits[o]=1;hit(o,mv,(o.mid()+Vector2(-face*28,-30 if mv.k!="h" else 10)))
	if lead or team==1:
		for p in st.props.duplicate():
			if is_instance_valid(p) and not hits.has(p) and p.hp>0.:
				var dx:float=(p.position.x-position.x)*face
				if dx>-50. and dx<r+50. and absf(p.position.y-position.y)<62.:hits[p]=1;p.hurt(self,float(mv.d)*float(d.pw));hs=.05
func hit(o:Fighter,m:Dictionary,at:Vector2,mul:=1.)->bool:
	var dm:=float(m.d)*float(d.pw)*mul*randf_range(.92,1.08)*(1.25 if buff>0. else 1.)
	if wp!="" and m.get("wp",false):dm*=float(Data.WP[wp].d)
	var dir:=face if not m.get("arc",false) else(1 if o.position.x>=position.x else -1)
	if m.k=="g": ## agarre de los pesados
		if o.state in["free","atk","hit"] and o.z<=0. and o.inv<=0.:grab_it(o);return true
		return false
	var r:=o.hurt(self,m,dm,dir)
	if r==0:return false
	landed=true;var big:bool=m.k in["k","u"];var h:=.055 if m.k=="l" else(.08 if not big else .12)
	if r==2:hs=.06;o.hs=.06;st.fx.block(at);Snd.sfx("block",at.x);return true
	hs=h;o.hs=h+.02;st.fx.hit(at,1.5 if big else(1.1 if m.k=="m" else .8),dir);Snd.sfx(m.get("s","hit1"),at.x,0. if big else -3.);if big:st.shake(7. if lead or o.lead else 4.)
	if big and self==st.player:G.vib(28)
	if wp!="" and m.get("wp",false):
		wu-=1;Snd.sfx("metal" if wp in["llave","tubo","paellera"] else "wood",at.x,-3.)
		if wu<=0:st.fx.burst(at,"madera" if wp in["barra","jamon","guitarra","silla"] else "metal",7);Snd.sfx("break",at.x,-4.);drop_wp(true)
	if team==0:en=minf(100.,en+(2.6 if big else 1.8));st.team_g=minf(100.,st.team_g+st.gain);if lead:st.combo_hit(self,o,dm)
	return true
func hurt(from:Fighter,m:Dictionary,dm:float,dir:int)->int: ## 0 nada, 1 golpe, 2 bloqueado
	if not alive() or inv>0. or state in["cine","ko","dead","getup"]:return 0
	if state=="held" and from!=by and team==1:pass
	if state=="air" and jug>=(3 if boss else 6) and thrown==null:return 0 ## sin malabares infinitos
	if state=="dodge":
		if lead:st.fx.txt(head(),"¡CASI!",Color(.6,.9,1));en=minf(100.,en+4.)
		return 0
	if state=="block" and face==-dir and not m.get("unb",false):
		if tm<.17 and from and from.state=="atk" and from.z<=0.: ## contraataque
			st.fx.txt(head(),"¡CONTRA!",Color(1,.9,.3));Snd.sfx("parry",position.x);st.slowmo(.28,.35);from.stun(.9);en=minf(100.,en+10.);inv=.35;return 2
		_chip(dm*.12);position.x+=dir*16.;return 2
	dm/=float(d.df);dm*=st.dscale(self,from);if jug>0:dm*=maxf(.4,1.-jug*.12)
	_dmg(dm,from);last=from;fl=1.;kn+=1
	if st.nums:st.fx.num(head()+Vector2(randf_range(-24,24),24),dm,team)
	var big:bool=m.k in["k","u"];var arm:=float(d.get("armor",0.))
	if team==0:en=minf(100.,en+3.);if lead and dm>4.:st.hurt_lead(self,dm)
	if hold and (big or randf()<.6):release()
	if hp<=0.:_ko(from,m,dir);return 1
	if arm>0. and z<=0. and state!="stun": ## aguante de pesados y jefes
		poise+=dm*(1.7 if big else 1.);var mx:=(26.+arm*46.)*(1.5 if boss else 1.)
		if poise<mx:
			if state!="atk" and state!="cast" and randf()>arm*.8:set_state("hit");play(["hitA","hitB"].pick_random(),1.6,true)
			return 1
		poise=0.;big=big or arm>.5
		if boss:inv=.0;st.fx.txt(head(),"¡ABAJO LA GUARDIA!",Color(1,.5,.2))
	if randf()<.4:Snd.voice(self,"pain")
	if by and state=="held":by.release()
	if state=="air" or z>4.:launch(dir*float(m.f)*.7,260. if m.k!="u" else 420.);jug+=1
	elif big:launch(dir*float(m.f)*1.15,640. if m.k=="u" else 330.)
	else:
		set_state("hit");play("hitC" if m.k=="m" and randf()<.6 else["hitA","hitB"].pick_random(),1.35,true);vx=dir*float(m.f)*1.4;sq=Vector2(.92,1.05)
		if lead and randf()<.05:say("hit")
	return 1
func _chip(x:float)->void: hp=minf(hp,maxf(1.,hp-x)) ## dano que nunca remata
func _dmg(x:float,_from:Fighter)->void: hp=maxf(0.,hp-x)
func launch(px:float,pz:float)->void:
	if hold:release()
	if by:by.hold=null;by=null
	set_state("air");play("knock",1.,true);vx=px;vz=pz;z=maxf(z,1.);bn=0;if px!=0. and thrown==null:face=-1 if px>0. else 1
func _ko(from:Fighter,m:Dictionary,dir:int)->void:
	if by:by.hold=null;by=null
	if hold:release()
	Snd.voice(self,"ko");st.fx.hit(mid(),2.,dir);st.shake(8.);drop_wp(false);launch(dir*maxf(300.,float(m.f)*1.35),520. if m.k!="u" else 700.);bn=1
	if team==1 and from and from.team==0:from.en=minf(100.,from.en+6.)
	if (lead or boss) and st:st.slowmo(.3 if not boss else 1.1,.25)
	if team==1 and not boss and (m.k in["k","u"]) and z<=2. and randf()<.10 and st.quiet_splat():cam_kill=true
	died.emit(self)
func _s_air(dt:float)->void:
	position.x+=vx*dt;vx*=1.-dt*.35
	if thrown:
		for o:Fighter in st.fighters:
			if o!=self and o!=thrown and o.team==team and o.alive() and o.z<60. and not hits.has(o) and o.state!="down" and absf(o.position.x-position.x)<84. and absf(o.position.y-position.y)<56.:
				hits[o]=1;thrown.hit(o,{d=13.,k="k",f=220.,s="hit3",arc=true},o.mid());st.fx.txt(o.head(),"¡BOLOS!",Color(1,.8,.3));if randf()<.3:st.bark(thrown,"kill")
func _s_down(dt:float)->void:
	vx*=1.-dt*9.;position.x+=vx*dt
	if hp<=0.:
		if tm>.25:set_state("ko" if team==0 else "dead")
	elif tm>(.55 if team==0 else .8)+(0. if not boss else -.3):set_state("getup");play("getup",1.9 if team==0 or boss else 1.45,true);jug=0
func _s_getup(_dt:float)->void:
	if done:set_state("free");inv=.7 if team==0 else(.35 if not boss else .9)
func _s_dead(_dt:float)->void:
	play("knock");if ft<9.:ft=9.
	modulate.a=1. if tm<.9 or int(tm*14.)%2==0 else .25
	if tm>1.7 and not boss:st.gone(self)
func _s_ko(_dt:float)->void:
	play("knock");if ft<9.:ft=9.
	if not lead and tm>float(st.revive):revive(.5)
func revive(k:float)->void:
	hp=mhp*k;set_state("getup");play("getup",1.4,true);inv=2.;modulate.a=1.;st.fx.txt(head(),"¡OTRA VEZ EN PIE!",Color(.5,1,.6));Snd.sfx("heal",position.x)
func _s_hit(dt:float)->void:
	position.x+=vx*dt;vx*=1.-minf(1.,dt*8.)
	if done or tm>.55:set_state("free")
func stun(t:float)->void:
	if not alive() or state in["air","down","dead","ko","cine"]:return
	if hold:release()
	set_state("stun");play("stun",1.,true);mt=t
func _s_stun(_dt:float)->void:
	if tm>mt:set_state("free")
func _s_block(_dt:float)->void: play("block")
func _s_dodge(dt:float)->void:
	position+=Vector2(vx,vy)*dt*(1.-tm*.9);if tm>.46:set_state("free");inv=maxf(inv,.12)
func _s_jump(dt:float)->void:
	position.x+=vx*dt;position.y+=vy*dt
	if vz<0. and anim=="jump":play("fall")
func _s_land(_dt:float)->void:
	if done or tm>.16:set_state("free")
func _s_cine(_dt:float)->void: pass
func _s_win(_dt:float)->void: play("win",1.);if done:ft=2.;done=false
func _s_pick(_dt:float)->void:
	if done or tm>.42:set_state("free")
func _s_cast(_dt:float)->void: if tm>mt:set_state("free")
func _s_held(_dt:float)->void:
	if by==null or not by.alive() or by.state!="hold" and by.state!="throw":by=null;set_state("free");return
	position=by.position+Vector2(by.face*84,-1);face=-by.face;play("hitC",.0);ft=2.
	if lead and tm>1.6:by.release()
func _s_hold(dt:float)->void:
	if hold==null or not is_instance_valid(hold) or not hold.alive():release();return
	if anim=="body" and not done:
		if clip()>=.10 and not sw:sw=true;hit(hold,Data.MV.knee,hold.mid()+Vector2(0,20));kn=0;if hold and hold.alive():hold.state="held"
	else:play("grab",0.);ft=2.
	mt+=dt
	if mt>(2.4 if team==0 else 1.1):
		if team==1:throw_it(face if randf()<.5 else -face)
		else:release()
func grab_it(o:Fighter)->void:
	if o.by or o.hold==self:return
	if o.hold:o.release()
	hold=o;o.by=self;o.set_state("held");o.drop_wp(false) if o.team==1 and o.d.get("wp","")=="" else null;set_state("hold");mt=0.;ci=0;Snd.sfx("grab",position.x);play("grab",0.,true)
func release()->void:
	if hold and is_instance_valid(hold):
		hold.by=null
		if hold.state=="held":hold.set_state("free")
	hold=null
	if state=="hold":set_state("free")
func throw_it(dir:int)->void:
	if hold==null:return
	face=dir;set_state("throw");play("throw",1.4,true);sw=false
	if lead and randf()<.35:Snd.voice(self,"kiai")
func _s_throw(_dt:float)->void:
	if hold and clip()>=.24 and not sw:
		sw=true;var o:=hold;hold=null;o.by=null;o.position=position+Vector2(face*70,0);o.thrown=self;o.hits={};var k:=1.25 if id=="tanque" else 1.;var dm=16.*float(d.pw)/float(o.d.df)*st.dscale(o,self);o._dmg(dm,self);if st.nums:st.fx.num(o.head(),dm,o.team)
		Snd.sfx("throw",position.x);o.jug=0
		if o.hp<=0.:o._ko(self,{f=480.,k="k"},face);o.thrown=self
		else:o.launch(face*560.*k,430.)
		if team==0:en=minf(100.,en+5.);if lead:st.combo_hit(self,o,dm)
	if done:set_state("free");hold=null
# ================================================== ordenes
func attack(n:String,v:=1.)->void:
	mn=n;mv=Data.MV[n];set_state("atk");hits={};sw=false;landed=false;mt=0.;buf="";var q:=float(mv.v)*float(d.asp)*v*(1.12 if buff>0. else 1.);play(mv.a,q,true)
	if mv.has("hop") and z<=0.:vz=float(mv.hop);z=1.;Snd.sfx("jump",position.x,-8.)
	if team==0 and randf()<.12 or mv.k in["k","u"] and randf()<.35:Snd.voice(self,"kiai")
func do(a:String)->bool: ## acciones del jugador y de la IA
	if state=="atk":
		if a in["atk","str"] and z<=0.:buf=a
		elif a in["dodge","jump","spec"] and landed and clip()>=float(mv.h[1]):set_state("free");return do(a)
		return true
	if state=="hold":
		match a:
			"atk":
				if anim=="body" and not done:return true
				ci+=1
				if ci>=3:var o:=hold;release();attack("upper");o.set_state("hit") if o else null;return true
				play("body",1.5,true);sw=false
			"str","grab":throw_it(int(signf(move.x)) if absf(move.x)>.3 else face)
			"jump","dodge":release()
			"spec":release();return special()
		return true
	if state=="jump":
		if a in["atk","str"]:var q:=vz;attack("jumpkick");vz=q;mt=0.;set_meta("jx",vx);return true
		return false
	if state=="held":mt+=1.;if by and mt>3.:by.release()
	if state!="free":return false
	match a:
		"atk":
			if wp!="":attack("swing" if ci%2==0 else "swing2");ci=(ci+1)%2;return true
			if run and d.has("dash"):attack(d.dash);ci=0;return true
			var c:Array=d.get("combo",["jab"]);if ct0<=0.:ci=0
			attack(c[ci%c.size()]);ci=(ci+1)%c.size();ct0=1.
		"str":attack(d.get("strong","round") if wp=="" else "swing2");ci=0
		"jump":set_state("jump");play("jump",1.4,true);vz=790.;z=1.;vx=move.x*float(d.spd)*(1.5 if run else 1.15);vy=move.y*float(d.spd)*.5;sq=Vector2(.86,1.16);Snd.sfx("jump",position.x,-6.)
		"dodge":
			var m:=move if move.length()>.3 else Vector2(-face,0);set_state("dodge");play("roll",1.7,true);vx=m.x*780.;vy=m.y*430.;inv=.30;if absf(m.x)>.2:face=1 if m.x>0 else -1
			Snd.sfx("whoosh",position.x,-9.);st.fx.dust(position,.5)
		"block":set_state("block");play("block",1.,true)
		"grab":return grab_try()
		"spec":return special()
	return true
func special()->bool:
	if en<40. or state!="free":return false
	en-=40.;Special.go(self);return true
func grab_try()->bool:
	if wp!="" and st.near_item(self)==null:return throw_wp()
	var it=st.near_item(self)
	if it!=null:it.take(self);set_state("pick");play("pickup",2.2,true);return true
	for o:Fighter in st.fighters:
		if o!=self and o.team==team and o.state=="ko" and team==0 and o.position.distance_to(position)<130.:o.revive(.6);st.bark(self,"ko");set_state("pick");play("pickup",2.2,true);return true
	for o:Fighter in st.foes(team):
		var dx:float=(o.position.x-position.x)*face
		if o.alive() and o.z<=4. and dx>-20. and dx<150. and absf(o.position.y-position.y)<54. and not o.state in["down","air","getup","dead","cine","held","ko"] and o.inv<=0.:
			if o.boss or float(o.d.get("armor",0.))>.5 and o.state!="stun" and o.state!="hit" and id!="tanque":st.fx.txt(o.head(),"¡QUITA!",Color(1,.6,.4));set_state("hit");play("hitA",1.4,true);vx=-face*260.;return true
			grab_it(o);return true
	attack("jab") if team==1 else null
	if team==0:set_state("pick");play("grab",1.,true)
	return false
# ================================================== armas y voz
func give(n:String,u:int)->void: wp=n;wu=u;ws.texture=Sheet.ob(n);ws.centered=false;ws.offset=-Sheet.piv(n);ws.visible=true
func drop_wp(broken:bool)->void:
	if wp=="":return
	if not broken and st and wu>1 and wu<900:st.spawn_item(wp,position+Vector2(face*30,6),wu)
	wp="";ws.visible=false
func throw_wp()->bool:
	if wp=="" or wu>900:return false
	var n:=wp;wp="";ws.visible=false;set_state("throw");play("throw",1.6,true);sw=true;st.shoot(self,n,{d=18.*float(Data.WP[n].d),k="k",f=300.,s="wood",v=1150.,spin=14.,wpn=true});return true
func say(k:String)->void: if say_t<=0.:say_t=6.;st.bark(self,k)
func t_hits(o:Fighter)->bool: ## ¿mi golpe amenaza a o?
	return state=="atk" and not landed and clip()<float(mv.h[1]) and (o.position.x-position.x)*face>-30. and absf(o.position.x-position.x)<float(mv.r)*Data.M+60. and absf(o.position.y-position.y)<56.
