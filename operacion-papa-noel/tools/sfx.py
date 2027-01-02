"""Efectos de sonido, ambientes y voces sintetizados desde cero (numpy). uso: sfx.py salida"""
import numpy as np, sys, subprocess, os
from scipy.signal import butter, sosfilt, fftconvolve
SR=44100; O=sys.argv[1]; R=np.random.default_rng(7)
T=lambda d:np.arange(int(d*SR))/SR
nz=lambda d:R.standard_normal(int(d*SR))
def bp(x,a,b,o=2): return sosfilt(butter(o,[max(a,15)/(SR/2),min(b,20000)/(SR/2)],'band',output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,min(f,20000)/(SR/2),'low',output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f/(SR/2),'high',output='sos'),x)
E=lambda d,k,a=.002:(1-np.exp(-T(d)/a))*np.exp(-T(d)*k)
def sweep(d,f0,f1,k=1.): t=T(d)/d;f=f0*(f1/f0)**(t**k);return np.sin(2*np.pi*np.cumsum(f)/SR)
def mix(*a):
    n=max(len(x) for x in a);o=np.zeros(n)
    for x in a:o[:len(x)]+=x
    return o
def at(x,t): return np.r_[np.zeros(int(t*SR)),x]
def rev(x,d=.35,w=.2):
    ir=nz(d)*np.exp(-T(d)*9/d*1.0);ir=lp(ir,5200);ir/=np.sqrt((ir**2).sum());y=fftconvolve(np.r_[x,np.zeros(len(ir))],ir)[:len(x)+len(ir)];return mix(x,y*w)
def save(n,x,g=.89,q=4,st=None):
    x=np.asarray(x,float);x=x/(np.abs(x).max()+1e-9)*g
    if st is None: x=x*np.r_[np.ones(max(0,len(x)-400)),np.linspace(1,0,min(400,len(x)))]
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-c:a','libvorbis','-q:a',str(q),f'{O}/{n}.ogg'],stdin=subprocess.PIPE);p.communicate((x*32767).astype('<i2').tobytes())
sat=lambda x,k:np.tanh(x*k)
def punch(d=.22,f=150,lo=1.,cr=1.,k=22): return mix(sweep(d,f*2.2,f*.42,.5)*E(d,k)*lo,bp(nz(d),700,3800)*E(d,60)*cr*.8,bp(nz(.03),2500,9000)*E(.03,140)*.6)
def metal(d,fs,k,amp=None): return sum((1 if amp is None else amp[i])*np.sin(2*np.pi*f*T(d)+i)*E(d,k*(1+.25*i)) for i,f in enumerate(fs))
def bell(f,d=1.2,k=4.): return metal(d,[f,f*2.01,f*2.76,f*5.4],k,[1,.5,.35,.2])
S={}
S['hit1']=lambda:sat(punch(.20,160,1,1.0),2.2)
S['hit2']=lambda:sat(mix(punch(.26,125,1.2,1.2),at(punch(.12,240,.4,.6),.012)),2.8)
S['hit3']=lambda:rev(sat(mix(punch(.42,92,1.6,1.3,11),bp(nz(.3),200,1400)*E(.3,16)*.8,at(bp(nz(.1),1500,6000)*E(.1,40),.01)),3.4),.4,.35)
S['step']=lambda:mix(bp(nz(.09),180,1100)*E(.09,55),at(bp(nz(.06),900,3500)*E(.06,70)*.4,.018))
S['wall']=lambda:rev(sat(mix(punch(.4,70,1.5,.8,12),bp(nz(.35),120,900)*E(.35,14)),2.5),.4,.3)
S['whoosh']=lambda:bp(nz(.26),500,3200)*np.sin(np.pi*T(.26)/.26)**2.5*np.linspace(.6,1,len(T(.26)))
S['jump']=lambda:mix(bp(nz(.2),350,2000)*np.sin(np.pi*T(.2)/.2)**2,sweep(.2,140,300)*E(.2,14)*.35)
S['land']=lambda:mix(sweep(.2,130,50)*E(.2,20),bp(nz(.16),200,1800)*E(.16,34)*.7)
S['slam']=lambda:rev(sat(mix(sweep(.7,115,28,.4)*E(.7,6)*1.7,bp(nz(.6),90,1500)*E(.6,9),at(bp(nz(.4),1000,6000)*E(.4,16)*.4,.03)),2.6),.6,.35)
S['block']=lambda:sat(mix(punch(.16,210,.7,1.2,30),metal(.2,[620,1130,1890],26,[.4,.3,.2])),1.8)
S['fall']=lambda:sat(mix(sweep(.3,105,42)*E(.3,15)*1.3,bp(nz(.28),150,1200)*E(.28,18),at(punch(.14,130,.6,.4),.13)),1.7)
S['grab']=lambda:mix(bp(nz(.16),700,3600)*np.sin(np.pi*T(.16)/.16),at(punch(.08,200,.5,.6),.07))
S['throw']=lambda:mix(bp(nz(.4),300,2400)*np.sin(np.pi*T(.4)/.4)**2,sweep(.35,320,120)*E(.35,8)*.25)
S['slash']=lambda:mix(bp(nz(.28),2200,9500)*np.sin(np.pi*(T(.28)/.28)**.6)**2,metal(.35,[2300,3710,5200],15,[.25,.2,.12]))
S['wood']=lambda:sat(mix(metal(.2,[310,540,890,1400],32,[1,.7,.5,.3]),bp(nz(.06),900,5000)*E(.06,60)),1.6)
S['break']=lambda:rev(mix(*[at(metal(.16,[R.uniform(260,900),R.uniform(900,2000)],R.uniform(28,60),[1,.5])*R.uniform(.3,1),R.uniform(0,.22)) for _ in range(14)],bp(nz(.3),500,5000)*E(.3,13)),.3,.2)
S['crate']=lambda:S['break']()
S['gift']=lambda:mix(bp(nz(.3),1800,9000)*E(.3,12)*.6,*[at(bell(f,.5,9)*.25,.04+i*.05) for i,f in enumerate((1047,1319,1568,2093))],punch(.12,180,.5,.5))
S['metal']=lambda:rev(sat(mix(metal(1.1,[212,387,611,1024,1730,2790],6,[1,.9,.8,.6,.45,.3]),bp(nz(.1),1000,8000)*E(.1,40)),1.6),.6,.3)
S['heal']=lambda:rev(mix(*[at(bell(f,.9,5)*.4,i*.075) for i,f in enumerate((523,659,784,1047))]),.7,.35)
S['eat']=lambda:rev(mix(*[at(bp(nz(.07),700,4500)*E(.07,45)*.5,i*.12) for i in range(3)],*[at(bell(f,.8,6)*.35,.3+i*.07) for i,f in enumerate((659,880,1319))]),.5,.3)
S['star']=lambda:rev(mix(*[at(bell(f,.8,6)*.35,i*.05) for i,f in enumerate((784,988,1175,1568,1976))]),.7,.4)
S['roar']=lambda:growl(1.1,95,60,.9)
S['bossroar']=lambda:rev(growl(1.9,70,38,1.),1.1,.45)
def growl(d,f0,f1,a):
    t=T(d);f=np.interp(t,[0,d*.15,d],[f0*.8,f0*1.25,f1])*(1+.04*lp(nz(d),18)*8);ph=2*np.pi*np.cumsum(f)/SR;s=sum(np.sin(ph*k+k)/k**.6 for k in range(1,22));s=s*(1+.8*np.sin(ph*.5))*.4+bp(nz(d),200,2600)*1.3
    y=sum(bp(s,c*.8,c*1.25)*g for c,g in((340,1.5),(720,1.2),(1250,.7),(2400,.35)));return sat(y/np.abs(y).max()*np.interp(t,[0,.07,d*.6,d],[0,1,.85,0]),3.2)*a
def dist(f,d,k=9): t=T(d);s=sum(((f*m*t)%1*2-1) for m in(1,1.5,2.004));s=sat(s*np.interp(t,[0,.004,d*.8,d],[0,1,.8,0]),k);return lp(hp(s,120),4200)
S['riff']=lambda:rev(mix(dist(164.8,.22),at(dist(196,.18),.18),at(dist(220,.7),.34),at(bp(nz(.7),3000,9000)*E(.7,6)*.25,.34)),.8,.35)
S['zap']=lambda:sat(bp(nz(.4),900,9000)*(R.random(int(.4*SR))>.0)*np.repeat(R.random(int(.4*SR)//220+1)>.4,220)[:int(.4*SR)]*E(.4,7)+dist(110,.4,5)*.25*E(.4,8),2.4)
S['thunder']=lambda:rev(mix(bp(nz(.12),1200,10000)*E(.12,25)*1.4,sat(lp(nz(2.4),260)*7*E(2.4,1.7,.02)*(1+.6*np.sin(T(2.4)*17)),1.6)),1.2,.4)
S['quake']=lambda:sat(lp(nz(1.4),150)*8*np.interp(T(1.4),[0,.1,.6,1.4],[0,1,.8,0])+sweep(1.4,60,26)*E(1.4,2.2)*1.2,1.8)
S['charge']=lambda:sweep(.7,110,880,1.6)*np.linspace(.1,1,int(.7*SR))*.5+bp(nz(.7),800,6000)*np.linspace(0,.6,int(.7*SR))**2
S['boom']=lambda:rev(sat(mix(sweep(1.1,130,24,.35)*E(1.1,4)*2,lp(nz(1.1),900)*3*E(1.1,5),bp(nz(.2),1500,8000)*E(.2,22)),2.8),.9,.4)
S['firework']=lambda:rev(mix(sat(lp(nz(.5),1200)*3*E(.5,11),2),*[at(bp(nz(.03),2500,9000)*E(.03,120)*R.uniform(.1,.5),R.uniform(.12,.9)) for _ in range(34)]),1.,.5)
S['poof']=lambda:bp(nz(.4),250,2600)*np.sin(np.pi*(T(.4)/.4)**.5)**1.5
S['ice']=lambda:rev(mix(*[at(metal(.4,[R.uniform(2100,5200),R.uniform(5200,8200)],14,[.6,.3])*R.uniform(.3,1),R.uniform(0,.2)) for _ in range(12)],bp(nz(.2),3000,11000)*E(.2,20)*.6),.6,.35)
S['wind']=lambda:bp(nz(1.2),260,1500)*np.sin(np.pi*T(1.2)/1.2)**1.4*(1+.4*np.sin(T(1.2)*22))
S['chain']=lambda:rev(mix(*[at(metal(.18,[R.uniform(1500,2600),R.uniform(3000,5200)],25,[.7,.5])*R.uniform(.4,1),i*.028+R.uniform(0,.01)) for i in range(16)]),.4,.25)
def horn(f,d): t=T(d);s=sum(np.sin(2*np.pi*f*k*t+.12*np.sin(t*31))/k for k in range(1,14));return lp(sat(s*np.interp(t,[0,.06,d-.15,d],[0,1,.9,0]),1.2),2400)
S['horn']=lambda:rev(mix(horn(146.8,.9),horn(220,.9)*.7,at(horn(196,.9),.75),at(horn(293.7,.9)*.7,.75)),1.2,.45)
S['fallbomb']=lambda:sweep(.95,1500,380)*np.interp(T(.95),[0,.1,.95],[0,.6,1])*.6
S['down']=lambda:rev(mix(*[at(horn(f,.42)*.7,i*.17) for i,f in enumerate((330,262,208,165))]),.7,.3)
S['ui_ok']=lambda:rev(mix(bell(988,.4,12)*.5,at(bell(1319,.5,9)*.6,.06)),.3,.2)
S['ui_mv']=lambda:bell(1175,.12,34)
S['ui_no']=lambda:lp(dist(98,.2,3),900)
S['ui_talk']=lambda:bell(740,.1,40)*.6
S['ui_swap']=lambda:mix(bp(nz(.2),1500,7000)*np.sin(np.pi*T(.2)/.2)**2*.5,at(bell(1568,.3,14)*.5,.05))
S['ui_go']=lambda:rev(mix(dist(220,.14),at(dist(330,.4),.14)),.4,.3)
S['ui_fight']=lambda:rev(mix(dist(110,.6,12),sat(punch(.4,90,1.6,1.,10),2)*1.2,at(bp(nz(.8),4000,11000)*E(.8,5)*.4,.0)),.7,.35)
# voces: fuente glotal + formantes vocalicos con contorno expresivo
FM={'a':(760,1250,2550),'e':(480,1900,2600),'o':(480,880,2500),'u':(330,760,2300),'i':(300,2250,3000),'h':(600,1300,2500)}
def voice(d,f,vow,br=.12,rough=.25,env=None):
    t=T(d);F0=np.interp(t,np.linspace(0,d,len(f)),f)*(1+.012*np.sin(t*37)+.02*lp(nz(d),30)*6);ph=2*np.pi*np.cumsum(F0)/SR;g=((ph/(2*np.pi))%1);src=np.where(g<.6,np.sin(np.pi*g/.6)**2,0);src=np.diff(src,prepend=0)*28+nz(d)*br;src*=1+rough*np.sign(np.sin(ph*.5))
    V=[FM[c] for c in vow];o=np.zeros(len(t));n=int(.02*SR)
    for i in range(3):
        fc=np.interp(t,np.linspace(0,d,len(V)) if len(V)>1 else [0],[v[i] for v in V]);y=np.zeros(len(t));w=np.hanning(2*n)
        for a in range(0,len(t),n):
            s=src[max(0,a-n):a+n]
            if len(s)<2*n:s=np.r_[np.zeros(2*n-len(s)),s] if a<n else np.r_[s,np.zeros(2*n-len(s))]
            c=fc[min(a,len(t)-1)];sp=np.fft.rfft(s*w,4*n);fr=np.fft.rfftfreq(4*n,1/SR);bw=80+c*.07;H=1/np.sqrt(1+((fr-c)/bw)**2)**2.2;z=np.fft.irfft(sp*H)[:2*n]*w;b0=a-n;b=max(0,b0);e=min(len(t),a+n);y[b:e]+=z[b-b0:e-b0]
        o+=y*(1,.75,.35)[i]
    o=o/(np.abs(o).max()+1e-9)*np.interp(t,*(env or ([0,.02,d*.55,d],[0,1,.75,0])));return sat(o,1.8)
S['kiai1']=lambda:rev(voice(.30,(170,250,190),'ha',.2,.35),.25,.15)
S['kiai2']=lambda:rev(voice(.34,(150,215,240,170),'ia',.2,.4),.25,.15)
S['kiai3']=lambda:rev(voice(.26,(190,235,160),'he',.25,.35),.25,.15)
S['pain1']=lambda:rev(voice(.30,(220,170,110),'au',.25,.4),.25,.15)
S['pain2']=lambda:rev(voice(.24,(180,150,105),'uh',.3,.45),.25,.15)
S['pain3']=lambda:rev(voice(.36,(240,215,130),'ao',.22,.4),.25,.15)
S['ko']=lambda:rev(voice(.95,(235,260,190,95),'aao',.22,.5),.5,.25)
S['laugh']=lambda:rev(mix(*[at(voice(.17,(175-i*9,140-i*9),'ha',.25,.45)*(1-.09*i),i*.19) for i in range(6)]),.6,.3)
# ambientes en bucle
def loop(x,f=1.): n=int(f*SR);h=x[:n]*np.linspace(0,1,n)**.5+x[-n:]*np.linspace(1,0,n)**.5;return np.r_[h,x[n:-n]]
def sea(d): t=T(d);s=np.zeros(len(t));
def wind(d,lo=180,hi=900): t=T(d);m=sum(np.sin(2*np.pi*k*t/(d-1)+R.uniform(0,6)) for k in(1,2,3,5))/4;return bp(nz(d),lo,hi)*(.55+.4*m)
def crowd(d): return bp(sum(bp(nz(d),f*.8,f*1.2)*(.5+.5*np.sin(2*np.pi*R.integers(20,46)*T(d)/(d-1)+R.uniform(0,6)))for f in(320,480,620,900,1400)),200,2400)
def waves(d):
    t=T(d);o=np.zeros(len(t))
    for i in range(int((d-1)//4)): x=nz(4.6);e=np.interp(T(4.6),[0,1.4,2.,4.6],[0,1,.7,0])**1.6;y=lp(x,900)*2.2*e+hp(x,1800)*.35*np.interp(T(4.6),[0,1.6,2.2,4.6],[0,1,.5,0])**2;a=int(i*4*SR);y=y[:len(t)-a];o[a:a+len(y)]+=y
    return o
def bells(d): return mix(np.zeros(int(d*SR)),*[at(bell(f,1.6,3)*.10,1.2+i*.42) for i,f in enumerate((784,988,1175,988,784,659,784,0.1))])[:int(d*SR)]
def fire(d): return bp(nz(d),120,700)*.35+mix(np.zeros(int(d*SR)),*[at(bp(nz(.02),1500,8000)*E(.02,200)*R.uniform(.5,2.5),R.uniform(.5,d-.6)) for _ in range(70)])[:int(d*SR)]
A={'a_ciudad':lambda d:crowd(d)*1.1+lp(nz(d),160)*2+wind(d)*.3+bells(d),'a_parque':lambda d:wind(d,250,1400)*.8+crowd(d)*.35+mix(np.zeros(int(d*SR)),*[at(sweep(.06,4300,3900)*np.sin(np.pi*T(.06)/.06)*.10,s+j*.11) for s in(2.,5.3,8.8,11.2) for j in range(4)])[:int(d*SR)],'a_viento':lambda d:wind(d,160,800)*1.4+fire(d)*.5,'a_mar':lambda d:waves(d)+wind(d)*.35,'a_ventisca':lambda d:wind(d,300,2600)*1.5+wind(d,120,500),'a_castillo':lambda d:fire(d)+lp(nz(d),110)*3.4+wind(d,130,420)*.8}
if __name__=='__main__':
    from multiprocessing import Pool
    def go(k):
        global R
        R=np.random.default_rng(abs(hash(k))%9999 if 0 else sum(map(ord,k))*31)
        if k in S: save(k,S[k]())
        else: save(k,loop(A[k](17.)),.55,3,1)
        return k
    with Pool(4) as p: print(len(p.map(go,list(S)+list(A))))
