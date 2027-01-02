class_name Pose extends SkeletonModifier3D
## Capa procedural sobre la captura de movimiento: mirada, inercia, impactos y IK de brazos y piernas.
var sk:Skeleton3D;var B:={};var look:=Vector3.ZERO;var look_w:=0.;var _lw:=0.;var _ld:=Vector3.FORWARD
var imp:=Vector3.ZERO;var impv:=Vector3.ZERO;var lean:=Vector3.ZERO;var ik:={}   # ik: hueso final -> [objetivo mundo, peso]
var jaw:=0.;var feet:=true;var _off:=0.
const CH:={"handL":["armL","foreL","handL"],"handR":["armR","foreR","handR"],"footL":["thighL","shinL","footL"],"footR":["thighR","shinR","footR"]}
func init(s:Skeleton3D)->void:
	sk=s
	for i in s.get_bone_count():B[s.get_bone_name(i)]=i
func hit(dir:Vector3,k:float)->void: impv+=dir*k
func _gpos(b:int)->Vector3: return sk.get_bone_global_pose(b).origin
func _rot(b:int,q:Quaternion)->void: # giro en espacio del esqueleto alrededor del hueso
	var p:=sk.get_bone_parent(b);var pq:=sk.get_bone_global_pose(p).basis.get_rotation_quaternion() if p>=0 else Quaternion.IDENTITY
	sk.set_bone_pose_rotation(b,(pq.inverse()*q*pq*sk.get_bone_pose_rotation(b)).normalized())
func _process_modification_with_delta(dt:float)->void:
	if sk==null or dt<=0.:return
	dt=minf(dt,.05)
	impv+=(-imp*190.-impv*15.)*dt;imp+=impv*dt;imp=imp.limit_length(.9)
	if lean.length_squared()>.0004:_rot(B.hips,Quaternion(Vector3.RIGHT,lean.z)*Quaternion(Vector3.BACK,-lean.x))
	if imp.length_squared()>.0002:
		for a in[["spine",.35],["chest",.45],["neck",.4],["head",.6]]:_rot(B[a[0]],Quaternion(Vector3.RIGHT,imp.z*a[1])*Quaternion(Vector3.BACK,-imp.x*a[1])*Quaternion(Vector3.UP,imp.y*a[1]))
	_lw=lerpf(_lw,look_w,1.-exp(-7.*dt))
	if _lw>.02:
		var h:=sk.get_bone_global_pose(B.head);var t:=sk.global_transform.affine_inverse()*look;var d:=(t-h.origin).normalized();_ld=_ld.lerp(d,1.-exp(-9.*dt)).normalized()
		var cb:=sk.get_bone_global_pose(B.chest).basis.orthonormalized();var l:=cb.inverse()*_ld;var y:=clampf(atan2(l.x,l.z),-1.15,1.15);var x:=clampf(-asin(clampf(l.y,-1,1)),-.5,.45)
		var g:=Basis(cb*Basis(Vector3.UP,y)*Basis(Vector3.RIGHT,x)).get_rotation_quaternion();var cur:=h.basis.get_rotation_quaternion();var dq:=(g*cur.inverse()).normalized()
		_rot(B.neck,Quaternion.IDENTITY.slerp(dq,_lw*.4));cur=sk.get_bone_global_pose(B.head).basis.get_rotation_quaternion();_rot(B.head,Quaternion.IDENTITY.slerp((g*cur.inverse()).normalized(),_lw*.75))
	if jaw>.01:_rot(B.jaw,Quaternion(sk.get_bone_global_pose(B.head).basis.x.normalized(),jaw*.35))
	for k in ik:
		var a:Array=ik[k]
		if a[1]>.01:_ik(k,sk.global_transform.affine_inverse()*(a[0] as Vector3),a[1])
	if feet: # los pies nunca atraviesan el suelo
		var lo:=9.
		for f in["toeL","toeR"]:lo=minf(lo,_gpos(B[f]).y)
		var need:=maxf(0.,.012-lo);_off=lerpf(_off,need,1.-exp(-25.*dt))
		if _off>.002:sk.set_bone_pose_position(B.hips,sk.get_bone_pose_position(B.hips)+Vector3(0,_off,0))
func _ik(k:String,t:Vector3,w:float)->void:
	var c:Array=CH[k];var a:int=B[c[0]];var b:int=B[c[1]];var e:int=B[c[2]];var pa:=_gpos(a);var pb:=_gpos(b);var pe:=_gpos(e);t=pe.lerp(t,w)
	var l1:=pa.distance_to(pb);var l2:=pb.distance_to(pe);var d:=clampf(pa.distance_to(t),absf(l1-l2)+.01,l1+l2-.004);var er:=sk.get_bone_global_pose(e).basis.get_rotation_quaternion()
	var ax:=(pb-pa).cross(pe-pb);ax=ax.normalized() if ax.length()>.0001 else Vector3.RIGHT
	var cur:=(pa-pb).angle_to(pe-pb);var want:=acos(clampf((l1*l1+l2*l2-d*d)/(2.*l1*l2),-1.,1.));_rot(b,Quaternion(ax,cur-want))
	pe=_gpos(e);var u:=(pe-pa).normalized();var v:=(t-pa).normalized()
	if u.dot(v)>-.99:_rot(a,Quaternion(u,v))
	var now:=sk.get_bone_global_pose(e).basis.get_rotation_quaternion();_rot(e,(er*now.inverse()).normalized())
