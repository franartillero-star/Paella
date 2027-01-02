"""Reparto de MELILLA: OPERACION TE MORUNO. Todos humanos: 5 amigos, 15 rivales, 5 lugartenientes, Hassan y vecinos."""
import numpy as np, sys
import chargen as cg, paint as pt
from chargen import *
R_STRAP=(.665,.62,.15,.17);R_BAG=(.83,.62,.16,.17);R_SK=(.665,.18,.33,.26)
y=C[:,1];AX=np.abs(C[:,0]);ss=pt.ss;TH=np.linspace(-np.pi,np.pi,24,endpoint=False)
def dress(c,sleeve=1.95,loose=0.,hem=.45,pants=True,baggy=.012,shorts=None,shoe_h=.085,neck=5.86,top=True,cuff=0.,neckw=1.0,belly=0):
    torso=(y>hem)&(y<6.05)&(FOOT<.1)&~((ARM>.5)&(AT>sleeve))&~((AX<neckw)&(y>neck))&(LEG<.9)
    f=lambda P:.012+loose*(.6+.4*np.sin(P[:,1]*2+1))*smooth_step(5.9,5.0,P[:,1])+.006*smooth_step(1.6,.4,P[:,1])+cuff*smooth_step(1.2,1.95,cg.armt(P))*(np.abs(P[:,0])>2.)
    if top: c.shell(torso,f,smooth=5,paint='top',noise_amp=.004+loose*.25,seed=c.sp.get('seed',1));tv=c.lastV;la=c.lastArm
    else: torso=np.zeros(NV,bool)
    if pants:
        lo=-7.75 if shorts is None else shorts;legs=(y<1.55)&(y>lo)&(ARM<.3);c.shell(legs,lambda P:.007+baggy*smooth_step(-1.,-4.5,P[:,1])*(1-.6*smooth_step(-6.6,-7.5,P[:,1])),smooth=3,paint='pants',noise_amp=.004+baggy*.2,seed=5)
    else: legs=np.zeros(NV,bool)
    k=~torso&~legs&(((ARM>.5)&(AT>.02))|((y>5.3)&(ARM<.5))|(((shorts is not None) or not pants)&(y<1.2))|(not top)*(y>1));c.skin(k);c.eyes()
    if c.sp.get('shoes'): c.shoes(h=shoe_h)
    if top: c.table(tv[la<.3])
SKIN=dict(claro=('e0ab8c','c8705a'),rosa=('dba183','c4604a'),medio=('c98f68','a85a42'),oliva=('bd8a5e','9a5a3a'),moreno=('a06a44','7c4028'),oscuro=('7a4a30','56291c'))
def base(name,seed,tall,sk='medio',**k):
    a,b=SKIN[sk];d=dict(name=name,seed=seed,tall=tall,skin=a,skin_red=b,lips=b,redness=.6,head=1.42,hands=1.36,muscle=.75,weight=.5,height=.5,age=.35,brow=dict(col='241a14',thick=1.35),shoes=dict(col='24262a'),iris='4a3222',haircol='1c1512',hair=('15100d','2c211a','4a3a2e'));d.update(k);f=1. if d.get('gender')=='female' else 0;d.setdefault('sculpt',comic(1-.35*f,1-.5*f,1.,f));return d
ANG={'eyebrows-*-down':.7,'nose-compression':.4};GRIN={'mouth-corner-puller':.7,'mouth-part-later':.5,'eyebrows-*-down':.4}
def belt(c,col='2a1c12',yy=.09,off=.012,buckle='d8b040',w=.024):
    c.sp['paint']['belt']=pt.leather(col);th=np.linspace(-np.pi,np.pi,34);P=c.pt(th,np.full(34,c.J['hips'][1]+yy),off);c.strip(P,w,.008,R_STRAP,c.bw(34,hips=.6,spine=.4),'belt',atlas='B',kind='body')
    if buckle: s=c.swatch(buckle,.25,1.);q=c.pt(np.array([0.]),np.array([c.J['hips'][1]+yy]),off+.008)[0];c.ball(q,.034,(s[0]-.005,s[1]-.005,.01,.01),{'hips':.6,'spine':.4},'sw',sq=(1.1,.85,.28),nu=8,nv=6)
def strap(c,sd=1,bag=.085,z=-1.35):
    J=c.J;ytop=J['armL'][1]+.02;ybot=J['hips'][1]+.05;P=np.array([c.pt(np.array([q]),np.array([(ytop+ybot)/2+(ytop-ybot)/2*np.sin(q)*sd]),.006)[0] for q in np.linspace(0,2*np.pi,40,endpoint=False)]);P=np.concatenate([P,P[:1]]);w=np.zeros((41,NB));k=smooth_step(J['spine'][1],J['chest'][1]+.1,P[:,1]);w[:,BI['chest']]=k;w[:,BI['spine']]=1-k
    c.strip(P,.020,.007,R_STRAP,w,'strap',atlas='B',rep=1,kind='body')
    if bag:q=c.pt(np.array([-sd*z]),np.array([ybot+.03]),.045)[0];c.ball(q,bag,R_BAG,{'hips':.5,'spine':.5},'strap',atlas='B',sq=(.55,.8,1.05),kind='body',amp=.05)
def visor(c,front=1,paint='capp',yy=.075,L=.075):
    k=c.sp['head']/1.13*c.sp['scale'];hd=c.J['head'];a=np.linspace(-.95,.95,13);th=a+(0 if front>0 else np.pi);P0=c.pt(th,hd[1]+yy*k*1.05,.010);d=np.stack([np.sin(th)*.25,-.28+0*th,np.cos(th)],1);e=np.cos(a*1.45)**.6;P1=P0+d*(L*k*e)[:,None];n=len(P0);V=np.concatenate([P0,(P0+P1)/2+[0,.006*k,0],P1]);V=np.concatenate([V+[0,.0035,0],V-[0,.0035,0]]);F=[]
    for a_ in range(2):
        for b in range(n-1): q=[a_*n+b,(a_+1)*n+b,(a_+1)*n+b+1,a_*n+b+1];F+=[q,[x+3*n for x in q[::-1]]]
    for b in range(n-1): F.append([2*n+b,5*n+b,5*n+b+1,2*n+b+1])
    F=np.array(F);N=normals(V,F)
    if N[:n,1].sum()<0:F=F[:,::-1];N=-N
    U=np.tile(np.c_[R_HAT[0]+R_HAT[2]*(.1+.8*np.tile(np.linspace(0,1,n),3)),R_HAT[1]+R_HAT[3]*(.6+.3*np.repeat([0,.5,1],n))],(2,1));c.add(Part(V,F,U,F,c.bw(len(V),head=1),'H',paint,kind='acc',N=N))
def cap(c,front=1,L=.075): c.capshell((y>7.72)&(M_EAR<.02),lambda P:.018+.012*smooth_step(7.8,8.4,P[:,1]),R_HAT,'capp',smooth=10);visor(c,front,L=L)
def collar(c,r=.034,up=0.,paint='coll',ns=9):
    nk=c.J['neck'];P=c.pt(TH,nk[1]+.010+up-.03*np.cos(TH),.004);rr=np.minimum(np.hypot(P[:,0],P[:,2]-c.axz),.125);P=np.stack([np.sin(TH)*rr,P[:,1],c.axz+np.cos(TH)*rr],1);c.tube(P,r,R_SCARF,c.bw(24,chest=.7,neck=.3),paint,ns=ns,closed=True)
def hood(c,up=True,paint='hoodp'):
    if up: c.capshell((y>5.75)&~((C[:,2]>.55)&(AX<.80)&(y<7.95)&(y>5.0))&(M_EAR<2),lambda P:.030+.02*smooth_step(6.8,7.6,P[:,1])*(P[:,2]<.3)+.012*smooth_step(6.6,6.0,P[:,1]),R_HAT,paint,smooth=14)
    else: nk=c.J['neck'];rr=.105-.03*np.cos(TH);P=np.stack([np.sin(TH)*rr*1.05,nk[1]+.01-.045*np.cos(TH),c.axz+np.cos(TH)*rr-.01],1);c.tube(P,.032-.016*np.cos(TH),R_HAT,c.bw(24,chest=1),paint,ns=9,closed=True)
def beard(c,n=260,L=.010,w=.0065,must=0,long=0,seed=2):
    m=cg.beardmask(C)*(1-M_LIP);c.tufts(m*(y<6.76),n,L+long,w,seed=seed,K=4 if long else 3)
    if must: c.tufts(m*(y>6.70)*(AX<.32),110,must,.0065,dirv=lambda P,N:np.c_[np.sign(P[:,0])*.8,-.8*np.ones(len(P)),0*P[:,0]],nmix=.35,seed=4)
def ponytail(c,n=1,L=.36,r=.028,yy=8.0,tie='30d0d0'):
    k=c.sp['head']/1.13*c.sp['scale']
    for s in([0] if n==1 else [1,-1]):
        p,_=c.headpt(s*.55,yy if n==1 else 7.7,-.75 if n==1 else -.15,front=False);K=11;t=np.linspace(0,1,K);P=p+np.stack([s*(.05*np.sin(t*2.2)+.02*t),.035*np.sin(t*np.pi)-L*t**1.15,-(.06+.03*np.sin(t*6))*np.sin(np.clip(t*3,0,1.57))-(0 if s==0 else -.05*t)],1)*k
        kk='hairB' if s==0 else('hairL' if s>0 else 'hairR');f1=smooth_step(.1,.5,t);f2=smooth_step(.5,1,t);w=np.zeros((K,NB));w[:,BI['head']]=1-f1;w[:,BI[kk+'1']]=f1*(1-f2);w[:,BI[kk+'2']]=f1*f2
        c.tube(P,r*k*np.interp(t,[0,.08,.3,.8,1],[.5,.65,1.,.75,.2]),R_HAIR,w,'hair',ns=10,up=np.array([1.,0,0]));q=c.swatch(tie,.5);c.ball(P[0],r*k*.75,(q[0]-.005,q[1]-.005,.01,.01),'head','sw',nu=8,nv=6)
def bun(c,r=.05,yy=8.2,z=-.6): p,_=c.headpt(0,yy,z,front=False);k=c.sp['head']/1.13*c.sp['scale'];c.ball(p+np.array([0,.02,-.02])*k,r*k,R_HAIR,'head','hair',amp=.1,nu=14,nv=10)
def skirtp(cols,trim=None):
    def f(x):
        uv=x['uv'];u=(uv[:,0]-R_SK[0])/R_SK[2];v=(uv[:,1]-R_SK[1])/R_SK[3];k=np.floor(u*48).astype(int)%len(cols);c=np.array([pt.hx(q) for q in cols])[k];a=pt.noise(x['P'],9,3,3);c=c*(.75+.35*a)[:,None]
        if trim: c=pt.mix(c,pt.hx(trim),((v>.90)|((v>.84)&(np.sin(u*300)>0)))*1.)
        return c,(a-.5)*.006,np.full(len(u),.92),np.zeros(len(u))
    return f
def comic(k=1.,sh=1.,leg=1.,fem=0):
    """anatomia de comic: hombros anchos, brazos, manos y piernas rotundos"""
    def seg(V,m,a,b,f0,f1,cap=(0,1)):
        d=b-a;L=np.linalg.norm(d);u=d/L;q=V[m]-a;t=q@u;ax=a+np.outer(t,u);tt=np.clip(t/L,*cap);f=f0+(f1-f0)*np.sin(tt*np.pi);V[m]=ax+(V[m]-ax)*f[:,None]
    def g(V,C_):
        V=V.copy();x=np.abs(C_[:,0]);yy=C_[:,1]
        w=smooth_step(1.6,4.6,yy)*(1-smooth_step(5.7,6.3,yy))*(ARM<.5)+1.*(ARM>=.5);V[:,0]+=np.sign(C_[:,0])*w*(.34*sh*k)*smooth_step(.1,1.3,x)
        t=smooth_step(2.2,4.2,yy)*(1-smooth_step(5.4,6.,yy))*(ARM<.6);V[:,2]=V[:,2]+(V[:,2]-V[(ARM<.3)&(yy>3)&(yy<5)][:,2].mean())*t*.16*k*(1-.4*fem)
        w2=np.exp(-((yy-1.7)/.9)**2)*(ARM<.5)*(LEG<.8);V[:,0]*=1-.07*k*w2
        for sd,sg in(('L',1),('R',-1)):
            J={n:jc(V,n+sd) for n in('arm','fore','hand','thigh','shin','foot')};A=(ARM>.5)&(C_[:,0]*sg>0)
            seg(V,A&(AT<1),J['arm'],J['fore'],1.10,1+.42*k*(1-.6*fem));seg(V,A&(AT>=1)&(AT<2.02),J['fore'],J['hand'],1.10,1+.50*k*(1-.6*fem))
            B_=(LEG>.5)&(C_[:,0]*sg>0);seg(V,B_&(yy>-3.7)&(FOOT<.5),J['thigh'],J['shin'],1.06,1+.26*leg);seg(V,B_&(yy<=-3.7)&(FOOT<.5),J['shin'],J['foot'],1.06,1+.34*leg)
            f=(FOOT>.5)&(C_[:,0]*sg>0);c=J['foot'];V[f]=c+(V[f]-c)*1.22
        return V
    return g
# ---------------------------------------------------------------- telas
def B(x): P=x['C'];isarm,at,u,v=pt._bodyuv(x);return P,isarm,at,u,v,(P[:,2]>.2)&~isarm,np.abs(P[:,0])
def tee(x,col,logo=None,trim=None,amp=.007):
    c,h,r,m=pt.cloth(x,col,amp,.9,1.6);P,arm,at,u,v,f,X=B(x)
    if trim: c=pt.mix(c,pt.hx(trim),((arm&(at>c_sl(x)-.09))|((~arm)&(P[:,1]>5.55)&(X<1.1)))*1.)
    if logo: k,col2=logo(P,f);c=pt.mix(c,pt.hx(col2),k*1.)
    return c,h,r,m
def c_sl(x): return x['s'].sp.get('sleeve',1.)
def openshirt(x,inner,main,w=.42,col2=None,pat=None,logo=None,lapel=None):
    """camisa/chaqueta abierta sobre camiseta"""
    a,h,r,m=pt.cloth(x,inner,.005,.9);b,h2,_,_=pt.cloth(x,main,.009,.85,1.5,.0004,7);P,arm,at,u,v,f,X=B(x)
    if pat is not None: b=pat(x,b,P,arm,u,v)
    if logo: k,cl=logo(P,f);a=pt.mix(a,pt.hx(cl),k*1.)
    op=w*(.55+.12*P[:,1]);k=~(f&(X<op));e=f&(np.abs(X-op)<.05)
    if lapel: l=f&(X>=op)&(X<op+.30*ss(2.2,4.4,P[:,1])*(1-ss(5.2,5.8,P[:,1])*.4));b=pt.mix(b,pt.hx(lapel),l*1.);e|=f&(np.abs(X-(op+.30*ss(2.2,4.4,P[:,1])))<.03)&(P[:,1]>2.4)
    c=np.where(k[:,None],b,a);c=c*(1-.45*e)[:,None];return c,np.where(k,h2+.007,h),r,m
def flannel(a,b,w):
    def g(x,c,P,arm,u,v):
        s=lambda t,f,k:(np.sin(t*f)>k)*1.;k=s(u,75,.0)*.5+s(v,75,.0)*.5;c=pt.mix(c,pt.hx(b),k*.8);return pt.mix(c,pt.hx(w),np.maximum(s(u+.02,75,.97),s(v+.02,75,.97))*.8)
    return g
def flowers(cols,leaf='1c6a4a',d=.055):
    def g(x,c,P,arm,u,v):
        gu=np.floor(u/d);gv=np.floor(v/d+(gu%2)*.5);fu=(u/d-gu)-.5;fv=(v/d+(gu%2)*.5-gv)-.5;h=np.sin(gu*12.98+gv*78.2)*43758.5;h=h-np.floor(h);a=np.arctan2(fv,fu)+h*6;q=np.hypot(fu,fv);p=q<.30+.13*np.cos(a*5);l=(q<.52)&(np.cos(a*3+h*9)>.55)&~p;c=pt.mix(c,pt.hx(leaf),l*1.);cc=np.array([pt.hx(k) for k in cols])[(h*len(cols)).astype(int)%len(cols)];c=np.where(p[:,None],cc*(.8+.5*q)[:,None],c);return pt.mix(c,pt.hx('ffd848'),(q<.09)*1.)
    return g
def horns(P,f):  # mano cornuda rockera en el pecho
    x,yy=P[:,0],P[:,1]-3.9;k=(np.abs(x)<.30)&(np.abs(yy+.12)<.26)|((np.abs(np.abs(x)-.24)<.075)&(yy>.05)&(yy<.62))|((np.hypot(x-.36,yy+.05)<.13));return f&k,'e8e2d4'
def disc(col,cy=4.0,r=.42): return lambda P,f:(f&(np.hypot(P[:,0],P[:,1]-cy)<r),col)
def hstripe(cols,w=.03):
    def g(x):
        P,arm,at,u,v,f,X=B(x);k=np.floor(v/w+100).astype(int)%len(cols);return pt.cloth(x,np.array([pt.hx(q) for q in cols])[k],.006,.9)
    return g
def hoodie(x,col,logo=None,rough=.9):
    c,h,r,m=pt.cloth(x,col,.008,rough,1.7);P,arm,at,u,v,f,X=B(x);d=np.abs(X-(1.15-.25*(P[:,1]-1.0)));e=f&(d<.05)&(P[:,1]<2.5)&(P[:,1]>1.05);c*=(1-.45*e)[:,None]
    if logo: k,cl=logo(P,f);c=pt.mix(c,pt.hx(cl),k*1.)
    dr=f&(np.abs(X-.16)<.03)&(P[:,1]>4.5);c=pt.mix(c,np.array([.9,.9,.9]),dr*1.);rib=np.where(arm,ss(1.84,1.86,at),1-ss(.95,1.0,P[:,1]));return c*(1-.3*rib)[:,None],h+dr*.003,r,m
def suit(x,main,shirt,lapel,tie=None,w=.30):
    c,h,r,m=openshirt(x,shirt,main,w,lapel=lapel);P,arm,at,u,v,f,X=B(x)
    if tie: c=pt.mix(c,pt.hx(tie),(f&(X<.10+.05*(4.8-P[:,1])*(P[:,1]>2.4)*.5)&(P[:,1]>2.0)&(P[:,1]<5.7))*1.)
    c=pt.mix(c,pt.hx(shirt),(arm&(at>1.88))*1.);return c,h,r,m
# ================================================================ LOS CINCO AMIGOS
def veterano():
    sp=base('veterano',1,1.78,age=.62,muscle=.85,weight=.54,skin='c98d68',skin_red='b0563e',lips='a65b4d',wrinkles=.8,sleeve=1.72,
     face={'torso/torso-vshape-incr':.45,'torso/torso-scale-horiz-incr':.35,'head/head-oval':.5,'nose/nose-scale-vert-incr':.35,'nose/nose-width2-incr':.25,'cheek/*-cheek-bones-incr':.5,'mouth/mouth-scale-horiz-incr':.45},
     expr={'mouth-corner-puller':.75,'mouth-retraction':.35,'mouth-part-later':.55},beard=dict(col='a09d98',col2='d9d6d0',den=.95,w=.02,mixk=1.),beardhair=('8c8883','bcb8b2','ecEae4'.lower()),brow=dict(col='5b534b',thick=1.1),haircol='8a8680',hair=('5a5753','a19d97','e4e1da'),iris='5a4027',shoes=dict(col='6a4024',lace='d9b27a',sole='2a2320',shaft='5a3620'),
     paint=dict(top=lambda x:openshirt(x,'efe9dc','b8202a',.42,pat=flannel('b8202a','4a1218','f0c090')),pants=lambda x:pt.denim(x,'2c4a78',.6)))
    c=Char(sp);dress(c,1.72,.008,shoe_h=.13);belt(c);c.scalp(lo=6.9,off=.014,hair_line=7.98,noise_amp=.006);c.longhair(.25,.018,1.7,.034,96,.62,.040,.150,seed=11,curl=.010,frizz=.002);beard(c,300,.017,.0065,.014);c.brows(1.);c.glasses('round',.0255,('0d0a08',.05,0),('9a5a20',.25,0.),.0032);return c
def rockero():
    sp=base('rockero',2,1.77,'rosa',age=.38,muscle=.78,weight=.68,redness=.9,lips='b4605a',sleeve=1.,
     face={'torso/torso-vshape-incr':.3,'torso/torso-scale-horiz-incr':.3,'head/head-round':.55,'head/head-fat-incr':.25,'cheek/*-cheek-volume-incr':.5,'nose/nose-point-width-incr':.4,'eyes/*-eye-scale-incr':.45},expr={'mouth-corner-puller':.6,'eyebrows-*-inner-up':.35},
     beard=dict(col='4a3426',col2='8b8178',den=.8,w=-.02,mixk=.5),beardhair=('3a281c','5b4130','9a8f84'),brow=dict(col='2d1d13',thick=1.6),haircol='5a3a24',hair=('3e2616','7d512e','c08a54'),iris='54361f',shoes=dict(col='1a1a1c',lace='e8e4da',sole='e8e2d6',toe='e8e4da',shaft='1a1a1c'),gloves=dict(col='1b1b1d'),
     paint=dict(top=lambda x:openshirt(x,'1a1a20','3a5a96',.60,logo=horns),pants=lambda x:pt.denim(x,'24242c',.4)))
    def top(x):
        c,h,r,m=openshirt(x,'1c1c24','40609c',.62,logo=horns);P,arm,at,u,v,f,X=B(x);return np.where((arm&(at>.12))[:,None],pt.cloth(x,'1c1c24',.006)[0],c),h,r,m
    sp['paint']['top']=top;c=Char(sp);dress(c,.95,.010,shoe_h=.085);belt(c,'141416',buckle='d0d0d4');c.scalp(lo=6.9,off=.016,hair_line=7.98,noise_amp=.008);c.longhair(.26,.030,2.2,.050,100,.62,.042,.150,seed=21,curl=.022,frizz=.003);beard(c,240,.008,.005);c.brows(1.6,n=18,L=.016);return c
def profe():
    sp=base('profe',3,1.9,age=.42,muscle=.75,weight=.44,skin='d2a284',skin_red='b8604a',lips='a35a50',wrinkles=.5,
     face={'torso/torso-vshape-incr':.4,'torso/torso-scale-horiz-incr':.25,'head/head-rectangular':.35,'head/head-scale-vert-incr':.35,'nose/nose-scale-vert-incr':.5,'nose/nose-hump-incr':.4,'cheek/*-cheek-volume-decr':.4,'chin/chin-height-incr':.35},expr={'eyebrows-left-up':.7,'eyebrows-right-inner-up':.5,'eye-*-opened-up':.35,'mouth-open':.12},
     beard=dict(col='2b2320',col2='b9b4ad',den=1.,w=.03,mixk=.3),beardhair=('2a211c','4a3f38','c9c4bc'),brow=dict(col='241a15',thick=1.4),haircol='33251c',hair=('21170f','4a3423','8a6a4a'),iris='6b7350',shoes=dict(col='7a5230',lace='2a1c12',sole='2a2320',shaft='6a4628'),
     paint=dict(top=lambda x:openshirt(x,'e9eef4','d09a24',.30,lapel='a87812'),pants=lambda x:pt.cargo(x,'5a4632')))
    c=Char(sp);dress(c,1.95,.010,shoe_h=.13);belt(c);c.scalp(lo=6.9,off=.014,hair_line=7.95,noise_amp=.006);c.longhair(.19,.016,2.0,.030,90,.62,.038,.150,seed=31,curl=.010);beard(c,360,.016,.006,.014);c.brows(1.4,n=18);c.glasses('square',.0265,frame=('dfe6ea',.10,0.),thick=.0030,clear=True);return c
def tanque():
    sp=base('tanque',4,1.86,'claro',age=.33,muscle=.95,weight=.84,skin='e3b196',skin_red='cc7059',lips='bd6f63',sleeve=1.,
     face={'torso/torso-vshape-incr':.35,'torso/torso-scale-horiz-incr':.4,'head/head-square':.75,'head/head-fat-incr':.35,'cheek/*-cheek-volume-incr':.55,'chin/chin-width-incr':.75,'neck/neck-scale-horiz-incr':.8,'nose/nose-volume-incr':.45},expr={'mouth-depression':.25,'eyebrows-*-down':.5},
     brow=dict(col='7d5a38',thick=1.5),haircol='9a7444',hair=('6a4a26','b0823f','e8c078'),iris='55707f',shoes=dict(col='f0ece4',lace='1c6a48',sole='ffffff',stripe='1c6a48',shaft='f4f0e8'),
     paint=dict(top=lambda x:tee(x,'187a52',lambda P,f:(f&(P[:,1]>5.0-.0)&(np.abs(P[:,0])<.09),'f0ece0'),'f0ece0'),pants=lambda x:pt.cargo(x,'23252c'),strap=pt.leather('6a3c1c')))
    c=Char(sp);dress(c,.95,.008,shorts=-3.9,baggy=.02,shoe_h=.13);strap(c,1);collar(c,.018,0,'top' if 0 else 'coll2') if 0 else None;c.scalp(lo=6.9,off=.012,hair_line=7.98,noise_amp=.004);c.longhair(.27,.006,1.4,.024,100,.62,.042,.150,seed=41,curl=.004,frizz=.002);c.brows(1.1);c.glasses('square',.0275,('08090b',.05,0),('1c1d20',.35,0.),.0042);return c
def rubio():
    sp=base('rubio',5,1.85,'rosa',age=.45,muscle=.88,weight=.48,skin='d8a07e',skin_red='c0644a',redness=.7,lips='b0665a',sleeve=1.05,
     face={'torso/torso-vshape-incr':.5,'torso/torso-scale-horiz-incr':.3,'head/head-oval':.3,'head/head-scale-vert-incr':.3,'nose/nose-scale-vert-incr':.45,'cheek/*-cheek-bones-incr':.45,'chin/chin-height-incr':.3,'chin/chin-prominent-incr':.3},expr={'mouth-corner-puller':.6,'mouth-retraction':.2,'mouth-part-later':.45},
     beard=dict(col='b89064',col2='d9c9a8',den=.9,w=-.01,mixk=.5),beardhair=('a07a45','c89c62','e6d2ac'),brow=dict(col='8a6638',thick=1.1),haircol='b88a48',hair=('946628','d8a454','ffe2a0'),iris='5f8296',shoes=dict(col='c89a5a',lace='f4e8d0',sole='f0ece4',shaft='b88a4a'),
     paint=dict(top=lambda x:openshirt(x,'f4f0e6','1a86b8',.44,pat=flowers(['ffffff','ff8a5a','ffd0dc'],'0c4a70')),pants=lambda x:pt.cloth(x,'d8c49a',.010),strap=pt.leather('17181b',.6)))
    c=Char(sp);dress(c,1.05,.012,shoe_h=.12);strap(c,-1,.07);c.scalp(lo=6.9,off=.014,hair_line=7.98,noise_amp=.006);c.longhair(.29,.024,2.0,.038,100,.62,.042,.150,seed=51,curl=.014,frizz=.002);beard(c,280,.011,.0055);c.brows(1.);c.glasses('round',.0275,('0a0a0c',.05,0),('17130f',.3,.4),.0026,wide=1.05);return c
HEROES=[veterano,rockero,profe,tanque,rubio]
# ================================================================ LOS QUINCE
def chandal(): # 1 tecnico: boxeador de barrio con chandal rojo
    c=Char(base('chandal',101,1.76,'oliva',expr=ANG,shoes=dict(col='f0eeea',stripe='c01824',sole='ffffff',lace='c01824'),beard=dict(col='2a201a',den=.4),paint=dict(top=lambda x:pt.track(x,'c8202c','f4f0e8',panel='7e1018',tee='f4f0e8',open_=.28),pants=lambda x:pt.trackpants(x,'c8202c','f4f0e8'))));dress(c,1.95,.012,baggy=.022);c.scalp(lo=7.4,off=lambda P:.004+.016*smooth_step(7.7,8.2,P[:,1]),noise_amp=.004);c.brows(1.4);c.chain(.1,.16,30,.010);return c
def gorrilla(): # 2 rapido: aparcacoches flaco con gorra
    c=Char(base('gorrilla',102,1.70,'moreno',muscle=.55,weight=.24,expr=GRIN,face={'nose/nose-scale-vert-incr':.9,'chin/chin-prominent-incr':.7},shoes=dict(col='2060c0',sole='f0f0f0',lace='ffffff',stripe='f0f0f0'),beard=dict(col='241a14',den=.5),sleeve=1.95,
      paint=dict(top=lambda x:hoodie(x,'4a5262',disc('ffce28',3.9,.36)),pants=lambda x:pt.denim(x,'8fa2ba',.8),capp=pt.plain('ffb818',.8,.0006))));dress(c,1.95,.022,baggy=.02);c.scalp(lo=7.1,off=.004);cap(c,-1);c.brows(1.);return c
def plumas(): # 3 pesado: plumifero naranja
    c=Char(base('plumas',103,1.82,'medio',muscle=.8,weight=.80,expr=ANG,face={'head/head-square':.6,'chin/chin-width-incr':.6},haircol='c8a040',hair=('b08828','e8c050','fff0a0'),shoes=dict(col='d8a04a',sole='3a2a1a',shaft='c0843c',lace='2a1a0a'),
      paint=dict(top=lambda x:pt.puffer(x,'ff7a14','282a36'),pants=lambda x:pt.cargo(x,'34384a'),coll=pt.plain('282a36',.45,.002,30))));dress(c,1.95,.045,baggy=.02,shoe_h=.13,neck=5.95);c.scalp(lo=7.3,off=lambda P:.004+.03*smooth_step(7.6,8.3,P[:,1]),noise_amp=.012);c.brows(1.5);collar(c,.036);return c
def especias(): # 4 objetos: tendero con chilaba, lanza bolsas de pimenton
    c=Char(base('especias',104,1.72,'oliva',age=.8,muscle=.5,weight=.5,wrinkles=1.,expr=GRIN,face={'nose/nose-scale-vert-incr':.8},beard=dict(col='8a8278',den=.7),beardhair=('8a8278','bab2a8','e8e2da'),brow=dict(col='8a7a68',thick=1.8),shoes=dict(col='d8a430',sole='7a4a1a',toe='d8a430',lace='d8a430'),
      paint=dict(top=lambda x:pt.stripes(x,['8a5a34','8a5a34','b08450','ecd8ac'],.026,True,.92,'f0c040'),skirt=skirtp(['8a5a34','8a5a34','b08450','ecd8ac'],'f0c040'),hoodp=pt.plain('8a5a34',.92,.0012,120),bag=pt.leather('a04a1c'))));c.sp['paint']['pants']=pt.plain('a07040',.9);dress(c,1.9,.03,cuff=.03,baggy=.0);c.skirt(c.J['hips'][1]+.12,.12,R_SK,'skirt',flare=.15);hood(c);beard(c,120,.05,.007,long=.0);c.brows(1.8);belt(c,'7a3a1a')
    for s in(1,-1): q=c.pt(np.array([s*1.2]),np.array([c.J['hips'][1]+.04]),.05)[0];c.ball(q,.05,(.77,.64,.22,.16),{'hips':1},'bag',sq=(.9,1.1,.9),amp=.08)
    return c
def babuchas(): # 5 tecnico: bailarin de chilaba corta, gira como una peonza
    c=Char(base('babuchas',105,1.68,'moreno',muscle=.6,weight=.35,expr=GRIN,face={'mouth/mouth-scale-horiz-incr':.6},shoes=dict(col='ffd030',sole='8a5a20',toe='ffd030',lace='ffd030'),beard=dict(col='241a14',den=.45),
      paint=dict(top=lambda x:pt.stripes(x,['f0ead8','f0ead8','1f8a9c'],.030,True,.92,'d03038'),skirt=skirtp(['f0ead8','f0ead8','1f8a9c'],'d03038'),pants=lambda x:pt.cloth(x,'f0e4c8',.01),hoodp=pt.plain('1f8a9c',.92,.0012,120),capp=pt.plain('d03038',.9,.0012,90))));dress(c,1.5,.028,cuff=.03,baggy=.035);c.skirt(c.J['hips'][1]+.12,.60,R_SK,'skirt',flare=.17,folds=7);hood(c,False);belt(c,'d03038',buckle=None,w=.035);c.capshell((y>7.78)&(M_EAR<.02),lambda P:.016+.02*smooth_step(7.8,8.0,P[:,1]),R_TRIM,'capp',smooth=8);c.brows(1.4);c.scalp(7.2,.004);return c
def tartan(x,a='a81a22',b='1a1a1c',w='e8d8a0'):
    c,h,r,m=pt.cloth(x,a,.006,.9);P=x['C'];X=np.arctan2(P[:,2],np.abs(P[:,0])-1.4)*.8;s=lambda t,f,k:(np.sin(t*f)>k)*1.;c=pt.mix(c,pt.hx(b),(s(X,9,.2)*.5+s(P[:,1],7,.2)*.5)*.85);return pt.mix(c,pt.hx(w),np.maximum(s(X,9,.95),s(P[:,1],7,.95))*.8),h,r,m
def mohawk(c,L=.1,n=80,wd=.018):
    rng=np.random.default_rng(3);G=[];W=[];Wd=[];k=c.sp['head']/1.13*c.sp['scale'];o=c.V[(C[:,1]>6.5)&(np.arange(NV)<13380)].mean(0)
    for i in range(n):
        a=rng.random()*np.pi*.86-.05;z=.1+1.25*np.cos(a);yy=7.55+.95*np.sin(a) if a<np.pi/2 else 7.3+1.2*np.sin(a);p,nn=c.headpt((rng.random()-.5)*.22,yy,z);d=p-o;d[0]*=.3;d/=np.linalg.norm(d);l=L*k*(.75+.4*rng.random());q=np.linspace(0,1,6)[:,None];G.append(p-d*.01+d*l*q+np.array([0,.02*k,-.05*k])*q**2);w=np.zeros((6,NB));w[:,BI['head']]=1;W.append(w);Wd.append(wd*k*(.7+.6*rng.random()))
    G=np.array(G);c.locks(G,Wd,R_HAIR,W,outn=np.tile(np.array([1.,0.2,.2]),(n,6,1))*np.sign(rng.random((n,1,1))-.5))
def cresta(): # 6 equipo: punki verde
    c=Char(base('cresta',106,1.80,'claro',muscle=.8,weight=.36,expr=ANG,face={'head/head-rectangular':.6,'cheek/*-cheek-volume-decr':.8},hair=('0f8a34','28d858','b0ffa0'),haircol='6a7060',tattoo='1a2a4a',shoes=dict(col='1a1a1c',sole='3a3a3a',shaft='1a1a1c',lace='f0e040'),
      paint=dict(top=lambda x:pt.vest(x,'2a2a34','e8e4da',.55,.15,studs='f0f0f4'),pants=lambda x:tartan(x))));dress(c,.35,.008,baggy=0.,shoe_h=.17);mohawk(c,.125);c.brows(1.3);belt(c,'17171a',buckle='d8d8dc');c.chain(.1,.10,30,.009,('c8c8d0',.25,1.));return c
def tapon(): # 7 equipo: bajito con camiseta de futbol
    def top(x):
        c,h,r,m=hstripe(['2a62d8','2a62d8','f4f4f0'],.034)(x);return c,h,r,m
    c=Char(base('tapon',107,1.42,'rosa',head=1.62,hands=1.5,muscle=.6,weight=.72,expr=GRIN,face={'head/head-round':.8,'nose/nose-volume-incr':.8},bald=1,beard=dict(col='5a3a24',den=.8),beardhair=('5a3a24','8a5a34','b88850'),shoes=dict(col='ff5a20',sole='ffffff',lace='ffffff',shaft='2a62d8'),sleeve=1.,paint=dict(top=top,pants=lambda x:pt.cloth(x,'f4f4f0',.01))));dress(c,1.0,.010,shorts=-3.8,baggy=.03,shoe_h=.17);beard(c,240,.016,.006,.016);c.brows(1.8);return c
def mole(): # 8 pesado: gigante de tirantes
    def tank(x): c,h,r,m=pt.cloth(x,'f0e8d8',.007,.88);u=np.arctan2(x['C'][:,0],x['C'][:,2]);return c*(.88+.12*np.sin(u*110))[:,None],h,r,m
    c=Char(base('mole',108,2.06,'medio',head=1.2,hands=1.4,muscle=1.,weight=.98,expr=ANG,bald=1,face={'head/head-square':.9,'chin/chin-width-incr':.9,'neck/neck-scale-horiz-incr':.8,'torso/torso-scale-horiz-incr':.8,'torso/torso-scale-depth-incr':.5},tattoo='24304a',shoes=dict(col='5a4630',sole='1a1a1a',shaft='4a3826'),beard=dict(col='2a201a',den=.7),paint=dict(top=tank,pants=lambda x:pt.denim(x,'3a5478',.7))));dress(c,.42,.006,baggy=.012,shoe_h=.15,neck=5.6,neckw=1.1);belt(c,'2a1c12',buckle='c8c8cc',w=.03);beard(c,220,.03,.008);c.brows(1.9);c.chain(.1,.14,30,.013);return c
def patines(): # 9 rapida: bomber rosa, coleta, patadas
    c=Char(base('patines',109,1.72,'claro',lips='d03070',lip_k=1.,gender='female',muscle=.8,weight=.42,expr=GRIN,face={'eyes/*-eye-scale-incr':.5},hair=('5a1a8a','a040e0','e0a0ff'),haircol='5a2080',brow=dict(col='4a1a60',thick=.9),shoes=dict(col='f4f4f8',sole='ff50a0',stripe='ff50a0',lace='ff50a0'),
      paint=dict(top=lambda x:pt.track(x,'ff4fa8','30e0e0',panel='f8f4f8',tee='2a2a34',open_=.42,rough=.35),pants=lambda x:pt.trackpants(x,'2a2a34','ff50a8',.5))));dress(c,1.9,.020,hem=1.0,baggy=-.002,shoe_h=.14);c.scalp(lo=7.0,off=.012,noise_amp=.004);ponytail(c,1,.42,.032);c.brows(.9);return c
def headband(c,yy=.105,paint='band',w=.015):
    k=c.sp['head']/1.13*c.sp['scale'];th=np.linspace(-np.pi,np.pi,34);P=c.pt(th,np.full(34,c.J['head'][1]+yy*k),.010);c.strip(P,w*k,.004,R_TRIM,c.bw(34,head=1),paint)
    for s in(1,-1): t=np.linspace(0,1,7);Q=P[0]+np.stack([s*(.01+.05*t),-.02*t-.14*t**1.5,-.012-.05*t],1)*k;w2=np.zeros((7,NB));w2[:,BI['head']]=1-t;w2[:,BI['hairB1']]=t;c.strip(Q,w*k,.003,R_TRIM,w2,paint)
def gi(x,col,trim):
    c,h,r,m=pt.cloth(x,col,.011,.92,1.4,.0006);P,arm,at,u,v,f,X=B(x);op=.16+.30*(P[:,1]-2.4)*.5;k=f&(X<op)&(P[:,1]>2.6);c=np.where(k[:,None],pt.full(len(P),x['s'].sp['skin'])*.95,c);l=f&(np.abs(X-op-.08)<.09)&(P[:,1]>1.);return pt.mix(c,pt.hx(trim),l*1.),h+l*.003,r,m
def sensei(): # 10 tecnico: karateka de gimnasio de barrio
    c=Char(base('sensei',110,1.78,'oliva',muscle=.9,weight=.42,expr=ANG,shoes=None,haircol='0e0e10',face={'cheek/*-cheek-bones-incr':.8},beard=dict(col='1a1410',den=.6),paint=dict(top=lambda x:gi(x,'f4f0e6','1a1a1e'),pants=lambda x:pt.cloth(x,'f4f0e6',.012,.92),skirt=skirtp(['f4f0e6'],'c8c2b4'),band=pt.plain('e02028',.8))));dress(c,1.55,.026,cuff=.022,hem=.7,baggy=.045,shorts=-6.7,neck=5.6);c.skirt(c.J['hips'][1]+.13,.78,R_SK,'skirt',flare=.05,folds=4,front_open=.12);belt(c,'141416',buckle=None,w=.026,off=.03);c.scalp(lo=7.0,off=.012,noise_amp=.008);headband(c);beard(c,40,.03,.007);c.brows(1.5);return c
def sombra(): # 11 rapido: parkour con capucha y braga
    def mask(x,c,h,r,k): m=(k['y']<7.0)*(k['y']>5.6)*(x['C'][:,2]>-2);return pt.mix(c,pt.hx('20c0a8')*(.7+.6*k['n2'])[:,None],m*1.),h*(1-m)+m*.003,np.where(m>0,.9,r)
    c=Char(base('sombra',111,1.72,'medio',muscle=.75,weight=.28,expr=ANG,skinfx=mask,gloves=dict(col='1c1c22'),shoes=dict(col='1c1c22',sole='20e0c0',lace='20e0c0',shaft='1c1c22'),paint=dict(top=lambda x:hoodie(x,'2c2e3a',lambda P,f:(f&(np.abs(P[:,1]-4.0-.5*np.abs(P[:,0]))<.10)&(np.abs(P[:,0])<.7),'20e0c0')),pants=lambda x:pt.trackpants(x,'23242e','20c0a8'),hoodp=pt.plain('2c2e3a',.92,.001,120))));dress(c,1.95,.014,baggy=.02,shoe_h=.10);hood(c);c.brows(1.2);return c
def hivis(x):
    c,h,r,m=pt.vest(x,'e8f828','3a6aa8',.10,.10,.7,rag=False);P,arm,at,u,v,f,X=B(x);b=(~arm)&((np.abs(P[:,1]-2.2)<.19)|(np.abs(P[:,1]-3.4)<.19)|((np.abs(X-.85)<.15)&(P[:,1]>3.4)));return pt.mix(c,pt.hx('f4f4f4'),b*1.),h,r,m
def chapuzas(): # 12 objetos: albanil con casco y llave inglesa
    c=Char(base('chapuzas',112,1.76,'rosa',muscle=.85,weight=.76,age=.6,expr=ANG,face={'nose/nose-volume-incr':.8,'head/head-fat-incr':.5},beard=dict(col='6a5a48',den=.5),beardhair=('4a3a28','7a6248','a89070'),shoes=dict(col='a06a34',sole='1a1a1a',shaft='8a5a2c'),paint=dict(top=hivis,pants=lambda x:pt.cargo(x,'2f4a80'),capp=pt.plain('ffffff',.3,.0002,20))));dress(c,1.45,.02,baggy=.02,shoe_h=.14);c.scalp(7.1,.004);c.capshell((y>7.74)&(M_EAR<.02),lambda P:.028+.012*smooth_step(7.8,8.4,P[:,1])+.006*np.exp(-(P[:,0]/.12)**2),R_HAT,'capp',smooth=12);visor(c,1,L=.05);beard(c,10,.01,.006,.022);c.brows(1.7);belt(c,'6a3a1a',w=.034);return c
def fur(x,a,b):
    P=x['P'];n1=pt.noise(P*np.array([1,.35,1]),95,3,3);c=pt.full(len(P),a)*(.55+.7*n1)[:,None];c=pt.mix(c,pt.hx(b),(pt.noise(P,17,8,2)>.60)*.9);X=np.abs(x['C'][:,0]);o=(x['C'][:,2]>.3)&(X<.36);c=np.where(o[:,None],pt.full(len(P),'16161c'),c);return c,(n1-.5)*.010*(~o),np.full(len(P),.9),np.zeros(len(P))
def jefa(): # 13 equipo: influencer con abrigo de leopardo; manda y anima
    c=Char(base('jefa',113,1.74,'medio',lips='e01838',lip_k=1.,gender='female',muscle=.6,weight=.5,expr={'mouth-pursing':.3,'eyebrows-*-down':.5},hair=('2a120c','6a2c1a','b85a34'),haircol='3a1a10',brow=dict(col='2a140c',thick=.9),shoes=dict(col='e01838',sole='1a1a1a',shaft='e01838',lace='e01838'),paint=dict(top=lambda x:fur(x,'f0b860','4a2410'),pants=lambda x:pt.cloth(x,'1c1c26',.006,.28),coll=pt.fuzzy('5a2c14',.003,.5))));dress(c,1.95,.04,hem=.1,baggy=0.,shoe_h=.17,cuff=.012);c.scalp(lo=6.9,off=.016,hair_line=7.95);c.longhair(.32,.020,1.6,.05,110,.95,.028,.115,seed=9,curl=.012);c.brows(.9);c.glasses('sport',.027,('401050',.05,.3),('ffd040',.2,1.),.0034);collar(c,.045);return c
def portero(): # 14 pesado: portero de discoteca
    c=Char(base('portero',114,1.98,'oscuro',head=1.26,muscle=1.,weight=.66,bald=1,expr={'mouth-depression':.5,'eyebrows-*-down':.6},face={'head/head-square':.8,'chin/chin-width-incr':.7,'neck/neck-scale-horiz-incr':.9,'torso/torso-vshape-incr':.8,'torso/torso-scale-horiz-incr':.6},shoes=dict(col='14141a',sole='0a0a0a',lace='14141a'),paint=dict(top=lambda x:suit(x,'2c2c48','f0f0f4','1c1c30','c02030'),pants=lambda x:pt.cloth(x,'2c2c48',.006,.8))));dress(c,1.95,.016,baggy=.012);c.glasses('sport',.027,('08080a',.05,0),('101012',.3,0),.0036);c.brows(1.4);return c
def yaya(): # 15 objetos: senora con bata y monyo; zapatillas voladoras
    def bata(x): c=np.array([.55,.55,.80])[None]*np.ones((len(x['C']),1));P,arm,at,u,v,f,X=B(x);c,h,r,m=pt.cloth(x,'7a9ad8',.008);return flowers(['ffffff','ffb0c8'],'4a6ab0',.045)(x,c,P,arm,u,v),h,r,m
    sk=lambda x:(lambda q:(flowers(['ffffff','ffb0c8'],'4a6ab0',.045)(x,q[0],None,None,(x['uv'][:,0]-R_SK[0])*3.2,(x['uv'][:,1]-R_SK[1])*2.6),)+q[1:])(skirtp(['7a9ad8'])(x))
    c=Char(base('yaya',115,1.56,'rosa',gender='female',age=1.,muscle=.4,weight=.78,head=1.5,wrinkles=1.6,expr=ANG,haircol='c8c4cc',hair=('8a8694','d0ccd8','ffffff'),brow=dict(col='9a96a0',thick=1.),lips='b84a58',shoes=dict(col='d85a78',sole='f0e0d0',toe='f0a0b0',lace='d85a78'),paint=dict(top=bata,skirt=sk,coll=pt.plain('f4f4f4',.8))));c.sp['paint']['pants']=lambda x:(lambda q,k:(np.where(k[:,None],q[0],pt.full(len(k),'c89a78')),)+q[1:])(pt.cloth(x,'6f90d0',.004),x['C'][:,1]>-3.9);dress(c,1.5,.022,cuff=.02,baggy=0.);c.skirt(c.J['hips'][1]+.12,.42,R_SK,'skirt',flare=.10,folds=8);belt(c,'5a78b8',buckle=None);c.scalp(lo=7.0,off=.020,noise_amp=.010);bun(c,.055);c.brows(1.);c.glasses('round',.025,frame=('c03050',.2,0),thick=.0032,clear=True);return c
MATONES=[chandal,gorrilla,plumas,especias,babuchas,cresta,tapon,mole,patines,sensei,sombra,chapuzas,jefa,portero,yaya]
# ================================================================ LUGARTENIENTES Y HASSAN
def churrero(): # fase 3
    def top(x): return pt.stripes(x,['f8f0e0','f8f0e0','f8f0e0','e03038'],.026,True,.9)
    def apron(x): q=skirtp(['fff8ea'])(x);s=pt.noise(x['P'],7,12,3);return (pt.mix(q[0],pt.hx('b06a28'),ss(.56,.66,s)*.8),)+q[1:]
    c=Char(base('churrero',201,2.10,'rosa',head=1.26,hands=1.5,muscle=1.,weight=1.,age=.55,expr=GRIN,face={'head/head-fat-incr':.9,'cheek/*-cheek-volume-incr':1.,'nose/nose-volume-incr':.8,'stomach/stomach-pregnant-incr':.7},beard=dict(col='3a2418',den=.4),beardhair=('3a2010','6a3c1c','a06830'),shoes=dict(col='f4f4f0',sole='3a3a3a',lace='c0c0c0'),paint=dict(top=top,pants=lambda x:(lambda q:(np.where((x['C'][:,1]>-4.2)[:,None],pt.full(len(q[0]),'f4eee0'),q[0]),)+q[1:])(tartan(x,'f0ece0','4a6ab0','f0ece0')),capp=pt.plain('fffdf4',.9,.002,18),skirt=apron)));dress(c,1.3,.02,baggy=.03,shoe_h=.13);belt(c,'6a3c1c',w=.03,off=.03);c.skirt(c.J['hips'][1]+.16,.66,R_SK,'skirt',off=.035,flare=.05);c.scalp(7.1,.006)
    k=c.sp['head']/1.13*c.sp['scale'];hd=c.J['head'];P=c.pt(TH,hd[1]+.11*k,.012);c.tube(P,.024*k,R_TRIM,c.bw(24,head=1),'capp',closed=True,ns=8);p,_=c.headpt(0,8.4,0);c.ball(p+[0,.035*k,0],.085*k,R_HAT,'head','capp',sq=(1.15,.75,1.15),amp=.14);beard(c,10,.01,.006,.05);c.brows(2.,L=.02);return c
def guia(): # fase 5: guia turistico metido a conquistador
    def top(x):
        c,h,r,m=pt.stripes(x,['d8a020','8a1a28'],.030,True,.6);P,arm,at,u,v,f,X=B(x);k=(~arm)&(P[:,1]>1.6);q=pt.plain('b8c0cc',.3,.0004,20)(x)[0]*(.8+.4*ss(1.2,0,X))[:,None];c=np.where(k[:,None],q,c);return pt.mix(c,pt.hx('e8c050'),((~arm)&((np.abs(P[:,1]-1.68)<.08)|(f&(X<.05))))*1.),h+k*.006,r,m
    c=Char(base('guia',202,1.98,'oliva',head=1.34,muscle=.85,weight=.42,age=.55,expr=ANG,face={'nose/nose-scale-vert-incr':1.,'nose/nose-hump-incr':.6,'chin/chin-prominent-incr':.8},beard=dict(col='2a1c14',den=.6),shoes=dict(col='4a2a18',sole='1a1210',shaft='4a2a18'),paint=dict(top=top,pants=lambda x:pt.stripes(x,['d8a020','8a1a28'],.030,True),capp=pt.plain('b8c0cc',.3,.0005,20),coll=pt.plain('fffdf4',.8,.004,40))));dress(c,1.95,.022,baggy=.02,shoe_h=.19);belt(c,'5a2a14',w=.04,off=.02);collar(c,.034,.012);c.scalp(7.0,.010)
    k=c.sp['head']/1.13*c.sp['scale'];hd=c.J['head'];c.capshell((y>7.7)&(M_EAR<.02),lambda P:.020+.05*np.exp(-(P[:,0]/.16)**2)*smooth_step(7.7,8.5,P[:,1]),R_HAT,'capp',smooth=8);n=36;th=np.linspace(-np.pi,np.pi,n+1);P0=c.pt(th,hd[1]+.095*k,.010);P1=P0+np.stack([np.sin(th)*.045,.05*np.cos(th)**2*np.abs(np.cos(th))+.005,np.cos(th)*.085],1)*k;V=np.concatenate([P0,P1]);F=np.array([[b,b+1,n+2+b,n+1+b] for b in range(n)]);N=normals(V,F)
    if N[:,1].sum()<0:F=F[:,::-1];N=-N
    U=np.tile(np.array([[R_HAT[0]+.1,R_HAT[1]+.1]]),(len(V),1));F2=np.concatenate([F,F[:,::-1]+len(V)]);c.add(Part(np.concatenate([V,V-N*.006]),F2,np.tile(U,(2,1)),F2,c.bw(2*len(V),head=1),'H','capp',kind='acc',N=np.concatenate([N,-N])));beard(c,60,.045,.007,.04);c.brows(1.5);return c
def patron(): # fase 6: patron de pesquero con chubasquero
    def rain(x): c,h,r,m=pt.cloth(x,'ffd020',.012,.28,1.5);P,arm,at,u,v,f,X=B(x);c=pt.mix(c,pt.hx('1a2a4a'),(f&(X<.30))*1.);return pt.mix(c,pt.hx('f0f0f0'),(f&(X<.30)&(np.sin(P[:,1]*14)>.2))*1.),h,r,m
    c=Char(base('patron',203,2.04,'moreno',head=1.32,hands=1.5,muscle=.95,weight=.80,age=.8,wrinkles=1.,expr=ANG,face={'nose/nose-volume-incr':.8,'head/head-rectangular':.5},beard=dict(col='d8d4cc',den=1.),beardhair=('a8a49c','dcd8d0','ffffff'),haircol='c8c4bc',hair=('9a968e','d4d0c8','ffffff'),brow=dict(col='d0ccc4',thick=2.),shoes=dict(col='1c6a4a',sole='0c3a28',shaft='1c6a4a',lace='1c6a4a'),paint=dict(top=rain,pants=lambda x:pt.cloth(x,'f0b818',.012,.3),skirt=skirtp(['ffd020'],'d8a010'),capp=pt.plain('1c2c50',.8,.0015,30),hoodp=pt.plain('ffd020',.3,.001))));dress(c,1.95,.026,baggy=.03,shoe_h=.21,cuff=.02);c.skirt(c.J['hips'][1]+.12,.62,R_SK,'skirt',flare=.09,folds=6,front_open=.2);hood(c,False);c.scalp(6.9,.014);cap(c,1,.05);beard(c,420,.075,.010,.03);c.brows(2.,L=.02);return c
def casero(): # fase 8: el casero, traje gris y maletin
    c=Char(base('casero',204,1.92,'claro',head=1.4,muscle=.7,weight=.92,age=.65,expr=GRIN,face={'head/head-fat-incr':.8,'cheek/*-cheek-volume-incr':.8,'nose/nose-scale-horiz-incr':.5,'stomach/stomach-pregnant-incr':.8},beard=dict(col='5a4a40',den=.1),haircol='4a3a30',hair=('2a201a','5a4a3c','9a8a78'),shoes=dict(col='2a1814',sole='0a0a0a',lace='2a1814'),paint=dict(top=lambda x:suit(x,'5a8a5a','f8f4e8','3e6640','f0a020'),pants=lambda x:pt.cloth(x,'5a8a5a',.006,.8))));dress(c,1.95,.018,baggy=.014);belt(c,'2a1814',buckle='ffd040');c.scalp(lo=7.0,off=.007,hair_line=8.45,noise_amp=.003);beard(c,4,.01,.006,.03);c.brows(1.6);c.glasses('square',.024,frame=('d8a020',.2,1.),thick=.0030,clear=True);return c
def primo(): # fase 9: el primo de Hassan, culturista
    c=Char(base('primo',205,2.14,'moreno',head=1.16,hands=1.4,muscle=1.,weight=.66,expr=ANG,face={'torso/torso-vshape-incr':1.,'torso/torso-scale-horiz-incr':1.,'neck/neck-scale-horiz-incr':1.,'chin/chin-width-incr':.9,'head/head-square':.7},beard=dict(col='1a1410',den=.9),shoes=dict(col='f0f0f0',sole='c02030',stripe='c02030',lace='c02030'),gloves=dict(col='1a1a1e'),tattoo='1c2438',sleeve=.4,paint=dict(top=lambda x:tee(x,'8a20c0',disc('ffd040',4.1,.40),'ffd040'),pants=lambda x:pt.trackpants(x,'1c1c26','ffd040'))));dress(c,.30,.004,baggy=.022,neck=5.5,neckw=1.2);belt(c,'c89020',w=.05,buckle='ffe070');c.scalp(lo=7.4,off=lambda P:.004+.026*smooth_step(7.8,8.2,P[:,1]),noise_amp=.005);beard(c,200,.012,.007,.012);c.brows(1.9);c.chain(.1,.18,30,.015);return c
def hassan(): # el jefe: traje granate, cadena y melena engominada
    c=Char(base('hassan',301,1.96,'oliva',head=1.40,hands=1.36,muscle=.92,weight=.50,age=.45,expr={'eyebrows-left-up':.8,'eyebrows-right-down':.6,'mouth-corner-puller':.5},face={'torso/torso-vshape-incr':.7,'torso/torso-scale-horiz-incr':.4,'cheek/*-cheek-bones-incr':.6,'chin/chin-prominent-incr':.5,'nose/nose-scale-vert-incr':.5},beard=dict(col='120e0c',den=1.,w=-.03),beardhair=('0e0a08','1c1612','3a2e26'),haircol='0c0a0a',hair=('08070a','1c1a24','5a5870'),brow=dict(col='0e0a08',thick=1.6),shoes=dict(col='f4ecd8',sole='6a1024',toe='6a1024',lace='6a1024'),
      paint=dict(top=lambda x:suit(x,'a01838','fff8ea','f0c040',None,.42),pants=lambda x:pt.cloth(x,'fff4e0',.006,.8),skirt=skirtp(['a01838'],'f0c040'),band=pt.plain('f0c040',.4))));dress(c,1.95,.016,baggy=.014,shoe_h=.09);c.skirt(c.J['hips'][1]+.12,.78,R_SK,'skirt',off=.05,flare=.07,folds=4,front_open=.5);belt(c,'2a1814',buckle='ffd040');c.scalp(lo=6.8,off=lambda P:.012+.022*smooth_step(7.6,8.3,P[:,1]),hair_line=8.0,noise_amp=.003);c.longhair(.12,.004,1.2,.020,80,1.25,.026,.10,seed=6);beard(c,200,.010,.0065,.018);c.brows(1.6);c.chain(.1,.20,30,.014);return c
JEFES=[churrero,guia,patron,casero,primo,hassan]
# ================================================================ VECINOS
def vecina(): c=Char(base('vecina',401,1.66,'medio',gender='female',age=.4,muscle=.5,weight=.5,head=1.34,lips='c04050',hair=('3a1c10','7a4024','c07c4c'),haircol='4a2818',shoes=dict(col='e8e0d0',sole='c0a080'),paint=dict(top=lambda x:pt.cloth(x,'f0c848',.008),pants=lambda x:pt.denim(x,'4a78b0',.6),strap=pt.leather('b04a30'))));dress(c,1.2,.014);strap(c,1);c.scalp(6.9,.014,7.95);c.longhair(.24,.012,1.6,.032,96,.62,.040,.150,seed=8);c.brows(.9);return c
def turista(): c=Char(base('turista',402,1.84,'claro',age=.6,muscle=.5,weight=.72,head=1.32,redness=1.2,expr=GRIN,haircol='d8d0c0',hair=('b0a890','e0d8c0','ffffff'),beard=dict(col='d0c8b8',den=.4),shoes=dict(col='8a5a30',sole='4a3018',shaft='f0ece0'),sleeve=1.,paint=dict(top=lambda x:(lambda q:(flowers(['fff0a0','ffffff'],'208a50',.06)(x,q[0],*(lambda b:(b[0],b[1],b[3],b[4]))(B(x))),)+q[1:])(pt.cloth(x,'e84a30',.008)),pants=lambda x:pt.cargo(x,'d8c8a0'),capp=pt.plain('f0e0b0',.9),strap=pt.leather('2a2a30'))));dress(c,1.,.018,shorts=-3.9,baggy=.03,shoe_h=.13);strap(c,-1,.05,-.4);c.scalp(7.,.008);cap(c,1,.06);c.brows(1.);return c
def camarero(): c=Char(base('camarero',403,1.78,'oliva',age=.5,muscle=.6,weight=.46,head=1.34,expr=GRIN,beard=dict(col='1a1410',den=.4),shoes=dict(col='ffd030',sole='8a5a20',toe='ffd030',lace='ffd030'),paint=dict(top=lambda x:pt.stripes(x,['fff8ea','fff8ea','fff8ea','c89030'],.03,True,.92,'c89030'),skirt=skirtp(['fff8ea','fff8ea','fff8ea','c89030'],'c89030'),capp=pt.plain('b01828',.8,.0006))));c.sp['paint']['pants']=pt.plain('fff4e0',.9);dress(c,1.9,.026,cuff=.03,baggy=0.);c.skirt(c.J['hips'][1]+.12,.12,R_SK,'skirt',flare=.10);belt(c,'b01828',buckle=None,w=.03);k=c.sp['head']/1.13*c.sp['scale'];p,_=c.headpt(0,8.3,0);c.ball(p+np.array([0,.02,0])*k,.075*k,R_HAT,'head','capp',sq=(1.05,.75,1.05));c.scalp(7.,.008);beard(c,10,.01,.006,.02);c.brows(1.3);return c
VECINOS=[vecina,turista,camarero]
ALL={f.__name__:f for f in HEROES+MATONES+JEFES+VECINOS}
if __name__=='__main__':
    import os,time,traceback
    out=sys.argv[1];S=int(sys.argv[2]);os.makedirs(out,exist_ok=True)
    for n in(sys.argv[3:] or ALL):
        t=time.time()
        try: c=ALL[n]();c.finish(f"{out}/{n}.glb",S);print(n,round(time.time()-t,1),flush=True)
        except Exception as e: print('FALLO',n,repr(e),traceback.format_exc().splitlines()[-3:],flush=True)
