"""Efectos y mezcla final: voces, risas, teclados, telefono, impresora, pasos, papeles, copas, cohetes y musica. Salida: mezcla.wav a 48 kHz"""
import sys,os,json;sys.path.insert(0,'/home/user/Paella/quinto-sello/tools')
import efectos as E_
from efectos import R,U,T,st,mix,at,nz,E,e2,tono_,modos,silbo,ptum,cuarto,golpe,boom,voz,M_,pnz
from orquesta import *;import soundfile as sf
from scipy.signal import resample_poly
V_=E_.V;SC=os.environ.get('SOB','/tmp/claude-0/s/191856514490/scratchpad/sob/');DUR=160.;N=int(DUR*SR);TI=json.load(open(SC+'tiempos.json'))
import planos as PL,imagen as IM
from planos import POS,TT,FPS,camara_t,cab,T as Tf,E as Ef,S_PAS,S_OFI,S2,S3,R0,RS,RP,RJ,S4,S4B,S5,DA,S6,GR,VU,MN,QUI,DIR as D,S as Sn
FUE=IM.BUR
R=np.random.default_rng(2611);E_.R=R
bus={k:np.zeros((N,2)) for k in('voz','ris','sfx','fue','amb')}
db=lambda g:10**(g/20)
def pon(b,x,t,g=0.,p=0.):
    x=st(x);x=pan(x,p,.7) if p else x;i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];bus[b][i:i+len(x)]+=x*db(g)
def niv(x,l):p=np.sqrt((st(x)**2).mean(1));m=np.sort(p)[-max(1,len(p)//6):].mean();return x*(db(l)/(m+1e-9)) # nivel por la parte fuerte
def carga(f):x,s=sf.read(f);x=x if x.ndim==1 else x.mean(1);return x if s==SR else resample_poly(x,SR,s)
def viste(x): # voz de cine: limpia, con cuerpo y cercana
    x=hp(st(x),85);x=tono(x,-2.,'peak',320,1.);x=tono(x,2.6,'peak',3200,.8);x=tono(x,1.6,'alta',9000);return x

def donde(p,t): # panorama y distancia de un punto segun la camara de ese instante
    pos,mi,fv=camara_t(float(np.clip(t,0,DUR-.05)));f=mi-pos;f/=np.linalg.norm(f);r=np.cross(f,(0,1,0));r/=np.linalg.norm(r);d=np.asarray(p,float)-pos;z=d@f;return float(np.clip(d@r/max(12.,abs(z)+8)*.8,-.85,.85)),float(np.linalg.norm(d))
def pj(q,t):return donde(cab(q,min(t,DUR-.1)),t)
lej=lambda d,ref=50:-20*np.log10(max(.5,d/ref))*.55
# ---------------------------------------------------------------- voces
FN={}
for k,q,s,d,f in TI['frases']:
    p,_=pj(q,s+.35);x=viste(carga(f));l=lufs(x,True);x=x*db(-17.+FN.get(k,0)-l);x=comp(x,.20,2.6,.004,.10);pon('voz',x,s,0,p*.5)
    b=V_(e2(.30,(0,0),(.6,1),(.92,.35),(1,0)),bp(nz(.30),900,5200));pon('voz',niv(b,-43),s-.32,0,p*.4)
for k,qs,s,d,F in TI['coro']:
    for q,f in zip(qs,F):x=viste(carga(f));x=x*db((-14.8 if q=='matarin' else -24.)-lufs(x,True));pon('voz',x,s+(U(-.012,.03) if q!='matarin' else 0),0,pj(q,s+.2)[0]*.8)
for q,s,d,f,g in TI['risas']:x=viste(carga(f));x=x*db(-22.+7*np.log10(max(.2,g))*1.3-lufs(x,True));pon('ris',x,s,0,pj(q,s+.2)[0]*.8)
# ---------------------------------------------------------------- objetos
tecla=lambda:mix(modos(.05,[f*U(.9,1.1) for f in(1500,2700,4300)],150,.6),V_(E(.03,170),bp(nz(.03),1200,6500))*.6,ptum(.05,190,110,60)*.25)
vaso=lambda k=1.:modos(.9,[f*k*U(.97,1.03) for f in(2050,3380,5210,7350,9400)],7,.6,.006)
def papel(d=.35,f=1.):return V_(e2(d,(0,0),(.12,1),(.5,.5),(1,0))*(1+.9*np.interp(np.arange(int(d*SR)),np.arange(0,int(d*SR)+400,400),R.uniform(-1,1,int(d*SR)//400+2)[:len(np.arange(0,int(d*SR)+400,400))])),hp(nz(d),1500*f))
def telefono(d=.95):
    t=T(d);x=np.where(np.sin(PI2*21*t)>0,np.sin(PI2*1040*t),np.sin(PI2*1310*t));x=x+.35*np.sin(3*np.arcsin(np.clip(x,-1,1)));return bp(st(x*np.clip(np.minimum(t/.01,(d-t)/.03),0,1)),600,5200)
def impresora(d=2.2):
    t=T(d);a=V_(np.clip(np.minimum(t/.15,(d-t)/.2),0,1)*(.55+.45*np.sign(np.sin(PI2*7.5*t))*.6),bp(nz(d),500,3600));b=np.sin(PI2*np.cumsum(210+60*np.sign(np.sin(PI2*3.7*t)))/SR);return mix(a*.6,st(b*np.clip(np.minimum(t/.1,(d-t)/.15),0,1))*.10,*[at(modos(.08,(420,900,1700),60)*.7,x) for x in(.02,.9,1.75)])
sello=lambda:mix(ptum(.16,150,60,30),V_(E(.05,70),bp(nz(.05),300,2600))*.9,at(modos(.06,(700,1500),70)*.3,.01))
def paso(k=1.):return mix(ptum(.11,130*U(.9,1.1),58,42)*.8*k,V_(E(.06,80),bp(nz(.06),400,3000))*.55,at(V_(E(.05,90,.004),bp(nz(.05),900,4200))*.3,.05))
def zum(d=.5,a=300,b=2600):t=T(d);return V_(np.sin(np.pi*np.clip(t/d,0,1))**1.6,bp(nz(d),a,b))
def puerta():return mix(modos(.12,(300,820,1500),45)*.6,at(V_(e2(.5,(0,0),(.3,1),(1,0)),bp(nz(.5),200,1400))*.25,.05),at(V_(e2(.35,(0,0),(.5,1),(1,0)),tono_(.35,420,560,1,(1,.5,.3)))*.06,.12))
def campana(f=392,d=4.):return modos(d,[f*x for x in(.5,1,1.19,1.5,2.,2.52,3.01,4.1)],1.3,.55,.008)
def gente(d,n,lo=110,hi=330):
    o=np.zeros((int(d*SR),2))
    for _ in range(n):
        l=U(.4,1.2);f=U(lo,hi);x=voz(l,((0,f*.9),(.2,f*1.15),(1,f*.85)),((((0,U(480,760)),(1,U(450,650))),1),(((0,U(1300,2000)),(1,U(1100,1700))),.6),(((0,2700),(1,2500)),.3)),.22,.7,.03,16)*np.sin(np.pi*T(l)/l)**.7;t=U(0,max(.01,d-l));i=int(t*SR);x=pan(st(x),U(-.9,.9));o[i:i+len(x)]+=x[:len(o)-i]
    return o
def palmas(t0,t1,n,g=-36):
    for i in range(n):pon('sfx',niv(st(PRO[202](i)),U(g-4,g+2)),U(t0,t1),0,U(-.8,.8))
# exterior: campanas lejanas, brisa y puerta
for i,(t,f) in enumerate(((.15,330),(1.15,392),(2.15,330))):pon('amb',niv(cuarto(lp(campana(f,3.4),2600),.6,'plaza',2.),-31),t,0,-.35)
b=V_(np.interp(T(3.4),[0,.6,2.6,3.4],[0,1,1,0])*(1+.3*Sn(T(3.4)*2)),pnz(3.4,150,1400,.5));pon('amb',niv(b,-42),0)
pon('sfx',niv(cuarto(puerta(),.3),-28),S_PAS-.12);pon('sfx',niv(cuarto(puerta(),.3),-27),S_OFI-.30);pon('sfx',niv(zum(.7,200,1500),-37),S_PAS-.35);pon('sfx',niv(zum(.6,200,1800),-36),S_OFI-.32)
for i in range(6):pon('sfx',niv(cuarto(paso(),.35),-38),S_PAS+.15+i*.44,0,.1*(-1)**i)
# manos: teclean, sellan, mueven papel, dejan tazas y copas
for (q,sg),L in D.MANOS.items():
    for a,b_,g,ex in L:
        a,b_=max(a,0),min(b_,DUR-.6)
        if b_<=a:continue
        if g=='tecla':
            t=a+.25
            while t<b_-.1:p,d=pj(q,t);pon('sfx',niv(tecla(),-39+lej(d)+U(-3,2)),t,0,p);t+=U(.085,.19) if Sn(t*2.3+sg)>-.55 else .3
        elif g=='sella':
            t=a+.40
            while t<b_-.2:p,d=pj(q,t);pon('sfx',niv(cuarto(sello(),.15),-28+lej(d)),t,0,p);t+=1.1
        elif g in('papel','papel_lado','papel_alto','senala_pap'):p,d=pj(q,a+.1);pon('sfx',niv(papel(U(.25,.4)),-33+lej(d)),a+.08,0,p)
        elif g in('rollo','pila'):p,d=pj(q,a+.1);pon('sfx',niv(papel(.3,.6),-35+lej(d)),a+.1,0,p)
        elif g in('puno','golpe'):p,d=pj(q,a+.2);pon('sfx',niv(cuarto(sello(),.2),-30),a+.25,0,p)
for t in(S2+1.45,Tf('r3')):p,_=pj('riano',t);pon('sfx',niv(modos(.12,(2600,4100,6200),45),-39),t,0,p) # las gafas
for t,d in((S2+.02,.42),(S2+.45,.3)):pon('sfx',niv(papel(d),-30),t)
# impresora y telefonos de la oficina
pon('sfx',niv(cuarto(impresora(2.4),.25),-41),7.9,0,-.6);pon('sfx',niv(cuarto(telefono(.8),.3),-43),16.0,0,.6);pon('sfx',niv(cuarto(impresora(2.),.25),-42),41.6,0,-.7);pon('sfx',niv(cuarto(impresora(2.4),.25),-36),S5+.1,0,-.6);pon('sfx',niv(cuarto(impresora(2.2),.25),-39),95.2,0,-.6);pon('sfx',niv(cuarto(impresora(2.),.25),-40),104.6,0,-.6)
for t,g in((S5+.02,-31),(S5+.98,-30)):pon('sfx',niv(cuarto(telefono(.70),.2),g),t,0,-.3)
pon('sfx',niv(modos(.10,(520,1300,2300),50),-30),S5+1.55,0,-.1)
for t in(97.7,105.2,109.7):pon('sfx',niv(cuarto(telefono(.7),.3),-42),t,0,.7)
# pasos y carrera, uno a uno, segun las piernas
for q in QUI:
    P0,ve,di=POS[q][0],POS[q][1],POS[q][2];corre=ve>45;fase=di/np.where(corre,23.,13.)*2;paso_=np.floor(fase[1:]+.25)>np.floor(fase[:-1]+.25)
    for i in np.where(paso_&(ve[1:]>4))[0]:
        t=TT[i]
        if t>S6 and t<S6+.1:continue
        p,d=donde((P0[i,0],0,P0[i,1]),t);r_=ve[i]>45;pon('sfx',niv(cuarto(paso(1.4 if r_ else 1.),.3),(-25 if r_ else -35)+lej(d,45)),t,0,p)
# la salida, el rebufo, la cinta y los folios
for k_ in range(3):pon('sfx',niv(papel(.12,.7),-36),R0+.3+k_*.25)
pon('sfx',niv(zum(.55,250,3000),-23),RS+.02);i=int(np.argmin([donde((*(lambda c:(c[0],17,c[2]))(cab('pepe',t)),),t)[1] for t in np.arange(RS+1.02,RP-.5,1/24)]));tp=RS+1.02+i/24;pon('sfx',niv(zum(.62,180,2600),-19),tp-.32);pon('sfx',niv(zum(.6,180,2200),-24),tp+.28)
for j in range(16):pon('sfx',niv(papel(U(.12,.3)),-35+U(-3,2)),U(RS+.3,RJ+.7),0,U(-.7,.7))
pon('sfx',niv(cuarto(mix(V_(E(.10,60),bp(nz(.10),500,7000)),at(papel(.35,.8),.02)),.3),-23),RP-.01);g_=lp(gente(2.2,34,130,340),3000)*np.interp(T(2.2),[0,.15,1.1,2.2],[0,1,.6,0])[:,None];pon('amb',niv(g_+rev(g_,'cuarto')*.4,-27),RP-.05);palmas(RP+.1,RP+2.4,34,-36)
pon('sfx',niv(cuarto(modos(.14,(380,900,1800),40),.2),-30),65.6,0,.2) # la mancuerna
# caos: cruza Pepe, folios y la carpeta al suelo
pon('sfx',niv(zum(.6,250,2800),-22),DA+.28);pon('sfx',niv(zum(.5,250,2400),-26),DA+.85);[pon('sfx',niv(papel(U(.15,.35)),-33+U(-3,2)),U(DA+.1,DA+2.),0,U(-.8,.8)) for _ in range(16)];pon('sfx',niv(cuarto(mix(golpe(.4,.8,.1)*.6,V_(E(.10,50),bp(nz(.10),300,4500))),.25),-22),DA+.87,0,.15)
for a,b_ in((S5,100.4),(104.0,DA)): # la oficina a todo trapo
    t=a
    while t<b_:pon('sfx',niv(tecla(),U(-47,-41)),t,0,U(-.8,.8));t+=U(.05,.15)
    for _ in range(9):pon('sfx',niv(papel(U(.15,.35)),U(-43,-38)),U(a,b_-.3),0,U(-.8,.8))
# barridos en los cortes rapidos del montaje
for x in PL.P:
    if S5+.5<x[0]<97:pon('sfx',niv(zum(.22,400,3600),-34),x[0]-.12)
# fiesta
pon('sfx',niv(cuarto(vaso(1.),.4,'cuarto'),-31),S6+.5,0,.3);[pon('sfx',niv(cuarto(vaso(U(.85,1.2)),.4,'cuarto'),U(-39,-33)),t,0,U(-.6,.6)) for t in(113.6,115.2,116.9,119.2,120.8,124.1,126.6,128.6,131.0,133.5,136.9)]
pon('sfx',niv(cuarto(mix(ptum(.10,420,160,45),V_(E(.05,80),bp(nz(.05),700,5000))*.7,at(V_(E(.5,9,.02),hp(nz(.5),3500))*.16,.03)),.4),-24),S6+.05,0,-.3) # corcho
for tc,g in((Ef('m9',.02),-19),(MN+1.75,-17)):
    for j in range(11):pon('sfx',niv(cuarto(vaso([1.,1.12,.93,1.2,.86][j%5]),.5,'teatro',1.6),g-(0 if j<5 else 6)-U(0,3)),tc+(j*.013 if j<5 else .35+.04*(j-5)),0,U(-.5,.5))
tic=lambda k:mix(modos(.05,[f*k for f in(1900,3300,5100)],110,.6),V_(E(.03,160),bp(nz(.03),1500,6500))*.5)
for s in range(6):pon('sfx',niv(tic(1. if s%2 else .82),-37+s*1.2),MN-6+s,0,-.35)
pon('sfx',niv(cuarto(campana(523,2.6),.5,'teatro',1.5),-25),MN,0,-.2)
for i in range(3):pon('sfx',niv(cuarto(mix(V_(E(.10,60),bp(nz(.10),300,6000))*1.4,ptum(.18,260,70,26),at(V_(E(.7,5,.02),hp(nz(.7),3500))*.10,.03)),.4,'plaza',.7),-20-i*2),MN+.02+i*.17,0,(-.5,.5,0)[i])
g_=lp(gente(6.5,70),2800);g_=g_*np.interp(T(6.5),[0,.3,3.4,6.5],[0,1,.7,0])[:,None];pon('amb',niv(g_+rev(g_,'plaza')*.6,-28),MN+.1);palmas(MN+.5,MN+4.3,80,-35)
# cohetes sobre Sevilla: apagados tras el cristal, abiertos cuando la camara sale por la ventana
for j,(t,x,y,c,k,tp_) in enumerate(FUE):
    fuera=t>VU+.35;le=t>MN-.3;p=float(np.clip((x-380)/190,-.8,.8));g=(-21 if fuera else -26 if le else -40)+4*np.log2(k)
    z_=boom(U(.8,1.3),U(.85,1.2));cr=mix(*[at(V_(E(.03,130),hp(nz(.03),1800))*U(.2,.8),U(.15,1.1)) for _ in range(20 if tp_ in(0,2) else 8)]);s_=V_(e2(.6,(0,0),(.5,1),(1,.2)),tono_(.6,U(900,1300),U(2000,2900),1,(1,.15)))*.5;f=lambda w,a:lp(st(w),9000 if fuera else a)
    pon('fue',niv(f(z_,1500 if le else 700),g),t+.08,0,p);pon('fue',niv(f(cr,3800 if le else 1400),g-11),t+.10,0,p)
    if le:pon('fue',niv(f(s_,3000),g-15),t-.6,0,p)
# ambiente: sala, ordenadores, murmullo y la calle de noche
b=pnz(DUR,60,420,.5)[:N];t=np.arange(N)/SR;bus['amb']+=niv(b,-56);zu=bp(st(np.sin(PI2*100*t)+.4*np.sin(PI2*200*t)+.2*np.sin(PI2*300*t))+st(R.standard_normal(N))*.25,80,2400);bus['amb']+=niv(zu,-54)*np.interp(t,[0,2.9,3.3,111.6,112],[0,0,1,1,.15])[:,None]
mu=np.zeros((N,2));t_=S_PAS
while t_<MN-1: # companeros hablando al fondo, sin que se entienda
    f0=U(105,215);h=U(.8,2.2);m=int(h/.16);pa=U(-.8,.8)
    for i in range(m):l=U(.09,.17);x=voz(l,((0,f0*U(.9,1.15)),(1,f0*U(.85,1.1))),((((0,U(350,750)),(1,U(350,750))),1),(((0,U(1000,2100)),(1,U(1000,2100))),.6)),.2,.7,.01,14)*np.sin(np.pi*T(l)/l);x=pan(st(x),pa);i0=int((t_+i*.16)*SR);mu[i0:i0+len(x)]+=x[:max(0,N-i0)]
    t_+=U(.25,.9)
mu=bp(mu,250,2200);bus['amb']+=niv(mu,-46)*np.interp(t,[0,2.9,5.5,25,26,50,51,71,72,80,81,89,90,100.3,100.6,104,104.3,111,113,148,150,151],[0,.2,.6,.6,.35,.35,.5,.5,.5,.5,.15,.15,1.2,1.2,0,0,1.2,1.2,1.,.6,0,0])[:,None]
# ---------------------------------------------------------------- mezcla
if __name__=='__main__':
    mus=np.load(SC+'musica.npy').astype(float)[:N];mus=np.vstack([mus,np.zeros((N-len(mus),2))]) if len(mus)<N else mus
    vz=bus['voz']+rev(bus['voz'],'cuarto')*.075;ri=bus['ris']+rev(bus['ris'],'cuarto')*.10;sx=bus['sfx']+rev(bus['sfx'],'cuarto')*.10
    e=np.sqrt((bus['voz']**2).mean(1));h=int(.02*SR);k=np.ones(h)/h;e=np.convolve(e,k,'same');from orquesta import _env as EN;e=EN(e,.03,.35);act=np.clip(e/db(-30),0,1)
    pro=np.interp(t,[0,57,58,89,90,111,112,150.9,151,152.7,153,160],[11.5,11.5,12.5,12.5,13.5,13.5,13,13,7,7,4,4]);duc=10**(-pro*act/20);nm=np.interp(t,[0,3.2,4,50,54,54.6,57.8,59,70,89,90,111,112,137,139,150,151,152.8,153.2,160],[2,2,0,0,1.5,1,1,0,0,0,-.5,-.5,.5,.5,-.5,0,.5,.5,1.5,1.5])
    m=mus*(duc*10**(nm/20))[:,None];m=tono(m,-1.6,'peak',2600,.8)
    a2=(10**(-6*act/20))[:,None];fu=bus['fue']*(10**(-8*act/20))[:,None];x=vz*db(2.6)+ri*db(-1.2)*(10**(-5*act/20))[:,None]+sx*(10**(-4.5*act/20))[:,None]+fu+bus['amb']*a2+m*db(-1.8)
    x=comp(x,.32,1.8,.015,.2);x=hp(x,28);l=lufs(x);x*=db(-14.6-l);G=limita(x,.86);x*=G[:,None];w=np.interp(t,[0,.03,158.95,159.95,160],[0,1,1,0,0]);x*=w[:,None]
    y=np.stack([resample_poly(x[:,c],160,147) for c in(0,1)],1);n=int(DUR*48000);y=np.vstack([y,np.zeros((max(0,n-len(y)),2))])[:n];pk=np.abs(resample_poly(y,4,1,axis=0)).max()
    if pk>.89:y*=.89/pk
    sf.write(SC+'mezcla.wav',y,48000,subtype='PCM_24');print('LUFS %.1f  pico real %.2f dB  reduccion maxima %.1f dB  mono %.2f'%(lufs(x),20*np.log10(np.abs(resample_poly(y,4,1,axis=0)).max()),20*np.log10(G.min()),np.corrcoef(y[:,0],y[:,1])[0,1]))
    rm=lambda z,a,b:20*np.log10(np.sqrt((z[int(a*SR):int(b*SR)]**2).mean())+1e-9);o=ri*db(-1.2)*(10**(-5*act/20))[:,None]+sx*(10**(-4.5*act/20))[:,None]+fu+bus['amb']*a2+m*db(-1.8)
    for k,q,s,d,f in TI['frases']:print(k,'%.1f'%(rm(vz,s,s+d)+2.6-rm(o,s,s+d)),end=' | ')
    print();[print(k,'%.1f'%lufs(v),end='  ') for k,v in(('voz',vz),('risas',ri),('sfx',sx),('fuegos',fu),('amb',bus['amb']),('musica',m))]
    np.save(SC+'voces_solas.npy',vz.astype(np.float32))
