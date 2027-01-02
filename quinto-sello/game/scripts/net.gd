extends Node
## Conexion entre dos y cinco moviles sin servidor propio: UDP directo (red local, IPv6 o IPv4 con apertura de NAT por STUN).
## Quien crea la sala es el jugador 1 y manda en el mundo: bichos, puertas, cofres e inventario comun. Cada movil mueve a su heroe.
## Forma de estrella: cada invitado habla solo con quien abre la sala, y este reparte a los demas lo que hace cada uno (posiciones, golpes y voz).
## Dos caminos: mensajes que tienen que llegar (REL) y fotos de posicion que se pueden perder (FOT).
signal changed
signal closed(why:String)
signal go(d:Dictionary)
signal aviso(a:Array)
const VER:=3;const MAXJ:=5;const PORT:=47891;const ABC:="ABCDEFGHJKMNPQRSTUVWXYZ23456789"
const STUN:=[["stun.l.google.com",19302],["stun.cloudflare.com",3478]]
enum{PING=1,PONG,REL,ACK,FOT,VOZ,BYE,REC}
class Link:
	var so:PacketPeerUDP=null;var xs:=[];var ps:=false;var bt:=0;var pi:="";var pid:=0;var ip:="";var port:=0;var ok:=false;var cand:={};var born:=0;var seen:=0;var png:=0;var rtt:=80.;var mudo:=0
	var out:=[];var sq:=0;var rq:=0;var oo:={};var buf:=PackedByteArray()
var role:="";var code:="";var pid:=0;var playing:=false;var mics:={};var M:Mundo=null;var lot:=[];var fs:=0;var fr_:={};var ult_:={};var mue:={};var mudo_:=0;var recon:=false;var ses:="";var P:=[];var sala:={};var firma:=0
var sock:PacketPeerUDP=null;var links:={};var sig:Sig=null;var key:=PackedByteArray();var room:=0;var t_join:=0;var pub:={};var stq:=[];var st_t:=0;var lan_t:=0;var sg_t:=0;var status:="";var rdy:={};var idos:={}
var lagq:=[];var lag:=0;var loss:=0.;var stat:={tx=0,rx=0,lost=0,perd=0}
func _ready()->void:
	process_mode=Node.PROCESS_MODE_ALWAYS;process_priority=-60;lag=int(G.arg.get("lag","0"));loss=float(G.arg.get("loss","0"))
	var h:="1|"+G.VER
	for i in["textos.json","d1.json","d8.json","r.json"]:h+=FileAccess.get_file_as_string("res://mapa/"+i).md5_text()
	firma=h.hash()&0x7fffffff ## dos moviles con mapas distintos no pueden jugar juntos
	if str(G.cfg.ses)=="":G.cfg.ses=Crypto.new().generate_random_bytes(8).hex_encode();G.save() ## para reconocer a la misma pareja si cierra el juego y vuelve
	ses=str(G.cfg.ses) if not G.arg.has("yo") else str(G.arg.yo).md5_text().left(16)
static func _azar()->int:return(Crypto.new().generate_random_bytes(4).decode_u32(0)&0x7fffffff)|1
func now()->int:return Time.get_ticks_msec()
func nombre()->String:return str(G.cfg.name) if str(G.cfg.name)!="" else "JUGADOR"
func yo()->Dictionary:return{pid=pid,name=nombre(),h=str(sala.get("mio","fran")),ses=ses,ok=false}
func soy()->int: ## mi sitio en la lista de la sala
	for i in P.size():if P[i].pid==pid:return i
	return 0 if role=="host" else 1
func quien(p:int)->Dictionary:
	for q in P:if q.pid==p:return q
	return {}
func nombre_de(p:int)->String: ## si no se ha puesto nombre, el del amigo que lleva
	var q:=quien(p);if q.is_empty():return "ALGUIEN"
	return str(q.name) if str(q.name)!="JUGADOR" else str(Dat.H[q.h].n).to_upper()
func otros()->String: ## los demas, para leerlos seguidos
	var o:=[];for q in P:if q.pid!=pid:o.append(nombre_de(q.pid))
	return ", ".join(o)
func link()->Link:
	for l in links.values():
		if l.ok:return l
	return null
func ping()->int:var l:=link();return int(l.rtt) if l else -1
# ================================================================ sala
func _open(c:String)->bool:
	leave("",true);code=c;pid=_azar();var h:=("cronicas-quinto-sello:"+c).sha256_buffer()
	for i in 6000:
		var x:=HashingContext.new();x.start(HashingContext.HASH_SHA256);x.update(h);h=x.finish()
	key=h;room=(h.hex_encode()+"sala").sha256_buffer().decode_u32(0);sock=PacketPeerUDP.new();var ok_:=false
	for i in 9:
		if sock.bind(PORT+i if i<8 else 0,"*",262144)==OK:ok_=true;break
	if not ok_:sock=null;return false
	sock.set_broadcast_enabled(true);sig=Sig.new();add_child(sig);sig.msg.connect(_sig);sig.start((h.hex_encode()+"tema").sha256_text().left(24),key)
	for s in(STUN if not G.arg.has("stun") else[[G.arg.stun,3478],[G.arg.stun,3479]]):if not G.arg.has("sig") or G.arg.has("stun"):stq.append({h=s[0],p=s[1],id=IP.resolve_hostname_queue_item(s[0],IP.TYPE_IPV4),ip="",tx=Crypto.new().generate_random_bytes(12)})
	t_join=now();return true
func host(h:String,info:Dictionary,c:="")->bool: ## info: que partida se va a jugar
	if c=="":
		for i in 6:c+=ABC[randi()%ABC.length()]
	if G.arg.has("code"):c=G.arg.code
	if not _open(c):return false
	role="host";sala=info.duplicate();sala.mio=h;P=[yo()];status="Sala abierta";changed.emit();return true
func join(c:String,h:="jose")->bool:
	c=clean(c)
	if c.length()<6 or not _open(c):return false
	if G.cfg.ult!=c:G.cfg.ult=c;G.save()
	role="cl";recon=false;P=[];sala={mio=h};status="Buscando la sala…";changed.emit();return true
static func clean(c:String)->String:
	var o:="";for x in c.to_upper():if ABC.contains(x):o+=x
	return o
func leave(why:="",quiet:=false)->void: ## salir o quedarse sin sala
	if role=="":return
	for l in links.values():
		if l.ok:for i in 3:_to(l,_pk(BYE,_u32(l.pid)))
		_xs(l)
	_flush_lag();role="";playing=false;P=[];links={};mics={};rdy={};recon=false;lot=[];mue={};fr_={};ult_={};stq=[];pub={};idos={}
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
	if role=="host" and links.size()>=9 or role=="cl" and links.size()>=1:return null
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
		var c:=b.slice(i,i+1000);i+=1000;var h:=PackedByteArray();h.resize(5);h.encode_u32(0,l.sq);h[4]=1 if i<b.size() else 0;l.out.append([l.sq,_pk(REL,_u32(l.pid)+h+c),0,0]);l.sq+=1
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
			if n-l.seen>(8000 if playing else 10000):_gone(l.pid);return
			l.mudo=0 if n-l.seen<700 else l.mudo+1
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
	if n-t_join>(35000 if not recon else 90000):leave("Se ha perdido la conexión con la sala y no he podido volver. La partida está guardada en todos los móviles." if recon else "No encuentro la sala. Comprueba el código y que tengáis internet. Si alguien va con datos móviles, prueba con wifi." if links.is_empty() else "He encontrado la sala, pero vuestras redes no dejan conectar directamente. Probad con wifi, o uno compartiendo internet con el otro.")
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
	if t in[REL,ACK,FOT,BYE,REC]: ## a quien va: si cierras y abres el juego deprisa aun llegan paquetes para tu partida anterior
		if b.size()<4 or b.decode_u32(0)!=pid:return
		b=b.slice(4)
	if t==REC:
		if role=="cl" and playing and l:_gone(f)
		return
	if t==PING:
		if idos.has(f):_tx(ip,port,_pk(REC,_u32(f)),so);return ## lo dimos por perdido: que vuelva a entrar por la puerta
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
	if l.ip!=ip or l.port!=port: ## cada uno pudo encontrar un camino distinto (wifi, IPv6…): quien abre la sala contesta por el que usa la pareja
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
			_to(l,_pk(ACK,_u32(l.pid)+_u32(l.rq)))
			for g in got:
				var a=bytes_to_var(g);if a is Array and a.size()>0 and a[0] is String:
					if role=="host":_h_msg(l,a)
					elif role=="cl":_c_msg(a)
				if role=="":return
		ACK:if b.size()==4:var s:=b.decode_u32(0);while l.out.size()>0 and l.out[0][0]<s:l.out.pop_front()
		FOT:if b.size()>8 and playing and M:_foto_rx(f,b)
		VOZ:_voz_in(l,b)
		BYE:
			_gone(l.pid,true)
func _gone(p:int,adios:=false)->void: ## alguien se va o se pierde
	if links.has(p) and links[p].so and links[p].so!=sock:links[p].so.close()
	if role=="host" and playing:idos[p]=1
	links.erase(p);mics.erase(p);Voz.drop(p);fr_.erase(p);ult_.erase(p);var q:=quien(p)
	if role=="cl":
		if adios or not playing:leave("Quien abrió la sala la ha cerrado. La partida queda guardada en todos los móviles." if playing else "Han cerrado la sala.");return
		recon=true;links={};t_join=now();sg_t=0;pid=_azar();status="Reconectando…";aviso.emit(["corte"]);changed.emit() ## vuelve a llamar a la misma sala
	elif not q.is_empty():
		var nm:=nombre_de(p);P.erase(q);if not playing:P[0].ok=false
		_lob();aviso.emit(["fuera",adios,nm,p]);changed.emit()
# ================================================================ mensajes
func _lob()->void:if role=="host":rev(["sala",P,sala,mics])
static func limpia(d:Dictionary)->Dictionary: ## nunca fiarse de lo que llega de fuera
	var n:="";for c in str(d.get("name","")).to_upper().left(12):if "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ0123456789 ".contains(c):n+=c
	var h:=str(d.get("h","jose"));return{pid=int(d.get("pid",0)),name=n if n!="" else "PAREJA",h=h if h in Dat.HE else "jose",ses=str(d.get("ses","")).left(16),ok=false}
func _h_msg(l:Link,a:Array)->void:
	match a[0]:
		"hi":
			if a.size()<4 or a[1]!=VER or a[2]!=firma or not a[3] is Dictionary:_rsend(l,["no","Tenéis versiones distintas del juego. Instalad los dos la misma."]);return
			var q:=limpia(a[3]);q.pid=l.pid;var z:={}
			for x in P:if x.pid!=pid and(x.pid==l.pid or x.ses==q.ses):z=x
			if not z.is_empty(): ## el mismo de antes, que vuelve
				if z.pid!=l.pid:links.erase(z.pid);mics.erase(z.pid);Voz.drop(z.pid);aviso.emit(["cambia",z.pid,l.pid])
				q.h=z.h;P.erase(z)
			if P.size()>=MAXJ:_rsend(l,["no","En esta sala ya estáis los cinco."]);return
			var H:=P.map(func(x):return x.h)
			if q.h in H:
				for h in Dat.HE:if not h in H:q.h=h;break
			P.append(q);if not playing:aviso.emit(["llega",l.pid])
			_lob();changed.emit()
			if playing:aviso.emit(["reentra",l.pid]) ## entra (o vuelve) a mitad de partida
		_:_msg(l.pid,a)
func _c_msg(a:Array)->void:
	match a[0]:
		"sala":
			if a.size()<4 or not a[1] is Array or not a[2] is Dictionary:return
			var n:=P.size();P=[];for q in a[1]:var ok:=bool(q.get("ok",false));var z:=limpia(q);z.ok=ok;P.append(z)
			var mio=sala.get("mio","jose");sala=a[2];sala.mio=str(quien(pid).get("h",mio));mics=a[3]
			if playing:aviso.emit(["sala"])
			elif n<P.size():aviso.emit(["llega",0])
			changed.emit()
		"no":leave(str(a[1]))
		"go":if a.size()>1 and a[1] is Dictionary and a[1].get("est") is Dictionary:playing=true;recon=false;fr_={};mue={};go.emit(a[1])
		"G":if M and playing and a.size()>2 and a[2] is Array and a[2].size()>0:M.rec(a[2],int(a[1]));return ## lo ha hecho otro invitado
		_:_msg(int(P[0].pid) if P.size()>0 else 0,a)
const REPARTE:=["taj","tir","pro","mata","hie","ref","ocu","ges","jue","car","tap","duo"]
func _msg(w:int,a:Array)->void: ## w: quien lo manda
	match a[0]:
		"g":
			if M and playing and a.size()>1 and a[1] is Array and a[1].size()>0:
				if role=="host" and a[1][0] in REPARTE: ## que lo vean tambien los demas
					for l in links.values():if l.ok and l.pid!=w:_rsend(l,["G",w,a[1]])
				M.rec(a[1],w)
			return
		"pick":if a.size()>1 and not playing and str(a[1]) in Dat.HE and not P.any(func(x):return x.pid!=w and x.h==str(a[1])):
				var q:=quien(w);if not q.is_empty():q.h=str(a[1]);q.ok=false
		"ok":
			var q:=quien(w);if not q.is_empty() and not playing:q.ok=bool(a[1])
		"mic":mics[w]=bool(a[1])
	if role=="host":
		if a[0] in["pick","ok","mic"]:_lob()
		if a[0]=="ok" and P.size()>=2 and P.all(func(x):return x.ok) and not playing:aviso.emit(["listos"])
	changed.emit()
func di(a:Array)->void: ## aplica aqui y avisa a los demas
	if role=="cl":rev(a)
	_msg(pid,a)
func lanza(d:Dictionary,p:=0)->void: ## empieza la partida para todos, o solo para quien entra a mitad (p)
	playing=true;if p==0:fr_={}
	else:fr_.erase(p)
	for q in P:q.ok=false
	if p==0:rev(["go",d])
	elif links.has(p):_rsend(links[p],["go",d])
func a_uno(p:int,a:Array)->void:if playing and links.has(p) and links[p].ok:_rsend(links[p],["g",a])
func mic_state()->void:if role!="":di(["mic",Voz.mic])
# ================================================================ el mundo por la red
func game(a:Array)->void: ## suceso que tiene que llegar
	if role!="" and playing and link()!=null:rev(["g",a])
func lote(a:Array)->void:if role!="" and playing:lot.append(a)
const FT:=3 ## una foto cada tres pasos: veinte por segundo
func _i16(b:PackedByteArray,v:float)->void:var i:=b.size();b.resize(i+2);b.encode_u16(i,clampi(roundi(v),0,65535))
func _ang(v:Vector2)->int:return wrapi(roundi(v.angle()/TAU*256.),0,256)
func _mio(m:Mundo)->PackedByteArray: ## como estoy: 17 bytes
	var h:=m.yo;var b:=PackedByteArray();b.append(MAP_.find(m.map.id) if not m.trans else 255)
	_i16(b,h.p.x*2);_i16(b,h.p.y*2);b.append_array([_ang(h.f),h.est,mini(h.k,255),(1 if h.apu else 0)|(2 if h.sen else 0)|(clampi(h.mot,0,15)<<4),(4 if h.pat else 0)|(8 if h.corre else 0)|(16 if h.cont>0 else 0)|(32 if h.eje.length()>.12 else 0)|(64 if h.aire else 0),int(clampf(h.z*4,0,255)),int(h.hp*4),Dat.HE.find(h.h),mini(h.inv,255),clampi(h.combo,0,7),maxi(0,Dat.IT.keys().find(h.ens)),1 if m.j.ocupado() else 0,clampi(roundi((h.tej+h.z)*.5),0,255)]);return b
const TM:=18
func foto(m:Mundo)->void:
	M=m
	if role=="" or not playing:return
	var l0:=link();mudo_=l0.mudo if l0 else mudo_+1
	if l0==null:lot=[];return
	if lot.size()>0:rev(["g",["bal",lot]]);lot=[]
	if m.n%FT!=0 or m.trans:return
	fs=(fs+1)&0xffff;var yo_:=_mio(m);var n:=now()
	for l in links.values():
		if not l.ok or quien(l.pid).is_empty():continue
		var b:=PackedByteArray();b.resize(2);b.encode_u16(0,fs);b.append(MAP_.find(m.map.id));var L:=[[pid,yo_]]
		if role=="host":for w in ult_:if w!=l.pid and not quien(w).is_empty() and n-ult_[w][1]<1500:L.append([w,ult_[w][0]])
		b.append(L.size())
		for q in L:b.append_array(_u32(q[0]));b.append_array(q[1])
		if role=="host":
			var ot:=m.de_pid(l.pid)
			if ot!=null:_bichos(m,ot,b)
		_to(l,_pk(FOT,_u32(l.pid)+b))
func _bichos(m:Mundo,ot:Heroe,b:PackedByteArray)->void: ## los que tiene cerca quien va a recibir la foto
	var L:=[];for e in m.E.values():if not e is Coloso.Parte and(e.p.distance_to(ot.p)<430. or e.jefe):L.append(e)
	L.sort_custom(func(x,y):return x.p.distance_squared_to(ot.p)<y.p.distance_squared_to(ot.p) if x.jefe==y.jefe else x.jefe);L=L.slice(0,46);b.append(L.size())
	for e in L:
		var i:=b.size();b.resize(i+2);b.encode_u16(i,e.id&0xffff);b.append(Dat.B.keys().find(e.t) if not e.jefe else 100+Dat.J.keys().find(e.t));_i16(b,e.p.x*2);_i16(b,e.p.y*2)
		b.append_array([int(clampf(e.z*2,0,255)),e.fr,e.st|(16 if e.flash>0 else 0)|(32 if e.hijo else 0)|(64 if e.rem else 0)|(128 if e.tej>0. else 0),int(clampf(e.hp/e.mx,0,1)*255) if e.hp<=0. or not e.jefe else maxi(1,int(e.hp/e.mx*255)),int(clampf(e.alfa,0,1)*255),_ang(e.f),mini(e.k,255)])
		if e.jefe:b.append_array([_ang(e.dir),e.ojo_,e.cop,mini(e.mu,255)])
const MAP_:=["r","a","casas","d1","d2","d3","d4","d5","d6","d7","d8","s1","s2","s3","s4","des"]
func _estado_rx(w:int,b:PackedByteArray)->void: ## asi esta otro jugador
	var h:=M.de_pid(w);if h==null:return
	h.lejos=b[0]>=MAP_.size() or MAP_[b[0]]!=M.map.id
	if h.lejos:return
	h.gan=Vector2(b.decode_u16(1),b.decode_u16(3))*.5;h.f=Vector2.from_angle(b[5]/256.*TAU);h.est=clampi(b[6],0,Heroe.SAL);h.k=b[7];h.apu=b[8]&1!=0;h.sen=b[8]&2!=0;h.mot=b[8]>>4;h.pat=b[9]&4!=0;h.corre=b[9]&8!=0;h.cont=20 if b[9]&16 else 0;h.eje=h.f if b[9]&32 else Vector2.ZERO;h.aire=1 if b[9]&64 else 0;h.z=b[10]/4.;h.hp=b[11]/4.
	h.inv=b[13];h.combo=mini(b[14],7);h.ens=Dat.IT.keys()[b[15]%Dat.IT.size()];M.j.ocu_[w]=b[16]!=0;h.tej=maxf(0.,b[17]*2.-h.z) if b[17]*2.-h.z>12. else 0.
func _foto_rx(w:int,b:PackedByteArray)->void:
	var s:=b.decode_u16(0)
	if fr_.has(w) and((s-int(fr_[w]))&0xffff)>32768 or b.size()<8+TM or M.map==null:return
	fr_[w]=s;var m:=mini(b[3],MAXJ);var i:=4
	if role=="host":ult_[w]=[b.slice(8,8+TM),now()] ## para repartirla a los demas
	if M.trans:return
	for q in m:
		if i+4+TM>b.size():return
		var p_:=b.decode_u32(i);if p_!=pid and(role=="cl" or p_==w):_estado_rx(p_,b.slice(i+4,i+4+TM))
		i+=4+TM
	if role!="cl" or i>=b.size() or b[2]>=MAP_.size() or MAP_[b[2]]!=M.map.id:return
	var nb:=b[i];i+=1;var S:={}
	for q in nb:
		if i+14>b.size():break
		var id:=b.decode_u16(i);var K:=b[i+2];var J:=K>=100;S[id]=1
		if J and i+18>b.size():break
		if not mue.has(id):
			var e=M.E.get(id);var P_:=Vector2(b.decode_u16(i+3),b.decode_u16(i+5))*.5
			if e==null and not J and K<Dat.B.size():e=Bicho.new(Dat.B.keys()[K],P_);e.id=id;e.red=true;M.E[id]=e;M.fx("humo",P_)
			if e:
				e.gan=P_;e.z=b[i+7]*.5;e.fr=mini(b[i+8],13);e.st=b[i+9]&15;e.flash=maxi(e.flash,3) if b[i+9]&16 else e.flash;e.hijo=b[i+9]&32!=0;e.rem=b[i+9]&64!=0;e.tej=0. if b[i+9]&128==0 else(M.map.te_en(P_-Vector2(0,3)) if M.map.te_en(P_-Vector2(0,3))>0. else e.tej);e.hp=e.mx*b[i+10]/255.;e.alfa=b[i+11]/255.;e.f=Vector2.from_angle(b[i+12]/256.*TAU);e.k=b[i+13];e.res=0
				if J:e.dir=Vector2.from_angle(b[i+14]/256.*TAU);e.ojo_=b[i+15]%5;e.cop=b[i+16]%4;e.mu=b[i+17];e.esp=0
		i+=18 if J else 14
	for id in M.E.keys(): ## los que ya no salen en las fotos
		var e=M.E[id];if not S.has(id) and not e.jefe:e.res+=1;if e.res>12:M.E.erase(id)
# ================================================================ voz
func voice_out(b:PackedByteArray)->void: for l in links.values():_to(l,_vz(pid,b))
func _vz(who:int,b:PackedByteArray)->PackedByteArray: ## quien habla + sonido, cifrado con la clave de la sala
	var p:=_u32(who)+b;while p.size()%16!=0:p.append(0)
	var iv:=PackedByteArray();for i in 4:iv.append_array(_u32(randi()))
	var a:=AESContext.new();a.start(AESContext.MODE_CBC_ENCRYPT,key,iv);var o:=a.update(p);a.finish();return _pk(VOZ,iv+o)
func _voz_in(l:Link,b:PackedByteArray)->void:
	if b.size()!=16+256:return
	var a:=AESContext.new();a.start(AESContext.MODE_CBC_DECRYPT,key,b.slice(0,16));var p:=a.update(b.slice(16));a.finish();var who:=p.decode_u32(0)
	if not P.any(func(x):return x.pid==who) or who==pid or role=="host" and who!=l.pid:return
	if role=="host":for o in links.values():if o.ok and o.pid!=who:_to(o,_pk(VOZ,b)) ## la reparte tal cual llega, cifrada
	Voz.voice_in(who,p.slice(4,248))
