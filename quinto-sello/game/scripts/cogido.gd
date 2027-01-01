class_name Cogido extends Ent
## Cosas sueltas por el suelo: canas, duros, nervio, petardos
var k:=0;var cog:=false;var nid:=0
func _init(kind:="",q:=Vector2.ZERO,i:=0)->void:t=kind;p=q;nid=i;tej=M.nivel(q);vz=2.4;hw=4;hh=5;v=Vector2.from_angle(randf()*TAU)*.7
func upd()->void:
	k+=1;z+=vz;vz-=.2
	if z<=0.:z=0.;vz=-vz*.45 if vz<-.8 else 0.;v*=.6
	else:mueve(v,AND|NADA)
	if k>720:fin=true;return
	var J:=M.yo
	if J==null or k<16 or cog or J.caido() or absf(J.tej-tej)>26.:return
	var L:=J.p.distance_to(p);if L<42. and J.eq("anillo")==6:p+=(J.p-p).normalized()*2.6
	if L<14.:cog=true;fin=true;M.recoge(t,nid)
func dib(e:Lapiz)->void:
	if k>600 and k%8<4:return
	e.sombra(p,4.,.35);e.obj({cana="i_cana2",duro="i_duro0",billete="i_billete",nervio="i_nervio",pet="i_petardos",mun="i_corcho"}.get(t,"i_duro0"),p,6.+z+sin(k*.09)*1.2,k*.07);e.mota(Lapiz.v3(p,9.+z)+Lapiz.v3(Vector2.from_angle(k*.05)*5.,3.*sin(k*.11)),2.6*absf(sin(k*.07)),Color(1,.97,.8),3)
