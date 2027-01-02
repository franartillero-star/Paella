class_name Demo extends Control
## Muestra animada del amigo elegido repitiendo sus golpes.
var s:=Sprite2D.new();var sh:={};var L:=[];var i:=0;var t:=0.;var a:="idle"
func _ready()->void: s.region_enabled=true;s.centered=false;s.scale=Vector2(1.25,1.25);add_child(s);z_index=1
func show_id(id:String)->void: sh=Sheet.get_c(id);s.texture=sh.tex;L=["idle"]+Data.CH[id].combo.map(func(c):return Data.MV[c].a)+[Data.MV[Data.CH[id].strong].a,"idle",Data.MV[Data.CH[id].dash].a,"win"];i=0;a=L[0];t=0.
func _process(dt:float)->void:
	if sh.is_empty():return
	var A:Dictionary=sh.a[a];t+=dt*float(A.fps);if t>=A.f.size():t=0.;i=(i+1)%L.size();a=L[i];A=sh.a[a]
	var f:Array=A.f[mini(int(t),A.f.size()-1)];s.region_rect=Rect2(f[0],f[1],f[2],f[3]);s.offset=Vector2(f[4],f[5])
