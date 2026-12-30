"""15 secuaces de Krampus (duendes hechizados), 5 lugartenientes, Krampus y Papa Noel."""
import numpy as np, sys
import chargen as cg, paint as pt
from chargen import *
from heroes import R_STRAP,R_BAG,H
R_SK=(.665,.18,.33,.26)
y=C[:,1];AX=np.abs(C[:,0])
def dress(c,sleeve=1.95,loose=0.,hem=.45,pants=True,baggy=.012,shorts=None,shoe_h=.085,neck=5.86,top=True,cuff=0.,mitt=False,neckw=1.0):
    torso=(y>hem)&(y<6.05)&(FOOT<.1)&~((ARM>.5)&(AT>sleeve))&~((AX<neckw)&(y>neck))&(LEG<.9)
    f=lambda P:.012+loose*(.6+.4*np.sin(P[:,1]*2+1))*smooth_step(5.9,5.0,P[:,1])+.006*smooth_step(1.6,.4,P[:,1])+cuff*smooth_step(1.2,1.95,cg.armt(P))*(np.abs(P[:,0])>2.)
    if top: c.shell(torso,f,smooth=5,paint='top',noise_amp=.004+loose*.25,seed=c.sp.get('seed',1));tv=c.lastV;la=c.lastArm
    else: torso=np.zeros(NV,bool)
    if pants:
        lo=-7.75 if shorts is None else shorts;legs=(y<1.55)&(y>lo)&(ARM<.3)
        c.shell(legs,lambda P:.007+baggy*smooth_step(-1.,-4.5,P[:,1])*(1-.6*smooth_step(-6.6,-7.5,P[:,1])),smooth=3,paint='pants',noise_amp=.004+baggy*.2,seed=5)
    else: legs=np.zeros(NV,bool)
    k=~torso&~legs&(((ARM>.5)&(AT>.02))|((y>5.3)&(ARM<.5))|(((shorts is not None) or not pants)&(y<1.2))|(not top)*(y>1));c.skin(k);c.eyes()
    if c.sp.get('shoes'): c.shoes(h=shoe_h)
    if top: c.table(tv[la<.3])
def base(name,seed,tall,**k):
    d=dict(name=name,seed=seed,tall=tall,head=1.26,hands=1.3,muscle=.75,weight=.5,age=.3,brow=dict(col='2a1d18',thick=1.3),shoes=dict(col='24262a'),hairshade=.9)
    d.update(k);f={'ears/*-ear-shape-pointed':1.,'ears/*-ear-scale-vert-incr':1.,'ears/*-ear-wing-incr':1.,'ears/*-ear-scale-incr':.9};f.update(d.get('face',{}));d['face']=f;return d
SK=dict(verde=('8fa86a','5f7a3c'),azul=('8496b8','54628e'),lila=('a78bb0','7a4f86'),gris=('9b9a94','6d6a70'),rojo=('b5665a','8a2f2a'),oliva=('a49a62','7a6330'),turq=('74a89c','3c786e'),tierra=('b08a68','8a4a34'))
def sk(k,**e): a,b=SK[k];return dict(dict(skin=a,skin_red=b,lips=b,eyeshade='3a2a3a',eyeshade_k=.75,redness=.9),**e)
ANG={'eyebrows-*-down':.8,'nose-compression':.5}
GRIN={'mouth-corner-puller':.8,'mouth-part-later':.6,'eyebrows-*-down':.6}
def horns2(c,L=.10,r=.017,col='4a3c30',out=.6,x=.34):
    for s in(1,-1): p,_=c.headpt(s*x,8.05,.75);c.horn(p-[0,.01,0],[[s*out,1,.35],[s*out*.7,1,-.2],[s*.1,1,-.6]],L,r,R_BRD)
def goldchain(c,**k): c.chain(**k)
# 1 -------- El Chandal: cani de barrio, chandal rojo con franjas, degradado y cadena
def chandal():
    sp=base('chandal',101,1.72,**sk('verde'),expr=ANG,glow='ffb030',iris='ffb030',hair=('1a130e','2c1f16','453020'),haircol='1a130e',shoes=dict(col='e8e6e2',stripe='b01820',sole='ffffff',lace='b01820'),
      paint=dict(top=lambda x:pt.track(x,'b01820','f0ece4',panel='7a0f16'),pants=lambda x:pt.trackpants(x,'b01820','f0ece4')))
    c=Char(sp);dress(c,1.95,.012,baggy=.022,cuff=-.004);c.scalp(lo=7.4,off=lambda P:.004+.014*smooth_step(7.7,8.2,P[:,1]),noise_amp=.004);c.brows(1.3);c.chain(.1,.16,30,.0085);return c
# 2 -------- El Gorrilla: gorra hacia atras, sudadera negra, rapido y flaco
def gorrilla():
    sp=base('gorrilla',102,1.62,**sk('azul'),muscle=.55,weight=.28,face={'nose/nose-scale-vert-incr':.9,'nose/nose-point-down':.6,'chin/chin-prominent-incr':.7},expr=GRIN,glow='60e0ff',iris='60e0ff',hair=('20252e','343c48','505a68'),haircol='20252e',shoes=dict(col='1c4fa0',sole='f0f0f0',lace='ffffff',stripe='f0f0f0'),
      paint=dict(top=lambda x:hoodie(x,'22252c','4fb7d8'),pants=lambda x:pt.denim(x,'8a97a8',.8),capp=pt.plain('1c4fa0',.8,.0006),band=pt.plain('f0f0f0',.8)))
    c=Char(sp);dress(c,1.95,.022,baggy=.02);c.scalp(lo=7.1,off=.004)
    V=c.capshell((y>7.72)&(M_EAR<.02),lambda P:.016+.006*smooth_step(7.8,8.4,P[:,1]),R_HAT,'capp');visor(c,-1);c.brows(1.);return c
def visor(c,front=1,paint='capp',yy=.075,L=.075):
    k=c.sp['head']/1.13*c.sp['scale'];hd=c.J['head'];th=np.linspace(-.95,.95,13)+(0 if front>0 else np.pi);P0=c.pt(th,hd[1]+yy*k*1.05,.010);d=np.stack([np.sin(th)*.25,-.28+0*th,np.cos(th)],1);e=np.cos(np.linspace(-.95,.95,13)*1.45)**.6;P1=P0+d*(L*k*e)[:,None]
    V=[];th_=.0035;n=len(P0)
    for P in(P0,(P0+P1)/2+[0,.006*k,0],P1): V.append(P)
    V=np.concatenate(V);V=np.concatenate([V+[0,th_,0],V-[0,th_,0]]);F=[]
    for a in range(2):
        for b in range(n-1): q=[a*n+b,(a+1)*n+b,(a+1)*n+b+1,a*n+b+1];F+=[q,[x+3*n for x in q[::-1]]]
    for b in range(n-1): F.append([2*n+b,5*n+b,5*n+b+1,2*n+b+1])
    F=np.array(F);N=normals(V,F)
    if N[:n,1].sum()<0:F=F[:,::-1];N=-N
    U=np.tile(np.c_[R_HAT[0]+R_HAT[2]*(.1+.8*np.tile(np.linspace(0,1,n),3)),R_HAT[1]+R_HAT[3]*(.6+.3*np.repeat([0,.5,1],n))],(2,1));c.add(Part(V,F,U,F,c.bw(len(V),head=1),'H',paint,kind='acc',N=N))
def hoodie(x,col,logo=None,rough=.9,pocket=True):
    c,h,r,m=pt.cloth(x,col,.008,rough,1.7);P=x['C'];X=np.abs(P[:,0]);isarm,at,u,v=pt._bodyuv(x);f=(P[:,2]>.3)&~isarm;n=len(P)
    k=f&(P[:,1]<2.5)&(P[:,1]>1.05)&(X<1.15-.25*(P[:,1]-1.0));e=f&(np.abs(X-(1.15-.25*(P[:,1]-1.0)))<.04)&(P[:,1]<2.5)&(P[:,1]>1.05);h=h+k*.004;c*=(1-.35*e)[:,None]
    if logo:
        a=f&(np.hypot(P[:,0]/.62,(P[:,1]-4.05)/.55)<1);b=a&((np.hypot(P[:,0]/.62,(P[:,1]-4.05)/.55)>.82)|((np.abs(np.abs(P[:,0])-.22+.35*(P[:,1]-4.05))<.07)&(P[:,1]>3.8))|((np.abs(P[:,1]-3.86)<.05)&(X<.3)));c=pt.mix(c,pt.hx(logo),b*1.)
    rib=np.where(isarm,ss(1.84,1.86,at),1-ss(.95,1.0,P[:,1]));c*=(1-.25*rib)[:,None];h+=rib*.0012*np.sin(u*900)
    dr=f&(np.abs(X-.16)<.025)&(P[:,1]>4.6);c=pt.mix(c,np.array([.9,.9,.9]),dr*1.);h+=dr*.003;return c,h,r,m
ss=pt.ss
# 3 -------- El Plumas: plumifero naranja enorme, golpes pesados
def plumas():
    sp=base('plumas',103,1.80,**sk('oliva'),muscle=.8,weight=.78,face={'head/head-square':.6,'chin/chin-width-incr':.6,'nose/nose-scale-horiz-incr':.6},expr=ANG,glow='ff5a20',iris='ff5a20',hair=('c8a030','e0bc50','f4dc90'),haircol='8a6a20',shoes=dict(col='d8842a',sole='3a2a1a',shaft='c0701c',lace='2a1a0a'),
      paint=dict(top=lambda x:pt.puffer(x,'e06a14','1c1e24'),pants=lambda x:pt.cargo(x,'2a2c33'),coll=pt.plain('1c1e24',.45,.002,30)))
    c=Char(sp);dress(c,1.95,.045,baggy=.02,shoe_h=.13,neck=5.95);c.scalp(lo=7.3,off=lambda P:.004+.03*smooth_step(7.6,8.3,P[:,1]),noise_amp=.012);c.brows(1.5)
    th=np.linspace(-np.pi,np.pi,24,endpoint=False);nk=c.J['neck'];P=c.pt(th,nk[1]+.012-.03*np.cos(th),.004);rr=np.minimum(np.hypot(P[:,0],P[:,2]-c.axz),.13);P=np.stack([np.sin(th)*rr,P[:,1],c.axz+np.cos(th)*rr],1);c.tube(P,.036,R_SCARF,c.bw(24,chest=.7,neck=.3),'coll',ns=9,closed=True);return c
# 4 -------- El Especiero: chilaba marron con capucha, lanza bombas de especias (a distancia)
def chil(x,cols,trim,w=.02): return pt.stripes(x,cols,w,True,.92,trim)
def skirtp(cols,trim=None,rep=3):
    def f(x):
        uv=x['uv'];u=(uv[:,0]-R_SK[0])/R_SK[2];v=(uv[:,1]-R_SK[1])/R_SK[3];k=np.floor(u*48).astype(int)%len(cols);c=np.array([pt.hx(q) for q in cols])[k];P=x['P'];a=pt.noise(P,9,3,3);b=pt.noise(P,130,4,2);c=c*(.62+.45*a+.25*b)[:,None]
        if trim: t=(v>.90)|((v>.84)&(np.sin(u*300)>0));c=pt.mix(c,pt.hx(trim),t*1.)
        return c,(a-.5)*.006+(b-.5)*.0005,np.full(len(u),.92),np.zeros(len(u))
    return f
def hood(c,paint='hoodp',up=True):
    if up: c.capshell((y>5.75)&~((C[:,2]>.55)&(AX<.80)&(y<7.95)&(y>5.0))&(M_EAR<2),lambda P:.030+.02*smooth_step(6.8,7.6,P[:,1])*(P[:,2]<.3)+.012*smooth_step(6.6,6.0,P[:,1]),R_HAT,paint,smooth=14)
    else:
        nk=c.J['neck'];th=np.linspace(-np.pi,np.pi,24,endpoint=False);rr=.105-.03*np.cos(th);P=np.stack([np.sin(th)*rr*1.05,nk[1]+.01-.045*np.cos(th),c.axz+np.cos(th)*rr-.01],1);c.tube(P,.030-.016*np.cos(th),R_HAT,c.bw(24,chest=1),paint,ns=9,closed=True)
def especiero():
    sp=base('especiero',104,1.70,**sk('tierra'),age=.8,muscle=.5,weight=.45,face={'nose/nose-scale-vert-incr':1.,'nose/nose-hump-incr':.6,'chin/chin-prominent-incr':.6},expr=GRIN,wrinkles=1.,glow='ffd040',iris='ffd040',beard=dict(col='5a4030',den=.6),beardhair=('6a5a4a','9a8a78','c8bca8'),brow=dict(col='8a7a68',thick=1.8,strand=('6a5a4a','9a8a78','c8bca8')),shoes=dict(col='c8a040',sole='6a4a20',toe='c8a040',lace='c8a040'),
      paint=dict(top=lambda x:chil(x,['6b4427','6b4427','8a6038','d8c49a'],'d8b040'),skirt=skirtp(['6b4427','6b4427','8a6038','d8c49a'],'d8b040'),hoodp=pt.plain('6b4427',.92,.0012,120),bag=pt.leather('7a3a1a')))
    c=Char(sp);dress(c,1.9,.03,pants=False,cuff=.03);c.skirt(c.J['hips'][1]+.12,.10,R_SK,'skirt',flare=.12);hood(c);c.tufts(cg.beardmask(C)*(1-M_LIP)*(y<6.55),120,.05,.007,seed=2);c.brows(1.8);belt(c,'7a3a1a')
    for s in(1,-1): q=c.pt(np.array([s*1.2]),np.array([c.J['hips'][1]+.04]),.05)[0];c.ball(q,.05,R_BAG if 0 else (.77,.64,.22,.16),{'hips':1},'bag',sq=(.9,1.1,.9),amp=.08)
    return c
def belt(c,col='2a1c12',yy=.09,off=.012,buckle='d8b040',w=.024):
    c.sp['paint']['belt']=pt.leather(col);th=np.linspace(-np.pi,np.pi,34);P=c.pt(th,np.full(34,c.J['hips'][1]+yy),off);c.strip(P,w,.008,R_STRAP,c.bw(34,hips=.6,spine=.4),'belt',atlas='B',kind='body')
    if buckle: s=c.swatch(buckle,.25,1.);q=c.pt(np.array([0.]),np.array([c.J['hips'][1]+yy]),off+.008)[0];c.ball(q,.034,(s[0]-.005,s[1]-.005,.01,.01),{'hips':.6,'spine':.4},'sw',sq=(1.1,.85,.28),nu=8,nv=6)
# 5 -------- El Babuchas: chilaba corta verde y blanca, gira como una peonza
def babuchas():
    sp=base('babuchas',105,1.60,**sk('turq'),muscle=.6,weight=.35,face={'head/head-round':.6,'nose/nose-scale-horiz-incr':.6,'mouth/mouth-scale-horiz-incr':.8},expr=GRIN,glow='c0ff50',iris='c0ff50',shoes=dict(col='e8c030',sole='8a5a20',toe='e8c030',lace='e8c030'),
      paint=dict(top=lambda x:chil(x,['e4ddc8','e4ddc8','1f7a4c'],'c8202a',.026),skirt=skirtp(['e4ddc8','e4ddc8','1f7a4c'],'c8202a'),pants=lambda x:pt.cloth(x,'e8dcc0',.01),hoodp=pt.plain('1f7a4c',.92,.0012,120),capp=pt.plain('c8202a',.9,.0012,90)))
    c=Char(sp);dress(c,1.5,.028,cuff=.03,baggy=.035);c.skirt(c.J['hips'][1]+.12,.52,R_SK,'skirt',flare=.17,folds=7);hood(c,up=False);belt(c,'c8202a',buckle=None,w=.035);c.capshell((y>7.78)&(M_EAR<.02),lambda P:.016+.02*smooth_step(7.8,8.0,P[:,1]),R_TRIM,'capp',smooth=8);c.brows(1.4);c.scalp(7.2,.004);return c
# 6 -------- El Cresta: chaleco vaquero con tachuelas, cresta verde, baston de caramelo
def cresta():
    sp=base('cresta',106,1.78,**sk('gris'),muscle=.85,weight=.42,face={'head/head-rectangular':.6,'cheek/*-cheek-volume-decr':.8,'nose/nose-hump-incr':.8},expr=ANG,glow='ff3030',iris='ff3030',hair=('0f7a30','28c050','a0ff90'),haircol='4a5048',hairshade=.35,tattoo='1a2a3a',shoes=dict(col='1a1a1c',sole='3a3a3a',shaft='1a1a1c',lace='c82020'),
      paint=dict(top=lambda x:pt.vest(x,'2a3a58','17171a',.55,.15,studs='d8d8dc'),pants=lambda x:tartan(x)))
    c=Char(sp);dress(c,.35,.008,baggy=.0,shoe_h=.17);mohawk(c,.115);c.brows(1.3);belt(c,'17171a',buckle='d8d8dc');c.chain(.1,.10,30,.007,('b8b8c0',.25,1.));return c
def tartan(x,a='8a1a1e',b='1a1a1c',w='d8c890'):
    c,h,r,m=pt.cloth(x,a,.006,.9);P=x['C'];X=np.arctan2(P[:,2],np.abs(P[:,0])-1.4)*.8;s=lambda t,f,k:(np.sin(t*f)>k)*1.;k=s(X,9,.2)*.5+s(P[:,1],7,.2)*.5;c=pt.mix(c,pt.hx(b),k*.85);l=np.maximum(s(X,9,.985),s(P[:,1],7,.985));c=pt.mix(c,pt.hx(w),l*.8);return c,h+pt._legfold(P)*.005,r,m
def mohawk(c,L=.1,n=70,wd=.016):
    rng=np.random.default_rng(3);G=[];W=[];Wd=[];k=c.sp['head']/1.13*c.sp['scale']
    for i in range(n):
        t=rng.random();a=t*np.pi*.86-.05;z=.1+1.25*np.cos(a);yy=7.55+.95*np.sin(a) if a<np.pi/2 else 7.3+1.2*np.sin(a);p,nn=c.headpt((rng.random()-.5)*.22,yy,z);o=c.V[(C[:,1]>6.5)&(np.arange(NV)<13380)].mean(0);d=p-o;d[0]*=.3;d/=np.linalg.norm(d);l=L*k*(.75+.4*rng.random());q=np.linspace(0,1,6)[:,None];G.append(p-d*.01+d*l*q+np.array([0,0,-.03*k])*q**2+rng.normal(size=3)*.012*q);Wd.append(wd*k);W.append(c.bw(6,head=1))
    G=np.array(G);c.locks(G,Wd,R_HAIR,W,outn=np.tile(np.array([1.,0.2,.2]),(n,6,1))*np.sign(rng.random((n,1,1))-.5))
# 7 -------- El Pingo: diablillo pequeno, bufanda, lanza bolas de nieve
def pingo():
    sp=base('pingo',107,1.28,**sk('rojo'),head=1.62,hands=1.5,muscle=.5,weight=.45,face={'head/head-round':.8,'nose/nose-scale-horiz-incr':1.,'nose/nose-volume-incr':.8,'eyes/*-eye-scale-incr':.9,'mouth/mouth-scale-horiz-incr':1.},expr=GRIN,glow='fff060',iris='fff060',bald=1,teeth='fff8e0',scarf=['e8e4d8','2a62a8'],scarf_bands=10,shoes=dict(col='2a62a8',sole='e8e4d8',shaft='2a62a8',lace='e8e4d8'),
      paint=dict(top=lambda x:pt.sweater(x,[('gap','2a62a8','2a62a8'),('dots','2a62a8','e8e4d8'),('small','e8e4d8','c8202a'),('dots','2a62a8','e8e4d8')],'c8202a',1.95),pants=lambda x:pt.cloth(x,'3a3e4a',.008)))
    c=Char(sp);dress(c,1.95,.016,baggy=.02,shoe_h=.09);c.scarf(2,.030,2,.26,1);horns2(c,.075,.017);c.brows(1.6);return c
# 8 -------- El Mole: gigantesco, camiseta de tirantes, tatuajes; aplasta
def mole():
    sp=base('mole',108,2.02,**sk('lila'),head=1.08,hands=1.35,muscle=1.,weight=.96,face={'head/head-square':.9,'chin/chin-width-incr':.9,'neck/neck-scale-horiz-incr':.8,'torso/torso-scale-horiz-incr':.8,'torso/torso-scale-depth-incr':.5},expr=ANG,glow='ff40c0',iris='ff40c0',bald=1,tattoo='2a1030',shoes=dict(col='4a3a2a',sole='1a1a1a',shaft='3a2c1e'),gloves=dict(col='2a2a2c'),
      paint=dict(top=lambda x:tank(x,'e6e0d0'),pants=lambda x:pt.denim(x,'33435c',.7)))
    c=Char(sp);dress(c,.42,.006,baggy=.012,shoe_h=.15,neck=5.6,neckw=1.1);belt(c,'2a1c12',buckle='c8c8cc',w=.03);horns2(c,.12,.024,out=.9);c.brows(1.9);c.chain(.1,.14,30,.011,('b8b8c0',.25,1.));return c
def tank(x,col):
    c,h,r,m=pt.cloth(x,col,.007,.88);P=x['C'];u=np.arctan2(P[:,0],P[:,2]);c*=(.88+.12*np.sin(u*170))[:,None];st=pt.noise(P,1.5,9,3);c=pt.mix(c,pt.hx('8a7a50'),ss(.58,.75,st)*.6);h+=np.sin(u*170)*.0005;return c,h,r,m
# 9 -------- La Patines: chaqueta bomber rosa, coleta, patadas rapidas
def patines():
    sp=base('patines',109,1.66,**sk('azul',lips='d03080'),gender='female',muscle=.75,weight=.4,face={'eyes/*-eye-scale-incr':.5},expr=GRIN,lip_k=1.,glow='ff70e0',iris='ff70e0',hair=('b02080','f050b0','ffb0e0'),haircol='a02070',brow=dict(col='902060',thick=.8,strand=('902060','c04090','f080c0')),shoes=dict(col='f0f0f4',sole='f050b0',lace='30d0d0',shaft='f0f0f4',toe='f050b0'),
      paint=dict(top=lambda x:pt.track(x,'e0489c','30d0d0',panel='f4f0f4',tee='22222a',open_=.42,rough=.35),pants=lambda x:pt.trackpants(x,'22222a','f050b0',.5)))
    c=Char(sp);dress(c,1.9,.020,hem=1.0,baggy=-.002,shoe_h=.14);c.scalp(lo=7.0,off=.010,noise_amp=.004);ponytail(c,1);c.brows(.8);return c
def ponytail(c,n=1,L=.36,r=.028,yy=8.0):
    k=c.sp['head']/1.13*c.sp['scale']
    for s in([0] if n==1 else [1,-1]):
        p,_=c.headpt(s*.55,yy if n==1 else 7.7,-.75 if n==1 else -.15,front=False);K=11;t=np.linspace(0,1,K);P=p+np.stack([s*(.05*np.sin(t*2.2)+.02*t),.035*np.sin(t*np.pi)-L*t**1.15,-(.06+.03*np.sin(t*6))*np.sin(np.clip(t*3,0,1.57))-(0 if s==0 else -.05*t)],1)*k
        kk='hairB' if s==0 else('hairL' if s>0 else 'hairR');f1=smooth_step(.1,.5,t);f2=smooth_step(.5,1,t);w=np.zeros((K,NB));w[:,BI['head']]=1-f1;w[:,BI[kk+'1']]=f1*(1-f2);w[:,BI[kk+'2']]=f1*f2
        c.tube(P,r*k*np.interp(t,[0,.08,.3,.8,1],[.5,.65,1.,.75,.2])*(1+(.18*np.sin(t*40) if n>1 else 0)),R_HAIR,w,'hair',ns=10,up=np.array([1.,0,0]));q=c.swatch('30d0d0' if n==1 else 'e8c030',.5);c.ball(P[0]+[0,-.0,0],r*k*.75,(q[0]-.005,q[1]-.005,.01,.01),'head','sw',nu=8,nv=6)
# 10 ------- El Karateka: kimono rojo oscuro, cinta en la frente, patadas
def karateka():
    sp=base('karateka',110,1.75,**sk('verde'),muscle=.9,weight=.4,expr=ANG,glow='ffffff',iris='ff8030',hair=('0e0e10','1c1c20','3a3a42'),haircol='0e0e10',shoes=None,face={'cheek/*-cheek-bones-incr':.8},
      paint=dict(top=lambda x:gi(x,'e8e2d4','1a1a1e'),pants=lambda x:pt.cloth(x,'e8e2d4',.012,.92),skirt=skirtp(['e8e2d4'],'1a1a1e'),band=pt.plain('c81820',.8)))
    c=Char(sp);dress(c,1.55,.026,cuff=.022,hem=.7,baggy=.045,shorts=-6.7,neck=5.6);c.skirt(c.J['hips'][1]+.13,.72,R_SK,'skirt',flare=.05,folds=4,front_open=.12);belt(c,'141416',buckle=None,w=.022,off=.03);c.scalp(lo=7.0,off=lambda P:.006+.02*smooth_step(7.7,8.3,P[:,1]),noise_amp=.01);headband(c);ponytail(c,1,.16,.024,8.2);c.brows(1.5);return c
def gi(x,col,trim):
    c,h,r,m=pt.cloth(x,col,.011,.92,1.4,.0006);P=x['C'];isarm,at,u,v=pt._bodyuv(x);d=P[:,0]*.75+ (P[:,1]-3.4)*-.42;f=(P[:,2]>.3)&~isarm;l=f&(np.abs(np.abs(P[:,0])-.18-.32*(P[:,1]-2.2)*.5)<.10)&(P[:,1]>1.2);sk=f&(np.abs(P[:,0])<.08+.32*(P[:,1]-2.2)*.5)&(P[:,1]>3.0);c=pt.mix(c,pt.hx(trim),l*1.);h+=l*.004;c=pt.mix(c,pt.hx('7a9058'),sk*1.);return c,h,r,m
def headband(c,yy=.105,paint='band',w=.013):
    k=c.sp['head']/1.13*c.sp['scale'];th=np.linspace(-np.pi,np.pi,34);P=c.pt(th,np.full(34,c.J['head'][1]+yy*k),.008);c.strip(P,w*k,.004,R_TRIM,c.bw(34,head=1),paint)
    for s in(1,-1):
        t=np.linspace(0,1,7);Q=P[0]+np.stack([s*(.01+.05*t),-.02*t-.14*t**1.5,-.012-.05*t],1)*k;w2=np.zeros((7,NB));w2[:,BI['head']]=1-t;w2[:,BI['hairB1']]=t;c.strip(Q,w*k,.003,R_TRIM,w2,paint)
# 11 ------- El Reno Ninja: traje negro, mascara, astas; volteretas y estrellas
def antlers(c,L=.2,r=.014,col=None,spread=.8):
    for s in(1,-1):
        p,_=c.headpt(s*.36,8.1,.45);P=c.horn(p-[0,.008,0],[[s*spread,.9,-.2],[s*spread*1.1,1,-.35],[s*.1,1,.2]],L,r,R_BRD,paint='horn')
        for i,(d,l) in {3:([s*.2,.7,1],.4),6:([s*1.,.8,.3],.42),8:([-s*.2,1,.7],.35)}.items(): c.horn(P[i],[d,[d[0]*.4,1.2,d[2]*.6]],L*l,r*.72,R_BRD,K=6,ns=7)
def renonija():
    sp=base('reno_ninja',111,1.70,**sk('gris'),muscle=.8,weight=.32,expr=ANG,glow='40ff90',iris='40ff90',bald=1,horncol='8a6a44',shoes=dict(col='16161a',sole='2a2a2e',shaft='16161a',lace='c81820'),gloves=dict(col='16161a'),scarf=['b01820'],
      skinfx=lambda x,c,h,r,k:ninja(x,c,h,r,k),paint=dict(top=lambda x:wrap(x,'1c1c22','b01820'),pants=lambda x:pt.cloth(x,'1c1c22',.014,.9),hoodp=pt.plain('1c1c22',.92,.001,120)))
    c=Char(sp);dress(c,1.95,.012,baggy=.02,shoe_h=.12);c.scarf(2,.026,2,.42,-1);hoodn(c);antlers(c,.19);belt(c,'b01820',buckle=None,w=.03);c.brows(1.2);return c
def hoodn(c): c.capshell((y>6.2)&~((C[:,2]>.45)&(AX<.72)&(y<7.75))&(M_EAR<.02),lambda P:np.full(len(P),.012),R_HAT,'hoodp',smooth=5)
def ninja(x,c,h,r,k):
    m=((k['y']<7.03)|(k['y']>7.62))*(k['y']>5.6)*(x['C'][:,2]>-2);c=pt.mix(c,pt.hx('1c1c22')*(.7+.6*k['n2'])[:,None],m*1.);return c,h*(1-m)+m*(.003+np.sin(k['y']*40)*.0006),np.where(m>0,.9,r)
def wrap(x,col,tr):
    c,h,r,m=pt.cloth(x,col,.009,.9);P=x['C'];isarm,at,u,v=pt._bodyuv(x);w=isarm&(at>1.25);b=np.sin(v*300+u*20)*.5+.5;c=pt.mix(c,pt.hx('3a3a42')*(.6+.6*b)[:,None],w*1.);h+=w*b*.002;d=(np.abs(P[:,0]*.8+(P[:,1]-3.4)*.75)<.09)&~isarm;c=pt.mix(c,pt.hx(tr),d*1.);h+=d*.004;return c,h,r,m
# 12 ------- El Currante: chaleco reflectante, casco, martillo
def currante():
    sp=base('currante',112,1.74,**sk('oliva'),muscle=.85,weight=.66,age=.6,face={'nose/nose-volume-incr':1.,'head/head-fat-incr':.5},expr=ANG,glow='ffa020',iris='ffa020',beard=dict(col='4a3a20',den=.8),beardhair=('3a2c18','5a4628','8a7040'),shoes=dict(col='8a5a24',sole='1a1a1a',shaft='7a4c1c',toe='4a3a2a'),gloves=dict(col='c8a040',open=0),
      paint=dict(top=lambda x:hivis(x),pants=lambda x:pt.cargo(x,'2a3a5a'),capp=pt.plain('f0c010',.3,.0002,20)))
    c=Char(sp);dress(c,1.45,.02,baggy=.02,shoe_h=.14);c.scalp(7.1,.004);c.capshell((y>7.74)&(M_EAR<.02),lambda P:.028+.012*smooth_step(7.8,8.4,P[:,1])+.006*np.exp(-(P[:,0]/.12)**2),R_HAT,'capp',smooth=12);visor(c,1,L=.05,yy=.07);m=cg.beardmask(C)*(1-M_LIP);c.tufts(m,260,.016,.006,seed=2);c.brows(1.8);belt(c,'5a3a1c',w=.032);return c
def hivis(x):
    c,h,r,m=pt.vest(x,'e8f020','c85a1c',.10,.10,.7,rag=False);P=x['C'];isarm,at,u,v=pt._bodyuv(x);b=(~isarm)&((np.abs(P[:,1]-2.2)<.17)|(np.abs(P[:,1]-3.3)<.17)|((np.abs(np.abs(P[:,0])-.85)<.14)&(P[:,1]>3.3)));e=(~isarm)&((np.abs(P[:,1]-2.2)<.24)|(np.abs(P[:,1]-3.3)<.24))&~b;c=pt.mix(c,pt.hx('c8ccd0'),b*1.);c=pt.mix(c,pt.hx('f07020'),e*1.);r=np.where(b,.25,r);return c,h+b*.0012,r,m
# 13 ------- La Trapera: abrigo de pelo, trenzas, gafas; manda a la banda
def trapera():
    sp=base('trapera',113,1.72,**sk('lila',lips='6a1050'),gender='female',muscle=.6,weight=.5,expr={'mouth-pursing':.3,'eyebrows-*-down':.5},lip_k=1.,hair=('d8c040','f0e070','fff8c0'),haircol='b09a30',brow=dict(col='4a2a40',thick=.8),shoes=dict(col='d8b840',sole='1a1a1a',shaft='d8b840',rough=.25),
      paint=dict(top=lambda x:furcoat(x,'e8e0f0','5a1a6a'),pants=lambda x:pt.cloth(x,'1a1a20',.006,.28),coll=pt.fuzzy('5a1a6a',.003,.5)))
    c=Char(sp);dress(c,1.95,.04,hem=.1,baggy=0.,shoe_h=.17,cuff=.012);c.scalp(lo=6.9,off=.010);ponytail(c,2,.40,.021);c.brows(.8);c.glasses('sport',.024,('401050',.05,.3),('d8b840',.2,1.),.0026)
    th=np.linspace(-np.pi,np.pi,24,endpoint=False);nk=c.J['neck'];rr=.115-.012*np.cos(th);P=np.stack([np.sin(th)*rr*1.1,nk[1]-.03*np.cos(th)-.01,c.axz+np.cos(th)*rr],1);c.tube(P,.045,R_SCARF,c.bw(24,chest=.8,neck=.2),'coll',ns=10,closed=True,noise_amp=.008);c.chain(.1,.2,34,.010);return c
def furcoat(x,a,b):
    P=x['P'];C_=x['C'];n1=pt.noise(P*np.array([1,.35,1]),95,3,3);n2=pt.noise(P,8,4,2);c=pt.full(len(P),a)*(.45+.6*n1+.25*n2)[:,None];sp=(pt.noise(P,17,8,2)>.62);c=pt.mix(c,pt.hx(b),sp*.85);X=np.abs(C_[:,0]);o=(X<.38)&(C_[:,2]>.3);c=pt.mix(c,pt.hx('1a1a20'),o*1.);return c,(n1-.5)*.006+(~o)*.008,np.where(o,.4,.95),np.zeros(len(P))
# 14 ------- El Portero: abrigo de cuero, gafas, bloquea y agarra
def portero():
    sp=base('portero',114,1.94,**sk('gris'),head=1.12,muscle=1.,weight=.66,face={'head/head-square':.8,'chin/chin-width-incr':.7,'neck/neck-scale-horiz-incr':.7},expr={'mouth-depression':.5,'eyebrows-*-down':.6},bald=1,shoes=dict(col='101012',sole='101012',rough=.25,lace='101012'),gloves=dict(col='101012',open=0),
      paint=dict(top=lambda x:coat(x,'1a1614'),pants=lambda x:pt.cloth(x,'16161a',.006,.8),skirt=pt.leather('1a1614',.32)))
    c=Char(sp);dress(c,1.95,.018,baggy=.012);c.skirt(c.J['hips'][1]+.12,.42,R_SK,'skirt',flare=.09,folds=5,front_open=.16);c.glasses('sport',.024,('08080a',.05,0),('101012',.3,0),.003);horns2(c,.05,.02,out=.4);c.brows(1.3);belt(c,'101012',w=.026);c.chain(.1,.05,30,.005,('d0d0d8',.25,1.));return c
def coat(x,col):
    c,h,r,m=pt.leather(col,.32)(x);P=x['C'];X=np.abs(P[:,0]);isarm,at,u,v=pt._bodyuv(x);f=(P[:,2]>.3)&~isarm;o=f&(X<.02+.17*(P[:,1]-2.6));c=pt.mix(c,pt.hx('8a1820'),o*1.);tie=f&(X<.09)&(P[:,1]>2.4);c=pt.mix(c,pt.hx('101012'),tie*1.);l=f&(np.abs(X-.10-.17*(P[:,1]-2.6)-.12)<.10)&(P[:,1]>2.4);h+=l*.005+(~o)*.004+(pt.noise(P*np.array([1,2,1]),1.8,3,2)-.5)*.008;return c,h,np.where(o,.7,r),m
# 15 ------- El Petardos: chubasquero amarillo, goggles, tira petardos
def petardos():
    sp=base('petardos',115,1.52,**sk('turq'),head=1.4,muscle=.5,weight=.55,face={'nose/nose-scale-vert-incr':.8,'nose/nose-point-up':.8,'mouth/mouth-scale-horiz-incr':.8},expr=GRIN,hair=('e05010','ff8020','ffd060'),haircol='c04010',shoes=dict(col='c81820',sole='101010',shaft='c81820',lace='c81820',toe='c81820',rough=.2),
      paint=dict(top=lambda x:rain(x),pants=lambda x:pt.denim(x,'3a4a68',.6),hoodp=pt.plain('f0c818',.28,.0008,14),strap=pt.leather('5a3418')))
    c=Char(sp);dress(c,1.9,.03,hem=.2,cuff=.018,baggy=.02,shoe_h=.17);hood(c,up=False);c.scalp(lo=6.9,off=lambda P:.012+.05*smooth_step(7.5,8.3,P[:,1]),noise_amp=.03);c.glasses('round',.030,('ff9020',.06,.2),('3a3430',.35,.8),.006,wide=1.0);c.brows(1.5)
    red=c.swatch('d81820',.6)
    for i in range(7): q=c.pt(np.array([-1.0+i*.33]),np.array([c.J['spine'][1]+.10+.02*i*0]),.03)[0];c.tube(np.array([q-[0,.04,0],q,q+[0,.04,0]]),.013,(red[0]-.005,red[1]-.005,.01,.01),c.bw(3,spine=1),'sw',ns=7)
    belt(c,'5a3418',yy=.19,off=.022,w=.02);return c
def rain(x):
    c,h,r,m=pt.cloth(x,'f0c818',.012,.28,1.5);P=x['C'];X=np.abs(P[:,0]);z=(X<.05)&(P[:,2]>.3);b=(np.abs(X-.2)<.045)&(P[:,2]>.3)&((P[:,1]*1.6%1)<.2);c=pt.mix(c,pt.hx('8a6a10'),z*.7);c=pt.mix(c,pt.hx('202020'),b*1.);return c,h+b*.003,r,m
ENEMIES=[chandal,gorrilla,plumas,especiero,babuchas,cresta,pingo,mole,patines,karateka,renonija,currante,trapera,portero,petardos]
# ================================================================ JEFES
def turronero():
    sp=base('turronero',201,2.15,**sk('tierra'),head=1.15,hands=1.45,muscle=1.,weight=1.,age=.55,face={'head/head-fat-incr':.9,'cheek/*-cheek-volume-incr':1.,'nose/nose-volume-incr':1.,'stomach/stomach-pregnant-incr':.5,'torso/torso-scale-horiz-incr':.8},expr=GRIN,glow='ffb020',iris='ffb020',brow=dict(col='5a3a1a',thick=2.,strand=('4a2c12','7a4e24','a87840')),beard=dict(col='5a3a1a',den=.5),beardhair=('4a2c12','7a4e24','b88a50'),shoes=dict(col='3a2414',sole='1a1a1a',shaft='3a2414'),gloves=dict(col='e8d8b8',open=0),
      paint=dict(top=lambda x:baker(x),pants=lambda x:tartan(x,'e8e2d4','3a4a6a','e8e2d4'),capp=pt.plain('f4f0e6',.9,.002,18),skirt=apron))
    c=Char(sp);dress(c,1.3,.02,baggy=.03,shoe_h=.13);belt(c,'5a3418',w=.03,off=.03);c.skirt(c.J['hips'][1]+.16,.60,R_SK,'skirt',off=.035,flare=.05,front_open=0.0)
    c.scalp(7.1,.004);k=c.sp['head']/1.13*c.sp['scale'];hd=c.J['head'];th=np.linspace(-np.pi,np.pi,24,endpoint=False);P=c.pt(th,hd[1]+.11*k,.012);c.tube(P,.022*k,R_TRIM,c.bw(24,head=1),'capp',closed=True,ns=8);c.ball(hd+np.array([0,.235,-.01])*k,.15*k,R_HAT,{'head':.6,'hat1':.4},'capp',sq=(1.05,.62,1.05),amp=.35,nu=20,nv=12)
    c.tufts(cg.beardmask(C)*(1-M_LIP)*(y>6.66)*(AX<.42),130,.075,.009,dirv=lambda P,N:np.c_[np.sign(P[:,0])*1.,-.15+0*P[:,0],0*P[:,0]],nmix=.3,seed=4,K=4);c.brows(2.,L=.02);horns2(c,.09,.024,out=1.4,x=.5);return c
def apron(x):
    uv=x['uv'];u=(uv[:,0]-R_SK[0])/R_SK[2];v=(uv[:,1]-R_SK[1])/R_SK[3];P=x['P'];a=pt.noise(P,7,3,3);c=pt.full(len(u),'f0ead8')*(.7+.4*a)[:,None];s=pt.noise(P,4.5,12,3);c=pt.mix(c,pt.hx('8a4a18'),ss(.55,.7,s)*.75);c=pt.mix(c,pt.hx('b01820'),(v>.93)*1.);return c,(a-.5)*.008,np.full(len(u),.9),np.zeros(len(u))
def baker(x):
    c,h,r,m=pt.stripes(x,['f0ead8','f0ead8','f0ead8','c03038'],.02,True,.9);P=x['C'];s=pt.noise(P,1.6,12,3);c=pt.mix(c,pt.hx('8a4a18'),ss(.56,.7,s)*.7);return c,h,r,m
def escarcha():
    sp=base('escarcha',202,1.98,skin='b8d4ec',skin_red='6a9ad8',lips='3a62b8',lip_k=1.,eyeshade='3a5aa0',eyeshade_k=.9,redness=.6,gender='female',head=1.10,hands=1.15,muscle=.85,weight=.42,expr={'eyebrows-*-down':.7,'mouth-corner-puller':.3},glow='80f0ff',iris='80f0ff',hair=('8ab8e8','c8e4ff','ffffff'),haircol='a0c8f0',brow=dict(col='5a8ac8',thick=.9,strand=('5a8ac8','a0c8f0','ffffff')),shoes=dict(col='d0e4f8',sole='6a8ab8',shaft='d0e4f8',rough=.15),horncol='b8e4ff',
      paint=dict(top=lambda x:ice(x),pants=lambda x:pt.cloth(x,'2a4a8a',.005,.4),skirt=gown,horn=icep,coll=pt.fuzzy('eef6ff',.004,.6)))
    c=Char(sp);dress(c,1.95,.004,hem=.6,baggy=.0,shoe_h=.17,neck=5.6);c.skirt(c.J['hips'][1]+.14,.16,R_SK,'skirt',flare=.20,folds=11,front_open=.55);c.longhair(.50,.02,1.6,.035,130,.80,.024,.12,seed=5,curl=.012,frizz=.002);c.scalp(lo=6.9,off=.014)
    k=c.sp['head']/1.13*c.sp['scale']
    for i,a in enumerate(np.linspace(-1.35,1.35,9)): p,n=c.headpt(np.sin(a)*.62,7.95+.2*np.cos(a),.75*np.cos(a)+.1);c.horn(p-[0,.01,0],[[np.sin(a)*.5,1,.1],[np.sin(a)*.3,1,-.05]],.10+.12*np.cos(a),.013,R_BRD,paint='horn',ns=5,K=4)
    for s in(1,-1):
        for i in range(5): p=c.J['arm'+('L' if s>0 else 'R')]+np.array([s*(.00+.025*i),.055-.012*i,.03-.03*i]);c.horn(p,[[s*(.4+.25*i),1,-.2],[s*(.4+.25*i),1,-.3]],.15-.012*i,.020,R_BRD,bone='cla'+('L' if s>0 else 'R'),paint='horn',ns=5,K=4)
    th=np.linspace(-np.pi,np.pi,24,endpoint=False);nk=c.J['neck'];rr=.12-.012*np.cos(th);P=np.stack([np.sin(th)*rr*1.15,nk[1]-.035*np.cos(th)-.02,c.axz+np.cos(th)*rr],1);c.tube(P,.042,R_SCARF,c.bw(24,chest=.9,neck=.1),'coll',ns=10,closed=True,noise_amp=.008);c.brows(.9);return c
def icep(x): P=x['P'];n=len(P);a=pt.noise(P,40,3,3);return pt.full(n,'9ad8ff')*(.7+.6*a)[:,None],(a-.5)*.003,np.full(n,.08),np.zeros(n),pt.full(n,'1a4a70')*(.3+a)[:,None]
def ice(x):
    P=x['C'];n=len(P);a=pt.noise(P,2.4,3,3);cell=np.abs(pt.noise(P,1.6,7,2)-.5);e=np.exp(-(cell/.03)**2);c=pt.mix(pt.full(n,'5a94d8'),pt.hx('e8f8ff'),np.clip(a*1.2-.2+e,0,1));return c,-e*.004+(a-.5)*.006,np.full(n,.14),np.zeros(n)
def gown(x):
    uv=x['uv'];v=(uv[:,1]-R_SK[1])/R_SK[3];u=(uv[:,0]-R_SK[0])/R_SK[2];P=x['P'];n=len(P);a=pt.noise(P,14,3,3);sp=pt.noise(P,150,5,1)>.86;c=pt.mix(pt.full(n,'2a5ab0'),pt.hx('e4f4ff'),np.clip(v*1.15+(a-.5)*.7,0,1));c=pt.mix(c,np.ones(3),sp*.8);return c,(a-.5)*.004,np.full(n,.3),np.zeros(n)
def percebe():
    sp=base('percebe',203,2.02,**sk('turq'),head=1.18,hands=1.35,muscle=.95,weight=.72,age=.8,face={'nose/nose-scale-vert-incr':1.,'nose/nose-volume-incr':.8,'head/head-rectangular':.5},expr=ANG,wrinkles=1.,glow='60ffb0',iris='60ffb0',hair=('16342e','2a5a4e','5a9a86'),haircol='16342e',brow=dict(col='16342e',thick=2.,strand=('16342e','2a5a4e','5a9a86')),beard=dict(col='16342e',den=1.,w=.04),beardhair=('16342e','2a5a4e','6ab09a'),shoes=dict(col='2a1a10',sole='101010',shaft='2a1a10'),horncol='c8b490',
      paint=dict(top=lambda x:navy(x),pants=lambda x:pt.stripes(x,['e4dcc8','8a2a2a'],.03,True),skirt=lambda x:pt.plain('1c2a4a',.8,.003,20)(x),capp=pt.plain('141c30',.7,.0015,30),coll=pt.plain('c8a030',.35,.001,60,1.)))
    c=Char(sp);dress(c,1.95,.022,baggy=.03,shoe_h=.19,cuff=.02);c.skirt(c.J['hips'][1]+.12,.38,R_SK,'skirt',flare=.11,folds=6,front_open=.3);belt(c,'5a2a14',w=.045,off=.03);c.longhair(.26,.02,1.8,.03,90,1.0,.026,.08,seed=8,curl=.02);m=cg.beardmask(C,.03)*(1-M_LIP);c.tufts(m*(y<6.8),330,.12,.012,seed=2,K=5,curl=.12);c.tufts(m*(y>6.7)*(AX<.4),90,.05,.008,dirv=lambda P,N:np.c_[np.sign(P[:,0])*.9,-.6+0*P[:,0],0*P[:,0]],nmix=.4,seed=4)
    # tricornio
    k=c.sp['head']/1.13*c.sp['scale'];hd=c.J['head'];c.capshell((y>7.78)&(M_EAR<.02),lambda P:.02+.02*smooth_step(7.8,8.3,P[:,1]),R_HAT,'capp',smooth=8);n=36;th=np.linspace(-np.pi,np.pi,n+1);P0=c.pt(th,hd[1]+.105*k,.014);up=.035+.085*np.abs(np.cos(th*1.5+0))**1.2;out=.075+.03*np.abs(np.sin(th*1.5));P1=P0+np.stack([np.sin(th)*out,up,np.cos(th)*out],1)*k;V=np.concatenate([P0,(P0+P1)/2+np.array([0,-.012*k,0]),P1]);F=np.array([[a*(n+1)+b,(a+1)*(n+1)+b,(a+1)*(n+1)+b+1,a*(n+1)+b+1] for a in range(2) for b in range(n)]);N=normals(V,F);U=np.c_[R_HAT[0]+R_HAT[2]*(.05+.9*np.tile(np.linspace(0,1,n+1),3)),R_HAT[1]+R_HAT[3]*(.55+.4*np.repeat([0,.5,1],n+1))]
    F2=np.concatenate([F,F[:,::-1]+len(V)]);c.add(Part(np.concatenate([V,V-N*.006]),F2,np.tile(U,(2,1)),F2,c.bw(2*len(V),head=1),'H','capp',kind='acc',N=np.concatenate([N,-N])));c.tube(P1[:-1],.006*k,R_SCARF,c.bw(n,head=1),'coll',ns=6,closed=True);c.brows(2.,L=.02)
    for i in range(9): rng=np.random.default_rng(i);s=1 if i%2 else -1;p=c.J['arm'+('L' if s>0 else 'R')]+np.array([s*rng.uniform(-.05,.05),.065,rng.uniform(-.06,.06)]);c.horn(p,[[s*.3,1,0],[s*.1,1,0]],rng.uniform(.03,.06),.018,R_BRD,bone='cla'+('L' if s>0 else 'R'),ns=6,K=4)
    return c
def navy(x):
    c,h,r,m=pt.cloth(x,'1c2a4a',.009,.8);P=x['C'];X=np.abs(P[:,0]);isarm,at,u,v=pt._bodyuv(x);f=(P[:,2]>.3)&~isarm;o=f&(X<.30);c=pt.mix(c,pt.hx('e4dcc8')*(.8+.2*np.sin(P[:,1]*20))[:,None],o*1.);g=(f&(np.abs(X-.36)<.05))|(isarm&(np.abs(at-1.72)<.03))|(isarm&(np.abs(at-1.60)<.02));b=f&(np.hypot(X-.55,((P[:,1]*2)%1-.5)/2)<.075);k=g|b;c=pt.mix(c,pt.hx('d8a830'),k*1.);return c,h+k*.003+(~o)*.003,np.where(k,.3,r),np.where(k,1.,0)
def carbonilla():
    def coal(x,c,h,r,k):
        P=x['C'];n=len(P);a=pt.noise(P,3.2,3,3);cr=np.abs(pt.noise(P,1.7,9,2)-.5);e=np.exp(-(cr/.022)**2);b=np.floor(pt.noise(P,2.6,21,1)*7)/7;c=pt.full(n,'1c1a1c')*(.5+.9*b)[:,None];c=pt.mix(c,pt.hx('ff6a10'),e*.95);x['em']=pt.full(n,'ff5a08')*(e*(.6+.6*a))[:,None];return c,b*.018-e*.008+(a-.5)*.006,np.full(n,.55)
    sp=base('carbonilla',204,2.10,skin='2a282a',head=1.10,hands=1.6,muscle=1.,weight=.82,face={'head/head-square':1.,'chin/chin-width-incr':1.,'torso/torso-scale-horiz-incr':1.,'torso/torso-vshape-incr':.8,'eyebrows/eyebrows-trans-forward':1.},expr=ANG,glow='ffc040',iris='ffc040',bald=1,teeth='ffa030',shoes=None,skinfx=coal,horncol='2a2628',
      sculpt=lambda V,C_:V+cg.normals(V,BF)*((np.floor(pt.noise(C_,1.5,5,2)*6)/6-.4)*.35*(np.arange(NV)<13380)*(1-smooth_step(.6,1.2,C_[:,2])*(C_[:,1]>6.3)))[:,None],paint=dict(skin=lambda x:(lambda q:(q[0],q[1],q[2],q[3],x.get('em',q[0]*0)))(pt.skin(x)),pants=lambda x:pt.denim(x,'3a2a20',.3)))
    c=Char(sp);dress(c,top=False,shorts=-4.6,baggy=.012);belt(c,'3a2414',w=.035);horns2(c,.10,.03,out=1.2)
    for s in(1,-1):
        for i in range(6): rng=np.random.default_rng(i+9*(s>0));p=c.J['arm'+('L' if s>0 else 'R')]+np.array([s*rng.uniform(-.06,.07),.06,rng.uniform(-.09,.07)]);c.horn(p,[[s*.5,1,rng.uniform(-.5,.3)]]*2,rng.uniform(.08,.17),.036,R_BRD,bone='cla'+('L' if s>0 else 'R'),ns=5,K=3)
    c.chain(.1,.2,26,.018,('5a5a60',.4,1.));return c
def snout(amt=.75,w=.55):
    def f(V,C_):
        d=C_-np.array([0,6.85,1.35]);k=np.exp(-((d[:,0]/w)**2+(d[:,1]/.42)**2))*smooth_step(.55,1.4,C_[:,2])*(C_[:,1]>6);V=V.copy();V[:,2]+=k*amt;V[:,1]-=k*amt*.10;return V
    return f
def fur(cols,f=26):
    def g(x):
        P=x['P'];n=len(P);a=pt.noise(P*np.array([1,.3,1]),f*4,3,3);b=pt.noise(P,7,4,2);c=pt.mix(pt.full(n,cols[0]),pt.hx(cols[1]),np.clip(a*1.3-.15+(b-.5)*.8,0,1));return c,(a-.5)*.007,np.full(n,.95),np.zeros(n)
    return g
def rodolfo():
    def fx(x,c,h,r,k):
        q=fur(('3a2416','7a5030'))(x);n=np.exp(-(((x['C'][:,0])/.20)**2+((x['C'][:,1]-6.97)/.13)**2))*(x['C'][:,2]>1.42);c=pt.mix(q[0],pt.hx('ff1808'),np.clip(n*1.8,0,1));mz=np.exp(-((x['C'][:,1]-6.6)/.3)**2)*(x['C'][:,2]>1.1)*(1-n);c=pt.mix(c,pt.hx('c8a888'),mz*.6);x['em']=pt.full(len(n),'ff1406')*np.clip(n*1.6,0,1)[:,None];return c,q[1]*(1-n),np.where(n>.4,.15,.9)
    sp=base('rodolfo',205,2.12,skin='5a3a22',head=1.22,hands=1.35,muscle=1.,weight=.60,face={'torso/torso-vshape-incr':1.,'torso/torso-scale-horiz-incr':.8,'nose/nose-volume-incr':1.,'nose/nose-scale-horiz-incr':1.},expr=ANG,glow='ff3010',iris='ff3010',bald=1,shoes=dict(col='1a1410',sole='0a0a0a',shaft='3a2416',toe='1a1410',rough=.3),sculpt=snout(.85),skinfx=fx,horncol='9a7448',hair=('24140a','4a2c18','8a6038'),haircol='24140a',brow=dict(col='24140a',thick=2.,strand=('24140a','4a2c18','8a6038')),
      paint=dict(skin=lambda x:(lambda q:(q[0],q[1],q[2],q[3],x.get('em',q[0]*0)))(pt.skin(x)),pants=lambda x:pt.cloth(x,'5a1018',.012,.9),coll=pt.leather('5a1018',.5),strap=pt.leather('4a1014',.45)))
    c=Char(sp);dress(c,top=False,baggy=.02,shoe_h=.16);antlers(c,.36,.024,spread=.9);belt(c,'1a1410',w=.045,buckle='d8a830');c.tufts((y>4.2)*(y<6.3)*(ARM<.7)*1.,420,.085,.016,dirv=(0,-1,.1),rect=R_HAIR,K=4,seed=3,paint='hair',nmix=.55,morph=False,kind='acc');c.brows(2.,L=.022);c.chain(.12,.10,22,.016,('d8a830',.25,1.));return c
def krampus():
    def fx(x,c,h,r,k):
        P=x['C'];a=k['n1'];b=k['n2'];c=c*(.55+.75*a)[:,None];v=np.exp(-(np.abs(pt.noise(P,3.,33,2)-.5)/.02)**2);c=pt.mix(c,pt.hx('2a0a14'),v*.45);nl=0;return c,h-v*.001+(k['n3']-.5)*.0016,np.clip(r-.08,.2,1)
    sp=base('krampus',301,2.45,skin='7a3a3a',skin_red='4a0e14',lips='2a0a0e',eyeshade='100406',eyeshade_k=1.2,redness=1.,head=1.14,hands=1.5,muscle=1.,weight=.58,age=.95,wrinkles=1.6,face={'torso/torso-vshape-incr':1.,'torso/torso-scale-horiz-incr':1.,'chin/chin-prominent-incr':1.,'chin/chin-height-incr':.9,'chin/chin-width-decr':.7,'nose/nose-hump-incr':1.,'nose/nose-scale-vert-incr':1.,'nose/nose-point-down':1.,'cheek/*-cheek-bones-incr':1.,'cheek/*-cheek-volume-decr':1.,'mouth/mouth-scale-horiz-incr':1.,'eyebrows/eyebrows-trans-forward':1.,'eyebrows/eyebrows-angle-down':1.,'head/head-triangular':.4},
      expr={'eyebrows-*-down':1.1,'nose-compression':.8,'mouth-corner-puller':.7,'mouth-part-later':.9,'mouth-retraction':.5,'mouth-open':.25},glow='ffd820',iris='ffb010',slit=True,teeth='c8b070',bald=1,shoes=dict(col='14100e',sole='0a0808',toe='14100e',lace='14100e',shaft='1a1210',rough=.3),sculpt=snout(.32,.5),skinfx=fx,horncol='2a211c',horn_rings=900,hair=('0c0808','2a1a18','5a3a34'),haircol='0c0808',brow=dict(col='0c0808',thick=2.4,strand=('0c0808','2a1a18','5a3a34')),beard=dict(col='140c0c',den=.7),beardhair=('0c0808','2a1a18','6a4a42'),
      paint=dict(pants=fur(('140e0c','4a322a')),tongue=pt.plain('c01828',.18,.002,50),strap=pt.leather('2a1a12',.5)))
    c=Char(sp);dress(c,top=False,baggy=.03,shoe_h=.12);k=c.sp['head']*c.sp['scale']
    for s in(1,-1):
        p,_=c.headpt(s*.38,8.05,.70);c.horn(p-[0,.015,0],[[s*.35,1,.45],[s*.7,1,-.2],[s*.8,.5,-1],[s*.4,.1,-1.1],[s*.2,.8,-.5]],.52,.036,R_BRD,ns=12,K=22);p,_=c.headpt(s*.5,7.9,.35);c.horn(p-[0,.01,0],[[s*1,.6,.2],[s*1,.2,.6],[s*.2,-.4,1.]],.20,.020,R_BRD,K=10)
    hm=lambda m:np.clip(m,0,1)*1.
    c.tufts(hm((y<.9)*(y>-7.4)*(ARM<.3)*(1.+.8*(y<-4))),520,.13,.026,dirv=(0,-1,-.1),rect=R_HAIR,K=4,seed=3,paint='hair',nmix=.42,morph=False,kind='acc');c.tufts(hm((y>4.6)*(y<6.6)*(ARM<.95)*(1-.8*(C[:,2]>.6)*(y<5.2))),380,.18,.028,dirv=lambda P,N:np.c_[np.sign(P[:,0])*.35,-1+0*P[:,0],-.25+0*P[:,0]],rect=R_HAIR,K=5,seed=5,paint='hair',nmix=.6,morph=False,kind='acc');c.tufts(hm((ARM>.5)*(AT>.9)*(AT<1.85)),170,.09,.020,dirv=lambda P,N:np.c_[np.sign(P[:,0])*.5,-1+0*P[:,0],-.2+0*P[:,0]],rect=R_HAIR,K=4,seed=6,paint='hair',nmix=.4,morph=False,kind='acc')
    c.longhair(.34,.022,1.6,.05,90,1.05,.028,.12,seed=5,curl=.015,frizz=.006);c.scalp(6.9,.012,noise_amp=.012);c.tufts(cg.beardmask(C)*(1-M_LIP)*(y<6.6),150,.17,.012,seed=2,K=5,nmix=.35);c.brows(2.4,n=18,L=.026)
    # lengua, garras y colmillos
    m=c.J['jaw'];tp=c.V[np.where((M_LIP>.4)&(AX<.05)&(y<6.6))[0]].mean(0);t=np.linspace(0,1,14);P=tp+np.stack([.02*np.sin(t*5),.012-.02*t-.24*t**1.7,-.05+.13*np.sin(np.clip(t*2.4,0,1.57))-.05*t**2],1)*k/1.3;c.tube(P,.021*k/1.3*np.interp(t,[0,.6,1],[1,.8,.25]),R_SCARF,c.bw(14,jaw=1),'tongue',ns=8,flat=1.5,kind='acc',up=np.array([0,0,1.]))
    cl=c.swatch('1a1412',.25);r=lambda q:(q[0]-.004,q[1]-.004,.008,.008)
    for s,sg in(('L',1),('R',-1)):
        for f in('thumb','idx','mid','ring','pin'):
            a,b=c.J[f+'1'+s],c.J[f+'2'+s];d=(b-a)/np.linalg.norm(b-a);nm={'thumb':'finger1-3','idx':'finger2-3','mid':'finger3-3','ring':'finger4-3','pin':'finger5-3'}[f]+'.'+s;e=c.V[mh.skel()['joints'][nm+'____tail']].mean(0);d=(e-b)/np.linalg.norm(e-b);c.horn(e-d*.012,[d,d*.8+np.array([0,-.5,.1])],.075/k*1.3*1.0,.010,r(cl),bone=f+'2'+s,paint='sw',ns=6,K=5)
        tt=c.swatch('d8c890',.25);p,_=c.headpt(sg*.13,6.63,1.5);c.horn(p+np.array([0,.004,-.006]),[[0,-1,.12],[0,-1,-.1]],.034,.007,r(tt),bone='head',paint='sw',ns=6,K=5);p,_=c.headpt(sg*.17,6.57,1.45);c.horn(p+np.array([0,-.006,-.006]),[[0,1,.12],[0,1,-.1]],.040,.008,r(tt),bone='jaw',paint='sw',ns=6,K=5)
    for w,(ya,yb) in enumerate(((.05,.30),(.30,.02))):
        a=np.linspace(-np.pi,np.pi,60,endpoint=False);yy=c.J['spine'][1]+(ya+yb)/2+(ya-yb)/2*np.sin(a);P=c.pt(a,yy,.03);q=c.swatch('4a4648',.38,1.);c.tube(P,.013*(1+.45*np.cos(np.arange(60)*np.pi)),r(q),c.bw(60,spine=.5,chest=.5),'sw',ns=6,closed=True,kind='acc')
    belt(c,'2a1a12',w=.05,buckle=None);b=c.swatch('c89018',.25,1.)
    for a in(-.5,-.17,.17,.5): p=c.pt(np.array([a]),np.array([c.J['hips'][1]+.03]),.05)[0];c.ball(p,.032,r(b),{'hips':1},'sw',nu=10,nv=7)
    return c
def papanoel():
    sp=dict(name='papanoel',seed=401,tall=1.82,head=1.20,hands=1.2,hat=True,muscle=.6,weight=.98,age=.92,wrinkles=1.,skin='e0ab8e',skin_red='d0604c',redness=1.1,lips='b8605a',face={'head/head-fat-incr':.6,'head/head-round':.5,'cheek/*-cheek-volume-incr':.9,'nose/nose-volume-incr':.8,'nose/nose-scale-horiz-incr':.5,'stomach/stomach-pregnant-incr':.8,'torso/torso-scale-depth-incr':.5},expr={'mouth-corner-puller':.7,'eyebrows-*-inner-up':.3},iris='4a86b8',sculpt=belly,haircol='e8e6e0',hair=('b8b6b0','e8e6e0','ffffff'),brow=dict(col='f0eee8',thick=1.8,strand=('d0cec8','f0eee8','ffffff')),beard=dict(col='eceae4',den=1.,w=.03),beardhair=('c8c6c0','f0eee8','ffffff'),shoes=dict(col='14120f',sole='0a0a0a',shaft='14120f',lace='14120f',rough=.22),gloves=dict(col='1a1816',open=0),
      paint=dict(top=lambda x:santa(x),pants=lambda x:pt.cloth(x,'b0141c',.012,.92),skirt=santask))
    c=Char(sp);dress(c,1.95,.022,baggy=.04,shoe_h=.22);c.skirt(c.J['hips'][1]+.13,.66,R_SK,'skirt',flare=.06,folds=6,amp=.01);belt(c,'14120f',w=.045,off=.035,buckle='e0b030')
    for s in 'LR': a,b=c.J['fore'+s],c.J['hand'+s];p=a+(b-a)*.93;d=(b-a)/np.linalg.norm(b-a);u=np.cross(d,[0,0,1.]);u/=np.linalg.norm(u);v=np.cross(d,u);th=np.linspace(0,2*np.pi,14,endpoint=False);P=p+(np.cos(th)[:,None]*u+np.sin(th)[:,None]*v)*.052;c.tube(P,.024,R_TRIM,c.bw(14,**{'fore'+s:1}),'trim',ns=8,closed=True,noise_amp=.004,up=d)
    th=np.linspace(-np.pi,np.pi,24,endpoint=False);nk=c.J['neck'];rr=.115-.012*np.cos(th);P=np.stack([np.sin(th)*rr*1.1,nk[1]-.035*np.cos(th)-.015,c.axz+np.cos(th)*rr],1);c.tube(P,.036,R_TRIM,c.bw(24,chest=.8,neck=.2),'trim',ns=9,closed=True,noise_amp=.006)
    c.longhair(.17,.016,1.6,.03,80,.95,.024,.08,seed=3,curl=.012);m=cg.beardmask(C,.03)*(1-M_LIP);c.tufts(m*(y<6.75),420,.15,.013,seed=2,K=6,curl=.08,nmix=.45,dirv=(0,-1,.12));c.tufts(m*(y>6.68)*(AX<.36),130,.055,.009,dirv=lambda P,N:np.c_[np.sign(P[:,0])*1.,-.45+0*P[:,0],0*P[:,0]],nmix=.35,seed=4,K=4,curl=.1);c.brows(1.9,L=.020);c.santahat(1,y0=.104);c.glasses('round',.0215,frame=('d8a830',.2,1.),thick=.0014,clear=True,drop=.012);return c
def belly(V,C_):
    k=np.exp(-((C_[:,1]-2.1)/1.7)**2)*smooth_step(-.6,.9,C_[:,2])*(ARM<.5)*(LEG<.8);V=V.copy();V[:,2]+=k*1.15;V[:,0]*=1+.16*np.exp(-((C_[:,1]-2.0)/1.8)**2)*(ARM<.5);return V
def santa(x):
    c,h,r,m=pt.cloth(x,'b0141c',.010,.92,1.6,.0008);P=x['C'];X=np.abs(P[:,0]);f=(X<.24)&(P[:,2]>.3);q=pt.fuzzy('f4f1ea',.002,.66)(x);c=np.where(f[:,None],q[0],c);return c,np.where(f,q[1]+.008,h),r,m
def santask(x):
    uv=x['uv'];v=(uv[:,1]-R_SK[1])/R_SK[3];u=(uv[:,0]-R_SK[0])/R_SK[2];q=pt.fuzzy('f4f1ea',.002,.66)(x);k=(v>.80)|(np.abs(u-.5)<.035);k2=(v>.80)|(u<.035)|(u>.965);P=x['P'];a=pt.noise(P,9,3,3);c=pt.full(len(u),'b0141c')*(.65+.5*a)[:,None];return np.where(k2[:,None],q[0],c),np.where(k2,q[1]+.006,(a-.5)*.007),np.full(len(u),.93),np.zeros(len(u))
BOSSES=[turronero,escarcha,percebe,carbonilla,rodolfo,krampus,papanoel]
ALL={f.__name__:f for f in ENEMIES+BOSSES}
if __name__=='__main__':
    import os,time
    out=sys.argv[1];S=int(sys.argv[2])
    for n in(sys.argv[3:] or ALL): t=time.time();c=ALL[n]();st=c.finish(f"{out}/{c.sp['name']}.glb",S);print(n,sum(st.values()),st,round(time.time()-t,1),flush=True)
