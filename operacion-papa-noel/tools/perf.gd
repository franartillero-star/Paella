extends SceneTree
# Coste de CPU por fotograma (sin GPU) y complejidad de la escena en combate
func _init()->void: call_deferred("go")
func go()->void:
	await process_frame;var a:=OS.get_cmdline_user_args();var g=root.get_node("G");g.test={"nosave":"1","noprologue":"1","bot":"1","q":a[1]};g.phase=int(a[0]);g.hero="rockero";var S=load("res://scripts/stage.gd").new();root.add_child(S)
	while not "arena 0" in S.log:await physics_frame
	for i in 240:await physics_frame
	var p:=0.;var f:=0.;var mx:=0.
	for i in 400:
		await physics_frame;var t:=Performance.get_monitor(Performance.TIME_PHYSICS_PROCESS)*1000.;var u:=Performance.get_monitor(Performance.TIME_PROCESS)*1000.;p+=t;f+=u;mx=maxf(mx,t+u)
	print("PERF fase %s calidad %s: fisica %.2f ms, proceso %.2f ms, pico %.1f ms, luchadores %d, nodos %d, mem %.0f MB"%[a[0],a[1],p/400,f/400,mx,S.fighters.size(),Performance.get_monitor(Performance.OBJECT_NODE_COUNT),Performance.get_monitor(Performance.MEMORY_STATIC)/1e6]);quit()
