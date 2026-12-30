class_name Prop extends Node2D
## Mobiliario urbano que se rompe y suelta comida, armas o puntos.
const K:={"caja":[26.,"madera","crate"],"barril":[34.,"madera","crate"],"bidon":[30.,"metal","metal"],"tiesto":[14.,"barro","break"],"basura":[26.,"metal","metal"],"mesita":[20.,"madera","crate"],"vending":[70.,"metal","metal"],"pila":[24.,"papel","crate"]}
var kind:="";var hp:=20.;var st;var drop:="";var s:Sprite2D;var sh:Sprite2D;var q:=0.;var idx:=0
func _init(st_,k:String,p:Vector2,dr:String)->void:
	st=st_;kind=k;position=p;drop=dr;hp=K[k][0];s=Sheet.spr(k,1.);sh=Sheet.spr(k,1.);sh.modulate=Color(.05,.02,.1,.38);sh.z_index=-1;var S:Vector2=st.info.sh;sh.transform=Transform2D(Vector2.RIGHT,Vector2(-S.x,-S.y),Vector2.ZERO);add_child(sh);add_child(s);var c:Color=st.info.tint;s.modulate=Color(c.r,c.g,c.b)
func _process(dt:float)->void: q=maxf(0.,q-dt*5.);s.rotation=sin(q*22.)*q*.10
func hurt(f,dm:float)->void:
	if hp<=0.:return
	hp-=dm;q=1.;if Net.on:Net.ev(["prh",idx])
	var at:=position+Vector2(0,-70);st.fx.hit(at,.9,1);Snd.sfx("wood" if K[kind][1]!="metal" else "metal",position.x,-4.)
	if hp<=0.:
		if Net.on:Net.rev(["prd",idx])
		Snd.sfx(K[kind][2],position.x);st.fx.burst(at,K[kind][1],10);st.fx.dust(position,1.2);st.props.erase(self);if is_instance_valid(f) and f.team==0:st.add_score(50)
		if kind=="bidon": ## explosivo
			st.shake(16.);Snd.sfx("quake",position.x);st.fx.puff("fuego",position+Vector2(0,-60),2.4);st.fx.wave(position,1.5)
			for o in st.fighters.duplicate():
				if o.alive() and o.position.distance_to(position)<250.:o.hurt(null,{d=24.,k="u",f=300.,unb=true},24.,1 if o.position.x>position.x else -1)
		if drop!="":st.spawn_item(drop,position)
		if kind=="vending":st.spawn_item("lata",position+Vector2(60,10));st.spawn_item("te",position+Vector2(-50,14))
		queue_free()
