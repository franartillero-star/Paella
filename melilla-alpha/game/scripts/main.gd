extends Node2D
# Punto de entrada: pantallas y pruebas automaticas
var cur:Node=null
func _ready()->void:
	G.main=self
	if G.arg.has("fight"):
		var a:PackedStringArray=G.arg.fight.split(",");var o:={a=a[0],b=a[1],stage=a[2],seed=int(G.arg.get("seed","1")),ctl=[G.arg.get("p1","ai:4"),G.arg.get("p2","ai:4")],modo="PRUEBA",need=int(G.arg.get("need","2"))}
		if G.arg.has("frases"):o.frases=[[0,"Fran, tú no pegas fuerte, tú tienes una orden de derribo."],[1,"Pues ve sacando los escombros."]]
		if G.arg.has("sm"):o.sm=[int(G.arg.sm),int(G.arg.sm)]
		go(Fight.new().setup(o))
		if G.arg.has("shots"):_shots(G.arg.shots,G.arg.get("at","60,120,240").split(","))
	elif ClassDB.class_exists("X") or ResourceLoader.exists("res://scripts/menu.gd"):go(load("res://scripts/menu.gd").new())
func go(n:Node)->Node:
	if cur:cur.queue_free()
	cur=n;add_child(n);return n
func _shots(dir:String,at:PackedStringArray)->void:
	for t in at: # solo pruebas, con --fixed-fps 60: se dibujan los ultimos cuadros antes de cada captura
		while cur.tick<int(t):RenderingServer.render_loop_enabled=cur.tick>int(t)-4;await get_tree().process_frame
		await RenderingServer.frame_post_draw;get_viewport().get_texture().get_image().save_png("%s_%s.png"%[dir,t])
	get_tree().quit()
