extends Node
## Charla por voz: micro -> 12 kHz mono -> ADPCM de 4 bits -> cifrado -> los demas. Solo con el micro encendido por el jugador; no se graba nada.
signal changed
const R:=12000;const N:=480
const STEP:=[7,8,9,10,11,12,13,14,16,17,19,21,23,25,28,31,34,37,41,45,50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,230,253,279,307,337,371,408,449,494,544,598,658,724,796,876,963,1060,1166,1282,1411,1552,1707,1878,2066,2272,2499,2749,3024,3327,3660,4026,4428,4871,5358,5894,6484,7132,7845,8630,9493,10442,11487,12635,13899,15289,16818,18500,20350,22385,24623,27086,29794,32767]
const IX:=[-1,-1,-1,-1,2,4,6,8]
var mic:=false;var cap:=AudioEffectCapture.new();var mp:AudioStreamPlayer;var acc:=0.;var an:=0;var ph:=0.;var S:=PackedFloat32Array();var pr:=0;var ix:=0;var hang:=0;var gain:=1.5;var T:={};var talk:={};var nivel:=0.;var sq:=0;var duck:=0.;var deny:=false;var fake:AudioStream=null
func _ready()->void:
	process_mode=Node.PROCESS_MODE_ALWAYS
	for b in["Micro","Charla"]:if AudioServer.get_bus_index(b)<0:AudioServer.add_bus();AudioServer.set_bus_name(AudioServer.bus_count-1,b);AudioServer.set_bus_send(AudioServer.bus_count-1,"Master")
	var i:=AudioServer.get_bus_index("Micro");cap.buffer_length=.4;AudioServer.add_bus_effect(i,cap);AudioServer.set_bus_mute(i,true)
func toggle()->void:
	if mic:off()
	else:await turn_on()
func turn_on()->void: ## pide permiso la primera vez
	if OS.get_name()=="Android" and not "android.permission.RECORD_AUDIO" in OS.get_granted_permissions():
		if not OS.request_permission("RECORD_AUDIO"):
			var r:Array=await get_tree().on_request_permissions_result
			if not r[1]:deny=true;changed.emit();return
	if Net.role=="":return
	deny=false;mic=true;S.clear();cap.clear_buffer()
	if mp==null:mp=AudioStreamPlayer.new();mp.bus="Micro";add_child(mp)
	mp.stream=fake if fake else AudioStreamMicrophone.new();mp.play();changed.emit();Net.mic_state()
func off()->void:
	mic=false;nivel=0.;hang=0
	if mp:mp.stop();mp.stream=null
	changed.emit();Net.mic_state()
func stop()->void:
	if mic:off()
	for p in T:T[p].p.queue_free()
	T.clear();talk.clear()
func talking(pid:int)->bool: return Time.get_ticks_msec()-int(talk.get(pid,-9999))<260
func _process(dt:float)->void:
	if mic:_cap()
	var o:=false
	for p in T:
		var t:Dictionary=T[p];if talking(p):o=true
		if t.q.size()>0:
			var pb:AudioStreamGeneratorPlayback=t.p.get_stream_playback()
			if pb:while t.q.size()>0 and pb.get_frames_available()>=N:pb.push_buffer(t.q.pop_front())
	var d:=move_toward(duck,1. if o else 0.,dt*4.)
	if d!=duck: ## baja la musica mientras alguien habla
		duck=d;var i:=AudioServer.get_bus_index("Musica");AudioServer.set_bus_volume_db(i,linear_to_db(maxf(float(G.cfg.music)*.62*(1.-.6*duck),.0001)))
func _cap()->void:
	var n:=cap.get_frames_available();if n<=0:return
	var b:=cap.get_buffer(mini(n,8192));var st:=R/AudioServer.get_mix_rate()
	for v in b:
		acc+=v.x+v.y;an+=1;ph+=st
		if ph>=1.:ph-=1.;S.append(acc*.5/an);acc=0.;an=0
	while S.size()>=N:_frame(S.slice(0,N));S=S.slice(N)
func _frame(s:PackedFloat32Array)->void:
	var m:=0.
	for v in s:m+=v
	m/=N;var e:=0.
	for v in s:e+=(v-m)*(v-m)
	e=sqrt(e/N);nivel=e;var others:=false
	for p in T:if talking(p):others=true
	if e>(.030 if others else .010):hang=9;gain=lerpf(gain,clampf(.16/e,1.,7.),.12) ## puerta de ruido: exige mas voz si ya habla otro, para no devolver eco
	else:hang-=1
	if hang<=0:return
	talk[Net.pid]=Time.get_ticks_msec();var i16:=PackedInt32Array();i16.resize(N)
	for i in N:i16[i]=int(clampf((s[i]-m)*gain,-.98,.98)*32767.)
	Net.voice_out(encode(i16))
func encode(s:PackedInt32Array)->PackedByteArray:
	var o:=PackedByteArray();o.resize(4+N/2);sq=(sq+1)&255;o[0]=sq;o.encode_s16(1,pr);o[3]=ix;var x:=pr;var k:=ix;var lo:=0
	for i in N:
		var st:int=STEP[k];var d:=s[i]-x;var c:=0
		if d<0:c=8;d=-d
		var y:=st>>3
		if d>=st:c|=4;d-=st;y+=st
		if d>=st>>1:c|=2;d-=st>>1;y+=st>>1
		if d>=st>>2:c|=1;y+=st>>2
		x=clampi(x-y if c&8 else x+y,-32768,32767);k=clampi(k+IX[c&7],0,88)
		if i&1:o[4+(i>>1)]=lo|(c<<4)
		else:lo=c
	pr=x;ix=k;return o
static func decode(b:PackedByteArray)->PackedVector2Array:
	var o:=PackedVector2Array();o.resize(N);var x:=b.decode_s16(1);var k:=clampi(b[3],0,88)
	for i in N:
		var c:int=(b[4+(i>>1)]>>(4 if i&1 else 0))&15;var st:int=STEP[k];var y:=st>>3
		if c&4:y+=st
		if c&2:y+=st>>1
		if c&1:y+=st>>2
		x=clampi(x-y if c&8 else x+y,-32768,32767);k=clampi(k+IX[c&7],0,88);var v:=x/32768.;o[i]=Vector2(v,v)
	return o
func voice_in(pid:int,b:PackedByteArray)->void:
	if b.size()!=4+N/2:return
	if not T.has(pid):
		var g:=AudioStreamGenerator.new();g.mix_rate=R;g.buffer_length=.4;var p:=AudioStreamPlayer.new();p.bus="Charla";p.stream=g;add_child(p);p.play();T[pid]={p=p,q=[],n=-1,rx=0}
	var t:Dictionary=T[pid]
	if not talking(pid): ## colchon al empezar a hablar, contra los tirones de la red
		var z:=PackedVector2Array();z.resize(N);t.q=[z,z];t.n=-1
	if t.n>=0 and((b[0]-int(t.n))&255)>128 or b[0]==t.n:return
	t.n=b[0];t.rx+=1;talk[pid]=Time.get_ticks_msec();t.q.append(decode(b));if t.q.size()>8:t.q=t.q.slice(t.q.size()-4)
func drop(pid:int)->void:
	if T.has(pid):T[pid].p.queue_free();T.erase(pid)
