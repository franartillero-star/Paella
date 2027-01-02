extends SceneTree
func _init()->void:
	var d:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("/opt/w/anims.json"));var lib:=AnimationLibrary.new();var meta:={}
	for n in d.clips:
		var c:Dictionary=d.clips[n];var a:=Animation.new();var N:=int(c.n);var fps:=float(d.fps);a.length=maxf((N-1)/fps,.05);a.loop_mode=Animation.LOOP_LINEAR if c.loop else Animation.LOOP_NONE
		var t:=a.add_track(Animation.TYPE_POSITION_3D);a.track_set_path(t,"Skeleton3D:hips");var step:=1
		for i in range(0,N,step):a.position_track_insert_key(t,i/fps,Vector3(c.hips[i*3],c.hips[i*3+1],c.hips[i*3+2]))
		for b in c.tr:
			var q:Array=c.tr[b];t=a.add_track(Animation.TYPE_ROTATION_3D);a.track_set_path(t,"Skeleton3D:"+b)
			if q.size()==4:a.rotation_track_insert_key(t,0.,Quaternion(q[0],q[1],q[2],q[3]).normalized())
			else:
				for i in N:a.rotation_track_insert_key(t,i/fps,Quaternion(q[i*4],q[i*4+1],q[i*4+2],q[i*4+3]).normalized())
		a.optimize(.002,.004,5);lib.add_animation(n,a);var p:=PackedVector2Array()
		for i in N:p.append(Vector2(c.path[i*2],c.path[i*2+1]))
		meta[n]=p
	lib.set_meta("path",meta);print(ResourceSaver.save(lib,"res://anim/lib.res",ResourceSaver.FLAG_COMPRESS));quit()
