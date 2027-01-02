class_name Estudio extends Node
## Estudio de grabacion: cada amigo graba sus frases con el micro del movil y sustituyen a la voz de maquina.
## Todo se queda en el movil (user://voces) hasta que alguien decide pasarlo a otro en un fichero.
const DIR:="user://voces";const R:=24000
static var HAY:={};static var _c:={} ## las que ya estan grabadas: id -> true
static func lee_hay()->void:
	HAY={};_c={};var d:=DirAccess.open(DIR)
	if d:for f in d.get_files():if f.ends_with(".wav"):HAY[f.get_basename()]=true
static func mia(id:String)->AudioStream: ## la grabacion de una frase, o nada
	if not HAY.has(id):return null
	if not _c.has(id):
		if _c.size()>60:_c.clear()
		_c[id]=de_wav(FileAccess.get_file_as_bytes("%s/%s.wav"%[DIR,id]))
	return _c[id]
static func de_wav(b:PackedByteArray)->AudioStreamWAV:
	if b.size()<46 or b.slice(0,4).get_string_from_ascii()!="RIFF" or b.size()>4000000:return null
	var s:=AudioStreamWAV.new();s.format=AudioStreamWAV.FORMAT_16_BITS;s.mix_rate=clampi(b.decode_u32(24),8000,48000);s.data=b.slice(44,44+(b.size()-44)/2*2);return s
static func a_wav(x:PackedFloat32Array)->PackedByteArray:
	var n:=x.size();var b:=PackedByteArray();b.resize(44+n*2);var k:="RIFF".to_ascii_buffer();for i in 4:b[i]=k[i]
	b.encode_u32(4,36+n*2);k="WAVEfmt ".to_ascii_buffer();for i in 8:b[8+i]=k[i]
	b.encode_u32(16,16);b.encode_u16(20,1);b.encode_u16(22,1);b.encode_u32(24,R);b.encode_u32(28,R*2);b.encode_u16(32,2);b.encode_u16(34,16);k="data".to_ascii_buffer();for i in 4:b[36+i]=k[i]
	b.encode_u32(40,n*2);for i in n:b.encode_s16(44+i*2,int(clampf(x[i],-.99,.99)*32767.))
	return b
## ---------------------------------------------------------------- las frases de cada uno
const QUE:={ata="Al dar un golpe",car="Al soltar el golpe cargado",don="Al usar su don",dol="Cuando le dan",rel="Cuando le toca salir",ris="Una risa de las suyas",sal="Saludando",que="Quejándose",bai="Bailando",chc="Chocando la mano",vic="Cuando ganáis",ind="Señalando algo"}
static var _f:={};const SUE:=["mata","dolor","caido","cofre","tras_jefe"] ## las charlas que mas se repiten
func lista()->Array:return frases(h) if not cor else frases(h).filter(func(f):return f[3]) ## la corta: gritos, risas y lo de siempre
var cor:=true
static func frases(h:String)->Array: ## [id, texto, cuando se dice]
	if _f.has(h):return _f[h]
	var o:=[];var ya:={};var GR:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://mapa/gritos.json"))
	for k in GR[h]:for i in GR[h][k].size():o.append(["g_%s_%s%d"%[h,k,i],GR[h][k][i],QUE.get(k,""),true])
	for g in[["cha","De charla por la calle"],["esc","En la historia"]]:
		for k in Guion.TX[g[0]]:
			var V_:Array=[] 
			if g[0]=="cha":for d in Guion.TX.cha[k]:V_+=d.l
			else:V_=Guion.TX.esc[k]
			for l in V_:
				var c:="%s|%s"%[h,l[2]]
				if l[0]==h and not ya.has(c) and Snd.V.has(c):ya[c]=1;o.append([Snd.V[c],l[2],g[1],g[0]=="cha" and k in SUE])
	_f[h]=o;return o
static func cuantas(h:String)->int:
	var n:=0
	for f in frases(h):if HAY.has(f[0]):n+=1
	return n
## ---------------------------------------------------------------- grabar
var j:Node;var h:="fran";var q:="";var i:=0;var rec:=false;var S:=PackedFloat32Array();var niv:=0.;var pico:=0.;var cal:=0.;var hab:=false;var cap:AudioEffectCapture=null;var mp:AudioStreamPlayer=null;var oye:AudioStreamPlayer=null;var fake:AudioStream=null;var msg:="";var n:=0
func _ready()->void:
	process_mode=Node.PROCESS_MODE_ALWAYS;lee_hay();oye=AudioStreamPlayer.new();oye.bus="Voces";add_child(oye)
func _bus()->void:
	if AudioServer.get_bus_index("Estudio")>=0:return
	AudioServer.add_bus();var k:=AudioServer.bus_count-1;AudioServer.set_bus_name(k,"Estudio");AudioServer.set_bus_send(k,"Master");cap=AudioEffectCapture.new();cap.buffer_length=1.;AudioServer.add_bus_effect(k,cap);AudioServer.set_bus_mute(k,true)
func empieza()->void:
	if rec:return
	if OS.get_name()=="Android" and not "android.permission.RECORD_AUDIO" in OS.get_granted_permissions():
		if not OS.request_permission("RECORD_AUDIO"):
			var r:Array=await get_tree().on_request_permissions_result
			if not r[1]:msg="Sin permiso para el micro no hay manera. Se da en los ajustes del móvil.";return
	if Voz.mic:Voz.off()
	_bus();oye.stop();Snd.calla();Snd.music("",.15);S=PackedFloat32Array();niv=0.;pico=0.;cal=0.;hab=false;msg="";cap.clear_buffer()
	if mp==null:mp=AudioStreamPlayer.new();mp.bus="Estudio";add_child(mp)
	mp.stream=fake if fake else AudioStreamMicrophone.new();mp.play();rec=true
func para(guarda:=true)->void:
	if not rec:return
	rec=false;mp.stop();mp.stream=null
	if not guarda:return
	var x:=limpia(S,AudioServer.get_mix_rate());S=PackedFloat32Array()
	if x.is_empty():msg="No se ha oído nada. Acércate al micro y prueba otra vez.";return
	DirAccess.make_dir_recursive_absolute(DIR);var id:String=lista()[i][0];var f:=FileAccess.open("%s/%s.wav"%[DIR,id],FileAccess.WRITE)
	if f==null:msg="No hay sitio para guardarla.";return
	f.store_buffer(a_wav(x));f.close();HAY[id]=true;_c.erase(id);msg="Guardada. ¿Te gusta?";suena(id)
func suena(id:String)->void:
	var s:=mia(id);if s==null:s=Snd.st("v/"+id if not id.begins_with("g_") else id)
	if s:oye.stream=s;oye.play()
func _process(dt:float)->void:
	n+=1
	if not rec:return
	var k:=cap.get_frames_available()
	if k>0:
		var b:=cap.get_buffer(k);var o:=S.size();S.resize(o+k);var e:=0.
		for a in k:var v:float=(b[a].x+b[a].y)*.5;S[o+a]=v;e+=v*v
		e=sqrt(e/k);niv=lerpf(niv,e,.5);pico=maxf(pico*.9995,e)
		if e>.02 and e>pico*.25:hab=true;cal=0.
		else:cal+=dt
	if hab and cal>1.1 or S.size()>int(AudioServer.get_mix_rate()*14.):para()
static func limpia(s:PackedFloat32Array,sr:float)->PackedFloat32Array: ## quita el ruido de sala, recorta los silencios, iguala el volumen y deja 24 kHz
	var O:=PackedFloat32Array();var n_:=s.size();if n_<int(sr*.15):return O
	var hp:=1.-exp(-TAU*75./sr);var lp:=1.-exp(-TAU*10500./sr);var b:=s[0];var l1:=0.;var l2:=0.
	for a in n_:b+=(s[a]-b)*hp;l1+=(s[a]-b-l1)*lp;l2+=(l1-l2)*lp;s[a]=l2
	var st:=sr/R;var m:=int(n_/st)-1;O.resize(m)
	for a in m:var p:=a*st;var c:=int(p);O[a]=lerpf(s[c],s[c+1],p-c)
	var H:=R/100;var F:=m/H;var E_:=PackedFloat32Array();E_.resize(F);var mx:=0.
	for f in F:
		var e:=0.;for a in range(f*H,f*H+H):e+=O[a]*O[a]
		E_[f]=sqrt(e/H);mx=maxf(mx,E_[f])
	if mx<.006:return PackedFloat32Array()
	var T_:=E_.duplicate();T_.sort();var ru:=T_[int(F*.12)];var u:=maxf(minf(ru*3.2,mx*.25),mx*.055);var f0:=0;var f1:=F-1
	while f0<F and E_[f0]<u:f0+=1
	while f1>f0 and E_[f1]<u:f1-=1
	if f1-f0<6:return PackedFloat32Array()
	f0=maxi(0,f0-7);f1=mini(F-1,f1+15);var e2:=0.;var c2:=0;for f in range(f0,f1+1):if E_[f]>u:e2+=E_[f]*E_[f];c2+=1
	var g:=.14/maxf(.0005,sqrt(e2/maxi(1,c2)));var o:=O.slice(f0*H,(f1+1)*H);var pu:=1.
	for a in o.size():
		var e:float=E_[mini(F-1,f0+a/H)];pu=lerpf(pu,clampf((e-ru*.9)/maxf(.0001,u-ru*.9),.12,1.),.0022);var v:=o[a]*g*pu
		if absf(v)>.5:v=signf(v)*(.5+.42*tanh((absf(v)-.5)/.42))
		o[a]=v*minf(1.,a/140.)*minf(1.,(o.size()-a)/700.)
	return o
## ---------------------------------------------------------------- pasarlas de un movil a otro
func _paquete(p:String)->bool:
	var z:=ZIPPacker.new();if z.open(p)!=OK:return false
	var t:="Voces de %s para Las Cronicas del Quinto Sello\r\n\r\n"%h.to_upper()
	for f in frases(h):
		if HAY.has(f[0]):z.start_file(f[0]+".wav");z.write_file(FileAccess.get_file_as_bytes("%s/%s.wav"%[DIR,f[0]]));z.close_file();t+="%s: %s\r\n"%[f[0],f[1]]
	z.start_file("frases.txt");z.write_file(t.to_utf8_buffer());z.close_file();z.close();return true
func manda()->void:
	if cuantas(h)==0:msg="Todavía no hay nada grabado de %s."%h.to_upper();return
	var tmp:="user://voces-%s.zip"%h
	if not _paquete(tmp):msg="No se ha podido preparar el fichero.";return
	if DisplayServer.has_feature(DisplayServer.FEATURE_NATIVE_DIALOG_FILE):
		DisplayServer.file_dialog_show("Guardar las voces","","Voces-%s.zip"%h,false,DisplayServer.FILE_DIALOG_MODE_SAVE_FILE,PackedStringArray(["*.zip;Voces;application/zip"]),func(ok:bool,L:PackedStringArray,_k:int):if ok and L.size()>0:_copia(tmp,L[0]))
	else:_copia(tmp,OS.get_system_dir(OS.SYSTEM_DIR_DOWNLOADS).path_join("Voces-%s.zip"%h))
func _copia(a:String,b:String)->void:
	var f:=FileAccess.open(b,FileAccess.WRITE)
	if f==null:msg="Ahí no me dejan guardar. Prueba en otra carpeta.";return
	f.store_buffer(FileAccess.get_file_as_bytes(a));f.close();msg="Guardado. Mándalo por WhatsApp como documento y que le den a TRAER."
func trae()->void:
	if not DisplayServer.has_feature(DisplayServer.FEATURE_NATIVE_DIALOG_FILE):msg="Este aparato no tiene selector de ficheros.";return
	DisplayServer.file_dialog_show("Elegir el fichero de voces","","",false,DisplayServer.FILE_DIALOG_MODE_OPEN_FILE,PackedStringArray(["*.zip;Voces;application/zip"]),func(ok:bool,L:PackedStringArray,_k:int):if ok and L.size()>0:mete(L[0]))
func mete(p:String)->int: ## solo entran grabaciones de frases que existen
	var b:=FileAccess.get_file_as_bytes(p);if b.size()<30 or b.size()>120000000:msg="Ese fichero no es de voces.";return 0
	var f:=FileAccess.open("user://traida.zip",FileAccess.WRITE);f.store_buffer(b);f.close();var z:=ZIPReader.new()
	if z.open("user://traida.zip")!=OK:msg="Ese fichero no es de voces.";return 0
	var bu:={};for x in Dat.HE:for fr in frases(x):bu[fr[0]]=x
	DirAccess.make_dir_recursive_absolute(DIR);var k:=0;var de:=""
	for x in z.get_files():
		var id:=x.get_file().get_basename();if x.get_extension()!="wav" or not bu.has(id):continue
		var w:=z.read_file(x);if de_wav(w)==null:continue
		var s:=FileAccess.open("%s/%s.wav"%[DIR,id],FileAccess.WRITE);if s:s.store_buffer(w);s.close();HAY[id]=true;_c.erase(id);k+=1;de=bu[id]
	z.close();DirAccess.remove_absolute("user://traida.zip")
	msg="Han entrado %d frases de %s."%[k,de.to_upper()] if k>0 else "Ahí dentro no hay voces del juego.";if k>0:h=de
	return k
## ---------------------------------------------------------------- la pantalla
func cierra()->void:
	para(false);q="";msg="";oye.stop()
	if j.jugando:Snd.music("");j.musica()
	else:Snd.music("titulo")
func sale()->void:para(false);oye.stop();q="";msg=""
func _borra()->void:
	for f in frases(h):if HAY.has(f[0]):DirAccess.remove_absolute("%s/%s.wav"%[DIR,f[0]]);HAY.erase(f[0]);_c.erase(f[0])
	msg="Borradas las de %s."%h.to_upper();q=""
func dib(M:Menu)->void:
	M.fondo(.94);var W:=M.size;var x:=W.x*.5
	if q=="graba":_graba(M);return
	M.titulo("GRABAR VUESTRAS VOCES")
	for k in 5:
		var w:String=Dat.HE[k];var r:=Rect2(x-157+k*63.5,24,60,58);var on:=w==h;M.b("h"+w,r,"",func():h=w;msg="";q="",true,(Dat.H[w].col as Color).darkened(.35 if on else .62));T.cara(M,w,r.position+Vector2(13,2),34.,0);T.s(M,(Guion.NOM[w] as String).get_slice(" ",0),r.position+Vector2(30,44),T.ORO if on else T.CRE,0);T.s(M,"%d de %d"%[cuantas(w),frases(w).size()],r.position+Vector2(30,54),T.GRI,0,false)
	if q=="borra":
		T.ml(M,"¿Borrar todo lo grabado de %s? Volverá a sonar la voz de máquina."%h.to_upper(),Vector2(x,104),W.x-60,T.CRE,0);M.b("bs",Rect2(x-90,128,80,20),"SÍ",_borra,true,Color("7c2c40"));M.b("bn",Rect2(x+10,128,80,20),"NO",func():q="",true,Color("2c6048"));return
	T.ml(M,msg if msg!="" else "Que cada uno grabe lo suyo: lee la frase, habla y se para sola. Vale un sitio sin ruido y el móvil a un palmo. Lo que no grabes lo seguirá diciendo la máquina.",Vector2(x,95),W.x-40,T.ORO if msg!="" else T.CRE,0)
	var t:=cuantas(h);var nt:=frases(h).size()
	var co:=frases(h).filter(func(f):return f[3]);var tc:=co.filter(func(f):return HAY.has(f[0])).size()
	M.b("em",Rect2(x-157,123,155,18),"LAS QUE MÁS SUENAN: %d/%d"%[tc,co.size()],_va.bind(true),true,Color("84303c"));M.b("et",Rect2(x+2,123,155,18),"TODAS: %d/%d"%[t,nt],_va.bind(false),true,Color("6c3430"))
	M.b("bo",Rect2(x-157,161,314,17),"BORRARLAS",func():q="borra",t>0,Color("3b414e"))
	M.b("ma",Rect2(x-157,142,155,18),"PASAR A OTRO MÓVIL",manda,t>0,Color("2c4a70"));M.b("tr",Rect2(x+2,142,155,18),"TRAER LAS DE OTRO",trae,true,Color("2c6048"))
	if M.sel=="":M.sel="em"
func _va(c:bool)->void: ## empieza por la primera que falte
	cor=c;q="graba";msg="";i=0;var F:=lista();for f in F.size():if not HAY.has(F[f][0]):i=f;break
func _graba(M:Menu)->void:
	var F:=lista();i=mini(i,F.size()-1);var f:Array=F[i];var W:=M.size;var x:=W.x*.5;var ya:=HAY.has(f[0]);M.titulo("%s · %d DE %d"%[(Guion.NOM[h] as String).get_slice(" ",0),i+1,F.size()])
	T.s(M,f[2],Vector2(x,32),T.GRI,0);T.cara(M,h,Vector2(10,26),44.,1 if oye.playing or rec and niv>.03 and n%16<8 else 0)
	var L:=T.lines("«"+str(f[1])+"»",(W.x-120)*12./15.);for k in L.size():M.draw_string_outline(T.J,Vector2(0,56+k*16-(L.size()-1)*3),L[k],HORIZONTAL_ALIGNMENT_CENTER,W.x,15,3,Color(.04,.06,.09));M.draw_string(T.J,Vector2(0,56+k*16-(L.size()-1)*3),L[k],HORIZONTAL_ALIGNMENT_CENTER,W.x,15,Color.WHITE)
	var y:=W.y-62.
	if rec:
		T.barra(M,Rect2(x-80,y-14,160,8),clampf(sqrt(niv)*2.2,0.,1.),Color("60e090") if niv>.02 else Color("e0a030"));T.s(M,"Habla… se para sola al callarte",Vector2(x,y-20),Color("ff9080") if n%40<26 else T.CRE,0)
	elif msg!="":T.s(M,msg,Vector2(x,y-10),T.ORO,0)
	elif ya:T.s(M,"✓ Ya la tienes grabada",Vector2(x,y-10),Color("60e090"),0)
	M.b("re",Rect2(x-62,y,124,24),"YA ESTÁ" if rec else("OTRA VEZ" if ya else "GRABAR"),func():
		if rec:para()
		else:empieza(),true,Color("c03838") if not rec else Color("84303c"))
	if not rec:draw_circle_(M,Vector2(x-48,y+12))
	M.b("oi",Rect2(x-62,y+28,60,18),"OÍRLA" if ya else "MÁQUINA",suena.bind(f[0]),not rec,Color("2c4a70"));M.b("qu",Rect2(x+2,y+28,60,18),"QUITARLA",func():DirAccess.remove_absolute("%s/%s.wav"%[DIR,f[0]]);HAY.erase(f[0]);_c.erase(f[0]);msg="Quitada.",ya and not rec,Color("3b414e"))
	M.b("an",Rect2(10,y+3,92,22),"‹ ANTERIOR",func():i=wrapi(i-1,0,F.size());msg="";oye.stop(),not rec,Color("3a455e"));M.b("si",Rect2(W.x-102,y+3,92,22),"SIGUIENTE ›",func():i=wrapi(i+1,0,F.size());msg="";oye.stop(),not rec,Color("2c6048") if ya else Color("3a455e"))
	if M.sel=="":M.sel="re"
func draw_circle_(M:Menu,p:Vector2)->void:M.draw_circle(p,4.,Color(1,.9,.9),true,-1.,true)
