"""Efectos de la cena y mezcla final: voces, risas, cubiertos, copas, golpes, tos, reloj, petardos, musica. Salida: mezcla.wav a 48 kHz"""
import sys,os,json;sys.path.insert(0,'/home/user/Paella/quinto-sello/tools')
import efectos as E_
from efectos import R,U,T,st,mix,at,nz,E,e2,tono_,modos,silbo,ptum,cuarto,golpe,boom,voz,M_,pnz
from orquesta import *;import soundfile as sf
from scipy.signal import resample_poly
V_=E_.V;SC=os.environ.get('CENA','/tmp/claude-0/s/191856514490/scratchpad/cena/');DUR=150.;N=int(DUR*SR);TI=json.load(open(SC+'tiempos.json'))
import direccion as D
FUE=json.load(open(SC+'fuegos.json')) # [t,x,y,color,tamano,tipo]
PAN=dict(nacho=-.42,joaquin=-.24,fran=0.,joserra=.24,jose=.42);bus={k:np.zeros((N,2)) for k in('voz','ris','sfx','fue','amb')}
db=lambda g:10**(g/20)
def pon(b,x,t,g=0.,p=0.):
    x=st(x);x=pan(x,p,.7) if p else x;i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];bus[b][i:i+len(x)]+=x*db(g)
def niv(x,l):p=np.sqrt((st(x)**2).mean(1));m=np.sort(p)[-max(1,len(p)//6):].mean();return x*(db(l)/(m+1e-9)) # nivel por la parte fuerte
def carga(f):x,s=sf.read(f);x=x if x.ndim==1 else x.mean(1);return x if s==SR else resample_poly(x,SR,s)
def viste(x): # voz de cine: limpia, con cuerpo y cercana
    x=hp(st(x),85);x=tono(x,-2.,'peak',320,1.);x=tono(x,2.6,'peak',3200,.8);x=tono(x,1.6,'alta',9000);return x
# ---------------------------------------------------------------- voces
FN=dict(f3=.3,q2=1.2,p2=1.8,r3=.5,f1=.5,p4=.6,q5=.4,q4=1.6,q6=1.8,q1=.8,q3=.8,f4=.8,p5=.8,p3a=.6)
for k,q,s,d,f in TI['frases']:
    x=viste(carga(f));l=lufs(x,True);x=x*db(-17.+FN.get(k,0)-l);x=comp(x,.20,2.6,.004,.10);pon('voz',x,s,0,PAN[q]*(.55 if s<120 else .4))
    b=V_(e2(.34,(0,0),(.6,1),(.92,.35),(1,0)),bp(nz(.34),900,5200));pon('voz',niv(b,-41),s-.36,0,PAN[q]*.5)
for k,qs,s,d,F in TI['coro']:
    for q,f in zip(qs,F):x=viste(carga(f));fe=k[0]!='c';x=x*db((-21.5 if not fe else -14.5 if q=='fran' else -23.)-lufs(x,True));pon('voz',x,s+(U(-.012,.03) if q!='fran' else 0),0,PAN[q])
for q,s,d,f,g in TI['risas']:x=viste(carga(f));x=x*db(-21.5+7*np.log10(max(.2,g))*1.3-lufs(x,True));pon('ris',x,s,0,PAN[q])
# ---------------------------------------------------------------- la mesa
plato=lambda:mix(modos(.35,[f*U(.93,1.07) for f in(1650,2740,4120,5900)],22,.55)*.7,V_(E(.05,90),bp(nz(.05),1500,7000))*.35)
cub=lambda:mix(modos(.28,[f*U(.9,1.1) for f in(3150,4870,6900,9100)],26,.6)*.5,V_(E(.03,150),hp(nz(.03),3500))*.4)
vaso=lambda k=1.:modos(.9,[f*k*U(.97,1.03) for f in(2050,3380,5210,7350,9400)],7,.6,.006)
apoya=lambda:mix(ptum(.12,190,80,34)*.5,vaso(U(.8,1.))*.35)
SI_=dict(nacho=-.42,joaquin=-.24,fran=0.,joserra=.24,jose=.42)
for (q,sg),L in D.MANOS.items():
    for a,b,g,ex in L:
        if g=='come':
            t=a
            while t<b-.4:
                pon('sfx',niv(cub(),-36+U(-3,2)),t+.30+U(-.05,.05),0,SI_[q]);pon('sfx',niv(plato(),-37+U(-3,2)),t+.36+U(-.05,.05),0,SI_[q])
                for j in range(3):pon('sfx',niv(V_(E(.10,34,.01),bp(nz(.10),350,2400)),-46),t+1.35+j*.24,0,SI_[q])
                if t+2.2<b:pon('sfx',niv(cub(),-38),t+2.25,0,SI_[q])
                t+=2.6
        if g=='golpe':
            j=1
            while a+j/3.5<b:
                t=a+j/3.5;f=(-30 if q=='jose' and 44<a<45 else -34)+(U(-2,1) if j%2 else U(-4,-1));pon('sfx',niv(cuarto(mix(ptum(.22,170,62,20),V_(E(.09,45),lp(nz(.09),900))*1.2),.2),f),t,0,SI_[q])
                if q=='jose' and 44<a<45:pon('sfx',niv(plato(),-33),t+.012,0,U(-.5,.6));pon('sfx',niv(vaso(U(.8,1.2)),-35),t+.02,0,U(-.5,.6));pon('sfx',niv(cub(),-35),t+.03,0,U(-.3,.6))
                j+=1
        if g=='copa' and b<106:pon('sfx',niv(vaso(U(.95,1.1)),-38),a+.28,0,SI_[q])
for q,ts in dict(fran=(12.45,57.3),jose=(5.65,),joserra=(4.25,),nacho=(4.05,),joaquin=(9.9,69.75)).items():
    for t in ts:pon('sfx',niv(apoya(),-31),t,0,SI_[q])
for t in(10.75,):pon('sfx',niv(V_(E(.13,28),tono_(.13,210,120,.6,(1,.4,.2))),-37),t);pon('sfx',niv(V_(E(.13,28),tono_(.13,230,130,.6,(1,.4,.2))),-38),t+.22)
for _ in range(46):
    t=U(.4,102)
    if 64<t<72:continue
    pon('sfx',niv((cub if U(0,1)<.6 else plato)(),U(-47,-41)),t,0,U(-.8,.8))
# sillas
def silla(d=.42):return cuarto(mix(V_(e2(d,(0,0),(.1,1),(.7,.7),(1,0))*(1+.8*np.sign(np.sin(PI2*(46+10*np.sin(PI2*3*T(d)))*T(d)))),bp(nz(d),180,1500)),V_(e2(d,(0,0),(.2,1),(1,0)),tono_(d,250,330,1,(1,.6,.5,.3)))*.10),.25)
pon('sfx',niv(silla(),-30),60.05,0,-.24);pon('sfx',niv(silla(.3),-32),68.2,0,-.24);[pon('sfx',niv(silla(U(.3,.45)),-27),117.9+i*.045,0,p) for i,p in enumerate((-.5,.4,-.2,.5,0))]
# foco de teatro y el disco que se para
pon('sfx',niv(cuarto(mix(golpe(.7,1.1,.12),at(modos(.2,M_['chapa'],26)*.5,.01)),.35,'teatro',.6),-25),64.32)
n_=int(.30*SR);u=np.linspace(0,1,n_);ph=np.cumsum(np.interp(u,[0,.25,.5,.75,1],[1.,-2.6,2.8,-1.8,.0]))*3;r_=lp(R.standard_normal(4000),3800);pon('sfx',niv(st(np.interp((ph-ph.min())%3999,np.arange(4000),r_)*np.sin(np.pi*u)**.4),-22),68.10)
# tos de Jose
def tose(p=1.,d=.26):return cuarto(mix(V_(e2(d,(0,0),(.04,1),(.35,.5),(1,0)),bp(nz(d),380,3400))*.8,voz(d,((0,150*p),(.2,190*p),(1,105*p)),((((0,620),(1,500)),1),(((0,1250),(1,1100)),.6),(((0,2500),(1,2300)),.3)),.25,.6,.08,24)*e2(d,(0,0),(.05,1),(.4,.45),(1,0))*1.6),.14)
for t,p,g in((73.30,1.,-21),(73.62,1.05,-22),(74.18,.96,-20.5),(74.46,1.,-22),(74.72,1.04,-24),(75.30,.9,-25)):pon('ris',niv(tose(p,U(.2,.28)),g),t,0,.32)
pon('ris',niv(V_(e2(.55,(0,0),(.7,1),(1,0)),bp(nz(.55),700,3800))*(1+.3*np.sin(PI2*31*T(.55)))[:,None],-31),74.86,0,.32)
# reloj
tic=lambda k:mix(modos(.05,[f*k for f in(1900,3300,5100)],110,.6),V_(E(.03,160),bp(nz(.03),1500,6500))*.5)
for s in range(78,118):
    g=-25 if 80<=s<83 else -33 if s<99 else -28 if s<104 else -32
    pon('sfx',niv(tic(1. if s%2 else .82),g),s+.0,0,-.35)
# brindis
for tc,g in((TI['brindis'],-16),(144.,-16)):
    for j in range(9):pon('sfx',niv(cuarto(vaso([1.,1.12,.93,1.2,.86][j%5]),.5,'teatro',1.6),g-(0 if j<5 else 6)-U(0,3)),tc+(j*.011 if j<5 else .35+.03*(j-5)),0,U(-.45,.45))
for t in(122.6,123.4,127.9,133.2):pon('sfx',niv(cuarto(vaso(U(.9,1.2)),.4,'cuarto'),-33),t,0,U(-.4,.4))
# medianoche: confeti, gritos, palmas y la calle
for i in range(3):pon('sfx',niv(cuarto(mix(V_(E(.10,60),bp(nz(.10),300,6000))*1.4,ptum(.18,260,70,26),at(V_(E(.7,5,.02),hp(nz(.7),3500))*.10,.03)),.4,'plaza',.7),-20-i*2),118.02+i*.17,0,(-.5,.5,0)[i])
def gente(d,n,lo=110,hi=330):
    o=np.zeros((int(d*SR),2))
    for _ in range(n):
        l=U(.5,1.5);f=U(lo,hi);x=voz(l,((0,f*.9),(.2,f*1.15),(1,f*.85)),((((0,U(480,760)),(1,U(450,650))),1),(((0,U(1300,2000)),(1,U(1100,1700))),.6),(((0,2700),(1,2500)),.3)),.22,.7,.03,16)*np.sin(np.pi*T(l)/l)**.7;t=U(0,max(.01,d-l));i=int(t*SR);x=pan(st(x),U(-.9,.9));o[i:i+len(x)]+=x[:len(o)-i]
    return o
g_=lp(gente(7.,60),2600);g_=g_*np.interp(T(7.),[0,.3,3,7],[0,1,.7,0])[:,None];pon('amb',niv(g_+rev(g_,'plaza')*.6,-29),118.1)
for i in range(70):t=118.4+U(0,3.2);pon('sfx',niv(st(PRO[202](i)),U(-38,-31)),t,0,U(-.8,.8))
# petardos y cohetes: apagados dentro de casa, abiertos cuando miramos por la ventana
for j,(t,x,y,c,k,tp) in enumerate(FUE):
    fuera=119.5<t<121.3;le=t>118;p=float(np.clip((x-380)/190,-.8,.8));g=(-20 if fuera else -25 if 118<=t<124.6 else -36 if t<142 and t>124 else -27 if t>=142 else -40)+4*np.log2(k)
    z=boom(U(.8,1.3),U(.85,1.2));cr=mix(*[at(V_(E(.03,130),hp(nz(.03),1800))*U(.2,.8),U(.15,1.1)) for _ in range(26 if tp in(0,2) else 8)])
    s_=V_(e2(.6,(0,0),(.5,1),(1,.2)),tono_(.6,U(900,1300),U(2000,2900),1,(1,.15)))*.5
    f=lambda w,a:lp(st(w),9000 if fuera else a)
    pon('fue',niv(f(z,1500 if le else 700),g),t+.10,0,p);pon('fue',niv(f(cr,3800 if le else 1400),g-11),t+.12,0,p)
    if fuera or t>142 or t<118.6:pon('fue',niv(f(s_,3000),g-15),t-.6,0,p)
# ambiente: cuarto, calle lejana y la tele de fondo
b=pnz(DUR,60,420,.5);bus['amb']+=niv(b,-55)[:N];tv=np.zeros((N,2));t=1.
while t<102.5: # presentadores que no se entienden y aplausos de gala
    h=U(1.2,2.8);f0=U(170,210) if U(0,1)<.5 else U(105,130);m=int(h/.16)
    for i in range(m):
        l=U(.09,.17);x=voz(l,((0,f0*U(.9,1.15)),(1,f0*U(.85,1.1))),((((0,U(350,750)),(1,U(350,750))),1),(((0,U(1000,2100)),(1,U(1000,2100))),.6)),.2,.7,.01,14)*np.sin(np.pi*T(l)/l);i0=int((t+i*.16)*SR);tv[i0:i0+len(x)]+=st(x)[:N-i0]
    t+=h+U(.3,1.4)
    if U(0,1)<.4:a_=1.6;x=bp(nz(a_),900,5000)*(np.sin(np.pi*T(a_)/a_)**.8*(1+.5*np.repeat(R.random(int(a_*SR)//220+1),220)[:int(a_*SR)]))[:,None];i0=int(t*SR);tv[i0:i0+len(x)]+=niv(x,-22)[:max(0,N-i0)]*.6;t+=1.2
tv=bp(tv,300,3400);w=np.interp(np.arange(N)/SR,[0,1,64,64.6,68.4,70,79,81,83,102,103],[0,1,1,.2,.2,1,1,.5,.35,.3,0]);bus['amb']+=pan(niv(tv,-45)*w[:,None],.45)
# ---------------------------------------------------------------- mezcla
if __name__=='__main__':
    mus=np.load(SC+'musica.npy').astype(float)[:N];mus=np.vstack([mus,np.zeros((N-len(mus),2))]) if len(mus)<N else mus
    vz=bus['voz']+rev(bus['voz'],'cuarto')*.075;ri=bus['ris']+rev(bus['ris'],'cuarto')*.10;sx=bus['sfx']+rev(bus['sfx'],'cuarto')*.12
    e=np.sqrt((bus['voz']**2).mean(1));h=int(.02*SR);k=np.ones(h)/h;e=np.convolve(e,k,'same');from orquesta import _env as EN;e=EN(e,.03,.35);act=np.clip(e/db(-30),0,1);t=np.arange(N)/SR
    pro=np.interp(t,[0,63.9,64.3,68.1,80,103,107.9,108,117.9,118,119.6,120.2,124.7,125,150],[11,11,10,10,11,10.5,8,3.2,3.2,8.5,8.5,4,4,11.5,11.]);duc=10**(-pro*act/20);niv_m=np.interp(t,[0,4.5,5,79,81,103,108,125,126,141.5,142,150],[2,2,-1.,-1.,0,0,0,0,-1.5,-1.,1,1])
    m=mus*(duc*10**(niv_m/20))[:,None];m=tono(m,-1.6,'peak',2600,.8)
    fu=bus['fue']*(10**(-8*act/20))[:,None];x=vz*db(2.6)+ri*db(-1.6)+sx+fu+bus['amb']+m*db(-1.8)
    x=comp(x,.32,1.8,.015,.2);x=hp(x,28);l=lufs(x);x*=db(-14.6-l);G=limita(x,.86);x*=G[:,None];w=np.interp(t,[0,.03,149.,149.95,150],[0,1,1,0,0]);x*=w[:,None]
    y=np.stack([resample_poly(x[:,c],160,147) for c in(0,1)],1);n=int(DUR*48000);y=np.vstack([y,np.zeros((max(0,n-len(y)),2))])[:n];pk=np.abs(resample_poly(y,4,1,axis=0)).max()
    if pk>.89:y*=.89/pk
    sf.write(SC+'mezcla.wav',y,48000,subtype='PCM_24');print('LUFS %.1f  pico real %.2f dB  reduccion maxima %.1f dB  mono %.2f'%(lufs(x),20*np.log10(np.abs(resample_poly(y,4,1,axis=0)).max()),20*np.log10(G.min()),np.corrcoef(y[:,0],y[:,1])[0,1]))
    rm=lambda z,a,b:20*np.log10(np.sqrt((z[int(a*SR):int(b*SR)]**2).mean())+1e-9)
    for k,q,s,d,f in TI['frases']:o=ri+sx+fu+bus['amb']+m*db(-1.);print(k,'voz %.1f resto %.1f  dif %.1f'%(rm(vz,s,s+d),rm(o,s,s+d),rm(vz,s,s+d)-rm(o,s,s+d)),end=' | ')
    print();[print(k,'%.1f'%lufs(v),end='  ') for k,v in(('voz',vz),('risas',ri),('sfx',sx),('fuegos',fu),('amb',bus['amb']),('musica',m))]
    np.save(SC+'voces_solas.npy',vz.astype(np.float32))
