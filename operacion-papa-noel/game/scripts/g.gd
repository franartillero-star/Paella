extends Node
## Estado global: ajustes, progreso, tipografias.
var cfg:={music=.8,sfx=.9,voice=.9,quality=-1,fps=60,shake=1.,vib=true,diff=1,nums=true,scale=1.,btn=1.,aa=1}
var prog:={un=1,best={},seen=false,done=false,names={}}
var hero:="veterano";var phase:=1;var test:={};var pads:=false;var _f:={};var dyn:=1.;var _acc:=0.;var _n:=0;var _good:=0
func _ready()->void:
	process_mode=Node.PROCESS_MODE_ALWAYS
	for s in OS.get_cmdline_user_args():
		var k:=s.trim_prefix("--").split("=");test[k[0]]=k[1] if k.size()>1 else "1"
	load_all();apply();Input.joy_connection_changed.connect(func(_d,c):pads=c);pads=Input.get_connected_joypads().size()>0
	_map()
func _map()->void: ## teclado y mando Bluetooth
	var J:={atk=[JOY_BUTTON_X],str=[JOY_BUTTON_Y],jump=[JOY_BUTTON_A],dodge=[JOY_BUTTON_B],block=[JOY_BUTTON_LEFT_SHOULDER],spec=[JOY_BUTTON_RIGHT_SHOULDER],swap=[JOY_BUTTON_DPAD_UP,JOY_BUTTON_DPAD_RIGHT],grab=[JOY_BUTTON_DPAD_DOWN,JOY_BUTTON_LEFT_STICK],pause=[JOY_BUTTON_START]}
	var K:={atk=KEY_J,str=KEY_K,jump=KEY_SPACE,dodge=KEY_L,block=KEY_SHIFT,spec=KEY_I,swap=KEY_TAB,grab=KEY_E,pause=KEY_ESCAPE,team=KEY_O}
	J.team=[]
	for a in J:
		InputMap.add_action(a)
		for b in J[a]:var e:=InputEventJoypadButton.new();e.button_index=b;InputMap.action_add_event(a,e)
		var k:=InputEventKey.new();k.physical_keycode=K[a];InputMap.action_add_event(a,k)
	var t:=InputEventJoypadMotion.new();t.axis=JOY_AXIS_TRIGGER_RIGHT;t.axis_value=1.;InputMap.action_add_event("team",t)
	var A:={ml=[JOY_AXIS_LEFT_X,-1.,KEY_A],mr=[JOY_AXIS_LEFT_X,1.,KEY_D],mu=[JOY_AXIS_LEFT_Y,-1.,KEY_W],md=[JOY_AXIS_LEFT_Y,1.,KEY_S],cl=[JOY_AXIS_RIGHT_X,-1.,KEY_LEFT],cr=[JOY_AXIS_RIGHT_X,1.,KEY_RIGHT]}
	for a in A:InputMap.add_action(a,.2);var m:=InputEventJoypadMotion.new();m.axis=A[a][0];m.axis_value=A[a][1];InputMap.action_add_event(a,m);var k:=InputEventKey.new();k.physical_keycode=A[a][2];InputMap.action_add_event(a,k)
func font(k:="b")->Font:
	if not _f.has(k):_f[k]=load({"b":"res://ui/Bangers-Regular.ttf","t":"res://ui/MountainsofChristmas-Bold.ttf","o":"res://ui/Oswald.ttf","l":"res://ui/Lobster-Regular.ttf"}[k])
	return _f[k]
func hname(id:String)->String: return prog.names.get(id,Data.CH[id].n)
func quality()->int:
	if test.has("q"):return int(test.q)
	if cfg.quality>=0:return cfg.quality
	# automatico segun RAM y numero de nucleos del movil
	var m:=float(OS.get_memory_info().get("physical",4e9))/1e9
	if RenderingServer.get_current_rendering_method()=="gl_compatibility":return 0
	return 2 if m>7.2 and OS.get_processor_count()>=8 else(1 if m>3.6 else 0)
func apply()->void:
	Engine.max_fps=int(cfg.fps);var v:=get_viewport();v.scaling_3d_scale=[.62,.78,1.][quality()]*float(cfg.scale)*dyn;v.screen_space_aa=Viewport.SCREEN_SPACE_AA_FXAA if cfg.aa==1 else Viewport.SCREEN_SPACE_AA_DISABLED
	if cfg.aa==2:v.msaa_3d=Viewport.MSAA_2X
	else:v.msaa_3d=Viewport.MSAA_DISABLED
	v.positional_shadow_atlas_size=1024;Snd.volumes()
func load_all()->void:
	var c:=ConfigFile.new()
	if c.load("user://partida.cfg")!=OK:return
	for k in cfg:cfg[k]=c.get_value("cfg",k,cfg[k])
	for k in prog:prog[k]=c.get_value("prog",k,prog[k])
	hero=c.get_value("prog","hero","veterano")
	if not Data.CH.has(hero):hero="veterano"
func save()->void:
	if test.has("nosave"):return
	var c:=ConfigFile.new()
	for k in cfg:c.set_value("cfg",k,cfg[k])
	for k in prog:c.set_value("prog",k,prog[k])
	c.set_value("prog","hero",hero);c.save("user://partida.cfg")
func vib(ms:int)->void:
	if cfg.vib and not test.has("bot"):Input.vibrate_handheld(ms)

func _process(dt:float)->void: ## resolucion adaptativa: mantiene los FPS y contiene la temperatura del movil
	if test.size()>0 or get_tree().paused or dt>.4:return
	_acc+=dt/maxf(Engine.time_scale,.05);_n+=1
	if _acc<2.:return
	var f:=_n/_acc;_acc=0.;_n=0;var w:=float(cfg.fps);var o:=dyn
	if f<w*.88:dyn=maxf(.55,dyn-.09);_good=0
	elif f>w*.97:
		_good+=1
		if _good>=8:dyn=minf(1.,dyn+.05);_good=0
	else:_good=0
	if o!=dyn:get_viewport().scaling_3d_scale=[.62,.78,1.][quality()]*float(cfg.scale)*dyn
