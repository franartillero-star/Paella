"""Efectos y ambientes 2.0 a 44,1 kHz en estereo. Golpes, pisadas y animales por sintesis fisica sencilla (modos, ruido filtrado, formantes); sintonias con la orquesta. uso: efectos.py [nombres...]
Cada efecto puede llevar variantes (nombre, nombre_2, nombre_3): el juego las baraja. Los ambientes amb_* y lluvia son bucles perfectos (ruido periodico)."""
import os,sys,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from orquesta import *
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/audio');R=np.random.default_rng(1);U=lambda a,b:R.uniform(a,b)
T=lambda d:np.arange(int(d*SR))/SR
def st(x,p=0.):
    if x.ndim==2:return x
    a=(p+1)*np.pi/4;return np.stack([x*np.cos(a),x*np.sin(a)],1)*1.2
def mix(*a):
    a=[st(x) for x in a];o=np.zeros((max(map(len,a)),2))
    for x in a:o[:len(x)]+=x
    return o
def at(x,t):x=st(x);return np.vstack([np.zeros((int(t*SR),2)),x])
def nz(d):return R.standard_normal((int(d*SR),2))
def E(d,k,a=.0015):t=T(d);return (1-np.exp(-t/a))*np.exp(-t*k)
def e2(d,*p):return np.interp(T(d)/d,[x for x,_ in p],[y for _,y in p]) # envolvente por puntos
def V(e,x):return x*e[:len(x),None] if x.ndim==2 else x*e[:len(x)]
def tono_(d,a,b=None,k=1.,arm=(1,)):f=a*((b or a)/a)**((T(d)/d)**k);ph=PI2*np.cumsum(f)/SR;return sum(q*np.sin(ph*(i+1)) for i,q in enumerate(arm))
def modos(d,F,k,br=.6,j=.02): # cuerpo que suena al golpearlo: frecuencias, caida y brillo
    o=np.zeros((int(d*SR),2));t=T(d)
    for i,f in enumerate(F):f*=1+U(-j,j);o+=st(np.sin(PI2*f*t+U(0,6))*np.exp(-t*k*(1+.35*i))*br**i,U(-.5,.5))
    return o*(np.minimum(1,t*3000))[:,None]
def silbo(d,f0,f1,f2,pico=.45,an=.55,pa=0.): # ruido con el centro que se mueve: un golpe al aire
    n=nz(d);t=T(d)/d;c=np.interp(t,[0,pico,1],[f0,f1,f2]);B=np.geomspace(160,13000,15);o=np.zeros_like(n)
    for i in range(14):m=np.sqrt(B[i]*B[i+1]);o+=bp(n,B[i],B[i+1])*np.exp(-(np.log(m/c)/an)**2)[:,None]*(m/2000)**-.25
    g=np.interp(t,[0,pico*.5,pico,1],[0,.35,1,0])**1.4;p=np.linspace(-pa,pa,len(t));o*=g[:,None];return o*np.stack([1-np.maximum(0,p),1+np.minimum(0,p)],1)
def ptum(d,a,b,k):return V(E(d,k),tono_(d,a,b,.35,(1,.25,.08)))
def cuarto(x,w=.12,s='cuarto',c=.35):x=np.vstack([st(x),np.zeros((int(c*SR),2))]);return x+rev(x,s)*w
def golpe(peso=1.,cr=1.,d=.3):
    x=mix(ptum(d,190*U(.93,1.07)/peso,48/peso**.4,15/peso)*1.1,V(E(d,42),bp(nz(d),500,2600))*.9*cr,V(E(d,95),hp(nz(d),2600))*.45*cr,modos(d,(310/peso,520/peso,840/peso),30,.6)*.25);return cuarto(np.tanh(x*2.1),.10)
def boom(d=1.3,p=1.):
    n=nz(d);x=mix(ptum(d,105*p,26,4.2)*1.8,V(E(d,3.6,.004),lp(n,260))*3.2,V(E(d,7),bp(n,260,1400))*1.3,V(E(d,16),hp(n,1400))*.9,*[at(V(E(.12,40),bp(nz(.12),900,6000))*U(.1,.4),U(.12,.8)) for _ in range(16)]);return cuarto(np.tanh(x*1.7),.30,'plaza',.8)
def voz(d,f0,F,bw=.12,til=1.,ron=0.,n=26): # garganta: armonicos con formantes que se mueven
    t=T(d);u=t/d;f=np.interp(u,*zip(*f0))*(1+ron*lp(R.standard_normal(len(t)),60)*6+.006*np.sin(PI2*6*t));ph=PI2*np.cumsum(f)/SR;o=np.zeros(len(t))
    for k in range(1,n):
        a=0
        for fr,g in F:c=np.interp(u,*zip(*fr));a=a+g*np.exp(-(np.log(k*f/c)/bw)**2/2)
        o+=np.sin(ph*k+k*k*.7)*(a+.015)*k**-(til*.5)*(k*f<15000)
    return o
def orq(partes,bpm=120,d=2.2,w=.30,s='teatro'): # sintonia: (banco,programa,peso,notas)
    o=0
    for ba,pg,g,N in partes:o=o+a_nivel(toca([(t,du,n,v) for t,du,n,v in N],ba,pg,bpm,d+.8,1 if ba>=17 and ba<128 else 0),-22+20*np.log10(g))
    return o+hp(rev(o,s),200)*w
def ar(N,dt,d=.5,v=92,t0=0.):return [(t0+i*dt,d,n,v+(i%2)*6) for i,n in enumerate(N)]
def acd(N,t,d,v=96):return [(t,d,n,v) for n in N]
M_=dict(madera=(210,370,610,980),piedra=(700,1250,2100,3300),metal=(523,1180,1930,2870,4110),cristal=(1870,2960,4420,6100,7900),barro=(480,910,1660,2700),chapa=(260,590,1010,1620,2500))
S={}
def f(n,cl='golpe',v=1):
    def w(g):S[n]=(g,cl,v);return g
    return w
# ------------------------------------------------------------------ combate
f('tajo1','aire',3)(lambda:silbo(.24,900,U(3600,4600),1200,.42,.5,.4));f('tajo2','aire',3)(lambda:silbo(.24,1100,U(4600,5600),1500,.38,.5,-.4));f('tajo3','aire',2)(lambda:mix(silbo(.34,500,3400,700,.4,.6,.6),V(E(.34,9,.05),tono_(.34,150,60))*.25))
f('giro','aire',2)(lambda:mix(silbo(.3,600,3000,900,.5,.55,.7),at(silbo(.3,700,3800,900,.5,.55,-.7),.2)));f('cargado','ui')(lambda:mix(orq([(0,9,1,ar((76,83,88),.06,.6)),(0,8,.6,ar((76,83,88),.06,.6))],60,.8),silbo(.5,800,6000,9000,.8,.4)*.25))
f('alza','aire')(lambda:mix(silbo(.3,300,1700,2600,.6,.6),V(E(.25,10),modos(.25,M_['metal'],14)*.3)));f('mazazo','boom',2)(lambda:mix(boom(.9,1.2),golpe(1.7,1.2,.5)));f('embiste','golpe',2)(lambda:mix(silbo(.34,200,900,300,.4,.8),V(E(.34,8,.02),lp(nz(.34),300))*2));f('escudo','metal')(lambda:cuarto(mix(modos(.6,M_['metal'],8,.7)*.6,golpe(.8,.7,.2)*.8),.15))
f('esprint','aire')(lambda:mix(silbo(.42,700,5200,1200,.35,.7,.6),V(e2(.4,(0,0),(.2,1),(1,0)),tono_(.4,180,620,1,(1,.4,.2)))*.12));f('esquiva','aire',3)(lambda:mix(silbo(.26,500,2300,700,.45,.7,.5),V(E(.1,40),bp(nz(.1),200,900))*.5));f('salto','aire',2)(lambda:mix(silbo(.2,350,1300,900,.5,.7)*.8,V(E(.09,60),bp(nz(.09),150,900))*.9))
f('levanta','aire')(lambda:mix(silbo(.24,250,900,500,.5,.7),V(E(.14,30),modos(.14,M_['madera'],28)*.5)));f('lanza','aire',2)(lambda:silbo(.3,400,2100,600,.35,.6,.5))
f('golpe1','golpe',3)(lambda:golpe(U(.8,.95),1.));f('golpe2','golpe',3)(lambda:golpe(U(1.05,1.2),1.15));f('golpe3','golpe',2)(lambda:mix(golpe(1.55,1.3,.45),at(V(E(.3,14),bp(nz(.3),300,1800))*.35,.02)))
f('contra','metal')(lambda:cuarto(mix(modos(1.1,(1320,1980,2650,3960,5300),4.5,.7),golpe(1.2,1.1)*.9),.3,'plaza',.6));f('para','metal',2)(lambda:cuarto(mix(modos(.45,[x*U(1.7,2.1) for x in M_['metal']],13,.75)*.7,golpe(.7,.9,.14)*.6),.12))
f('dolor','golpe',2)(lambda:mix(golpe(1.,.9,.25),V(E(.3,9),tono_(.3,300,95,.7,(1,.6,.4,.25)))*.35));f('cae_h','sint')(lambda:orq([(17,70,1,[(0,.5,57,90),(.5,.5,55,88),(1,.5,53,84),(1.5,1.6,50,90)]),(50,45,.7,[(0,.4,45,96),(1.5,1,38,100)])],150,1.8))
f('muere','golpe',3)(lambda:mix(golpe(.9,.8,.2)*.6,at(silbo(.45,1800,900,300,.12,.7),.02),*[at(V(E(.09,45),bp(nz(.09),1800,7000))*.25,U(.02,.3)) for _ in range(7)],V(E(.4,8),tono_(.4,330,70,.6,(1,.5,.3)))*.3));S['mata']=(S['muere'][0],'golpe',2)
f('boom','boom',2)(boom);f('canon','boom',2)(lambda:mix(boom(1.1,1.35),V(E(.08,60),hp(nz(.08),900))*1.2))
f('rayo','boom',2)(lambda:cuarto(np.tanh(mix(V(E(.6,6)*np.repeat(R.random(int(.6*SR)//110+1)>.45,110)[:int(.6*SR)],hp(nz(.6),1100))*1.4,ptum(.6,240,40,8))*1.5),.3,'plaza',.7));f('chispazo','aire',2)(lambda:V(E(.24,11)*np.repeat(R.random(int(.24*SR)//70+1)>.5,70)[:int(.24*SR)],hp(nz(.24),1900)))
f('fuego','aire',2)(lambda:mix(silbo(.6,250,900,400,.25,.9),*[at(V(E(.03,160),hp(nz(.03),1500))*U(.2,.6),U(.03,.45)) for _ in range(9)]));f('hielo','metal',2)(lambda:cuarto(mix(modos(.7,[x*U(1.,1.25) for x in M_['cristal']],9,.8),*[at(modos(.2,[x*U(.9,1.6) for x in M_['cristal'][:3]],24)*.35,U(.02,.22)) for _ in range(6)]),.25))
f('viento','aire')(lambda:mix(silbo(1.1,300,1500,500,.4,.5,.8),silbo(1.1,900,3200,1100,.5,.35,-.6)*.4));f('sombra','aire')(lambda:cuarto(mix(silbo(.6,900,260,140,.3,.7),V(e2(.6,(0,0),(.3,1),(1,0)),tono_(.6,120,62,1,(1,.7,.5,.35,.2)))*.35),.5,'catedral',.8))
f('magia','sint')(lambda:mix(orq([(0,9,.8,ar((74,79,83,86,91),.045,.8)),(0,46,1,ar((62,67,74,79,83),.045,.9))],60,1.2,.5,'catedral'),silbo(.6,1500,7000,9000,.6,.4)*.12));f('invoca','sint')(lambda:orq([(17,52,1,acd((45,51,57,60),0,1.,92)),(0,47,.8,[(0,.5,38,96),(.35,.5,38,80)]),(40,44,.7,acd((45,51),0,1.1,96))],60,1.5,.55,'catedral'))
f('puas','aire',2)(lambda:mix(*[at(silbo(.12,2500,7000,4000,.3,.4)*.8,i*.03) for i in range(4)]));f('escupe','aire',2)(lambda:mix(V(E(.2,16),tono_(.2,420,130,.6,(1,.5,.3)))*.5,V(E(.18,20),bp(nz(.18),500,3500)),*[at(V(E(.05,60),tono_(.05,U(500,900),U(1000,1600)))*.3,U(.01,.12)) for _ in range(4)]))
f('raiz','golpe',2)(lambda:mix(V(e2(.5,(0,0),(.1,1),(1,0)),lp(nz(.5),500))*2.4,*[at(V(E(.05,80),modos(.05,[x*U(.8,2.2) for x in M_['madera']],60))*U(.4,1),U(0,.35)) for _ in range(14)]));f('ruge','voz',3)(lambda:cuarto(np.tanh(mix(voz(1.,((0,U(80,95)),(.25,U(120,140)),(1,60)),((((0,420),(.3,760),(1,380)),1),(((0,1000),(.3,1300),(1,850)),.6),(((0,2500),(1,2300)),.25)),.22,.5,.12),V(e2(1.,(0,.2),(.3,1),(1,0)),bp(nz(1.),300,2600))*.35)*e2(1.,(0,0),(.08,1),(.6,.85),(1,0))[:,None]*1.6),.2,'plaza',.5))
f('alerta','ui')(lambda:orq([(20,45,1,[(0,.2,69,104),(.14,.3,76,112)]),(0,56,.5,[(0,.12,69,70),(.14,.3,76,82)])],60,.6,.2));f('alarma','ui')(lambda:mix(*[at(V(e2(.17,(0,0),(.1,1),(.8,.9),(1,0)),bp(tono_(.17,(880,660)[i%2],None,1,(1,.6,.45,.3,.2)),400,4200))*.6,i*.18) for i in range(4)]))
f('apagon','ui')(lambda:mix(V(E(1.,2.6,.01),tono_(1.,300,28,.8,(1,.7,.5,.35,.2)))*.7,V(E(.06,70),bp(nz(.06),900,5000))));f('invisible','aire')(lambda:silbo(.4,2000,5000,9000,.5,.4))
# ------------------------------------------------------------------ mundo
f('chapuzon','agua',2)(lambda:cuarto(mix(V(E(.9,5,.02),bp(nz(.9),300,5200)),ptum(.3,160,50,12)*.8,*[at(V(E(.07,34),tono_(.07,U(350,800),U(900,1900)))*U(.1,.4),U(.08,.75)) for _ in range(18)]),.15,'plaza'));f('agua','agua',4)(lambda:mix(V(E(.2,20,.004),bp(nz(.2),500,4200))*.7,*[at(V(E(.06,40),tono_(.06,U(400,700),U(800,1500)))*U(.2,.5),U(0,.1)) for _ in range(4)]))
f('desagua','agua')(lambda:mix(V(e2(2.4,(0,0),(.2,1),(.8,.8),(1,0)),bp(nz(2.4),120,1500))*1.2,*[at(V(E(.09,28),tono_(.09,U(220,600),U(600,1400)))*U(.15,.45),U(.1,2.2)) for _ in range(44)]))
f('caida','aire')(lambda:mix(silbo(1.,2600,900,250,.15,.6),V(e2(1.,(0,0),(.1,.6),(1,0)),tono_(1.,760,95,.9,(1,.3)))*.45));f('cae','golpe',2)(lambda:mix(golpe(1.15,.5,.2),V(E(.14,34),bp(nz(.14),250,1400))*.6))
f('piedra','golpe',3)(lambda:cuarto(mix(modos(.22,[x*U(.55,.8) for x in M_['piedra']],38,.7),V(E(.12,60),bp(nz(.12),700,5000))*.6,ptum(.16,170,80,26)*.6),.12));f('arrastra','golpe',2)(lambda:V(e2(.42,(0,0),(.15,1),(.8,.8),(1,0))*(1+.5*np.sin(PI2*U(17,22)*T(.42))),bp(nz(.42),110,1500))+modos(.42,M_['piedra'],12)*.05)
f('rompe','golpe',3)(lambda:cuarto(mix(golpe(1.25,1.1,.3),*[at(modos(.2,[x*U(.7,1.7) for x in M_['madera']],26)*U(.3,.8),U(0,.28)) for _ in range(10)],*[at(V(E(.03,140),hp(nz(.03),2200))*U(.2,.5),U(.02,.35)) for _ in range(9)]),.12));f('olla','golpe',3)(lambda:cuarto(mix(golpe(.8,.9,.14)*.6,*[at(modos(.24,[x*U(.8,2.1) for x in M_['barro']],22,.75)*U(.4,.9),U(0,.22)) for _ in range(12)]),.12))
f('puerta','golpe')(lambda:cuarto(mix(V(e2(.4,(0,0),(.2,.7),(1,0)),tono_(.4,240,330,1,(1,.8,.6,.5,.4,.3))*(1+np.sign(np.sin(PI2*38*T(.4)))))*.10,at(golpe(1.35,.6,.3),.34),at(modos(.35,M_['madera'],16)*.6,.34)),.25,'cuarto'));f('cerrojo','metal')(lambda:cuarto(mix(modos(.16,M_['chapa'],34)*.7,at(modos(.2,M_['chapa'],26)*.8,.12),at(mix(golpe(1.2,.7,.25),modos(.5,M_['metal'],10)*.4),.26)),.2))
f('cofre','sint')(lambda:mix(cuarto(mix(golpe(1.1,.5,.25),modos(.3,M_['madera'],18)*.6),.2)*.8,at(orq([(0,46,1,ar((62,67,71,74,79),.06,.9)),(21,48,.5,acd((62,67,71),0,.7,80))],60,1.1),.12)));f('clic','ui',2)(lambda:mix(modos(.07,[x*U(1.4,1.6) for x in M_['madera']],60,.7),at(modos(.05,M_['chapa'],80)*.4,.02)));f('tac','ui',3)(lambda:modos(.08,[x*U(1.9,2.4) for x in M_['madera']],55,.65))
f('tin','metal',2)(lambda:cuarto(modos(.7,[x*U(.98,1.04) for x in(1568,3140,4890,6700)],8,.5),.2));f('cristal','metal')(lambda:cuarto(modos(1.6,(1976,2637,3951,5920,7900),3.2,.62,.004),.35,'catedral',1.));f('engancha','metal')(lambda:mix(modos(.3,M_['chapa'],20)*.7,golpe(.7,1.,.1)*.6));f('fiu','aire')(lambda:silbo(.34,2600,4800,1500,.3,.35,.8));f('refleja','metal')(lambda:cuarto(mix(modos(.7,(1760,2640,3520,5280),7,.7),silbo(.3,2000,7000,9000,.3,.4)*.4),.3))
f('bote','golpe',2)(lambda:mix(V(E(.18,16),tono_(.18,240,120,.5,(1,.3)))*.8,V(E(.04,90),bp(nz(.04),400,2000))*.5));f('goma','aire')(lambda:mix(V(E(.22,13),tono_(.22,240,760,.6,(1,.4,.2)))*.6,silbo(.2,1200,4200,2000,.3,.5)*.7));f('mecha','aire')(lambda:V(e2(.5,(0,0),(.05,1),(1,.4))*np.repeat(R.random(int(.5*SR)//200+1)*.75+.25,200)[:int(.5*SR)],hp(nz(.5),2600)))
f('pinchos','metal',2)(lambda:mix(silbo(.16,2000,7500,5000,.3,.4),modos(.22,[x*2 for x in M_['metal']],22)*.5));f('cana','aire')(lambda:mix(silbo(.32,800,4200,1200,.4,.5,.6),at(V(e2(.35,(0,0),(.1,1),(1,0)),hp(nz(.35),3200))*(np.sin(PI2*34*T(.35))>0)[:,None]*.25,.22)))
f('tiempo','ui')(lambda:mix(*[at(modos(.09,[x*(2.2 if i%2 else 1.8) for x in M_['madera']],50)*(1-.12*i),i*.15) for i in range(6)],silbo(1.,3500,900,300,.2,.5)*.35));f('come','aire',2)(lambda:mix(*[at(V(E(.09,38),bp(nz(.09),500,4200))*U(.6,1),i*U(.13,.16)) for i in range(3)]));f('bus','voz')(lambda:mix(V(e2(1.8,(0,0),(.4,1),(1,0)),lp(tono_(1.8,48,70,1,(1,.9,.8,.6,.5,.4,.3))+R.standard_normal(int(1.8*SR))*.5,520))*.8,at(V(E(.7,4,.02),hp(nz(.7),2400))*.35,1.1)))
def bocina(F,L):return cuarto(mix(*[at(V(e2(d,(0,0),(.04,1),(.92,.95),(1,0)),bp(sum(tono_(d,q,None,1,(1,.8,.7,.55,.45,.3,.25)) for q in F),280,3400))*.4,t) for t,d in L]),.18,'plaza',.5)
f('bocina','voz')(lambda:bocina((392,494),((0,.13),(.2,.45))));f('claxon','voz',3)(lambda:bocina([(415,523),(350,440),(466,587)][int(R.integers(3))],[((0,.12),(.18,.12)),((0,.34),),((0,.1),(.16,.32))][int(R.integers(3))]))
f('aletea','aire',2)(lambda:mix(*[at(V(E(.07,40,.008),bp(nz(.07),250,2600))*U(.5,1.)*(1-i*.06),i*U(.058,.07)) for i in range(11)]))
def gav():return mix(*[at(voz(.30-.02*i,((0,720),(.18,1500-40*i),(.5,1250),(1,820)),((((0,1500),(1,1400)),1),(((0,2900),(1,2600)),.7),(((0,4300),(1,4000)),.35)),.25,.4,.05,9)*e2(.30-.02*i,(0,0),(.12,1),(.7,.8),(1,0)),i*.36) for i in range(int(R.integers(2,5)))])
f('gaviota','voz',3)(lambda:cuarto(gav(),.25,'plaza',.7));f('miau','voz',2)(lambda:cuarto(voz(.62,((0,430),(.3,U(640,740)),(1,390)),((((0,320),(.35,950),(1,420)),1),(((0,2400),(.35,1700),(1,850)),.6),(((0,3400),(1,3000)),.3)),.2,.6,.01,20)*e2(.62,(0,0),(.15,.8),(.45,1),(1,0)),.12))
def lad(f=1.):return np.tanh(mix(voz(.17,((0,260*f),(.25,390*f),(1,170*f)),((((0,620),(.3,900),(1,500)),1),(((0,1300),(1,1200)),.7),(((0,2700),(1,2500)),.35)),.22,.4,.06,22),V(E(.17,16),bp(nz(.17),500,3000))*.18)*e2(.17,(0,0),(.12,1),(.5,.7),(1,0))[:,None]*1.8)
f('guau','voz',2)(lambda:(lambda q:cuarto(mix(lad(q),at(lad(q*1.03),.27)),.18,'plaza',.4))(U(.85,1.2)))
# ------------------------------------------------------------------ pisadas
def pisa(lo,hi,k,g=1.,mo=None,kk=40,gr=0):
    x=mix(V(E(.12,k,.003),bp(nz(.12),lo,hi))*g,at(V(E(.09,k*1.3,.004),bp(nz(.09),lo*1.2,hi))*g*.5,.035),ptum(.08,120,60,48)*.35)
    if mo:x=mix(x,modos(.12,[q*U(.9,1.1) for q in M_[mo]],kk,.6)*.5)
    for _ in range(gr):x=mix(x,at(V(E(.02,240),hp(nz(.02),1800))*U(.1,.4),U(0,.08)))
    return x
f('paso_arena','paso',4)(lambda:pisa(500,3600,34,1.,None,0,5));f('paso_tierra','paso',4)(lambda:pisa(260,2000,44,1.,None,0,5));f('paso_hierba','paso',4)(lambda:mix(pisa(900,5200,30,.7),V(E(.12,22,.02),hp(nz(.12),3000))*.3));f('paso_madera','paso',4)(lambda:pisa(200,1500,60,.6,'madera',34));f('paso_piedra','paso',4)(lambda:cuarto(pisa(500,3200,70,.7,'piedra',80),.2,'cuarto',.25));f('paso_losa','paso',4)(lambda:pisa(420,3000,72,.8,'piedra',95));f('paso_asfalto','paso',4)(lambda:pisa(300,2400,64,1.));f('paso_charco','paso',4)(lambda:mix(pisa(400,4000,30,.8),V(E(.05,40),tono_(.05,U(450,700),U(900,1500)))*.35))
S['paso']=S['paso_losa']
# ------------------------------------------------------------------ interfaz y sintonias
f('menu','ui',2)(lambda:orq([(20,45,1,[(0,.2,74,84)]),(0,12,.5,[(0,.2,74,70)])],60,.3,.1));f('abre','ui')(lambda:orq([(20,45,1,ar((67,74,79),.05,.2)),(0,46,.7,ar((67,74,79),.05,.4))],60,.5,.18));f('cierra','ui')(lambda:orq([(20,45,1,ar((79,74,67),.05,.2)),(0,46,.7,ar((79,74,67),.05,.3))],60,.4,.15))
f('texto','ui',3)(lambda:modos(.04,[x*U(1.5,1.9) for x in M_['madera']],95,.5));f('no','ui')(lambda:orq([(50,45,1,[(0,.15,45,100),(.13,.2,42,104)]),(0,70,.7,[(0,.1,45,90),(.13,.2,42,90)])],60,.45,.1))
f('coge','ui',2)(lambda:orq([(0,8,1,[(0,.2,79,92),(.05,.4,86,96)])],60,.5,.2));f('duro','ui',3)(lambda:cuarto(mix(modos(.4,(2093*U(.99,1.01),3520,5274,7040),12,.6),at(modos(.6,(2637*U(.99,1.01),4186,6270,8000),8,.6),.07)),.12));f('nervio','ui')(lambda:mix(orq([(0,11,1,ar((71,76,83),.05,.6)),(0,9,.5,ar((71,76,83),.05,.6))],60,.7,.3),silbo(.4,1500,6000,8000,.6,.4)*.1));f('compra','ui')(lambda:mix(S['duro'][0](),at(S['duro'][0](),.11),at(modos(.8,(1568,2350,3136,4700),6,.6)*.7,.24)))
f('roba','ui')(lambda:orq([(0,71,1,ar((79,76,73,70,67),.06,.1)),(20,45,.6,ar((79,76,73,70,67),.06,.1))],60,.5,.15));f('relevo','sint')(lambda:mix(silbo(.3,500,3200,1200,.5,.6,.7)*.7,orq([(0,46,1,ar((62,69,74,81),.04,.6,100)),(0,61,.45,acd((62,69,74),.1,.25,96))],60,.7,.25)))
f('secreto','sint')(lambda:orq([(0,8,1,ar((69,74,73,77,76,81,80,86),.085,.6,90)),(0,46,.9,ar((57,62,61,65,64,69,68,74),.085,.8,84)),(21,44,.45,acd((62,65),0,1.1,80))],60,1.6,.5,'catedral'));f('resuelto','sint')(lambda:orq([(0,46,1,ar((62,69,67,65,69,74),.1,.9)),(0,9,.5,ar((74,81,79,77,81,86),.1,.6)),(21,48,.6,acd((62,66,69),.6,.8,88)),(0,60,.5,acd((50,57),.6,.8,88))],60,1.7,.35))
f('tesoro','sint')(lambda:orq([(0,46,.7,ar((62,66,69,74,78,81,86),.075,.9)),(17,56,1,[(.52,.16,74,104),(.70,.16,74,96),(.88,1.3,78,112)]),(17,60,.8,[(.52,.3,66,96),(.88,1.3,69,100),(.88,1.3,74,96)]),(21,48,.8,acd((62,66,69,74),.88,1.3,100)),(0,47,.7,[(.52,.2,45,90),(.70,.2,45,96),(.88,1.,38,112)]),(0,9,.5,ar((86,90,93,98),.06,.7,90,.9)),(128,48,.35,[(.88,1.2,57,112)])],60,2.6))
f('mision','sint')(lambda:orq([(0,46,.8,ar((67,71,74,79),.08,.8)),(17,73,1,[(0,.15,74,96),(.16,.15,79,100),(.32,.6,83,104)]),(21,49,.6,acd((67,71,74),.3,.8,88))],60,1.3,.3));f('victoria_c','sint')(lambda:orq([(17,56,1,[(0,.13,62,104),(.15,.13,62,104),(.3,.13,62,104),(.45,.5,69,112),(.95,1.3,74,116)]),(17,60,.9,[(0,.13,57,100),(.15,.13,57,100),(.3,.13,57,100),(.45,.5,65,104),(.95,1.3,66,108)]),(17,57,.8,[(.45,.5,50,104),(.95,1.3,50,108)]),(21,48,.7,acd((62,66,69,78),.95,1.3,104)),(0,47,.8,[(0,.1,45,92),(.15,.1,45,92),(.3,.1,45,96),(.45,.3,45,104),(.95,1,38,116)]),(128,48,.4,[(.95,1.5,57,118)])],60,2.7,.35))
f('capitulo','sint')(lambda:orq([(0,116,.8,[(0,1,38,116),(.9,1,38,122)]),(40,49,.9,acd((38,45,50),0,2.4,96)),(17,60,1,[(.45,.4,57,88),(.9,1.6,62,104),(.9,1.6,53,92)]),(21,49,.8,acd((62,65,69),.9,1.6,96)),(17,52,.6,acd((50,57,62,65),.9,1.6,92)),(8,14,.5,[(.9,1.5,62,96)]),(128,48,.35,[(.9,2,57,106)])],60,3.2,.45,'catedral'))
f('descansa','sint')(lambda:orq([(0,10,1,ar((74,69,71,66,67,62),.2,.8,84)),(21,49,.5,acd((50,57,62),.0,2.,74)),(0,24,.6,ar((50,57,62,66,69,74),.2,.9,70))],60,2.4,.4));f('dimension','sint')(lambda:mix(silbo(1.4,300,3600,9000,.8,.6,.7)*.5,orq([(17,52,1,[(0,1.3,n,60+i*6) for i,n in enumerate((50,57,62,65))]),(0,46,.8,ar((62,69,68,65,69,65,64,60),.09,.8)),(0,8,.6,ar((86,80,81,77,81,77,76,72),.09,.6)),(21,44,.6,acd((74,77),.2,1.2,90))],60,2.,.7,'catedral')))
f('portal','sint')(lambda:mix(silbo(.7,300,2600,7000,.7,.5,.6)*.8,orq([(0,11,1,ar((62,67,72,77),.05,.8)),(17,52,.5,acd((62,67),0,.7,84))],60,1.,.6,'catedral')*.7))
# ------------------------------------------------------------------ ambientes: todo en circulo, sin costura
def pnz(d,lo,hi,col=0.):n=int(d*SR);F=np.fft.rfftfreq(n,1/SR);X=R.standard_normal((len(F),2))+1j*R.standard_normal((len(F),2));g=1/(1+(lo/np.maximum(F,1))**4)/(1+(F/hi)**4)*np.maximum(F,20.)**-col;x=np.fft.irfft(X*g[:,None],n,axis=0);return x/x.std()
def len_(d,K,p=1.):t=T(d)/d;x=sum(R.uniform(.4,1)*np.sin(PI2*(k*t+R.random())) for k in K);x=(x-x.min())/(x.max()-x.min());return x**p # onda lenta periodica
def pon(o,x,t,g=1.):
    x=st(x)*g;i=(int(t*SR)+np.arange(len(x)))%len(o);np.add.at(o,i,x)
def crev(x,s,w):i=sala(s);n=len(x);k=np.zeros((n,2));m=min(n,len(i));k[:m]=i[:m];return x+np.fft.irfft(np.fft.rfft(x,axis=0)*np.fft.rfft(k,axis=0),n,axis=0)*w
def amb(n):
    def w(g):S[n]=(g,'amb',1);return g
    return w
@amb('amb_mar')
def _():
    d=16.;o=pnz(d,60,420,.4)*(.25+.5*len_(d,(2,3)))[:,None]
    for k in range(4):
        c=np.zeros(int(d*SR));t=(T(d)-k*d/4-U(-.4,.4))%d;c=np.where(t<1.6,(t/1.6)**2.4,np.exp(-(t-1.6)/1.5));e=np.where(t<1.9,(t/1.9)**5,np.exp(-(t-1.9)/2.3));p=U(-.5,.5);o+=pnz(d,180,1900,.3)*(c*.8)[:,None]*np.array([1-p,1+p])+pnz(d,2200,9000)*(e*.32)[:,None]*np.array([1+p,1-p])
    return o
@amb('amb_ciudad')
def _():
    d=18.;o=pnz(d,45,240,.6)*(.45+.4*len_(d,(1,2,3)))[:,None]*.9+pnz(d,300,1300,.5)*(.10+.12*len_(d,(2,5)))[:,None]
    for k in range(5):t=U(0,d);x=pnz(6.,120,1100,.6)*(np.sin(np.pi*T(6.)/6.)**3)[:,None];p=np.linspace(-1,1,len(x))*R.choice([-1,1]);pon(o,x*np.stack([(1-p)/2,(1+p)/2],1),t,U(.25,.55))
    for k in range(26):pon(o,V(np.sin(np.pi*T(.22)/.22),voz(.22,((0,U(110,210)),(1,U(100,190))),((((0,U(400,700)),(1,U(350,700))),1),(((0,U(1000,1700)),(1,1200)),.4)),.2)),U(0,d),U(.01,.035))
    pon(o,bocina((392,494),((0,.18),)),U(0,d),.05);return crev(o,'plaza',.2)
@amb('amb_parque')
def _():
    d=18.;o=pnz(d,1500,7000,.2)*(.06+.12*len_(d,(2,3,5),1.6))[:,None]+pnz(d,60,300,.5)*.10
    for k in range(17):
        t=U(0,d);p=U(-.8,.8);b=U(2300,4300);g=U(.03,.12);es=int(R.integers(4))
        for i in range(int(R.integers(2,8))):
            du=U(.05,.13);x=tono_(du,b*U(.92,1.1),b*(U(1.15,1.4) if es%2 else U(.72,.9)),1,(1,.12));x=x*(1+.4*np.sin(PI2*U(30,60)*T(du)))*np.sin(np.pi*T(du)/du);pon(o,st(x,p),t+i*(du+U(.03,.07)),g)
    return crev(o,'plaza',.35)
@amb('amb_noche')
def _():
    d=16.;o=pnz(d,60,380,.5)*(.10+.12*len_(d,(1,2)))[:,None]
    for f0,p,r,g in((4250,-.6,2.0,.05),(4620,.5,2.5,.04),(3890,.1,1.5,.03),(5100,.85,3.0,.02)):
        t=T(d);c=(np.sin(PI2*round(r*d)/d*t+R.random()*6)>.1)*np.maximum(0,np.sin(PI2*round(31*d)/d*t));o+=st(np.sin(PI2*round(f0*d)/d*t)*lp(c.astype(float),300)*(.4+.6*len_(d,(1,3))),p)*g*4
    return o
@amb('amb_viento')
def _():
    d=16.;o=pnz(d,70,380,.5)*(.2+.5*len_(d,(1,3)))[:,None];B=np.geomspace(260,2600,9);c=300*(7.**len_(d,(1,2,4)));g=len_(d,(2,3,5),1.4)
    for i in range(8):m=np.sqrt(B[i]*B[i+1]);o+=pnz(d,B[i],B[i+1])*(np.exp(-(np.log(m/c)/.35)**2)*g)[:,None]*.55
    return o
@amb('amb_cueva')
def _():
    d=18.;o=pnz(d,35,150,.4)*(.18+.12*len_(d,(1,2)))[:,None]
    for k in range(13):f_=U(700,1900);pon(o,st(V(E(.09,42),tono_(.09,f_,f_*U(1.5,2.1),.6)),U(-.9,.9)),U(0,d),U(.06,.3))
    return crev(o,'catedral',.9)
@amb('amb_bar')
def _():
    d=16.;o=pnz(d,120,900,.6)*.12
    for k in range(120):q=U(100,240);du=U(.14,.3);pon(o,st(V(np.sin(np.pi*T(du)/du),voz(du,((0,q),(1,q*U(.8,1.15))),((((0,U(350,800)),(1,U(350,800))),1),(((0,U(900,2000)),(1,U(900,2000))),.45)),.2)),U(-.9,.9)),U(0,d),U(.02,.08))
    for k in range(9):pon(o,modos(.35,[x*U(.8,1.2) for x in M_['cristal'][:4]],14),U(0,d),U(.03,.09))
    return crev(o,'cuarto',.35)
@amb('lluvia')
def _():
    d=12.;o=pnz(d,900,9000,.35)*(.5+.12*len_(d,(2,5)))[:,None]+pnz(d,120,700,.5)*.22
    for k in range(700):du=.03;pon(o,st(V(E(du,U(110,220)),bp(R.standard_normal(int(du*SR)),U(800,2500),U(3500,9000))),U(-1,1)),U(0,d),U(.05,.45))
    for k in range(60):pon(o,st(V(E(.05,60),tono_(.05,U(600,1100),U(1200,2200))),U(-1,1)),U(0,d),U(.03,.12))
    return o
f('trueno','boom',2)(lambda:cuarto(np.tanh(mix(V(e2(3.4,(0,0),(.03,1),(.18,.45),(.3,.8),(.5,.35),(.65,.5),(1,0)),lp(nz(3.4),170))*6,V(e2(3.4,(0,0),(.02,1),(.1,.25),(.28,.4),(1,0)),bp(nz(3.4),170,900))*1.4,V(E(.5,9),hp(nz(.5),1200))*.6)),.35,'plaza',.8))
# escopeta de corchos: tapon, aire y culatazo; garbancera, motor de ciclomotor y frenazo
f('escopeta','boom',3)(lambda:cuarto(np.tanh(mix(V(E(.5,13,.0006),lp(nz(.5),900))*2.6,ptum(.34,U(190,215),46,11)*1.3,V(E(.05,90,.0004),bp(nz(.05),900,5200))*1.5,at(V(E(.10,48),tono_(.10,U(560,640),210,.5,(1,.4)))*.8,.004),at(V(E(.16,20),bp(nz(.16),300,1500))*.22,.16)*1.)*1.25),.22,'plaza',.6))
f('garbanzo','golpe',4)(lambda:mix(V(E(.09,46,.0005),bp(nz(.09),500,2600))*1.1,V(E(.07,60),tono_(.07,U(420,520),170,.5,(1,.35)))*.9,at(V(E(.03,120),bp(nz(.03),2600,7000))*.25,.03)))
f('motor','golpe',3)(lambda:mix(V(E(.17,15,.003),lp(nz(.17),520))*1.5,V(E(.16,17,.002),tono_(.16,U(96,104),58,.6,(1,.7,.45,.3)))*.9,V(E(.05,60),bp(nz(.05),700,2200))*.22))
f('frena','aire',2)(lambda:mix(V(e2(.34,(0,0),(.1,1),(.6,.8),(1,0)),bp(nz(.34),900,3400))*.9,V(e2(.34,(0,0),(.15,.5),(.7,.4),(1,0)),tono_(.34,U(980,1100),820,1,(1,.4,.3)))*.22))
f('palma','golpe',2)(lambda:cuarto(mix(V(E(.09,70,.0004),bp(nz(.09),900,3800))*1.5,V(E(.10,48),bp(nz(.10),380,1100))*.9,at(V(E(.03,160),hp(nz(.03),3000))*.5,.004)),.28,'plaza',.5))
# la 7.0: la calle se rompe
f('vidrio','metal',3)(lambda:cuarto(mix(V(E(.10,55,.0004),hp(nz(.10),2400))*1.6,V(E(.5,11,.002),hp(nz(.5),4200))*.5,*[at(st(V(E(.34,U(13,26),.0005),sum(np.sin(PI2*U(2300,8200)*T(.34)+U(0,6))*U(.3,1) for _ in range(3))),U(-.8,.8))*U(.10,.34),abs(U(0,.52))*U(.1,1)) for _ in range(34)]),.16,'plaza',.5))
f('hierro','metal',3)(lambda:cuarto(mix(ptum(.5,U(120,140),52,9)*1.2,modos(1.5,(U(150,170),U(385,420),U(790,860),U(1320,1500),U(2200,2500),U(3300,3700)),3.4,.72)*.9,V(E(.05,80,.0004),bp(nz(.05),900,6000))*1.1,at(modos(.8,(U(210,240),U(520,600),U(1100,1300)),7,.7)*.5,.17)),.2,'plaza',.6))
f('chapa','metal',3)(lambda:cuarto(mix(ptum(.24,U(150,180),70,18),modos(.55,(U(230,290),U(470,560),U(830,980),U(1500,1800),U(2700,3000)),11,.8),V(E(.16,26,.0005),bp(nz(.16),600,4200))*.8),.14,'cuarto',.4))
f('tablas','golpe',3)(lambda:cuarto(mix(ptum(.2,U(170,200),70,20),*[at(mix(V(E(.09,U(45,70),.0004),bp(nz(.09),U(500,900),U(2600,4200))),modos(.12,(U(380,520),U(760,1000),U(1500,1900)),42,.7)*.7)*U(.3,1),abs(U(0,.26))) for _ in range(9)]),.14,'cuarto',.35))
f('alarmac','ui')(lambda:cuarto(mix(*[at(V(e2(.30,(0,0),(.04,1),(.92,.95),(1,0)),st(tono_(.30,f_,None,1,(1,.55,.4,.3,.2,.14)))),.34*i) for i,f_ in enumerate([880,660]*5)]),.12,'plaza',.5))
f('choque7','metal',2)(lambda:cuarto(mix(modos(1.5,(U(1180,1240),U(1960,2040),U(3050,3200),U(4700,4900),U(6900,7200)),4.2,.82,.01)*1.1,V(E(.03,120,.0003),hp(nz(.03),2800))*1.5,ptum(.22,220,70,20)*.9),.22,'plaza',.6))
f('tiempo7','aire')(lambda:mix(V(e2(.9,(0,0),(.05,1),(.5,.5),(1,0)),st(tono_(.9,420,58,.5,(1,.4,.2))))*.6,silbo(.9,2600,420,110,.12,.7)*.9))
f('tiempo7b','aire')(lambda:mix(V(e2(.35,(0,0),(.7,1),(1,0)),st(tono_(.35,90,520,1.6,(1,.4)))),silbo(.35,200,900,3400,.8,.7)*.8))
f('faro_luz','sint')(lambda:mix(V(e2(1.5,(0,0),(.25,1),(1.1,.7),(1.5,0)),st(tono_(1.5,92,146,.25,(1,.5,.35,.2,.12))))*.8,silbo(1.4,700,2600,300,.5,.6)*.45,V(E(.01,9)[:int(.5*SR)] if 0 else e2(.5,(0,0),(.01,1),(.5,0)),bp(nz(.5),900,5200))*.25))
f('claxon13','sint')(lambda:cuarto(mix(*[at(V(e2(.34 if i==0 else .95,(0,0),(.03,1),(.3 if i==0 else .8,.9),(.34 if i==0 else .95,0)),st(sum(tono_(.34 if i==0 else .95,q,q*.97,.5,(1,.7,.6,.45,.35,.25,.2,.12)) for q in(185,233,277))/3.)),i*.40) for i in(0,1)]),.16,'plaza',.5))
f('trepa','paso',3)(lambda:mix(modos(.22,(U(420,480),U(900,1000),U(1700,1900)),24,.7)*.8,V(E(.05,70),bp(nz(.05),500,2400))*.5))
# ------------------------------------------------------------------
NIV=dict(golpe=-14.,boom=-11.5,metal=-17.,aire=-20.,agua=-18.,voz=-18.,ui=-20.,sint=-16.5,paso=-20.,amb=-24.)
def sono(x): # sonoridad del instante mas fuerte (ventana de 100 ms)
    x=np.ascontiguousarray(np.vstack([x,np.zeros((SR//5,2))]),float);h=int(.02*SR);k=len(x)//h;q=np.zeros(k);_L=__import__('orquesta')._L;import orquesta as o;o._L.kw(o._p(x),o._l(len(x)),o._p(o._KS),o._l(h),o._p(q));return -.691+10*np.log10(np.convolve(q,np.ones(5),'same').max()/(5*h)+1e-12)
def hazlo(a):
    global R
    n,i=a;g,c,v=S[n];R=np.random.default_rng(sum(ord(z)*(j+3) for j,z in enumerate(n))*31+i*977);x=st(np.asarray(g(),float))
    if c=='amb':x=hp(np.vstack([x[-SR:],x]),35)[SR:];x*=10**((NIV[c]-lufs(x))/20)
    else:
        x=hp(x,38);m=np.abs(x).max(1);q=np.nonzero(m>m.max()*.0012)[0][-1]+1;x=x[:q];k=min(len(x)//4,int(.03*SR));x[-k:]*=np.linspace(1,0,k)[:,None];x*=10**((NIV[c]-sono(x))/20)
    p=np.abs(x).max()
    if p>.93:x=np.where(np.abs(x)>.6,np.sign(x)*(.6+.33*np.tanh((np.abs(x)-.6)/.33)),x)
    r=f'{O}/{n}{"" if i==0 else "_%d"%(i+1)}.ogg';guarda(r,x,1. if c=='amb' else 3.);return n,i,len(x)/SR,sono(x),np.abs(x).max(),os.path.getsize(r)
if __name__=='__main__':
    from multiprocessing import Pool
    N=sys.argv[1:] or list(S);L=[(n,i) for n in N for i in range(S[n][2])]
    with Pool(int(os.environ.get('PROC','2'))) as p:Z=p.map(hazlo,L,chunksize=4)
    print(len(N),'efectos',len(L),'ficheros %.1f MB'%(sum(z[5] for z in Z)/1e6));print('raros:',[(z[0],round(z[3],1),round(z[4],2)) for z in Z if abs(z[3]-NIV[S[z[0]][1]])>2.5 and S[z[0]][1]!='amb' or not np.isfinite(z[3])])
