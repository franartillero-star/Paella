class_name Roll extends RefCounted
## Combate en red con marcha atras (rollback). Cada movil calcula el combate entero; se envian solo los botones.
## Si el boton del rival llega tarde se supone que sigue igual; si la suposicion falla, se vuelve a ese cuadro y se rehace.
const MAXR:=9;const RING:=128
var me:=0;var on:=false;var f:=0;var D:=2;var L:=PackedInt32Array();var R:=PackedInt32Array();var ack:=0;var chk:=0;var st:=[];var used:=PackedInt32Array();var crit:=[];var cur:=0
var rf:=0;var rt:=0;var radv:=0.;var adv:=0.;var skip:=0;var stall:=0;var hs:={};var rh:={};var bad:=false;var fin:=false;var tx:=0;var bot=null
var S:={rb=0,max=0,re=0,st=0,sk=0,hc=0}
func _init(p:int,rtt:=60)->void:
	me=p;st.resize(RING);used.resize(RING);D=1+int(rtt>70)+int(rtt>130)+int(rtt>200)
	for i in D:L.append(0)
func step(F,i:int)->void: ## calcula el cuadro i con lo que se sepa
	cur=i;crit=crit.filter(func(c):return c[0]!=i);st[i%RING]=F.sim.save();var r:=R[i] if i<R.size() else(R[R.size()-1]&~(Sim.TA) if R.size() else 0);used[i%RING]=r;var l:=L[i]
	F.sim.step(l if me==0 else r,r if me==0 else l);F.events()
func frame(F)->bool: ## un paso del reloj; devuelve si se ha avanzado
	if not on:return false
	var k:=chk;var top:=mini(R.size(),f)
	while k<top and used[k%RING]==R[k]:k+=1
	if k<top: ## suposicion fallida: atras y a rehacer
		F.sim.s=(st[k%RING] as PackedInt32Array).duplicate();S.rb+=1;S.max=maxi(S.max,f-k);S.re+=f-k
		for i in range(k,f):step(F,i)
	chk=top;_confirma(F)
	if fin:_send();return false
	var ed:=(Time.get_ticks_msec()-rt)*.06;adv=f-(rf+minf(ed,6.)) if rt else 0.
	if f-R.size()>=MAXR:stall+=1;S.st+=1;_send();return false
	stall=0;skip-=1
	if skip<=0 and(adv-radv)*.5>1.4:skip=6;S.sk+=1;_send();return false ## voy por delante: espero un cuadro
	L.append(bot.think(F.sim,me) if bot else F.input_for(me));step(F,f);f+=1;_send();return true
func _confirma(F)->void:
	for c in crit:
		if c[0]<chk:F.on_ev(c[1]);c[0]=1<<30
	crit=crit.filter(func(c):return c[0]!=1<<30)
	var h:=(chk/60)*60
	if h>0 and h<f and not hs.has(h) and f-h<RING:hs[h]=hash(st[h%RING])&0x7fffffff
	for q in rh.keys():
		if hs.has(q):
			S.hc+=1
			if hs[q]!=rh[q]:bad=true
			rh.erase(q)
	if f>0 and chk==f and F.sim.s[Sim.PH]==4:fin=true
	elif f>0 and F.sim.s[Sim.PH]==4 and chk>0 and st[(chk-1)%RING][Sim.PH]==4:fin=true
func _send()->void:
	var l=Net.link()
	if l==null:return
	var a:=ack;var n:=mini(L.size()-a,60);var b:=PackedByteArray();b.resize(24+n*2);b.encode_u32(0,f);b.encode_float(4,adv);b.encode_u32(8,R.size());b.encode_u32(12,a);b[16]=n;b[17]=int(fin)
	var h:=0;for q in hs:h=maxi(h,q)
	b.encode_u16(18,h/60);b.encode_u32(20,hs.get(h,0))
	for i in n:b.encode_u16(24+i*2,L[a+i])
	Net._to(l,Net._pk(Net.ROL,b));tx+=1
func rx(b:PackedByteArray)->void:
	if b.size()<24 or b.size()!=24+b[16]*2:return
	var g:=b.decode_u32(0)
	if g>=rf:rf=g;rt=Time.get_ticks_msec();radv=clampf(b.decode_float(4),-60.,60.)
	ack=clampi(maxi(ack,b.decode_u32(8)),0,L.size());var a:=b.decode_u32(12)
	if a<=R.size():
		for i in b[16]:
			if a+i==R.size() and R.size()<200000:R.append(b.decode_u16(24+i*2)&0x1fff)
	var h:=b.decode_u16(18)*60
	if h>0 and not rh.has(h):
		if not hs.has(h):rh[h]=b.decode_u32(20)
		else:
			S.hc+=1
			if hs[h]!=b.decode_u32(20):bad=true
func late()->void:_send() ## sigue avisando mientras el otro termina
