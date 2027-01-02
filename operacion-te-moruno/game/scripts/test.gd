extends RefCounted
## Banco de pruebas: un bot juega la fase con las mismas acciones que el jugador y vuelca un informe.
var m
func start(main)->void:
	m=main;main.get_window().size=Vector2i(1920,1080);var tree:SceneTree=m.get_tree();var lim:=float(G.test.get("limit","700"));G.cfg.diff=int(G.test.get("diff","1"));var sh:PackedStringArray=String(G.test.get("shots","")).split(",",false);var sn:=0;var tot:=0.;var tries:=0;var maxd:=0.;var fr:=0;var t0:=Time.get_ticks_msec();G.ck={}
	if G.test.has("arena"):G.ck={phase=G.phase,arena=int(G.test.arena),score=0}
	while true:
		var S:Stage=await m.play_stage();var dn:=[0];S.finished.connect(func(w):dn[0]=1 if w else 2);var li:=0;var last_kill:=tot;var lk:=0
		while dn[0]==0 and tot<lim:
			await tree.process_frame;var dt:float=m.get_process_delta_time();tot+=dt;fr+=1
			while li<S.log_.size():print("  ",S.log_[li]);li+=1
			if sh.size()>0:RenderingServer.render_loop_enabled=sn<sh.size() and tot>float(sh[sn])-.2 ## solo dibuja lo que se captura (requiere --fixed-fps)
			if sn<sh.size() and tot>float(sh[sn]):await RenderingServer.frame_post_draw;m.get_viewport().get_texture().get_image().save_png("%s_%02d.png"%[G.test.out,sn]);sn+=1;if sn==sh.size() and G.test.has("shotquit"):tree.quit();return
			var hs_:=0;for f in S.fighters:if f.team==1:hs_+=int(f.hp)
			if S.kills*10000+hs_!=lk:lk=S.kills*10000+hs_;last_kill=tot
			for f in S.fighters: ## comprobaciones de integridad
				if is_nan(f.position.x) or f.position.y<Data.Y0-2. or f.position.y>Data.Y1+4. or f.team==0 and absf(f.position.x-S.cam.x)>S.hw+400. and S.time>4.:print("FUERA ",f.id," ",f.position," cam ",S.cam," estado ",f.state);dn[0]=3
			if G.test.has("trace") and fr%60==0:
				var q:="%4d "%int(tot);for f in S.fighters:q+="%s:%s%s %d (%d,%d)  "%[f.id.left(6),f.state,"*" if f.lead else "",int(f.hp),int(f.position.x),int(f.position.y)]
				print(q)
			if tot-last_kill>45.:
				print("ATASCO en arena ",S.ai);for f in S.fighters:print("   ",f.id," t",f.team," ",f.state," hp",int(f.hp)," ",f.position.round()," z",int(f.z)," obj ",f.brain.t.id if f.brain and f.brain.t else "-")
				dn[0]=4
		print("RESULTADO fase=%d heroe=%s dif=%d res=%s t=%.0fs intento=%d bajas=%d caidas=%d combo=%d puntos=%d dano=%d real=%.0fs"%[G.phase,G.hero,G.cfg.diff,["TIEMPO","VICTORIA","DERROTA","FUERA","ATASCO"][dn[0]],tot,tries,S.kills,S.retries,S.best,S.score,int(S.dmg_in),(Time.get_ticks_msec()-t0)/1000.])
		if dn[0]!=2 or tries>=int(G.test.get("retries","3")):tree.quit(0 if dn[0]==1 else 3);return
		tries+=1
