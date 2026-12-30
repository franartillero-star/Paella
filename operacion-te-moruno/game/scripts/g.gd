extends Node
## Estado global: ajustes, progreso, controles y tipografias.
var cfg:={music=.8,sfx=.9,voice=.9,fps=60,shake=1.,vib=true,diff=1,nums=true,btn=1.,res=1.}
var prog:={un=1,best={},seen=false,done=false,names={},total=0}
var hero:="veterano";var phase:=1;var ck:={};var test:={};var pads:=false;var team_en:=0.;var _f:={}
func _ready()->void:
	process_mode=Node.PROCESS_MODE_ALWAYS
	for s in OS.get_cmdline_user_args():
		var k:=s.trim_prefix("--").split("=");test[k[0]]=k[1] if k.size()>1 else "1"
	load_all();_map();apply();Input.joy_connection_changed.connect(func(_d,c):pads=c);pads=Input.get_connected_joypads().size()>0
	for id in prog.names:if Data.CH.has(id):Data.CH[id].n=prog.names[id]
func _map()->void: ## teclado y mando Bluetooth
	var J:={atk=[JOY_BUTTON_X],str=[JOY_BUTTON_Y],jump=[JOY_BUTTON_A],dodge=[JOY_BUTTON_B],block=[JOY_BUTTON_LEFT_SHOULDER],grab=[JOY_BUTTON_RIGHT_SHOULDER],team=[JOY_BUTTON_LEFT_STICK,JOY_BUTTON_RIGHT_STICK],pause=[JOY_BUTTON_START],mic=[JOY_BUTTON_BACK],spec=[]}
	var K:={atk=KEY_J,str=KEY_K,jump=KEY_SPACE,dodge=KEY_L,block=KEY_SHIFT,spec=KEY_I,grab=KEY_E,pause=KEY_ESCAPE,team=KEY_O,mic=KEY_M}
	for a in J:
		InputMap.add_action(a,.4)
		for b in J[a]:var e:=InputEventJoypadButton.new();e.button_index=b;InputMap.action_add_event(a,e)
		var k:=InputEventKey.new();k.physical_keycode=K[a];InputMap.action_add_event(a,k)
	var t:=InputEventJoypadMotion.new();t.axis=JOY_AXIS_TRIGGER_RIGHT;t.axis_value=1.;InputMap.action_add_event("spec",t);var t2:=InputEventJoypadMotion.new();t2.axis=JOY_AXIS_TRIGGER_LEFT;t2.axis_value=1.;InputMap.action_add_event("team",t2)
	var A:={ml=[JOY_AXIS_LEFT_X,-1.,KEY_A,KEY_LEFT,JOY_BUTTON_DPAD_LEFT],mr=[JOY_AXIS_LEFT_X,1.,KEY_D,KEY_RIGHT,JOY_BUTTON_DPAD_RIGHT],mu=[JOY_AXIS_LEFT_Y,-1.,KEY_W,KEY_UP,JOY_BUTTON_DPAD_UP],md=[JOY_AXIS_LEFT_Y,1.,KEY_S,KEY_DOWN,JOY_BUTTON_DPAD_DOWN]}
	for a in A:
		InputMap.add_action(a,.2);var m:=InputEventJoypadMotion.new();m.axis=A[a][0];m.axis_value=A[a][1];InputMap.action_add_event(a,m)
		for q in[2,3]:var k:=InputEventKey.new();k.physical_keycode=A[a][q];InputMap.action_add_event(a,k)
		var b:=InputEventJoypadButton.new();b.button_index=A[a][4];InputMap.action_add_event(a,b)
func font(k:="b")->Font:
	if not _f.has(k):_f[k]=load({"b":"res://ui/Bangers-Regular.ttf","o":"res://ui/Oswald.ttf","l":"res://ui/Lobster-Regular.ttf"}[k])
	return _f[k]
func hname(id:String)->String: return Data.CH[id].n if Data.CH.has(id) else(Data.BOSS[id].n if Data.BOSS.has(id) else(Data.EN[id].n if Data.EN.has(id) else id))
func apply()->void: Engine.max_fps=int(cfg.fps);Snd.volumes()
func load_all()->void:
	var c:=ConfigFile.new()
	if c.load("user://partida.cfg")!=OK:return
	for k in cfg:cfg[k]=c.get_value("cfg",k,cfg[k])
	for k in prog:prog[k]=c.get_value("prog",k,prog[k])
	hero=c.get_value("prog","hero","veterano");ck=c.get_value("prog","ck",{});phase=clampi(int(c.get_value("prog","phase",1)),1,10)
	if not Data.CH.has(hero):hero="veterano"
func save()->void:
	if test.has("nosave"):return
	var c:=ConfigFile.new()
	for k in cfg:c.set_value("cfg",k,cfg[k])
	for k in prog:c.set_value("prog",k,prog[k])
	c.set_value("prog","hero",hero);c.set_value("prog","ck",ck);c.set_value("prog","phase",phase);c.save("user://partida.cfg")
func vib(ms:int)->void:
	if cfg.vib and test.is_empty():Input.vibrate_handheld(ms)
