extends Node
# Musica, efectos y voces
var mus:Array[AudioStreamPlayer]=[];var cur:=0;var now:="";var pool:Array[AudioStreamPlayer]=[];var vp:Array[AudioStreamPlayer]=[];var ann:AudioStreamPlayer;var _c:={};var last:={};var ix:=0;var mudo:=false
func _ready()->void:
	mudo=DisplayServer.get_name()=="headless" or G.arg.has("mudo");process_mode=PROCESS_MODE_ALWAYS
	for b in["Musica","Efectos","Voces"]:AudioServer.add_bus();AudioServer.set_bus_name(AudioServer.bus_count-1,b);AudioServer.set_bus_send(AudioServer.bus_count-1,"Master")
	var l:=AudioEffectHardLimiter.new();l.ceiling_db=-.6;AudioServer.add_bus_effect(0,l)
	for i in 2:var p:=AudioStreamPlayer.new();p.bus="Musica";add_child(p);mus.append(p)
	for i in 14:var p:=AudioStreamPlayer.new();p.bus="Efectos";add_child(p);pool.append(p)
	for i in 3:var p:=AudioStreamPlayer.new();p.bus="Voces";add_child(p);vp.append(p)
	ann=vp[2];volumes()
func volumes()->void:
	for a in[["Musica",float(G.cfg.music)*.6],["Efectos",G.cfg.sfx],["Voces",G.cfg.voice]]:
		var i:=AudioServer.get_bus_index(a[0]);AudioServer.set_bus_volume_db(i,linear_to_db(maxf(float(a[1]),.0001)));AudioServer.set_bus_mute(i,float(a[1])<.01)
func st(n:String)->AudioStream:
	if not _c.has(n):var p:="res://audio/%s.ogg"%n;_c[n]=load(p) if ResourceLoader.exists(p) else null
	return _c[n]
func music(n:String,fade:=.5)->void:
	if n==now or mudo:return
	now=n;var o:=mus[cur];cur=1-cur;var p:=mus[cur]
	if o.playing:var t:=create_tween();t.tween_property(o,"volume_db",-50.,fade);t.tween_callback(o.stop)
	var s:=st("m_"+n)
	if s==null:return
	(s as AudioStreamOggVorbis).loop=not n in["victoria","derrota"];p.stream=s;p.volume_db=0.;p.pitch_scale=1.;p.play()
func fast(k:float)->void:mus[cur].pitch_scale=k
func sfx(n:String,vol:=0.,pit:=1.,pv:=.05)->void:
	var t:=Time.get_ticks_msec()
	if mudo or t-int(last.get(n,-999))<34:return
	last[n]=t;var s:=st(n)
	if s==null:return
	ix=(ix+1)%pool.size();var a:=pool[ix];a.stream=s;a.volume_db=vol;a.pitch_scale=pit*(1.+randf_range(-pv,pv));a.play()
func voz(p:int,n:String,vol:=0.)->void:
	if mudo:return
	var s:=st(n)
	if s==null:return
	vp[p].stream=s;vp[p].volume_db=vol;vp[p].play()
func dice(n:String)->void:voz(2,"n_"+n,1.)
