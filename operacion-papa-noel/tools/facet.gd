extends SceneTree
# retratos/hojas: -- salida modo ids
func _init()->void: call_deferred("go")
func go()->void:
	await process_frame
	var a:=OS.get_cmdline_user_args();var out:=a[0];var mode:=a[1];var ids:=a[2].split(",");var clip:String=a[3] if a.size()>3 else "calm";var at:float=float(a[4]) if a.size()>4 else .5
	var w:=Node3D.new();root.add_child(w);var we:=WorldEnvironment.new();var e:=Environment.new();e.background_mode=Environment.BG_CLEAR_COLOR;root.transparent_bg=true;e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR;e.ambient_light_color=Color(.9,.8,.75);e.ambient_light_energy=.5;e.tonemap_mode=Environment.TONE_MAPPER_FILMIC;we.environment=e;w.add_child(we)
	var k:=DirectionalLight3D.new();w.add_child(k);k.look_at_from_position(Vector3.ZERO,Vector3(.5,-.6,-.8));k.light_color=Color(1,.92,.82);k.light_energy=1.5;var r:=DirectionalLight3D.new();w.add_child(r);r.look_at_from_position(Vector3.ZERO,Vector3(-.5,-.5,.8));r.light_color=Color(1,.88,.8);r.light_energy=.7
	var c:=Camera3D.new();w.add_child(c);c.current=true;var P=load("res://scripts/chara.gd")
	if mode=="por":
		c.fov=20
		for id in ids:
			var h=P.new();w.add_child(h);h.setup(id,2);h.play(clip,0.,1.,at);h.expr("feliz" if id!="tanque" else "calma");for i in 40:await process_frame
			var b:Vector3=h.bone("head")+Vector3(0,.10,.02);c.position=b+Vector3(-.18,.02,1.25)*1.55;c.look_at(b+Vector3(0,.03,0));for i in 3:await process_frame
			root.get_texture().get_image().save_png("%s%s.png"%[out,id]);h.queue_free()
	else:
		c.fov=30;var n:=ids.size();for i in n:var h=P.new();w.add_child(h);h.setup(ids[i],2);h.position.x=(i-(n-1)/2.)*1.25;h.play(clip,0.,1.,at);h.expr("feliz")
		c.position=Vector3(0,1.15,maxf(2.6,n*1.17));c.look_at(Vector3(0,.95,0));for i in 30:await process_frame
		root.get_texture().get_image().save_png(out)
	quit()
