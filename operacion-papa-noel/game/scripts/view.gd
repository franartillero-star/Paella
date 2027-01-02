extends Node3D
var a:={}
func _ready()->void:
	for s in OS.get_cmdline_user_args():
		var k:=s.trim_prefix("--").split("=");a[k[0]]=k[1] if k.size()>1 else "1"
	var i:=int(a.get("ph","1"));var e:=StageEnv.new();add_child(e);e.build(Data.ph(i).id,Data.ph(i),int(a.get("q","2")))
	var c:=Camera3D.new();add_child(c);c.fov=55;c.current=true;var n:=0
	for t in (a.get("cams","12,3.2,7,14,1.2,0")as String).split(";"):
		var v:=t.split_floats(",");var P:=Vector3(v[0],v[1],v[2]);var T:=Vector3(v[3],v[4],v[5]);c.look_at_from_position(P,T);e.focus=T
		for f in int(a.get("f","9")):await get_tree().process_frame
		get_viewport().get_texture().get_image().save_png("%s_%d.png"%[a.out,n]);n+=1
	get_tree().quit()
