extends Node
## Musica en tres capas que respiran con la partida, efectos con sitio y eco, ambientes y voces
var mus:Array[AudioStreamPlayer]=[];var cur:=0;var now:="";var pool:Array[AudioStreamPlayer]=[];var poo2:Array[AudioStreamPlayer2D]=[];var vo:AudioStreamPlayer;var gr:AudioStreamPlayer
var _c:={};var _v:={};var last:={};var ulv:={};var ix:=0;var ix2:=0;var mudo:=false;var V:={};var pel:=0.;var baja:=0.;var mel:=1.;var calma:=0.;var pos:={};var amb:={};var ambq:={};var ta:=0.;var sitio:="";var lpf:AudioEffectLowPassFilter;var fil:=20000.;var llu:=0.;var gue:=false
const EFR:={"mazmorra":[.78,.35,.30],"casa":[.30,.6,.13]} ## tamano, sordina, cantidad de eco
func _ready()->void:
	mudo=DisplayServer.get_name()=="headless" or G.arg.has("mudo");process_mode=PROCESS_MODE_ALWAYS
	for b in["Musica","Efectos","Voces","Ambiente"]:AudioServer.add_bus();AudioServer.set_bus_name(AudioServer.bus_count-1,b);AudioServer.set_bus_send(AudioServer.bus_count-1,"Master")
	var l:=AudioEffectHardLimiter.new();l.ceiling_db=-.6;AudioServer.add_bus_effect(0,l)
	lpf=AudioEffectLowPassFilter.new();lpf.cutoff_hz=20000.;lpf.resonance=.4;var bm:=AudioServer.get_bus_index("Musica");AudioServer.add_bus_effect(bm,lpf);AudioServer.set_bus_effect_enabled(bm,0,false)
	for b in["Efectos","Voces"]:
		var r:=AudioEffectReverb.new();r.hipass=.25;r.predelay_msec=28.;r.wet=0.;var i:=AudioServer.get_bus_index(b);AudioServer.add_bus_effect(i,r);AudioServer.set_bus_effect_enabled(i,0,false)
	for i in 2:var p:=AudioStreamPlayer.new();p.bus="Musica";add_child(p);mus.append(p)
	for i in 8:var p:=AudioStreamPlayer.new();p.bus="Efectos";add_child(p);pool.append(p)
	for i in 14:var p:=AudioStreamPlayer2D.new();p.bus="Efectos";p.max_distance=100000.;p.attenuation=.001;p.panning_strength=.9;add_child(p);poo2.append(p)
	vo=AudioStreamPlayer.new();vo.bus="Voces";add_child(vo);gr=AudioStreamPlayer.new();gr.bus="Voces";add_child(gr)
	if FileAccess.file_exists("res://mapa/voces.json"):V=JSON.parse_string(FileAccess.get_file_as_string("res://mapa/voces.json"))
	volumes()
func volumes()->void:
	for a in[["Musica",float(G.cfg.music)*.80],["Efectos",G.cfg.sfx],["Voces",G.cfg.voice],["Ambiente",float(G.cfg.amb)*.9]]:
		var i:=AudioServer.get_bus_index(a[0]);AudioServer.set_bus_volume_db(i,linear_to_db(maxf(float(a[1]),.0001)));AudioServer.set_bus_mute(i,float(a[1])<.01)
func st(n:String)->AudioStream:
	if not _c.has(n):var p:="res://audio/%s.ogg"%n;_c[n]=load(p) if ResourceLoader.exists(p) else null
	return _c[n]
func vari(n:String)->Array: ## el efecto y sus variantes: nombre, nombre_2, nombre_3...
	if not _v.has(n):
		var L:=[];var s:=st(n)
		if s:L.append(s)
		for i in range(2,6):
			if not ResourceLoader.exists("res://audio/%s_%d.ogg"%[n,i]):break
			L.append(st("%s_%d"%[n,i]))
		_v[n]=L
	return _v[n]
# ------------------------------------------------------------------ musica
func music(n:String,fade:=.9)->void:
	if n==now:return
	var o:=mus[cur]
	if o.playing and now!="":pos[now]=[o.get_playback_position(),Time.get_ticks_msec()]
	now=n
	if mudo:return
	cur=1-cur;var p:=mus[cur]
	if o.playing:var t:=create_tween();t.tween_property(o,"volume_db",-50.,fade).set_ease(Tween.EASE_IN);t.tween_callback(o.stop)
	if n=="":return
	var a:=st("m_"+n)
	if a==null:return
	(a as AudioStreamOggVorbis).loop=not n in["victoria","derrota"];var C:=[a]
	for k in["_b","_p"]:
		var x:=st("m_"+n+k)
		if x:(x as AudioStreamOggVorbis).loop=true;C.append(x)
	if C.size()>1: ## acompanamiento, melodia y peligro: siempre a compas
		var s:=AudioStreamSynchronized.new();s.stream_count=C.size()
		for i in C.size():s.set_sync_stream(i,C[i])
		if C.size()>2:s.set_sync_stream_volume(2,-60.)
		p.stream=s
	else:p.stream=a
	var d:=0. ## al volver a un barrio la cancion sigue por donde iba
	if pos.has(n) and not n.begins_with("j_") and Time.get_ticks_msec()-int(pos[n][1])<240000:d=fmod(float(pos[n][0]),maxf(1.,a.get_length()))
	p.volume_db=0.
	if d>0.:p.volume_db=-30.;create_tween().tween_property(p,"volume_db",0.,.6).set_ease(Tween.EASE_OUT)
	calma=0.;p.play(d)
func para()->void:music("",.25)
func _process(dt:float)->void:
	if mudo:return
	var q:=0.;var M:=Ent.M;var viva:bool=is_instance_valid(M) and M.map!=null and M.yo!=null and M.j.jugando;var pausa:bool=viva and M.j.menu.pag!=""
	if viva and(M.jefe!=null or M.arena.size()>0 or gue):q=1.
	pel=move_toward(pel,q,dt*(1.6 if q>pel else .30));calma=0. if q>0. else calma+dt
	## la melodia descansa de vez en cuando, y de noche canta mas bajito
	var mq:=1.
	if viva and q==0. and M.jefe==null:
		if M.map.ciudad and M.noche():mq=.72
		if fmod(calma,170.)>132.:mq=.30
	if vo.playing:mq=minf(mq,.55)
	mel=move_toward(mel,mq,dt*(.9 if mq<.6 and vo.playing else .22));var s:=mus[cur].stream
	if s is AudioStreamSynchronized:
		s.set_sync_stream_volume(1,linear_to_db(maxf(mel,.001)))
		if s.stream_count>2:s.set_sync_stream_volume(2,linear_to_db(maxf(pel,.001)))
	baja=move_toward(baja,1. if vo.playing else 0.,dt*4)
	if mus[cur].playing and mus[cur].volume_db>-6.:mus[cur].volume_db=lerpf(mus[cur].volume_db,-3.5*baja,.2)
	var bm:=AudioServer.get_bus_index("Musica");fil=lerpf(fil,950. if pausa else 20000.,1.-pow(.002,dt));var on:=fil<17000.
	if on!=AudioServer.is_bus_effect_enabled(bm,0):AudioServer.set_bus_effect_enabled(bm,0,on)
	if on:lpf.cutoff_hz=fil
	ta-=dt
	if ta<=0.:
		ta=.4;_donde(M,viva);gue=viva and M.E.values().any(func(b):return b is Bicho and b.despi and b.hp>0. and b.p.distance_to(M.yo.p)<190.)
	for k in amb:
		var a:AudioStreamPlayer=amb[k];var w:=move_toward(db_to_linear(a.volume_db),float(ambq.get(k,0.)),dt*.45)
		if w<.004 and float(ambq.get(k,0.))<=0.:
			if a.playing:a.stop()
		else:
			if not a.playing:a.play(randf()*8.)
		a.volume_db=linear_to_db(maxf(w,.001))
func _eco(k:String)->void:
	if k==sitio:return
	sitio=k
	for b in["Efectos","Voces"]:
		var i:=AudioServer.get_bus_index(b);var on:=EFR.has(k);AudioServer.set_bus_effect_enabled(i,0,on)
		if on:var r:AudioEffectReverb=AudioServer.get_bus_effect(i,0);r.room_size=EFR[k][0];r.damping=EFR[k][1];r.wet=float(EFR[k][2])*(1. if b=="Efectos" else .45)
func _donde(M:Mundo,viva:bool)->void: ## que se oye alrededor: mar, calle, arboles, viento, cueva
	ambq={}
	if not viva or M.map==null:_eco("");return
	if not M.map.ciudad:
		if M.map.id=="casas":
			_eco("casa");ambq={"bar":.55} if M.sala in["bar","mercado","pena"] else {"ciudad":.10}
			if llu>.05:ambq["lluvia"]=llu*.10
		elif M.map.id=="des":_eco("");ambq={"viento":.35,"ciudad":.25}
		else:_eco("mazmorra");ambq={"cueva":.75}
		return
	_eco("");var c:=Mapa.ce(M.yo.p);var m:=0.;var v:=0.;var u:=0.;var r:=0.
	for i in 12:
		for e in[[4,1.],[9,.8],[16,.5],[26,.28]]:
			var z:=Vector2.from_angle(i*TAU/12.)*float(e[0]);var t:=M.map.te(c.x+int(z.x),c.y+int(z.y));var w:float=e[1]
			if t<=1:m+=w
			elif t in[2]:m+=w*.4
			elif t in[5,11,13,15,16]:v+=w
			elif t in[6,7,8,17,18,20]:u+=w
			elif t in[3,4]:r+=w
	var T:=30.96;var no:=1. if M.noche() else 0.
	if M.map.id=="a":ambq={"viento":.75,"cueva":.35,"mar":clampf(m/T*1.6,0.,.7)};return
	ambq={"mar":clampf(m/T*2.,0.,1.),"parque":clampf(v/T*2.4,0.,.75)*(1.-no),"noche":clampf(.18+v/T*2.,0.,.8)*no,"ciudad":clampf(u/T*.8,0.,.6)*(1.-.55*no),"viento":clampf(r/T*1.6+M.vis.viento*.25+M.levq*.45,0.,.95)}
	if llu>.05:ambq["lluvia"]=llu*.85;ambq["parque"]*=.3;ambq["noche"]*=.3
	for k in ambq:
		if not amb.has(k) and float(ambq[k])>.02:_nuevo(k)
func _nuevo(k:String)->void:
	var s:=st("amb_"+k) if k!="lluvia" else st("lluvia")
	if s==null:return
	(s as AudioStreamOggVorbis).loop=true;var a:=AudioStreamPlayer.new();a.bus="Ambiente";a.stream=s;a.volume_db=-60.;add_child(a);amb[k]=a
func lluvia(k:float)->void:llu=k
# ------------------------------------------------------------------ efectos
func sfx(n:String,vol:=0.,pit:=1.,pv:=.05,q=null)->void:
	var t:=Time.get_ticks_msec()
	if mudo or t-int(last.get(n,-999))<34:return
	last[n]=t;var L:=vari(n)
	if L.is_empty():return
	var i:=randi()%L.size()
	if L.size()>1 and i==int(ulv.get(n,-1)):i=(i+1)%L.size()
	ulv[n]=i;var M:=Ent.M;var f:=pit*(1.+randf_range(-pv,pv))
	if q is Vector2 and is_instance_valid(M) and M.vis: ## con sitio: se oye por su lado y mas flojo de lejos
		var d:Vector2=q-M.vis.cf;var lej:=d.length()
		if lej>560.:return
		var a:=poo2[ix2];ix2=(ix2+1)%poo2.size();var R:=get_viewport().get_visible_rect().size;a.position=R*.5+Vector2(clampf(d.x/300.,-.46,.46)*R.x,0.);a.stream=L[i];a.volume_db=vol-22.*pow(clampf((lej-70.)/490.,0.,1.),1.2);a.pitch_scale=f;a.play();return
	ix=(ix+1)%pool.size();var a:=pool[ix];a.stream=L[i];a.volume_db=vol;a.pitch_scale=f;a.play()
const PIS:={2:"arena",4:"tierra",5:"hierba",10:"madera",11:"hierba",13:"tierra",15:"hierba",16:"hierba",3:"piedra",18:"piedra",7:"losa",17:"losa",6:"asfalto"}
func paso(h:Heroe)->void:
	if h.agua:sfx("agua",-8.);return
	var M:=Ent.M;var c:=Mapa.ce(h.p-Vector2(0,3));var k:String=PIS.get(M.map.te(c.x,c.y),"losa") if M.map.ciudad else("madera" if M.map.id=="casas" else "piedra")
	if M.moja>.5 and k in["asfalto","losa","piedra"] and M.map.ciudad:k="charco"
	sfx("paso_"+k,-7. if h.corre else -10.,1.,.08)
func dice(quien:String,t:String)->void: ## la voz de una frase, si esta grabada
	if mudo:return
	var k=V.get(quien+"|"+t)
	if k==null:vo.stop();return
	var s:=Estudio.mia(str(k));if s==null:s=st("v/"+str(k))
	if s:vo.stream=s;vo.play()
func hablando()->bool:return vo.playing
func calla()->void:vo.stop()
func grito(h:String,k:String)->void:
	if mudo or gr.playing or vo.playing and k=="ata":return
	var i:=randi()%2;var s:AudioStream=null
	for a in 2:s=Estudio.mia("g_%s_%s%d"%[h,k,(i+a)%2]);if s:break
	var mi:=s!=null;if not mi:s=st("g_%s_%s%d"%[h,k,i])
	if s:gr.stream=s;gr.pitch_scale=randf_range(.97,1.04) if not mi else 1.;gr.play()
func estado()->String:return "touch=%d "%G.touch+"%s:%s peligro %.1f melodia %.1f efectos %d voz %s sitio %s amb %s"%[now,mus[cur].playing,pel,mel,pool.filter(func(p):return p.playing).size()+poo2.filter(func(p):return p.playing).size(),vo.playing,sitio,ambq]
