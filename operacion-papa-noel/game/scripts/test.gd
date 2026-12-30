extends RefCounted
## Banco de pruebas automatico: un bot juega con las mismas acciones que el jugador y vuelca un informe.
var m;var t0:=0
func start(main)->void:
	m=main;var lim:=float(G.test.get("limit","900"));Engine.time_scale=float(G.test.get("speed","1"));Engine.physics_ticks_per_second=int(60*Engine.time_scale);Engine.max_physics_steps_per_frame=64;Engine.max_fps=0;t0=Time.get_ticks_msec();var S:=Stage.new();G.cfg.diff=int(G.test.get("diff","1"));m.stage=S;m.add_child(S);m.scr="game";var done:=[false,false];S.finished.connect(func(w):done[0]=true;done[1]=w);var game:=0.;var tree:SceneTree=m.get_tree();var retries:=0;var sh:PackedStringArray=(G.test.get("shots","") as String).split(",",false);var n:=0;var last:=0;var stuck:=0.;var off:=INF if G.test.has("from") else 0.
	while game<lim:
		await tree.process_frame;game+=m.get_process_delta_time()
		if sh.size()>0:m.get_viewport().disable_3d=not(n<sh.size() and game-off>float(sh[n])-.0)
		if n<sh.size() and game-off>float(sh[n]):
			Engine.time_scale=.05
			for i in 3:await tree.process_frame
			Engine.time_scale=float(G.test.get("speed","1"));m.get_viewport().get_texture().get_image().save_png("%s_%02d.png"%[G.test.out,n]);n+=1;if n==sh.size() and G.test.has("shotquit"):break
		while last<S.log.size():
			print("[%6.1f] %s"%[game,S.log[last]])
			if G.test.has("from") and off==INF and S.log[last].begins_with(G.test.from):off=game
			last+=1
		if done[0]:
			done[0]=false
			if done[1]:break
			retries+=1;if retries>int(G.test.get("retries","6")):break
			S.resume_checkpoint()
	while last<S.log.size():print("[%6.1f] %s"%[game,S.log[last]]);last+=1
	var pos:=[];for f in S.fighters:pos.append("%s t%d hp%d st%d (%.1f,%.1f,%.1f)"%[f.id,f.team,f.hp,f.st,f.global_position.x,f.global_position.y,f.global_position.z])
	print("RESULTADO fase=%d heroe=%s victoria=%s juego=%.0fs real=%.0fs reintentos=%d kos=%d combo=%d zona=%d score=%s"%[G.phase,G.hero,done[1],game,(Time.get_ticks_msec()-t0)/1000.,retries,S.kos,S.combo_m,S.ai,S.stats()])
	if not done[1]:print("\n".join(pos))
	tree.quit(0 if done[1] else 3)
