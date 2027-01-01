"""Animaciones por cinematica: cada una devuelve una lista de poses. El peso va en la cadera y los pies apoyan de verdad.
Version 3.1: la zancada mide lo que el cuerpo avanza (PASO), asi los pies no resbalan; cada uno anda a su manera (MODO)."""
import numpy as np
S,C,P=np.sin,np.cos,np.pi
K_=1.3 # lo que figuras.real() alarga los pasos
def pisa(t,A,h,D,tal=1.):# un pie. t en vueltas; D: parte de la vuelta que pasa en el suelo. Da z, altura y giro (punta abajo +)
    t%=1.
    if t<D:
        u=t/D;k=max(0.,(u-.60)/.40);k=k*k*(3-2*k);return A*(1-2*u),1.9*tal*k,-.38*tal*max(0.,1-u/.2)+.78*tal*k
    u=(t-D)/(1-D);s=u*u*(3-2*u);return A*(-1+2*s),1.9*tal*(1-u)**2+h*S(P*u**.78),.78*tal*(1-u)**1.5+(.55*S(P*u) if h>3.5 else .15*S(P*u))-.38*tal*u**3
def pie(t,A,h):return pisa(t,A,h,.5,.5)
mezc=lambda a,b,k:tuple(x+(y-x)*k for x,y in zip(a,b))
# manera de andar: balanceo de lado, braceo, inclinacion, brazos abiertos, bote, zancada, giro de hombros
MODO=dict(fran=dict(bal=1.25,bra=1.1,inc=.02,ab=1.5,bot=1.,zan=1.,hom=1.25),jose=dict(bal=2.1,bra=.8,inc=-.05,ab=2.3,bot=.7,zan=.90,hom=.9),joserra=dict(bal=.9,bra=1.25,inc=.05,ab=.8,bot=1.45,zan=1.,hom=1.1),
    nacho=dict(bal=.8,bra=.85,inc=-.02,ab=1.2,bot=.8,zan=1.,hom=.8),joaquin=dict(bal=.7,bra=1.15,inc=.09,ab=.6,bot=1.3,zan=1.06,hom=1.),abuela=dict(bal=1.9,bra=.35,inc=.20,ab=.8,bot=.5,zan=.62,hom=.5),
    anselmo=dict(bal=1.2,bra=.6,inc=.12,ab=.7,bot=.6,zan=.8,hom=.6),legion=dict(bal=.5,bra=1.5,inc=-.04,ab=.6,bot=.8,zan=1.,hom=.7),karim=dict(bal=.9,bra=1.2,inc=.05,ab=.7,bot=1.6,zan=.74,hom=1.1),nina=dict(bal=.9,bra=1.1,inc=.02,ab=.9,bot=1.6,zan=.70,hom=1.))
def modo(n):return {**dict(bal=1.,bra=1.,inc=.02,ab=.9,bot=1.,zan=1.,hom=1.),**MODO.get(n,{})}
GAIT=dict(**{'and':(4.7,.60,1.7)},tro=(6.1,.32,4.4),cor=(6.7,.23,5.8)) # medio paso, apoyo, altura del pie
def paso(n): # cuanto avanza el cuerpo en una vuelta entera (px)
    m=modo(n);return {k:round(2*a*m['zan']*K_/d,2) for k,(a,d,_) in GAIT.items()}
def marcha(i,n,que,m): # un cuadro de andar, trotar o correr
    A,D,h=GAIT[que];A*=m['zan'];t=i/n;w=2*P*t;c=C(w);a=pisa(t,A,h,D);b=pisa(t+.5,A,h,D);ap=C(w-P*D);q={}
    r={'and':0,'tro':1,'cor':2}[que];bot=m['bot']
    if r==0:q.update(y=-.72-.34*bot*C(2*w),x=.62*m['bal']*ap,incl=.04+m['inc'],giro=-.13*c,tor=(.13+.15*m['hom'])*c,lado=.055*m['bal']*ap,cy=-.12*m['hom']*c,cx=-m['inc']*.5,cz=-.05*m['bal']*ap)
    else:q.update(y=(-1.55,-1.75)[r-1]-(.85,1.15)[r-1]*bot*C(2*(w-P*D)),x=.30*m['bal']*ap,incl=(.13,.30)[r-1]+m['inc']*.6,giro=-(.16,.20)[r-1]*c,tor=(.16+(.20,.24)[r-1]*m['hom'])*c,lado=.04*m['bal']*ap,cy=-.17*m['hom']*c,cx=-(.05,.16)[r-1],cz=-.03*ap,pecho=.05)
    q.update(pd=(0,a[1],a[0]),pdg=a[2],pi=(0,b[1],b[0]),pig=b[2])
    def mano(f): # f: 1 delante, -1 detras
        if r==0:return(m['ab']-.5*max(0.,f),-7.7+1.15*max(0.,f)+.25*max(0.,-f),.75+3.3*m['bra']*f)
        s=(f+1)/2;d=((1.5+m['ab']*.35,-5.0,-2.7),(-.5+m['ab']*.3,-2.7,4.7)) if r==1 else((1.6+m['ab']*.3,-4.5,-3.7),(-.9+m['ab']*.3,-1.3,5.3));v=mezc(*d,s);return(v[0],v[1]-.8*S(P*s),v[2])
    lag=C(w-.5);q.update(md=mano(-lag),mi=mano(lag),mdp=(.55,-.5,-1),mip=(.55,-.5,-1),cox=.55*S(w),coz=-(1.0,2.1,3.0)[r]-.6*abs(S(w)),fz=.7*c);q['arma_d']=(-.28,(-.55,-.15,.25)[r]+.25*lag,(.8,.75,-.75)[r]);return q
def ciclo(i,n,A,h,bra,inc,rebote,vuelo=0.,sue=1.): # el de siempre, para bichos y empujones
    t=i/n;D=.58 if not vuelo else .40;a=pisa(t,A,h,D,.7);b=pisa(t+.5,A,h,D,.7);w=2*P*t;c=C(w);ap=C(w-P*D);q=dict(y=-.9-rebote*.5*(C(2*w) if not vuelo else C(2*(w-P*D))),x=.45*ap,incl=inc,tor=.30*c*sue,giro=-.12*c*sue,lado=.06*ap,cy=-.12*c,cx=-inc*.4)
    q.update(pd=(0,a[1],a[0]),pdg=a[2],pi=(0,b[1],b[0]),pig=b[2])
    if vuelo:q.update(md=(.3,-3.8+1.2*abs(c),1.6-5.0*c),mi=(.3,-3.8+1.2*abs(c),1.6+5.0*c),mdp=(.5,-.6,-1),mip=(.5,-.6,-1))
    else:q.update(md=(.9,-7.4+.6*abs(c),.8-bra*c),mi=(.9,-7.4+.6*abs(c),.8+bra*c))
    q.update(cox=.4*S(w),coz=-(2.2 if vuelo else 1.0)-.7*abs(S(w)),fz=.6*c);return q
def reposo(i,n,m=None):
    m=m or modo('');w=2*P*i/n;b=S(w);return dict(y=-.38-.20*b,x=.42*m['bal']*S(w+.7),lado=.022*m['bal']*S(w+.7),pecho=.045*b,tor=.03*S(w+1.2),md=(.5+m['ab'],-7.6+.22*b,1.0),mi=(.5+m['ab'],-7.6+.22*b,1.0),pd=(.5,0,.6),pi=(-.5,0,-.5),cox=.35*b,coz=-.35*b,cx=.02*b-.02,cz=-.02*m['bal']*S(w+.7),ojos=1.,arma_d=(-.2,-.75,.62))
def dirg(a,el):return(-S(a)*C(el)*-1.,S(el),C(a)*C(el))
def est(z1,z2,y,**k):return {**dict(pd=(.5,0,z1),pi=(-.7,0,z2),y=y,pdg=0,pig=.2 if z2<0 else 0),**k}
def tajo(a,el,tor,inc,z1,z2,y,alza=-2.4,r=6.4,n=1,quien='fran',otra=(1.4,-5.0,-1.6),x=0,z=0,**k):
    """a: direccion de la hoja alrededor del cuerpo (0 al frente, negativo a la derecha del heroe), el: elevacion"""
    d=(S(a)*C(el),S(el),C(a)*C(el));h=(S(a*.75)*r*.75,alza+S(el)*4.5,C(a*.75)*r*.85+1.);q=est(z1,z2,y,tor=tor,incl=inc,md=otra,x=x,z=z,cy=-tor*.55,coz=k.pop('coz',-1.2),cox=k.pop('cox',S(tor)*-2.),**k)
    q['mi']=(-h[0]-1.5,h[1],h[2]);q['arma']=(d,n,quien);q['mip']=(.7,-.6,-.6);return q
def esco(ele=0.,atras=0.,tor=-.62,g=6.2,mir=(0,0),**k): # la escopeta al hombro. ele: sube el canon; atras: retroceso; g: donde va la otra mano
    d=(mir[0],S(ele)+mir[1],C(ele));return {**est(3.0,-2.8,-1.35,tor=tor,incl=.10-.05*atras,pecho=.04,cy=.50,cx=.03,cz=-.10,mi=(-1.9,-1.35+.3*atras,3.2-1.1*atras),mip=(1.,-.8,-.2),mdp=(.7,-1.,.1),agarre=(g,.5),coz=-.8+.6*atras),**k,'arma':(d,0,''),'arma_d':d}
def anima(quien,n=1):
    T=lambda *a,**k:tajo(*a,n=n,quien=quien,**k);g=P/180;A={};m=modo(quien)
    A['idl']=[reposo(i,8,m) for i in range(8)]
    for k in('and','tro','cor'):A[k]=[marcha(i,12,k,m) for i in range(12)]
    E=[] # pasitos en el sitio, para girarse y recolocarse
    for i in range(8):
        t=i/8;a,b=(pisa(t+o,0.,1.5,.62,.5) for o in(0,.5));ap=C(2*P*t-P*.62);q=reposo(i,8,m);q.update(pd=(.5,a[1],.3),pi=(-.5,b[1],-.3),pdg=a[2]*.5,pig=b[2]*.5,x=.6*ap,lado=.05*ap,y=-.7);E.append(q)
    A['pas']=E
    A['com']=[dict(est(2.5,-2.5,-1.75-.14*S(P*i/2),incl=.13,tor=.30,cy=-.26,pecho=.03*S(P*i/2),md=(.9,-4.5+.15*S(P*i/2),3.0),mi=(.3,-4.6+.2*S(P*i/2),4.4),mip=(.8,-.7,-.5)),arma_d=(.28,.62,.73)) for i in range(4)]
    # derecha a izquierda, vuelta, y remate de arriba abajo
    A['a1']=[T(-150*g,.35,-.85,-.02,-1.5,1.2,-1.0),T(-95*g,.18,-.50,.10,1.5,-1.5,-1.5),T(-35*g,0,.05,.20,4.2,-3.2,-2.1,r=7.6,z=1.2),T(40*g,-.05,.55,.22,4.8,-3.4,-2.3,r=7.6,z=1.6),T(105*g,.02,.95,.16,4.6,-3.2,-2.0,z=1.4),T(125*g,.12,.80,.08,3.4,-2.2,-1.4,z=.8)]
    A['a2']=[T(140*g,.30,1.0,.05,3.2,-2.4,-1.5,z=.8),T(90*g,.12,.65,.12,2.4,-1.4,-1.6),T(30*g,0,.10,.20,-3.0,4.4,-2.1,r=7.6,z=1.2),T(-45*g,-.05,-.45,.22,-3.4,4.8,-2.3,r=7.6,z=1.6),T(-105*g,.0,-.90,.14,-3.2,4.6,-2.0,z=1.4),T(-125*g,-.1,-.80,.06,-2.2,3.2,-1.4,z=.8)]
    A['a3']=[T(-170*g,.9,-.35,-.18,-2.4,2.2,-1.8,alza=4.),T(-178*g,1.25,-.2,-.26,-2.4,2.6,-.4,alza=5.5,salto=1.6),T(0,1.35,0,-.05,1.0,-1.,.4,alza=5.6,salto=4.2,z=1.),T(0,.55,.1,.28,4.4,-3.,-1.2,alza=1.4,salto=1.4,z=2.2,r=8),T(0,-.42,.15,.52,5.8,-4.2,-3.2,alza=-4.6,z=3.,r=8),T(0,-.50,.15,.50,5.8,-4.2,-3.4,alza=-4.8,z=3.,r=8),T(0,-.35,.1,.32,4.4,-3.,-2.2,alza=-4.0,z=2.,r=7.6)]
    A['car']=[T(-155*g,.25+.05*i,-.95,.14,3.0,-3.4,-2.6-.2*i,alza=-2.8,cox=1.5-3*i) for i in(0,1)]
    # maza: salto y martillazo
    A['maz']=[T(-172*g,.8,-.3,.30,1.6,-1.6,-4.0,alza=2.),T(-175*g,1.2,-.1,-.18,1.2,-2.2,-.2,alza=5.4,pdg=.4,pig=.7),T(0,1.4,0,-.10,1.8,-2.6,.2,alza=5.8,pdg=.3,pig=.8),T(0,.5,.1,.40,3.6,-3.4,-1.,alza=1.,r=8,z=1.),T(0,-.55,.1,.66,5.2,-4.6,-4.4,alza=-5.0,r=8,z=2.4)]
    E=[]
    for i in range(8):q=marcha(i*12/8,12,'cor',m);q.update(incl=.58,tor=.75,cy=-.45,cx=-.30,md=(.2,-2.6,5.4),mi=(1.4,-5.,-3.),y=q['y']-1.0);E.append(q)
    A['emb']=E
    A['esq']=[dict(y=-3.5,incl=.9,pecho=.5,cx=.5,pd=(0,1.5+1.5*(i>0),2.5),pi=(0,1.5+1.5*(i>0),1.8),md=(-1.2,-5.4,4.4),mi=(-1.2,-5.4,4.4),vuelta=(.20,1.0,1.95,2.9,3.85,4.75,5.5,6.1)[i],piv=7.5,salto=(0,3.,6.6,8.6,8.4,6.,2.8,.4)[i],cox=0,coz=-1.8,ojos=0) for i in range(8)]
    A['dol']=[est(-2.,2.8,-1.2,incl=-.34,cx=-.35,md=(3.4,-3.4,3.0),mi=(3.4,-3.4,3.0),boca=1.,ojos=0,coz=2.,cox=1.),est(-2.4,2.2,-1.6,incl=-.16,cx=.1,md=(2.6,-5.,2.6),mi=(2.6,-5.,2.6),boca=1.,coz=.8)]
    A['gua']=[est(2.4,-2.4,-1.6-.25*i,incl=.10,tor=.25,cy=-.2,md=(-1.4,-3.4,6.2),mi=(1.8,-5.6,-1.4),escudo=(.05,.05,1)) for i in(0,1)]
    E=[]
    for i in range(8):q=ciclo(i,8,2.9,1.5,0,.42,.3);q.update(md=(-.4,-1.6,7.4),mi=(-.4,-1.6,7.4),mdp=(.8,-.9,0),mip=(.8,-.9,0),tor=0,cx=.15,y=q['y']-.9,coz=-.8);E.append(q)
    A['emp']=E
    A['obj']=[est(1.,-1.,-.8,tor=-.45,md=(1.4,-6,-1),mi=(1.2,.6,-3.4),pecho=-.10),est(2.6,-2.,-1.2,tor=.30,incl=.14,md=(1.6,-5.4,-2.),mi=(-.6,.6,7.8)),est(3.0,-2.2,-1.5,tor=.50,incl=.22,md=(1.6,-5.4,-2.4),mi=(-1.4,-4.2,7.0)),est(2.2,-1.6,-1.,tor=.25,incl=.08,md=(1.4,-6,-1.),mi=(-.4,-5.0,4.8))]
    A['ens']=[est(.4,-.3,-.3-.3*(i==1),md=(-1.2,7.2-.5*(i==1),1.2),mi=(-1.2,7.2-.5*(i==1),1.2),mdp=(1,0,.2),mip=(1,0,.2),cx=-.18,boca=1.,cox=(0,.8,-.8)[i]) for i in range(3)]
    A['cai']=[est(-1.6,1.6,-2.2,incl=.18,cx=.35,md=(2.2,-5.,3.2),mi=(2.2,-5.,3.2),ojos=0,boca=1.),est(-3.4,-2.2,-6.0,incl=.50,cx=.5,md=(1.2,-5.6,3.6),mi=(1.2,-5.6,3.6),ojos=0),dict(tumba=.75,piv=2.4,mx=7.5,y=-2.6,incl=.3,md=(2.4,-6.,2.),mi=(1.,-6.4,3.),pd=(.6,0,-.8),pi=(-.2,0,1.4),ojos=0,cz=.15),dict(tumba=1.47,piv=2.4,mx=16.,y=-.2,md=(2.4,-6.,1.),mi=(1.,-6.8,2.),pd=(.6,0,1.),pi=(-.2,0,-.8),ojos=0,cz=.15),dict(tumba=1.50,piv=2.4,mx=16.,y=-.3,md=(2.6,-5.6,1.6),mi=(1.2,-6.6,2.4),pd=(.6,0,1.2),pi=(-.2,0,-.8),ojos=0,cz=.2,boca=1.)]
    A['sus']=[est(-1.2,.6,-2.+.2*i,x=.35*(1-2*i),incl=-.12,cx=.1,md=(-1.4,1.6,4.6),mi=(-1.4,1.6,4.6),mdp=(1,-.8,.2),mip=(1,-.8,.2),boca=1.) for i in(0,1)]
    A['nad']=[dict(incl=.7,cx=-.6,y=-2.,md=(1.5+3*abs(S(P*i/8)),-1.5,5.-3*S(P*i/4)),mi=(1.5+3*abs(S(P*i/8)),-1.5,5.-3*S(P*i/4)),pd=(0,1.5,-3+1.5*S(P*i/4)),pi=(0,1.5,-3-1.5*S(P*i/4)),tor=.12*S(P*i/4)) for i in range(8)]
    # ---- lo nuevo de la 3.1
    A['apu']=[esco(0.,0.),esco(.02,.06)]
    A['dis']=[esco(.34,1.25,tor=-.78,g=6.0),esco(.24,.85,tor=-.72,g=6.1),esco(.10,.35)]
    A['bom']=[esco(-.10,.2,g=6.0,mir=(.10,0)),esco(-.18,.3,g=3.4,mir=(.14,0)),esco(-.14,.25,g=3.2,mir=(.14,0)),esco(-.06,.1,g=6.2,mir=(.06,0))]
    A['pog']=[{**reposo(0,8,m),'tor':-.20,'cy':.16,'mi':(-.9,-5.4,2.6),'mip':(1.,-.6,-.6),'mdp':(.7,-1.,-.2),'agarre':(6.2,.5),'arma':((.62,-.30,.72),0,''),'arma_d':(.62,-.30,.72)}]
    A['hon']=[est(3.,-2.8,-1.4,tor=-.55,cy=.48,incl=.04,md=(-.6,-.4,8.3),mi=(-2.2,-.2,2.6-.9*i),mip=(1.,.1,-.6)) for i in(0,1)]
    A['lan']=[est(1.2,-2.6,-1.3,tor=-.55,cy=.42,incl=-.06,md=(-.3,-1.2,7.0),mi=(1.6,1.6+.3*i,-2.6),mip=(1.,-.4,-.3)) for i in(0,1)]
    A['reg']=[est(1.8,-1.6,-3.6,incl=.66,cx=.1,tor=(.16,0,-.16,0)[i],md=((.2,-6.6,4.6),(.2,-4.4,6.2),(.2,-5.6,3.6),(.2,-6.4,5.4))[i],mi=((.2,-5.6,3.6),(.2,-6.4,5.4),(.2,-6.6,4.6),(.2,-4.4,6.2))[i],cz=(.08,0,-.08,0)[i]) for i in range(4)]
    A['sen']=[dict(y=-8.7-.05*i,incl=-.14,pecho=.34+.03*i,cx=.02,pd=(.9,0,6.2),pi=(-.9,0,5.4),md=(-.5,-3.7+.1*i,5.6),mi=(-.5,-3.7+.1*i,5.0),mdp=(1,-.5,-.3),mip=(1,-.5,-.3),ojos=1.) for i in range(2)]
    A['mon']=[dict(y=-3.9,z=-1.2,incl=.12,pecho=.06,lado=.14*k,cz=-.12*k,cx=-.10,pd=(-.5,3.1,3.6),pi=(.5,3.1,3.6),md=(-.1,-3.9,6.5),mi=(-.1,-3.9,6.5),mdp=(.9,-.6,-.4),mip=(.9,-.6,-.4),coz=-2.4) for k in(0,1,-1)]
    A['paq']=[dict(y=-3.5,z=-1.4,incl=.06,cx=-.04,cy=.2,pd=(1.4,3.4,3.0),pi=(-1.4,3.4,3.0),md=(-1.5,-4.9,5.0),mi=(-1.5,-4.9,5.0),mdp=(.9,-.6,-.4),mip=(.9,-.6,-.4),coz=-2.4)]
    A['hab']=[dict(reposo(i*2,8,m),md=(.2+.8*S(P*i/2),-4.2-1.2*C(P*i/2),4.4),boca=1. if i%2 else 0.,cy=.08*S(P*i/2),cx=.05*(i%2)) for i in range(4)] # habla con las manos
    A['fid']=mania(quien,m);return A
def mania(h,m): # lo que hace cada uno cuando se aburre
    o=[]
    for i in range(8):
        k=S(P*min(1.,i/3.)/2.) if i<4 else(S(P*(7-i)/3./2.) if i>4 else 1.);b=S(P*i*.9);q=reposo(i,8,m)
        if h=='fran':q.update(md=mezc(q['md'],(-1.0,7.4,-.6),k),mi=mezc(q['mi'],(-1.0,7.4,-.6),k),mdp=(1,0,.2),mip=(1,0,.2),pecho=-.14*k,cx=-.16*k,y=-.3+.25*k,lado=.05*b*k,boca=float(k>.6)) # se estira
        elif h=='jose':q.update(md=mezc(q['md'],(-3.3,-3.0,4.3),k),mdp=(1.,-.5,0),cx=.32*k,cy=.22*k,pi=(-.5,.5*max(0,b)*k,-.5),pig=-.25*max(0,b)*k) # mira el reloj y da golpecitos con el pie
        elif h=='joserra':q.update(mi=mezc(q['mi'],(-1.9+.4*b,5.4+.3*b,.4),k),mip=(1.,-.1,.3),cz=.12*k,cx=.06*k,lado=.05*k) # se rasca los rizos
        elif h=='nacho':q.update(md=mezc(q['md'],(-3.6,-4.3,3.9),k),mi=mezc(q['mi'],(-3.6,-4.8,4.4),k),mdp=(1,-.5,0),mip=(1,-.5,0),cx=.06*k+.05*b*k) # se cruza de brazos
        elif h=='joaquin':
            t=i/4.;a,c=(pisa(t+f,0.,2.6,.40,.6) for f in(0,.5));q.update(pd=(.4,a[1]*k,.3),pi=(-.4,c[1]*k,-.3),y=-.9+.5*abs(S(P*t*2)),md=mezc(q['md'],(.6,-3.4,2.6+1.4*b),k),mi=mezc(q['mi'],(.6,-3.4,2.6-1.4*b),k)) # no sabe estarse quieto
        o.append(q)
    return o
def anima_gente(n=''):
    A={};B=anima(n);m=modo(n)
    for k in('idl','and','tro','pas','hab','sus','ens','dol','cai','sen'):A[k]=B[k]
    A['bra']=[dict(reposo(i*4+1,8,m),md=(-2.6,-4.4,3.9),mi=(-2.6,-4.9,4.4),mdp=(1,-.5,0),mip=(1,-.5,0)) for i in range(2)] # brazos cruzados
    return A
