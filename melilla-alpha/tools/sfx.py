"""Efectos de sonido, ambientes y voces sintetizados desde cero (numpy). uso: sfx.py [salida]"""
import numpy as np, sys, subprocess, os
from scipy.signal import butter, sosfilt, fftconvolve
SR=44100; O=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/audio'); R=np.random.default_rng(7)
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
S['metal']=lambda:rev(sat(mix(metal(1.1,[212,387,611,1024,1730,2790],6,[1,.9,.8,.6,.45,.3]),bp(nz(.1),1000,8000)*E(.1,40)),1.6),.6,.3)
S['heal']=lambda:rev(mix(*[at(bell(f,.9,5)*.4,i*.075) for i,f in enumerate((523,659,784,1047))]),.7,.35)
S['eat']=lambda:rev(mix(*[at(bp(nz(.07),700,4500)*E(.07,45)*.5,i*.12) for i in range(3)],*[at(bell(f,.8,6)*.35,.3+i*.07) for i,f in enumerate((659,880,1319))]),.5,.3)
S['roar']=lambda:growl(1.1,95,60,.9)
S['bossroar']=lambda:rev(growl(1.9,70,38,1.),1.1,.45)
def growl(d,f0,f1,a):
    t=T(d);f=np.interp(t,[0,d*.15,d],[f0*.8,f0*1.25,f1])*(1+.04*lp(nz(d),18)*8);ph=2*np.pi*np.cumsum(f)/SR;s=sum(np.sin(ph*k+k)/k**.6 for k in range(1,22));s=s*(1+.8*np.sin(ph*.5))*.4+bp(nz(d),200,2600)*1.3
    y=sum(bp(s,c*.8,c*1.25)*g for c,g in((340,1.5),(720,1.2),(1250,.7),(2400,.35)));return sat(y/np.abs(y).max()*np.interp(t,[0,.07,d*.6,d],[0,1,.85,0]),3.2)*a
def dist(f,d,k=9): t=T(d);s=sum(((f*m*t)%1*2-1) for m in(1,1.5,2.004));s=sat(s*np.interp(t,[0,.004,d*.8,d],[0,1,.8,0]),k);return lp(hp(s,120),4200)
S['riff']=lambda:rev(mix(dist(164.8,.22),at(dist(196,.18),.18),at(dist(220,.7),.34),at(bp(nz(.7),3000,9000)*E(.7,6)*.25,.34)),.8,.35)
S['zap']=lambda:sat(bp(nz(.4),900,9000)*(R.random(int(.4*SR))>.0)*np.repeat(R.random(int(.4*SR)//220+1)>.4,220)[:int(.4*SR)]*E(.4,7)+dist(110,.4,5)*.25*E(.4,8),2.4)
S['quake']=lambda:sat(lp(nz(1.4),150)*8*np.interp(T(1.4),[0,.1,.6,1.4],[0,1,.8,0])+sweep(1.4,60,26)*E(1.4,2.2)*1.2,1.8)
S['charge']=lambda:sweep(.7,110,880,1.6)*np.linspace(.1,1,int(.7*SR))*.5+bp(nz(.7),800,6000)*np.linspace(0,.6,int(.7*SR))**2
def horn(f,d): t=T(d);s=sum(np.sin(2*np.pi*f*k*t+.12*np.sin(t*31))/k for k in range(1,14));return lp(sat(s*np.interp(t,[0,.06,d-.15,d],[0,1,.9,0]),1.2),2400)
def claxon(d): t=T(d);q=sum(np.sign(np.sin(2*np.pi*f*t)) for f in(392,494))*np.interp(t,[0,.01,d-.03,d],[0,1,1,0]);return bp(q,300,3200)
S['horn']=lambda:rev(mix(claxon(.16),at(claxon(.5),.24)),.5,.25)
S['engine']=lambda:lp(sat(sum(np.sin(2*np.pi*np.cumsum(np.interp(T(2.),[0,1.,2.],[62,88,58]))/SR*k)/k for k in range(1,14))+nz(2.)*.4,1.6),900)*np.sin(np.pi*T(2.)/2.)**2
S['parry']=lambda:rev(mix(metal(.8,[1568,2350,3730,5270],7,[.6,.5,.35,.2]),punch(.18,190,1.,1.2)*1.1),.6,.35)
S['slip']=lambda:sweep(.42,480,1500,.7)*np.interp(T(.42),[0,.03,.3,.42],[0,.7,.6,0])+bp(nz(.42),1200,5000)*.12
S['slide']=lambda:bp(nz(.45),500,3600)*np.interp(T(.45),[0,.03,.45],[0,1,0])**1.5
S['splash']=lambda:rev(mix(bp(nz(.9),500,7000)*E(.9,6,.02),lp(nz(.5),420)*4*E(.5,9),*[at(sweep(.07,500,1300)*E(.07,30)*.3,R.uniform(.2,.8)) for _ in range(12)]),.5,.3)
S['warn']=lambda:mix(*[at(lp(np.sign(np.sin(2*np.pi*880*T(.11))),4000)*E(.11,8)*.5,i*.17) for i in range(3)])
S['blip']=lambda:voice(.075,(150,165),'a',.12,.3,([0,.01,.05,.075],[0,1,.8,0]))
S['crickets']=lambda:mix(*[at(np.sin(2*np.pi*4300*T(.035))*np.sin(np.pi*T(.035)/.035)*(1 if j%4!=3 else .5),b+j*.055) for b in(0,.75,1.5) for j in range(6)])*.6
S['ui_card']=lambda:rev(mix(bp(nz(.18),700,6000)*np.sin(np.pi*T(.18)/.18)**2*.6,at(sat(punch(.4,80,1.6,1.,10),2),.12),at(dist(110,.5,4)*.5,.12)),.6,.3)
S['ui_warn']=lambda:rev(mix(*[at(dist(98,.3,4)*.8,i*.42) for i in range(3)]),.7,.35)
S['ui_praise']=lambda:rev(mix(*[at(dist(f,.16 if i<3 else .5,3)*.5,i*.09) for i,f in enumerate((330,392,494,659))]),.6,.3)
S['ui_life']=lambda:rev(mix(*[at(bell(f,.6,6)*.4,i*.08) for i,f in enumerate((659,784,988,1319,1568))]),.6,.35)
S['ui_ok']=lambda:rev(mix(bell(988,.4,12)*.5,at(bell(1319,.5,9)*.6,.06)),.3,.2)
S['ui_mv']=lambda:bell(1175,.12,34)
S['ui_go']=lambda:rev(mix(dist(220,.14),at(dist(330,.4),.14)),.4,.3)
# ---- Melilla Alpha: golpes de lucha
Z={}
Z['h_flojo']=lambda:sat(mix(punch(.17,175,1.,1.1),at(bp(nz(.05),2200,8000)*E(.05,70)*.5,.004)),2.4)
Z['h_fuerte']=lambda:rev(sat(mix(punch(.34,102,1.7,1.4,13),bp(nz(.2),250,1700)*E(.2,20),at(punch(.12,260,.4,.8),.014),at(bp(nz(.09),1800,7500)*E(.09,42)*.8,.006)),3.4),.3,.25)
Z['h_corte']=lambda:rev(mix(bp(nz(.3),2400,10000)*np.sin(np.pi*(T(.3)/.3)**.5)**2,metal(.42,[2380,3820,5410],13,[.3,.24,.14]),punch(.16,170,.9,.8)*1.2),.3,.2)
Z['h_rayo']=lambda:rev(mix(S['zap'](),punch(.25,120,1.1,.8)*.9,at(S['zap']()*.5,.07)),.35,.25)
Z['h_fuego']=lambda:rev(sat(mix(bp(nz(.55),110,1300)*np.interp(T(.55),[0,.05,.55],[0,1,0])**1.6*2.2,punch(.3,95,1.4,.8,13),bp(nz(.3),2500,9000)*E(.3,14)*.4),2.2),.4,.25)
Z['h_ladrillo']=lambda:rev(mix(sat(punch(.3,88,1.7,1.1,13),3),*[at(metal(.1,[R.uniform(300,800),R.uniform(1100,2400)],R.uniform(40,80),[1,.6])*R.uniform(.2,.6),R.uniform(.01,.22)) for _ in range(12)],bp(nz(.28),400,3600)*E(.28,15)),.3,.22)
Z['contra']=lambda:rev(mix(metal(.9,[1318,1976,2637,3951],6.5,[.6,.45,.4,.2]),punch(.26,120,1.5,1.4,15)*1.3,at(sweep(.3,300,1800)*E(.3,9)*.25,.02)),.6,.35)
Z['bloqueo']=lambda:sat(mix(punch(.15,235,.7,1.1,32),metal(.16,[540,970,1610],30,[.4,.3,.2])),1.7)
Z['salto']=lambda:S['jump']()
Z['cae']=lambda:S['land']()
Z['dash']=lambda:S['whoosh']()
Z['paso']=lambda:S['step']()
Z['super']=lambda:rev(mix(sweep(.55,140,1250,1.7)*np.linspace(.15,1,int(.55*SR))*.5,bp(nz(.55),700,7000)*np.linspace(0,.8,int(.55*SR))**2,*[at(metal(.9,[f,f*2.01,f*3.02],5,[.5,.25,.12]),.5+i*.03) for i,f in enumerate((392,587,784,1175))],at(sat(sweep(.7,105,30,.4)*E(.7,5)*1.7+bp(nz(.7),90,2400)*E(.7,8),2.4),.5)),.8,.35)
Z['proyectil']=lambda:rev(mix(sweep(.32,240,900,.6)*E(.32,7)*.6,bp(nz(.32),600,5200)*np.sin(np.pi*T(.32)/.32)**1.5),.3,.2)
Z['boom']=lambda:rev(sat(mix(sweep(.9,120,26,.4)*E(.9,4.5)*1.9,bp(nz(.8),80,1900)*E(.8,6.5),at(bp(nz(.4),1200,8000)*E(.4,13)*.6,.01)),3.),.7,.35)
Z['pared']=lambda:S['wall']()
Z['suelo']=lambda:rev(sat(mix(sweep(.4,110,34)*E(.4,10)*1.6,bp(nz(.35),130,1300)*E(.35,15),at(punch(.14,125,.6,.4),.11)),2.2),.35,.25)
Z['agarre']=lambda:S['grab']()
Z['mareo']=lambda:rev(mix(*[at(bell(f,.5,8)*.4,i*.11) for i,f in enumerate((1175,988,1319,1047,1397,880))]),.5,.3)
Z['cristal']=lambda:rev(mix(bp(nz(.12),2000,11000)*E(.12,30),*[at(metal(.4,[R.uniform(1800,5200),R.uniform(3000,8200)],R.uniform(12,30),[1,.5])*R.uniform(.15,.5),abs(R.normal(0,.13))) for _ in range(22)]),.5,.3)
Z['ko']=lambda:rev(mix(sat(mix(sweep(1.4,150,24,.35)*E(1.4,3)*2,bp(nz(1.2),90,2600)*E(1.2,5)),3),at(metal(1.6,[196,294,523,811],2.6,[.4,.3,.2,.12]),.02)),1.1,.4)
Z['gong']=lambda:rev(metal(2.4,[131,197,287,411,563,742,1011],1.7,[1,.8,.7,.55,.4,.3,.2])*np.interp(T(2.4),[0,.01,2.4],[0,1,.6])+at(bp(nz(.06),500,5000)*E(.06,60)*.8,0)[:int(2.4*SR)].sum()*0,1.,.35)
Z['madera']=lambda:S['crate']()
Z['w1']=lambda:bp(nz(.17),900,4600)*np.sin(np.pi*T(.17)/.17)**2.2
Z['w2']=lambda:mix(bp(nz(.27),420,3400)*np.sin(np.pi*T(.27)/.27)**2.2,at(bp(nz(.14),1600,6500)*np.sin(np.pi*T(.14)/.14)**2*.5,.06))
Z['ui_mv']=lambda:mix(bell(1319,.1,40)*.7,punch(.05,420,.3,.4,70)*.4)
Z['ui_ok']=lambda:rev(mix(bell(784,.3,14)*.6,at(bell(1175,.45,9)*.7,.055),punch(.1,220,.7,.6)*.6),.3,.2)
Z['ui_no']=lambda:mix(dist(147,.12,4)*.6,at(dist(110,.2,4)*.6,.1))
Z['ui_elige']=lambda:rev(mix(sat(punch(.36,95,1.6,1.2,12),2.6),at(metal(.8,[659,988,1319],6,[.4,.3,.25]),.03)),.5,.3)
Z['ui_vs']=lambda:rev(mix(bp(nz(.35),500,7000)*np.linspace(0,1,int(.35*SR))**2.5*.8,at(sat(sweep(1.1,140,26,.35)*E(1.1,3.6)*2+bp(nz(1.1),90,3000)*E(1.1,6),3),.34),at(metal(1.4,[220,331,554,880],3,[.4,.3,.25,.15]),.35)),1.,.4)
Z['ui_texto']=lambda:bp(nz(.03),900,3500)*E(.03,110)
Z['ui_premio']=lambda:rev(mix(*[at(bell(f,.8,6)*.45,i*.085) for i,f in enumerate((587,740,880,1175,1480))]),.7,.35)
Z['latido']=lambda:mix(sweep(.18,95,45)*E(.18,16),at(sweep(.2,80,38)*E(.2,15)*.8,.2))
if __name__=='__main__':
    for k,f in Z.items():
        R=np.random.default_rng(sum(map(ord,k))*31);save(k,f(),.89,3)
    print(len(Z))
