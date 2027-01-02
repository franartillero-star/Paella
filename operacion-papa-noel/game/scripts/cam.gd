class_name Cam extends Camera3D
## Camara de seguimiento: encuadra el combate, esquiva paredes, tiembla y hace cinematicas.
var stage;var yaw:=0.;var uyaw:=0.;var ut:=0.;var dist:=6.6;var pit:=.27;var foc:=Vector3.ZERO;var tr:=0.;var ph:=0.;var cine:=false;var cp:=Vector3.ZERO;var ct:=Vector3.ZERO;var orbit:=0.;var oc:=Vector3.ZERO;var od:=5.;var ot:=0.;var kick:=0.;var cinef:=52.
func _ready()->void: fov=52;near=.12;far=420;cull_mask=3;physics_interpolation_mode=Node.PHYSICS_INTERPOLATION_MODE_OFF
func add_shake(k:float)->void: tr=minf(1.,tr+k*float(G.cfg.shake))
func drag(d:Vector2)->void: uyaw-=d.x*.005;ut=2.5
func right()->Vector3: return Vector3(cos(yaw+uyaw),0,-sin(yaw+uyaw))
func fwd()->Vector3: return Vector3(-sin(yaw+uyaw),0,-cos(yaw+uyaw))
func focus_cine(c:Vector3,d:float,t:float)->void: cine=true;orbit=t;oc=c;od=d;ot=0.
func end_cine()->void: cine=false;orbit=0.
func shot(p:Vector3,t:Vector3,cut:=true,f:=46.)->void:
	cine=true;orbit=0.;cinef=f
	if cut:global_position=p;foc=t;fov=f
	cp=p;ct=t
func _process(dt:float)->void:
	if stage==null or stage.player==null or not is_instance_valid(stage.player):return
	var r:=dt/maxf(Engine.time_scale,.1);r=minf(r,.05);ph+=r
	var pos:Vector3;var tg:Vector3
	if cine:
		if orbit>0.:
			ot+=r;var a:=yaw+.4+ot*.55;pos=oc+Vector3(sin(a)*od,1.5+ot*.25,cos(a)*od);tg=oc+Vector3(0,1.,0);global_position=global_position.lerp(pos,1.-exp(-5.*r));foc=foc.lerp(tg,1.-exp(-7.*r));fov=lerpf(fov,46.,1.-exp(-4.*r))
			if ot>orbit+.6:end_cine()
		else:global_position=global_position.lerp(cp,1.-exp(-1.6*r));foc=foc.lerp(ct,1.-exp(-2.2*r));fov=lerpf(fov,cinef,1.-exp(-3.*r))
	else:
		var p:Vector3=stage.player.global_position;ut-=r
		if ut<=0.:uyaw=lerpf(uyaw,0.,1.-exp(-1.6*r))
		uyaw=clampf(uyaw,-2.4,2.4);var c:=p+Vector3(stage.player.velocity.x,0,stage.player.velocity.z)*.22;var spread:=0.
		if stage.combat:
			var n:=0;var s:=Vector3.ZERO
			for e:Fighter in stage.fighters:
				if e.team==1 and e.alive() and e.global_position.distance_to(p)<8.5:s+=e.global_position;n+=1;spread=maxf(spread,e.global_position.distance_to(p))
			if n>0:c=c.lerp(s/n,.33)
		else:c+=Vector3(1.4,0,0)
		if G.cfg.get("lefty_cam",false):pass
		var want_d:=6.3+clampf(spread-3.,0.,5.)*.42+(1.2 if stage.boss and is_instance_valid(stage.boss) else 0.);dist=lerpf(dist,want_d,1.-exp(-1.8*r));yaw=-.30
		var y:=yaw+uyaw;tg=c+Vector3(0,1.15,0);var d:=Vector3(sin(y)*cos(pit),sin(pit),cos(y)*cos(pit));pos=tg+d*dist
		var lim:float=stage.W+1.05
		if absf(y)<1.2 and pos.z>lim+1.2:var k:=(lim+1.2-tg.z)/(pos.z-tg.z);pos=tg+d*dist*maxf(k,.55);pos.y+=dist*(1.-maxf(k,.55))*.42
		var sp:=stage.get_world_3d().direct_space_state as PhysicsDirectSpaceState3D;var k0:=1.;var best:=0. # si algo tapa, sube la camara antes que acercarla
		for p2:float in[pit,.42,.60,.85]:
			var d2:=Vector3(sin(y)*cos(p2),sin(p2),cos(y)*cos(p2));var ps:=pos if p2==pit else tg+d2*dist;var h:=sp.intersect_ray(PhysicsRayQueryParameters3D.create(tg,ps,1));var fr:=1. if h.is_empty() else(h.position as Vector3).distance_to(tg)/tg.distance_to(ps)
			if fr>best+.04:best=fr;k0=fr;pos=ps if fr>=1. else tg.lerp(ps,fr*.92)
			if fr>=1.:break
		if pos.distance_to(tg)<3.6:pos=tg+(pos-tg).normalized()*3.6
		pos.y=maxf(pos.y,.6);foc=foc.lerp(tg,1.-exp(-7.*r));global_position=global_position.lerp(pos,1.-exp(-6.*r));fov=lerpf(fov,52.,1.-exp(-4.*r))
	if global_position.distance_to(foc)>.05:look_at(foc,Vector3.UP)
	tr=maxf(0.,tr-r*1.9);var s2:=tr*tr;rotate_object_local(Vector3.RIGHT,sin(ph*47.)*.035*s2);rotate_object_local(Vector3.UP,sin(ph*39.+1.)*.035*s2);rotate_object_local(Vector3.BACK,sin(ph*31.+2.)*.045*s2)
