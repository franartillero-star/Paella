class_name Proj extends Node2D
## Proyectiles directos, parabolicos y objetos que caen del cielo.
var f:Fighter;var m:={};var st;var tm:=0;var z:=150.;var vx:=0.;var vy:=0.;var vz:=0.;var s:Sprite2D;var sh:=Sprite2D.new();var life:=2.2;var kind:="";var spin:=0.;var mode:="";var hits:={};var team:=1;var pow_:=1.
func _init(st_,f_:Fighter,k:String,q:Dictionary)->void:
	st=st_;f=f_;kind=k;m=q;team=f.team if f else 1;pow_=float(f.d.pw) if f else 1.;s=Sheet.spr(k,1.);add_child(sh);add_child(s);sh.texture=s.texture;sh.centered=true;sh.modulate=Color(0,0,.05,.35);sh.scale=Vector2(.8,.22);sh.z_index=-1;m["arc"]=true
	spin=float(m.get("spin",0.));vx=float(m.get("v",0.))*(f.face if f else 1);vy=float(m.get("vy",0.));if m.get("low",false):z=34.
	if f:position=f.position+Vector2(f.face*70,1)
	if not m.has("wpn") and k!="pesa" and f:s.scale.x=f.face
func _process(dt:float)->void:
	dt=minf(dt,.05);life-=dt;position+=Vector2(vx,vy)*dt
	if mode!="":vz-=1500.*dt;z+=vz*dt
	s.position.y=-z;s.rotation+=spin*dt*signf(vx if vx!=0. else 1.)
	if mode=="lob" or mode=="rain":
		if z<=0.:_boom()
		return
	for o:Fighter in st.fighters.duplicate():
		if o.team==team or hits.has(o) or not o.alive() or o.state in["down","ko","dead","cine"]:continue
		if absf(o.position.x-position.x)<52. and absf(o.position.y-position.y)<40. and absf(o.z+(150. if not m.get("low",false) else 30.)-z)<(120. if not m.get("low",false) else 60.):
			hits[o]=1;var dir:=1 if vx>0. else -1;var r:=0
			if is_instance_valid(f):var fa:=f.face;f.face=dir;var q:=m.duplicate();q.erase("arc");r=1 if f.hit(o,q,o.mid()) else 0;f.face=fa;f.hs=0.
			else:r=o.hurt(null,m,float(m.d)*pow_,dir)
			if r==0:continue
			if m.get("cloud",false):st.fx.puff("nube",o.mid(),1.4);o.slow=2.5
			if m.get("pull",false) and is_instance_valid(f) and o.alive():var tw:=create_tween();tw.tween_property(o,"position",f.position+Vector2(f.face*110,1),.3);st.fx.txt(o.head(),"¡PICÓ!",Color(1,.9,.3))
			_end();return
	if team==0:
		for p in st.props.duplicate():
			if is_instance_valid(p) and absf(p.position.x-position.x)<70. and absf(p.position.y-position.y)<50.:p.hurt(f,30.);_end();return
	if life<=0. or absf(position.x-st.cam.x)>1150.:queue_free()
func _boom()->void:
	Snd.sfx("break" if kind!="atun" else "splash",position.x,-3.);st.fx.hit(position+Vector2(0,-30),1.1,1);st.fx.dust(position,1.);st.fx.burst(position+Vector2(0,-20),"metal" if kind=="tetera" else "madera",5);var r:=float(m.get("rad",105.))
	for o:Fighter in st.fighters.duplicate():
		if o.team!=team and o.alive() and o.z<130. and absf(o.position.x-position.x)<r and absf(o.position.y-position.y)<r*.5:
			var dir:=1 if o.position.x>position.x else -1;o.hurt(f if is_instance_valid(f) else null,{d=m.d,k="k",f=200.,unb=true},float(m.d)*pow_,dir)
	queue_free()
func _end()->void:
	st.fx.burst(position+Vector2(0,-z),"papel" if kind=="factura" else("metal" if kind in["llave","pesa","tetera","anzuelo","tubo"] else "madera"),4)
	if m.has("wpn") and randf()<.5:st.spawn_item(kind,position,2)
	queue_free()
