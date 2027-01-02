class_name AI
# Rival de la maquina: seis niveles y un caracter propio por luchador. Solo pulsa botones, como una persona.
const NOM:=["MUY FÁCIL","FÁCIL","NORMAL","DIFÍCIL","EXPERTO","MAESTRO"]
#            reaccion bloqueo castigo combo  accion(cada) super
const LV:=[[34,.12,.05,0,46,.1],[26,.28,.15,1,34,.25],[19,.48,.35,2,24,.45],[14,.66,.6,3,17,.7],[10,.80,.8,3,13,.85],[6,.91,.95,4,10,1.]]
# caracter: acercarse, proyectil, saltar, agarrar, esperar, esquivar, provocar
const CH:={fran=[.8,.25,.18,.4,.15,.1,.05],joserra=[.5,.3,.35,.2,.3,.8,.12],nacho=[.35,.4,.1,.3,.7,.1,.03],jose=[.9,.1,.12,.8,.25,.05,.05],joaquin=[.85,.35,.5,.15,.05,.4,.05],mimoun=[.55,.45,.25,.3,.35,.35,.1],habiba=[.65,.45,.15,.5,.3,.1,.02],joni=[.8,.3,.45,.25,.05,.35,.25],issa=[.65,.5,.4,.15,.15,.35,.02],samuel=[.4,.6,.15,.25,.6,.2,.03],vijay=[.6,.5,.3,.2,.3,.25,.08],casero=[.6,.5,.15,.5,.35,.15,.15]}
var id:String;var lv:int;var k:Array;var c:Array;var r:=RandomNumberGenerator.new();var q:=[];var hist:=[];var wait:=0;var bl:=0;var blow:=false;var mode:=0;var mt:=0;var lastm:=-9;var dec:=false;var cmb:=0
func _init(i:String,l:int,sd:int)->void:id=i;lv=clampi(l,0,5);k=LV[lv];c=CH.get(i,CH.fran);r.seed=sd
func press(a:Array)->void:q.append_array(a) # [[bits,frames]...], F/B relativos: 8 adelante, 4 atras
func think(m:Sim,p:int)->int:
	var s:=m.s;var o:=Sim.GN+p*Sim.PN;var e:=Sim.GN+(1-p)*Sim.PN;hist.append([s[e+Sim.ST],s[e+Sim.MV],s[e+Sim.T],s[e+Sim.Y],s[e+Sim.CN]]);if hist.size()>k[0]:hist.pop_front()
	if s[Sim.PH]!=1:q.clear();return 0
	var see:Array=hist[0];var d:=absi(s[e+Sim.X]-s[o+Sim.X])/256;var st:=s[o+Sim.ST];var F:Data.Fighter=m.f[1-p];var me:Data.Fighter=m.f[p];var v:=0;var S:=Sim.S;var free:=st in[S.IDLE,S.WALK,S.BACK,S.CROUCH,S.STAND,S.GUARD]
	# --- defensa
	var danger:=false;var low:=false;var over:=false
	if see[0]==S.ATK and see[1]>=0 and s[e+Sim.ST]==S.ATK and s[e+Sim.T]<=F.mv[s[e+Sim.MV]].last+1 and see[1]==s[e+Sim.MV]:
		var M:Data.Move=F.mv[s[e+Sim.MV]];danger=d<190 or M.mv.size()>0
		for h in M.h:
			if h.lv==2:low=true
			if h.lv==3:over=true
	if s[e+Sim.Y]>40*256 and s[e+Sim.VY]<0 and d<130:danger=true;over=true
	var pj:=false
	for i in Sim.QM:
		var z:=Sim.Q0+i*Sim.QZ
		if s[z+Sim.QON] and s[z+Sim.QOW]!=p and absi(s[z+Sim.QX]-s[o+Sim.X])/256<150 and (s[z+Sim.QX]<s[o+Sim.X])==(s[z+Sim.QVX]>0):pj=true
	if danger or pj:
		if lastm!=s[e+Sim.MV]*100+(1 if pj else 0) or bl<=0:
			lastm=s[e+Sim.MV]*100+(1 if pj else 0);dec=r.randf()<k[1];bl=16
			if dec and free and pj and r.randf()<c[2]*.8 and d>150:q.clear();press([[1|8,4],[0,26]]);bl=30
			elif dec and free and r.randf()<c[5]*.35:q.clear();press([[4,2],[0,2],[4,3],[0,6]])
			elif dec and over and s[e+Sim.Y]>0 and lv>=2 and r.randf()<k[2]:q.clear();press([[256|2,3],[0,12]])
	bl-=1
	if (danger or pj) and dec and q.is_empty():
		blow=low and not over
		if lv<=1 and r.randf()<.3:blow=r.randf()<.5
		return abs_(1024|(2 if blow else 0),s[o+Sim.DIR])
	# --- salir de situaciones
	if st==S.DIZZY:return abs_([4,8,16,0][s[Sim.FR]%4],1)
	if st==S.THROWN and s[o+Sim.SCR]==0 and see[0]==S.ATK and r.randf()<k[1]*.12:return 2048
	if st==S.AHIT:return 16 if lv>=2 and s[Sim.FR]%6==0 and r.randf()<k[1] else 0
	if st==S.DOWN:return 16 if s[Sim.FR]%4==0 and lv>0 else 0
	# --- seguir el combo
	if st==S.ATK and s[o+Sim.CN]==1 and k[3]>0 and s[o+Sim.MV]>=0 and q.is_empty():
		var M:Data.Move=me.mv[s[o+Sim.MV]]
		if cmb!=s[o+Sim.MV]:
			cmb=s[o+Sim.MV]
			if r.randf()<.3+k[3]*.17:
				if s[o+Sim.SM]>=1000 and k[3]>=3 and r.randf()<k[5]*(.5 if s[e+Sim.HP]>350 else 1.):press([[0,1],[512|(2 if s[o+Sim.SM]>=3000 and r.randf()<.6 else(8 if s[o+Sim.SM]>=2000 and r.randf()<.6 else 0)),3]])
				elif s[o+Sim.MV]<17 and M.can:
					if me.p.chain and k[3]>=2 and s[o+Sim.MV] in[0,2]:press([[0,1],[64 if s[o+Sim.MV]==0 else 32,3]])
					elif s[o+Sim.MV] in[0,2,4,6] and k[3]>=2 and r.randf()<.5:press([[0,1],[2|64 if s[o+Sim.MV]>=4 else 16,3],[0,1],[256|_sp(d),3]])
					else:press([[0,1],[256|_sp(d),3]])
	if st!=S.ATK:cmb=-1
	# --- plan
	if not q.is_empty():
		var a:Array=q[0];a[1]-=1
		if a[1]<=0:q.pop_front()
		return abs_(a[0],s[o+Sim.DIR])
	if st==S.AIR:
		if d<95 and s[o+Sim.VY]<300 and r.randf()<.25+lv*.12:press([[128 if r.randf()<.5 else 32,3]])
		return abs_(8 if d>60 else 0,s[o+Sim.DIR])
	if not free:return 0
	wait-=1
	if mt>0:
		mt-=1
		match mode:
			0:v=8
			1:v=4
			2:v=0
			3:v=1024 if d<140 else 4
	if wait<=0:
		wait=int(k[4]*r.randf_range(.6,1.5));var x:=r.randf();var rec:bool=see[0]==S.ATK and see[1]>=0 and see[2]>F.mv[see[1]].last and s[e+Sim.ST]==S.ATK
		if rec and d<150 and r.randf()<k[2]: ## castigar un fallo
			if s[o+Sim.SM]>=1000 and r.randf()<k[5]*.6 and d<120:press([[512|(2 if s[o+Sim.SM]>=3000 else 0),3]])
			else:press([[8,2],[2|128 if d>80 else 32,3]])
		elif s[e+Sim.ST]==S.DIZZY or s[e+Sim.ST]==S.CRUSH:
			if d>75:mode=0;mt=10;wait=6
			else:press([[512|(2 if s[o+Sim.SM]>=3000 else 0),3]] if s[o+Sim.SM]>=1000 and lv>=2 else [[32,3]])
		elif d>230:
			if x<c[1]*(.3+lv*.05) and _pjok(s,p):press([[256|_pj(),3]]);wait+=14
			elif x<c[1]+c[6]*.4 and d>300:press([[4096,3]])
			elif x<.72+c[0]*.2:
				mode=0;mt=r.randi_range(14,34)
				if r.randf()<c[0]*.5:press([[8,2],[0,2],[8,4]])
			else:mode=2 if r.randf()<c[4] else 0;mt=16
		elif d>110:
			if x<c[2]*.45:press([[1|8,4]])
			elif x<c[2]*.45+c[1]*.16 and _pjok(s,p):press([[256|_pj(),3]]);wait+=10
			elif x<.55:press([[8,2],[[128,32,2|128,8|32][r.randi()%4],3]])
			elif x<.6+c[0]*.3:mode=0;mt=r.randi_range(8,20)
			else:mode=3 if r.randf()<c[4] else 1;mt=r.randi_range(8,20)
		else:
			if x<c[3]*(.22+lv*.035):press([[2048|(4 if r.randf()<.4 else 0),3]])
			elif x<.66:press([[[16,64,2|64,32,2|16,2|128,8|32][r.randi()%(3 if lv<1 else 7)],3]])
			elif x<.74:press([[256|_sp(d),3]])
			elif x<.74+c[5]*.14:press([[4,2],[0,2],[4,3]])
			else:mode=3 if r.randf()<.3+c[4] else 1;mt=r.randi_range(6,16)
	return abs_(v,s[o+Sim.DIR])
func _pjok(s:PackedInt32Array,p:int)->bool:
	for i in Sim.QM:
		if s[Sim.Q0+i*Sim.QZ+Sim.QON] and s[Sim.Q0+i*Sim.QZ+Sim.QOW]==p:return false
	return true
func _pj()->int: ## direccion del especial que lanza algo
	var M:Array=Data.get_f(id).mv
	for i in 4:
		if M[17+i].pj.size()>0:return[0,2,4,8][i]
	return 0
func _sp(d:int)->int:
	var o:=[]
	for i in 4:
		var M:Data.Move=Data.get_f(id).mv[17+i]
		if M.cat.size() or M.buf.size() or M.refl.size() and M.h.is_empty():continue
		if M.pj.size()>0 and d<80 and r.randf()<.6:continue
		if M.first>18 and r.randf()<.6:continue
		o.append([0,2,4,8][i])
	return o[r.randi()%o.size()] if o.size() else 0
func abs_(b:int,dir:int)->int:
	if dir>0:return b
	return (b&~12)|(8 if b&4 else 0)|(4 if b&8 else 0)
