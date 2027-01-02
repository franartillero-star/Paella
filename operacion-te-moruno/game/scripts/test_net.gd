extends RefCounted
## Prueba en linea: varias copias del juego, cada una como un movil, jugando de verdad por la red a tiempo real.
var m;var t0:=0;var ab:=0;var ends:=0;var maxgap:=0.;var gaps:=0;var last:=0;var fr:=0;var shn:=0
func say(s:String)->void: print("[%s %5.1f] %s"%["SALA" if Net.role=="host" else "INV ",(Time.get_ticks_msec()-t0)/1000.,s])
func start(main)->void:
	m=main;t0=Time.get_ticks_msec();var tree:SceneTree=m.get_tree();G.ck={};G.cfg.diff=int(G.test.get("diff","1"));Net.closed.connect(func(w):say("CORTE "+w));Net.started.connect(func():say("EMPIEZA fase %d jugadores %s"%[Net.ph,str(Net.heroes())]))
	if G.test.has("voz"):
		var w:=AudioStreamWAV.new();w.format=AudioStreamWAV.FORMAT_16_BITS;w.mix_rate=44100;w.loop_mode=AudioStreamWAV.LOOP_FORWARD;var d:=PackedByteArray();d.resize(88200);for i in 44100:d.encode_s16(i*2,int(sin(i*TAU*440./44100.)*9000.*(1. if i<30000 else 0.)))
		w.data=d;w.loop_end=44100;Voz.fake=w
	if G.test.has("nethost"):
		G.test.code=G.test.nethost;m.lob.create();var n:=int(G.test.get("n","2"));while Net.players.size()<n:
			await tree.process_frame
			if Time.get_ticks_msec()-t0>50000:say("NADIE ENTRA");tree.quit(4);return
		say("dentro %d"%Net.players.size());await tree.create_timer(1.).timeout;Net.ph=G.phase
		if G.test.has("arena"):G.ck={phase=G.phase,arena=int(G.test.arena),score=0}
		if G.test.has("voz"):Voz.turn_on()
		Net.start(G.ck)
	else:
		await tree.create_timer(float(G.test.get("wait","0"))).timeout
		if not Net.join(G.test.netjoin):say("NO ABRE");tree.quit(4);return
		m.lob.room();var c:=0
		while Net.mine().is_empty() and Net.role!="":await tree.process_frame
		if Net.role=="":tree.quit(5);return
		say("conectado por %s en %d ms, soy %s"%[Net.links.values()[0].ip,Time.get_ticks_msec()-t0,Net.mine().hero])
		if G.test.has("voz"):Voz.turn_on()
		if G.test.has("take"):Net.pick(G.test.take)
	var lim:=float(G.test.get("limit","90"))*1000.;var lp:=0;var sc:="";var lastsn:=0.
	while Time.get_ticks_msec()-t0<lim:
		await tree.process_frame;fr+=1;var n:=Time.get_ticks_msec()
		if G.test.has("quitat") and n-t0>float(G.test.quitat)*1000.:say("ME VOY");Net.leave("adios");await tree.create_timer(.2).timeout;tree.quit();return
		if G.test.has("killat") and n-t0>float(G.test.killat)*1000.:say("SE APAGA DE GOLPE");OS.kill(OS.get_process_id())
		if G.test.has("shots") and G.test.has("out"):
			var L:=String(G.test.shots).split(",")
			if shn<L.size() and n-t0>float(L[shn])*1000.:await RenderingServer.frame_post_draw;m.get_viewport().get_texture().get_image().save_png("%s_%02d.png"%[G.test.out,shn]);shn+=1
		if m.scr!=sc:sc=m.scr;say("pantalla "+sc)
		if sc=="win" or sc=="lose":
			ends+=1;say("FIN %s puntos=%d bajas=%d"%[sc,m.stage.score,m.stage.kills])
			if ends>=int(G.test.get("ends","1")):await tree.create_timer(1.).timeout;break
			await tree.create_timer(2.).timeout
			if Net.role=="host":m.lob._next(sc=="win")
			while m.scr==sc and Net.role!="":await tree.process_frame
			sc=""
		var s=m.stage
		if s and is_instance_valid(s) and s.hud and sc=="game":
			if s.hud.li>=0 and fr%50==0 and G.test.has("tap"):s.hud.adv=true
			if n-lp>5000:
				lp=n;var q:="";for f in s.fighters:q+="%s%s:%d(%d,%d) "%["*" if f==s.player else "",f.id.left(6),int(f.hp),int(f.position.x),int(f.position.y)]
				var l=Net.links.values()[0] if Net.links.size()>0 else null
				say("fps=%d rtt=%d jit=%.0f ret=%.0f corr=%.1f max=%dB kB=%d/%d perd=%d voz=%s props=%d obj=%d | %s"%[Engine.get_frames_per_second(),l.rtt if l else 0,Net.jit,Net.delay(),Net.stat.corr,Net.stat.big,Net.stat.tx/1000,Net.stat.rx/1000,Net.stat.lost,str(Voz.T.values().map(func(t):return t.rx)),s.props.size(),s.net_ob.size(),q])
		if Net.role=="" and sc=="online":say("fuera de la sala");break
	say("ACABA rol=%s pantalla=%s"%[Net.role,m.scr]);Net.leave("",true);await tree.create_timer(.3).timeout;tree.quit()
