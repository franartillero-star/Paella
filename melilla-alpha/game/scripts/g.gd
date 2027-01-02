extends Node
# Ajustes, partida guardada y mandos
const VER:="1.0.1";const SRV:="" ## direccion del servidor de ranking (https://…). Vacia = sin ranking mundial
const DEF:={music=.8,sfx=.9,voice=1.,vib=true,op=.62,bs=1.,pos={},dif=2,rounds=2,time=99,shake=true,name="",auto=true,srv=""}
var cfg:=DEF.duplicate(true);var sv:={casero=false,arc={},pts={},galeria=[],stats={w=0,l=0,d=0},hist=[],main="fran",avatar=0,rp=1000,uid="",best=0,seen=[],curso="",tok="",jug=0};var arg:={};var main:Node=null
var touch:=0;var pad_seen:=false;var used_touch:=false
func _ready()->void:
	process_mode=PROCESS_MODE_ALWAYS
	for a in OS.get_cmdline_user_args():
		var q:=a.trim_prefix("--").split("=",true,1);arg[q[0]]=q[1] if q.size()>1 else "1"
	var j=_rd("user://ajustes.json")
	if j is Dictionary:
		for k in j:cfg[k]=j[k]
	j=_rd("user://partida.json")
	if j is Dictionary:
		for k in j:sv[k]=j[k]
	if sv.uid=="":
		var c:=Crypto.new();sv.uid=c.generate_random_bytes(8).hex_encode();save()
	used_touch=OS.has_feature("mobile") or arg.has("touch");Engine.physics_ticks_per_second=60;Engine.max_physics_steps_per_frame=4
func _rd(p:String):return JSON.parse_string(FileAccess.get_file_as_string(p)) if FileAccess.file_exists(p) and not arg.has("limpio") else null
func save()->void:
	if arg.has("limpio"):return
	for a in[["user://ajustes.json",cfg],["user://partida.json",sv]]:
		var f:=FileAccess.open(a[0],FileAccess.WRITE)
		if f:f.store_string(JSON.stringify(a[1]))
func name_()->String:return cfg.name if cfg.name!="" else "JUGADOR"
func roster()->Array:return Data.IDS if sv.casero or arg.has("todo") else Data.IDS.slice(0,11)
func vib(ms:int)->void:
	if cfg.vib and OS.has_feature("mobile"):Input.vibrate_handheld(ms)
const K1:={KEY_W:1,KEY_S:2,KEY_A:4,KEY_D:8,KEY_U:16,KEY_I:32,KEY_J:64,KEY_K:128,KEY_O:256,KEY_L:512,KEY_H:1024,KEY_Y:2048,KEY_T:4096}
const K2:={KEY_UP:1,KEY_DOWN:2,KEY_LEFT:4,KEY_RIGHT:8,KEY_KP_4:16,KEY_KP_5:32,KEY_KP_1:64,KEY_KP_2:128,KEY_KP_6:256,KEY_KP_3:512,KEY_KP_0:1024,KEY_KP_ENTER:2048,KEY_KP_ADD:4096}
const PB:={JOY_BUTTON_X:16,JOY_BUTTON_Y:32,JOY_BUTTON_A:64,JOY_BUTTON_B:128,JOY_BUTTON_RIGHT_SHOULDER:256,JOY_BUTTON_LEFT_SHOULDER:2048,JOY_BUTTON_BACK:4096,JOY_BUTTON_DPAD_UP:1,JOY_BUTTON_DPAD_DOWN:2,JOY_BUTTON_DPAD_LEFT:4,JOY_BUTTON_DPAD_RIGHT:8}
func pad(d:int)->int:
	var b:=0
	for k in PB:
		if Input.is_joy_button_pressed(d,k):b|=PB[k]
	if Input.get_joy_axis(d,JOY_AXIS_TRIGGER_RIGHT)>.4:b|=512
	if Input.get_joy_axis(d,JOY_AXIS_TRIGGER_LEFT)>.4:b|=1024
	var v:=Vector2(Input.get_joy_axis(d,JOY_AXIS_LEFT_X),Input.get_joy_axis(d,JOY_AXIS_LEFT_Y))
	if v.length()>.45:
		if v.x>.38:b|=8
		if v.x<-.38:b|=4
		if v.y<-.5:b|=1
		if v.y>.5:b|=2
	return b
func bits(p:int,two:=false)->int:
	var b:=0;var J:=Input.get_connected_joypads()
	for k in(K1 if p==0 else K2):
		if Input.is_physical_key_pressed(k):b|=(K1 if p==0 else K2)[k]
	if p==0 and not two:
		for k in K2:
			if k<=KEY_DOWN and k>=KEY_LEFT and Input.is_physical_key_pressed(k):b|=K2[k]
	if p==0:b|=touch
	# dos jugadores: con un solo mando, el mando es del segundo si el primero juega en pantalla
	for i in J.size():
		var w:=0
		if two:w=i if J.size()>1 else(1 if used_touch else 0)
		if w==p or(not two and p==0):b|=pad(J[i])
	return b
