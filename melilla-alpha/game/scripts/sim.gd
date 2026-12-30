class_name Sim
# Simulacion determinista del combate: solo enteros, 60 pasos por segundo. Todo el estado vive en "s" (un unico array),
# asi que guardar y restaurar es copiar ese array: es lo que permite el rollback del modo en linea.
const VERS:=1;const FX:=256
enum{FR,PH,PT,TM,RD,FZ,FZP,RNG,W0,W1,WIN,NEED,SHK,TRN,FIRST,SEED,DBL,G17,G18,G19,GN}
enum{CH,X,Y,VX,VY,DIR,ST,T,MV,HP,SM,GG,SD,SDT,HS,STOP,CMB,CDM,JG,CN,HM,BM,BT,INVT,AJ,SCR,KK,WB,TI,ARM,BUF,SCO,FRM,PREV,HK,HS0,PERF,LMV,MAXC,ROLE,HI,PN=72}
enum{QON,QOW,QTY,QX,QY,QVX,QVY,QL,QN,QC,QB,QT,QZ}
const Q0:=GN+PN*2;const QM:=10;const SIZE:=Q0+QZ*QM
enum S{IDLE,WALK,BACK,CROUCH,STAND,PRE,AIR,LAND,DASHF,DASHB,ATK,BSTUN,HSTUN,AHIT,DOWN,UP,DIZZY,THROWN,FLIP,CRUSH,WIN,LOSE,INTRO,GUARD}
# entradas
const U:=1;const D:=2;const L:=4;const R:=8;const LP:=16;const HPB:=32;const LK:=64;const HKB:=128;const SP:=256;const SU:=512;const BK:=1024;const GR:=2048;const TA:=4096
const BTN:=LP|HPB|LK|HKB|SP|SU|GR|TA
# eventos para la presentacion
enum E{HIT,BLOCK,COUNTER,JUMP,LAND,DASH,MOVE,FLASH,PROJ,PDIE,WALL,GROUND,TECH,CATCH,ARMOR,DIZZY,CRUSH,KO,ROUND,FIGHT,WIN,REFL,SHAKE,STEP,BOOM,THROW,TIME,RECOV,BUFF}
const GRAV:=192;const SW:=500*256;const HALF:=24*256;const VIEW:=590*256;const LIFE:=1000;const GMAX:=1000;const SMAX:=3000
var s:PackedInt32Array;var f:=[null,null];var ev:=[];var quiet:=false
func setup(a:String,b:String,seed_:int=1,need:int=2,sec:int=99)->void:
	f=[Data.get_f(a),Data.get_f(b)];s=PackedInt32Array();s.resize(SIZE);s[RNG]=seed_*7919+13;s[SEED]=seed_;s[NEED]=need;s[TM]=sec*60;s[G17]=sec*60;s[GN+CH]=Data.IDS.find(a);s[GN+PN+CH]=Data.IDS.find(b);reset_round(true)
func reset_round(first:bool)->void:
	s[RD]+=1;s[TM]=s[G17];s[PH]=0;s[PT]=0;s[FZ]=0;s[SHK]=0;s[FIRST]=0
	for i in QM:s[Q0+i*QZ+QON]=0
	for p in 2:
		var o:=GN+p*PN;var c:=s[o+CH];var sm:=s[o+SM];var sc:=s[o+SCO];var mc:=s[o+MAXC];var hp:=s[o+HP];var role:=s[o+ROLE]
		for i in range(1,PN):s[o+i]=0
		s[o+CH]=c;s[o+SM]=sm;s[o+SCO]=sc;s[o+MAXC]=mc;s[o+ROLE]=role;s[o+HP]=LIFE;s[o+GG]=GMAX;s[o+X]=(-115 if p==0 else 115)*FX;s[o+DIR]=1 if p==0 else -1;s[o+MV]=-1;s[o+ST]=S.INTRO if first else S.IDLE;s[o+PERF]=1
		if role==1 and not first:s[o+HP]=hp
		sprite(o,f[p])
func save()->PackedInt32Array:return s.duplicate()
func load_state(a:PackedInt32Array)->void:s=a.duplicate()
func check()->int:return hash(s)
func rnd(n:int)->int:
	s[RNG]=(s[RNG]*1103515245+12345)&0x7fffffff;return (s[RNG]>>12)%n
func emit(a:Array)->void:
	if not quiet:ev.append(a)
# ------------------------------------------------------------------ entradas
func rel(o:int,i:int)->int:
	var r:=i&~(L|R)
	if i&L and not i&R:r|=(4 if s[o+DIR]>0 else 8)
	elif i&R and not i&L:r|=(8 if s[o+DIR]>0 else 4)
	if r&U and r&D:r&=~D
	return r
func hist(o:int,k:int)->int:return s[o+HI+((s[FR]-k)&31)]
func dirn(v:int)->int:
	var x:=1 if v&8 else(-1 if v&4 else 0);var y:=1 if v&1 else(-1 if v&2 else 0);return 5+x+y*3
func motion(o:int,q:Array,win:int)->bool:
	var i:=q.size()-1
	for k in win:
		if dirn(hist(o,k))==q[i]:
			i-=1
			if i<0:return true
	return false
func read(o:int,i:int)->void:
	var r:=rel(o,i);var pr:=(i&BTN)&~s[o+PREV];s[o+PREV]=i&BTN;s[o+HI+(s[FR]&31)]=r
	if s[o+BT]>0:s[o+BT]-=1
	if s[o+BT]==0:s[o+BM]=0
	if pr==0:return
	var b:=0;var h:=0
	if pr&TA:b=1000+Data_taunt
	if pr&(LP|LK|HPB|HKB):b=pr&(LP|LK|HPB|HKB)
	if (r&LP and r&LK and pr&(LP|LK)) or pr&GR:b=1000+13
	if pr&(LP|HPB|LK|HKB):
		var pun:=pr&(LP|HPB);h=4 if pr&(HPB|HKB) else 0
		if motion(o,[2,3,6,2,3,6],34) and s[o+SM]>=1000:b=2003 if(r&HPB and r&HKB) else(2001 if pun else 2002)
		elif motion(o,[6,2,3],16):b=1000+18+(h+3 if h else 0)
		elif motion(o,[2,3,6],15):b=1000+(17 if pun else 20)+(h+3 if h else 0)
		elif motion(o,[2,1,4],15):b=1000+19+(h+3 if h else 0)
	if pr&SP:h=7 if r&(HPB|HKB) else 0;b=1000+(20 if r&8 else(18 if r&2 else(19 if r&4 else 17)))+h
	if pr&SU:b=2002 if r&8 else(2003 if r&2 else 2001)
	if b:s[o+BM]=b;s[o+BT]=7
const Data_taunt:=16
# ------------------------------------------------------------------ paso
func step(i0:int,i1:int)->void:
	s[FR]+=1;var a:=GN;var b:=GN+PN;read(a,i0);read(b,i1)
	if s[SHK]>0:s[SHK]-=1
	if s[FZ]>0:s[FZ]-=1;return
	s[PT]+=1;phase(a,b)
	if s[PH]==2 and s[PT]<70 and s[FR]&1:return
	for p in 2:
		var o:=GN+p*PN
		if s[o+STOP]>0:s[o+STOP]-=1
		else:tick(p,o,GN+(1-p)*PN)
	for p in 2:
		var o:=GN+p*PN
		if s[o+ST]==S.ATK and not f[p].mv[s[o+MV]].scr.is_empty():carry(p,o,GN+(1-p)*PN)
	bounds(a,b);projs();strikes()
	for p in 2:sprite(GN+p*PN,f[p])
func phase(a:int,b:int)->void:
	match s[PH]:
		0:
			var n:=0
			if s[RD]==1:n=maxi(f[0].an[Data.INTRO].size(),f[1].an[Data.INTRO].size())+6
			if s[PT]==n+1:emit([E.ROUND,0,s[RD]])
			if s[PT]==n+62:emit([E.FIGHT,0,0])
			if s[PT]>=n+74:s[PH]=1;s[PT]=0
		1:
			if s[TRN]==0 and s[TM]>0 and s[G17]<59000:s[TM]-=1
			if s[a+HP]<=0 or s[b+HP]<=0:s[PH]=2;s[PT]=0;s[WIN]=2 if s[a+HP]<=0 and s[b+HP]<=0 else(1 if s[a+HP]<=0 else 0);emit([E.KO,s[WIN],0])
			elif s[TM]==0:s[PH]=2;s[PT]=70;s[WIN]=2 if s[a+HP]==s[b+HP] else(0 if s[a+HP]>s[b+HP] else 1);emit([E.TIME,s[WIN],0])
		2:
			if s[PT]>130 and settled(a) and settled(b) or s[PT]>420:
				s[PH]=3;s[PT]=0
				if s[WIN]!=1:s[W0]+=1
				if s[WIN]!=0:s[W1]+=1
				for p in 2:
					var o:=GN+p*PN
					if s[o+HP]>0:setst(o,S.LOSE if s[WIN]==1-p or s[WIN]==2 else S.WIN);s[o+VX]=0
					if s[WIN]==p:s[o+SCO]+=s[o+HP]*10+s[TM]/6+(3000 if s[o+PERF] else 0)
				emit([E.WIN,s[WIN],s[GN+PN*s[WIN]+PERF] if s[WIN]<2 else 0])
		3:
			if s[PT]>170:
				var fin:=s[W0]>=s[NEED] or s[W1]>=s[NEED]
				if fin and s[W0]==s[W1]:s[NEED]+=1;fin=false
				if fin:s[PH]=4;s[PT]=0
				else:reset_round(false)
func settled(o:int)->bool:return s[o+ST] in[S.IDLE,S.CROUCH,S.DOWN,S.WIN,S.LOSE,S.WALK,S.BACK,S.GUARD] and s[o+Y]==0
func setst(o:int,st:int)->void:s[o+ST]=st;s[o+T]=0
func neutral(o:int)->void:
	s[o+MV]=-1;s[o+VX]=0;s[o+CN]=0;s[o+HM]=0;s[o+ARM]=0;setst(o,S.CROUCH if hist(o,0)&2 and s[PH]==1 else S.IDLE)
	if s[o+ST]==S.CROUCH:s[o+T]=4
func face(o:int,e:int)->void:
	if s[o+X]!=s[e+X]:s[o+DIR]=1 if s[e+X]>s[o+X] else -1
# ------------------------------------------------------------------ luchador
func tick(p:int,o:int,e:int)->void:
	var c:Data.Fighter=f[p];var h:=hist(o,0);var st:=s[o+ST];s[o+T]+=1;var t:=s[o+T];var ctl:=s[PH]==1 and s[o+HP]>0
	if s[o+INVT]>0:s[o+INVT]-=1
	if s[o+TI]>0:s[o+TI]-=1
	if s[o+BUF]>0:s[o+BUF]-=1
	if s[o+SDT]>0:s[o+SDT]-=1
	elif s[o+SD]>0 and st!=S.DIZZY:s[o+SD]=maxi(0,s[o+SD]-3)
	if st!=S.BSTUN and st!=S.GUARD and s[o+GG]<GMAX and s[FR]%2==0:s[o+GG]+=1+int(s[o+BUF]>0)*2
	if not st in[S.HSTUN,S.AHIT,S.THROWN,S.DIZZY]:
		if s[e+CMB]>0 and s[o+STOP]==0:s[e+CMB]=0;s[e+CDM]=0
		if s[o+Y]==0:s[o+JG]=0
	match st:
		S.IDLE,S.WALK,S.BACK,S.CROUCH,S.STAND,S.GUARD:
			face(o,e);s[o+AJ]=0
			if not ctl:
				s[o+VX]=0
				if st!=S.IDLE and st!=S.CROUCH or st==S.CROUCH:
					if st!=S.IDLE:setst(o,S.IDLE)
			elif not act(p,o,e,0):ground(p,o,e,h)
		S.PRE:
			s[o+VX]=0
			if t>=4:
				setst(o,S.AIR);s[o+VY]=c.p.jv;s[o+VX]=(c.p.jx if s[o+KK]==1 else(-c.p.jx*9/10 if s[o+KK]==-1 else 0))*s[o+DIR];emit([E.JUMP,p,0])
		S.AIR,S.FLIP:
			fly(o)
			if s[o+Y]<=0 and s[o+VY]<0:land(p,o,3)
			elif st==S.FLIP:
				if t>=22:setst(o,S.AIR)
			elif ctl:
				if c.p.dj and s[o+AJ]==0 and t>7 and h&1 and not hist(o,1)&1:s[o+AJ]=1;s[o+VY]=c.p.jv*17/20;s[o+VX]=(c.p.jx if h&8 else(-c.p.jx if h&4 else 0))*s[o+DIR];s[o+T]=0;emit([E.JUMP,p,1])
				else:act(p,o,e,1)
		S.LAND:
			s[o+VX]=0
			if t>=s[o+HS0]:neutral(o)
		S.DASHF:
			s[o+VX]=c.p.dfv*s[o+DIR] if t<c.p.dft-3 else s[o+VX]*2/3
			if t>2 and ctl and act(p,o,e,0):pass
			elif t>=c.p.dft:neutral(o)
		S.DASHB:
			s[o+VX]=c.p.dbv*s[o+DIR] if t<c.p.dbt-4 else s[o+VX]*2/3
			if t>=c.p.dbt:neutral(o)
		S.ATK:attack(p,o,e,c,t)
		S.BSTUN:
			s[o+VX]=s[o+VX]*7/8
			if s[o+Y]>0:
				fly(o)
				if s[o+Y]<=0:s[o+Y]=0;s[o+VY]=0
			if ctl and s[o+BM]>=1017 and s[o+BM]<2000 and h&8 and s[o+Y]==0 and s[o+SM]>=(500 if c.p.gc else 1000):
				s[o+SM]-=500 if c.p.gc else 1000;s[o+BM]=0;face(o,e);start(p,o,18);s[o+INVT]=14;s[FZ]=12;s[FZP]=p;emit([E.FLASH,p,18,1])
			elif t>=s[o+HS]:s[o+TI]=6;(setst(o,S.AIR) if s[o+Y]>0 else neutral(o))
		S.HSTUN:
			s[o+VX]=s[o+VX]*7/8
			if t>=s[o+HS]:
				s[o+TI]=8
				if s[o+SD]>=c.p.st and s[o+HP]>0:s[o+SD]=0;setst(o,S.DIZZY);s[o+HS]=170;emit([E.DIZZY,p,0])
				else:neutral(o)
		S.AHIT:airhit(p,o,e,c,t,ctl)
		S.DOWN:
			s[o+VX]=s[o+VX]*4/5
			if s[o+HP]>0 and t>=(12 if s[o+PREV]&(BTN) else 26):setst(o,S.UP)
		S.UP:
			face(o,e);s[o+VX]=0
			if t>=c.an[Data.GETUP].size():s[o+INVT]=3;s[o+TI]=9;neutral(o)
		S.DIZZY:
			s[o+VX]=0
			if h!=hist(o,1):s[o+HS]-=3
			if t>=s[o+HS]:neutral(o)
		S.CRUSH:
			s[o+VX]=s[o+VX]*7/8
			if t>=s[o+HS]:s[o+GG]=GMAX;neutral(o)
		S.WIN,S.LOSE,S.INTRO:
			s[o+VX]=0
			if st==S.INTRO and s[PH]==0 and t>=c.an[Data.INTRO].size():setst(o,S.IDLE)
		S.THROWN:pass
	s[o+X]+=s[o+VX]
func fly(o:int)->void:s[o+Y]+=s[o+VY];s[o+VY]-=GRAV
func land(p:int,o:int,n:int)->void:s[o+Y]=0;s[o+VY]=0;s[o+VX]=0;s[o+MV]=-1;s[o+CN]=0;s[o+HM]=0;setst(o,S.LAND);s[o+HS0]=n;emit([E.LAND,p,0])
func tap2(o:int,d:int)->bool:
	if not hist(o,0)&d or hist(o,1)&d:return false
	var g:=false
	for k in range(1,12):
		var v:=hist(o,k)&15
		if not g:
			if v==0:g=true
			elif v&d:return false
		elif v==d:return true
	return false
func ground(p:int,o:int,e:int,h:int)->void:
	var c:Data.Fighter=f[p];var st:=s[o+ST]
	if h&1:s[o+KK]=1 if h&8 else(-1 if h&4 else 0);setst(o,S.PRE);s[o+VX]=0;return
	var thr:bool=(s[e+ST]==S.ATK and s[e+MV]>=0 and s[e+T]<f[1-p].mv[s[e+MV]].last+2 and absi(s[o+X]-s[e+X])<150*FX) or near_proj(p,o);var gd:bool=bool(h&BK) or(thr and h&4)
	if gd:
		s[o+VX]=0
		if st!=S.GUARD or (s[o+HK]==1)!=bool(h&2):setst(o,S.GUARD)
		s[o+HK]=1 if h&2 else 0;return
	if h&2:
		s[o+VX]=0
		if st!=S.CROUCH:setst(o,S.CROUCH)
		return
	if st==S.CROUCH:setst(o,S.STAND)
	if tap2(o,8):setst(o,S.DASHF);emit([E.DASH,p,0]);return
	if tap2(o,4):setst(o,S.DASHB);s[o+INVT]=c.p.dbi;emit([E.DASH,p,1]);return
	if h&8:
		if st!=S.WALK:setst(o,S.WALK)
		s[o+VX]=c.p.wf*s[o+DIR]
	elif h&4:
		if st!=S.BACK:setst(o,S.BACK)
		s[o+VX]=-c.p.wb*s[o+DIR]
	else:
		s[o+VX]=0
		if s[o+ST]!=S.IDLE and not(s[o+ST]==S.STAND and s[o+T]<5):setst(o,S.IDLE)
	if(s[o+ST]==S.WALK or s[o+ST]==S.BACK) and s[o+T]%20==10:emit([E.STEP,p,0])
func near_proj(p:int,o:int)->bool:
	for i in QM:
		var q:=Q0+i*QZ
		if s[q+QON] and s[q+QOW]!=p and absi(s[q+QX]-s[o+X])<130*FX:return true
	return false
# decide si hay un movimiento pedido y arranca. air: 0 suelo, 1 aire, 2 cancelacion
func act(p:int,o:int,e:int,mode:int)->bool:
	var b:=s[o+BM]
	if b==0:return false
	var h:=hist(o,0);var c:Data.Fighter=f[p];var m:=-1
	if b>=2000:
		if mode==1:return false
		var lv:=b-2000
		while lv>0 and s[o+SM]<lv*1000:lv-=1
		if lv==0:s[o+BM]=0;return false
		m=20+lv
	elif b>=1000:
		m=b-1000
		if mode==1:return false
		if mode==2 and m<17:return false
		if m==13 and h&4:s[o+KK]=1
		elif m==13:s[o+KK]=0
	else:
		var hv:=b&(HPB|HKB);var k:=b&(LK|HKB);var i:=(1 if hv else 0)+(2 if k and not b&(LP|HPB) else 0)
		if mode==1:m=8+i
		elif mode==2:m=-1
		else:
			m=(4 if h&2 else 0)+i
			if m==1 and h&8:m=12
	if m<0:return false
	var M:Data.Move=c.mv[m]
	if not M.pj.is_empty() and M.cost==0:
		for i in QM:
			if s[Q0+i*QZ+QON] and s[Q0+i*QZ+QOW]==p:return false
	if M.cost>0:s[o+SM]-=M.cost*1000
	start(p,o,m)
	return true
func start(p:int,o:int,m:int)->void:
	var M:Data.Move=f[p].mv[m];s[o+BM]=0;s[o+MV]=m;s[o+CN]=0;s[o+HM]=0;s[o+ARM]=M.arm[2] if M.arm.size() else 0
	if s[o+Y]==0:s[o+VX]=0
	setst(o,S.ATK);s[o+LMV]=m
	if m>=17 and M.cost==0 and M.scr.is_empty():s[o+SM]=mini(SMAX,s[o+SM]+18)
	if M.flash:s[FZ]=M.flash;s[FZP]=p;emit([E.FLASH,p,m,M.cost])
	emit([E.MOVE,p,m])
func attack(p:int,o:int,e:int,c:Data.Fighter,t:int)->void:
	var M:Data.Move=c.mv[s[o+MV]];var m:=s[o+MV]
	if M.air:
		fly(o)
		if s[o+Y]<=0 and s[o+VY]<0:land(p,o,5);return
	else:
		for v in M.mv:
			if v[0]==t-1:s[o+VX]=v[1]*s[o+DIR]
	if M.turn==t:face(o,e)
	for v in M.pj:
		if v[0]==t:spawn(p,o,v[1])
	if M.shake.size() and M.shake[0]==t:s[SHK]=M.shake[1];emit([E.SHAKE,p,M.shake[1]])
	if M.buf.size() and M.buf[0]==t:s[o+BUF]=M.buf[2];emit([E.BUFF,p,0])
	if M.taunt and t==M.tot-4:s[o+SM]=mini(SMAX,s[o+SM]+120)
	# agarres
	if M.thr.size() and t>=M.thr[0] and t<=M.thr[1] and s[PH]==1:
		var es:=s[e+ST]
		if absi(s[o+X]-s[e+X])<=M.thr[2]*FX+HALF/4 and s[e+Y]==0 and s[e+INVT]==0 and s[e+TI]==0 and not es in[S.HSTUN,S.BSTUN,S.AHIT,S.DOWN,S.UP,S.THROWN,S.PRE,S.AIR,S.FLIP] and not immune(1-p,e,2):
			var to:int=M.thr[3]
			if m==13 and s[o+KK]==1:to=15
			grab(p,o,e,to,M.thr[4]);return
	# cancelaciones
	if s[PH]==1 and s[o+CN]>0 and s[o+HP]>0:
		var win:=t<=M.last+9
		if win and M.can:
			if act(p,o,e,2):return
			if c.p.chain or m in[0,2,4,6]:
				if chain(p,o,m):return
			if m==5 and s[o+CN]==1 and hist(o,0)&1:s[o+KK]=1;s[o+MV]=-1;setst(o,S.PRE);return
		elif win and M.air==0 and m>=17 and M.cost==0 and s[o+BM]>=2000:
			if act(p,o,e,2):return
		elif win and M.air and c.p.chain and s[o+BM]>0 and s[o+BM]<1000:
			var q:=airbtn(s[o+BM])
			if q>m:start(p,o,q);return
	if t>=M.tot:
		if M.air:s[o+MV]=-1;setst(o,S.AIR);s[o+T]=14
		else:
			if not M.scr.is_empty():face(o,e)
			neutral(o)
func airbtn(b:int)->int:return 8+(1 if b&(HPB|HKB) else 0)+(2 if b&(LK|HKB) and not b&(LP|HPB) else 0)
func chain(p:int,o:int,m:int)->bool:
	var b:=s[o+BM]
	if b==0 or b>=1000:return false
	var low:=bool(hist(o,0)&2);var i:=(1 if b&(HPB|HKB) else 0)+(2 if b&(LK|HKB) and not b&(LP|HPB) else 0);var n:=(4 if low else 0)+i;var ord:=[0,2,1,3]
	if f[p].p.chain:
		if ord[n&3]<=ord[m&3]:return false
	elif i&1 or s[o+KK]>=2 and false:return false
	if n==m and s[o+T]<f[p].mv[m].last+3:return false
	start(p,o,n);return true
# ------------------------------------------------------------------ agarres con guion
func grab(p:int,o:int,e:int,to:int,ut:int)->void:
	start(p,o,to);s[o+VX]=0;s[e+VX]=0;s[e+VY]=0;s[e+MV]=-1;s[e+INVT]=0;setst(e,S.THROWN);s[e+SCR]=ut;s[e+DIR]=-s[o+DIR];s[e+CN]=0;s[e+HM]=0;emit([E.THROW,p,to])
func carry(p:int,o:int,e:int)->void:
	if s[e+ST]!=S.THROWN or s[o+STOP]>0:return
	var M:Data.Move=f[p].mv[s[o+MV]];var t:=s[o+T];var sc:=M.scr
	if s[e+SCR]==0 and t<9 and s[e+BM]==1013:
		neutral(o);neutral(e);s[o+VX]=-1600*s[o+DIR];s[e+VX]=1600*s[o+DIR];setst(o,S.HSTUN);setst(e,S.HSTUN)
		for q in[o,e]:s[q+HS]=16;s[q+HS0]=16;s[q+HK]=0
		s[e+Y]=0;s[e+BM]=0;emit([E.TECH,p,0]);return
	var a:Array=sc.vp[0];var b:Array=a
	for v in sc.vp:
		if v[0]<=t:a=v;b=v
		else:b=v;break
	var u:=0;var n:=maxi(1,b[0]-a[0])
	if b[0]>a[0]:u=t-a[0]
	s[e+X]=s[o+X]+(a[1]+(b[1]-a[1])*u/n)*s[o+DIR];s[e+Y]=maxi(0,a[2]+(b[2]-a[2])*u/n);s[e+KK]=a[3];s[e+DIR]=-s[o+DIR]
	for v in sc.hits:
		if v[0]==t:
			var d:=dmg(p,o,e,v[1],1 if M.cost>0 or M.cine else 0);s[o+CMB]+=1;s[o+MAXC]=maxi(s[o+MAXC],s[o+CMB]);hurt(p,o,e,d);s[o+STOP]=[4,8,3,14,14,8][mini(v[2],5)];emit([E.HIT,p,v[2],s[e+X],s[e+Y]+90*FX,d,s[o+CMB],0])
			if M.steal:var k:=mini(M.steal*10,s[e+SM]);s[e+SM]-=k;s[o+SM]=mini(SMAX,s[o+SM]+k)
	if t>=sc.rel:s[e+Y]=maxi(s[e+Y],8*FX);throw_air(e,sc.vx*s[o+DIR],sc.vy,2);s[e+JG]=5;s[e+INVT]=0
func throw_air(e:int,vx:int,vy:int,k:int)->void:setst(e,S.AHIT);s[e+VX]=vx;s[e+VY]=vy;s[e+KK]=k;s[e+HS]=40;s[e+MV]=-1;s[e+WB]=0
# ------------------------------------------------------------------ golpes
func immune(p:int,o:int,mask:int)->bool:
	if s[o+INVT]>0:return true
	if s[o+ST]==S.ATK:
		for v in f[p].mv[s[o+MV]].inv:
			if s[o+T]>=v[0] and s[o+T]<=v[1] and v[2]&mask:return true
	return false
func over(ax0:int,ay0:int,ax1:int,ay1:int,e:int,p:int)->int:
	var F:PackedInt32Array=f[p].fr[s[e+FRM]];var d:=s[e+DIR];var ex:=s[e+X]/FX;var ey:=s[e+Y]/FX
	for i in 3:
		var k:=6+i*4;var x0:=ex+(F[k] if d>0 else -F[k+2]);var x1:=ex+(F[k+2] if d>0 else -F[k])
		if ax0<x1 and ax1>x0 and ay0<ey+F[k+3] and ay1>ey+F[k+1]:return i+1
	return 0
func strikes()->void:
	if s[PH]>2:return
	var todo:=[]
	for p in 2:
		var o:=GN+p*PN;var e:=GN+(1-p)*PN
		if s[o+ST]!=S.ATK or s[o+STOP]>0 and s[o+CN]>0:continue
		var M:Data.Move=f[p].mv[s[o+MV]];var t:=s[o+T];var d:=s[o+DIR];var ox:=s[o+X]/FX;var oy:=s[o+Y]/FX
		for i in M.h.size():
			var h:Dictionary=M.h[i]
			if t<h.t0 or t>h.t1 or s[o+HM]&(1<<i):continue
			var b:Array=h.b;var x0:int=ox+(b[0] if d>0 else -b[2]);var x1:int=ox+(b[2] if d>0 else -b[0]);var w:=over(x0,oy+b[1],x1,oy+b[3],e,1-p)
			if w:todo.append([p,o,e,h,i,clampi((x0+x1)/2,s[e+X]/FX-20,s[e+X]/FX+20)*FX,(oy+(b[1]+b[3])/2)*FX])
	for q in todo:resolve(q[0],q[1],q[2],q[3],q[4],q[5],q[6])
func can_block(p:int,e:int,h:Dictionary)->int:
	var st:=s[e+ST];var v:=hist(e,0)
	if s[PH]!=1 or not(v&4 or v&BK):return 0
	if s[e+Y]>0:return 3 if st==S.AIR or st==S.BSTUN else 0
	if not st in[S.IDLE,S.WALK,S.BACK,S.CROUCH,S.STAND,S.BSTUN,S.GUARD]:return 0
	if v&2:return 2 if h.lv!=3 else 0
	return 1 if h.lv!=2 else 0
func resolve(p:int,o:int,e:int,h:Dictionary,i:int,hx:int,hy:int)->void:
	var r:=hit(p,o,e,h,hx,hy,false)
	if r<0:return
	s[o+HM]|=1<<i
	if r==0:s[o+CN]=2;s[o+STOP]=h.hp
	elif r==1:
		s[o+CN]=1;s[o+STOP]=h.hp
		if h.to>=0 and s[e+HP]>0:grab(p,o,e,h.to,1);s[o+STOP]=0;s[e+STOP]=0
	elif r==2:s[o+STOP]=h.hp+4
	if r<=1 and s[o+Y]==0 and absi(s[e+X])>=SW-HALF-512:s[o+VX]=-h.ps*s[o+DIR]*(1 if f[p].mv[s[o+MV]].cost==0 else 0);s[e+VX]=0
# devuelve -1 no conecta, 0 bloqueado, 1 golpe, 2 parado con contra, 3 armadura
func hit(p:int,o:int,e:int,h:Dictionary,hx:int,hy:int,pj:bool)->int:
	var v:=1-p;var st:=s[e+ST];var c:Data.Fighter=f[v]
	if st in[S.THROWN,S.DOWN,S.UP,S.WIN,S.LOSE,S.INTRO] or immune(v,e,4 if pj else 1) or s[e+HP]<=0:return -1
	if st==S.FLIP:return -1
	var sup:bool=not pj and f[p].mv[s[o+MV]].cost>0 or pj and h.st>0
	if st==S.AHIT and not sup and s[e+JG]+h.j>8:return -1
	if st==S.ATK:
		var M:Data.Move=c.mv[s[e+MV]]
		if M.cat.size() and s[e+T]>=M.cat[0] and s[e+T]<=M.cat[1] and s[PH]==1:
			emit([E.CATCH,v,0,hx,hy]);face(e,o);s[FZ]=10;s[FZP]=v
			if M.cat[3] or not c.mv[M.cat[2]].scr.is_empty():
				if pj or s[o+Y]>0:start(v,e,17+(0));s[e+INVT]=12
				else:s[o+STOP]=0;grab(v,e,o,M.cat[2],1)
			else:start(v,e,M.cat[2]);s[e+INVT]=10
			return 2
		if M.arm.size() and s[e+ARM]>0 and s[e+T]>=M.arm[0] and s[e+T]<=M.arm[1] and not(sup and s[e+ARM]<5):
			s[e+ARM]-=1;s[e+STOP]=6;var dd:int=maxi(1,h.d*c.p.df/200);s[e+HP]=maxi(1,s[e+HP]-dd);s[e+PERF]=0;emit([E.ARMOR,v,0,hx,hy]);return 3
	var bl:=can_block(v,e,h);var dir:=s[o+DIR] if not pj else(1 if s[e+X]>=s[o+X] else -1)
	if pj:dir=h.dir
	if bl:
		var chip:int=h.d/10 if pj or s[o+MV]>=17 else 0;s[e+HP]=maxi(1,s[e+HP]-chip) if s[e+HP]>chip else maxi(1,s[e+HP]);s[e+GG]-=h.g*7*(2 if bl==3 else 1)*100/c.p.gd*(1 if s[e+BUF]==0 else 0);s[e+VX]=h.ps*dir;s[e+STOP]=h.hp;s[o+SM]=mini(SMAX,s[o+SM]+h.d*3/4);s[e+SM]=mini(SMAX,s[e+SM]+h.d*2/5)
		if s[e+GG]<=0:s[e+GG]=0;setst(e,S.CRUSH);s[e+HS]=72;s[e+HS0]=72;emit([E.CRUSH,v,0,hx,hy]);return 0
		s[e+HK]=bl-1;setst(e,S.BSTUN);s[e+HS]=h.bs;s[e+HS0]=h.bs;emit([E.BLOCK,v,1 if h.hp>=11 else 0,hx,hy,bl]);return 0
	var ctr:bool=st==S.ATK and s[e+CN]==0 and s[e+T]<=c.mv[s[e+MV]].last;var g:=s[e+Y]==0 and st!=S.AHIT;var crouch:=st==S.CROUCH or(st==S.GUARD or st==S.HSTUN and false) and s[e+HK]==1
	s[o+CMB]+=1;s[o+MAXC]=maxi(s[o+MAXC],s[o+CMB]);var d:=dmg(p,o,e,h.d,1 if sup else 0)
	if ctr:d=d*5/4;s[o+SCO]+=300
	hurt(p,o,e,d);s[e+SD]+=h.s*(3 if ctr else 2)/2*2/3 if st!=S.DIZZY else 0;s[e+SDT]=90;s[e+STOP]=h.hp+(4 if ctr else 0);s[e+MV]=-1;s[e+HM]=0;s[e+CN]=0;s[e+DIR]=-dir
	if s[FIRST]==0:s[FIRST]=p+1;s[o+SCO]+=500
	emit([E.HIT,p,h.fx+(10 if h.hp>=11 else 0),hx,hy,d,s[o+CMB],1 if ctr else 0,h.sf if h.has("sf") else "hh"])
	var k:int=h.k
	if ctr and k==0 and h.hp>=12 and g and s[e+HP]>0:k=6
	if s[e+HP]<=0:
		if g or k<2:k=2;s[e+Y]=maxi(s[e+Y],FX);throw_air(e,900*dir,2700,2)
		else:throw_air(e,h.vx*dir,maxi(h.vy,2200),k)
		s[e+STOP]=20;s[o+STOP]=20;return 1
	if g and(k<2 or k==6):
		setst(e,S.HSTUN);s[e+VX]=h.ps*dir;s[e+HS]=h.hs+(6 if ctr else 0);var hv:bool=h.hp>=11
		s[e+HK]=4 if crouch else((3 if hv else 2) if k==1 or hy<s[e+Y]+95*FX else(1 if hv else 0))
		if k==6:s[e+HS]+=8
	else:
		s[e+Y]=maxi(s[e+Y],FX);s[e+JG]+=h.j
		match k:
			0,1,6:throw_air(e,(700 if not g else 900)*dir,1550 if not g else 2000,0)
			2:throw_air(e,h.vx*dir,h.vy if g else h.vy*3/4,2)
			3:throw_air(e,560*dir,1100,3)
			4:throw_air(e,h.vx*dir,h.vy,4);s[e+WB]=1
			5:
				if g:throw_air(e,h.vx*dir,h.vy*4/5,2)
				else:throw_air(e,500*dir,-3600,5);s[e+WB]=2;s[e+HK]=h.vy
		s[e+HS]=h.hs+10
	return 1
func dmg(p:int,o:int,e:int,d:int,sup:int)->int:
	var n:=s[o+CMB];var sc:=100
	if n>2:sc=maxi(45 if sup else 22,100-(n-2)*9)
	return maxi(1,d*sc/100*f[1-p].p.df/100*(60 if s[e+BUF]>0 else 100)/100*LIFE/f[1-p].p.life*f[p].p.get("atk",100)/100)
func hurt(p:int,o:int,e:int,d:int)->void:
	s[e+HP]=maxi(0,s[e+HP]-d);s[e+PERF]=0;s[o+CDM]+=d;s[o+SCO]+=d*5
	if s[TRN]==1:s[e+HP]=maxi(1,s[e+HP])
	var M:Data.Move=f[p].mv[s[o+MV]] if s[o+MV]>=0 else null;var k:=1 if M!=null and(M.cost>0 or M.cine) else 0;s[o+SM]=mini(SMAX,s[o+SM]+(0 if k else d*3/2+4));s[e+SM]=mini(SMAX,s[e+SM]+d*3/4)
func airhit(p:int,o:int,e:int,c:Data.Fighter,t:int,ctl:bool)->void:
	fly(o);s[o+VY]+=GRAV*(110-c.p.wt)/100;var w:=SW-HALF
	if s[o+WB]==1 and absi(s[o+X]+s[o+VX])>=w:s[o+WB]=0;s[o+VX]=-s[o+VX]/2;s[o+VY]=2300;s[o+STOP]=7;s[o+T]=0;s[o+KK]=2;s[o+HS]+=14;s[SHK]=8;emit([E.WALL,p,0,s[o+X],s[o+Y]+70*FX])
	if ctl and t>s[o+HS] and s[o+Y]>50*FX and s[o+BM]>0 and s[o+BM]<1000:s[o+BM]=0;setst(o,S.FLIP);s[o+VY]=1700;s[o+VX]=(700 if hist(o,0)&8 else -800)*s[o+DIR];emit([E.RECOV,p,0]);return
	if s[o+Y]<=0 and s[o+VY]<0:
		s[o+Y]=0;emit([E.GROUND,p,0,s[o+X],0])
		if s[o+WB]==2:s[o+WB]=0;s[o+VY]=s[o+HK]*4/5;s[o+VX]=s[o+VX];s[o+KK]=2;s[o+T]=0;s[o+Y]=1;s[SHK]=10;s[o+STOP]=6
		elif s[o+VY]<-1900 and s[o+KK]!=9:s[o+VY]=950;s[o+VX]=s[o+VX]/2;s[o+KK]=9;s[o+T]=0;s[o+Y]=1;s[o+JG]=9
		else:
			s[o+VY]=0;setst(o,S.DOWN);s[e+CMB]=0;s[e+CDM]=0
			if s[o+SD]>=c.p.st:s[o+SD]=0
# ------------------------------------------------------------------ proyectiles
func spawn(p:int,o:int,k:int)->void:
	var P:Dictionary=f[p].pj[k]
	for i in QM:
		var q:=Q0+i*QZ
		if s[q+QON]==0:s[q+QON]=1;s[q+QOW]=p;s[q+QTY]=k;s[q+QX]=s[o+X]+P.x*FX*s[o+DIR];s[q+QY]=s[o+Y]+P.y*FX;s[q+QVX]=P.vx*s[o+DIR];s[q+QVY]=P.vy;s[q+QL]=P.life;s[q+QN]=P.n;s[q+QC]=0;s[q+QB]=0;s[q+QT]=p;emit([E.PROJ,p,k,s[q+QX],s[q+QY]]);return
func pdef(q:int)->Dictionary:return f[s[q+QT]].pj[s[q+QTY]]
func pkill(q:int,x:int)->void:
	if pdef(q).boom and s[q+QB]<10:s[q+QB]=10;s[q+QL]=7;s[q+QVX]=0;s[q+QVY]=0;s[q+QC]=0;s[q+QN]=1;emit([E.BOOM,s[q+QOW],0,s[q+QX],s[q+QY]])
	else:s[q+QON]=0;emit([E.PDIE,s[q+QOW],x,s[q+QX],s[q+QY],pdef(q).fx])
func projs()->void:
	for i in QM:
		var q:=Q0+i*QZ
		if s[q+QON]==0:continue
		var P:=pdef(q)
		if s[q+QC]>0:s[q+QC]-=1
		s[q+QL]-=1
		if s[q+QB]<10:
			s[q+QX]+=s[q+QVX];s[q+QY]+=s[q+QVY];s[q+QVY]-=P.g;var gy:int=P.h*FX/2
			if s[q+QY]<gy and P.vy<0 and P.g==0:s[q+QY]=gy;s[SHK]=maxi(s[SHK],7);emit([E.GROUND,2,0,s[q+QX],0]);s[q+QON]=0;emit([E.PDIE,s[q+QOW],2,s[q+QX],s[q+QY],P.fx]);continue
			if s[q+QY]<gy and P.g>0:
				s[q+QY]=gy
				if P.bo==0:pkill(q,1);continue
				s[q+QB]+=1;s[q+QVY]=-s[q+QVY]*(8 if P.bo==2 else 5)/10
				if s[q+QB]>=(4 if P.bo==2 else 3):pkill(q,1);continue
		if s[q+QL]<=0 or absi(s[q+QX])>SW+40*FX:pkill(q,0);continue
		var w:int=P.w/2*(3 if s[q+QB]>=10 else 1);var hh:int=P.h/2*(3 if s[q+QB]>=10 else 1);var x:=s[q+QX]/FX;var y:=s[q+QY]/FX;var ow:=s[q+QOW];var e:=GN+(1-ow)*PN;var o:=GN+ow*PN
		for j in range(i+1,QM):
			var r:=Q0+j*QZ
			if s[r+QON] and s[r+QOW]!=ow and s[q+QC]==0 and s[r+QC]==0:
				var R_:=pdef(r)
				if absi(s[r+QX]-s[q+QX])/FX<w+R_.w/2 and absi(s[r+QY]-s[q+QY])/FX<hh+R_.h/2+8:
					s[q+QC]=6;s[r+QC]=6;s[q+QN]-=1;s[r+QN]-=1;emit([E.PDIE,ow,3,s[q+QX],s[q+QY],1])
					if s[r+QN]<=0:s[r+QON]=0
					if s[q+QN]<=0:s[q+QON]=0
		if s[q+QON]==0 or s[q+QC]>0 or s[PH]>2:continue
		if s[e+ST]==S.ATK:
			var M:Data.Move=f[1-ow].mv[s[e+MV]]
			if M.refl.size() and s[e+T]>=M.refl[0] and s[e+T]<=M.refl[1] and absi(x-s[e+X]/FX)<62 and y<s[e+Y]/FX+190 and P.wall==0 and s[q+QB]<10:s[q+QOW]=1-ow;s[q+QVX]=-s[q+QVX]*6/5;s[q+QC]=4;s[q+QL]+=30;emit([E.REFL,1-ow,0,s[q+QX],s[q+QY]]);continue
		if over(x-w,y-hh,x+w,y+hh,e,1-ow):
			P.dir=(1 if s[q+QVX]>0 else -1) if s[q+QVX]!=0 else(1 if s[e+X]>=s[o+X] else -1);var h:={d=P.d,s=P.s,hs=P.hs,bs=P.bs,ps=P.ps,hp=P.hp,lv=P.lv,k=P.k,vx=P.kx,vy=P.ky,g=P.gd,j=P.j,fx=P.fx,st=P.st,dir=P.dir};var r2:=hit(ow,o,e,h,s[q+QX],s[q+QY],true)
			if r2>=0:
				s[q+QN]-=1;s[q+QC]=7
				if r2==1 and s[o+ST]==S.ATK and s[o+CN]==0:s[o+CN]=1
				if s[q+QN]<=0:
					if s[q+QB]>=10:s[q+QC]=99
					elif P.boom:pkill(q,1);s[q+QC]=99
					else:pkill(q,1)
# ------------------------------------------------------------------ limites y empujes
func solid(p:int,o:int)->bool:
	var st:=s[o+ST]
	if st in[S.THROWN,S.DOWN] or s[o+HP]<=0:return false
	return not(st==S.ATK and(f[p].mv[s[o+MV]].thru or not f[p].mv[s[o+MV]].scr.is_empty()))
func bounds(a:int,b:int)->void:
	var w:=SW-HALF
	for o in[a,b]:s[o+X]=clampi(s[o+X],-w,w)
	if solid(0,a) and solid(1,b) and absi(s[a+Y]-s[b+Y])<(150 if s[a+ST]!=S.AHIT and s[b+ST]!=S.AHIT else 90)*FX:
		var d:=s[b+X]-s[a+X];var g:=HALF*2-absi(d)
		if g>0:
			var k:=1 if d>0 or(d==0 and s[a+DIR]>0) else -1;s[a+X]-=k*(g/2);s[b+X]+=k*(g/2)
			if s[a+X]<-w:s[b+X]+=-w-s[a+X];s[a+X]=-w
			elif s[a+X]>w:s[b+X]+=w-s[a+X];s[a+X]=w
			if s[b+X]<-w:s[a+X]+=-w-s[b+X];s[b+X]=-w
			elif s[b+X]>w:s[a+X]+=w-s[b+X];s[b+X]=w
	var d2:=s[b+X]-s[a+X]
	if absi(d2)>VIEW:
		var g2:=(absi(d2)-VIEW)/2;var k2:=1 if d2>0 else -1;s[a+X]+=k2*g2;s[b+X]-=k2*g2
# ------------------------------------------------------------------ dibujo actual
func seq(a:PackedInt32Array,t:int,loop:bool)->int:
	var n:=a.size();return a[t%n] if loop else a[mini(t,n-1)]
func fit(a:PackedInt32Array,t:int,n:int)->int:return a[clampi(t*(a.size()-1)/maxi(1,n),0,a.size()-1)]
func sprite(o:int,c:Data.Fighter)->void:
	var t:=s[o+T];var A:=c.an;var F:=0
	match s[o+ST]:
		S.IDLE:F=seq(A[Data.IDLE],t,true)
		S.WALK:F=seq(A[Data.WALK],t,true)
		S.BACK:F=seq(A[Data.BACK],t,true)
		S.CROUCH:F=seq(A[Data.CROUCH],t,false)
		S.STAND:F=seq(A[Data.STAND],t,false)
		S.PRE:F=seq(A[Data.PRE],t,false)
		S.AIR:F=seq(A[Data.UP],t,false) if s[o+VY]>1300 else(seq(A[Data.APEX],(1300-s[o+VY])/GRAV,false) if s[o+VY]>-1400 else seq(A[Data.DOWN],(-1400-s[o+VY])/GRAV,false))
		S.LAND:F=fit(A[Data.LAND],t,s[o+HS0]+1)
		S.DASHF:F=fit(A[Data.DASHF],t,c.p.dft)
		S.DASHB:F=fit(A[Data.DASHB],t,c.p.dbt)
		S.ATK:F=seq(c.mv[s[o+MV]].sq,t,false)
		S.BSTUN,S.GUARD:F=seq(A[Data.ABLOCK if s[o+Y]>0 else(Data.CBLOCK if s[o+HK]==1 else Data.BLOCK)],t,false)
		S.HSTUN:F=fit(A[[Data.HITH,Data.HITHH,Data.HITG,Data.HITGH,Data.HITC][s[o+HK]]],t,s[o+HS])
		S.AHIT:
			if s[o+KK]==3:F=seq(A[Data.TRIP],t,false)
			elif s[o+KK]==9:F=seq(A[Data.BOUNCE],t,false)
			elif s[o+KK]==5:F=seq(A[Data.AIR3],t,false)
			elif s[o+VY]>700:F=seq(A[Data.AIR1],t,false)
			elif s[o+VY]>-900:F=seq(A[Data.AIR2],(700-s[o+VY])/GRAV,false)
			else:F=seq(A[Data.AIR3],(-900-s[o+VY])/GRAV,false)
		S.DOWN:F=seq(A[Data.GROUND],t,false)
		S.UP:F=seq(A[Data.GETUP],t,false)
		S.DIZZY:F=seq(A[Data.DIZZY],t,true)
		S.CRUSH:F=fit(A[Data.CRUSH],t,s[o+HS0])
		S.THROWN:F=c.nm[s[o+KK]]
		S.FLIP:F=seq(A[Data.FLIP],t,false)
		S.WIN:F=win_seq(A[Data.WIN1+(s[RD]+s[SEED])%2],t)
		S.LOSE:F=seq(A[Data.LOSE],t,false)
		S.INTRO:F=seq(A[Data.INTRO],t,false)
	s[o+FRM]=F
func win_seq(a:PackedInt32Array,t:int)->int:return a[t] if t<a.size() else a[a.size()/2+(t-a.size())%(a.size()-a.size()/2)]
