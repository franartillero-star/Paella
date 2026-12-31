"""Lista de planos: inicio, camara(u,t)->(posicion, punto de mira, campo vertical), a quien enfoca, cuanto desenfoca."""
from actuacion import *
def ez(u):return u*u*(3-2*u)
def mano_(t,k=1.):return V(S(t*.9)+.6*S(t*1.7+1),S(t*1.1+2)+.5*S(t*2.1),0)*.13*k
def tra(p0,p1,m0,m1,f0,f1,s=ez,pu=1.):
    p0,p1,m0,m1=map(lambda x:V(*x),(p0,p1,m0,m1));return lambda u,t:(p0+(p1-p0)*s(u)+mano_(t,pu),m0+(m1-m0)*s(u)+mano_(t+3,pu*.8),f0+(f1-f0)*s(u))
def cab(q,t):p,w=lugar(q,t);d=POS[q][0][fi(t)][3];return p+V(S(w)*1.4,25.4+4.9*d,C(w)*1.4)
AQ=lambda alt,d:2*np.degrees(np.arctan(alt/2/d))
def me(q,lado=.3,alto=1.5,h=27.,d=46.,emp=.06,mira=(0,-4.2,0),giro=0.,quieto=None):
    """plano medio: h = cuantas unidades caben de alto (la cabeza mide 12)"""
    def f(u,t):
        t2=quieto if quieto is not None else t;c=cab(q,t2);w=POS[q][0][fi(t2)][2]+lado+giro*(ez(u)-.5);z=1-emp*ez(u);return c+V(S(w)*d*z,alto,C(w)*d*z)+mano_(t,.8),c+V(*mira)+mano_(t+2,.5),AQ(h,d)
    f.suj=(q,);return f
def dos(a,b,ang=0.,alto=2.,h=29.,d=54.,emp=.05,mira=(0,-4.6,0),giro=0.):
    def f(u,t):
        c=(cab(a,t)+cab(b,t))/2;d2=d*(1-emp*ez(u));w=ang+giro*(ez(u)-.5);return c+V(S(w)*d2,alto,C(w)*d2)+mano_(t,.8),c+V(*mira)+mano_(t+2,.5),AQ(h,d)
    f.suj=(a,b);return f
def orb(c,r0,r1,a0,a1,y0,y1,f0,f1,m=None,m1=None):
    c=V(*c);m=c if m is None else V(*m);m1=m if m1 is None else V(*m1);s=lambda u:.55*u+.45*ez(u);return lambda u,t:(c+V(S(a0+(a1-a0)*s(u))*(r0+(r1-r0)*s(u)),y0+(y1-y0)*s(u),C(a0+(a1-a0)*s(u))*(r0+(r1-r0)*s(u)))+mano_(t),m+(m1-m)*s(u)+mano_(t+2,.6),f0+(f1-f0)*s(u))
def persigue(u,t): # la camara corre de espaldas delante de los dos
    z=POS['pepe'][0][fi(t)][1]*.6+POS['olivero'][0][fi(t)][1]*.4;return V(3.*S(t*5),17+.5*S(t*17),z+56)+V(0,.35*S(t*31),0),V(.6*S(t*5),22.,z),43.
def pasan(u,t): # a ras de suelo, pegada a la pared
    z=POS['pepe'][0][fi(t)][1];z2=np.clip(z,-190,40);return V(22.5,13+.3*S(t*37),-28),V(-1,21,z2*.80-28*.20+.4*S(t*29)),58.
D=lambda k,f:A0[k]+f*(Z0[k]-A0[k])
L_=[
(0,tra((-122,92,110),(50,37,30),(-52,86,-460),(58,37,-70),37,46,lambda u:ez(u)**1.25),V(58,40,-66),.0),
(S_PAS,tra((0,29,-62),(0,31,-206),(0,30,-190),(0,34,-262),42,44,lambda u:.35*u+.65*ez(u)),V(0,35,-262),.0),
(S_OFI,tra((-30,45,100),(-8,38,84),(0,24,-22),(0,25,-22),43,40),'matarin',.15),
(D('m1',.37),me('matarin',.16,1.5,27),'matarin',.8),
(D('m1',.645),dos('pozuelo','bustos',-.55,3.,30,50,mira=(0,-4.4,0)),'bustos',.5),
(D('m1',.765),me('pepe',.02,2.,27,mira=(-1.5,-4.6,0)),'pepe',.8),
(D('m1',.855),'pantalla','bernal',.35),
(T('b1',-.10),me('bernal',.05,3.,28,50,mira=(0.,-4.6,0)),'bernal',.8),
(T('m2',-.12),me('matarin',-.30,1.2,27,giro=.05),'matarin',.85),
(T('b2',-.05),me('bernal',.22,2.6,29,52,mira=(0.,-4.6,0)),'bernal',.7),
(T('m3',-.08),me('matarin',-.26,1.,25,emp=.08),'matarin',.9),
(D('m3',.72),me('bernal',.12,2.,26,48,emp=.10,mira=(0,-4.0,0)),'bernal',.9),
(E('b3',.22),tra((14,42,86),(10,40,80),(-4,24,-20),(-4,24,-20),41,40),'matarin',.15),
(S2,'papel','papel',.9),
(S2+.98,me('riano',-.18,.6,28,50,emp=.08,mira=(0,-4.4,0)),'riano',.85),
(T('s1',-.05),dos('riano','sergio',-.16,4.,33,62,mira=(0,-5.4,0)),'sergio',.45),
(D('r2',.18),me('riano',.42,2.4,28,50,mira=(0,-4.4,0)),'riano',.85),
(D('r2',.62),dos('riano','sergio',.06,4.,32,60,mira=(0,-5.,0),emp=.08),'riano',.5),
(D('r3',.40),me('riano',.52,2.2,27,50,emp=.08,mira=(0,-4.,0)),'riano',.85),
(T('s3',-.10),me('sergio',.42,1.2,27),'sergio',.85),
(T('r4',-.05),me('riano',.06,.6,28,50,mira=(.6,-4.2,0)),'riano',.8),
(T('m4',-.45),tra((30,34,34),(31,33,30),(32,24,-29),(32,24,-29),33,32),'matarin',.35),
(D('r5',.40),me('riano',-.12,2.2,31,54,emp=.08,mira=(-1,-4.4,0)),'riano',.6),
(E('r5',.10),tra((31,34,34),(31,33,32),(32,24,-29),(32,24,-29),33,33),'riano',.35),
(S3,dos('olivero','pepe',.0,2.,33,56,mira=(0,-3.2,0)),'olivero',.35),
(T('p1',-.06),me('pepe',.45,1.4,27,mira=(-1,-4.2,0)),'pepe',.85),
(R0,tra((0,8,-152),(0,10,-158),(0,21,-200),(0,20,-200),42,40),'pepe',.35),
(RS,persigue,'pepe',.35),
(RS+1.02,pasan,V(0,20,-46),.3),
(fr_(RP-.52),tra((-2,27,68),(2,25,67),(0,25,-20),(1,25,10),44,42),V(0,24,14),.2),
(fr_(RP+.55),me('olivero',-.10,-1.,31,34,mira=(3,-6.,0),quieto=RJ+.3),V(-7,22,31),.4),
(T('p2',-.12),dos('olivero','pepe',.03,1.,31,34,mira=(0,-4.4,0)),'pepe',.5),
(T('o2',-.06),me('olivero',-.08,1.,27,34,mira=(0,-4.2,0)),'olivero',.85),
(T('p3',-.06),me('pepe',.08,1.,27,34,mira=(0,-4.2,0)),'pepe',.85),
(T('b4',-.08),me('bernal',.42,.8,30,38,mira=(-2,-4.8,0),emp=.06),'bernal',.7),
(T('m5',-.06),dos('matarin','bernal',.05,1.2,30,39,emp=.10,mira=(0,-4.6,0)),'matarin',.85),
(E('m5',.12),tra((0,31,69),(0,32,69),(0,24.5,20),(0,24.5,20),46,46),V(0,26,18),.15),
(S4,me('pozuelo',-.45,1.,28,48,mira=(3,-3.6,0)),'pozuelo',.8),
(T('e1',-.06),dos('pozuelo','eli',-.05,1.5,29,50,mira=(1,-4.4,0)),'eli',.6),
(T('r6',-.08),me('riano',-.12,2.6,28,50),'riano',.85),
(E('r6',.05),me('riano',-.02,2.,26,50,emp=.12,mira=(0,-4.,0)),'riano',.85),
(S4B,tra((0,30,-10),(0,33,-12),(0,25,-62),(0,25.5,-62),40,39),('eli','matarin',T('m6',.05),.35),1.),
(T('c1',-.08),me('bustos',-.40,1.4,31,48,mira=(8.,-4.8,0)),'bustos',.6),
(T('i1',-.05),me('isaac',.40,1.2,31,48,mira=(-7.5,-4.8,0)),'isaac',.7),
(E('i1',.0),tra((-10,31,-106),(-6,31,-104),(0,24.5,-62),(0,24.5,-62),46,45),'eli',.25),
(S5,dos('pozuelo','bustos',-.25,5.,31,54,mira=(0,-6.4,0)),'bustos',.5),
(fr_(S5+.60),me('riano',-.20,4.,33,54,mira=(6,-6.2,0)),'riano',.45),
(fr_(S5+1.20),tra((-12,29,24),(2,28,22),(-28,23,-39),(-14,23,-37),37,37,lambda u:u),'pepe',.35),
(T('a1',-.12),me('maria',-.22,1.8,28,48,emp=.12,mira=(0,-4.4,0)),'maria',.8),
(T('x1',-.05),me('olivero',-.70,.2,28,44),'olivero',.7),
(T('x2',-.02),me('pozuelo',.10,1.,27,44),'pozuelo',.7),
(T('x3',.0),me('eli',.25,1.,27,44),'eli',.7),
(T('i2',-.22),me('isaac',.10,2.,33,54,mira=(0,-5.4,0),emp=.07),'isaac',.55),
(T('c2',-.05),me('bustos',.22,1.2,27,46),'bustos',.8),
(E('c2',.20),me('isaac',.0,.8,27,50,emp=.14,mira=(0,-4.,0)),'isaac',.85),
(T('b5',-.10),me('bernal',.10,2.6,30,52,mira=(0,-4.8,0)),'bernal',.7),
(T('m7',-.05),me('matarin',-.14,1.6,28,48),'matarin',.7),
(T('r8',-.18),me('riano',.10,.4,34,56,mira=(0,-2.4,0),quieto=T('r8',.4)),'riano',.7),
(DA,tra((8,30,112),(2,31,110),(4,24,0),(0,24,0),42,42),'pepe',.2),
(fr_(DA+1.32),me('matarin',.05,1.2,28,50,emp=.08),'matarin',.7),
(S6,tra((-58,66,92),(-6,40,108),(-6,30,-10),(0,25,-6),42,42),'matarin',.10),
(D('m8',.10),me('matarin',.12,1.4,28,50,emp=.07),'matarin',.6),
(D('m8',.37),dos('olivero','pepe',.10,1.6,28,50),'pepe',.7),
(D('m8',.56),dos('riano','sergio',-.62,1.6,32,54),'riano',.6),
(D('m8',.74),me('matarin',-.14,1.2,27,50,emp=.05),'matarin',.65),
(T('a3',-.08),me('maria',-.52,1.2,27,46),'maria',.8),
(T('s4',-.05),dos('riano','sergio',-.70,1.4,30,52),'sergio',.6),
(T('m9',-.12),me('matarin',.10,1.,26,50,emp=.10),'matarin',.75),
(E('m9',-.45),tra((-42,31,42),(-10,31,44),(-32,25,-14),(-15,25,-15),32,32,lambda u:u),'pozuelo',.6),
(T('o3',-.10),dos('olivero','pepe',.02,1.4,28,50),'olivero',.65),
(D('p4',.0)-.05,me('pepe',.10,1.2,27,46,mira=(-2.,-4.2,0)),'pepe',.75),
(T('r9',-.12),me('riano',.22,1.4,28,48,mira=(1.5,-4.4,0)),'riano',.7),
(T('f2',-.06),dos('pozuelo','eli',.06,1.4,28,50),'pozuelo',.65),
(T('b6',-.12),me('bernal',-.02,1.2,29,50,emp=.08),'bernal',.7),
(T('m10',-.06),dos('matarin','bernal',-.02,1.4,29,52),'matarin',.6),
(E('m10',.05),tra((10,38,104),(4,37,98),(0,25,-6),(0,25,-6),41,40),'matarin',.10),
(T('m11',-.30),me('matarin',.06,1.3,29,54,emp=.13),'matarin',.65),
(D('m11',.36),tra((-40,31,44),(-20,31,45),(-38,25,-14),(-20,25,-14),33,33,lambda u:u),'pozuelo',.55),
(D('m11',.50),dos('isaac','maria',.62,1.4,32,54,giro=-.10),'maria',.6),
(D('m11',.62),tra((18,31,46),(38,31,45),(18,25,-15),(36,25,-14),33,33,lambda u:u),'olivero',.55),
(D('m11',.80),dos('riano','sergio',-.68,1.4,31,54,giro=.10),'riano',.6),
(T('m12',-.12),tra((0,38,104),(0,33,66),(0,25,-6),(0,26,-12),42,36),'matarin',.25),
(D('m12',.58),me('matarin',-.05,1.,26,50,emp=.10),'matarin',.75),
(E('m12',.10),tra((-16,35,86),(-8,35,84),(0,25,-6),(0,25,-6),43,43),'matarin',.10),
(GR,orb((0,0,24),100,84,-.40,.36,50,45,42,44,(0,30,18),(0,32,16)),'matarin',.12),
(VU,tra((0,46,-24),(0,47,-108),(0,49,-260),(0,50,-260),44,36,lambda u:1-(1-u)**2.2),V(0,50,-250),.0),
]
P=[(L_[i][0],L_[i+1][0] if i+1<len(L_) else DUR+1,*L_[i][1:]) for i in range(len(L_))]
for a in P:assert a[1]>a[0]+.2,(P.index(a),a[:2],'plano sin tiempo')
def panta_cam(u,t): # por encima del hombro de Paco, su programa al 99 %
    x,z,w=POS['bernal'][0][fi(t)][:3];R_=np.array([[C(w),0,S(w)],[0,1,0],[-S(w),0,C(w)]]);b=V(x,0,z);return b+R_@V(-15.5+1.2*u,27,-8+2.*u)+mano_(t,.5),b+R_@V(-7.2,20.6,12.4)+mano_(t+2,.3),34.
def papel_cam(u,t): # detras del hombro de Antonio, para leer el oficio
    c=cab('riano',t);w=POS['riano'][0][fi(t)][2];f=V(S(w),0,C(w));l=V(C(w),0,-S(w));p=c+f*9.6+V(0,-8.4,0);n=V(0,.80,0)-f*.60;return p+n*(20-1.5*u)+l*.6+mano_(t,.5),p+mano_(t+2,.3),AQ(14.6,19.5)
def plano(t):
    for k,p in enumerate(P):
        if p[0]<=t<p[1]:return k,p
    return len(P)-1,P[-1]
def camara_t(t):
    k,p=plano(t);u=float(np.clip((t-p[0])/(min(p[1],DUR)-p[0]),0,1));return (papel_cam if p[2]=='papel' else panta_cam if p[2]=='pantalla' else p[2])(u,t)
_pc=os.environ.get('SOB','/tmp/claude-0/s/191856514490/scratchpad/sob/')
resuelve([camara_t(t)[0] for t in TT])

def tapan(k):
    """companeros que taparian al que manda en el plano k: se apartan durante todo el plano"""
    p=P[k];s_=getattr(p[2],'suj',None)
    o=set();b=min(p[1],DUR)
    for t in np.linspace(p[0]+.02,b-.05,9):
        pos,mi,fv=camara_t(t);o|={q for q in QUI if q not in (s_ or ()) and np.hypot(*(cab(q,t)-pos)[[0,2]])<15 and p[2]not in('papel','pantalla')}
        if not s_:continue
        f=mi-pos;f/=np.linalg.norm(f);r=np.cross(f,V(0,1,0));r/=np.linalg.norm(r);h=lambda q:(lambda d:(d@f,d@r))(cab(q,t)-pos);zs=[h(q) for q in s_]
        for q in QUI:
            if q in s_:continue
            z,x=h(q)
            if z<2:continue
            if any(z<zz-4 and abs(x/z-xx/zz)<(8.5 if q!='eli' else 9.5)/z+4.5/zz for zz,xx in zs) or z<30:o.add(q)
    return frozenset(o)
TAP=[tapan(k) for k in range(len(P))];FUERA={fr_(S5+1.20):{'olivero','matarin'},E('r6',.05):{'eli'}}
for k,p in enumerate(P):TAP[k]=TAP[k]|FUERA.get(p[0],set())
