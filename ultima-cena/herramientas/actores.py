"""Los cinco protagonistas de Quinto Sello, con sus fichas intactas, sentados a la mesa y con interpretacion: cara articulada, dedos, peso y pelo que se mueve."""
import sys,os;A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A+'/../../quinto-sello/tools')
import numpy as np
from figuras import *
from fichas import F
import retratos
PI=np.pi;S,C=np.sin,np.cos;QUI=['fran','jose','joserra','nacho','joaquin'];OB={q:i+1 for i,q in enumerate(QUI)}
class Esc2(Esc):
    """guarda dueno y marcas de cada volumen"""
    def __init__(s):super().__init__();s.ob=0;s.fl=0
    def _a(s,*a,**k):super()._a(*a,**k);s.L[-1]+=[float(s.ob),float(s.fl)]
EXT={'blo':R('b8a8b8 e8e0e4 ffffff'),'pup':R('0c0814 0c0814'),'pes':R('2a1a24 3a2430'),'ref':R('8ca0c0 dce8fc'),'bod':R('2c0c18 48182a 6c2434'),'len2':R('a83c48 d06068 e88084'),'lab':R('8c3040 b84c58 dc7c80')}
def rampas(q):
    s=F[q];r=dict(s['ram']);r.update(EXT);r['iri']=R('3c2418 6c4424 a07038');r['mon']=retratos.ram_mon(s);r['lin']=R('5c2430 843c40 a8544c') if not s.get('barba') else R('3c1a24 582a30 74403c');return r
def orto(z,arriba=V(0,1,0)):
    z=z/(np.linalg.norm(z)+1e-9);x=np.cross(arriba,z);n=np.linalg.norm(x);x=x/n if n>1e-3 else V(1,0,0);return np.stack([x,np.cross(z,x),z],1)
DED=dict( # apertura de dedos: (flexion base, flexion punta, separacion), pulgar
 abierta=(.12,.25,.24,.9),relax=(.55,.75,.10,.55),puno=(1.5,1.75,.02,.1),senala=(1.45,1.7,.02,.2),copa=(1.05,1.15,.05,.75),plana=(.05,.08,.12,.8),pinza=(.95,1.0,.05,.45))
def mano(e,p,R_,f,sg,mat='mno',g=1.):
    """palma en p; R_ columnas: x hacia el pulgar, y direccion de los dedos, z dorso"""
    fb,fp,se,pu=DED[f];X,Y,Z=R_.T;g_=g;e.grupo();e.esf(p,(1.28*g,1.36*g,.80*g),mat,.35,R_)
    for i,x in enumerate((.86,.29,-.29,-.86)):
        a,b=(fb,fp) if not(f=='senala' and i==0) else (.02,.05);d=Y*C(a)-Z*S(a)+X*se*(1.5-i)*.55;d/=np.linalg.norm(d);d2=Y*C(a+b)-Z*S(a+b)+X*se*(1.5-i)*.6;d2/=np.linalg.norm(d2);q0=p+X*x*g+Y*.95*g;q1=q0+d*1.12*g;q2=q1+d2*(1.12 if i!=3 else .85)*g;e.cap(q0,q1,.40*g,.38*g,mat,.12);e.cap(q1,q2,.38*g,.32*g,mat,.1)
    d=X*pu+Y*(1.05-pu*.45)-Z*.35;d/=np.linalg.norm(d);q0=p+X*.95*g-Y*.25*g;e.cap(q0,q0+d*1.25*g,.46*g,.42*g,mat,.2);e.cap(q0+d*1.25*g,q0+d*2.0*g+Y*.25*g,.42*g,.34*g,mat,.1)
def actor(e,q,p):
    """p: pose. silla en p['pos'], mirando a p['yaw']. Manos en coordenadas del mundo. Devuelve anclas y la boca"""
    s=F[q];g=lambda k,d=0.:p.get(k,d);an=s.get('an',1.);gr=s.get('gr',1.);ex=s.get('ex',());cz=s.get('cz',1.);e.ob=OB[q];M=lambda m:q+'.'+m
    m0=e.mat;e.mat=lambda m,_m=m0:_m(m if '.' in m else q+'.'+m)
    R0=ry(p['yaw']);e.pon(R0,p['pos']);TO=9.3;CA=g('cad',10.4);b=g('resp')
    Rc=ry(g('giro'))@rx(g('incl'))@rz(g('lado'));Rt=Rc@ry(g('tor'))@rx(g('pecho'));Rh=Rc@ry(g('tor')*.35)@ry(g('cy'))@rx(g('cx')-g('incl')*.75)@rz(g('cz'))
    co=V(g('x'),CA+g('bota')+4.9*g('depie'),g('z'));hb=co+Rt@V(0,TO*.93,0);cb=hb+Rt@V(0,1.2,0)+Rh@V(0,5.6*cz,.5);ws=4.6*an;w=2.5*an;tw,td=ws*.86,2.9*gr*(1+.035*b)
    # piernas sentadas (casi siempre bajo el mantel) o de pie
    de=g('depie')
    for sg in(1,-1):
        cad=co+Rc@V(sg*w*.92,-.4,0);rod=cad+V(sg*.6,-.6-4.2*de,5.*(1-de)+.8*de);tob=V(cad[0]+sg*.8,1.6,rod[2]+.4-1.2*de);r=2.15*gr;e.grupo();e.cap(cad,rod,r*1.05,r*.9,'pan',.8);e.cap(rod,tob,r*.9,r*.78,'pan',.8);e.grupo();e.esf(tob+V(0,-.4,1.3),(1.75*gr,1.35,2.9),'zap',.7)
    e.grupo();e.esf(co+Rc@V(0,.3,0),(w*1.55+.5,2.3,td*.95),'pan',1.2,Rc)
    pa=s.get('panza',0);e.grupo();e.esf(co+Rt@V(0,TO*.30,.1+.5*pa),(tw*.92,TO*.36,td*(1+.35*pa)),'cam',2.2,Rt);e.esf(co+Rt@V(0,TO*.68,0),(tw*1.06,TO*.36,td*1.02),'cam',2.2,Rt);e.cap(co+Rt@V(-ws*.72,TO*.84+g('homb'),0),co+Rt@V(ws*.72,TO*.84+g('homb'),0),1.7*gr,1.7*gr,'cam',2.)
    if 'cinto' in ex:e.grupo();e.cil(co+Rt@V(0,1.1,0),tw*.93,tw*.93,.55,'cin',0,Rt@np.diag([1.,1.,tw/(td*1.04)]),.2);e.grupo();e.caja(co+Rt@V(0,1.1,td*.98),(1.,.85,.4),'heb',.2,0,Rt)
    if 'chaleco' in ex:
        for sg in(1,-1):e.grupo();e.esf(co+Rt@V(sg*tw*.55,TO*.52,.15),(tw*.62,TO*.46,td*1.12),'cha',1.,Rt)
    if 'bandolera' in ex:e.grupo();[e.cap(co+Rt@V(a,b_*TO,c*td),co+Rt@V(a2,b2*TO,c2*td),.75,.75,'cin') for a,b_,c,a2,b2,c2 in((-3.4*an,.95,.35,0,.56,1.12),(0,.56,1.12,3.4*an,.18,.75),(-3.4*an,.95,-.3,0,.56,-1.1),(0,.56,-1.1,3.4*an,.18,-.6))]
    if 'panuelo' in ex:e.grupo();e.toro(co+Rt@V(0,TO*.95,.2),2.5,1.15,'pau',.5,Rt@rx(.15));p0=co+Rt@V(-1.2,TO*.92,-2.2);p1=p0+Rt@V(-1.0,-1.8,-1.4);e.cap(p0,p1,1.2,1.2,'pau',.8);e.cap(p1,p1+Rt@V(-.4,-2.2,-.3),1.2,.6,'pau',.8)
    if 'capucha' in ex:e.grupo();e.toro(co+Rt@V(0,TO*.92,-.6),2.7,1.5,'cam',.6,Rt@rx(-.25))
    # brazos: la mano va adonde se le pide en el mundo
    Rw=R0.T;o={}
    for sg,k in((1,'d'),(-1,'i')):
        ho=co+Rt@V(sg*(ws+.3),TO*.83+g('homb'),0);t=Rw@(np.asarray(p['m'+k],float)-p['pos']);po=p.get('c'+k,(.75,-.55,-.7));f,dv,nv=p.get('f'+k,('relax',None,None))
        dv=Rw@np.asarray(dv,float) if dv is not None else None;Y=(dv/np.linalg.norm(dv)) if dv is not None else None
        mu0=t-(Y*1.35 if Y is not None else 0.);cod,mu=ik(ho,mu0,4.7,4.7,Rt@V(sg*po[0],po[1],po[2]));an_=(mu-cod)/4.7
        if Y is None:Y=an_
        n=Rw@np.asarray(nv,float) if nv is not None else V(0,1,0);n=n-Y*(n@Y);n=n/(np.linalg.norm(n)+1e-6);Rm=np.stack([np.cross(Y,n)*sg,Y,n],1)
        r=1.55*gr;e.grupo();mg=s.get('manga','larga');e.cap(ho,cod,r*1.12,r*.95,'cam',.9)
        if mg=='larga':e.cap(cod,mu-an_*.6,r*.95,r*.72,'cam',.9);e.grupo();e.cap(mu-an_*1.1,mu+Y*.3,r*.60,r*.56,'piel',.2)
        else:e.cap(ho+(cod-ho)*.72,mu,r*.80,r*.60,'piel',.3)
        c=mu+Y*1.35
        if 'guantes' in ex:e.grupo();e.cap(mu-an_*.5,mu+Y*.5,r*.72,r*.66,'gua',.3);mano(e,c,Rm,f,sg,'mno',.98*gr);e.grupo();e.esf(c-Y*.1,(1.42*gr,1.15*gr,.95*gr),'gua',.2,Rm)
        else:mano(e,c,Rm,f,sg,'mno',.98*gr)
        o['m'+k]=R0@c+p['pos'];o['R'+k]=R0@Rm
        if 'hombrera' in ex and sg==1:e.grupo();e.esf(ho+Rt@V(sg*.4,.7,0),(2.3*gr,1.8,2.3*gr),'cin',0,Rt)
    # cabeza
    e.grupo();e.cap(co+Rt@V(0,TO*.86,0),cb+Rh@V(0,-3.2,0),1.6,1.6,'piel',.5);e.pon(Rh,cb);z=cz*1.17;cab=s.get('cara',(1.,1.));H=lambda *a:V(*a)*z;c0=cab[0]
    ab=np.clip(g('boca'),0,1.15);so=g('son');ja=.95*ab;re=max(0,g('risa'));mo=max(0,so)*.55+re*.45
    e.grupo();e.esf(H(0,.4,0),H(5.0*c0,5.1,4.9),'piel',2.2);e.esf(H(0,-2.2-ja*.55,.9),H(3.7*c0*(1-.05*ab),(2.9+ja*.25)*cab[1],3.4),'piel',2.2)
    for sg in(1,-1):
        e.esf(H(sg*4.9*c0,-.5,-.2),H(.9,1.5,1.1),'piel',.5)
        if mo>.03:e.esf(H(sg*2.75*c0,-1.35+.35*mo,3.15),H(1.25+.25*mo,.95+.2*mo,1.05+.35*mo),'piel',.9)
    bar=s.get('barba');J=lambda x,y,z_:H(x,y-ja*(.9 if y<-3 else .25),z_)
    if bar=='corta':e.grupo();e.esf(J(0,-3.6,1.5),H(3.7*c0,2.1+.12*ja,2.9),'bar',1.);[e.cap(H(sg*4.3*c0,-.3,.6),J(sg*2.9*c0,-3.4,2.0),.95*z,1.3*z,'bar',1.) for sg in(1,-1)];[e.cap(H(0,-1.95,4.75),H(sg*2.2,-2.5+.5*mo,3.9),.62*z,.5*z,'bar',.6) for sg in(1,-1)]
    elif bar=='llena':e.grupo();e.esf(J(0,-3.9,1.7),H(4.1*c0,2.8+.12*ja,3.3),'bar',1.2);[e.cap(H(sg*4.5*c0,.4,.4),J(sg*3.2*c0,-3.2,2.0),1.05*z,1.6*z,'bar',1.2) for sg in(1,-1)];[e.cap(H(0,-1.9,4.8),H(sg*2.6,-2.8+.6*mo,3.9),.8*z,.7*z,'bar',.7) for sg in(1,-1)]
    elif bar=='perilla':e.grupo();e.esf(J(0,-4.3-.55*ab,3.0),H(1.5,1.4,1.5),'bar',.8);[e.cap(H(0,-1.95,4.75),H(sg*1.9,-2.4+.45*mo,4.1),.5*z,.45*z,'bar',.5) for sg in(1,-1)]
    # ojos, parpados y cejas: los del retrato, con mirada
    gf=s.get('gafas');osc=gf in('redondas','cuadradas');lx,ly=np.clip(g('mx'),-1,1)*.62,np.clip(g('my'),-1,1)*.45;ci=np.clip(max(g('ciego'),re*.95 if re>.45 else re*.5),0,1);cd,cii,ca=g('ced'),g('cei'),g('cea')
    for sg in(1,-1):
        x=2.05*c0*sg
        if not osc:
            if ci<.75:
                e.grupo();e.esf(H(x,.45,3.95),V(1.18,1.0,1.)*z,'blo');e.grupo();e.esf(H(x*1.02+lx,.42+ly,4.62),V(.66,.82,.5)*z,'iri');e.grupo();e.esf(H(x*1.02+lx,.42+ly,4.97),V(.36,.46,.32)*z,'pup');e.grupo();e.esf(H(x*1.02+lx-.2,.80+ly,5.17),.20*z,'blo')
                y=1.12-ci*.95;e.grupo();e.cap(H(x-1.1,y,4.42),H(x+1.1,y,4.42),(.36+.25*ci)*z,(.36+.25*ci)*z,'piel',.2)
                if ci>.25:e.cap(H(x-1.05,1.05,4.3),H(x+1.05,1.05,4.3),.5*z,.5*z,'piel',.4)
                if mo>.3:e.grupo();e.cap(H(x-1.,-.52+.1*mo,4.45),H(x+1.,-.52+.1*mo,4.45),.34*z,.34*z,'piel',.2)
            else:
                e.grupo();e.esf(H(x,.45,3.95),V(1.2,1.0,.9)*z,'piel');e.grupo();k=.35*(1 if re>.3 or so>.4 else -.4);e.cap(H(x-1.05,.2,4.62),H(x,.2+k,4.92),.2*z,.22*z,'pes',.1);e.cap(H(x,.2+k,4.92),H(x+1.05,.2,4.62),.22*z,.2*z,'pes',.1)
        a=-.06 if s.get('ceja') else -.14;up=(cd if sg>0 else cii);yb=(2.05 if not osc else 2.42)+up*.95;e.grupo();e.cap(H(x-sg*1.2,yb-a-ca*.65,4.55 if not osc else 4.8),H(x+sg*1.35,yb+.10+a*1.6+ca*.3,4.0 if not osc else 4.25),.50*z,.34*z,'cej',.3)
        if gf:
            if gf=='cuadradas':e.grupo();e.caja(H(x,.45,4.75),V(1.95,1.25,.32)*z,'len',.5*z);e.grupo();e.cap(H(x-1.9,1.75,4.8),H(x+1.9,1.75,4.8),.28*z,.28*z,'mon')
            else:
                r_=1.85 if gf=='redondas' else 1.7
                if gf=='redondas':e.grupo();e.cil(H(x,.4,4.75),r_*z,r_*z,.3*z,'len',0,rx(PI/2),.2)
                e.grupo();e.toro(H(x,.4,4.85),r_*z,.24*z,'mon',0,rx(PI/2))
            e.grupo();e.cap(H(x+sg*1.7,.8,4.4),H(sg*4.9*c0,.8,.2),.22*z,.22*z,'mon')
    if gf:e.grupo();e.cap(H(-.6,.7,5.1),H(.6,.7,5.1),.22*z,.22*z,'mon')
    e.grupo();e.cap(H(0,.7,4.55),H(0,-1.0,5.35),.52*z,.92*z,'nar',.5);[e.esf(H(sg*.72,-1.25,4.95),.55*z,'nar',.4) for sg in(1,-1)]
    # pelo: el de siempre, mas los mechones del retrato
    pelo(e,s,dict(cox=g('cox'),coz=g('coz')-.6),H,cab,z);kx,kz=g('cox')*.3,g('coz')*.3
    if s.get('pelo') in('largo','liso'):
        for sg in(1,-1):
            for i,(x,w_) in enumerate(((5.9,.62),(5.0,.7),(4.1,.6))):e.grupo();e.cap(H(sg*x*c0*.93,1.6,1.9-i*.1),H(sg*x*c0*1.02+kx,-6.6-i*.7,.9+kz),w_*z,w_*.55*z,'pel',.4)
    if s.get('pelo') in('largo','liso','ondas'):
        for i,x in enumerate((-3.2,-1.4,.6,2.6)):
            if s['pelo']!='ondas' and 'cinta' not in ex:e.grupo();e.cap(H(x*.5-.4,5.9-abs(x)*.12,1.2),H(x*1.15,3.9-abs(x)*.1,4.15),.66*z,.8*z,'pel',.4)
            else:e.grupo();e.cap(H(x*.4-.3,6.35-abs(x)*.12,-.6),H(x*1.3,4.3-abs(x)*.15,3.4),.55*z,.66*z,'pel',.4)
    if 'cinta' in ex:
        up=e.T[-1][0]@V(0,.62*z,0)
        for l in e.L:
            if l[0]==3 and l[1]==e.M.index(q+'.cta')+1 and l[26]==OB[q]:l[4]+=up[0];l[5]+=up[1];l[6]+=up[2]
    W=e.w((0,0,0));RR=e.T[-1][0];o['cab']=W;o['Rh']=RR;o['ojos']=e.w(H(0,.5,4.6));o['bo']=e.w(H(0,-3,4.8));e.fin();e.fin();e.mat=m0
    for m in('piel','bar','bod','blo','len2','lin'):m0(q+'.'+m)
    ib=m0(q+'.bod');assert m0(q+'.blo') and True
    o['boca']=[float(OB[q]),*W,*RR.T.ravel(),z,ab,g('ancho',1.55),np.clip(so+.5*re,-1,1.2),g('dien',.9),g('leng',.8),g('tor'),1. if bar else 0.,0.];return o
