class_name Sig extends Node
## Punto de encuentro: varios servicios publicos a la vez. Solo pasan mensajes cortos y cifrados para que los moviles se encuentren; la partida y la voz no pasan por aqui.
signal msg(d:Dictionary)
const WS:=["wss://broker.emqx.io:8084/mqtt","wss://broker.hivemq.com:8884/mqtt","wss://test.mosquitto.org:8081/mqtt"]
const NT:="https://ntfy.sh/"
var topic:="";var key:PackedByteArray;var C:=[];var seen:={};var okc:=0;var sent_nt:=0
func start(t:String,k:PackedByteArray)->void:
	topic=t;key=k;var L:Array=WS;var nt:=NT
	if G.test.has("sig"):L=Array(String(G.test.sig).split(",",false));nt=String(G.test.get("ntfy",""))
	for u in L:C.append({u=u,ws=null,st=0,t=0,buf=PackedByteArray(),k="mqtt",n=0})
	if nt!="":C.append({u=nt.replace("http","ws")+"tm"+topic+"/ws?since=15s",ws=null,st=0,t=0,k="ntfy",post=nt+"tm"+topic,n=0})
func ready_n()->int: return C.filter(func(c):return c.st==2).size()
func enc(d:Dictionary)->PackedByteArray:
	var b:=JSON.stringify(d).to_utf8_buffer();b.append(0);while b.size()%16!=0:b.append(0)
	var iv:=Crypto.new().generate_random_bytes(16);var a:=AESContext.new();a.start(AESContext.MODE_CBC_ENCRYPT,key,iv);var o:=iv+a.update(b);a.finish();return o
func dec(b:PackedByteArray)->Dictionary:
	if b.size()<32 or b.size()%16!=0 or b.size()>4096:return {}
	var a:=AESContext.new();a.start(AESContext.MODE_CBC_DECRYPT,key,b.slice(0,16));var p:=a.update(b.slice(16));a.finish();var z:=p.find(0);if z>0:p=p.slice(0,z)
	for c in p:if c<9:return {}
	if p.size()<2 or p[0]!=123:return {}
	var j:=JSON.new();if j.parse(p.get_string_from_utf8())!=OK or not j.data is Dictionary:return {}
	return j.data
func send(d:Dictionary)->void:
	d["i"]=randi();var e:=enc(d)
	for c in C:
		if c.st!=2:continue
		if c.k=="mqtt":c.ws.send(_mq(0x30,_str(("tm/"+topic).to_utf8_buffer())+Marshalls.raw_to_base64(e).to_utf8_buffer()))
		elif Time.get_ticks_msec()-sent_nt>4000:
			sent_nt=Time.get_ticks_msec();var h:=HTTPRequest.new();h.timeout=8.;add_child(h);h.request_completed.connect(func(_a,_b,_c,_d):h.queue_free());h.request(c.post,["Content-Type: text/plain"],HTTPClient.METHOD_POST,Marshalls.raw_to_base64(e))
func _got(t:String)->void:
	if t.length()>6000:return
	var d:=dec(Marshalls.base64_to_raw(t))
	if d.is_empty() or seen.has(d.get("i",0)):return
	seen[d.i]=1;msg.emit(d)
func _str(b:PackedByteArray)->PackedByteArray: return PackedByteArray([b.size()>>8,b.size()&255])+b
func _mq(h:int,b:PackedByteArray)->PackedByteArray:
	var o:=PackedByteArray([h]);var n:=b.size()
	while true:
		var x:=n&127;n>>=7
		if n>0:o.append(x|128)
		else:o.append(x);break
	return o+b
func _process(_dt:float)->void:
	var now:=Time.get_ticks_msec()
	for c in C:
		if c.ws==null:
			if now<c.t:continue
			c.ws=WebSocketPeer.new();if c.k=="mqtt":c.ws.supported_protocols=PackedStringArray(["mqtt"])
			c.st=0;c.t=now;c.buf=PackedByteArray();if c.ws.connect_to_url(c.u)!=OK:c.ws=null;c.t=now+5000;continue
		c.ws.poll();var s:int=c.ws.get_ready_state()
		if s==WebSocketPeer.STATE_CLOSED or s==WebSocketPeer.STATE_CONNECTING and now-c.t>9000:c.ws=null;c.st=0;c.n+=1;c.t=now+mini(3000*c.n,30000);continue
		if s!=WebSocketPeer.STATE_OPEN:continue
		if c.st==0:
			c.t=now
			if c.k=="ntfy":c.st=2
			else:c.st=1;c.ws.send(_mq(0x10,_str("MQTT".to_utf8_buffer())+PackedByteArray([4,2,0,60])+_str(("tm%08x%04x"%[randi(),randi()&0xffff]).to_utf8_buffer())))
		if c.k=="mqtt" and now-c.t>25000:c.t=now;c.ws.send(PackedByteArray([0xC0,0]))
		while c.ws!=null and c.ws.get_available_packet_count()>0:
			var p:PackedByteArray=c.ws.get_packet()
			if c.k=="ntfy":
				var j:=JSON.new();if j.parse(p.get_string_from_utf8())==OK and j.data is Dictionary and j.data.get("event","")=="message":_got(String(j.data.get("message","")))
			else:c.buf.append_array(p);_mqtt(c)
func _mqtt(c:Dictionary)->void:
	while c.buf.size()>=2:
		var n:=0;var i:=1;var sh:=0
		while true:
			if i>=c.buf.size():return
			n|=(c.buf[i]&127)<<sh;sh+=7;i+=1
			if c.buf[i-1]&128==0 or sh>21:break
		if c.buf.size()<i+n:return
		var h:int=c.buf[0]>>4;var b:PackedByteArray=c.buf.slice(i,i+n);c.buf=c.buf.slice(i+n)
		if h==2 and b.size()>1:
			if b[1]!=0:c.ws.close();return
			c.ws.send(_mq(0x82,PackedByteArray([0,1])+_str(("tm/"+topic).to_utf8_buffer())+PackedByteArray([0])))
		elif h==9:c.st=2;c.n=0
		elif h==3 and b.size()>2:var tl:=(b[0]<<8)|b[1];_got(b.slice(2+tl).get_string_from_ascii())
func stop()->void:
	for c in C:if c.ws:c.ws.close()
	C=[]
