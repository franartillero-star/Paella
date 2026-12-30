"""Banda sonora original: rock electronico y synthwave. Cada tema son dos capas que suenan a la vez:
m_X.ogg (sintetizadores, paseo) y m_X_x.ogg (bateria de rock y guitarras, combate). uso: musica.py salida [temas]"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.signal import butter,sosfilt,lfilter
import rock as K
from rock import SR,Song,sos,rev,pan,render,amp,master,chord
K.O=sys.argv[1] if len(sys.argv)>1 else '.'
F=lambda n:440*2**((n-69)/12);NM=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def mel(s): # "nota:dur nota:dur" en semitonos sobre la tonica; r = silencio
    o=[];t=0.
    for q in s.split():
        a,d=q.split(':');d=float(d)
        if a!='r':o.append((t,d,int(a)))
        t+=d
    return o
def saw(f,t,p=0.): x=(f*t+p)%1;dt=f/SR;y=2*x-1;y-=np.where(x<dt,-(1-x/dt)**2,0)+np.where(x>1-dt,(1-(1-x)/dt)**2,0);return y
def adsr(n,a,d,s,r): 
    t=np.arange(n)/SR;L=n/SR;e=np.minimum(t/a,1)*(s+(1-s)*np.exp(-np.maximum(t-a,0)/d));return e*np.clip((L-t)/r,0,1)
class Syn:
    def __init__(s,bpm,bars): s.b=60/bpm;s.n=int((bars*4+4)*s.b*SR);s.ch={};s.c={}
    def bus(s,k): return s.ch.setdefault(k,np.zeros((s.n,2)))
    def put(s,k,t,x,g=1.,p=0.):
        i=int(t*s.b*SR);B=s.bus(k);x=x[:max(0,s.n-i)]
        if x.ndim==1:a=(p+1)*np.pi/4;B[i:i+len(x),0]+=x*g*np.cos(a)*1.4;B[i:i+len(x),1]+=x*g*np.sin(a)*1.4
        else:B[i:i+len(x)]+=x*g
    def nt(s,kind,n,d):
        q=(kind,n,round(d,3))
        if q in s.c:return s.c[q]
        L=int(d*s.b*SR);f=F(n);t=np.arange(L)/SR
        if kind=='bass':
            x=saw(f,t)+.7*saw(f*1.004,t,.3)+.6*np.sign(np.sin(np.pi*f*t));e=np.exp(-t*9);lo=sos(x,'low',260);hi=sos(x,'low',1500);x=(lo+(hi-lo)*e*.9)*adsr(L,.003,.3,.7,.02)+np.sin(2*np.pi*f*t)*.7*adsr(L,.003,.5,.8,.02);x=np.tanh(x*.9)
        elif kind=='acid':
            x=saw(f,t);e=np.exp(-t*12);lo=sos(x,'low',500);hi=sosfilt(butter(2,[max(200,f*2)/(SR/2),2600/(SR/2)],'band',output='sos'),x)*1.8;x=np.tanh((lo+hi*e)*1.6)*adsr(L,.002,.2,.6,.02)
        elif kind=='arp':x=(np.sign(np.sin(2*np.pi*f*t))*.5+saw(f*1.003,t)*.6)*adsr(L,.002,.10,.12,.02);x=sos(x,'low',3800)
        elif kind=='pad':
            x=np.stack([sum(saw(f*(1+c*.0035*(k-2)),t,.17*k+c*.09) for k in range(5)) for c in(1,-1.13)],1);x=sos(x,'low',1500)*adsr(L,.18,1.,.8,.25)[:,None]*.3
        elif kind=='brass':
            x=np.stack([sum(saw(f*(1+c*.003*(k-1)),t,.21*k) for k in range(3)) for c in(1,-1.1)],1);lo=sos(x,'low',900);hi=sos(x,'low',4200);e=np.minimum(t/.03,1)*np.exp(-t*3);x=(lo+(hi-lo)*e[:,None])*adsr(L,.012,.4,.7,.05)[:,None]*.45
        elif kind=='lead':
            v=1+.006*np.sin(2*np.pi*5.4*t)*np.clip((t-.16)*5,0,1);ph=np.cumsum(f*v)/SR;x=(2*(ph%1)-1)*.6+np.sign(np.sin(2*np.pi*ph*1.0025))*.35;x=sos(x,'low',3600)*adsr(L,.008,.5,.75,.04)
        elif kind=='pluck': # cuerda pulsada, sabor a laud
            N=max(2,int(SR/f));r=np.random.default_rng(n);z=np.zeros(L);z[:N]=r.uniform(-1,1,min(N,L))[:L];x=lfilter([1],np.r_[1,np.zeros(N-1),-.497,-.497],z)*adsr(L,.001,2.,.9,.02);x=sos(x,'high',120)
        elif kind=='bell':x=(np.sin(2*np.pi*f*t+2.2*np.exp(-t*5)*np.sin(2*np.pi*f*3.5*t)))*np.exp(-t*4)*adsr(L,.002,1,1,.03)
        s.c[q]=x;return x
def dr(k): # caja de ritmos propia
    r=np.random.default_rng(5);T=lambda d:np.arange(int(d*SR))/SR
    if k=='k':t=T(.36);f=46+150*np.exp(-t*38);return np.tanh((np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*8.5)+r.standard_normal(len(t))*np.exp(-t*400)*.4)*1.7)
    if k=='s':t=T(.34);n=r.standard_normal(len(t));g=np.where(t<.19,.6,np.maximum(0,.6-(t-.19)*18));return np.tanh((np.sin(2*np.pi*190*t)*np.exp(-t*24)*.8+sos(n,'high',900)*(np.exp(-t*18)*.6+g*.42))*1.3)
    if k=='h':t=T(.06);return sos(r.standard_normal(len(t)),'high',7500)*np.exp(-t*75)*.6
    if k=='o':t=T(.22);return sos(r.standard_normal(len(t)),'high',6500)*np.exp(-t*16)*.5
    if k=='c':t=T(.24);n=sos(r.standard_normal(len(t)),'band',[900,3200]);return n*(np.exp(-t*22)+np.exp(-((t-.012)%.012)*250)*(t<.036))*1.4
    if k=='t':t=T(.3);f=70+120*np.exp(-t*14);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)*1.1
    if k=='d':t=T(.35);f=82+40*np.exp(-t*30);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*10)+sos(r.standard_normal(len(t)),'band',[300,1200])*np.exp(-t*60)*.4 # darbuka grave
    if k=='e':t=T(.12);return np.sin(2*np.pi*420*t)*np.exp(-t*45)*.6+sos(r.standard_normal(len(t)),'band',[2000,7000])*np.exp(-t*60)*.6
    t=T(1.8);return sos(r.standard_normal(len(t)),'high',3000)*np.exp(-t*2.6)*.5
DR={k:dr(k) for k in'kshoctdeX'}
BT={'syn':dict(k=[0,1,2,3],s=[1,3],h=[i*.25 for i in range(16) if i%4!=2],o=[.5,1.5,2.5,3.5]),'half':dict(k=[0,.75,2.5],s=[2],h=[i*.5 for i in range(8)]),'brk':dict(k=[0,.5,1.75,2.5],s=[1,3],h=[i*.25 for i in range(16)],c=[3]),
'fnk':dict(k=[0,.75,2.25,2.5],s=[1,3],h=[i*.25 for i in range(16)],c=[1.75,3.5]),'moro':dict(k=[0,2],d=[0,1.5,2,3.25],e=[.5,1,1.25,2.5,3,3.5,3.75],s=[3],h=[i*.5+.25 for i in range(8)]),'surf':dict(k=[0,2,2.5],s=[1,1.5,3],h=[i*.5 for i in range(8)]),'ind':dict(k=[0,.25,1.5,2,2.25,3.5],s=[1,3],t=[.75,1.75,2.75,3.25],h=[i*.5 for i in range(8)])}
BS={'oct':[(i*.5,.45,12*(i%2)) for i in range(8)],'run':[(i*.25,.22,[0,0,12,0,0,12,0,10][i%8]) for i in range(16)],'fnk':[(0,.4,0),(.75,.2,0),(1.25,.2,12),(1.5,.4,10),(2.25,.2,0),(2.5,.4,0),(3.25,.2,7),(3.5,.4,10)],'eig':[(i*.5,.45,0) for i in range(8)],'six':[(i*.25,.2,0) for i in range(16)],'moro':[(0,.9,0),(1.5,.4,0),(2,.4,1),(2.5,.4,0),(3.25,.6,-2)],'long':[(0,3.8,0)]}
def tema(name,bpm,key,A,B,hook,resp,beat,bas,riff,dA='rock',dB='drive',gA='chug',gB='push',bA='eight',bB='oct',ar='arp',ld='lead',scale=(0,3,5,7,10),form='AABBCABBSB',seed=1,gain=10,q=3.0,solo=True):
    """form: A estrofa, B estribillo, C puente, S solo; bloques de 4 compases"""
    bars=len(form)*4;Y=Syn(bpm,bars);G=Song(bpm,bars,seed);r=np.random.default_rng(seed);H=[mel(x) for x in hook];R=[mel(x) for x in resp];mid=60+((key+3)%12)-3;S=K.solo(r,4,[(key+x)%12 for x in scale],67,87,.7)
    for i,f in enumerate(form):
        for k in range(4):
            b=i*4+k;t0=b*4;pr=B if f in'BS' else A;c=pr[k%len(pr)];rt,m=chord(c);rt=(rt+key)%12;cn=NM[rt]+('m' if m else '');fill=k==3;lo=28+(rt-4)%12
            pt=BT['half' if f=='C' else beat]
            for z,L in pt.items():
                for t in L:
                    if not(fill and t>=3 and z in'hc'):Y.put('kit' if z!='k' else 'kick',t0+t,DR[z],{'k':1.,'s':.75,'h':.22 if t%1 else .32,'o':.25,'c':.4,'t':.6,'d':.8,'e':.45}[z],{'h':.25,'o':-.3,'c':.2,'t':-.2,'e':.35}.get(z,0))
            if fill:[Y.put('kit',t0+3+j*.25,DR['t' if j%2 else 's'],.5+.1*j,(-.4,.4)[j%2]) for j in range(4)]
            if k==0:Y.put('kit',t0,DR['X'],.35)
            for t,d,n in BS['long' if f=='C' else bas]:Y.put('bass',t0+t,Y.nt('bass' if bas!='run' else 'acid',lo+n+(12 if lo<31 else 0),d))
            tri=[0,3 if m else 4,7,12,15 if m else 16,12,7,3 if m else 4]
            for j in range(16):
                if ar=='pluck' and j%4==3:continue
                Y.put('arp',t0+j*.25,Y.nt(ar,60+(rt-0)%12+tri[(j*3+(k%2))%8]-(12 if (rt%12)>7 else 0),.5 if ar!='arp' else .24),.8 if j%4==0 else .5,.5*np.sin(j*.8))
            for n in(0,7,12,15 if m else 16):Y.put('pad',t0,Y.nt('pad',48+(rt-0)%12+n-(12 if rt>7 else 0),3.98),.5)
            if f=='B' or(f=='A' and i>0 and k<2):
                M=H[k%len(H)] if f=='B' else R[k%len(R)]
                for t,d,n in M:Y.put('lead',t0+t,Y.nt(ld if f=='B' else('pluck' if ar=='pluck' else 'brass'),mid+n+(12 if ld=='pluck' else 0),d),.9 if f=='B' else .5,.1)
            if f=='C':[Y.put('lead',t0+t,Y.nt('bell',mid+12+n,d*1.5),.5) for t,d,n in R[k%len(R)]]
            G.drums(b,dA if f in'AC' else dB,fill,k==0);G.bass(b,rt,bA if f in'AC' else bB)
            if f in'AC':G.riff(b,[(t,d,n+key-4+(12 if key-4<-4 else 0)) for t,d,n in riff[k%len(riff)]]) if f=='A' else G.power(b,cn,'half')
            else:G.power(b,cn,gB if f=='B' else gA)
            if f=='B':G.lead(b,[(t,d,mid+12+n-(12 if mid+n>69 else 0)) for t,d,n in H[k%len(H)]])
            if f=='S' and solo:G.lead(b,S[k])
    sec=bars*4*60/bpm;ki=Y.ch['kick'];e=np.ones(Y.n);dk=1-.55*np.exp(-np.arange(int(.22*SR))/SR*14)
    for b in range(bars*4):
        if beat=='syn':i=int(b*Y.b*SR);e[i:i+len(dk)]=np.minimum(e[i:i+len(dk)],dk[:len(e)-i]) # bombeo lateral
    N=lambda x,g:x*(g/(np.sqrt((x**2).mean())+1e-9));e=e[:,None];ld_=Y.bus('lead');dl=int(Y.b*.75*SR);w=ld_.copy();w[dl:]+=ld_[:-dl,::-1]*.35;w[2*dl:]+=ld_[:-2*dl]*.15
    calm=N(ki,.085)+rev(N(Y.ch['kit'],.055),.5,.12)+N(Y.ch['bass']*e,.085)+rev(N(Y.ch['arp']*e,.030),1.2,.3)+rev(N(Y.ch['pad']*e,.034),2.,.3)+rev(N(w,.055),1.4,.25)
    K.save(name,master(calm,sec),q);G.sec=sec+6*60/bpm;x=G.mixdown((1,.55,1.0,.9,0,0),gain=gain);K.save(name+'_x',master(x,sec)*.9,q)
RA=[mel('0:.4 0:.1 0:.5 0:.5 3:.5 5:.5 0:.5 0:.5 6:.25 5:.25'),mel('0:.5 0:.5 0:.5 3:.5 5:.5 7:.5 5:.5 3:.5')]
RB=[mel('0:.25 0:.25 12:.5 0:.25 0:.25 10:.5 0:.5 7:.5 5:.5 3:.5'),mel('0:.25 0:.25 12:.5 0:.25 0:.25 10:.5 7:.5 5:.5 3:1')]
RM=[mel('0:.75 1:.25 0:.5 -2:.5 0:.75 1:.25 4:.5 1:.5'),mel('0:.75 1:.25 0:.5 -2:.5 5:.5 4:.5 1:.5 0:.5')] # frigio
RI=[mel('0:.25 0:.25 0:.5 0:.25 0:.25 6:.5 0:.25 0:.25 5:.5 0:.5 3:.5'),mel('0:.25 0:.25 0:.5 0:.25 0:.25 6:.5 7:.75 6:.25 3:.5 1:.5')]
RF=[mel('0:.5 r:.25 0:.25 10:.5 12:.5 r:.25 0:.25 5:.5 6:.5 7:.5'),mel('0:.5 r:.25 0:.25 10:.5 12:.5 7:.5 5:.5 3:1')]
RS=[mel('0:.5 0:.5 4:.5 7:.5 9:.5 7:.5 4:.5 0:.5'),mel('0:.5 0:.5 4:.5 7:.5 10:.5 9:.5 7:.5 4:.5')]
PH=(0,1,4,5,7,8,10)
M={
'titulo':lambda:tema('titulo',118,4,['Cm','G#','D#','A#'],['Cm','G#','Fm','G'],['0:1.5 3:.5 7:1 5:.5 3:.5','8:1.5 7:.5 3:2','5:1 3:.5 5:.5 8:1 7:1','7:3 2:1'],['r:2 7:.5 8:.5 7:1','r:2 3:.5 5:.5 3:1'],'syn','oct',RA,form='AABB',seed=3),
'f1':lambda:tema('f1',124,4,['Cm','Cm','G#','A#'],['G#','A#','Cm','D#'],['12:.75 10:.25 7:1 3:.5 5:.5 7:1','10:.75 8:.25 5:1 2:.5 3:.5 5:1','7:.5 7:.5 12:1 10:.5 12:.5 15:1','14:.5 12:.5 10:1 7:2'],['r:1 7:.5 10:.5 12:1 r:1','r:1 12:.5 10:.5 7:1 r:1'],'syn','oct',RA,seed=11),
'f2':lambda:tema('f2',132,9,['Cm','A#','G#','A#'],['Cm','D#','G#','A#'],['0:.5 0:.5 7:.5 5:.5 7:1 10:1','12:.5 10:.5 7:.5 5:.5 3:2','0:.5 0:.5 8:.5 7:.5 8:1 12:1','14:1 12:.5 10:.5 7:2'],['0:.5 r:.5 3:.5 r:.5 5:.5 3:.5 0:1','0:.5 r:.5 3:.5 r:.5 7:.5 5:.5 3:1'],'brk','run',RB,dB='punk',seed=12),
'f3':lambda:tema('f3',108,2,['Cm','F','Cm','F'],['G#','A#','Cm','F'],['7:.5 10:.5 12:.75 10:.25 7:1 r:1','5:.5 7:.5 10:.75 7:.25 5:1 3:1','0:.5 3:.5 5:.5 7:.5 10:1 12:1','9:1 7:.5 5:.5 3:1 0:1'],['12:.25 r:.5 12:.25 10:.5 7:.5 r:2','12:.25 r:.5 15:.25 12:.5 10:.5 r:2'],'fnk','fnk',RF,dA='shuffle',dB='rock',gA='stab',bA='groove',ar='bell',seed=13),
'f4':lambda:tema('f4',140,7,['Cm','G#','D#','A#'],['Fm','Cm','G#','G'],['3:.25 5:.25 7:.5 7:.5 5:.5 3:.5 5:.5 7:1','3:.25 5:.25 7:.5 12:.5 10:.5 7:2','8:.25 7:.25 5:.5 5:.5 3:.5 5:.5 7:.5 8:1','7:.5 8:.5 11:.5 12:.5 14:2'],['7:.25 7:.25 r:.5 10:.5 r:.5 7:.5 5:.5 r:1','7:.25 7:.25 r:.5 12:.5 r:.5 10:.5 7:.5 r:1'],'syn','six',RI,dA='drive',dB='punk',gA='sync',seed=14),
'f5':lambda:tema('f5',112,0,['C','C#','C','A#m'],['Fm','D#','C#','C'],['0:.5 1:.5 4:.75 5:.25 4:1 1:1','5:.5 4:.5 1:.75 0:.25 -2:1 0:1','8:.75 7:.25 5:.5 4:.5 5:1 8:1','7:.5 5:.5 4:.5 1:.5 0:2'],['0:.5 1:.25 4:.25 5:.5 4:.5 1:.5 0:.5 r:1','7:.5 8:.25 7:.25 5:.5 4:.5 1:.5 0:.5 r:1'],'moro','moro',RM,dA='halfm',dB='gallop',gB='gallop',bB='gallop',ar='pluck',scale=PH,seed=15,gain=12),
'f6':lambda:tema('f6',120,-3,['Cm','Cm','F#','Fm'],['G#','Fm','Cm','G'],['0:1 -1:.5 0:.5 3:1 7:1','8:1 7:.5 5:.5 3:1 5:1','7:.75 6:.25 5:.5 3:.5 0:2','2:.5 3:.5 5:.5 6:.5 7:2'],['0:.25 r:.25 0:.25 r:.25 6:.5 5:.5 0:1 r:1','0:.25 r:.25 0:.25 r:.25 7:.5 6:.5 3:1 r:1'],'ind','eig',RI,dA='halfm',dB='rock',gA='metal',bA='groove',seed=16,gain=14),
'f7':lambda:tema('f7',150,4,['C','Am','F','G'],['F','G','C','Am'],['9:.5 12:.5 9:.5 7:.5 4:1 7:1','11:.5 14:.5 11:.5 9:.5 7:2','12:.5 12:.5 11:.5 9:.5 7:.5 9:.5 12:1','16:1 14:.5 12:.5 9:2'],['7:.5 9:.5 7:.5 4:.5 r:2','4:.5 7:.5 9:.5 12:.5 r:2'],'surf','eig',RS,dA='drive',dB='drive',gA='skank',gB='push',bA='walk',scale=(0,2,4,7,9),seed=17),
'f8':lambda:tema('f8',160,5,['Cm','A#','G#','G'],['Cm','G#','D#','A#'],['0:.5 3:.5 0:.5 -2:.5 0:.5 3:.5 5:1','8:.5 7:.5 5:.5 3:.5 5:1 3:1','7:.5 7:.5 10:.5 7:.5 5:.5 3:.5 5:1','2:.5 3:.5 5:.5 7:.5 5:2'],['0:.5 0:.5 3:.5 0:.5 r:2','0:.5 0:.5 5:.5 3:.5 r:2'],'brk','eig',RB,dA='punk',dB='punk',seed=18,gain=12),
'f9':lambda:tema('f9',116,-2,['Cm','C#','Cm','A#m'],['Fm','C#','G#m','G'],['0:.5 1:.5 3:.5 7:.5 8:1 7:1','5:.75 3:.25 1:.5 0:.5 1:2','3:.5 5:.5 8:.5 11:.5 12:1 11:1','7:1 8:.5 7:.5 5:.5 2:.5 7:1'],['r:.5 0:.25 0:.25 1:.5 0:.5 -1:.5 0:.5 r:1','r:.5 0:.25 0:.25 7:.5 6:.5 3:.5 1:.5 r:1'],'half','run',RM,dA='metal',dB='halfm',gA='metal',bA='six',scale=(0,1,3,5,7,8,10),seed=19,gain=15),
'f10':lambda:tema('f10',128,2,['C','C#','C','C#'],['Fm','C#','D#','C'],['12:.5 11:.5 8:.5 7:.5 5:.5 4:.5 1:1','8:.75 7:.25 5:.5 4:.5 5:2','7:.5 8:.5 10:.5 8:.5 7:.5 5:.5 3:1','4:.5 5:.5 7:.5 8:.5 7:2'],['0:.25 1:.25 4:.5 5:.25 4:.25 1:.5 0:1 r:1','7:.25 8:.25 10:.5 8:.25 7:.25 5:.5 4:1 r:1'],'moro','oct',RM,dA='gallop',dB='drive',gA='gallop',bA='gallop',ar='pluck',scale=PH,seed=20,gain=13),
'jefe':lambda:tema('jefe',152,1,['Cm','C#','Cm','D#'],['G#','A#','Cm','C#'],['12:.5 12:.25 10:.25 7:.5 6:.5 5:.5 3:.5 0:1','8:.5 8:.25 7:.25 5:.5 3:.5 5:2','12:.5 12:.25 15:.25 12:.5 10:.5 7:.5 6:.5 3:1','1:.5 3:.5 5:.5 6:.5 7:2'],['0:.5 6:.5 5:.5 3:.5 r:2','0:.5 6:.5 7:.5 6:.5 r:2'],'ind','six',RI,dA='metal',dB='drive',gA='metal',bA='six',form='ABABSB',seed=21,gain=15),
'hassan':lambda:tema('hassan',164,0,['C','C#','C','A#m'],['Fm','C#','D#m','C'],['0:.25 1:.25 4:.5 5:.5 7:.5 8:1 7:1','12:.5 11:.5 8:.5 7:.5 5:1 4:1','7:.25 8:.25 11:.5 12:.5 13:.5 12:1 8:1','7:.5 5:.5 4:.5 1:.5 0:2'],['0:.5 1:.25 0:.25 4:.5 1:.5 r:2','7:.5 8:.25 7:.25 5:.5 4:.5 r:2'],'syn','run',RM,dA='metal',dB='halfm',gA='gallop',gB='push',bA='six',ar='pluck',ld='brass',scale=PH,form='ABABCSBB',seed=22,gain=16),
'teteria':lambda:tema('teteria',88,2,['C','A#m','C#','C'],['Fm','D#','C#','C'],['0:1 1:.5 4:.5 5:2','7:.75 5:.25 4:.5 1:.5 0:2','8:1 7:.5 5:.5 4:2','1:.5 0:.5 -2:.5 1:.5 0:2'],['0:.5 4:.5 5:1 r:2','5:.5 4:.5 1:1 r:2'],'moro','moro',RM,ar='pluck',ld='pluck',form='ABAB',scale=PH,seed=23),
'intro':lambda:tema('intro',96,4,['Cm','G#','D#','G'],['Cm','G#','Fm','G'],['0:2 7:2','8:2 7:1 3:1','5:2 8:2','7:4'],['12:.5 7:.5 3:1 r:2','8:.5 7:.5 3:1 r:2'],'half','long',RA,form='AABB',seed=24),
'creditos':lambda:tema('creditos',146,4,['Cm','G#','D#','A#'],['G#','A#','Cm','D#'],['12:.75 10:.25 7:1 3:.5 5:.5 7:1','10:.75 8:.25 5:1 2:.5 3:.5 5:1','7:.5 7:.5 12:1 10:.5 12:.5 15:1','14:.5 12:.5 10:1 7:2'],['r:1 7:.5 10:.5 12:1 r:1','r:1 12:.5 10:.5 7:1 r:1'],'syn','oct',RA,dA='drive',dB='punk',form='ABBSBCSB',seed=25),
}
def corto(n,bpm,C,L,dr_,pw,ld):
    s=Song(bpm,len(C),31);Y=Syn(bpm,len(C)+1)
    for b,c in enumerate(C):
        s.drums(b,dr_,False,b==0 or b==len(C)-1);s.power(b,c,pw if b<len(C)-1 else 'ring');s.bass(b,chord(c)[0],'long' if pw=='ring' or b==len(C)-1 else 'oct');s.lead(b,mel2(L[b]));m=chord(c)[1];[Y.put('p',b*4,Y.nt('brass' if ld else 'pad',48+chord(c)[0]+q,3.9),.5) for q in(0,7,12,15 if m else 16)];[Y.put('l',b*4+t,Y.nt('lead',k,d),.6) for t,d,k in mel2(L[b])]
    x=s.mixdown();y=(Y.ch['p']+Y.ch['l'])[:len(x)];x[:len(y)]+=rev(y,1.5,.3)*(.06/(np.sqrt((y**2).mean())+1e-9));K.save(n,master(x),3.2)
mel2=lambda q:[(t,d,n+64) for t,d,n in mel(q)]
M['victoria']=lambda:corto('victoria',140,['Am','F','C','G','Am'],['0:.5 3:.5 7:1 5:.5 7:.5 10:1','8:1.5 7:.5 3:2','3:.5 5:.5 7:1 12:2','10:1 7:1 10:1 14:1','12:3.5'],'drive','push',1)
M['derrota']=lambda:corto('derrota',74,['Em','C','Am','B','Em'],['7:2 3:2','8:2 3:2','5:2 0:2','2:4','0:4'],'half','ring',0)
if __name__=='__main__':
    from multiprocessing import Pool
    def go(k): M[k]();return k
    with Pool(int(os.environ.get('NP','3'))) as p:
        for k in p.imap_unordered(go,sys.argv[2:] or list(M)):print(k,flush=True)
