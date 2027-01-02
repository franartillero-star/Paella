extends Node
## Ajustes, partidas guardadas y mandos (tactil, teclado y mando Bluetooth)
const VER:="7.0.0"
const DEF:={vot={},gicam=true,music=.8,sfx=.9,voice=1.,amb=.8,vib=true,op=.6,bs=1.,pos={},shake=true,flash=true,auto=true,dif=1,zoom=1,cal=2,cala=true,cor=true,calle=1,mini=true,name="",sub=true,ses="",ult="",cine=true,fies=0,letra=0,dal=0,boca=0}
enum{ARR=1,ABA=2,IZQ=4,DER=8,ATQ=16,OBJ=32,DON=64,ESQ=128,REL=256,SIG=512,MEN=1024,MAP=2048,ANT=4096,GIR=8192,GII=16384,DUO=32768}
var cfg:=DEF.duplicate(true);var arg:={};var touch:=0;var teje:=Vector2.ZERO;var used_touch:=false;var pad_seen:=false;var bot=null;var best:={}
var taim:=Vector2.ZERO;var tdir:=Vector2.ZERO;var tsol:=0;var tapo:=0 ## apuntar con el dedo: hacia donde, con que se ha soltado y toques cortos
var img:={} ## texturas compartidas
func _ready()->void:
	process_mode=PROCESS_MODE_ALWAYS
	for a in OS.get_cmdline_user_args():
		var q:=a.trim_prefix("--").split("=",true,1);arg[q[0]]=q[1] if q.size()>1 else "1"
	var j=lee("ajustes")
	if j is Dictionary:
		for k in j:cfg[k]=j[k]
	j=lee("marcas")
	if j is Dictionary:best=j
	used_touch=OS.has_feature("mobile") or arg.has("touch")
	Engine.physics_ticks_per_second=60;Engine.max_physics_steps_per_frame=4
func ruta(n:String)->String:return "user://%s%s.json"%[n,arg.get("yo","")]
func lee(n:String):
	if arg.has("limpio"):return null
	for p in[ruta(n),ruta(n)+".bak"]:
		if FileAccess.file_exists(p):
			var j=JSON.parse_string(FileAccess.get_file_as_string(p))
			if j!=null:return j
	return null
func guarda(n:String,d)->bool: ## primero en otro archivo: si el movil se apaga a medias no se pierde la partida
	if arg.has("limpio"):return true
	var p:=ruta(n);var f:=FileAccess.open(p+".tmp",FileAccess.WRITE)
	if f==null:return false
	f.store_string(JSON.stringify(d));f.close()
	var D:=DirAccess.open("user://")
	if FileAccess.file_exists(p):D.rename(p,p+".bak")
	return D.rename(p+".tmp",p)==OK
func borra(n:String)->void:
	for p in[ruta(n),ruta(n)+".bak"]:
		if FileAccess.file_exists(p):DirAccess.remove_absolute(p)
func save()->void:guarda("ajustes",cfg)
func vib(ms:int)->void:
	if cfg.vib and OS.has_feature("mobile"):Input.vibrate_handheld(ms)
func tex(n:String)->Texture2D:
	if not img.has(n):img[n]=load("res://gfx/%s.png"%n)
	return img[n]
const KB:={KEY_W:1,KEY_S:2,KEY_A:4,KEY_D:8,KEY_UP:1,KEY_DOWN:2,KEY_LEFT:4,KEY_RIGHT:8,KEY_J:16,KEY_SPACE:16,KEY_ENTER:16,KEY_K:32,KEY_L:64,KEY_SHIFT:128,KEY_U:256,KEY_I:512,KEY_ESCAPE:1024,KEY_M:2048,KEY_Y:4096,KEY_E:8192,KEY_Q:16384,KEY_O:32768}
const PB:={JOY_BUTTON_A:16,JOY_BUTTON_X:32,JOY_BUTTON_Y:64,JOY_BUTTON_B:128,JOY_BUTTON_RIGHT_SHOULDER:256,JOY_BUTTON_LEFT_SHOULDER:4096,JOY_BUTTON_START:1024,JOY_BUTTON_BACK:2048,JOY_BUTTON_RIGHT_STICK:8192,JOY_BUTTON_LEFT_STICK:16384,JOY_BUTTON_DPAD_UP:1,JOY_BUTTON_DPAD_DOWN:2,JOY_BUTTON_DPAD_LEFT:4,JOY_BUTTON_DPAD_RIGHT:8}
func bits()->int:
	if bot!=null:return bot.b
	var b:=touch
	for k in KB:if Input.is_physical_key_pressed(k):b|=KB[k]
	for d in Input.get_connected_joypads():
		for k in PB:if Input.is_joy_button_pressed(d,k):b|=PB[k];pad_seen=true;used_touch=false
		if Input.get_joy_axis(d,JOY_AXIS_TRIGGER_RIGHT)>.4:b|=SIG
		if Input.get_joy_axis(d,JOY_AXIS_TRIGGER_LEFT)>.4:b|=DON
		var v:=Vector2(Input.get_joy_axis(d,JOY_AXIS_LEFT_X),Input.get_joy_axis(d,JOY_AXIS_LEFT_Y))
		if v.length()>.5:pad_seen=true;used_touch=false;b|=dirb(v)
	return b
static func dirb(v:Vector2)->int:
	var b:=0
	if v.x>.38:b|=8
	if v.x<-.38:b|=4
	if v.y<-.38:b|=1
	if v.y>.38:b|=2
	return b
func eje()->Vector2: ## direccion analogica: 0 parado, 1 a tope
	if bot!=null:return bot.eje
	if teje.length()>.15:return teje
	for d in Input.get_connected_joypads():
		var v:=Vector2(Input.get_joy_axis(d,JOY_AXIS_LEFT_X),Input.get_joy_axis(d,JOY_AXIS_LEFT_Y))
		if v.length()>.25:return v.limit_length(1.)
	var b:=bits();return Vector2(int(b&8>0)-int(b&4>0),int(b&2>0)-int(b&1>0)).normalized()
const TIRO:=["escopeta","garbancera","tirachinas","chancla","petardos","cana_p","farol","levante","poniente"]
func mira()->Vector2: ## adonde apunta (0 no apunta, 1 a tope: dispara)
	if bot!=null:return bot.get("mira") if bot.get("mira")!=null else Vector2.ZERO
	if taim.length()>.2:return taim
	for d in Input.get_connected_joypads():
		var v:=Vector2(Input.get_joy_axis(d,JOY_AXIS_RIGHT_X),Input.get_joy_axis(d,JOY_AXIS_RIGHT_Y))
		if v.length()>.35:pad_seen=true;used_touch=false;return v.limit_length(1.)
	return Vector2.ZERO
func _input(e:InputEvent)->void:
	if e is InputEventScreenTouch and not used_touch and not pad_seen:used_touch=true
