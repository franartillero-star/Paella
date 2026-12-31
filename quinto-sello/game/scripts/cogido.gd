class_name Cogido extends Ent
## Cosas sueltas por el suelo: canas, duros, nervio, petardos
var k:=0;var cog:=false;var nid:=0
func _init(kind:="",q:=Vector2.ZERO,i:=0)->void:t=kind;p=q;nid=i;vz=2.4;hw=4;hh=5;v=Vector2.from_angle(randf()*TAU)*.7
func upd()->void:
	k+=1;z+=vz;vz-=.2
	if z<=0.:z=0.;vz=-vz*.45 if vz<-.8 else 0.;v*=.6
	else:mueve(v,AND|NADA)
	if k>720:fin=true;return
	var J:=M.yo
	if J==null or k<16 or cog or J.caido():return
	var L:=J.p.distance_to(p);if L<42. and J.eq("anillo")==6:p+=(J.p-p).normalized()*2.6
	if L<14.:cog=true;fin=true;M.recoge(t,nid)
func dib(c:CanvasItem)->void:
	if k>600 and k%8<4:return
	cosa(c,{cana="cana2",duro="duro%d"%(int(k/7.)%4),billete="billete",nervio="nervio",pet="petardos"}.get(t,"duro0"),p+Vector2(0,-7-z))
