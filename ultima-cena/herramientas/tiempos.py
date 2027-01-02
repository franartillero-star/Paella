"""Elige la mejor toma de cada frase, fabrica las risas y fija el montaje. Escribe tiempos.json"""
import sys,os,json;S=os.environ.get('VOZ','/tmp/claude-0/s/191856514490/scratchpad/voz/');D=os.environ.get('CENA','/tmp/claude-0/s/191856514490/scratchpad/cena/');sys.path.insert(0,S)
import numpy as np,soundfile as sf;from scipy.signal import resample_poly;from guion import *;from fractions import Fraction
R={}
for i in(0,1):R.update(json.load(open(S+f'oido{i}.json')))
if os.path.exists(S+'oido_x.json'):R.update(json.load(open(S+'oido_x.json')))
SR=44100
INI=dict(f1=5.0,p1=15.6,q1=20.35,r1=24.0,n1=27.5,f2=35.3,r2=39.5,p2=44.5,n2=48.0,q2=52.0,f3=54.1,q3=60.2,n3=62.75,q4=64.6,r3=68.35,f4=70.45,p3a=76.0,p3b=78.0,f5=83.0,n4=86.7,r4=90.2,q5=94.5,p4=96.9,f6=124.9,r5=129.6,n5=132.4,p5=135.6,q6=139.0)
FOR=dict(p3b=2,q4=1,n3=3)
def norm(x,t=.115):
    e=np.convolve(x**2,np.ones(8820)/8820,'same');g=np.sqrt(e[e>e.max()*.08].mean());return x*t/g
def cp(n,x):p=D+'v/'+n+'.wav';sf.write(p,x,SR);return p
fr=[]
for k,q,*_ in L:
    v=[(i,R[f'{k}_{i}']) for i in range(5) if f'{k}_{i}' in R];m=max(x['s'] for _,x in v);md=np.median([x['d'] for _,x in v]);b=FOR.get(k);b=b if b is not None else max((y for y in v if y[1]['s']>=m-.013),key=lambda y:min(150,y[1]['f'][2]-y[1]['f'][0])-60*abs(y[1]['d']-md))[0]
    x,_=sf.read(S+f'tomas/{k}_{b}.wav');x=norm(x);fr.append([k,q,INI[k],round(len(x)/SR,3),cp(k,x)])
for a,b in zip(fr[:-1],fr[1:]):
    if a[2]+a[3]>b[2]-.12:print('AJUSTADO',a[0],a[2]+a[3],b[0],b[2])
# risas: varias tandas de la misma garganta, la primera mas alta y luego se va apagando
def tono(x,k):f=Fraction(1/k).limit_denominator(50);return resample_poly(x,f.numerator,f.denominator)
def risa(q,dur,sem,alto=1.):
    r=np.random.default_rng(sem);op=sorted([k for k in R if k.startswith('ris') and k.split('_')[1]==q and not k.startswith('ris5') and R[k]['d']>.65],key=lambda k:-R[k]['r'])[:8];o=np.zeros(int((dur+1.2)*SR));t=0;n=0
    while t<dur-.25:
        k=op[int(r.integers(len(op)))] if n else op[int(r.integers(3))];x,_=sf.read(S+f'tomas/{k}.wav');x=tono(norm(x),alto*r.uniform(1.10,1.20)*(1-.05*min(n,3)));g=(1.05-.62*(t/dur)**1.2)*r.uniform(.9,1.05);x=x*g;a=int(t*SR);x=x[:len(o)-a];m=min(len(x),int(.05*SR));x[:m]*=np.linspace(0,1,m);o[a:a+len(x)]+=x;t+=len(x)/SR-.07+r.uniform(0,.10)+(.16 if n%2 else 0);n+=1
    e=np.where(abs(o)>.004)[0][-1];return o[:min(len(o),e+800)]
RI=[('nacho',10.25,2.6,.8),('joaquin',10.05,3.0,1.),('joserra',10.4,2.3,.85),('jose',10.2,2.9,.9),('fran',10.7,1.8,.6),
('nacho',23.45,.9,.5),('fran',26.85,1.0,.55),('jose',30.9,3.2,.9),('joaquin',30.75,3.5,1.),('joserra',31.1,2.8,.9),('fran',30.8,3.2,.95),('nacho',31.6,2.0,.6),
('joaquin',38.95,.9,.5),('nacho',38.8,.8,.5),('jose',42.7,1.5,.8),('joaquin',42.75,1.6,.9),('nacho',42.9,1.3,.6),('joserra',50.9,.95,.6),('fran',51.1,.8,.5),
('fran',56.2,2.9,.9),('jose',55.95,3.3,1.),('joserra',55.9,3.3,1.),('nacho',56.0,3.0,.9),('joaquin',57.6,1.6,.55),
('joserra',63.9,.6,.4),('nacho',70.0,.9,.7),('joserra',72.3,3.2,1.),('fran',72.5,2.9,.9),('nacho',72.2,3.3,1.),('joaquin',73.3,2.0,.6),('jose',72.25,1.1,1.),
('joaquin',92.5,1.0,.45),('nacho',92.6,.9,.4),('fran',92.45,1.1,.45),
('joaquin',119.9,2.6,.8),('fran',120.2,2.2,.7),('jose',120.0,2.4,.8),('joserra',135.0,.7,.4),('joaquin',134.9,.8,.5),('fran',138.5,.7,.5),
('fran',141.9,3.4,1.),('jose',142.5,2.6,.8),('joserra',141.8,3.6,1.),('nacho',141.95,3.3,.95),('joaquin',142.3,2.8,.8)]
ri=[]
for i,(q,a,d,f) in enumerate(RI):x=risa(q,d,100+i,1.04 if f>.8 else 1.);ri.append([q,a,round(len(x)/SR,2),cp(f'risa{i}',x*(.45+.55*f)),f])
MN=118.;co=[]
for i in range(10):
    fs=[]
    for q in QUI:x,_=sf.read(S+f'tomas/c{i}_{q}_{max((0,1),key=lambda a:R[f"c{i}_{q}_{a}"]["s"]*2+min(1.2,R[f"c{i}_{q}_{a}"]["d"]))}.wav');fs.append(cp(f'c{i}_{q}',norm(x)))
    co.append([f'c{i}',QUI,MN-10+i,.6,fs])
co.append(['fel',QUI,MN+.05,1.7,[cp(f'fel_{q}',norm(sf.read(S+f'tomas/fel_{q}_0.wav')[0])) for q in QUI]])
json.dump(dict(frases=fr,risas=ri,coro=co,medianoche=MN,brindis=121.9,pie=120.55),open(D+'tiempos.json','w'),ensure_ascii=False,indent=0)
for k,q,a,d,_ in fr:print(f'{k:4}{q:8}{a:7.2f} -{a+d:7.2f}',end='  |')
