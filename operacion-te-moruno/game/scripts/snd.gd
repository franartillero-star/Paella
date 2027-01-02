extends Node
## Mezclador: musica en dos capas sincronizadas (calma y combate), efectos con panorama y voces.
var mus:Array[AudioStreamPlayer]=[];var cur:=0;var now:="";var k_:=0.;var want:=0.;var amb:AudioStreamPlayer;var pool:Array[AudioStreamPlayer2D]=[];var ui_p:Array[AudioStreamPlayer]=[];var _c:={};var ix:=0;var ux:=0;var last:={};var mudo:=false ## pruebas aceleradas: el motor libera memoria de audio por fotogramas y a miles de FPS falla
func _ready()->void:
	mudo=G.test.has("bot") and not G.test.has("snd")
	process_mode=Node.PROCESS_MODE_ALWAYS
	for b in["Musica","Efectos","Voces"]:
		if AudioServer.get_bus_index(b)<0:AudioServer.add_bus();AudioServer.set_bus_name(AudioServer.bus_count-1,b);AudioServer.set_bus_send(AudioServer.bus_count-1,"Master")
	var l:=AudioEffectHardLimiter.new();l.ceiling_db=-.5;AudioServer.add_bus_effect(0,l)
	for i in 2:var p:=AudioStreamPlayer.new();p.bus="Musica";add_child(p);mus.append(p)
	amb=AudioStreamPlayer.new();amb.bus="Efectos";amb.volume_db=-15;add_child(amb)
	for i in 6:var p:=AudioStreamPlayer.new();p.bus="Efectos";add_child(p);ui_p.append(p)
	for i in 20:var p:=AudioStreamPlayer2D.new();p.bus="Efectos";p.max_distance=4200;p.attenuation=.6;p.panning_strength=.8;add_child(p);pool.append(p)
	volumes()
func volumes()->void:
	for a in[["Musica",float(G.cfg.music)*.62],["Efectos",G.cfg.sfx],["Voces",G.cfg.voice]]:
		var i:=AudioServer.get_bus_index(a[0]);if i>=0:AudioServer.set_bus_volume_db(i,linear_to_db(maxf(float(a[1]),.0001)));AudioServer.set_bus_mute(i,float(a[1])<.01)
func st(n:String)->AudioStream:
	if not _c.has(n):var p:="res://audio/%s.ogg"%n;_c[n]=load(p) if ResourceLoader.exists(p) else null
	return _c[n]
func music(n:String,fade:=.7)->void:
	if Net.on:Net.rev(["mus",n])
	if n==now or mudo:return
	now=n;var o:=mus[cur];cur=1-cur;var p:=mus[cur]
	if o.playing:var t:=create_tween();t.tween_property(o,"volume_db",-50.,fade);t.tween_callback(o.stop)
	if n=="" or not ResourceLoader.exists("res://audio/m_%s.ogg"%n):return
	var s:=load("res://audio/m_%s.ogg"%n) as AudioStreamOggVorbis;s.loop=not n in["victoria","derrota"]
	if ResourceLoader.exists("res://audio/m_%s_x.ogg"%n): ## segunda capa: guitarras y bateria de combate
		var x:=load("res://audio/m_%s_x.ogg"%n) as AudioStreamOggVorbis;x.loop=true;var y:=AudioStreamSynchronized.new();y.stream_count=2;y.set_sync_stream(0,s);y.set_sync_stream(1,x);y.set_sync_stream_volume(1,-60.);p.stream=y;k_=0.;want=0.
	else:p.stream=s
	p.volume_db=-24.;p.pitch_scale=1.;p.play();create_tween().tween_property(p,"volume_db",0.,fade*.5)
func intensity(k:float)->void:
	if Net.on:Net.rev(["int",k])
	want=clampf(k,0.,1.);if k>1.:create_tween().tween_property(mus[cur],"pitch_scale",1.+(k-1.)*.04,.6)
func _process(dt:float)->void:
	if k_!=want:
		k_=move_toward(k_,want,dt*1.3);var y=mus[cur].stream
		if y is AudioStreamSynchronized:y.set_sync_stream_volume(1,linear_to_db(maxf(k_,.001)))
func ambience(n:String)->void:
	if Net.on:Net.rev(["amb",n])
	var s=st("a_"+n)
	if s==null:amb.stop();return
	s.loop=true;amb.stream=s;amb.play()
func sfx(n:String,x:float,vol:=0.,pv:=.08,bus:="Efectos",pit:=1.,mio:=false)->void: ## mio: no se manda a los demas moviles
	var t:=Time.get_ticks_msec()
	if t-int(last.get(n,-999))<38:return
	last[n]=t;if Net.on and not mio:Net.ev(["sfx",n,x,vol,pv,bus,pit])
	if mudo:return
	var s=st(n)
	if s==null:return
	var a:AudioStreamPlayer2D=null
	for i in pool.size():
		ix=(ix+1)%pool.size()
		if not pool[ix].playing:a=pool[ix];break
	if a==null:a=pool[ix]
	a.stream=s;a.bus=bus;a.global_position=Vector2(x,700);a.volume_db=vol;a.pitch_scale=pit*(1.+randf_range(-pv,pv));a.play()
func voice(f,k:String)->void: ## gritos con el tono de cada personaje
	if last.get("v",0)+90>Time.get_ticks_msec():return
	last["v"]=Time.get_ticks_msec();var n:=k+str(1+randi()%3) if k in["kiai","pain"] else k;sfx(n,f.position.x,-2.,.04,"Voces",float(f.d.get("voz",1.)))
func blip(f)->void: sfx("blip",f.position.x if f is Node2D else 960.,-6.,.12,"Voces",float(f.d.get("voz",1.)) if f is Node2D else 1.)
func talk_blip(v:float)->void: ux=(ux+1)%ui_p.size();ui_p[ux].bus="Voces";ui_p[ux].stream=st("blip");ui_p[ux].volume_db=-8.;ui_p[ux].pitch_scale=v*randf_range(.86,1.16);ui_p[ux].play()
func ui(n:String)->void:
	var s=st("ui_"+n)
	if s==null:return
	ux=(ux+1)%ui_p.size();ui_p[ux].bus="Efectos";ui_p[ux].volume_db=0.;ui_p[ux].pitch_scale=1.;ui_p[ux].stream=s;ui_p[ux].play()
