extends Node
## Conexion entre dos moviles sin servidor propio: UDP directo (red local, IPv6 o IPv4 con apertura de NAT por STUN).
## Quien crea la sala es el jugador 1. Cada movil calcula el combate entero; por la red solo viajan los botones (ver roll.gd).
signal changed
signal closed(why:String)
signal go(d:Dictionary)
signal aviso(a:Array)
const VER:=1;const PORT:=47791;const ABC:="ABCDEFGHJKMNPQRSTUVWXYZ23456789"
const STUN:=[["stun.l.google.com",19302],["stun.cloudflare.com",3478]]
enum{PING=1,PONG,REL,ACK,ROL,VOZ,BYE}
class Link:
	var so:PacketPeerUDP=null;var xs:=[];var ps:=false;var bt:=0;var pi:="";var pid:=0;var ip:="";var port:=0;var ok:=false;var cand:={};var born:=0;var seen:=0;var png:=0;var rtt:=80.
	var out:=[];var sq:=0;var rq:=0;var oo:={};var buf:=PackedByteArray()
var role:="";var code:="";var pid:=0;var playing:=false;var mics:={};var roll:Roll=null;var P:=[];var sala:={};var firma:=0
var sock:PacketPeerUDP=null;var links:={};var sig:Sig=null;var key:=PackedByteArray();var room:=0;var t_join:=0;var pub:={};var stq:=[];var st_t:=0;var lan_t:=0;var sg_t:=0;var status:="";var rdy:={}
var lagq:=[];var lag:=0;var loss:=0.;var stat:={tx=0,rx=0,lost=0,perd=0}
func _ready()->void:
	process_mode=Node.PROCESS_MODE_ALWAYS;process_priority=-60;lag=int(G.arg.get("lag","0"));loss=float(G.arg.get("loss","0"))
	var h:="%d|"%Sim.VERS
	for i in Data.IDS:h+=FileAccess.get_file_as_string("res://chars/%s.json"%i).md5_text()
	firma=h.hash()&0x7fffffff ## dos moviles con tablas distintas no pueden jugar juntos
func now()->int:return Time.get_ticks_msec()
func yo()->Dictionary:return{pid=pid,name=G.name_(),id=G.sv.main,row=0,rp=int(G.sv.rp),w=int(G.sv.stats.w),l=int(G.sv.stats.l),uid=str(G.sv.uid).sha256_text().left(16),av=G.sv.main,ok=false}
func soy()->int:return 0 if role=="host" else 1
func otro()->Dictionary:return P[1-soy()] if P.size()==2 else {}
func link()->Link:
	for l in links.values():
		if l.ok:return l
	return null
func ping()->int:var l:=link();return int(l.rtt) if l else -1
# ================================================================ sala
func _open(c:String)->bool:
	leave("",true);code=c;pid=(randi()&0x7fffffff)|1;var h:=("melilla-a-guantazos:"+c).sha256_buffer()
	for i in 6000:
		var x:=HashingContext.new();x.start(HashingContext.HASH_SHA256);x.update(h);h=x.finish()
	key=h;room=(h.hex_encode()+"sala").sha256_buffer().decode_u32(0);sock=PacketPeerUDP.new();var ok_:=false
	for i in 9:
		if sock.bind(PORT+i if i<8 else 0,"*",262144)==OK:ok_=true;break
	if not ok_:sock=null;return false
	sock.set_broadcast_enabled(true);sig=Sig.new();add_child(sig);sig.msg.connect(_sig);sig.start((h.hex_encode()+"tema").sha256_text().left(24),key)
	for s in(STUN if not G.arg.has("stun") else[[G.arg.stun,3478],[G.arg.stun,3479]]):if not G.arg.has("sig") or G.arg.has("stun"):stq.append({h=s[0],p=s[1],id=IP.resolve_hostname_queue_item(s[0],IP.TYPE_IPV4),ip="",tx=Crypto.new().generate_random_bytes(12)})
	t_join=now();return true
func host(c:="",modo:="privada")->bool:
	if c=="":
		for i in 6:c+=ABC[randi()%ABC.length()]
	if G.arg.has("code"):c=G.arg.code
	if not _open(c):return false
	role="host";P=[yo()];sala={modo=modo,need=2,time=99,stage="azar"};status="Sala abierta";changed.emit();return true
func join(c:String)->bool:
	c=clean(c)
	if c.length()<6 or not _open(c):return false
	role="cl";P=[];sala={modo="privada"};status="Buscando la sala…";changed.emit();return true
static func clean(c:String)->String:
	var o:="";for x in c.to_upper():if ABC.contains(x):o+=x
	return o
func leave(why:="",quiet:=false)->void: ## salir o quedarse sin sala
	if role=="":return
	for l in links.values():
		if l.ok:for i in 3:_to(l,_pk(BYE))
		_xs(l)
	_flush_lag();role="";playing=false;P=[];links={};mics={};roll=null;rdy={};stq=[];pub={}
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
	if role=="host" and links.size()>=3 or role=="cl" and links.size()>=1:return null
	var l:=Link.new();l.pid=p;l.born=now();l.seen=now();links[p]=l;return l
# ================================================================ paquetes
func _pk(t:int,b:=PackedByteArray())->PackedByteArray:
	var h:=PackedByteArray();h.resize(11);h[0]=77;h[1]=71;h[2]=t;h.encode_u32(3,room);h.encode_u32(7,pid);return h+b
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
			if n-l.seen>(15000 if playing else 10000):_gone(l.pid);return
		else:
			_brute(l,n)
			if n-l.png>140:
				l.png=n;for c in l.cand:_tx(c.get_slice("|",0),int(c.get_slice("|",1)),_pk(PING,_u32(n)))
			if role=="host" and n-l.born>45000:_xs(l);links.erase(l.pid)
func _meet(n:int)->void: ## buscarse: servicio publico y, a la vez, red local
	if role!="cl" or links.values().any(func(l):return l.ok):return
	if n-lan_t>500:
		lan_t=n;var A:=["255.255.255.255"]
		for a in IP.get_local_addresses():if a.count(".")==3 and not a.begins_with("127."):A.append(a.substr(0,a.rfind(".")+1)+"255")
		if G.arg.has("local"):A.append("127.0.0.1")
		if not G.arg.has("nolan"):for a in A:for i in 3:_tx(a,PORT+i,_pk(PING,_u32(n)))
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
	if p.size()<11 or p[0]!=77 or p[1]!=71 or p.decode_u32(3)!=room:return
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
			if role=="cl":status="Conectado";_rsend(l,["hi",VER,firma,yo()]);changed.emit()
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
		ROL:if roll:roll.rx(b)
		VOZ:_voz_in(l,b)
		BYE:
			_gone(l.pid)
func _gone(p:int)->void: ## el rival se va o se pierde
	if links.has(p) and links[p].so and links[p].so!=sock:links[p].so.close()
	links.erase(p);mics.erase(p);Voz.drop(p);var jug:bool=P.size()==2 and P[1-soy()].pid==p
	if role=="cl" or playing or jug and sala.get("modo","")!="privada":leave("El rival se ha ido.")
	elif jug:P=[P[0]];P[0].ok=false;rdy={};changed.emit()
# ================================================================ mensajes
func _lob()->void:if role=="host":rev(["sala",P,sala,mics])
static func limpia(d:Dictionary)->Dictionary: ## nunca fiarse de lo que llega de fuera
	var n:="";for c in str(d.get("name","")).to_upper().left(12):if "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ0123456789 ".contains(c):n+=c
	var id:=str(d.get("id","fran"));return{pid=int(d.get("pid",0)),name=n if n!="" else "RIVAL",id=id if id in Data.IDS else "fran",row=clampi(int(d.get("row",0)),0,3),rp=clampi(int(d.get("rp",1000)),0,9999),w=maxi(0,int(d.get("w",0))),l=maxi(0,int(d.get("l",0))),uid=str(d.get("uid","")).left(16),av=str(d.get("av","fran")) if str(d.get("av","fran")) in Data.IDS else "fran",ok=false}
func _h_msg(l:Link,a:Array)->void:
	match a[0]:
		"hi":
			if a.size()<4 or a[1]!=VER or a[2]!=firma or not a[3] is Dictionary:_rsend(l,["no","Tenéis versiones distintas del juego. Instalad los dos la misma."]);return
			if P.size()>1 and P[1].pid!=l.pid:_rsend(l,["no","En esta sala ya hay dos personas pegándose."]);return
			if P.size()<2:var j:=limpia(a[3]);j.pid=l.pid;P.append(j);aviso.emit(["llega"])
			_lob();changed.emit()
		_:_msg(1,a)
func _c_msg(a:Array)->void:
	match a[0]:
		"sala":
			if a.size()<4:return
			var n:=P.size();P=[];for q in a[1]:var ok:=bool(q.get("ok",false));var z:=limpia(q);z.ok=ok;P.append(z)
			sala=a[2];mics=a[3]
			if n<2:aviso.emit(["llega"])
			changed.emit()
		"no":leave(str(a[1]))
		"go":if a[1] is Dictionary:_go(a[1])
		_:_msg(0,a)
func _msg(q:int,a:Array)->void: ## q: quien lo manda
	match a[0]:
		"pick":if a.size()>2 and q<P.size() and not playing and str(a[1]) in Data.IDS:P[q].id=str(a[1]);P[q].row=clampi(int(a[2]),0,3);P[q].ok=false
		"ok":if q<P.size() and not playing:P[q].ok=bool(a[1])
		"mic":if q<P.size():mics[P[q].pid]=bool(a[1])
		"rdy":rdy[q]=1
		"ya":if roll:roll.on=true
		"rinde":aviso.emit(["rinde"])
		"rev":aviso.emit(["rev"])
		"cambia":aviso.emit(["cambia"])
	if role=="host":
		if a[0] in["pick","ok","mic"]:_lob()
		if a[0]=="rdy":_ambos()
		if a[0]=="ok":_listos()
	changed.emit()
func di(a:Array)->void: ## aplica aqui y avisa al otro
	rev(a);_msg(soy(),a)
func _listos()->void:
	if role=="host" and P.size()==2 and P[0].ok and P[1].ok and not playing:empieza()
func empieza()->void:
	if role!="host" or P.size()<2 or link()==null:return
	var d:={seed=randi()%1000000+1,P=P.duplicate(true),stage=sala.stage if sala.stage!="azar" else StageV.IDS[randi()%10],need=int(sala.need),time=int(sala.time),modo=sala.modo,mid=("%s%d%d"%[code,randi(),now()]).sha256_text().left(24)};rev(["go",d]);_go(d)
func _go(d:Dictionary)->void:
	playing=true;rdy={}
	for p in P:p.ok=false
	go.emit(d)
func cargado(r:Roll)->void:roll=r;di(["rdy"])
func _ambos()->void:if role=="host" and rdy.size()==2 and roll:di(["ya"])
func acaba()->void:
	playing=false;roll=null;rdy={}
	for p in P:p.ok=false
	_lob();changed.emit()
func mic_state()->void:if role!="":di(["mic",Voz.mic])
# ================================================================ voz
func voice_out(b:PackedByteArray)->void: for l in links.values():_to(l,_vz(pid,b))
func _vz(who:int,b:PackedByteArray)->PackedByteArray: ## quien habla + sonido, cifrado con la clave de la sala
	var p:=_u32(who)+b;while p.size()%16!=0:p.append(0)
	var iv:=PackedByteArray();for i in 4:iv.append_array(_u32(randi()))
	var a:=AESContext.new();a.start(AESContext.MODE_CBC_ENCRYPT,key,iv);var o:=a.update(p);a.finish();return _pk(VOZ,iv+o)
func _voz_in(l:Link,b:PackedByteArray)->void:
	if b.size()!=16+256:return
	var a:=AESContext.new();a.start(AESContext.MODE_CBC_DECRYPT,key,b.slice(0,16));var p:=a.update(b.slice(16));a.finish();var who:=p.decode_u32(0)
	if not P.any(func(x):return x.pid==who) or who==pid or who!=l.pid:return
	Voz.voice_in(who,p.slice(4,248))
