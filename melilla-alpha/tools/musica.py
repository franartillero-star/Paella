"""Banda sonora original de Melilla Alpha: rock, funk, jazz y electronica de recreativa. uso: musica.py [temas]"""
import sys,os,re,subprocess,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from banda import *
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/audio')
Q={'':[0,4,7],'m':[0,3,7],'m7':[0,3,7,10],'7':[0,4,7,10],'M7':[0,4,7,11],'5':[0,7,12],'m9':[0,3,7,10,14],'9':[0,4,7,10,14],'s':[0,5,7],'d':[0,3,6,9]}
def ch(t):m=re.match(r'(-?\d+)(?:_)?(.*)',t);return int(m[1]),Q[m[2]]
def mel(t):
    o=[];q=0
    for x in t.split():
        n,d=x.split(':');d=float(d)
        if n!='r':o.append((q,d,int(n)))
        q+=d
    return o
K,SN,HH,OH,RD,CR,CL,TB,CB,SH,CGH,CGL,RIM,TA=36,38,42,46,51,49,39,54,56,70,63,64,37,41
def D(s):return [i*.25 for i,c in enumerate(s) if c!='.'],[i*.25 for i,c in enumerate(s) if c=='X']
# rejilla de 16: x normal, X fuerte
DR={'rock':{K:'X.....x.X.x.....',SN:'....X.......X...',HH:'x.x.x.x.x.x.x.x.'},'drive':{K:'X..x..x.X..x..x.',SN:'....X.......X..x',RD:'X.x.X.x.X.x.X.x.'},'funk':{K:'X..x......x..x..',SN:'....X..x.x..X..x',HH:'xxx.xxx.xxx.xxxx',TB:'....x.......x...'},'funk2':{K:'X.x...x...xx....',SN:'....X..x....X.x.',HH:'x.xxx.xxx.xxx.xx',OH:'......x.......x.',CB:'x...x...x...x...'},
 'jazz':{K:'X.......x.......',RIM:'....x.......x...',RD:'X...x..xX...x..x',HH:'....x.......x...'},'casa':{K:'X...X...X...X...',CL:'....X.......X...',OH:'..x...x...x...x.',HH:'xxxxxxxxxxxxxxxx',SH:'x.xxx.xxx.xxx.xx'},'break':{K:'X.x.......x..x..',SN:'....X..x.x..X...',HH:'x.x.x.x.x.x.x.x.',OH:'..............x.'},'metal':{K:'XxxxXxxxXxxxXxxx',SN:'....X.......X...',CR:'X.......x.......'},
 'moro':{K:'X.....x.X...x...',CGH:'..x.x.xx..x.x.xx',CGL:'X..x..x.X..x..x.',TB:'x.x.x.x.x.x.x.x.',CL:'....x.......x...'},'bhangra':{K:'X.....x.X.....x.',CGL:'X..x..x.X..x..x.',CGH:'..x.xx.x..x.xx.x',CL:'....X.......X...',SH:'x.xxx.xxx.xxx.xx'},'ska':{K:'X.......X.......',SN:'....X.......X...',HH:'..x...x...x...x.',RD:'x...x...x...x...'},'half':{K:'X.....x...x.....',SN:'........X.......',HH:'x.x.x.x.x.x.x.x.'},'nada':{}}
BA={'eight':'0:.5 0:.5 0:.5 0:.5 0:.5 0:.5 0:.5 0:.5','oct':'0:.5 12:.5 0:.5 12:.5 0:.5 12:.5 0:.5 12:.5','funk':'0:.5 r:.25 0:.25 12:.25 r:.25 10:.5 0:.25 r:.5 7:.25 10:.25 12:.25 0:.5','funk2':'0:.25 r:.25 0:.25 12:.5 r:.25 7:.25 5:.25 r:.25 0:.5 3:.25 5:.25 r:.25 7:.25 10:.25','walk':'0:1 7:1 10:1 11:1','walk2':'0:1 4:1 7:1 9:1','long':'0:3.8','casa':'r:.5 0:.5 r:.5 0:.5 r:.5 0:.5 r:.5 12:.5','acid':'0:.25 0:.25 12:.25 0:.25 0:.25 10:.25 0:.25 12:.25 0:.25 0:.25 7:.25 0:.25 10:.25 0:.25 12:.25 3:.25','gal':'0:.5 0:.25 0:.25 0:.5 0:.25 0:.25 0:.5 0:.25 0:.25 7:.5 5:.25 3:.25','moro':'0:.75 0:.75 7:.5 0:.75 0:.25 -2:.5 -1:.5','ska':'0:.5 0:.5 7:.5 7:.5 12:.5 12:.5 7:.5 4:.5','six':' '.join(['0:.25']*16)}
CO={'chop':'....x..x....x.x.','off':'..x...x...x...x.','pad':'X...............','stab':'x..x......x.x...','arp':'xxxxxxxxxxxxxxxx','q':'x...x...x...x...','wah':'x.xx.xx.x.xx.x.x','sync':'x..x..x...x..x..'}
class P:
    def __init__(s,bpm,key,seed=1,sw=0.):s.bpm=bpm;s.key=key;s.T={};s.r=np.random.default_rng(seed);s.sw=sw;s.n=0
    def add(s,tr,t,d,n,v):
        if s.sw and abs(t%.5-.25)<.01:t+=s.sw*.5
        elif s.sw>.1 and abs(t%1-.5)<.01:t+=s.sw
        s.T.setdefault(tr,[]).append((max(0,t+s.r.uniform(-.006,.006)),d,n,int(np.clip(v+s.r.integers(-7,8),20,127))))
    def drums(s,b,st,fill=0,crash=0):
        for n,g in DR[st].items():
            for i,c in enumerate(g):
                if c=='.' or(fill and i>=12 and n!=K):continue
                s.add('D',b*4+i*.25,.1,n,{'x':68,'X':112}[c]-(18 if n in(HH,SH,TB) else 0))
        if crash:s.add('D',b*4,.2,CR,106)
        if fill:[s.add('D',b*4+3+i*.25,.1,n,96+i*6) for i,n in enumerate((SN,48,45,41))]
    def bass(s,b,c,pat):
        r,_=ch(c);lo=28+(s.key+r-28)%12
        for t,d,n in mel(BA[pat]):s.add('B',b*4+t,d*.92,lo+n,104)
    def comp(s,tr,b,c,pat,lo=55,v=80,dur=None):
        r,q=ch(c);N=[lo+(s.key+r+x-lo)%12 for x in q];g=CO[pat]
        if pat=='arp':
            A=sorted(N)+[min(N)+12];[s.add(tr,b*4+i*.25,.22,A[[0,2,1,3,2,1,0,2][i%8]%len(A)]+(12 if i%8==3 else 0),v+(14 if i%4==0 else 0)) for i in range(16)];return
        for i,x in enumerate(g):
            if x!='.':[s.add(tr,b*4+i*.25,dur or(3.9 if pat=='pad' else .22),n,v) for n in N]
    def gtr(s,b,c,pat):
        r,_=ch(c);lo=40+(s.key+r-40)%12
        for i,x in enumerate(CO.get(pat,pat)):
            if x!='.':
                for tr in('G','H'):[s.add(tr,b*4+i*.25,.9 if x=='X' else .2,n,112 if x=='X' else 88) for n in(lo,lo+7,lo+12)[:3 if x=='X' else 2]]
    def riff(s,b,t):
        for q,d,n in mel(t):
            for tr in('G','H'):[s.add(tr,b*4+q,d*.9,40+(s.key-40)%12+n+k,110) for k in(0,7)]
    def lead(s,tr,b,m,o=60,v=106):
        for t,d,n in(mel(m) if isinstance(m,str) else m):s.add(tr,b*4+t,d*.95,o+s.key+n,v)
    def solo(s,tr,b0,nb,sc,o=60,rng=(7,24),dens=.86):
        S=[x for x in range(*rng) if x%12 in sc];i=len(S)//2;m=[]
        for b in range(nb):
            if b%4 and m and s.r.random()<.4:
                s.lead(tr,b0+b,m);continue
            t=0;m=[]
            while t<4:
                d=float(s.r.choice([.25,.5,.75,1.],p=[.42,.36,.1,.12]));d=min(d,4-t)
                if s.r.random()<dens:m.append((t,d,S[i]))
                i=int(np.clip(i+s.r.choice([-2,-1,1,2,3]),0,len(S)-1));t+=d
            s.lead(tr,b0+b,m)
    def mix(s,name,prog,lv,bars,gain=8,loop=True,q=3):
        """prog: pista -> instrumento GM ('amp' guitarra con amplificador); lv: volumen"""
        sec=(bars*4+6)*60/s.bpm;m=np.zeros((int(sec*SR),2));nm=lambda x,t:x*(t/r) if (r:=np.sqrt((x**2).mean()))>1e-6 else x
        PAN={'B':0,'L':.1,'M':-.15,'C':-.45,'E':.45,'P':0,'A':.35,'G':-.8,'H':.8}
        for t,N in s.T.items():
            if t=='D':x=render(N,0,s.bpm,sec,9);x=x+.3*np.tanh(sos(x,'low',9000)*5);x=rev(x,.45,.09);g=.115
            elif t in'GH':x=pan(amp(render(N,27,s.bpm,sec),gain*(1 if t=='G' else 1.15),1 if t=='G' else 5),PAN[t]);g=.05
            elif prog[t]=='amp':a=amp(render(N,27,s.bpm,sec,cc=((1,0),)),gain*1.4,8,220);w=pan(a,PAN[t]);dl=int(60/s.bpm*.75*SR);w[dl:]+=w[:-dl,::-1]*.26;x=rev(w,1.3,.2);g=.07
            else:
                x=render(N,prog[t],s.bpm,sec).mean(1)
                if t=='B':x=np.tanh(sos(x,'low',3200)*4)*.5+sos(x,'low',220)*1.1
                x=pan(x,PAN[t]);x=x if t=='B' else rev(x,1.1,.2);g={'B':.085,'L':.062,'M':.05,'C':.04,'E':.036,'P':.04,'A':.034}[t]
                if t in'LM':dl=int(60/s.bpm*.75*SR);x=x.copy();x[dl:]+=x[:-dl,::-1]*.24
            m+=nm(x,g)*lv.get(t,1.)
        y=master(m,bars*4*60/s.bpm if loop else None);p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(SR),'-ac','2','-i','-','-c:a','libvorbis','-q:a',str(q),f'{OUT}/m_{name}.ogg'],stdin=subprocess.PIPE);p.communicate((y*32767).astype('<i2').tobytes())
def tema(name,bpm,key,A,B,mA,mB,prog,lv={},dA='rock',dB='drive',bA='eight',bB='oct',cA=(),cB=(),gA=None,gB=None,rf=None,form='IABASB',sc=(0,3,5,7,10),sw=0.,seed=1,gain=8,oL=60,oM=60):
    """I entrada, A estrofa, B estribillo, S solo, C respiro; bloques de 8 compases (I de 4)"""
    s=P(bpm,key,seed,sw);b=0;A,B=A.split(),B.split()
    for f in form:
        n=4 if f=='I' else 8;pr=B if f=='B' else A
        for k in range(n):
            c=pr[k%len(pr)];x=b+k;last=k==n-1;s.drums(x,'half' if f=='C' else(dB if f=='B' else dA),last,k==0)
            s.bass(x,c,'long' if f=='C' else(bB if f=='B' else bA))
            for t,pt,lo,v in(cB if f=='B' else cA):s.comp(t,x,c,pt,lo,v)
            if rf and f in'IAS':s.riff(x,rf[k%len(rf)])
            elif f=='B' and gB:s.gtr(x,c,gB)
            elif f in'AIS' and gA:s.gtr(x,c,gA)
            if f in'A' and mA:s.lead('M' if 'M' in prog else 'L',x,mA[k%len(mA)],oM)
            if f=='B' and mB:s.lead('L',x,mB[k%len(mB)],oL)
            if f=='C' and mB:s.lead('M' if 'M' in prog else 'L',x,mB[k%len(mB)],oM,84)
        if f=='S':s.solo('L',b,n,sc,oL)
        b+=n
    s.mix(name,prog,lv,b,gain)
M=dict(
 plaza=lambda:tema('plaza',138,4,'0m 0m -4 -2 0m 0m 5m 7','-4 -2 0m 3 -4 -2 7 7',['7:.75 5:.25 3:.5 0:.5 3:1 5:1','7:.5 10:.5 7:.5 5:.5 3:2','0:.75 3:.25 8:1 7:.5 5:.5 3:1','2:.5 3:.5 5:1 -2:2','7:.75 5:.25 3:.5 0:.5 12:1 10:1','7:.5 10:.5 12:.5 10:.5 7:2','8:.5 8:.5 5:.5 8:.5 12:1 8:1','11:1 7:.5 8:.5 7:2'],['12:1.5 10:.5 8:1 7:1','10:1.5 8:.5 5:2','7:.5 8:.5 7:.5 5:.5 3:1 7:1','10:3 7:1','12:1.5 15:.5 12:1 8:1','14:1.5 12:.5 10:2','11:.5 12:.5 14:.5 11:.5 7:2','14:.5 12:.5 11:.5 8:.5 7:2'],dict(B=34,L='amp',M=61,C=18),dict(C=.8),cA=(('C','pad',55,64),),cB=(('C','sync',55,80),),gA='X..xx.x.X..xx.x.',gB='X.....X...X.X...',seed=3),
 avenida=lambda:tema('avenida',112,9,'0m9 0m9 5_9 5_9 0m9 0m9 8M7 7_7','8M7 7m7 0m9 3M7 8M7 7m7 5_9 7_7',['r:.5 0:.25 3:.25 5:.5 7:.5 r:.5 7:.25 5:.25 3:.5 0:.5','r:1 10:.5 7:.5 5:.25 3:.25 0:.5 r:1','r:.5 5:.25 7:.25 9:.5 12:.5 9:.5 7:.5 5:1','r:2 4:.5 5:.5 7:1','r:.5 0:.25 3:.25 5:.5 7:.5 10:1 7:1','12:.75 10:.25 7:.5 5:.5 3:2','8:.5 7:.5 5:.5 3:.5 7:1 5:1','2:.5 5:.5 8:.5 5:.5 7:2'],['12:1.5 10:.5 7:.5 8:.5 10:1','10:1 7:.5 5:.5 7:2','3:.5 5:.5 7:.5 10:.5 12:1 14:1','15:1.5 14:.5 10:2','12:.5 12:.5 10:.5 12:.5 15:1 12:1','14:1 10:.5 7:.5 5:2','9:.5 10:.5 12:.5 9:.5 5:1 7:1','8:1 11:1 14:2'],dict(B=36,L=65,M=65,C=28,E=4,A=61),dict(L=1.1),dA='funk',dB='funk2',bA='funk',bB='funk2',cA=(('C','wah',60,84),('E','stab',52,72)),cB=(('C','chop',60,88),('E','pad',52,66),('A','stab',60,86)),sc=(0,3,5,7,9,10),sw=.06,seed=5,form='IABASB',oL=60,oM=60),
 parque=lambda:tema('parque',126,2,'0M7 9m7 2m7 7_7 0M7 9m7 5M7 7_7','5M7 7_7 4m7 9m7 2m7 7_7 0M7 0_7',['7:1 9:.5 12:.5 11:.5 7:1.5','9:.5 7:.5 4:1 2:.5 4:.5 7:1','9:1 5:.5 9:.5 12:1 9:1','11:.5 9:.5 7:.5 5:.5 4:.5 2:.5 -1:1','7:1 9:.5 12:.5 14:.5 11:1.5','12:.5 9:.5 7:1 4:2','9:.5 12:.5 16:1 14:.5 12:.5 9:1','11:1 14:1 7:2'],['12:1.5 9:.5 5:1 9:1','11:1.5 14:.5 11:2','7:.5 11:.5 14:1 11:.5 7:.5 4:1','9:.5 12:.5 16:3','14:.5 12:.5 9:.5 5:.5 9:1 12:1','11:.5 9:.5 7:.5 5:.5 2:2','4:.5 7:.5 11:.5 12:.5 16:1 14:1','12:2 10:2'],dict(B=32,L=73,M=11,C=26,E=0),dict(L=1.1,E=1.1),dA='jazz',dB='jazz',bA='walk2',bB='walk2',cA=(('C','chop',55,74),),cB=(('C','off',55,74),('E','sync',58,70)),sc=(0,2,4,7,9,11),sw=.16,seed=7,oL=72,oM=60),
 vieja=lambda:tema('vieja',100,0,'0m 0m 1 0m 0m 5m 1 7','8 10 0m 0m 8 1 7 7',['0:1.5 1:.5 3:1 1:1','0:1 -2:.5 0:.5 -5:2','5:1.5 3:.5 1:1 5:1','3:1 1:.5 -1:.5 0:2','7:1.5 8:.5 10:1 8:1','7:1 5:.5 8:.5 5:2','1:.5 5:.5 8:1 7:.5 5:.5 1:1','2:1 5:1 7:2'],['12:2 8:1 10:1','14:1.5 12:.5 10:2','7:1 12:1 15:1 14:1','12:3 7:1','12:1 15:1 20:1.5 19:.5','17:1.5 13:.5 8:2','11:1 14:1 17:1 14:1','19:4'],dict(B=33,L='amp',M=68,P=48,C=6,A=52),dict(P=1.2,M=1.1),dA='half',dB='rock',bA='long',bB='gal',cA=(('P','pad',48,64),('C','arp',60,60)),cB=(('P','pad',52,76),('A','pad',60,64),('C','arp',60,66)),gB='X.xxx.xxX.xxx.xx',sc=(0,1,3,5,7,8),seed=11,form='IABACB',oM=72,oL=60),
 puerto=lambda:tema('puerto',144,-3,'0m 0m 0m 0m 5_7 5_7 0m 0m','8 10 0m 0m 8 10 3 7',['0:.5 r:.5 3:.5 5:.5 6:.25 5:.25 3:.5 0:1','r:1 -2:.5 0:.5 3:.5 0:1.5','0:.5 r:.5 3:.5 5:.5 7:.5 10:.5 7:1','6:.5 5:.5 3:.5 0:.5 0:2','5:.5 r:.5 8:.5 10:.5 11:.25 10:.25 8:.5 5:1','r:1 3:.5 5:.5 8:.5 5:1.5','7:.5 10:.5 12:.5 10:.5 7:.5 5:.5 3:1','6:.5 5:.5 3:.5 -2:.5 0:2'],['12:1 12:.5 10:.5 8:1 12:1','14:1.5 12:.5 10:1 5:1','15:1 14:.5 12:.5 10:.5 7:.5 12:1','10:1 7:3','12:1 12:.5 15:.5 20:1 15:1','17:1.5 15:.5 14:1 10:1','15:.5 14:.5 10:.5 7:.5 3:1 7:1','11:.5 14:.5 17:.5 14:.5 19:2'],dict(B=34,L='amp',M=22,C=18),{},dA='rock',dB='drive',rf=['0:.5 0:.25 0:.25 3:.5 0:.25 5:.25 6:.25 5:.25 3:.5 0:.5 -2:.5','0:.5 0:.25 0:.25 3:.5 0:.25 5:.25 7:.5 5:.5 3:.5 0:.5'],gB='X...x.x.X...x.x.',cB=(('C','pad',55,74),),sw=.08,seed=13,gain=11,sc=(0,3,5,6,7,10)),
 paseo=lambda:tema('paseo',120,5,'0M7 0M7 9m7 9m7 5M7 5M7 7_7 7_7','5M7 7 4m7 9m 5M7 7 0M7 0M7',['4:.5 7:.5 11:1 9:.5 7:.5 4:1','2:.5 4:.5 7:1 r:2','0:.5 4:.5 9:1 7:.5 4:.5 0:1','r:.5 4:.5 7:.5 9:.5 12:2','9:.5 12:.5 16:1 14:.5 12:.5 9:1','7:.5 9:.5 12:1 r:2','11:.5 14:.5 17:1 16:.5 14:.5 11:1','14:1 11:1 7:2'],['12:.75 12:.25 9:.5 12:.5 16:1 14:1','14:1.5 11:.5 7:2','11:.75 11:.25 7:.5 11:.5 14:1 12:1','12:3 9:1','12:.75 12:.25 9:.5 12:.5 17:1 16:1','14:1 11:.5 14:.5 19:2','16:1 14:.5 12:.5 11:1 7:1','12:4'],dict(B=38,L=81,M=80,C=5,A=88,E=61),dict(L=1.05),dA='casa',dB='casa',bA='casa',bB='oct',cA=(('C','sync',60,82),('A','pad',55,60)),cB=(('C','arp',64,70),('A','pad',55,66),('E','stab',60,74)),sc=(0,2,4,7,9),seed=17,oL=60,oM=60),
 real=lambda:tema('real',152,7,'0 0 5 5 0 0 7 7','9m 5 0 7 9m 5 7 7',['7:.5 7:.5 4:.5 7:.5 9:1 7:1','r:1 4:.5 2:.5 0:2','9:.5 9:.5 5:.5 9:.5 12:1 9:1','r:1 9:.5 7:.5 5:2','7:.5 7:.5 4:.5 7:.5 12:1 9:1','7:1 4:.5 2:.5 0:2','11:.5 11:.5 7:.5 11:.5 14:1 11:1','9:.5 7:.5 5:.5 4:.5 2:2'],['12:1 9:.5 12:.5 16:1 12:1','9:1.5 7:.5 5:2','7:1 4:.5 7:.5 12:1 16:1','14:3 11:1','12:1 9:.5 12:.5 16:1 17:1','16:1 12:.5 9:.5 5:2','14:.5 12:.5 11:.5 9:.5 7:1 11:1','14:4'],dict(B=33,L=56,M=66,C=27,E=17,A=57),dict(L=1.1),dA='ska',dB='rock',bA='ska',bB='eight',cA=(('C','off',60,92),('E','off',55,70)),cB=(('E','pad',55,72),('A','stab',60,80)),gB='X.X.X.X.X.X.X.X.',sc=(0,2,4,7,9),seed=19),
 comercial=lambda:tema('comercial',134,1,'0m7 0m7 0m7 0m7 -4M7 -4M7 -2 -2','0m7 3 -2 5 0m7 3 8 7',['0:.25 0:.25 3:.25 0:.25 r:.5 7:.5 5:.5 3:.5 0:1','r:2 -2:.25 0:.25 3:.5 5:1','0:.25 0:.25 3:.25 0:.25 r:.5 10:.5 7:.5 5:.5 3:1','r:2 7:.25 5:.25 3:.5 0:1','8:.25 8:.25 7:.25 8:.25 r:.5 12:.5 8:.5 7:.5 3:1','r:4','10:.25 10:.25 8:.25 10:.25 r:.5 14:.5 10:.5 8:.5 5:1','7:.5 8:.5 10:.5 11:.5 r:2'],['12:.5 12:.5 15:.5 12:.5 19:1 17:1','15:1.5 14:.5 10:2','14:.5 14:.5 17:.5 14:.5 10:1 14:1','12:1 9:1 5:2','12:.5 12:.5 15:.5 12:.5 19:1 22:1','19:1.5 17:.5 15:2','20:.5 19:.5 15:.5 12:.5 8:1 12:1','14:1 17:1 19:2'],dict(B=38,L=81,M=80,C=81,A=89,E=54),dict(C=.8),dA='break',dB='casa',bA='acid',bB='acid',cA=(('C','arp',60,64),('A','pad',52,60)),cB=(('C','arp',64,74),('A','pad',55,70),('E','q',64,58)),gB='X.......X.....X.',seed=23,gain=10),
 calles=lambda:tema('calles',116,2,'0 1 0 1 0 1 -2m 0','5m 3 1 0 5m 3 1 0',['0:.5 1:.5 4:1 5:.5 4:.5 1:1','4:.5 5:.25 4:.25 1:.5 0:.5 -2:1 0:1','7:.5 8:.5 10:.5 8:.5 7:.5 5:.5 4:1','5:.5 4:.5 1:1 0:2','4:.5 5:.5 7:1 8:.5 7:.5 5:1','8:.75 7:.25 5:.5 4:.5 1:2','10:.5 8:.5 7:.5 5:.5 4:.5 1:.5 -2:1','1:.5 4:.5 1:.5 0:.5 0:2'],['12:1.5 10:.5 8:1 5:1','10:1.5 8:.5 7:2','8:.5 7:.5 5:.5 4:.5 5:1 8:1','7:.5 5:.5 4:.5 1:.5 0:2','12:1.5 13:.5 12:1 8:1','10:.5 12:.5 10:.5 8:.5 7:2','13:.5 12:.5 10:.5 8:.5 7:.5 5:.5 4:1','1:1 4:1 0:2'],dict(B=33,L='amp',M=106,C=25,P=48,E=22),dict(M=1.2,E=.8),dA='moro',dB='moro',bA='moro',bB='gal',cA=(('C','sync',52,84),),cB=(('C','chop',52,88),('P','pad',55,70),('E','off',60,60)),gB='X..x..x.X..x..x.',sc=(0,1,4,5,7,8,10),seed=29,oM=60,oL=60),
 teteria=lambda:tema('teteria',94,0,'0m 0m 5m 0m 8 7 0m 0m','5m 5m 0m 0m 8 1 7 7',['0:.5 2:.5 3:1 6:.5 7:.5 6:1','3:.5 2:.5 0:1 r:2','5:.5 7:.5 8:1 11:.5 12:.5 8:1','7:3 r:1','8:.75 7:.25 6:.5 7:.5 3:1 2:1','2:.5 3:.5 6:.5 3:.5 2:1 -1:1','0:.5 3:.5 7:.5 6:.5 3:.5 2:.5 0:1','r:4'],['12:1.5 11:.5 8:1 7:1','8:1 5:3','7:1.5 6:.5 3:1 2:1','3:1 0:3','8:.5 12:.5 15:1 14:.5 12:.5 8:1','13:1.5 12:.5 8:2','11:.5 12:.5 14:.5 15:.5 14:1 11:1','7:4'],dict(B=35,L=40,M=104,C=24,E=21,P=49),dict(L=1.1,M=1.1),dA='moro',dB='moro',bA='moro',bB='moro',cA=(('C','arp',52,76),),cB=(('C','sync',52,84),('E','pad',55,60),('P','pad',48,60)),sc=(0,2,3,6,7,8,11),seed=31,oL=72,oM=60),
 azotea=lambda:tema('azotea',160,-2,'0m 0m 1 0m 0m 3 1 7','8 10 0m 3 8 1 0m 7',['r:.5 12:.25 10:.25 7:.5 6:.5 5:.5 3:.5 0:1','6:.5 5:.5 3:.5 0:.5 r:2','r:.5 13:.25 12:.25 8:.5 7:.5 5:.5 1:.5 5:1','7:1 6:1 3:.5 0:1.5','r:.5 12:.25 10:.25 7:.5 6:.5 5:.5 3:.5 12:1','15:.5 14:.5 10:.5 7:.5 r:2','13:.5 12:.5 8:.5 5:.5 1:1 5:1','11:.5 8:.5 7:.5 2:.5 7:2'],['12:1.5 15:.5 20:1 19:1','17:1.5 14:.5 10:2','12:.5 15:.5 19:1 18:.5 17:.5 15:1','14:2 10:2','12:1.5 15:.5 20:1 24:1','25:1.5 24:.5 20:2','19:.5 18:.5 15:.5 12:.5 7:1 12:1','11:1 14:1 19:2'],dict(B=34,L='amp',M=61,P=48,C=19,A=52),dict(P=1.2,C=.9),dA='metal',dB='drive',bA='six',bB='gal',rf=['0:.25 0:.25 0:.5 6:.5 5:.5 0:.25 0:.25 0:.5 3:.5 1:.5','0:.25 0:.25 0:.5 7:.5 6:.5 0:.25 0:.25 3:.5 1:.5 0:.5'],gB='X.x.X.x.X.x.X.x.',cB=(('P','pad',55,80),('C','pad',50,70),('A','stab',60,74)),sc=(0,1,3,5,6,7,10),seed=37,gain=13),
 menu=lambda:tema('menu',124,4,'0m9 0m9 8M7 10 0m9 0m9 5m7 7','8 10 0m 3 8 10 0m 0m',['r:1 7:.5 10:.5 12:1 10:1','7:3 r:1','r:1 8:.5 10:.5 12:1 15:1','14:3 r:1','r:1 7:.5 10:.5 12:1 19:1','15:2 14:1 10:1','12:1.5 10:.5 8:1 5:1','7:4'],['12:1.5 10:.5 8:1 12:1','14:1 10:1 5:2','7:.5 8:.5 7:.5 5:.5 3:1 7:1','10:3 7:1','12:1.5 15:.5 20:1 19:1','17:1 14:1 10:2','15:1 14:.5 12:.5 7:2','12:4'],dict(B=38,L='amp',M=81,C=5,A=89,E=61),{},dA='break',dB='rock',bA='funk',bB='oct',cA=(('C','sync',58,78),('A','pad',52,64)),cB=(('A','pad',55,72),('E','stab',60,80)),gB='X.....X.X.....X.',seed=41,form='IABAB'),
 seleccion=lambda:tema('seleccion',128,9,'0m7 0m7 5_9 5_9','8 10 0m 0m',['0:.5 r:.5 7:.25 5:.25 3:.5 r:.5 0:.5 3:.5 5:.5','r:4','7:.5 r:.5 10:.25 9:.25 7:.5 r:.5 5:.5 7:.5 9:.5','r:4'],['12:1 10:.5 8:.5 10:1 12:1','14:2 10:2','15:.5 14:.5 12:.5 10:.5 7:1 10:1','12:4'],dict(B=37,L=62,M=80,C=28,E=16),{},dA='funk2',dB='funk',bA='funk2',bB='funk',cA=(('C','wah',60,86),('E','stab',55,74)),cB=(('C','chop',60,86),('E','pad',55,74)),sw=.05,seed=43,form='AB'),
 dialogo=lambda:tema('dialogo',86,0,'0m9 8M7 5m7 7_7','3M7 10 0m7 5m7',['r:1 7:1 10:1 12:1','8:2 7:1 3:1','5:1.5 7:.5 8:1 12:1','11:2 7:2'],['14:1.5 12:.5 10:2','9:1 10:1 5:2','7:1 10:1 14:1 15:1','12:4'],dict(B=32,L=65,M=4,C=4,P=48),dict(L=.9),dA='jazz',dB='jazz',bA='long',bB='walk',cA=(('C','pad',55,66),),cB=(('C','sync',55,64),('P','pad',52,56)),sw=.14,seed=47,form='AB',oM=60,oL=60),
 online=lambda:tema('online',130,6,'0m7 3M7 8M7 10','5m7 7m7 8M7 10',['7:.5 10:.5 14:1 12:.5 10:.5 7:1','r:1 5:.5 7:.5 10:2','8:.5 12:.5 15:1 14:.5 12:.5 8:1','r:1 10:.5 12:.5 14:2'],['12:.5 15:.5 17:1 15:.5 12:.5 8:1','14:2 10:2','12:.5 15:.5 19:1 17:.5 15:.5 12:1','14:1 17:1 22:2'],dict(B=39,L=81,M=80,C=5,A=90),{},dA='casa',dB='casa',bA='casa',bB='oct',cA=(('C','arp',60,70),('A','pad',52,60)),cB=(('C','arp',64,74),('A','pad',55,66)),seed=53,form='AB'),
 creditos=lambda:tema('creditos',142,4,'8 10 0m 0m 8 10 3 7','0m 8 3 10 0m 8 7 7',['12:1.5 10:.5 8:1 7:1','10:1.5 8:.5 5:2','7:.5 8:.5 7:.5 5:.5 3:1 7:1','12:4','12:1.5 15:.5 12:1 8:1','14:1.5 12:.5 10:2','15:.5 14:.5 10:.5 7:.5 3:2','11:4'],['7:.5 7:.5 12:.5 15:.5 19:2','20:1.5 19:.5 15:2','19:1 15:.5 14:.5 10:2','14:1.5 12:.5 10:1 5:1','7:.5 7:.5 12:.5 15:.5 24:2','20:1.5 24:.5 27:2','26:1 23:1 19:1 23:1','26:4'],dict(B=34,L='amp',M=61,C=18,P=48),{},dA='rock',dB='drive',bB='oct',cA=(('C','pad',55,70),),cB=(('P','pad',55,76),('C','sync',55,74)),gA='X..xx.x.X..xx.x.',gB='X.X.X.X.X.X.X.X.',seed=59,form='ABSB'))
def corta(name,bpm,key,C,L,dr,bs,gt,prog,seed=3):
    s=P(bpm,key,seed)
    for b,c in enumerate(C.split()):
        e=b==len(C.split())-1;s.drums(b,'nada' if e else dr,0,1);s.bass(b,c,'long' if e else bs);s.gtr(b,c,'X...............' if e else gt);s.comp('P',b,c,'pad',55,76);s.lead('L',b,L[b]);s.lead('M',b,L[b],48,84)
    s.mix(name,prog,{},len(C.split()),9,False)
M['victoria']=lambda:corta('victoria',150,4,'0m 8 3 10 0m',['0:.5 3:.5 7:.5 12:.5 10:.5 7:.5 10:1','8:.5 12:.5 15:1 12:.5 8:.5 12:1','7:.5 10:.5 15:1 14:.5 10:.5 7:1','14:.5 14:.5 17:1 14:1 10:1','12:3.6'],'drive','oct','X..xX..xX..xX.X.',dict(B=34,L='amp',M=61,P=48))
M['derrota']=lambda:corta('derrota',78,2,'0m 8 5m 7 0m',['7:1.5 5:.5 3:2','3:1.5 2:.5 0:2','8:1 5:1 0:2','2:2 -1:2','0:3.8'],'half','long','X.......X.......',dict(B=33,L=65,M=48,P=48))
if __name__=='__main__':
    from multiprocessing import Pool
    os.makedirs(OUT,exist_ok=True)
    def go(k):M[k]();return k
    with Pool(4) as p:
        for k in p.imap_unordered(go,sys.argv[1:] or list(M)):print(k,flush=True)
