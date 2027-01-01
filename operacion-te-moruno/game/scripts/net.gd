extends Node
## Juego en linea sin servidor propio. El movil que crea la sala lleva el combate y manda fotos del estado 30 veces por segundo;
## los demas mandan sus controles y dibujan lo recibido. Conexion directa UDP (red local, IPv6 o IPv4 con apertura de NAT por STUN).
signal changed
signal started
signal closed(why:String)
signal over_(e:Array)
const VER:=1;const PORT:=47771;const MAXP:=5;const ABC:="ABCDEFGHJKMNPQRSTUVWXYZ23456789"
const STN:=["free","atk","hit","air","down","getup","held","dead","ko","stun","cine","throw","hold","block","dodge","jump","land","win","pick","cast"]
const ACT:=["atk","str","jump","dodge","grab","spec","team"]
const STUN:=[["stun.l.google.com",19302],["stun.cloudflare.com",3478]]
enum{PING=1,PONG,REL,ACK,SNAP,EVT,INP,VOZ,BYE}
class Link:
	var so:PacketPeerUDP=null;var xs:=[];var ps:=false;var bt:=0;var pi:="";var pid:=0;var ip:="";var port:=0;var ok:=false;var cand:={};var born:=0;var seen:=0;var png:=0;var rtt:=80.
	var out:=[];var sq:=0;var rq:=0;var oo:={};var buf:=PackedByteArray()
	var m:=Vector2.ZERO;var b:=[];var bl:=false;var seq:=0;var press:=0;var ready:=false;var inp_t:=0
var role:="";var code:="";var pid:=0;var playing:=false;var on:=false;var players:=[];var seats:=[];var mics:={}
var sock:PacketPeerUDP=null;var links:={};var sig:Sig=null;var key:=PackedByteArray();var room:=0;var stage=null;var t_join:=0;var pub:={};var stq:=[];var st_t:=0;var lan_t:=0;var sg_t:=0;var status:="";var pend:=[];var ph:=1;var dif:=1
var evs:=[];var snaps:=[];var evq:=[];var tick_t:=0.;var oidn:=0;var off:=-1e18;var jit:=10.;var lastarr:=0.;var hist:={};var pp:=Vector2.ZERO;var ppo:=false;var iseq:=0;var prs:=[];var prn:=0;var _an:={};var _ids:=[];var _wps:=[];var _obs:=[];var pups:={};var walk_t:=0.;var props_:={}
var lagq:=[];var lag:=0;var loss:=0.;var stat:={tx=0,rx=0,sn=0,big=0,corr=0.,lost=0} ## medidas para las pruebas
func _ready()->void:
	process_mode=Node.PROCESS_MODE_ALWAYS;process_priority=60;lag=int(G.test.get("lag","0"));loss=float(G.test.get("loss","0"))
func now()->int: return Time.get_ticks_msec()
func heroes()->Array: return seats.map(func(p):return p.hero)
func mine()->Dictionary:
	for p in players:if p.pid==pid:return p
	return {}
# ================================================================ sala
func _open(c:String)->bool:
	leave("",true);code=c;pid=(randi()&0x7fffffff)|1;var h:=("te-moruno:"+c).sha256_buffer()
	for i in 6000:
		var x:=HashingContext.new();x.start(HashingContext.HASH_SHA256);x.update(h);h=x.finish()
	key=h;room=(h.hex_encode()+"sala").sha256_buffer().decode_u32(0);sock=PacketPeerUDP.new();var ok_:=false
	for i in 9:
		if sock.bind(PORT+i if i<8 else 0,"*",262144)==OK:ok_=true;break
	if not ok_:sock=null;return false
	sock.set_broadcast_enabled(true);sig=Sig.new();add_child(sig);sig.msg.connect(_sig);sig.start((h.hex_encode()+"tema").sha256_text().left(24),key)
	for s in(STUN if not G.test.has("stun") else[[G.test.stun,3478],[G.test.stun,3479]]):if not G.test.has("sig") or G.test.has("stun"):stq.append({h=s[0],p=s[1],id=IP.resolve_hostname_queue_item(s[0],IP.TYPE_IPV4),ip="",tx=Crypto.new().generate_random_bytes(12)})
	t_join=now();return true
func host()->bool:
	var c:="";for i in 6:c+=ABC[randi()%ABC.length()]
	if G.test.has("code"):c=G.test.code
	if not _open(c):return false
	role="host";players=[{pid=pid,hero=G.hero}];ph=clampi(G.phase,1,10);dif=int(G.cfg.diff);status="Sala abierta";changed.emit();return true
func join(c:String)->bool:
	c=clean(c)
	if c.length()!=6 or not _open(c):return false
	role="cl";status="Buscando la sala…";changed.emit();return true
static func clean(c:String)->String:
	var o:="";for x in c.to_upper():if ABC.contains(x):o+=x
	return o
func leave(why:="",quiet:=false)->void: ## salir o quedarse sin sala
	if role=="":return
	for l in links.values():
		if l.ok:for i in 3:_to(l,_pk(BYE))
		_xs(l)
	_flush_lag();role="";playing=false;on=false;players=[];seats=[];links={};mics={};stage=null;pend=[];stq=[];pub={};snaps=[];evq=[];evs=[]
	if sig:sig.stop();sig.queue_free();sig=null
	if sock:sock.close();sock=null
	Voz.stop();lagq=[]
	if not quiet:closed.emit(why)
func _cands()->Array:
	var o:=[]
	for a in IP.get_local_addresses():
		if a.contains(":"):
			if (a.begins_with("2") or a.begins_with("3")) and o.size()<8:o.append([a,sock.get_local_port()])
		elif not a.begins_with("127.") and not a.begins_with("169.254."):o.append([a,sock.get_local_port()])
	for k in pub:o.append([k.get_slice("|",0),int(k.get_slice("|",1))])
	return o
func _sig(d:Dictionary)->void: ## mensajes del punto de encuentro
	if role=="" or int(d.get("p",0))==pid or not d.get("c") is Array:return
	var p:=int(d.p);var t:=String(d.get("t",""))
	if role=="host" and t=="j":
		var l:=_link(p);if l==null:return
		_addc(l,d.c);l.ps=bool(d.get("s",false));sig.send({t="h",p=pid,to=p,c=_cands(),s=sym()})
	elif role=="cl" and t=="h" and int(d.get("to",0))==pid:
		var l:=_link(p);if l==null:return
		l.ps=bool(d.get("s",false));_addc(l,d.c);if not l.ok:status="Sala encontrada. Conectando…";changed.emit()
func _addc(l:Link,c:Array)->void:
	for q in c.slice(0,12):
		if q is Array and q.size()==2 and String(q[0]).is_valid_ip_address() and int(q[1])>1023 and int(q[1])<65536:l.cand[String(q[0])+"|"+str(int(q[1]))]=1;if String(q[0]).count(".")==3 and not _priv(String(q[0])):l.pi=String(q[0])
func _priv(a:String)->bool: return a.begins_with("10.") or a.begins_with("192.168.") or a.begins_with("172.") and int(a.get_slice(".",1)) in range(16,32) or a.begins_with("100.") and int(a.get_slice(".",1)) in range(64,128)
func sym()->bool: ## nuestra red cambia de puerto con cada destino (pasa con datos moviles)
	var a:={};for k in pub:a[k.get_slice("|",0)]=int(a.get(k.get_slice("|",0),0))+1
	return a.values().any(func(n):return n>1)
func _xs(l:Link)->void:
	for x in l.xs:if x!=l.so:x.close()
	l.xs=[]
func _brute(l:Link,n:int)->void: ## uno abre muchas puertas y el otro llama a muchas: basta con que una coincida
	if n-l.born<1800 or l.pi=="" or sym()==l.ps:return
	if sym():
		if l.xs.is_empty():
			for i in 170:var u:=PacketPeerUDP.new();if u.bind(0,"0.0.0.0")==OK:l.xs.append(u)
			l.bt=0
		if n-l.bt>3000:
			l.bt=n;for c in l.cand:if c.begins_with(l.pi+"|"):for x in l.xs:_tx(l.pi,int(c.get_slice("|",1)),_pk(PING,_u32(n)),x)
	elif n-l.bt>100:l.bt=n;for i in 28:_tx(l.pi,randi_range(1024,65535),_pk(PING,_u32(n)))
func _link(p:int)->Link:
	if links.has(p):return links[p]
	if role=="host" and links.size()>=10 or role=="cl" and links.size()>=1:return null
	var l:=Link.new();l.pid=p;l.born=now();l.seen=now();links[p]=l;return l
# ================================================================ paquetes
func _pk(t:int,b:=PackedByteArray())->PackedByteArray:
	var h:=PackedByteArray();h.resize(11);h[0]=84;h[1]=77;h[2]=t;h.encode_u32(3,room);h.encode_u32(7,pid);return h+b
func _tx(ip:String,port:int,b:PackedByteArray,so:PacketPeerUDP=null)->void:
	if sock==null:return
	if so==null:so=sock
	stat.tx+=b.size()
	if lag>0 or loss>0.: ## red mala de mentira, para las pruebas
		if randf()<loss:stat.lost+=1;return
		lagq.append([now()+int(lag*randf_range(.7,1.3)),ip,port,b,so]);return
	so.set_dest_address(ip,port);so.put_packet(b)
func _flush_lag()->void:
	for q in lagq:q[4].set_dest_address(q[1],q[2]);q[4].put_packet(q[3])
	lagq=[]
func _to(l:Link,b:PackedByteArray)->void: if l.ok:_tx(l.ip,l.port,b,l.so)
func _u32(v:int)->PackedByteArray: var b:=PackedByteArray();b.resize(4);b.encode_u32(0,v);return b
func _rsend(l:Link,a:Array)->void: ## mensaje que tiene que llegar, y en orden
	var b:=var_to_bytes(a);var i:=0
	while true:
		var c:=b.slice(i,i+1000);i+=1000;var h:=PackedByteArray();h.resize(5);h.encode_u32(0,l.sq);h[4]=1 if i<b.size() else 0;l.out.append([l.sq,_pk(REL,h+c),0,0]);l.sq+=1
		if i>=b.size():break
func rev(a:Array)->void: for l in links.values():if l.ok:_rsend(l,a)
func tell(a:Array)->void: rev(a)
func ev(a:Array)->void: if evs.size()<60:evs.append(a)
func _process(dt:float)->void:
	if role=="":return
	var n:=now()
	if lagq.size()>0:
		for q in lagq:if q[0]<=n:q[4].set_dest_address(q[1],q[2]);q[4].put_packet(q[3])
		lagq=lagq.filter(func(q):return q[0]>n)
	var k:=0
	while sock and sock.get_available_packet_count()>0 and k<400:
		k+=1;var p:=sock.get_packet();_rx(p,sock.get_packet_ip(),sock.get_packet_port(),sock)
	for l in links.values():
		for x in(l.xs if not l.ok else([l.so] if l.so and l.so!=sock else [])):
			while x.get_available_packet_count()>0 and k<800:k+=1;var p:PackedByteArray=x.get_packet();_rx(p,x.get_packet_ip(),x.get_packet_port(),x)
	if role=="" or sock==null:return
	_stun(n);_meet(n)
	for l in links.values():
		if l.ok:
			var w:=0
			for o in l.out:
				w+=1;if w>24:break
				if n-o[2]>maxf(110.,l.rtt*1.7):o[2]=n;o[3]+=1;_to(l,o[1])
			if n-l.png>400:l.png=n;_to(l,_pk(PING,_u32(n)))
			if n-l.seen>(15000 if playing else 10000):
				if role=="cl":leave("Se ha perdido la conexión con la sala.");return
				_gone(l.pid)
		else:
			_brute(l,n)
			if n-l.png>140:
				l.png=n;for c in l.cand:_tx(c.get_slice("|",0),int(c.get_slice("|",1)),_pk(PING,_u32(n)))
			if role=="host" and n-l.born>45000:_xs(l);links.erase(l.pid)
	if role=="host" and on and stage and is_instance_valid(stage):
		tick_t+=dt/maxf(Engine.time_scale,.05)
		if tick_t>=1./30.:tick_t=minf(tick_t-1./30.,.03);_snap()
	elif role=="cl" and playing and stage and is_instance_valid(stage):_input_out()
func _meet(n:int)->void: ## buscarse: servicio publico y, a la vez, red local
	if role!="cl" or links.values().any(func(l):return l.ok):return
	if n-lan_t>500:
		lan_t=n;var A:=["255.255.255.255"]
		for a in IP.get_local_addresses():if a.count(".")==3 and not a.begins_with("127."):A.append(a.substr(0,a.rfind(".")+1)+"255")
		if G.test.has("local"):A.append("127.0.0.1")
		if not G.test.has("nolan"):for a in A:for i in 3:_tx(a,PORT+i,_pk(PING,_u32(n)))
	if n-sg_t>2000 and sig.ready_n()>0 and (stq.size()==0 or pub.size()>0 and n-t_join>900 or n-t_join>2500):sg_t=n;sig.send({t="j",p=pid,c=_cands(),v=VER,s=sym()})
	if n-t_join>35000:leave("No encuentro la sala. Comprueba el código y que los dos tengáis internet. Si alguien va con datos móviles, prueba con wifi." if links.is_empty() else "He encontrado la sala, pero vuestras redes no dejan conectar directamente. Probad los dos con wifi, o uno compartiendo internet con el otro.")
func _stun(n:int)->void: ## preguntar cual es nuestra direccion vista desde fuera
	if n-st_t<700:return
	st_t=n
	for s in stq:
		if s.ip=="" and s.id>=0 and IP.get_resolve_item_status(s.id)==IP.RESOLVER_STATUS_DONE:s.ip=IP.get_resolve_item_address(s.id)
		if s.ip!="" and(pub.size()<stq.size() and n-t_join<12000 or n%15000<700):
			var b:=PackedByteArray([0,1,0,0,0x21,0x12,0xA4,0x42]);sock.set_dest_address(s.ip,s.p);sock.put_packet(b+s.tx)
func _stun_rx(p:PackedByteArray)->void:
	if not stq.any(func(s):return s.tx==p.slice(8,20)):return
	var i:=20
	while i+4<=p.size():
		var t:=(p[i]<<8)|p[i+1];var l:=(p[i+2]<<8)|p[i+3]
		if t==0x20 and l>=8 and i+12<=p.size() and p[i+5]==1:
			var po:=((p[i+6]<<8)|p[i+7])^0x2112;pub["%d.%d.%d.%d|%d"%[p[i+8]^0x21,p[i+9]^0x12,p[i+10]^0xA4,p[i+11]^0x42,po]]=1;return
		i+=4+l+(4-l%4)%4
func _rx(p:PackedByteArray,ip:String,port:int,so:PacketPeerUDP)->void:
	if p.size()>=20 and p[0]==1 and p[1]==1 and p[4]==0x21:_stun_rx(p);return
	if p.size()<11 or p[0]!=84 or p[1]!=77 or p.decode_u32(3)!=room:return
	stat.rx+=p.size();var f:=p.decode_u32(7);var t:=p[2];var b:=p.slice(11)
	if f==pid:return
	var l:Link=links.get(f)
	if t==PING:
		if l==null and role=="host" and b.size()==4:l=_link(f)
		if l==null:return
		l.cand[ip+"|"+str(port)]=1
		if l.ok and(l.ip!=ip or l.port!=port) and now()-l.seen>2500:l.ip=ip;l.port=port;l.so=so ## cambio de wifi a datos
		if l.ok and l.ip==ip and l.port==port:l.seen=now()
		_tx(ip,port,_pk(PONG,b),so)
		if not l.ok and so!=sock:_tx(ip,port,_pk(PING,_u32(now())),so)
		return
	if t==PONG and b.size()==4:
		if l==null and role=="cl":l=_link(f)
		if l==null:return
		l.rtt=lerpf(l.rtt,float((now()-b.decode_u32(0))&0xffffff),.2)
		if not l.ok:
			l.ok=true;l.ip=ip;l.port=port;l.so=so;_xs(l);l.seen=now()
			if role=="cl":status="Conectado";_rsend(l,["hi",VER,G.hero]);changed.emit()
		elif l.ip==ip and l.port==port:l.seen=now()
		return
	if l==null or not l.ok and role=="cl":return
	if not l.ok:l.ok=true;l.ip=ip;l.port=port;l.so=so;_xs(l)
	if l.ip!=ip or l.port!=port: ## cada movil pudo encontrar un camino distinto (wifi, IPv6…): quien abre la sala contesta por el que usa la pareja
		if role=="host":l.ip=ip;l.port=port;l.so=so
	l.seen=now()
	match t:
		REL:
			if b.size()<6:return
			var s:=b.decode_u32(0)
			if s>=l.rq and s<l.rq+400:l.oo[s]=b.slice(4)
			var got:=[]
			while l.oo.has(l.rq):
				var c:PackedByteArray=l.oo[l.rq];l.oo.erase(l.rq);l.rq+=1;l.buf.append_array(c.slice(1))
				if c[0]==0:got.append(l.buf);l.buf=PackedByteArray()
				elif l.buf.size()>60000:l.buf=PackedByteArray()
			_to(l,_pk(ACK,_u32(l.rq)))
			for g in got:
				var a=bytes_to_var(g);if a is Array and a.size()>0 and a[0] is String:
					if role=="host":_h_msg(l,a)
					elif role=="cl":_c_msg(a)
				if role=="":return
		ACK:if b.size()==4:var s:=b.decode_u32(0);while l.out.size()>0 and l.out[0][0]<s:l.out.pop_front()
		SNAP:if role=="cl" and playing:_snap_in(b)
		EVT:
			if role=="cl" and playing and b.size()>4:
				var a=bytes_to_var(b.slice(4));if a is Array and evq.size()<400:evq.append([b.decode_u32(0),a])
		INP:if role=="host":_inp_in(l,b)
		VOZ:_voz_in(l,b)
		BYE:
			if role=="cl":leave("La sala se ha cerrado.")
			else:_gone(l.pid)
func _gone(p:int)->void: ## un invitado se va
	if links.has(p) and links[p].so and links[p].so!=sock:links[p].so.close()
	links.erase(p);players=players.filter(func(x):return x.pid!=p);mics.erase(p);Voz.drop(p);if stage and is_instance_valid(stage) and playing:stage.leave(p)
	_lob();changed.emit()
# ================================================================ mensajes
func _lob()->void: if role=="host":rev(["lob",players,ph,dif,playing,mics])
func _free(h:String)->bool: return not players.any(func(p):return p.hero==h)
func _h_msg(l:Link,a:Array)->void:
	var me:=players.filter(func(p):return p.pid==l.pid)
	match a[0]:
		"hi":
			if a.size()<3 or a[1]!=VER:_rsend(l,["no","Tenéis versiones distintas del juego. Instalad todos la misma."]);return
			if me.is_empty():
				if players.size()>=MAXP:_rsend(l,["no","La sala está llena: sois cinco, como en la foto."]);return
				var h:String=a[2] if a[2] is String and Data.HERO.has(a[2]) and _free(a[2]) else "";for x in Data.HERO:if h=="" and _free(x):h=x
				players.append({pid=l.pid,hero=h});Snd.ui("ok")
			_lob();changed.emit()
		"pick":
			if me.size()>0 and a.size()>1 and a[1] is String and Data.HERO.has(a[1]) and _free(a[1]) and not playing:me[0].hero=a[1];changed.emit()
			_lob()
		"rdy":l.ready=true
		"mic":mics[l.pid]=a.size()>1 and bool(a[1]);_lob();changed.emit()
		"adv":if stage and is_instance_valid(stage) and stage.hud.li>=0:stage.hud.adv=true
		"skip":if stage and is_instance_valid(stage) and stage.hud.li>=0:stage.hud.skip=true
func pick(h:String)->void:
	if role=="host":
		if _free(h):mine().hero=h;G.hero=h;_lob();changed.emit()
	else:G.hero=h;tell(["pick",h])
func set_game(p:int,d:int)->void: ph=clampi(p,1,10);dif=clampi(d,0,2);_lob();changed.emit()
func mic_state()->void:
	if role=="":return
	mics[pid]=Voz.mic
	if role=="host":_lob()
	else:tell(["mic",Voz.mic])
	changed.emit()
func start(ck:Dictionary)->void: ## la sala empieza (o repite) una fase
	seats=players.duplicate(true);playing=true;on=true;snaps=[];evs=[];stage=null;for l in links.values():l.ready=false;l.b=[];l.m=Vector2.ZERO;l.bl=false
	G.phase=ph;G.cfg.diff=dif;G.ck=ck;rev(["go",ph,dif,seats]);_lob();started.emit()
func finish(a:Array)->void: rev(["end"]+a);on=false
func to_room()->void: playing=false;on=false;stage=null;_lob();rev(["sala"]);changed.emit()
func _c_msg(a:Array)->void:
	match a[0]:
		"lob":
			players=a[1];ph=a[2];dif=a[3];mics=a[5];if a[4] and not playing and seats.is_empty():status="Están en plena partida. Entras en la siguiente fase."
			elif not a[4]:status="Conectado"
			changed.emit()
		"no":leave(String(a[1]))
		"go":
			if not a[3].any(func(s):return s.pid==pid):return
			ph=a[1];dif=a[2];seats=a[3];playing=true;snaps=[];evq=[];pend=[];pups={};hist={};ppo=false;off=-1e18;stage=null;props_={};G.phase=ph;G.ck={};for s in seats:if s.pid==pid:G.hero=s.hero
			started.emit()
		"sala":playing=false;seats=[];stage=null;changed.emit();over_.emit(["sala"])
		"end","fin":over_.emit(a)
		_:
			if not playing:return
			if stage==null or not is_instance_valid(stage):pend.append(a)
			else:_st_msg(a)
const HUDF:=["go","warn","card","tcut_ids","win_msg"]
func _st_msg(a:Array)->void: ## ordenes para la fase que se esta viendo
	var h=stage.hud
	match a[0]:
		"mus":Snd.music(a[1])
		"amb":Snd.ambience(a[1])
		"int":Snd.intensity(a[1])
		"hud":if HUDF.has(a[1]):h.callv(a[1],a[2])
		"vs":h.vs(stage.by_nid(a[1]))
		"bal":stage.net_ev(a)
		"tk":h.release_all();h.lines=a[1];h.adv=false;h.skip=false
		"tl":h.li=a[1];h.ch=0.;h.bv=0
		"tc":h.ch=9999.
		"te":h.li=-1;h.lines=[];h.release_all()
		"props":
			for q in a[1]:var p:=Prop.new(stage,q[1],Vector2(q[2],q[3]),"");p.idx=q[0];stage.world.add_child(p);stage.props.append(p);props_[q[0]]=p
		"prd":
			var p=props_.get(a[1]);props_.erase(a[1]);if p and is_instance_valid(p):stage.props.erase(p);p.queue_free()
func stage_ready(s)->void:
	if not playing:return
	stage=s
	if role=="cl":for a in pend:_st_msg(a)
	if role=="cl":pend=[];tell(["rdy"])
func all_ready()->void: ## la sala espera a que todos hayan cargado la fase
	if role!="host":return
	var t:=now();while now()-t<20000 and links.values().any(func(l):return l.ok and not l.ready and seats.any(func(s):return s.pid==l.pid)):await get_tree().process_frame
	if stage and is_instance_valid(stage):rev(["props",stage.props.map(func(p):return [p.idx,p.kind,p.position.x,p.position.y])])
# ================================================================ controles
func _input_out()->void:
	var q:Array=stage.net_in();iseq+=1;var n:=now()
	for a in q[1]:prn+=1;prs.append([prn,ACT.find(a),n])
	prs=prs.filter(func(x):return n-x[2]<900).slice(-8)
	var b:=PackedByteArray();b.resize(8+prs.size()*5);b.encode_u32(0,iseq);b.encode_s8(4,int(q[0].x*127));b.encode_s8(5,int(q[0].y*127));b[6]=int(q[2]);b[7]=prs.size()
	for i in prs.size():b.encode_u32(8+i*5,prs[i][0]);b[12+i*5]=prs[i][1]
	for l in links.values():_to(l,_pk(INP,b))
	_predict(q[0])
func _inp_in(l:Link,b:PackedByteArray)->void:
	if b.size()<8 or b.size()!=8+b[7]*5 or b.decode_u32(0)<=l.seq:return
	l.seq=b.decode_u32(0);l.m=Vector2(b.decode_s8(4)/127.,b.decode_s8(5)/127.);l.bl=b[6]==1;l.inp_t=now()
	for i in b[7]:
		var k:=b.decode_u32(8+i*5)
		if k>l.press:l.press=k;if b[12+i*5]<ACT.size() and l.b.size()<6:l.b.append(ACT[b[12+i*5]])
func drive(s,f:Fighter,dt:float)->void: ## la sala mueve al amigo de fuera con sus propios botones
	var l:Link=links.get(f.pid)
	if l==null:return
	if now()-l.inp_t>600:l.m=Vector2.ZERO;l.bl=false
	var b:=l.b;l.b=[];s.ctl(f,l.m,b,l.bl,dt)
# ================================================================ foto del estado (sala)
func anims(id:String)->Array:
	if not _an.has(id):var k:Array=Sheet.get_c(id).a.keys();k.sort();_an[id]=k
	return _an[id]
func _tabs()->void:
	if _ids.is_empty():
		_ids=Data.HERO+Data.EN.keys()+Data.BOSS.keys();_wps=[""]+Data.WP.keys();Sheet.ob("te");_obs=Sheet.OJ.keys();_obs.sort()
func _snap()->void:
	_tabs();var s:Stage=stage;var o:=StreamPeerBuffer.new();var F:=s.fighters.filter(func(f):return is_instance_valid(f)).slice(0,40);var n:=now();stat.sn+=1
	o.put_u32(n);o.put_float(s.cam.x);o.put_u8(int(s.zt*100));o.put_u32(s.score);o.put_8(clampi(s.lives,-1,99));o.put_u8(int(s.team_g*2.));o.put_u8(int(s.cine)|int(s.act)<<1|int(s.lock)<<2|int(s.over)<<3);o.put_u8(s.hud.boss.nid if s.hud.boss and is_instance_valid(s.hud.boss) else 0);o.put_u8(s.np);o.put_u8(F.size())
	for f:Fighter in F:
		o.put_u8(f.nid);o.put_u8(maxi(0,_ids.find(f.id)));o.put_u8(f.slot if f.team==0 else 255);o.put_u8(int(f.face>0)|int(f.buff>0.)<<1|int(f.hs>0.)<<2|int(f.visible)<<3|int(f.elite)<<4|int(f.boss)<<5)
		o.put_u16(clampi(int((f.position.x+1500.)*6.),0,65535));o.put_u16(clampi(int(f.position.y*32.),0,65535));o.put_u16(clampi(int(f.z*24.),0,65535));o.put_u8(maxi(0,anims(f.id).find(f.anim)));o.put_u8(clampi(f.fr,0,255));o.put_u16(clampi(int(ceil(f.hp*10.)),0,65535));o.put_u16(clampi(int(f.mhp*10.),0,65535));o.put_u8(int(clampf(f.fl,0.,1.)*255));o.put_u8(maxi(0,STN.find(f.state)));o.put_u8(maxi(0,_wps.find(f.wp)));o.put_u8(clampi(f.wu,0,255));o.put_u8(int(f.modulate.a*255))
		if f.team==0:
			var l:Link=links.get(f.pid);o.put_u8(int(f.en*2.));o.put_u16(f.combo);o.put_u8(int(clampf(f.combo_t,0.,5.)*50));o.put_u8(f.tgt.nid if f.tgt_t>0. and is_instance_valid(f.tgt) and f.tgt else 0);o.put_u8(int(clampf(f.tm,0.,25.)*10));o.put_u32(l.seq if l else 0);o.put_u8(int(clampf(float(f.d.spd)*(1.62 if f.run else 1.)*(.55 if f.slow>0. else 1.)*(1.2 if f.buff>0. else 1.)/4.,0.,255.)))
	var O:=[]
	for i in s.items:if is_instance_valid(i) and absf(i.position.x-s.cam.x)<1500.:O.append([_oid(i),1,i.n,i.position,i.s.position.y,0.,i.s.modulate.a,1])
	for c in s.world.get_children():
		if c is Proj:O.append([_oid(c),0,c.kind,c.position,c.s.position.y,c.s.rotation,1.,1 if c.s.scale.x>0. else -1])
		elif c.is_in_group("obj"):O.append([_oid(c),2,c.get_meta("k"),c.position,0.,0.,1.,1 if c.scale.x>0. else -1])
	O=O.slice(0,40);o.put_u8(O.size())
	for q in O:
		o.put_u16(q[0]);o.put_u8(q[1]|(4 if q[7]<0 else 0));o.put_u8(maxi(0,_obs.find(q[2])));o.put_u16(clampi(int((q[3].x+1500.)*6.),0,65535));o.put_u16(clampi(int(q[3].y*32.),0,65535));o.put_16(clampi(int(q[4]*8.),-32768,32767));o.put_u8(int(fposmod(q[5],TAU)/TAU*255.));o.put_u8(int(clampf(q[6],0.,1.)*255))
	var b:=_pk(SNAP,o.data_array);stat.big=maxi(stat.big,b.size());var P:=[];var a:=[];var z:=0
	for e in evs: ## los efectos van aparte, en trozos que caben en un paquete
		var k:=var_to_bytes(e).size();if z+k>1000 and a.size()>0:P.append(a);a=[];z=0
		a.append(e);z+=k
	if a.size()>0:P.append(a)
	evs=[]
	for l in links.values():
		if not l.ready:continue
		_to(l,b);for p in P:_to(l,_pk(EVT,_u32(n)+var_to_bytes(p)))
func _oid(n:Node)->int:
	if not n.has_meta("oid"):oidn=oidn%65000+1;n.set_meta("oid",oidn)
	return n.get_meta("oid")
# ================================================================ dibujar lo recibido (invitado)
func _snap_in(b:PackedByteArray)->void:
	if b.size()<18:return
	_tabs();var i:=StreamPeerBuffer.new();i.data_array=b;var s:={t=float(i.get_u32()),f={},o={}};if snaps.size()>0 and s.t<=snaps[-1].t:return
	s.cx=i.get_float();s.zt=i.get_u8()/100.;s.sc=i.get_u32();s.lv=i.get_8();s.tg=i.get_u8()*.5;var g:=i.get_u8();s.g=g;s.bo=i.get_u8();s.np=i.get_u8();var n:=i.get_u8()
	for k in n:
		var e:={id=i.get_u8()};e.c=i.get_u8();e.sl=i.get_u8();var w:=i.get_u8();e.fc=1 if w&1 else -1;e.bf=w&2>0;e.hs=w&4>0;e.vis=w&8>0;e.el=w&16>0;e.bo=w&32>0
		e.x=i.get_u16()/6.-1500.;e.y=i.get_u16()/32.;e.z=i.get_u16()/24.;e.a=i.get_u8();e.f=i.get_u8();e.hp=i.get_u16()/10.;e.mhp=i.get_u16()/10.;e.fl=i.get_u8()/255.;e.s=i.get_u8();e.wp=_wps[mini(i.get_u8(),_wps.size()-1)];e.wu=i.get_u8();e.al=i.get_u8()/255.;e.tm=0.
		if e.sl<255:e.en=i.get_u8()*.5;e.co=i.get_u16();e.ct=i.get_u8()/50.;e.tg=i.get_u8();e.tm=i.get_u8()/10.;e.ak=i.get_u32();e.sp=i.get_u8()*4.
		s.f[e.id]=e
	n=i.get_u8()
	for k in n:var q:={id=i.get_u16()};var w:=i.get_u8();q.k=w&3;q.sx=-1 if w&4 else 1;q.n=_obs[mini(i.get_u8(),_obs.size()-1)];q.x=i.get_u16()/6.-1500.;q.y=i.get_u16()/32.;q.v=i.get_16()/8.;q.r=i.get_u8()/255.*TAU;q.al=i.get_u8()/255.;s.o[q.id]=q
	var d:float=s.t-now();if off<-1e17:off=d
	jit=lerpf(jit,absf(d-off),.06);off=maxf(off-.15,d) if d>off else lerpf(off,d,.01);snaps.append(s);if snaps.size()>40:snaps.pop_front()
	_ack(s)
func _me(s:Dictionary)->Dictionary:
	for e in s.f.values():if e.sl<seats.size() and seats[e.sl].pid==pid:return e
	return {}
func _ack(s:Dictionary)->void: ## la sala confirma donde esta mi personaje: corrijo mi prediccion sin tirones
	var e:=_me(s);if e.is_empty():return
	var h:=Vector2(e.x,e.y)
	if not ppo:pp=h;ppo=true;hist={}
	var r:Vector2=h-hist.get(e.ak,pp);stat.corr=lerpf(stat.corr,r.length(),.02)
	var c:=r if r.length()>240. else r*(.45 if STN[mini(e.s,19)]!="free" else .22);pp+=c
	for k in hist.keys():
		if k<e.ak:hist.erase(k)
		else:hist[k]+=c
func _predict(m:Vector2)->void:
	if snaps.is_empty() or not ppo:return
	var s:Dictionary=snaps[-1];var e:=_me(s)
	if not e.is_empty() and STN[mini(e.s,19)]=="free" and not e.hs and s.g&1==0 and m.length()>.15 and links.size()>0:
		var dt:=minf(get_process_delta_time(),.05);pp+=Vector2(m.x,m.y*.62)*float(e.sp)*dt;pp.y=clampf(pp.y,Data.Y0,Data.Y1);pp.x=clampf(pp.x,stage.cam.x-stage.hw+60.,stage.cam.x+stage.hw-60.)
	hist[iseq]=pp;if hist.size()>400:hist.erase(hist.keys()[0])
func delay()->float: return clampf(45.+jit*2.2,55.,190.)
func show(st:Stage,dt:float)->void:
	if snaps.is_empty():st._cam(dt);return
	var rt:=now()+off-delay();var A:Dictionary=snaps[0];var B:Dictionary=snaps[-1]
	for i in range(snaps.size()-1,-1,-1):if snaps[i].t<=rt:A=snaps[i];B=snaps[mini(i+1,snaps.size()-1)];break
	while snaps.size()>2 and snaps[1].t<rt-60.:snaps.pop_front()
	var k:=clampf((rt-A.t)/maxf(1.,B.t-A.t),0.,1.) if B.t>A.t else 0.;var L:Dictionary=snaps[-1]
	st.cam.x=lerpf(A.cx,B.cx,k);st.zt=A.zt;st.score=L.sc;st.lives=L.lv;st.team_g=L.tg;st.cine=A.g&1>0;st.act=A.g&2>0;st.lock=A.g&4>0;st.np=A.np;st.revive=99.
	var live:={}
	for id in A.f:
		var e:Dictionary=A.f[id];live[id]=1;var f:Fighter=pups.get(id);var cid:String=_ids[mini(e.c,_ids.size()-1)]
		if f==null or not is_instance_valid(f) or f.id!=cid:
			if f and is_instance_valid(f):st.fighters.erase(f);f.queue_free()
			f=Fighter.new();f.pup=true;st.world.add_child(f);var d:Dictionary=(Data.CH if e.sl<255 else(Data.BOSS if e.bo else Data.EN))[cid]
			if e.el:d=d.duplicate();d.n=String(d.n)+" (cabreado)"
			f.setup(cid,0 if e.sl<255 else 1,d,st);f.nid=id;f.lead=e.sl<255;f.slot=e.sl if e.sl<255 else 0;pups[id]=f;st.fighters.append(f)
			if e.sl<seats.size():
				f.pid=seats[e.sl].pid;if f.pid==pid:st.player=f
		var g:Dictionary=B.f.get(id,e);var p:=Vector2(e.x,e.y);var q:=Vector2(g.x,g.y);if p.distance_to(q)<260.:p=p.lerp(q,k)
		e=e.duplicate();e.z=lerpf(e.z,g.z,k);f.position=p
		if f==st.player:
			var n:Dictionary=L.f.get(id,e);var hp0:=f.hp;e=n.duplicate();f.position=pp if ppo else p
			if n.hp<hp0-4.:st.hud.hurt=1.;G.vib(40)
			if n.co>f.combo:G.vib(18)
			if STN[mini(e.s,19)]=="free" and not st.cine:
				var m:Vector2=st.net_m;var W:=anims(cid)
				if m.length()>.15:
					if absf(m.x)>.12:e.fc=1 if m.x>0. else -1
					if W[e.a]=="idle":walk_t+=dt*float(f.sh.a.walk.fps);e.a=W.find("walk");e.f=int(walk_t)%int(f.sh.a.walk.f.size())
				elif W[e.a] in["walk","run"]:e.a=W.find("idle");e.f=0
		if e.sl<255:f.en=e.en;f.combo=e.co;f.combo_t=e.ct;f.tgt=st.by_nid(e.tg) if e.tg>0 else null;f.tgt_t=1. if f.tgt else 0.
		f.net_show(e,dt)
	for id in pups.keys():
		if not live.has(id):
			var f=pups[id];pups.erase(id)
			if is_instance_valid(f):st.fighters.erase(f);if f==st.player:st.player=null;ppo=false
			if is_instance_valid(f):f.queue_free()
	st.hud.boss=pups.get(A.bo) if A.bo>0 else null;_objs(st,A,B,k)
	while evq.size()>0 and(evq[0][0]<=rt or evq.size()>250):
		for a in evq.pop_front()[1]:if a is Array and a.size()>0:_st_ev(st,a)
	st._cam(dt)
func _st_ev(st:Stage,a:Array)->void:
	if a[0]=="prh":
		var p=props_.get(a[1]);if p and is_instance_valid(p):p.q=1.
	else:st.net_ev(a)
func _objs(st:Stage,A:Dictionary,B:Dictionary,k:float)->void:
	var ob:Dictionary=st.net_ob
	for id in A.o:
		var e:Dictionary=A.o[id];var n:Node2D=ob.get(id)
		if n==null or not is_instance_valid(n):
			if e.k==1:n=Item.new(st,e.n,Vector2(e.x,e.y),1);st.items.append(n)
			else:
				n=Node2D.new();var s:=Sheet.spr(e.n,1.25 if e.k==2 else 1.);s.scale.x*=e.sx;Sheet.rot(s,e.n);n.set_meta("s",s)
				if e.k==0:var h:=Sprite2D.new();h.texture=s.texture;h.modulate=Color(0,0,.05,.35);h.scale=Vector2(.8,.22);h.z_index=-1;n.add_child(h)
				n.add_child(s)
			st.world.add_child(n);ob[id]=n
		var g:Dictionary=B.o.get(id,e);n.position=Vector2(e.x,e.y).lerp(Vector2(g.x,g.y),k);var s:Sprite2D=n.s if e.k==1 else n.get_meta("s");s.position.y=lerpf(e.v,g.v,k);s.modulate.a=e.al;if e.k==0:s.rotation=lerp_angle(e.r,g.r,k)
	for id in ob.keys():
		if not A.o.has(id):
			var n=ob[id];ob.erase(id)
			if is_instance_valid(n):st.items.erase(n);n.queue_free()
# ================================================================ voz
func voice_out(b:PackedByteArray)->void: for l in links.values():_to(l,_vz(pid,b))
func _vz(who:int,b:PackedByteArray)->PackedByteArray: ## quien habla + sonido, cifrado con la clave de la sala
	var p:=_u32(who)+b;while p.size()%16!=0:p.append(0)
	var iv:=PackedByteArray();for i in 4:iv.append_array(_u32(randi()))
	var a:=AESContext.new();a.start(AESContext.MODE_CBC_ENCRYPT,key,iv);var o:=a.update(p);a.finish();return _pk(VOZ,iv+o)
func _voz_in(l:Link,b:PackedByteArray)->void:
	if b.size()!=16+256:return
	var a:=AESContext.new();a.start(AESContext.MODE_CBC_DECRYPT,key,b.slice(0,16));var p:=a.update(b.slice(16));a.finish();var who:=p.decode_u32(0)
	if not players.any(func(x):return x.pid==who) or who==pid or role=="host" and who!=l.pid:return
	Voz.voice_in(who,p.slice(4,248))
	if role=="host":for o in links.values():if o!=l:_to(o,_pk(VOZ,b))
# ================================================================ pruebas: un invitado que juega solo, usando los mismos controles
var bt:=0.
func bot_in(st:Stage)->Array:
	var p=st.player;var o:=[Vector2.ZERO,[],false];if p==null:return o
	bt-=get_process_delta_time();var t:Fighter=null
	for f in st.fighters:if f.team==1 and f.hp>0. and(t==null or f.position.distance_to(p.position)<t.position.distance_to(p.position)):t=f
	for f in st.team(0):if f!=p and f.state=="ko":t=f
	if t==null:o[0]=Vector2(1.,clampf((860.-p.position.y)/80.,-1.,1.)*.5) if not st.act else Vector2.ZERO;return o
	var v:Vector2=t.position-p.position
	if absf(v.x)<135. and absf(v.y)<36.:
		o[0]=Vector2(signf(v.x)*.3,0)
		if bt<=0.:bt=randf_range(.12,.4);o[1]=["grab"] if t.team==0 else [["atk","atk","atk","str","grab","dodge","spec","jump","team"].pick_random()]
	else:o[0]=Vector2(v.x-signf(v.x)*105.,v.y/.62).limit_length(1.)
	return o
