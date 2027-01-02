class_name Balloon extends Node2D
## Bocadillo de comic sobre un personaje.
var f:Fighter;var st;var t:=2.;var l:=Label.new();var w:=0.;var h:=0.
func _init(s,x:Fighter,tx:String,d:float)->void:
	st=s;f=x;t=d+tx.length()*.022;var ls:=LabelSettings.new();ls.font=G.font("o");ls.font_size=27;ls.font_color=Color(.07,.04,.10);l.label_settings=ls;l.text=tx;l.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART;l.horizontal_alignment=HORIZONTAL_ALIGNMENT_CENTER
	var sz:=G.font("o").get_multiline_string_size(tx,HORIZONTAL_ALIGNMENT_CENTER,340,27);w=minf(sz.x,340)+34.;h=sz.y+24.;l.custom_minimum_size=Vector2(w-26.,0);l.size=Vector2(w-26.,h);l.position=Vector2(-w*.5+13.,-h-22.+8.);add_child(l);scale=Vector2.ONE*.2;create_tween().tween_property(self,"scale",Vector2.ONE,.14).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
func _draw()->void:
	var r:=Rect2(-w*.5,-h-22,w,h);var ink:=Color(.05,.03,.08);var pa:=Color(1,.99,.94) if f==null or not is_instance_valid(f) or f.team==0 else Color(1,.93,.80);draw_rect(r.grow(5),ink);draw_colored_polygon([Vector2(-20,-26),Vector2(24,-26),Vector2(-6,8)],ink);draw_rect(r,pa);draw_colored_polygon([Vector2(-12,-24),Vector2(15,-24),Vector2(-4,0)],pa)
func _process(dt:float)->void:
	t-=dt
	if not is_instance_valid(f) or t<=0.:queue_free();return
	position=f.head()+Vector2(16,-6);position.x=clampf(position.x,st.cam.x-st.hw+w*.5+10,st.cam.x+st.hw-w*.5-10);position.y=maxf(position.y,1080.-get_viewport_rect().size.y/st.Z+h+110.)
