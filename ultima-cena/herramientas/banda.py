"""Banda sonora original de LA ULTIMA CENA DEL 2026, pegada a los tiempos de la pelicula. El tema es el de los cinco (1 5 4 3 5 | 4 2 7,)."""
import sys,os;sys.path.insert(0,'/home/user/Paella/quinto-sello/tools')
from musica import *;from musica import mel,ac,voces;import json
SC=os.environ.get('CENA','/tmp/claude-0/s/191856514490/scratchpad/cena/');DUR=150.;R_=np.random.default_rng(2027);PI_=np.pi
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
# ------------------------------------------------ 1. 0-15: portada festiva (re mayor, 96)
a=Sec(0,2.5,2,'may')
a.ac('gui',0,'0 9m 5 7','arp',55,60);a.ac('gui',4,'0 7','X.xxX.xx',55,66);a.ac('cue',0,'0 9m 5 7s 0','pad',60,40);a.ba('cba',0,'0 9m 5 7 0','0:1.5 7:.5 12:1 7:1',72)
a.mel(['cla'],0,"1:.5 5:1 4:.5 3:.5 5:1.5 | 4:1 2:.5 4:.5 3:1 1:1",0,82);a.mel('cel',0,"1':.5 5':1 4':.5 3':.5 5':1.5 | 4':1 2':.5 4':.5 3':1 1':1",0,50)
a.mel('pzz',2,"r:.5 1:.5 r:1 r:.5 5:.5 r:1 | r:.5 7,:.5 r:1 r:.5 2:.5 r:1",0,60);a.pe(0,4,{('perc',83):'-.x.-.x.-.x.-.x.'},.8);a.pe(2,3,{('mano',200):'x.....x.x.......',('mano',201):'....-.......-...'},.55)
a.mel(['fla','cla'],4,"3:.5 4:.5 5:.5 6:.5 5:.5 6:.5 7:.5 2':.5",0,84);a.pe(4,1,{('perc',83):'x.x.x.x.x.x.x.x.'},.8)
for i in range(12):n('orq',12.5-1.2+i*.1,.12,38,30+i*5) # redoble al titulo
a.mel(['tpt','vln'],5,"1':.75 1':.25 5:1 4:.5 3:.5 5:.5 7:.5",0,104);a.mel(['hrn','trb'],5,"5:.75 5:.25 3:1 2:.5 1:.5 2:.5 4:.5",0,92);a.ac('cue',5,'0/7','pad',60,72);a.ba('cba',5,'0/7','0:.5 7:.5 12:.5 7:.5',100)
n('orq',12.5,2,49,104);n('tim',12.5,1,38,104);n('tim',14.375,.5,45,96);n('cam',12.5,2.4,62,80);a.pe(5,1,{('perc',83):'x.x.x.x.x.x.x.x.',('mano',200):'X.....x.X.x.....',('mano',201):'....X.......X.xx',('mano',202):'..x...x...x...x.'},.9);a.ac('gui',5,'0/7','X.xxX.xx',55,80)
# ------------------------------------------------ 2. 15-35: rumba guasona (re menor, 108)
b=Sec(15.,20/9,2,'arm');AB='0m 10 8 7 0m 10 8 5m 7'
b.ac('gui',0,AB,'x..xx.x.x..xx.x.',55,64);b.ba('cba',0,AB,'rumba',84);b.pe(0,9,{('mano',200):'X.....x.X.....x.',('mano',201):'....x..-....x.-.',('perc',70):'x-x-x-x-x-x-x-x-'},.72);b.pe(4,5,{('mano',202):'..x...x...x...x.',('perc',63):'..x...x...x...xx',('perc',64):'x..x..x.x..x..x.'},.62)
n('orq',15.,1.5,49,70);b.mel('fag',0,"1:.5 r:1.5 5,:.5 r:1.5 | r:4 | r:2 1:.25 r:.25 7,:.25 r:.25 6,:.25 r:.25 5,:.5 | r:4",-1,84);b.mel('cla',2,"r:1 6:.33 5:.33 4:.34 3:.5 r:1.5 | r:3 5:.25 r:.25 #4:.25 r:.25",0,76)
b.mel(['cla','pzz'],4,"5:.25 #4:.25 5:.5 r:3 | r:4 | r:4",0,72);b.mel('fag',6,"r:4 ",-1,70)
b.mel(['aco','cla'],7,"1:.5 5:1 4:.5 3:.5 5:.5 6:.5 5:.5 | 4:.5 5:.5 4:.5 2:.5 7,:.5 2:.5 1:.5 7,:.5",0,96);b.mel('tps',7,"r:.5 4:.25 4:.25 r:1 4:.25 4:.25 r:1.5 | r:.5 5:.25 5:.25 r:1 5:.25 5:.25 r:.5 5:.5 r:.5",0,80);b.ac('cue',7,'5m 7','pad',57,50)
# ------------------------------------------------ 3. 35-57.5 y 57.5-64: se calienta (mi menor, 128)
c=Sec(35.,1.875,4,'arm');AC='0m 0m 8 7 0m 5m 7 7 8 10 0m 7'
c.ac('gui',0,AC,'x.xxx.x.xxx.x.x.',55,60);c.ba('cba',0,'0m 0m 8 7 0m','moro',86);c.ba('cba',8,'8 10 0m 7','moro',92);W={('mano',200):'X..x..x.X...x...',('perc',64):'X..x..x.X..x..x.',('perc',62):'..x.x.xx..x.x.xx',('perc',54):'x.x.x.x.x.x.x.x.'}
c.pe(0,5,W,.60);c.pe(7,5,W,.66);c.pe(8,4,{('mano',202):'..x...x...x...x.'},.75);n('orq',35,1.5,49,66)
c.mel('tps',0,"r:.5 1':.25 r:.25 7:.25 1':.25 r:2.5 | r:4 | r:1.5 6:.25 6:.25 5:.5 r:1.5 | r:4 | r:1 1':.25 7:.25 6:.25 5:.25 4:.25 3:.25 2:.25 1:.25 r:1",0,74);c.mel('fag',1,"r:.5 1:.5 r:.5 #7,:.5 r:.5 1:.5 r:1 | r:4 | r:.5 5,:.5 r:.5 4,:.5 r:.5 5,:.5 r:1",-1,74)
# marcha del guardia: seca y solemne
for i in range(2):
    for j,m in enumerate((28,35,28,35)):n('trb',c.T(5+i,j),.22,m+12+(5 if i==0 else 0),84);n('fag',c.T(5+i,j),.22,m+12+(5 if i==0 else 0),80)
c.pe(5,2,{('orq',38):'X.xxX.x.X.xxX.xx'},.42);[n('mano',t,1,203,74) for t in(44.6,45.45,46.3,47.1)]
c.mel(['cla','pzz'],8,"3:.5 r:.5 2:.25 3:.25 4:.25 3:.25 r:2 | r:4",0,70)
c.mel(['aco','cla','vln'],10,"r:1.5 5:.5 1':.5 5:.5 6:.25 5:.25 4:.25 3:.25 | 4:.5 2:.5 7,:.5 2:.5 4:.5 6:.5 5:.5 #7:.5",0,96)
d=Sec(57.5,1.875,4,'arm');d.mel(['aco','cla','vln'],0,"1':1 5:.5 4:.5 3:.5 5:.5 1:1 ",0,96);d.ac('gui',0,'0m 0m 8','x.xxx.x.xxx.x.x.',55,60);d.ba('cba',0,'0m 0m 8','moro',86);d.pe(0,3,W,.6);d.mel('pzz',1,"r:1 1:.25 r:.25 5,:.25 r:.25 1:.25 r:1.75 | 1:.5 2:.5 3:.5 4:.5 5:.5 6:.5 #7:.5 r:.5",0,76);n('orq',57.5,1.5,49,80)
[n('tim',63.125+i*.08,.1,35,30+i*4) for i in range(11)];n('tps',64.0,.2,71,88);n('pzz',64.0,.2,71,96);n('cba',64.0,.3,35,96)
# discurso: himno de broma, demasiado emocionante
for t,dd,ch in((64.35,1.35,(55,62,67,71)),(65.7,1.3,(57,60,64,69)),(67.,1.12,(57,62,66,72))):[n(k,t,dd,x,v) for x in ch for k,v in(('cue',86),('cor',84),('org',52))];n('cba2',t,dd,ch[0]-12,80)
[n('arp',64.3+i*.055,1.4,x,72) for i,x in enumerate((43,50,55,59,62,67,71,74,79))];[n('arp',67.+i*.05,1.,x,78) for i,x in enumerate((50,54,57,60,62,66,69,72,74,78,81))]
for t,dd,m in((64.4,.9,71),(65.3,.4,74),(65.7,.8,76),(66.5,.5,74),(67.,1.12,78)):n('vso',t,dd,m,98);n('vln',t,dd,m+12,80)
CORTE=68.13
# ------------------------------------------------ 72.5-80: carcajada
e=Sec(72.5,1.875,4,'arm');e.ac('gui',0,'0m 8','x.xxx.x.xxx.x.x.',55,70);e.ba('cba',0,'0m 8','moro',94);e.pe(0,2,{**W,('mano',202):'..x...x...x...x.',('mano',201):'....X.......X.xx'},.75);n('orq',72.5,1.5,49,92);e.mel(['aco','cla','vln','tps'],0,"1':1 5':.75 4':.25 3':.5 5':.5 1':1 | 6:.5 1':.5 7:.5 6:.5 5:.5 4:.5 3:.5 2:.5",0,96)
e.mel('pzz',2,"1:.5 r:1.5 r:2 | r:4",0,84);n('cba',76.25,.4,40,90);n('mano',76.25,.5,200,90);e.mel('cla',2,"r:2 r:1 3:.5 2:.5 | 1:2 r:2",0,50);[n('chs',78.05,2.6,x,54) for x in(52,59,64,68)]
# ------------------------------------------------ 4. 80-103: fuera de cona (re mayor, lento)
B4=23/7;f=Sec(80.,B4,2,'may');AF='0 9m 5 7 0 5 5m'
f.ac('pia',0,AF,'arp',57,48);f.ac('chs',0,AF,'pad',52,52);f.ac('vls',2,'5 7 0 5 5m','pad',64,46);f.ba('cba2',0,AF,'larga',58,leg=.98)
f.mel('pia',0,"r:1 5:.5 1':1.5 7:.5 6:.5 | 5:2 r:2 | r:4 | r:4 | r:4 | r:4 | r:4",0,62);f.mel('vcs',0,"r:4 | r:1 1:1 5:1.5 4:.5 | 3:1 5:1 4:2 | 2:2 7,:1 2:1 | 1:1 5:1.5 4:.5 3:.5 5:.5 | 6:2 1':1 6:1 | b6:2 5:2",-1,70);f.mel('hrn',4,"1:3 r:1 | r:4 | r:4",0,46)
f.mel('cel',6,"1':.5 5':.5 4':.5 3':.5 5':2",0,48);f.mel('arp',5,"1:.5 4:.5 6:.5 1':.5 4':2 | r:4",0,46)
# ------------------------------------------------ 5. 103-118: la cuenta
h=Sec(103.,1.,2,'arm',2) # compas de un segundo, dos negras
for i in range(1,15): # latido de cuerdas graves, cada vez mas arriba
    t=103+i;k=(i-1)/13;ch=[(50,53,57),(50,53,57),(50,53,57),(50,53,57),(50,53,57),(50,53,57),(46,53,58),(46,53,58),(55,58,62),(55,58,62),(52,55,60),(52,55,61),(57,61,64),(57,61,64)][i-1]
    for j in range(4):n('chf',t+j*.25,.17,(ch[0]-12 if j%2==0 else ch[1]-12),56+44*k+(10 if j==0 else 0));n('cbf',t+j*.25,.2,38 if t<114 else 33,50+44*k) if j%2==0 else 0
    if t>=106:
        for j in range(8):n('vlf',t+j*.125,.1,[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12][j%4],38+58*k+(10 if j%4==0 else 0))
    if t>=108:
        n('cam',t,3.,62 if t<114 else 57,96);n('cam',t,3.,50 if t<114 else 45,84);n('tai',t,.9,43,84+3*(t-108));n('tai',t+.5,.5,50,56+4*(t-108));n('mano',t,1,203,70+4*(t-108))
        if t>=112:[n('tai',t+.25*j,.2,50,54+5*(t-112)) for j in(1,3)]
        for x in ch:n('cor',t,.98,x+(0 if t<112 else 12),66+4*(t-108));n('hrn',t,.96,x,62+4*(t-108))
for t,m in zip(range(108,118),(62,64,65,67,70,69,72,73,76,79)):n('tpt' if t>=113 else 'vln',t,.96,m,82+3*(t-108));n('vln',t,.96,m+12,78+3*(t-108))
for i in range(16):n('orq',116+i*.115,.12,38,24+i*6);n('tim',116+i*.115,.12,45,24+i*6)
n('mano',117.9,1,204,112);n('mano',107.95,1,204,64)
# ------------------------------------------------ 6. 118-126: FELIZ 2027
k=Sec(118.,2.,2,'may');AK='0 5 9m/5 7'
T1="1':1 5':1 4':.5 3':.5 5':1 | 6':1.5 5':.5 4':1 1':1 | 3':.5 3':.5 2':.5 1':.5 2':1 6:1 | 7:1.5 1':.5 2':2"
k.mel(['tpt','vln'],0,T1,0,116);k.mel(['hrn','trb'],0,"3:1 3':1 2':.5 1':.5 3':1 | 4':1.5 3':.5 1':1 6:1 | 1':.5 1':.5 7:.5 6:.5 6:1 4:1 | 5:1.5 6:.5 7:2",-1,100);k.ac('cor',0,AK,'pad',62,100);k.ac('cue',0,AK,'pad',60,96);k.ac('vlf',0,AK,'arp16',72,66);k.ba('cba',0,AK,'0:.5 12:.5 7:.5 12:.5 0:.5 12:.5 7:.5 12:.5',106);k.ba('cbf',0,AK,'0:1 0:1 0:1 0:1',96);k.ac('gui',0,AK,'X.xxX.xx',57,82)
k.pe(0,4,{('kit',36):'X.....x.X.x.....',('kit',38):'....X.......X..x',('kit',46):'x...x...x...x...',('perc',83):'x.x.x.x.x.x.x.x.',('mano',202):'....X.......X...',('tai',43):'X.......X.......'},.88)
for t in(118.,122.):n('orq',t,3,49,120);n('orq',t,3,57,110);n('tim',t,1.,38,118);n('mano',t,1,203,122)
for i in range(16):n('cam',118+.5*i,2.5,(74,69,66,62,69,74,66,69)[i%8],78-2*i)
[n('glk',118+i*.125,.5,(86,90,93,98,93,90)[i%6],58-i*.7) for i in range(48)];[n('tim',125.+i*.125,.12,45,40+i*4) for i in range(8)]
# ------------------------------------------------ 7. 126-150: con el corazon
l=Sec(126.,2.,2,'may');AL='5 7 9m 5 0 9m 5 7s/7'
l.ac('pia',0,AL,'arp16',57,50);l.ac('cue',0,AL,'pad',57,60);l.ac('chs',0,AL,'pad',50,58);l.ac('vls',4,'0 9m 5 7s/7','pad',67,56);l.ba('cba2',0,AL,'larga',74,leg=.98);l.pe(0,8,{('tai',43):'X...............',('tai',50):'..........x...x.',('kit',46):'x...-...x...-...'},.52);l.pe(4,4,{('kit',36):'X.....x...x.....',('kit',38):'........x.......'},.55)
l.mel('vcs',0,"6,:2 1:2 | 2:2 7,:2 | 1:1 5:1.5 4:.5 3:.5 5:.5 | 4:2 1:2",0,78);l.mel(['vls','hrn'],4,"1:1 5:1.5 4:.5 3:.5 5:.5 | 1':2 7:1 6:1 | 6:1.5 5:.5 4:1 6:1 | 5:2 7:1 2':1",0,72);n('orq',126,2,49,46);n('orq',134,2,49,54)
[n('orq',140.6+i*.115,.12,38,18+i*7) for i in range(12)];[n('tim',140.6+i*.115,.12,47,22+i*7) for i in range(12)];n('mano',141.95,1,204,96)
o=Sec(142.,2.,4,'may');AO='0/7 5/7';o.mel(['tpt','vln'],0,"1':1 5':1 4':.5 3':.5 5':1 | 6':1 5':.5 4':.5 3':1 2':1",0,116);o.mel(['hrn','trb'],0,"3':1 3':1 2':.5 7:.5 2':1 | 1':1 1':.5 1':.5 5:1 7:1",-1,102);o.ac('cor',0,AO,'pad',62,102);o.ac('cue',0,AO,'pad',60,98);o.ac('vlf',0,AO,'arp16',72,68);o.ba('cba',0,AO,'0:.5 12:.5 7:.5 12:.5',106);o.ba('cbf',0,AO,'0:1 0:1',98);o.ac('gui',0,AO,'X.xxX.xx',57,82)
o.pe(0,2,{('kit',36):'X.....x.X.x.....',('kit',38):'....X.......X..x',('kit',46):'x...x...x...x...',('perc',83):'x.x.x.x.x.x.x.x.',('mano',202):'....X.......X...',('tai',43):'X.......X.......'},.9)
n('orq',144.,2.,57,100);n('tim',144.,1,47,104);n('mano',144.,1,203,104)
for t in(142.,146.):n('orq',t,3.6,49,120);n('tim',t,1,40,116);n('mano',t,1,203,120)
[n('cam',142+i*.5,2.5,(76,71,68,64)[i%4],70) for i in range(8)]
for tr,ch,v in(('tpt',(76,80),104),('vln',(76,80,88),104),('hrn',(59,64,68),100),('trb',(52,59),100),('cor',(64,68,71,76),104),('cue',(52,59,64,68,71),100),('cba2',(28,40),104)):[n(tr,146.,2.3,x,v) for x in ch]
[n('arp',146+i*.045,2.4,x,84) for i,x in enumerate((40,47,52,56,59,64,68,71,76,80,83,88))];[n('pia',146+i*.05,2.8,x,74) for i,x in enumerate((40,52,59,64,68,71,76))];n('cam',146,3.,64,90);n('cam',146,3.,76,70)
for t,m in((147.2,76),(147.45,83),(147.7,81),(147.95,80),(148.2,88)):n('cel',t,1.4,m,56);n('glk',t,1.4,m+12,40)
# ================================================= orquesta: banco, programa, nivel, paneo, sala, expresion
OR=dict(gui=[(0,24,-19,-.28,.10,0),(0,25,-26,.30,.10,0)],cba=[(0,32,-19,0,.05,0)],cla=[(17,71,-22,.20,.25,1)],fla=[(17,73,-24,.1,.28,1)],fag=[(17,70,-21,-.25,.2,1)],cel=[(0,8,-27,.35,.35,0)],pzz=[(20,45,-22,-.2,.22,0),(30,45,-25,.2,.22,0)],cue=[(31,49,-23,.12,.3,1),(21,49,-24,-.35,.3,1),(41,49,-25,.4,.3,1)],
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
    # el parón: el disco se frena de golpe
    def freno(x):
        a,b=int((CORTE-.0)*SR),int((CORTE+.26)*SR);u=np.arange(b-a)/(b-a);pos=a+(b-a)*(u-u*u/2)*1.;y=x.copy()
        for c_ in(0,1):y[a:b,c_]=np.interp(pos,np.arange(a-10,b+10),x[a-10:b+10,c_])*(1-u)**.6
        y[b:int(72.45*SR)]=0;return y
    pre=seco.copy();pre[int(CORTE*SR):int(72.3*SR)]=0;w=np.ones(len(seco));i0=int(117.93*SR);w[i0-int(.03*SR):i0]=np.linspace(1,.0,int(.03*SR));w[i0:int(117.99*SR)]=0
    m=freno(seco)*w[:,None];r=rev(sala_,'teatro');r[int(CORTE*SR):int(CORTE*SR)+int(.3*SR)]*=np.linspace(1,0,int(.3*SR))[:,None];r[int(CORTE*SR)+int(.3*SR):int(72.4*SR)]=0;m=m+hp(r,180)*1.15
    m=comp(m,.22,2.,.02,.2);t=np.arange(len(m))/SR;f_=np.interp(t,[0,.02,148.4,150],[0,1,1,0])**1.3;m=m*f_[:,None];np.save(SC+'musica.npy',m.astype(np.float32))
    for a_,b_ in((0,5),(5,10),(12,15),(15,30),(30,35),(35,56),(57,64),(64.3,68),(68.5,72.3),(72.5,76),(76,80),(80,99),(99,103),(103,108),(108,113),(113,118),(118,125),(126,134),(134,142),(142,146),(146,149)):x=m[int(a_*SR):int(b_*SR)];print(a_,b_,'%.1f LUFS pico %.2f'%(lufs(x),np.abs(x).max()))
