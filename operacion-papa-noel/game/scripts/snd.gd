extends Node
## Mezclador: musica por capas con fundidos, efectos posicionales, voces.
var mus:Array[AudioStreamPlayer]=[];var cur:=0;var now:="";var base:=0.;var amb:AudioStreamPlayer;var pool:Array[AudioStreamPlayer3D]=[];var ui_p:Array[AudioStreamPlayer]=[];var _c:={};var ix:=0;var ux:=0;var last:={}
func _ready()->void:
	process_mode=Node.PROCESS_MODE_ALWAYS
	for b in["Musica","Efectos","Voces"]:
		if AudioServer.get_bus_index(b)<0:AudioServer.add_bus();AudioServer.set_bus_name(AudioServer.bus_count-1,b);AudioServer.set_bus_send(AudioServer.bus_count-1,"Master")
	var l:=AudioEffectHardLimiter.new();l.ceiling_db=-.5;AudioServer.add_bus_effect(0,l);var rv:=AudioEffectReverb.new();rv.room_size=.55;rv.wet=.10;rv.dry=1.;rv.damping=.6;AudioServer.add_bus_effect(AudioServer.get_bus_index("Efectos"),rv)
	for i in 2:var p:=AudioStreamPlayer.new();p.bus="Musica";add_child(p);mus.append(p)
	amb=AudioStreamPlayer.new();amb.bus="Efectos";amb.volume_db=-12;add_child(amb)
	for i in 6:var p:=AudioStreamPlayer.new();p.bus="Efectos";add_child(p);ui_p.append(p)
	for i in 22:var p:=AudioStreamPlayer3D.new();p.bus="Efectos";p.unit_size=9.;p.max_distance=60;p.attenuation_filter_cutoff_hz=20500;p.max_polyphony=1;add_child(p);pool.append(p)
func volumes()->void:
	for a in[["Musica",G.cfg.music],["Efectos",G.cfg.sfx],["Voces",G.cfg.voice]]:
		var i:=AudioServer.get_bus_index(a[0]);if i>=0:AudioServer.set_bus_volume_db(i,linear_to_db(maxf(float(a[1]),.0001)));AudioServer.set_bus_mute(i,float(a[1])<.01)
func st(n:String)->AudioStream:
	if not _c.has(n):var p:="res://audio/%s.ogg"%n;_c[n]=load(p) if ResourceLoader.exists(p) else null
	return _c[n]
func music(n:String,fade:=.8)->void:
	if n==now:return
	now=n;var o:=mus[cur];cur=1-cur;var p:=mus[cur]
	if o.playing:var t:=create_tween();t.tween_property(o,"volume_db",-50.,fade);t.tween_callback(o.stop)
	if n=="":return
	var s:=load("res://audio/m_%s.ogg"%n) as AudioStreamOggVorbis if ResourceLoader.exists("res://audio/m_%s.ogg"%n) else null
	if s==null:return
	s.loop=not n in["victoria","derrota"];p.stream=s;p.pitch_scale=1.;p.volume_db=-30.;p.play();base=-7. if n in["ambiente","tension"] else(-2. if n.begins_with("f") else 0.);create_tween().tween_property(p,"volume_db",base,fade*.5)
func intensity(k:float)->void: create_tween().tween_property(mus[cur],"pitch_scale",k,.6)
func duck(db:float,t:float)->void: var w:=create_tween();w.tween_property(mus[cur],"volume_db",db,.15);w.tween_interval(t);w.tween_property(mus[cur],"volume_db",base,.5)
func ambience(n:String)->void:
	var s=st(n)
	if s==null:amb.stop();return
	s.loop=true;amb.stream=s;amb.play()
func sfx(n:String,p:Vector3,vol:=0.,pv:=.08,bus:="Efectos")->void:
	var t:=Time.get_ticks_msec()
	if t-int(last.get(n,-999))<35:return
	last[n]=t;var s=st(n)
	if s==null:return
	var a:AudioStreamPlayer3D=null
	for i in pool.size():
		ix=(ix+1)%pool.size()
		if not pool[ix].playing:a=pool[ix];break
	if a==null:a=pool[ix]
	a.stream=s;a.bus=bus;a.global_position=p;a.volume_db=vol;a.pitch_scale=1.+randf_range(-pv,pv);a.play()
func voice(f,k:String)->void: ## gritos sintetizados con el tono de cada personaje
	var P:={"veterano":.92,"rockero":1.02,"profe":1.08,"tanque":.80,"rubio":1.12,"mole":.68,"portero":.76,"krampus":.55,"rodolfo":.66,"turronero":.8,"percebe":.85,"escarcha":1.55,"carbonilla":1.4,"trapera":1.5,"pingo":1.35,"papanoel":.8}
	var n:=k+str(1+randi()%3) if k in["kiai","pain"] else k;if last.get("v",0)+90>Time.get_ticks_msec():return
	last["v"]=Time.get_ticks_msec();sfx(n,f.global_position+Vector3(0,1.5,0),-3.,.0,"Voces")
	for a in pool:
		if a.stream==st(n) and a.playing:a.pitch_scale=float(P.get(f.id,1.15 if f.team==1 else 1.))*randf_range(.95,1.06)
func ui(n:String)->void:
	var s=st("ui_"+n)
	if s==null:return
	ux=(ux+1)%ui_p.size();ui_p[ux].stream=s;ui_p[ux].play()
