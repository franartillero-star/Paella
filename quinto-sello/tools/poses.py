"""Animaciones por cinematica: cada una devuelve una lista de poses. El peso va en la cadera y los pies apoyan de verdad."""
import numpy as np
S,C,P=np.sin,np.cos,np.pi
def pie(t,A,h):# t en vueltas: media vuelta apoyado (retrocede), media en el aire
    t%=1.
    if t<.5:return A*(1-4*t),0.,(.18 if t>.4 else (-.25 if t<.08 else 0))
    u=(t-.5)*2;return A*(-1+2*(u*u*(3-2*u))),h*S(u*P),(.7*(1-u)-.35*u)
def ciclo(i,n,A,h,bra,inc,rebote,vuelo=0.,sue=1.):
    t=i/n;a=pie(t,A,h);b=pie(t+.5,A,h);s=S(2*P*t+.35);q=dict(y=-.9+rebote*abs(S(2*P*t))+0*vuelo,x=.35*S(2*P*t),incl=inc,tor=-.22*C(2*P*t)*sue,giro=.10*C(2*P*t)*sue,lado=.05*S(2*P*t),cy=.10*C(2*P*t),cx=-inc*.4)
    if vuelo:q['y']+=vuelo*max(0,abs(S(2*P*t)));
    q.update(pd=(0,a[1],a[0]),pdg=a[2],pi=(0,b[1],b[0]),pig=b[2]);c=C(2*P*t)
    if vuelo:q.update(md=(.3,-3.8+1.2*abs(c),1.6-5.0*c),mi=(.3,-3.8+1.2*abs(c),1.6+5.0*c),mdp=(.5,-.6,-1),mip=(.5,-.6,-1))
    else:q.update(md=(.9,-7.4+.6*abs(c),.8-bra*c),mi=(.9,-7.4+.6*abs(c),.8+bra*c))
    q.update(cox=.4*S(2*P*t),coz=-(2.2 if vuelo else 1.0)-.7*abs(S(2*P*t)),fz=.6*c);return q
def reposo(i,n):
    b=S(2*P*i/n);return dict(y=-.35-.25*b,pecho=.03*b,md=(1.2,-7.5-.2*b,1.5),mi=(1.2,-7.5-.2*b,1.5),pd=(.3,0,.4),pi=(-.3,0,-.3),cox=.4*b,coz=-.3*b,cx=.02*b,ojos=1.)
def dirg(a,el):return(-S(a)*C(el)*-1.,S(el),C(a)*C(el))
def est(z1,z2,y,**k):return {**dict(pd=(.5,0,z1),pi=(-.7,0,z2),y=y,pdg=0,pig=.2 if z2<0 else 0),**k}
def tajo(a,el,tor,inc,z1,z2,y,alza=-2.4,r=6.4,n=1,quien='fran',otra=(1.4,-5.0,-1.6),x=0,z=0,**k):
    """a: direccion de la hoja alrededor del cuerpo (0 al frente, negativo a la derecha del heroe), el: elevacion"""
    d=(S(a)*C(el),S(el),C(a)*C(el));h=(S(a*.75)*r*.75,alza+S(el)*4.5,C(a*.75)*r*.85+1.);q=est(z1,z2,y,tor=tor,incl=inc,md=otra,x=x,z=z,cy=-tor*.55,coz=k.pop('coz',-1.2),cox=k.pop('cox',S(tor)*-2.),**k)
    q['mi']=(-(h[0])+0.,h[1],h[2]);q['mi']=(-h[0]-1.5,h[1],h[2]);q['arma']=(d,n,quien);q['mip']=(.7,-.6,-.6);return q
def anima(quien,n=1):
    T=lambda *a,**k:tajo(*a,n=n,quien=quien,**k);g=P/180;A={}
    A['idl']=[reposo(i,4) for i in range(4)];A['and']=[ciclo(i,8,3.7,2.4,3.6,.06,.75) for i in range(8)];A['cor']=[ciclo(i,8,5.6,4.4,0,.30,.6,1.6) for i in range(8)]
    # derecha a izquierda, vuelta, y remate de arriba abajo
    A['a1']=[T(-150*g,.35,-.75,-.02,-1.5,1.2,-1.0),T(-95*g,.18,-.45,.10,1.5,-1.5,-1.5),T(-35*g,0,.05,.20,4.2,-3.2,-2.1,r=7.6,z=1.2),T(40*g,-.05,.50,.22,4.8,-3.4,-2.3,r=7.6,z=1.6),T(105*g,.02,.85,.16,4.6,-3.2,-2.0,z=1.4),T(125*g,.12,.80,.08,3.4,-2.2,-1.4,z=.8)]
    A['a2']=[T(140*g,.30,.95,.05,3.2,-2.4,-1.5,z=.8),T(90*g,.12,.65,.12,2.4,-1.4,-1.6),T(30*g,0,.10,.20,-3.0,4.4,-2.1,r=7.6,z=1.2),T(-45*g,-.05,-.45,.22,-3.4,4.8,-2.3,r=7.6,z=1.6),T(-105*g,.0,-.85,.14,-3.2,4.6,-2.0,z=1.4),T(-125*g,-.1,-.80,.06,-2.2,3.2,-1.4,z=.8)]
    A['a3']=[T(-170*g,.9,-.35,-.18,-2.4,2.2,-1.8,alza=4.),T(-178*g,1.25,-.2,-.26,-2.4,2.6,-.4,alza=5.5,salto=1.6),T(0,1.35,0,-.05,1.0,-1.,.4,alza=5.6,salto=4.2,z=1.),T(0,.55,.1,.28,4.4,-3.,-1.2,alza=1.4,salto=1.4,z=2.2,r=8),T(0,-.42,.15,.52,5.8,-4.2,-3.2,alza=-4.6,z=3.,r=8),T(0,-.50,.15,.50,5.8,-4.2,-3.4,alza=-4.8,z=3.,r=8),T(0,-.35,.1,.32,4.4,-3.,-2.2,alza=-4.0,z=2.,r=7.6)]
    A['car']=[T(-155*g,.25+.05*i,-.95,.14,3.0,-3.4,-2.6-.2*i,alza=-2.8,cox=1.5-3*i) for i in(0,1)]
    # maza: salto y martillazo
    A['maz']=[T(-172*g,.8,-.3,.30,1.6,-1.6,-4.0,alza=2.),T(-175*g,1.2,-.1,-.18,1.2,-2.2,-.2,alza=5.4,pdg=.4,pig=.7),T(0,1.4,0,-.10,1.8,-2.6,.2,alza=5.8,pdg=.3,pig=.8),T(0,.5,.1,.40,3.6,-3.4,-1.,alza=1.,r=8,z=1.),T(0,-.55,.1,.66,5.2,-4.6,-4.4,alza=-5.0,r=8,z=2.4)]
    E=[]
    for i in(0,2,4,6):
        q=ciclo(i,8,5.4,3.6,0,.62,.4,.8);q.update(tor=.75,cy=-.45,cx=-.35,md=(.2,-2.6,5.4),mi=(1.4,-5.,-3.),y=q['y']-1.6);E.append(q)
    A['emb']=E
    A['esq']=[dict(y=-3.4,incl=.9,pecho=.5,cx=.5,pd=(0,1.5+1.5*(i>0),2.5),pi=(0,1.5+1.5*(i>0),1.8),md=(-1.2,-5.4,4.4),mi=(-1.2,-5.4,4.4),vuelta=(.25,1.35,2.6,3.9,5.1,6.1)[i],piv=7.5,salto=(0,4.,8.,8.5,4.5,.6)[i],cox=0,coz=-1.8,ojos=0) for i in range(6)]
    A['dol']=[est(-2.,2.8,-1.2,incl=-.34,cx=-.35,md=(3.4,-3.4,3.0),mi=(3.4,-3.4,3.0),boca=1.,ojos=0,coz=2.,cox=1.),est(-2.4,2.2,-1.6,incl=-.16,cx=.1,md=(2.6,-5.,2.6),mi=(2.6,-5.,2.6),boca=1.,coz=.8)]
    A['gua']=[est(2.4,-2.4,-1.6-.25*i,incl=.10,tor=.25,cy=-.2,md=(-1.4,-3.4,6.2),mi=(1.8,-5.6,-1.4),escudo=(.05,.05,1)) for i in(0,1)]
    E=[]
    for i in(0,2,4,6):q=ciclo(i,8,2.6,1.4,0,.42,.3);q.update(md=(-.4,-1.6,7.4),mi=(-.4,-1.6,7.4),mdp=(.8,-.9,0),mip=(.8,-.9,0),tor=0,cx=.15,y=q['y']-.9,coz=-.8);E.append(q)
    A['emp']=E
    A['obj']=[est(1.,-1.,-.8,tor=-.4,md=(1.4,-6,-1),mi=(1.0,-3.,-3.5)),est(2.6,-2.,-1.2,tor=.35,incl=.12,md=(1.6,-5.4,-2.),mi=(-.6,-1.6,7.6)),est(2.2,-1.6,-1.,tor=.25,incl=.08,md=(1.4,-6,-1.),mi=(-.4,-3.0,6.8))]
    A['ens']=[est(.4,-.3,-.3-.3*(i==1),md=(-1.2,7.2-.5*(i==1),1.2),mi=(-1.2,7.2-.5*(i==1),1.2),mdp=(1,0,.2),mip=(1,0,.2),cx=-.18,boca=1.,cox=(0,.8,-.8)[i]) for i in range(3)]
    A['cai']=[est(-1.,1.,-4.2,incl=.45,cx=.5,md=(1.2,-6.,3.),mi=(1.2,-6.,3.),ojos=0),dict(tumba=1.47,piv=2.4,mx=16.,y=-.2,md=(2.4,-6.,1.),mi=(1.,-6.8,2.),pd=(.6,0,1.),pi=(-.2,0,-.8),ojos=0,cz=.15),dict(tumba=1.50,piv=2.4,mx=16.,y=-.3,md=(2.6,-5.6,1.6),mi=(1.2,-6.6,2.4),pd=(.6,0,1.2),pi=(-.2,0,-.8),ojos=0,cz=.2,boca=1.)]
    A['sus']=[est(-1.2,.6,-2.+.2*i,x=.35*(1-2*i),incl=-.12,cx=.1,md=(-1.4,1.6,4.6),mi=(-1.4,1.6,4.6),mdp=(1,-.8,.2),mip=(1,-.8,.2),boca=1.) for i in(0,1)]
    A['nad']=[dict(incl=.7,cx=-.6,y=-2.,md=(1.5+3*abs(S(P*i/4)),-1.5,5.-3*S(P*i/2)),mi=(1.5+3*abs(S(P*i/4)),-1.5,5.-3*S(P*i/2)),pd=(0,1.5,-3+1.5*S(P*i/2)),pi=(0,1.5,-3-1.5*S(P*i/2))) for i in range(4)]
    return A
def anima_gente():
    A={};B=anima('x');A['idl']=B['idl'];A['and']=B['and']
    A['hab']=[dict(reposo(i,4),md=(.2+.8*S(P*i/2),-4.2-1.2*C(P*i/2),4.4),boca=1. if i%2 else 0.,cy=.08*S(P*i/2),cx=.05*(i%2)) for i in range(4)] # habla con las manos
    A['bra']=[dict(reposo(i*2,4),md=(-2.6,-4.4,3.9),mi=(-2.6,-4.9,4.4),mdp=(1,-.5,0),mip=(1,-.5,0)) for i in range(2)] # brazos cruzados
    A['sus']=B['sus'];A['cor']=B['cor'];A['ens']=B['ens'];A['dol']=B['dol'];A['cai']=B['cai'];return A
