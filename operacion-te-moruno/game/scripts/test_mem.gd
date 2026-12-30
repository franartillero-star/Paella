extends RefCounted
## Memoria y dibujo: entra y sale de fases y mira si algo se queda sin liberar.
func start(m)->void:
	var T:SceneTree=m.get_tree()
	for r in 2:
		for n in[1,6,10]:
			G.phase=n;G.ck={phase=n,arena=1,score=0};var S:Stage=await m.play_stage();for i in 700:await T.process_frame
			var P:=Performance;print("MEM vuelta %d fase %d: objetos %d nodos %d huerfanos %d ram %.0f MB texturas %.0f MB dibujos %d"%[r,n,P.get_monitor(P.OBJECT_COUNT),P.get_monitor(P.OBJECT_NODE_COUNT),P.get_monitor(P.OBJECT_ORPHAN_NODE_COUNT),P.get_monitor(P.MEMORY_STATIC)/1048576.,P.get_monitor(P.RENDER_TEXTURE_MEM_USED)/1048576.,P.get_monitor(P.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)])
	Node.print_orphan_nodes();T.quit()
