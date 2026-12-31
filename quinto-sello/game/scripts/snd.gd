extends Node
## Musica en dos capas (paseo y peligro), efectos y voces
var mus:Array[AudioStreamPlayer]=[];var cur:=0;var now:="";var pool:Array[AudioStreamPlayer]=[];var vo:AudioStreamPlayer;var gr:AudioStreamPlayer;var _c:={};var last:={};var ix:=0;var mudo:=false;var V:={};var pel:=0.;var baja:=0.
func _ready()->void:
	mudo=DisplayServer.get_name()=="headless" or G.arg.has("mudo");process_mode=PROCESS_MODE_ALWAYS
	for b in["Musica","Efectos","Voces"]:AudioServer.add_bus();AudioServer.set_bus_name(AudioServer.bus_count-1,b);AudioServer.set_bus_send(AudioServer.bus_count-1,"Master")
	var l:=AudioEffectHardLimiter.new();l.ceiling_db=-.6;AudioServer.add_bus_effect(0,l)
	for i in 2:var p:=AudioStreamPlayer.new();p.bus="Musica";add_child(p);mus.append(p)
	for i in 14:var p:=AudioStreamPlayer.new();p.bus="Efectos";add_child(p);pool.append(p)
	vo=AudioStreamPlayer.new();vo.bus="Voces";add_child(vo);gr=AudioStreamPlayer.new();gr.bus="Voces";add_child(gr)
	if FileAccess.file_exists("res://mapa/voces.json"):V=JSON.parse_string(FileAccess.get_file_as_string("res://mapa/voces.json"))
	volumes()
func volumes()->void:
	for a in[["Musica",float(G.cfg.music)*.62],["Efectos",G.cfg.sfx],["Voces",G.cfg.voice]]:
		var i:=AudioServer.get_bus_index(a[0]);AudioServer.set_bus_volume_db(i,linear_to_db(maxf(float(a[1]),.0001)));AudioServer.set_bus_mute(i,float(a[1])<.01)
func st(n:String)->AudioStream:
	if not _c.has(n):var p:="res://audio/%s.ogg"%n;_c[n]=load(p) if ResourceLoader.exists(p) else null
	return _c[n]
func music(n:String,fade:=.7)->void:
	if n==now:return
	now=n
	if mudo:return
	var o:=mus[cur];cur=1-cur;var p:=mus[cur]
	if o.playing:var t:=create_tween();t.tween_property(o,"volume_db",-50.,fade);t.tween_callback(o.stop)
	if n=="":return
	var a:=st("m_"+n)
	if a==null:return
	(a as AudioStreamOggVorbis).loop=not n in["victoria","derrota"];var b:=st("m_"+n+"_p")
	if b: ## segunda capa: percusion de peligro, siempre a compas
		(b as AudioStreamOggVorbis).loop=true;var s:=AudioStreamSynchronized.new();s.stream_count=2;s.set_sync_stream(0,a);s.set_sync_stream(1,b);s.set_sync_stream_volume(1,-60.);p.stream=s
	else:p.stream=a
	p.volume_db=0.;p.play()
func para()->void:music("",.25)
func _process(dt:float)->void:
	if mudo:return
	var q:=0.;var M:=Ent.M
	if is_instance_valid(M) and M.map and M.yo and M.j.jugando and(M.jefe!=null or M.arena.size()>0 or M.cerca(M.yo.p,120.)!=null):q=1.
	pel=move_toward(pel,q,dt*(1.6 if q>pel else .35));var s:=mus[cur].stream
	if s is AudioStreamSynchronized:s.set_sync_stream_volume(1,linear_to_db(maxf(pel,.001)))
	baja=move_toward(baja,1. if vo.playing else 0.,dt*4);mus[cur].volume_db=lerpf(mus[cur].volume_db,-5.*baja,.2) if mus[cur].playing else 0.
func sfx(n:String,vol:=0.,pit:=1.,pv:=.05)->void:
	var t:=Time.get_ticks_msec()
	if mudo or t-int(last.get(n,-999))<34:return
	last[n]=t;var s:=st(n)
	if s==null:return
	ix=(ix+1)%pool.size();var a:=pool[ix];a.stream=s;a.volume_db=vol;a.pitch_scale=pit*(1.+randf_range(-pv,pv));a.play()
const PIS:={2:"arena",4:"tierra",5:"hierba",10:"madera",11:"hierba",13:"tierra",15:"hierba",16:"hierba",3:"piedra",18:"piedra",7:"losa",17:"losa",6:"asfalto"}
func paso(h:Heroe)->void:
	if h.agua:sfx("agua",-14.);return
	var M:=Ent.M;var c:=Mapa.ce(h.p-Vector2(0,3));var k:String=PIS.get(M.map.te(c.x,c.y),"losa") if M.map.ciudad else "piedra"
	if M.moja>.5 and k in["asfalto","losa","piedra"]:k="charco"
	sfx("paso_"+k if st("paso_"+k) else "paso",-13. if h.corre else -16.,1.,.12)
var llu:AudioStreamPlayer=null
func lluvia(k:float)->void: ## fondo de lluvia
	if mudo:return
	if llu==null:llu=AudioStreamPlayer.new();llu.bus="Efectos";add_child(llu);llu.stream=st("lluvia")
	if llu.stream==null:return
	if k>.05 and not llu.playing:llu.play()
	elif k<=.05 and llu.playing:llu.stop()
	llu.volume_db=linear_to_db(maxf(k*.42,.001))
func dice(quien:String,t:String)->void: ## la voz de una frase, si esta grabada
	if mudo:return
	var k=V.get(quien+"|"+t)
	if k==null:vo.stop();return
	var s:=st("v/"+str(k));if s:vo.stream=s;vo.play()
func hablando()->bool:return vo.playing
func calla()->void:vo.stop()
func grito(h:String,k:String)->void:
	if mudo or gr.playing or vo.playing and k=="ata":return
	var s:=st("g_%s_%s%d"%[h,k,randi()%2]);if s:gr.stream=s;gr.pitch_scale=randf_range(.97,1.04);gr.play()
func estado()->String:return "touch=%d "%G.touch+"%s:%s capa2 %.1f efectos %d voz %s"%[now,mus[cur].playing,pel,pool.filter(func(p):return p.playing).size(),vo.playing]
