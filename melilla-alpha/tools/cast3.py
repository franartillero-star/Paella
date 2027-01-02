"""Reparto de MELILLA ALPHA: disenos propios de juego de lucha de los 90. Color plano por material (sin texturas), cuerpos heroicos,
manos y pies grandes, y rasgos de la cara dibujados con trazo grueso para que se lean en pixel art."""
from cast import *
import cast as K0
hx=pt.hx;full=pt.full;mix=pt.mix
def Z(x):return np.zeros(len(x['P']))
def fl(x,c):n=len(x['P']);return (c if isinstance(c,np.ndarray) and c.ndim==2 else full(n,c)),np.zeros(n),np.full(n,.8),np.zeros(n)
def solid(col):return lambda x:fl(x,col)
def layer(x,c,*ks):
    c=c if isinstance(c,np.ndarray) else full(len(x['P']),c)
    for k,col in ks:c=mix(c,hx(col),k*1.)
    return fl(x,c)
def skin(x):
    s=x['s'].sp;C=x['C'];I=x['I'];n=len(C);X=np.abs(C[:,0]);yy=C[:,1];z=C[:,2];base=hx(s['skin']);c=full(n,s['skin']);dk=base*np.array([.70,.52,.50])
    lip=np.clip(I(cg.M_LIP),0,1);hand=I(cg.HAND);ear=I(cg.M_EAR);c=mix(c,hx(s.get('lips','b05a48')),(lip>.45)*s.get('lip_k',.8))
    b=s.get('beard')
    if b:c=mix(c,hx(b['col']),((cg.beardmask(C,b.get('w',0))*(1-lip)*(hand<.01)*(yy>5.9))>.5)*b.get('den',1.))
    if s.get('stubble'):c=mix(c,hx(s['stubble']),((cg.beardmask(C,0)*(1-lip)*(hand<.01)*(yy>5.9))>.5)*.35)
    ml=(np.abs(yy-6.605)<.020)&(X<.27)&(z>1.1);c=mix(c,hx('5a1c18'),ml*1.)
    ex=np.hypot((X-.33)/.31,(yy-7.27)/.15);c=mix(c,dk,((ex<1.25)&(z>.7)&(yy>7.22))*.8)
    br=s.get('brow',{});cx=np.clip((X-.10)/.48,0,1);cy=7.50+.10*cx-.02*np.sin(cx*3.1);c=mix(c,hx(br.get('col','2a1c14')),((np.abs(yy-cy)<.052*br.get('thick',1.3))&(X>.08)&(X<.64)&(z>.6))*1.)
    c=mix(c,dk,((X>.04)&(X<.15)&(np.abs(yy-6.90)<.035)&(z>1.2))*1.)
    if s.get('bald') is None:
        hl=np.interp(z,[-1.2,-.3,.2,.55,.9,1.3],[6.5,6.8,7.45,7.65,7.75,7.88]);c=mix(c,hx(s.get('hair',('2a1c12',)*3)[0]),((yy>hl+.03)&(ear<.02)&(yy>6.4))*1.)
    at=cg.armt(C);arm=I(cg.ARM)>.5
    if 'wrap' in s:
        w=s['wrap'];k=(at>w.get('a',1.45))&(at<w.get('b',2.14))&arm;c=mix(c,hx(w['col']),k*1.);c=mix(c,hx(w.get('line',w['col'])),(k&(np.sin(at*w.get('f',62)+C[:,2]*3)>.72))*1.)
    if 'gloves' in s:
        fing=I(sum(cg.W0[:,cg.BI[f+'2'+q]] for f in('thumb','idx','mid','ring','pin') for q in 'LR'));gk=(at>s['gloves'].get('a',1.9))&arm&(fing<.45);c=mix(c,hx(s['gloves']['col']),gk*1.);c=mix(c,hx(s['gloves'].get('trim',s['gloves']['col'])),(gk&(at<s['gloves'].get('a',1.9)+.07))*1.)
    if 'bracelet' in s:c=mix(c,hx(s['bracelet']),((at>1.72)&(at<1.92)&arm)*1.)
    if 'sock' in s:c=mix(c,hx(s['sock'][0]),((yy<s['sock'][1])&(I(cg.LEG)>.5))*1.);c=mix(c,hx(s['sock'][2]),((yy<s['sock'][1])&(yy>s['sock'][1]-.35)&(I(cg.LEG)>.5))*1.)
    f=s.get('skinfx')
    if f:c=f(x,c,C,at,arm)
    return c,np.zeros(n),np.full(n,.6),np.zeros(n)
def eye(x):
    s=x['s'].sp;uv=x['uv'];from chargen import R_EYE
    p=(uv-np.array(R_EYE[:2]))/R_EYE[2]-.5;r=np.hypot(p[:,0],p[:,1])/.48*(np.pi*.72);c=full(len(r),'fbf8f4');c=mix(c,hx('120c10'),(r<.50)*1.);return c,np.zeros(len(r)),np.full(len(r),.2),np.zeros(len(r))
def _str(x,R,c0,c1,c2,seed):
    uv=x['uv'];u=(uv[:,0]-R[0])/R[2];v=(uv[:,1]-R[1])/R[3];g=pt_noise(np.c_[(u+.012*np.sin(v*9))*17,v*.9,0*u+seed],1,seed+7,2);return fl(x,np.where((g>.60)[:,None],hx(c2),np.where((g>.36)[:,None],hx(c1),hx(c0))))
pt_noise=cg.noise
def hair(x):
    from chargen import R_HAIR
    return _str(x,R_HAIR,*x['s'].sp['hair'],3)
def beardp(x):
    from chargen import R_BRD
    s=x['s'].sp;return _str(x,R_BRD,*(s.get('beardhair') or ('2a1c14',)*3),9)
def shoe(x):
    s=x['s'].sp['shoes'];uv=x['uv'];C=x['C'];n=len(C);t=C[:,0];p=C[:,1];yy=C[:,2];so=yy<.030;c=full(n,s['col']);up=np.exp(-((p-.5)/.16)**2)
    if 'lace' in s:c=mix(c,hx(s['lace']),((up>.45)&(t>.42)&(t<.8)&(np.sin(t*60)>.0))*1.)
    if 'toe' in s:c=mix(c,hx(s['toe']),((t>.80)&~so)*1.)
    if 'stripe' in s:c=mix(c,hx(s['stripe']),((np.sin((t+np.abs(p-.5)*.8)*38)>.2)&(t>.28)&(t<.64)&(up<.5)&(~so))*1.)
    return fl(x,np.where(so[:,None],hx(s.get('sole','e8e4dc')),c))
PAINT.update(skin=skin,eye=eye,hair=hair,beard=beardp,haircap=hair,shoe=shoe,shoe_shaft=lambda x:fl(x,x['s'].sp['shoes'].get('shaft',x['s'].sp['shoes']['col'])))
cg.noise=lambda P,*a,**k:np.full(len(P),.5);K0.noise=cg.noise
def hero(mus=1.,leg=1.,fem=0,sh=1.,waist=.10,foot=1.36):
    """anatomia de juego de lucha: trapecio y hombros enormes, cintura estrecha, antebrazos, muslos y gemelos gruesos"""
    def seg(V,m,a,b,f0,f1,pk=.5):
        d=b-a;L=np.linalg.norm(d);u=d/L;q=V[m]-a;t=q@u;ax=a+np.outer(t,u);tt=np.clip(t/L,0,1);f=f0+(f1-f0)*np.sin(tt**(np.log(.5)/np.log(pk))*np.pi);V[m]=ax+(V[m]-ax)*f[:,None]
    def g(V,C_):
        V=V.copy();x=np.abs(C_[:,0]);yy=C_[:,1];sg_=np.sign(C_[:,0])
        w=smooth_step(1.6,4.8,yy)*(1-smooth_step(5.7,6.3,yy))*(ARM<.5)+1.*(ARM>=.5);V[:,0]+=sg_*w*(.56*sh)*smooth_step(.1,1.4,x)
        lat=np.exp(-((yy-3.9)/.9)**2)*(ARM<.5)*(LEG<.5);V[:,0]*=1+.10*mus*lat
        ch=smooth_step(2.6,4.3,yy)*(1-smooth_step(5.3,6.,yy))*(ARM<.6);zc=V[(ARM<.3)&(yy>3)&(yy<5)][:,2].mean();V[:,2]+=(V[:,2]-zc)*ch*(.26*mus if not fem else .12)
        w2=np.exp(-((yy-1.75)/.85)**2)*(ARM<.5)*(LEG<.8);V[:,0]*=1-waist*w2;V[:,2]*=1-waist*.5*w2
        for sd,sg in(('L',1),('R',-1)):
            J={n:jc(V,n+sd) for n in('arm','fore','hand','thigh','shin','foot')};A=(ARM>.5)&(C_[:,0]*sg>0);d_=np.exp(-((AT-.18)/.22)**2)*A
            seg(V,A&(AT<1),J['arm'],J['fore'],1.14,1+.70*mus,.42);seg(V,A&(AT>=1)&(AT<2.02),J['fore'],J['hand'],1.12,1+.78*mus,.34)
            B_=(LEG>.5)&(C_[:,0]*sg>0);seg(V,B_&(yy>-3.7)&(FOOT<.5),J['thigh'],J['shin'],1.10,1+.46*leg,.36);seg(V,B_&(yy<=-3.7)&(FOOT<.5),J['shin'],J['foot'],1.08,1+.60*leg,.32)
            f=(FOOT>.5)&(C_[:,0]*sg>0);c=J['foot'];V[f]=c+(V[f]-c)*np.array([foot*.96,foot*.9,foot])
        return V
    return g
def mk(name,seed,tall,skin,mus=.9,wt=.5,fem=0,sc=None,**k):
    f=dict(k.pop('face',{}));f.setdefault('eyes/*-eye-scale-incr',.9);d=dict(name=name,seed=seed,tall=tall,skin=skin,head=1.16,hands=1.62,muscle=mus,weight=wt,height=.62,age=.3,iris_r=.5,face=f,sculpt=sc or hero(1. if not fem else .55,1.,fem),teeth='ffffff');d.update(k)
    if fem:d['gender']='female'
    return Char(d)
def sash(c,col,w=.050,tail=.52,side=1,off=.030,yy=.10):
    """fajin con dos cabos que vuelan"""
    c.sp['paint']['sash']=solid(col);th=np.linspace(-np.pi,np.pi,34);P=c.pt(th,np.full(34,c.J['hips'][1]+yy),off);c.strip(P,w,.014,R_STRAP,c.bw(34,hips=.65,spine=.35),'sash',atlas='B',kind='body')
    for i,q in enumerate((.35,.62)):
        t=np.linspace(0,1,8);a=side*q;p0=c.pt(np.array([a]),np.array([c.J['hips'][1]+yy]),off+.02)[0];Q=p0+np.stack([side*(.02+.10*i)*t,-tail*(1-.18*i)*t,.05*t+.02*np.sin(t*4)],1);W=np.zeros((8,NB));f1=smooth_step(.05,.45,t);f2=smooth_step(.45,1,t);W[:,BI['hips']]=1-f1;W[:,BI['skirtF1']]=f1*(1-f2);W[:,BI['skirtF2']]=f1*f2;c.strip(Q,w*.62,.012,R_STRAP,W,'sash',atlas='B',kind='body')
def band(c,col,yy=.115,w=.020,tail=.34):
    c.sp['paint']['band']=solid(col);k=c.sp['head']/1.13*c.sp['scale'];th=np.linspace(-np.pi,np.pi,34);P=c.pt(th,np.full(34,c.J['head'][1]+yy*k),.022);c.strip(P,w*k,.006,R_TRIM,c.bw(34,head=1),'band')
    for s in(1,-1):t=np.linspace(0,1,8);Q=P[0]+np.stack([s*(.01+.06*t),-.02*t-tail*.55*t**1.4,-.02-tail*.75*t],1)*k;W=np.zeros((8,NB));f1=smooth_step(.0,.4,t);f2=smooth_step(.4,1,t);W[:,BI['head']]=1-f1;W[:,BI['hairB1']]=f1*(1-f2);W[:,BI['hairB2']]=f1*f2;c.strip(Q,w*k*1.05,.004,R_TRIM,W,'band')
def openvest(x,main,inner=None,w=.5,trim=None,torn=.0,pat=None,slv=9.,logo=None):
    """chaleco o camisa abierta; inner None = pecho al aire"""
    P,arm,at,u,v,f,X=B(x);n=len(P);a=full(n,inner or x['s'].sp['skin']);b=pat(x,full(n,main),P,arm,u,v) if pat else full(n,main);op=w*(.50+.16*P[:,1]);k=~(f&(X<op))
    if logo:q,cl=logo(P,f);a=mix(a,hx(cl),q*1.)
    c=np.where(k[:,None],b,a)
    if trim:c=mix(c,hx(trim),((k&f&(X<op+.17))|(arm&(at>x['s'].sp.get('sleeve',9)-.09)))*1.)
    return fl(x,c)
def plaid(b,w):
    def g(x,c,P,arm,u,v):
        s=lambda t,k:np.sin(t*58)>k;c=mix(c,hx(b),(s(u,.1)&s(v,.1))*1.);return mix(c,hx(w),((np.sin(u*58+.9)>.965)|(np.sin(v*58+.9)>.965))*1.)
    return g
def leafs(cols,d=.095):
    def g(x,c,P,arm,u,v):
        gu=np.floor(u/d);gv=np.floor(v/d+(gu%2)*.5);fu=u/d-gu-.5;fv=v/d+(gu%2)*.5-gv-.5;h=np.sin(gu*12.98+gv*78.2)*43758.5;h=h-np.floor(h);a=np.arctan2(fv,fu)+h*6;q=np.hypot(fu,fv);cc=np.array([hx(k) for k in cols])[(h*len(cols)).astype(int)%len(cols)];return np.where((q<.32+.14*np.cos(a*5))[:,None],cc,c)
    return g
def pants(col,stripe=None,patch=None,line=None):
    def f(x):
        C=x['C'];a=pt.legang(C);c=full(len(C),col)
        if stripe:c=mix(c,hx(stripe),((np.abs(a)<.20)&(C[:,1]<.9))*1.)
        if patch:c=mix(c,hx(patch),((np.abs(C[:,1]+3.7)<.55)&(C[:,2]>.35))*1.)
        return fl(x,c)
    return f
def skirtf(cols,trim=None,tw=.90):
    def f(x):
        uv=x['uv'];u=(uv[:,0]-R_SK[0])/R_SK[2];v=(uv[:,1]-R_SK[1])/R_SK[3];k=np.floor(u*36).astype(int)%len(cols);c=np.array([hx(q) for q in cols])[k]
        if trim:c=mix(c,hx(trim),(v>tw)*1.)
        return fl(x,c)
    return f
def mane(c,L=.27,vol=.030,wave=.02,fr=1.8,curl=.012,seed=11,front=.66,w=.050,n=84):c.scalp(lo=6.9,off=.022,hair_line=7.98,noise_amp=0);c.longhair(L,wave,fr,vol,n,front,w,.150,seed=seed,curl=curl,frizz=.001)
def fbeard(c,n=170,L=.014,w=.010,must=.014):beard(c,n,L,w,must)
# ================================================================ LOS CINCO
def fran():
    c=mk('fran',1,1.80,'e0a070',.95,.56,lips='b05a48',sleeve=.34,wrap=dict(col='f4ecd8',line='b8a890',a=1.30,b=2.10),face={'torso/torso-vshape-incr':.7,'torso/torso-scale-horiz-incr':.6,'nose/nose-scale-vert-incr':.35,'cheek/*-cheek-bones-incr':.5},beard=dict(col='c8c6c4',den=1.),beardhair=('8c8a90','c8c6c8','f8f4f0'),brow=dict(col='6a6468',thick=1.3),hair=('74727c','aaa8b2','eceaf0'),shoes=dict(col='8a4a20',sole='2a1a18',shaft='6a3418',lace='e8c080'),
        paint=dict(top=lambda x:openvest(x,'d81c28','f8f4ec',.46,None,pat=plaid('8a0c20','ffd0a0')),pants=pants('2c5cb8',patch='6c9ae4')))
    dress(c,.34,.010,baggy=.012,shoe_h=.15);belt(c,'4a2414',buckle='ffd040',w=.034);mane(c,.27,.030,.018,1.7);fbeard(c);c.glasses('round',.030,('140c10',.05,0),('c87820',.25,0.),.0050);band(c,'d81c28');return c
def joserra():
    c=mk('joserra',2,1.78,'eeb088',.86,.52,lips='c06a5c',sleeve=.36,wrap=dict(col='1a1a22',line='e8e8f0',a=1.62,b=1.93,f=40),gloves=dict(col='1a1a22',trim='e8e8f0'),face={'torso/torso-vshape-incr':.6,'torso/torso-scale-horiz-incr':.4,'head/head-round':.4,'cheek/*-cheek-volume-incr':.3},stubble='6a4230',beardhair=('5a3626','8a5638','b07848'),brow=dict(col='3a2014',thick=1.6),hair=('6a3c1c','a4642c','e0a054'),shoes=dict(col='1c1c26',lace='ffffff',sole='ffffff',toe='ffffff',shaft='1c1c26'),
        paint=dict(top=lambda x:openvest(x,'3c6cd0','20202a',.62,'9cc0ff',logo=lambda P,f:(horns(P,f)[0],'ff4040')),pants=pants('2a2a38')))
    dress(c,.36,.010,baggy=.004,shoe_h=.12);belt(c,'101014',buckle='e8e8f0',w=.034);c.chain(.12,.10,22,.012,('e0e0ea',.2,1.));mane(c,.28,.050,.034,2.2,.024,21);fbeard(c,60,.010,.008,.010);return c
def nacho():
    c=mk('nacho',3,1.92,'e8b08a',.9,.46,lips='b4685a',sleeve=1.,wrap=dict(col='ffffff',line='c0b8b0',a=1.45,b=2.1),face={'torso/torso-vshape-incr':.65,'torso/torso-scale-horiz-incr':.5,'head/head-rectangular':.3,'nose/nose-scale-vert-incr':.45,'chin/chin-height-incr':.3},beard=dict(col='3a2820',den=1.),beardhair=('2a1c18','4a342a','a89c94'),brow=dict(col='2a1a14',thick=1.5),hair=('3a2218','6a4028','a87048'),shoes=dict(col='7a4c28',lace='f0d8a0',sole='2a1c14',shaft='5c3820'),
        paint=dict(top=lambda x:openvest(x,'f0a818','ffffff',.40,'a86408'),pants=pants('6c4a34')))
    dress(c,1.0,.016,cuff=.02,baggy=.060,shoe_h=.15);sash(c,'2c2c3c',.046);mane(c,.20,.034,.02,2.,.012,31);fbeard(c,200,.018,.010,.014);c.glasses('square',.031,frame=('f4fcff',.10,0.),thick=.0052,clear=True);return c
def jose():
    c=mk('jose',4,1.94,'f4bc98',1.,.86,lips='c87868',sleeve=.10,gloves=dict(col='f4f4f4',trim='18a058',a=1.82),face={'torso/torso-vshape-incr':.6,'torso/torso-scale-horiz-incr':.8,'head/head-square':.7,'chin/chin-width-incr':.7,'neck/neck-scale-horiz-incr':.8},brow=dict(col='a87838',thick=1.4),hair=('a87430','dca848','ffe490'),shoes=dict(col='ffffff',lace='18a058',sole='18a058',stripe='18a058',shaft='ffffff'),sc=hero(1.15,1.12,0,1.25,.05,1.42),
        paint=dict(top=lambda x:(lambda P,arm,at,u,v,f,X:layer(x,'14a45c',(f&(np.abs(P[:,1]-3.7)<.20),'ffffff'),(f&(np.abs(P[:,1]-3.7)<.10),'ffd030')))(*B(x)),pants=pants('26262e',stripe='14a45c'),strap=solid('8a4418')))
    dress(c,.10,.008,shorts=-3.6,baggy=.022,shoe_h=.26,neck=5.55,neckw=1.1);strap(c,1);belt(c,'18181e',buckle='ffd040',w=.036);mane(c,.31,.024,.006,1.4,.004,41);c.glasses('square',.032,('0c0c12',.05,0),('24242c',.35,0.),.0056);return c
def joaquin():
    c=mk('joaquin',5,1.86,'f0ac80',.88,.34,lips='c06a58',sleeve=.40,wrap=dict(col='2090d8',line='b0e8ff',a=1.60,b=1.95,f=44),face={'torso/torso-vshape-incr':.8,'torso/torso-scale-horiz-incr':.4,'head/head-oval':.3,'cheek/*-cheek-bones-incr':.45,'chin/chin-prominent-incr':.3},stubble='c08848',beardhair=('b8864a','e0b468','fff0c0'),brow=dict(col='9a6828',thick=1.3),hair=('c08428','f4c448','fff4a8'),shoes=dict(col='f0a030',lace='ffffff',sole='ffffff',shaft='c87818'),
        paint=dict(top=lambda x:openvest(x,'1478e0',None,.62,'0a3c90',pat=leafs(['ffffff','ffe040','ff6a5a'])),pants=pants('fff4e0'),strap=solid('20202a')))
    dress(c,.40,.012,baggy=.080,shoe_h=.12);sash(c,'ffd028',.044);mane(c,.31,.040,.026,2.,.014,51);fbeard(c,90,.011,.008,.010);c.glasses('round',.031,('0c0c14',.05,0),('2a2018',.3,.4),.0044);return c
# ================================================================ LOS SEIS DE MELILLA
def mimoun():
    c=mk('mimoun',6,1.82,'c88850',.9,.42,lips='9a5038',sleeve=.42,wrap=dict(col='e02838',line='ffb0a0',a=1.45,b=2.1),face={'torso/torso-vshape-incr':.7,'torso/torso-scale-horiz-incr':.4,'nose/nose-scale-vert-incr':.3,'cheek/*-cheek-bones-incr':.4},beard=dict(col='2a1a14',den=1.),beardhair=('1c100c','3a241a','5a3c2a'),brow=dict(col='1c100c',thick=1.6),hair=('1c1210','3c261c','6a4834'),shoes=dict(col='ffd020',sole='a86818',toe='ffd020',shaft='ffd020'),
        paint=dict(top=lambda x:openvest(x,'0c9450',None,.56,'ffd040'),pants=pants('f8f0e0')))
    dress(c,.42,.012,baggy=.095,shoe_h=.09);sash(c,'e02838',.050);c.scalp(lo=7.25,off=lambda P:.010+.045*smooth_step(7.6,8.2,P[:,1]),noise_amp=0);fbeard(c,150,.014,.010,.012);return c
def headscarf(c):
    face=(C[:,2]>.42)&(AX<.74-.16*np.abs(y-7.05))&(y>6.36)&(y<7.66);c.capshell((y>5.62)&(ARM<.5)&(AX<1.9)&~face,lambda P:.026+.022*smooth_step(6.7,7.8,P[:,1])*(P[:,2]<.35)+.018*smooth_step(6.5,5.8,P[:,1]),R_HAT,'hoodp',smooth=14)
def habiba():
    c=mk('habiba',7,1.78,'cc9060',1.,.84,1,hero(.95,1.05,0,.95,.04,1.36),lips='b04848',sleeve=1.02,wrap=dict(col='fff0d0',line='c8a878',a=1.35,b=2.1),face={'torso/torso-scale-horiz-incr':.6,'head/head-round':.3},brow=dict(col='24140e',thick=1.3),hair=('1c1210','3c261c','5a3c2a'),shoes=dict(col='ffffff',sole='20b8c8',lace='20b8c8',stripe='20b8c8',shaft='ffffff'),
        paint=dict(top=lambda x:(lambda P,arm,at,u,v,f,X:layer(x,'e02070',(f&(X<.24)&(P[:,1]>.8),'ffc83c'),(f&(X<.10)&(P[:,1]>.8),'e02070'),(arm&(at>.90),'ffc83c')))(*B(x)),skirt=skirtf(['e02070'],'ffc83c',.88),pants=pants('5c1c5c'),hoodp=solid('10a0b0')))
    dress(c,1.02,.030,cuff=.03,baggy=.026,shoe_h=.13);c.skirt(c.J['hips'][1]+.12,.62,R_SK,'skirt',flare=.16,folds=6,amp=.026,front_open=.0);headscarf(c);sash(c,'ffc83c',.040,.34);band(c,'ffc83c',.10,.012,.40);return c
def joni():
    c=mk('joni',8,1.77,'eab082',.82,.34,lips='b8685a',sleeve=1.95,gloves=dict(col='ff3c80',trim='ffffff'),face={'torso/torso-vshape-incr':.6,'torso/torso-scale-horiz-incr':.3,'chin/chin-prominent-incr':.4},stubble='7a5038',brow=dict(col='4a2c18',thick=1.4),hair=('d08c1c','ffd040','fff8b0'),shoes=dict(col='ffffff',stripe='ff3c80',sole='ff3c80',lace='20202c',shaft='ffffff'),
        paint=dict(top=lambda x:(lambda P,arm,at,u,v,f,X:layer(x,'10b8d0',((~arm)&(P[:,1]>4.5+.25*X),'182440'),(arm&(np.abs(np.abs(u)-.09)<.030),'ffffff'),(f&(X<.42*(.7+.12*P[:,1])),'ffffff'),(f&(np.abs(X-.42*(.7+.12*P[:,1]))<.05),'0a5c80'),(arm&(at>1.84),'182440')))(*B(x)),pants=pants('182440',stripe='10d8e8')))
    dress(c,1.95,.022,cuff=.012,baggy=.026,shoe_h=.14);c.scalp(lo=7.15,off=.006,noise_amp=0);mohawk(c,.135,120,.046);c.chain(.12,.19,24,.018,('ffd030',.2,1.));return c
def issa():
    def top(x):
        P,arm,at,u,v,f,X=B(x);s=P[:,0];q=P[:,1]-3.7;nine=f&(((np.hypot((s)/.36,(q-.26)/.34)<1)&(np.hypot((s)/.16,(q-.26)/.14)>1))|((s<-.18 if 0 else (s*-1<-.18))&(s<.38)&(q<.3)&(q>-.62))|((np.abs(q+.52)<.11)&(np.abs(s)<.36)));return layer(x,'ff7010',((~arm)&(X>1.05)&(P[:,1]>1.2)&(P[:,1]<5),'1c2c60'),(nine,'ffffff'),(arm&(at>.26),'ffffff'))
    c=mk('issa',9,1.82,'8a5434',.9,.26,lips='7a4034',sleeve=.36,wrap=dict(col='ffffff',line='b8c0d0',a=1.66,b=1.95,f=44),sock=('ffffff',-4.6,'ff7010'),face={'torso/torso-vshape-incr':.75,'torso/torso-scale-horiz-incr':.35,'cheek/*-cheek-bones-incr':.35},brow=dict(col='180e0a',thick=1.4),hair=('140c0c','2c1c18','5c4034'),shoes=dict(col='1c70f0',sole='ffffff',lace='ffffff',stripe='ffffff',shaft='1c70f0'),
        paint=dict(top=top,pants=pants('1c2c60',stripe='ff7010')))
    dress(c,.36,.012,shorts=-2.7,baggy=.050,shoe_h=.10);c.scalp(lo=7.2,off=lambda P:.010+.060*smooth_step(7.7,8.05,P[:,1]),noise_amp=0);return c
def samuel():
    def top(x):
        P,arm,at,u,v,f,X=B(x);op=.26+.24*np.clip(P[:,1]-3.0,0,4);k=(~arm)&~(f&(X<op)&(P[:,1]>2.5));return layer(x,'ffffff',(k,'2048b0'),(k&f&(X<op+.12)&(P[:,1]>2.3),'e8b838'),(f&(X<.12+.05*(4.8-P[:,1])*(P[:,1]>2.4))&(P[:,1]>2.3)&(P[:,1]<5.7),'e02038'),(arm&(at>1.12),'c8d0e8'))
    c=mk('samuel',10,1.88,'f0b890',.86,.38,lips='b86a58',sleeve=1.22,gloves=dict(col='2048b0',trim='e8b838',a=1.80),face={'torso/torso-vshape-incr':.6,'torso/torso-scale-horiz-incr':.4,'head/head-oval':.3},beard=dict(col='6a3c20',den=1.),beardhair=('4a2814','7c4a28','b07844'),brow=dict(col='3c2010',thick=1.4),hair=('4a2814','80502c','b88450'),shoes=dict(col='5a2c18',sole='1c1210',lace='e8b838',shaft='5a2c18'),paint=dict(top=top,pants=pants('343c54'),capp=solid('2048b0')))
    dress(c,1.22,.018,cuff=.02,baggy=.018);belt(c,'3a1c10',buckle='ffd040',w=.030);c.scalp(lo=7.0,off=lambda P:.016+.030*smooth_step(7.7,8.2,P[:,1])*(P[:,2]>.2),hair_line=8.,noise_amp=0);fbeard(c,200,.020,.010,.012);k=c.sp['head']/1.13*c.sp['scale'];p,_=c.headpt(0,8.10,-.66,front=False);c.ball(p+np.array([0,-.004,.010])*k,.092*k,R_HAT,'head','capp',sq=(1.,.56,1.));c.glasses('round',.031,frame=('ffe890',.2,.8),thick=.0046,clear=True);return c
def vijay():
    c=mk('vijay',11,1.85,'b47a48',.92,.44,lips='8a4a38',sleeve=.30,bracelet='ffd040',face={'torso/torso-vshape-incr':.75,'torso/torso-scale-horiz-incr':.45,'chin/chin-prominent-incr':.3},stubble='2a1a14',beardhair=('140c0c','2c1c1a','4a3430'),brow=dict(col='180e0c',thick=1.6),hair=('140c18','2e2040','6a589c'),shoes=dict(col='e88c18',sole='6a3810',toe='ffd040',shaft='e88c18'),
        paint=dict(top=lambda x:openvest(x,'7028c8',None,.52,'ffc830'),pants=pants('fff8ec'),coll=solid('ffc830')))
    dress(c,.30,.014,baggy=.095,shoe_h=.11);sash(c,'e02858',.054);c.scalp(lo=7.0,off=lambda P:.014+.075*smooth_step(7.7,8.3,P[:,1])*(.45+.55*smooth_step(-.6,.8,P[:,2])),noise_amp=0);fbeard(c,8,.01,.008,.030);c.chain(.10,.15,22,.014,('ffd030',.2,1.));return c
def casero():
    c=mk('casero',12,1.98,'f0b494',.92,.78,lips='b8685a',sleeve=1.95,age=.6,gloves=dict(col='ffffff',trim='ffffff'),face={'torso/torso-scale-horiz-incr':.8,'head/head-fat-incr':.6,'chin/chin-width-incr':.7,'nose/nose-scale-horiz-incr':.4},brow=dict(col='3a2820',thick=2.),beardhair=('2a1c18','4a3228','6a4c3c'),hair=('2a1c1c','54382e','a08070'),shoes=dict(col='4a1c14',sole='140c0c',lace='4a1c14',toe='ffffff',shaft='ffffff'),sc=hero(1.05,1.,0,1.25,.0,1.3),
        paint=dict(top=lambda x:(lambda P,arm,at,u,v,f,X,op:layer(x,'2c8c50',(f&(X<op),'fff8e8'),(f&(X>=op)&(X<op+.22)&(P[:,1]>2.0),'14502c'),(f&(X<.13+.05*(4.8-P[:,1]))&(P[:,1]>2.)&(P[:,1]<5.7),'ffb020'),(arm&(at>1.86),'fff8e8')))(*B(x),.34*(.55+.12*B(x)[0][:,1])),pants=pants('2c8c50'),skirt=skirtf(['2c8c50'],'14502c',.94)))
    dress(c,1.95,.022,baggy=.018,shoe_h=.12);c.skirt(c.J['hips'][1]+.12,.72,R_SK,'skirt',off=.05,flare=.10,folds=4,front_open=.62);belt(c,'2a1814',buckle='ffd040');c.scalp(lo=7.0,off=.012,hair_line=8.35,noise_amp=0);fbeard(c,8,.01,.008,.036);c.glasses('square',.029,frame=('ffc830',.2,1.),thick=.0050,clear=True);c.chain(.11,.24,22,.014,('ffd030',.2,1.));return c
FN=[fran,joserra,nacho,jose,joaquin,mimoun,habiba,joni,issa,samuel,vijay,casero];ALL3={f.__name__:f for f in FN}
if __name__=='__main__':
    import os
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    for n in(sys.argv[3:] or ALL3):c=ALL3[n]();c.finish(f"{out}/{n}.glb",int(sys.argv[2]));import json;S=c.sp;json.dump(dict(keep=[S['skin'],S.get('lips','b05a48'),S.get('brow',{}).get('col','2a1c14'),*S['hair'],*(S.get('beardhair') or ()),*([S['beard']['col']] if S.get('beard') else [])]),open(f"{out}/{n}.json",'w'));print(n,flush=True)
