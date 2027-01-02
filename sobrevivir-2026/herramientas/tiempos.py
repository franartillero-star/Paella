"""Elige la mejor toma de cada frase, fabrica las risas y fija el montaje. Escribe tiempos.json"""
import sys,os,json;D=os.environ.get('SOB','/tmp/claude-0/s/191856514490/scratchpad/sob/')
import numpy as np,soundfile as sf;from scipy.signal import resample_poly;from guion import *;from fractions import Fraction
R={}
for i in range(4):R.update(json.load(open(D+f'oido{i}.json')))
SR=44100;os.makedirs(D+'v',exist_ok=True)
# silencio antes de cada frase (negativo: se pisan)
HU=dict(m1=3.5,b1=.12,m2=.30,b2=.12,m3=.18,b3=1.05,r1=3.2,s1=.08,r2=.06,r3=.06,s3=.18,r4=.15,m4=.25,r5=.12,o1=1.15,p1=.15,p2=4.75,o2=.12,p3=.12,b4=.30,m5=.12,f1=1.35,e1=.15,r6=.12,r7=.85,m6=1.15,c1=.45,i1=.12,a1=2.6,a2=.22,x1=.25,x2=-.45,x3=-.45,i2=.35,c2=.12,i3=.75,b5=.35,m7=.08,r8=.06,m8=3.4,a3=.12,s4=.10,m9=.45,o3=1.2,p4=.10,r9=.50,f2=.10,b6=.45,m10=.10,m11=1.2,m12=.22)
FOR={}
from scipy.ndimage import uniform_filter1d
from functools import lru_cache
@lru_cache(None)
def lee(p):return sf.read(p)[0]
def norm(x,t=.115):e=uniform_filter1d(x**2,8820,mode='constant');g=np.sqrt(e[e>e.max()*.08].mean());return x*t/g
def cp(n,x):p=D+'v/'+n+'.wav';sf.write(p,x,SR);return p
import subprocess
def agil(x,k): # un pelo mas de ritmo sin tocar el tono
    if k==1:return x
    y=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={k}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),stdout=subprocess.PIPE,check=True).stdout;return np.frombuffer(y,np.float32).astype(float)
fr=[];t=0
for k,q,*_ in L:
    v=[(i,R[f'{k}_{i}']) for i in range(6) if f'{k}_{i}' in R];m=max(x['s'] for _,x in v);md=np.median([x['d'] for _,x in v]);b=FOR.get(k);b=b if b is not None else max((y for y in v if y[1]['s']>=m-.013),key=lambda y:min(150,y[1]['f'][2]-y[1]['f'][0])-40*max(0,y[1]['d']-md))[0]
    x,_=sf.read(D+f'tomas/{k}_{b}.wav');x=agil(norm(x),1. if k in('m9','m11','m12') else 1.045);a=round(t+HU[k],3);fr.append([k,q,a,round(len(x)/SR,3),cp(k,x)]);t=max(t,a+len(x)/SR)
    if R[f'{k}_{b}']['s']<.93:print('DUDA',k,b,R[f'{k}_{b}']['s'],R[f'{k}_{b}']['o'])
A={k:a for k,q,a,d,_ in fr};Z={k:a+d for k,q,a,d,_ in fr}
def tono(x,k):f=Fraction(1/k).limit_denominator(50);return resample_poly(x,f.numerator,f.denominator)
def risa(q,dur,sem,alto=1.):
    r=np.random.default_rng(sem);op=sorted([k for k in R if k.startswith('ris') and k.split('_')[1]==q and not k.startswith('ris5') and R[k]['d']>.65],key=lambda k:-R[k]['r'])[:8];o=np.zeros(int((dur+1.2)*SR));t=0;n=0
    while t<dur-.25:
        k=op[int(r.integers(len(op)))] if n else op[int(r.integers(3))];x=lee(D+f'tomas/{k}.wav');x=tono(norm(x),alto*r.uniform(1.06,1.15)*(1-.05*min(n,3)));g=(1.05-.62*(t/dur)**1.2)*r.uniform(.9,1.05);x=x*g;a=int(t*SR);x=x[:len(o)-a];m=min(len(x),int(.05*SR));x[:m]*=np.linspace(0,1,m);o[a:a+len(x)]+=x;t+=len(x)/SR-.07+r.uniform(0,.10)+(.16 if n%2 else 0);n+=1
    e=np.where(abs(o)>.004)[0][-1];return o[:min(len(o),e+800)]
MN=Z['m12']+1.2 # el FELIZ 2027
RI=[(q,Z['b3']+a,d,f) for q,a,d,f in(('isaac',.10,1.9,.9),('riano',.18,1.9,.9),('eli',.14,1.8,.9),('pozuelo',.25,1.6,.8),('maria',.2,1.7,.8),('pepe',.3,1.4,.7),('matarin',.45,1.5,.6))]
RI+=[('sergio',Z['r2']+.05,.8,.4),('sergio',Z['r5']+.05,1.2,.7),('matarin',Z['r5']+.02,1.1,.7),('riano',Z['r5']+.25,.9,.6)]
RI+=[(q,Z['p2']-.1+a,.9,f) for q,a,f in(('isaac',0,.6),('eli',.1,.6))]+[(q,Z['p3']+a,d,f) for q,a,d,f in(('isaac',0,1.,.6),('maria',.1,.9,.6))]+[(q,Z['m5']+a,d,f) for q,a,d,f in(('pepe',.02,1.4,.9),('olivero',.1,1.4,.9),('isaac',.15,1.2,.7),('eli',.1,1.3,.7),('bernal',.4,1.,.6))]
RI+=[('pozuelo',Z['e1']+.0,.7,.4),('eli',Z['r7']+.05,1.,.6),('pozuelo',Z['r7']+.1,.9,.6)]+[(q,Z['i1']+a,d,f) for q,a,d,f in(('matarin',.05,1.5,.8),('eli',.05,1.6,1.),('pozuelo',.1,1.5,.9),('bustos',.12,1.4,.9),('riano',.2,1.4,.8),('isaac',.3,1.1,.8))]
RI+=[('bustos',Z['c2']+.35,.7,.4),('matarin',Z['r8']+2.3,1.1,.5)]
RI+=[(q,Z['s4']-.05+a,.9,f) for q,a,f in(('pepe',.0,.6),('pozuelo',.1,.6),('eli',.05,.6),('riano',.12,.6))]+[(q,Z['p4']-.05+a,.9,f) for q,a,f in(('olivero',.05,.7),('eli',.1,.6),('isaac',.0,.7))]+[('eli',Z['f2']-.1,1.1,.9),('sergio',Z['f2']+.0,.8,.6),('riano',Z['f2']+.05,.8,.5)]
RI+=[(q,Z['m10']-.05+a,d,f) for q,a,d,f in(('bernal',.2,1.6,1.),('isaac',0,1.8,1.),('riano',.05,1.7,1.),('pepe',.1,1.6,1.),('eli',.02,1.7,1.),('maria',.08,1.6,.9),('olivero',.12,1.6,.9),('pozuelo',.15,1.5,.9),('sergio',.2,1.4,.8),('bustos',.1,1.6,.9),('matarin',.4,1.,.6))]
RI+=[(q,MN+a,d,f) for q,a,d,f in(('isaac',2.,2.6,.9),('eli',2.1,2.4,.8),('pepe',2.3,2.2,.8),('riano',2.2,2.2,.8),('maria',2.2,2.3,.8),('bernal',2.5,2.,.8))]
ri=[]
for i,(q,a,d,f) in enumerate(RI):x=risa(q,d,100+i,1.03 if f>.8 else 1.);ri.append([q,round(a,3),round(len(x)/SR,2),cp(f'risa{i}',x*(.45+.55*f)),f])
co=[['fel',QUI,round(MN,3),1.6,[cp(f'fel_{q}',norm(sf.read(D+f'tomas/fel_{q}_{max((0,1),key=lambda a:R[f"fel_{q}_{a}"]["s"])}.wav')[0])) for q in QUI]]]
json.dump(dict(frases=fr,risas=ri,coro=co,feliz=round(MN,3),dur=160.),open(D+'tiempos.json','w'),ensure_ascii=False,indent=0)
for k,q,a,d,_ in fr:print(f'{k:4}{a:6.2f}-{a+d:6.2f}',end=' |')
print('\nFELIZ',MN,'voz total',sum(f[3] for f in fr))
