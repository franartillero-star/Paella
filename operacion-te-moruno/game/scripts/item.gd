class_name Item extends Node2D
## Comida, dinero y armas en el suelo.
var n:="";var st;var u:=0;var t:=0.;var s:Sprite2D;var z:=60.;var vz:=320.;var gone_:=false
func _init(st_,k:String,p:Vector2,uses:=0)->void:
	st=st_;n=k;u=uses;position=p;s=Sheet.spr(k,1. if Data.WP.has(k) else .9);add_child(s)
	if Data.WP.has(k):s.offset=-Sheet.ob(k).region.size*.5;if u<=0:u=int(Data.WP[k].u)
func wpn()->bool: return Data.WP.has(n)
var oid:=0
func _process(dt:float)->void:
	if st.cl:return
	t+=dt;if z>0. or vz>0.:vz-=1300.*dt;z=maxf(0.,z+vz*dt);if z<=0.:vz=-vz*.4 if vz<-160. else 0.
	s.position.y=-z-(8.+4.*sin(t*4.) if not wpn() else 14.);if t>18. and not wpn():s.modulate.a=1. if int(t*8.)%2==0 else .3
	if t>23. and not wpn() or absf(position.x-st.cam.x)>2200.:queue_free();return
	if not wpn() and z<=0. and t>.4:
		for f in st.team(0):
			if f.alive() and f.z<40. and absf(f.position.x-position.x)<52. and absf(f.position.y-position.y)<40. and(f.lead or(Data.IT[n].has("hp") and f.hp<f.mhp*.7)):take(f);return
func take(f)->void:
	if gone_:return
	gone_=true
	if wpn():
		f.drop_wp(false);f.give(n,u);Snd.sfx("grab",position.x);if f.lead:st.fx.txt(f.head(),Data.WP[n].n.to_upper(),Color(1,.9,.4));if randf()<.5:st.bark(f,"weapon")
	else:
		var d:Dictionary=Data.IT[n];f.hp=minf(f.mhp,f.hp+float(d.get("hp",0.)));f.en=minf(100.,f.en+float(d.get("en",0.)));if d.has("pts"):st.add_score(int(d.pts))
		if d.has("life"):st.lives+=1;Snd.ui("life")
		Snd.sfx("eat" if d.has("hp") else "star",position.x);st.fx.txt(f.head(),d.n.to_upper()+"!",Color(.6,1,.6));if randf()<.22 and d.has("hp"):st.bark(f,"food")
	queue_free()
