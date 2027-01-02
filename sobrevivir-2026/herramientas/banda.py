"""Banda sonora original de OPERACION: SOBREVIVIR A 2026, pegada a los tiempos de la pelicula. Tema: 3 5 2' 1' 6 5 | 4 6 3' 2' 7 1'"""
import sys,os;sys.path.insert(0,'/home/user/Paella/quinto-sello/tools')
from musica import *;from musica import mel,ac,voces;import json
SC=os.environ.get('SOB','/tmp/claude-0/s/191856514490/scratchpad/sob/');DUR=160.;R_=np.random.default_rng(227);PI_=np.pi
P={} # pista -> notas con tiempo en segundos
def n(tr,t,d,m,v):P.setdefault(tr,[]).append((max(0.,t+R_.normal(0,.004)),max(.04,d),int(m),float(np.clip(v+R_.normal(0,3),8,127))))
class Sec:
    def __init__(s,t0,bar,ton,mo,bpb=4):s.t0=t0;s.q=bar/bpb;s.bar=bar;s.ton=ton;s.mo=mo;s.B=bpb;s.pc={}
    def T(s,b,q=0.):return s.t0+b*s.bar+q*s.q
    def mel(s,tr,b,m,oc=0,v=90,leg=.96):
        for t,d,g in mel(m,s.mo,s.B)[0]:
            for x in ([tr] if isinstance(tr,str) else tr):n(x,s.T(b,t),d*s.q*leg,60+s.ton+g+12*oc,v+(5 if t%s.B==0 else 0))
    def ac(s,tr,b,acs,pt,lo=55,v=62,leg=.99,nv=3):
        for i,a in enumerate(acs.split()):
            half=a.split('/');
            for h,a1 in enumerate(half):
                r,Q_=ac(a1);pcs=[(s.ton+r+x)%12 for x in Q_];k=voces(pcs,s.pc.get(tr),lo-3,lo+15,nv);s.pc[tr]=k;L=s.B/len(half);q0=h*L
                if pt=='pad':[n(tr,s.T(b+i,q0),L*s.q*leg,x,v) for x in k]
                elif pt=='arp':
                    E_=k+[x+12 for x in k];[n(tr,s.T(b+i,q0+j*.5),1.1*s.q,E_[(0,2,1,3,2,4,3,1)[j%8]%len(E_)],v+(10 if j%4==0 else 0)) for j in range(int(L*2))]
                elif pt=='arp16':
                    E_=k+[x+12 for x in k];[n(tr,s.T(b+i,q0+j*.25),.5*s.q,E_[(0,1,2,3,4,3,2,1)[j%8]%len(E_)],v+(12 if j%4==0 else 0)) for j in range(int(L*4))]
                else:
                    for j,c in enumerate((pt*4)[:int(L*4)]):
                        if c!='.':
                            w=k if (j//2)%2==0 else k[::-1];[n(tr,s.T(b+i,q0+j*.25)+z*.009,.32*s.q if c=='x' else .5*s.q,x,v+(14 if c=='X' else 0)-z*2) for z,x in enumerate(w)]
    def ba(s,tr,b,acs,pt,v=88,lo=28,leg=.86):
        for i,a in enumerate(acs.split()):
            half=a.split('/')
            for h,a1 in enumerate(half):
                L=s.B/len(half);ra=lo+(s.ton+ac(a1)[0]-lo)%12;q0=0
                for x in (BA[pt] if pt in BA else pt).split():
                    g,_,d=x.partition(':');d=float(d)
                    if g!='r' and q0<L:n(tr,s.T(b+i,h*L+q0),min(d,L-q0)*s.q*leg,ra+int(g),v+(8 if q0==0 else 0))
                    q0+=d
    def pe(s,b,nb,D,v=1.,desde=0,hasta=99): # percusion: {(pista,nota):patron}
        for i in range(nb):
            for (tr,no),g in D.items():
                for j,c in enumerate((g*4)[:int(4*s.B)]):
                    if c!='.' and desde<=j/4<hasta:n(tr,s.T(b+i,j*.25),.1 if no!=203 else 1.,no,{'x':62,'X':102,'-':38}[c]*v)

from reparto import S_PAS,S_OFI,S2,S3,R0,RS,RP,RJ,S4,S4B,S5,DA,S6,GR,VU,MN,T as Tf,E as Ef
def golpe_(t,m=36,v=96):n('orq',t,.25,38,v*.7);n('tim',t,.5,m+9,v);n('trb',t,.22,m+12,v*.8);n('pzz',t,.2,m+24,v)
def tachan(t,ton,v=86):[n(k,t+a,.16,60+ton+d,v+(8 if a else 0)) for a,d in((0,-5),(.17,0)) for k in('pzz','cla')];n('tub',t+.17,.25,36+ton,v);n('perc',t+.17,.1,76,60)
TEM="3:.5 5:.5 2':1 1':.5 6:.5 5:1 | 4:.5 6:.5 3':1 2':.5 7:.5 1':1";TEM2="3':1.5 2':.5 1':1 6:1 | 7:.5 1':.5 2':1 5:2"
CORTO="3:.25 r:.25 5:.25 r:.25 2':.5 r:.5 1':.25 r:.25 6:.25 r:.25 5:.5 r:.5 | 4:.25 r:.25 6:.25 r:.25 3':.5 r:.5 2':.25 r:.25 7:.25 r:.25 1':.5 r:.5"
OFI_={('perc',76):'x...x...x...x...',('perc',77):'..x...x...x...x.',('perc',42):'x-x-x-x-x-x-x-x-'}
# ------------------------------------------------ 1. 0-3.5: presentacion (fa mayor)
a=Sec(0,1.75,5,'may');a.mel(['fla','vln'],0,TEM,0,96);a.mel(['cla','hrn'],0,"1:.5 3:.5 6:1 6:.5 4:.5 3:1 | 1:.5 4:.5 1':1 6:.5 5:.5 5:1",0,78);a.mel('glk',0,TEM,1,48)
a.ac('cue',0,'0/9m 5/7','pad',57,60);a.ba('cba',0,'0/9m 5/7','0:.5 7:.5 12:.5 7:.5',88);a.ac('pzz',0,'0/9m 5/7','..x...x...x...x.',60,66);a.pe(0,2,{('perc',42):'x-x-x-x-x-x-x-x-',('kit',36):'X.......X.......',('kit',38):'....x.......x.xx'},.6);n('orq',0,2.,49,84);n('cam',0,2.,65,70);[n('arp',2.7+i*.05,1.,x,60) for i,x in enumerate((53,57,60,65,69,72,77,81))]
# ------------------------------------------------ 2. 3.5-25.7: la oficina (tuba, pizzicatos y maquina de escribir)
B1=(S2-3.5)/12;b=Sec(3.5,B1,5,'may');AB='0 0 5 7 0 9m 2m 7 0 5 2m/7 0'
b.ba('tub',0,AB,'0:.5 r:1.5 7,:.5 r:1.5'.replace('7,','-5'),74);b.ac('pzz',0,AB,'....x.......x...',60,58);b.pe(0,12,OFI_,.62);b.ac('gui',4,'0 9m 2m 7 0 5 2m/7 0','....x.....x.x...',55,46);b.ba('cba',4,'0 9m 2m 7 0 5 2m/7 0','0:1 7:1 0:1 7:1',62)
b.mel('fag',0,"r:4 | r:2 5:.25 r:.25 3:.25 r:.25 1:.5 r:.5 | r:4 | r:2 7:.25 r:.25 5:.25 r:.25 2:.5 r:.5",-1,70);b.mel('cla',4,"r:2 3:.25 5:.25 6:.25 5:.25 r:1 | r:4 | r:3 6:.25 5:.25 4:.25 2:.25 | r:4",0,68);b.mel('mar',6,CORTO,0,54);b.mel(['cla','pzz'],8,CORTO,0,64);b.mel('fla',10,"r:2 6:.5 5:.5 4:.5 2:.5 | 1:.5 r:.5 5,:.25 r:.25 1:.5 r:2",0,64)
[n('perc',S2-1.02+i*.11,.1,42,36+4*i) for i in range(6)];tachan(Ef('b3',.08),5,92)
# ------------------------------------------------ 3. 25.7-50: el misterio del oficio (re menor, de puntillas)
B2=(S3-S2)/12;c=Sec(S2,B2,2,'arm');AC='0m 0m 8 7 0m 5m 7 7 0m 8 5m/7 0m'
c.ba('pzb',0,AC,'0:.5 r:.5 7:.5 r:.5 0:.5 r:.5 7:.5 r:.5',72);c.ac('pzz',0,AC,'..x...x...x...x.',60,48);c.pe(0,12,{('perc',75):'x.....x.....x...',('perc',42):'..-...-...-...-.',('perc',70):'x-x-x-x-x-x-x-x-'},.52)
n('perc',S2+.05,1.,58,70);c.mel('fag',0,"1:.5 r:.25 2:.25 3:.5 r:.5 #4:.5 5:.5 r:1 | r:4 | r:4 | r:2 7,:.25 r:.25 2:.25 r:.25 4:.5 r:.5",-1,76);c.mel('cla',1,"r:3 5:.25 #4:.25 5:.5 | r:4 | r:2 6:.5 5:.5 r:1",0,60);c.mel(['fag','tps'],5,"r:2 4:.25 3:.25 2:.25 1:.25 r:1 | r:4 | r:2 5,:.5 r:.5 5,:.5 r:.5",-1,66);c.mel('mar',4,"1:.25 3:.25 5:.25 3:.25 r:3 | r:4 | 7,:.25 2:.25 4:.25 2:.25 r:3",0,50);c.mel(['cla','pzz'],8,"r:1 5:.25 r:.25 6:.25 r:.25 5:.25 r:.25 3:.25 r:.25 r:1 | r:4 | 4:.25 r:.25 6:.25 r:.25 r:1 7:.25 r:.25 2':.25 r:.25 r:1",0,60)
for t in(Ef('r1',.03),Ef('s3',.05),Ef('m4',.0)):n('perc',t,.6,58,54);n('pzz',t,.2,50,70)
[n('chs',Ef('r2',-1.2),1.3,x,40) for x in(50,53,56,59)];tachan(Ef('r5',.10),2,92);n('perc',Ef('r5',.27),.3,49,50)
# ------------------------------------------------ 4. 50-71: los dos cohetes
for j in range(int((R0-S3)/.42)):n('cbf',S3+j*.42,.2,38,40+j*4);n('chf',S3+j*.42+.21,.16,50,34+j*4)
n('perc',S3+.02,1.,49,40)
for i in range(18):n('orq',R0+.02+i*(RS-R0-.08)/18,.1,38,20+i*4)
n('tim',R0,1.,38,70);[n('chf',R0,RS-R0-.1,x,58) for x in(50,53,57)];n('perc',RS-.42,.1,76,80);n('perc',RS-.21,.1,76,88)
d=Sec(RS,(RJ-RS)/3,2,'arm');AD='0m 0m 7';W2={('kit',36):'X...X...X...X...',('kit',38):'..x...x...x...xx',('perc',42):'x.xxx.xxx.xxx.xx'}
d.pe(0,3,W2,.95);d.ba('cba',0,AD,'0:.5 12:.5 0:.5 12:.5 0:.5 12:.5 7:.5 12:.5',104);d.ac('vlf',0,AD,'arp16',74,84);d.mel(['xil','fla','vln'],0,"1:.25 2:.25 3:.25 4:.25 5:.25 6:.25 5:.25 4:.25 3:.25 5:.25 1':.25 5:.25 3:.25 5:.25 1':.25 2':.25 | 3':.25 2':.25 1':.25 #7:.25 1':.25 #7:.25 6:.25 5:.25 6:.25 5:.25 4:.25 3:.25 4:.25 5:.25 6:.25 #7:.25",0,92);d.mel(['tpt','trb'],0,"r:.5 5:.25 5:.25 1':.5 r:.5 r:.5 5:.25 5:.25 1':.5 r:.5 | r:.5 1':.25 1':.25 3':.5 r:.5 2':.5 1':.5 #7:.5 r:.5",-1,84)
n('orq',RS,1.5,49,96);n('orq',RP,2.5,49,116);n('tim',RP,1.,38,112);n('mano',RP,1,203,96);[n(k,RP,.75,x,100) for k,x in(('tpt',74),('tpt',78),('tpt',81),('hrn',62),('hrn',69),('trb',50),('cue',62),('cue',66),('cue',69))]
for i in range(4):n('trb',RP+1.0+i*.22,.2 if i<3 else .7,(57,56,55,54)[i]-2,(76,72,68,70)[i]) # el que llega segundo
B3=(S4-RJ)/7;f=Sec(RJ,B3,5,'may');AF='0 5 7 0 9m 2m/7 0';f.ba('tub',0,AF,'0:.5 r:1.5 -5:.5 r:1.5',74);f.ac('pzz',0,AF,'....x.......x...',60,58);f.ac('gui',0,AF,'..x...x.x.x...x.',55,48);f.ba('cba',0,AF,'0:1 7:1 0:1 7:1',64);f.pe(0,7,OFI_,.66)
f.mel('tps',0,"r:3 5:.25 5:.25 1':.5 | r:4 | r:2 4:.25 3:.25 2:.25 1:.25 r:1",0,64);f.mel(['cla','mar'],3,"r:1 5:.5 6:.5 5:.5 3:.5 r:1 | r:4 | r:4 ",0,58);f.mel(['cla','pzz','fla'],6,"3:.25 r:.25 5:.25 r:.25 2':.5 1':.5 6:.25 5:.25 r:.5 1':.5 r:.5",0,74)
# ------------------------------------------------ 5. 71-89: pausas estrategicas (sol menor, medio tango)
B5=(S4B-S4)/5;g=Sec(S4,B5,7,'arm');AG_='0m 5m 7 0m 8/7';g.ba('pzb',0,AG_,'0:1 7:.5 7:.5 0:1 7:1',82);g.ac('aco',0,AG_,'x.......x...x...',60,46);g.ac('pzz',0,AG_,'....x...x...x...',62,50);g.pe(0,5,{('perc',75):'x.....x...x.x...',('perc',70):'x-x-x-x-x-x-x-x-',('mano',200):'x.......x...x...'},.6);g.mel(['cla','aco'],0,"5:.5 #4:.25 5:.25 b6:.5 5:.5 r:2 | r:4 | r:2 #7,:.5 2:.5 4:.5 r:.5 | r:4 | r:4",0,64);tachan(Ef('r6',.10),7,84)
B6=(S5-S4B)/5;h=Sec(S4B,B6,7,'arm');h.ba('pzb',0,'0m','0:.5 2:.5 3:.5 5:.5 7:.25',92);h.pe(0,1,{('perc',75):'x.x.x.x.........',('perc',42):'x-x-x-x-........'},.8)
tm=Tf('m6')-.06;n('perc',tm,1.2,58,84);n('pzz',tm,.2,43,92);n('cba',tm,.3,31,96);n('tim',tm,.4,43,66);[n('vlf',tm,1.5,x,30) for x in(67,70,73)] # pillados
h.ba('pzb',1,'5m 7 8 7','0:.5 r:1.5 0:.5 r:1.5',62);h.ac('pzz',1,'5m 7 8 7','......x.......x.',60,42);h.pe(1,4,{('perc',76):'x.......x.......',('perc',77):'....x.......x...'},.6);h.mel('fag',2,"r:2 5,:.25 r:.25 6,:.25 r:.25 7,:.5 r:.5 | r:4",-1,62);tachan(Ef('i1',.06),7,96)
# ------------------------------------------------ 6. 89-112: caos organizado, cada vez mas arriba
B7=(S6-S5)/16;K=Sec(S5,B7,2,'arm');AK='0m 0m 8 7 0m 5m 7 7';K.ba('cba',0,AK,'0:.5 12:.5 0:.5 12:.5 0:.5 12:.5 7:.5 12:.5',90);K.ac('pzz',0,AK,'..x...x...x...x.',62,64);K.pe(0,8,{('kit',36):'X.......X.......',('perc',42):'x.x.x.x.x.x.x.x.',('perc',76):'x...x...x...x...',('perc',77):'..x...x...x..xx.'},.72);K.pe(2,6,{('kit',38):'....x.......x...'},.72);K.pe(4,4,{('perc',54):'..x...x...x...x.',('perc',56):'x.....x.....x...'},.55)
K.ac('gui',0,AK,'x.x.xxx.x.x.xxx.',55,50);K.mel(['cla','xil'],0,"1:.25 2:.25 3:.25 1:.25 5:.5 5:.5 6:.25 5:.25 4:.25 3:.25 2:.5 5,:.5 | 1:.25 2:.25 3:.25 1:.25 5:.5 1':.5 #7:.25 1':.25 #7:.25 6:.25 5:.5 r:.5",0,78);K.mel(['fla','xil'],2,"6:.25 1':.25 6:.25 4:.25 r:1 6:.25 1':.25 6:.25 4:.25 r:1 | 5:.25 #7:.25 2':.25 #7:.25 r:3",0,66);K.mel('fag',4,"r:2 1:.25 r:.25 5,:.25 r:.25 1:.5 r:.5 | r:4 | 5,:.25 r:.25 7,:.25 r:.25 2:.5 r:.5 r:2",-1,72);K.mel(['cla','fla'],6,"r:2 5:.25 6:.25 #7:.25 1':.25 2':.25 #7:.25 5:.5 | 5:.25 6:.25 5:.25 4:.25 2:.25 4:.25 2:.25 #7,:.25 5,:.5 r:.5 5:.5 r:.5",0,74);K.ac('vlf',4,'0m 5m 7 7','arp16',72,44)
CO1=S5+8*B7;n('orq',S5,1.6,49,84);golpe_(CO1,34,104);n('perc',CO1+.02,1.2,58,70) # Isaac mira a camara: silencio
L2=Sec(S5+10.5*B7-.5*B7,B7,4,'arm');AL='0m 8 5m 7 0m 7'[:];L2.T0=0
m_=Sec(S5+10.5*B7,(S6-S5-10.5*B7)/5.5,4,'arm');AM='0m 8 5m/7 0m 7 7';m_.ba('cba',0,'0m 8 5m/7 0m 7','0:.5 12:.5 0:.5 12:.5 0:.5 12:.5 7:.5 12:.5',98);m_.ac('pzz',0,'0m 8 5m/7 0m 7','..x...x...x...x.',62,66);m_.ac('vlf',0,'0m 8 5m/7 0m 7','arp16',74,62);m_.ac('gui',0,'0m 8 5m/7 0m 7','x.x.xxx.x.x.xxx.',55,56)
m_.pe(0,5,{('kit',36):'X...x...X...x...',('kit',38):'....X.......X..x',('perc',42):'x.x.x.x.x.x.x.x.',('perc',76):'x...x...x...x...',('perc',77):'..x...x...x..xx.',('perc',54):'..x...x...x...x.'},.85);n('orq',m_.T(0),1.6,49,88)
m_.mel(['tps','cla'],0,"r:3 5:.25 5:.25 1':.5 | r:4 | r:4",0,70);m_.mel('trb',0,"1:.5 r:.5 5,:.5 r:.5 1:.5 r:1.5 | 6,:.5 r:.5 3:.5 r:.5 r:2 | r:4",-1,72)
D0=DA;D1=Sec(DA,(S6-DA)/2,4,'arm');D1.mel(['xil','fla','vln'],0,"1:.25 2:.25 3:.25 4:.25 5:.25 6:.25 #7:.25 1':.25 2':.25 1':.25 #7:.25 6:.25 5:.25 6:.25 #7:.25 1':.25 | 2':.25 3':.25 4':.25 3':.25 2':.25 1':.25 #7:.25 6:.25 5:.5 #7:.5 2':.5 r:.5",0,92);D1.mel(['tpt','trb','hrn'],0,"1:.5 1:.25 1:.25 5:1 b6:.5 5:.5 4:1 | 5:1 5:1 5:.5 r:1.5",-1,86);[n('orq',S6-.9+i*.07,.1,38,24+i*6) for i in range(12)];n('mano',S6-.02,1,204,70)
# ------------------------------------------------ 7. 112-138: termina el trabajo (re mayor, calido)
B8=(Tf('m11')-S6)/10;p=Sec(S6,B8,2,'may');AP='0 9m 5 7 0 9m 5 7 5 7s/7'
p.ac('pia',0,AP,'arp',57,48);p.ac('cue',0,AP,'pad',57,44);p.ba('cba2',0,AP,'larga',62,leg=.98);p.ac('gui',2,'5 7 0 9m 5 7 5 7s/7','x...x.x...x.x...',55,44);p.pe(0,8,{('perc',70):'x-x-x-x-x-x-x-x-',('mano',200):'x.....x.x.......',('perc',81):'....-.......-...'},.5);n('orq',S6,2.4,49,56);[n('arp',S6-.1+i*.06,1.8,x,66) for i,x in enumerate((50,54,57,62,66,69,74,78))]
p.mel(['cla','cel'],0,TEM,0,62);p.mel('vcs',2,"4:1 6:1 1':1.5 6:.5 | 2:2 5:1 4:1 | 3:3 2:1 | 1:2 3:1 5:1 | 6:2 1':2 | 7:1.5 6:.5 5:2 | 4:1 5:1 6:1 1':1 | 1':2 7:2",-1,60);p.mel('hrn',6,"4:2 3:2 | 2:3 r:1",0,46);p.mel('cel',5,"r:2 5':.5 3':.5 1':1 | r:4 | r:2 2':.5 7:.5 5:1",0,42);p.mel('fla',7,"r:3 5:.5 6:.5 | 1':1.5 6:.5 4:1 r:1",0,50)
# ------------------------------------------------ 8. 138-151: las palabras del jefe
B9=(MN-Tf('m11'))/5;q=Sec(Tf('m11'),B9,2,'may');AQ_='0 9m 5 0/7 5/7s';q.ac('pia',0,'0 9m 5 0/7','arp',57,44);q.ac('chs',0,AQ_,'pad',50,56);q.ac('vls',1,'9m 5 0/7 5/7s','pad',64,50);q.ba('cba2',0,AQ_,'larga',66,leg=.98);q.mel('vcs',0,"3:.5 5:.5 2':1.5 1':.5 5:1 | 6:2 5:1 3:1 | 4:.5 6:.5 3':1.5 2':.5 1':1 | 5:2 7:2",-1,74);q.mel('hrn',2,"r:2 1:1 6,:1 | 1:1 3:1 2:2 | 4:2 5:1 6:1",0,54);q.ac('cor',3,'0/7 5/7s','pad',62,54);q.mel(['vln'],3,"r:2 5:1 7:1 | 1':1 6:1 7:1 2':1",0,66)
for i in range(15):v=16+i*6;n('orq',Ef('m12')-.35+i*.095,.11,38,v);n('tim',Ef('m12')-.35+i*.095,.11,45,v)
n('mano',MN-.10,1,204,104)
# ------------------------------------------------ 9. 151-160: FELIZ 2027
BZ=1.72;z=Sec(MN,BZ,2,'may');AZ='0/9m 5/7 9m/5 7 0';z.mel(['tpt','vln'],0,TEM+" | "+TEM2,0,114);z.mel(['hrn','trb'],0,"1:.5 3:.5 5:1 6:.5 3:.5 3:1 | 4:.5 4:.5 1':1 7:.5 5:.5 5:1 | 1':1.5 7:.5 6:1 4:1 | 5:.5 5:.5 7:1 7,:2",0,96);z.mel('glk',0,TEM+" | "+TEM2,1,56);z.ac('cor',0,'0/9m 5/7 9m/5 7','pad',62,100);z.ac('cue',0,'0/9m 5/7 9m/5 7','pad',60,96);z.ac('vlf',0,'0/9m 5/7 9m/5 7','arp16',72,66);z.ba('cba',0,'0/9m 5/7 9m/5 7','0:.5 12:.5 7:.5 12:.5',104);z.ba('cbf',0,'0/9m 5/7 9m/5 7','0:1 0:1',96);z.ac('gui',0,'0/9m 5/7 9m/5 7','X.xxX.xx',57,80)
z.pe(0,4,{('kit',36):'X.....x.X.x.....',('kit',38):'....X.......X..x',('kit',46):'x...x...x...x...',('perc',83):'x.x.x.x.x.x.x.x.',('mano',202):'....X.......X...',('tai',43):'X.......X.......'},.9)
for t in(MN,MN+2*BZ):n('orq',t,3,49,118);n('tim',t,1.,38,116);n('mano',t,1,203,120)
n('orq',MN,3,57,108);[n('cam',MN+.43*i,2.4,(74,69,66,62)[i%4],74) for i in range(16)];tz=MN+4*BZ;[n('tim',tz-.55+i*.07,.1,45,50+i*8) for i in range(8)]
n('orq',tz,3,49,120);n('orq',tz,3,57,104);n('tim',tz,1.4,38,118);n('mano',tz,1,203,118)
for tr,ch,v in(('tpt',(69,74,78),106),('vln',(74,78,86),104),('hrn',(57,62,66),100),('trb',(50,57),100),('cor',(62,66,69,74),104),('cue',(50,57,62,66,69),100),('cba2',(26,38),104)):[n(tr,tz,1.85,x,v) for x in ch]
[n('arp',tz+i*.04,2.,x,84) for i,x in enumerate((38,45,50,54,57,62,66,69,74,78,81,86))];n('cam',tz,2.,62,90)
# ================================================= orquesta: banco, programa, nivel, paneo, sala, expresion
OR=dict(tub=[(0,58,-22,.12,.16,1)],pzb=[(50,45,-20,.05,.12,0),(0,32,-28,.05,.08,0)],mar=[(0,12,-24,-.25,.22,0)],xil=[(0,13,-24,.28,.22,0)],gui=[(0,24,-19,-.28,.10,0),(0,25,-26,.30,.10,0)],cba=[(0,32,-19,0,.05,0)],cla=[(17,71,-22,.20,.25,1)],fla=[(17,73,-24,.1,.28,1)],fag=[(17,70,-21,-.25,.2,1)],cel=[(0,8,-27,.35,.35,0)],pzz=[(20,45,-22,-.2,.22,0),(30,45,-25,.2,.22,0)],cue=[(31,49,-23,.12,.3,1),(21,49,-24,-.35,.3,1),(41,49,-25,.4,.3,1)],
tpt=[(17,56,-20,.18,.28,1)],tps=[(17,59,-23,.25,.2,1)],trb=[(17,57,-22,.35,.26,1)],hrn=[(17,60,-22,-.30,.34,1)],vln=[(21,49,-21,-.40,.3,1),(20,48,-27,-.3,.3,0)],vls=[(21,49,-23,-.35,.36,1)],chs=[(41,49,-23,.35,.34,1)],vcs=[(41,49,-20,.22,.34,1),(17,42,-24,.12,.3,1)],vso=[(17,40,-20,-.12,.32,1)],
aco=[(18,21,-22,.32,.14,1),(17,23,-28,.25,.14,1)],cor=[(17,52,-22,0,.42,1),(17,53,-27,0,.42,1)],org=[(0,19,-28,0,.4,0)],cba2=[(51,49,-23,.2,.25,1)],arp=[(0,46,-23,-.45,.32,0)],pia=[(8,0,-20,-.05,.24,0)],cam=[(0,14,-20,.30,.45,0)],glk=[(0,9,-29,.35,.3,0)],
chf=[(40,48,-20,.3,.24,0)],cbf=[(50,48,-21,.15,.2,0)],vlf=[(20,48,-23,-.35,.26,0)],tai=[(0,116,-19,0,.32,0)],tim=[(0,47,-21,.2,.32,0)],kit=[(128,0,-20,0,.12,0)],perc=[(128,0,-25,.22,.12,0)],orq=[(128,48,-21,0,.3,0)],mano=[('pega',0,-18,0,.09,0)])
def pista(tr):
    N=P[tr];o=np.zeros((int(DUR*SR),2));s=np.zeros_like(o)
    for ba,pg,lv,pa,sa_,ex in OR[tr]:
        x=pega([(t,d,m,v) for t,d,m,v in N],60,DUR) if ba=='pega' else toca([(t,d,m,v) for t,d,m,v in N],ba,pg,60,DUR,ex)
        if tr in('tim','tai') and ba!='pega':x=x
        l=lufs(x,True);x=x*10**((lv-l)/20) if l>-90 else x;x=hp(x,30 if tr in('cba','cba2','cbf','tai','tim','mano','orq','kit') else 90);x=pan(x,pa,.8);o+=x;s+=x*sa_
    return tr,o.astype(np.float32),s.astype(np.float32)
if __name__=='__main__':
    from multiprocessing import Pool
    seco=np.zeros((int(DUR*SR),2));sala_=np.zeros_like(seco);S_=np.zeros_like(seco)
    with Pool(int(os.environ.get('PROC','2'))) as p:
        for tr,o_,s in p.imap_unordered(pista,list(P)):
            print(tr,len(P[tr]),'pico %.2f'%np.abs(o_).max(),flush=True);seco+=o_;sala_+=s
    t=np.arange(len(seco))/SR;w=np.ones(len(seco))
    for a_,b_,s_ in((CO1+.45,S5+10.5*B7-.02,.12),(MN-.16,MN-.012,.03)):w*=1-np.interp(t,[a_-s_,a_,b_-.004,b_],[0,1,1,0]) # silencios con intencion
    r=rev(sala_,'teatro');m=seco*w[:,None]+hp(r,180)*1.10*np.maximum(w,.35)[:,None]
    m=comp(m,.22,2.,.02,.2);t=np.arange(len(m))/SR;f_=np.interp(t,[0,.02,158.9,160],[0,1,1,0])**1.3;m=m*f_[:,None];np.save(SC+'musica.npy',m.astype(np.float32))
    for a_,b_ in((0,3.5),(3.5,25),(26,50),(50,54),(54.6,57.8),(58,71),(71,80),(81,89),(89.2,100),(101,103.8),(104.2,111.8),(112,125),(125,137),(138,151),(151.1,158),(158,160)):x=m[int(a_*SR):int(b_*SR)];print(a_,b_,'%.1f LUFS pico %.2f'%(lufs(x),np.abs(x).max()))
