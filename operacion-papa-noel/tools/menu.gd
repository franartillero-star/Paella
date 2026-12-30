extends SceneTree
# recorre los menus reales y captura: -- salida
var m;var out:="";var k:=0
func _init()->void: call_deferred("go")
func shot(n:int=26)->void:
	for i in n:await process_frame
	root.get_texture().get_image().save_png("%s_%02d.png"%[out,k]);k+=1
func click(t:String)->void:
	for b in m.root.find_children("*","Button",true,false):
		if b.text.begins_with(t) and not b.is_queued_for_deletion() and not b.disabled:b.pressed.emit();print("clic ",t);return
	print("SIN BOTON ",t)
func go()->void:
	out=OS.get_cmdline_user_args()[0];var g=root.get_node("G");g.test={"nosave":"1","q":"1"};m=load("res://main.tscn").instantiate();root.add_child(m);while m.scr!="title":await process_frame
	await shot();click("JUGAR");await shot();m.sel=3;m._draw_select();await shot();click("¡A LUCHAR!");await shot(10);click("VOLVER");await shot(2);m._title();for i in 4:await process_frame
	click("AJUSTES");await shot(6);click("LISTO");for i in 6:await process_frame
	click("CRÉDITOS");for i in 6:await process_frame
	m._map();for i in 6:await process_frame
	m.play(1);while m.scr!="game":await process_frame
	m.stage.skip=true;for i in 5:await process_frame
	m._pause();await shot(5);click("AJUSTES");await shot(4);m._goback();print("tras ajustes: ",m.scr);m._goback();print("tras atras: ",m.scr," pausa=",paused)
	m.stage.over=true;m.stage.finished.emit(false);await shot(4);click("¡ARRIBA!");await process_frame;print("reintento: ",m.scr," over=",m.stage.over)
	m.stage.score=12000;m.stage.over=true;m.stage.finished.emit(true);await shot(4);click("MAPA");for i in 8:await process_frame
	print("fin: ",m.scr," stage=",m.stage);quit()
