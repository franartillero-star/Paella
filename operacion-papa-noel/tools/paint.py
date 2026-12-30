"""Pintura procedural por posicion 3D. Cada funcion devuelve (rgb, altura_m, rugosidad, metal)."""
import numpy as np
from rast import noise
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def hx(c):
    if isinstance(c,str): c=c.lstrip('#');return np.array([int(c[i:i+2],16) for i in(0,2,4)])/255.
    return np.array(c,float)
def mix(a,b,t): return a*(1-t[...,None])+b*t[...,None]
def full(n,c): return np.tile(hx(c),(n,1)).astype(float)
def skin(x):
    import chargen as cg
    s=x['s'].sp;C=x['C'];I=x['I'];n=len(C);base=hx(s.get('skin','d9a07c'));red=hx(s.get('skin_red','b8573f'));X=np.abs(C[:,0]);y=C[:,1];z=C[:,2]
    lip=np.clip(I(cg.M_LIP),0,1);chk=I(cg.M_CHK);nose=I(cg.M_NOSE);ear=I(cg.M_EAR);hand=I(cg.HAND)
    c=np.tile(base,(n,1));n1=noise(C,2.2,1,3);n2=noise(C,14,2,3);n3=noise(C,60,3,2)
    c=mix(c,base*np.array([1.05,.98,.92]),np.clip(n1*1.4-.4,0,1)*.6);c*=(1+(n2-.5)*.10)[:,None]
    rd=np.clip(chk*.42+nose*.5+ear*.35+.10*(y>5.9)*(z>.9)+hand*.12,0,1)*s.get('redness',.7)*(.7+.6*n2);c=mix(c,red,np.clip(rd,0,.75))
    # cuencas, pliegues
    ex=np.hypot((X-.31)/.27,(y-7.27)/.17);eye=(1-ss(.55,1.25,ex))*(z>.75);c=mix(c,base*hx(s.get('eyeshade','8a5a4a'))*1.5,np.clip(eye*s.get('eyeshade_k',.55),0,1))
    lc=hx(s.get('lips','a8584c'));c=mix(c,lc,lip*s.get('lip_k',.75));
    ml=np.exp(-((y-6.605)/.018)**2)*(X<.23)*(z>1.2);c=mix(c,lc*.45,ml*.7)
    nst=np.exp(-(((X-.075)/.035)**2+((y-6.93)/.03)**2))*(z>1.3);c=mix(c,base*.25,nst*.85)
    h=(n3-.5)*.00035+(n2-.5)*.0003
    # arrugas de frente y ojos segun la edad
    ag=s.get('wrinkles',s.get('age',.3))
    fw=(np.sin(y*46+1.5*np.sin(X*4)+n1*3)**8)*ss(7.68,7.78,y)*(1-ss(8.05,8.2,y))*(z>1)*(X<.55);h-=fw*.0011*ag;c*=(1-fw*.12*ag)[:,None]
    cf=(np.sin(np.arctan2(y-7.27,X-.50)*13)**6)*np.exp(-((np.hypot(X-.62,y-7.27)-.02)/.09)**2);h-=cf*.0008*ag;c*=(1-cf*.10*ag)[:,None]
    nl=np.exp(-((X-(.19+(6.98-y)*.42))/.028)**2)*ss(6.60,6.72,y)*(1-ss(6.92,7.0,y))*(z>1.05);h-=nl*.0012*(ag+.3);c*=(1-nl*.13*(ag+.3))[:,None]
    # barba pintada
    b=s.get('beard')
    if b:
        bm=cg.beardmask(C,b.get('w',0)+ (n2-.5)*.10)*(1-lip)*(hand<.01)*(y>5.9);bm*=np.clip(b.get('den',.6)*(.55+.9*noise(C,70,8,2)),0,1)
        bc=np.tile(hx(b['col']),(n,1))
        if 'col2' in b: bc=mix(bc,hx(b['col2']),np.clip(np.exp(-(X/.30)**2)*(y<6.62)*1.1+ (n1-.4)*b.get('mixk',.6),0,1))
        c=mix(c,bc,np.clip(bm,0,.92));h+=bm*(noise(C*np.array([1,.35,1]),75,5,2)-.4)*.0009
    if s.get('bald') is None:
        # sombra de pelo en el craneo y cejas
        br=s.get('brow',{});cx=np.clip((X-.13)/.42,0,1);cy=7.56+.085*np.sin(cx*np.pi*.75)-.05*cx**2;bw=np.exp(-((y-cy)/(.045*br.get('thick',1)))**2)*ss(.08,.15,X)*(1-ss(.52,.6,X))*(z>.7);c=mix(c,hx(br.get('col','3a2a1e')),np.clip(bw*.75,0,1))
        hl=np.interp(z,[-1.2,-.3,.2,.55,.9,1.3],[6.5,6.8,7.45,7.65,7.75,7.88]);hm=ss(-.02,.12,y-hl)*(ear<.02)*(y>6.4);c=mix(c,hx(s.get('haircol','3a2a1e'))*.7,hm*s.get('hairshade',.9))
    # unas
    r=np.full(n,.52)-lip*.14-(nose+chk*.3)*.07+n2*.08
    kn=noise(C,30,6,2);h+=hand*(kn-.5)*.0009
    g=s.get('gloves')
    if g:
        at=cg.armt(C);fing=I(sum(cg.W0[:,cg.BI[f+'2'+q]] for f in('thumb','idx','mid','ring','pin') for q in 'LR'));gm=ss(1.93,1.95,at)*(1-ss(.35,.55,fing)*(1 if g.get('open',1) else 0));gc=full(n,g['col'])*(.85+.3*n2)[:,None];c=mix(c,gc,gm);h=h*(1-gm)+gm*(.0022+.0006*noise(C,40,3,2));r=r*(1-gm)+gm*.75
    f=s.get('skinfx')
    if f: c,h,r=f(x,c,h,r,dict(X=X,y=y,z=z,n1=n1,n2=n2,n3=n3,lip=lip,hand=hand))
    if 'tattoo' in s:
        at=cg.armt(C);k=(I(cg.ARM)>.6)*ss(.55,.62,at)*(1-ss(1.8,1.86,at));w=(np.abs(noise(C,4.5,33,2)-.5)<.05)|(np.abs(np.sin(at*16+noise(C,3,5,2)*5))<.16);c=mix(c,hx(s['tattoo'])*np.ones(3),k*w*.72)
    return c,h,r,np.zeros(n)
def eye(x):
    s=x['s'].sp;uv=x['uv'];from chargen import R_EYE
    p=(uv-np.array(R_EYE[:2]))/R_EYE[2]-.5;r=np.hypot(p[:,0],p[:,1])/.48*(np.pi*.72);a=np.arctan2(p[:,1],p[:,0]);n=len(r)
    ir=s.get('iris_r',.44);c=full(n,s.get('sclera','efe9e2'));v=noise(np.c_[a*3,r*6,0*r],1.6,3,3);c=mix(c,hx('c98b7d'),ss(.6,1.5,r)*.45+(np.abs(v-.5)<.03)*ss(.5,1.0,r)*.45)
    ic=hx(s.get('iris','6b4a2c'));fib=.65+.7*noise(np.c_[np.cos(a)*9,np.sin(a)*9,r*2.5],1.4,1,2);iris=ic[None]*fib[:,None]*(1.25-.55*ss(.2,ir,r))[:,None]*(1+.35*np.clip(p[:,1:2]*8,-.4,1));im=1-ss(ir-.03,ir+.03,r);c=mix(c,iris,im);c=mix(c,ic*.18,np.exp(-((r-ir)/.045)**2)*.85)
    if s.get('slit'): pr=np.hypot(p[:,0]*3.2,p[:,1]*.9)/.48*(np.pi*.72)
    else: pr=r
    c=mix(c,np.array([.01,.01,.012]),1-ss(.17,.21,pr))
    hl=np.exp(-(((p[:,0]+.045)/.022)**2+((p[:,1]+.05)/.026)**2));c=mix(c,np.ones(3),np.clip(hl*1.2,0,1))
    if 'glow' in s: g=c*0;gm=1-ss(ir+.0,ir+.12,r);g=np.clip(hx(s['glow'])[None]*(gm*(ss(.12,.24,pr)*.95+.05))[:,None],0,1);c=mix(c,hx(s['glow']),gm*ss(.12,.24,pr)*.7);return c,np.zeros(n),np.full(n,.09),np.zeros(n),g
    return c,np.zeros(n),np.full(n,.09),np.zeros(n)
def sw(x):
    from chargen import R_SW
    ch=x['s'];uv=x['uv'];n=len(uv);i=np.floor((uv[:,0]-R_SW[0])/R_SW[2]*4).astype(int).clip(0,3);j=np.floor((uv[:,1]-R_SW[1])/R_SW[3]*9).astype(int).clip(0,8);k=(j*4+i).clip(0,len(ch.sw)-1);c=np.zeros((n,3));r=np.zeros(n);m=np.zeros(n);h=np.zeros(n)
    for q,(col,ro,me,pat) in enumerate(ch.sw):
        w=k==q
        if not w.any(): continue
        c[w]=hx(col);r[w]=ro;m[w]=me
        if pat=='tort': v=noise(np.c_[uv[w]*260,0*uv[w,:1]],1,4,3);c[w]=mix(np.tile(hx('2a1207'),(w.sum(),1)),hx('b8681f'),ss(.45,.62,v))
        if pat=='lens': c[w]*=(1+1.5*(1-((uv[w,1]-R_SW[1])/R_SW[3]*9)%1))[:,None]
        if pat=='fur': c[w]*=(.6+.8*noise(np.c_[uv[w]*900,0*uv[w,:1]],1,4,2))[:,None]
    return c,h,r,m
def _strand(x,R,c0,c1,c2,seed=0):
    uv=x['uv'];n=len(uv);u=(uv[:,0]-R[0])/R[2];v=(uv[:,1]-R[1])/R[3];wv=u+.010*np.sin(v*14+u*30);f=noise(np.c_[wv*85,v*2.2,0*u+seed],1,seed+1,2);g=noise(np.c_[wv*24,v*1.1,0*u],1,seed+7,2)
    c=mix(np.tile(hx(c0),(n,1)),hx(c1),ss(.0,.45,v));c=mix(c,hx(c2),np.clip(ss(.45,1,v)*.6+(g-.5)*1.1,0,1));c*=(.52+.95*f)[:,None];return c,(f-.5)*.0004+(g-.5)*.0009,np.clip(.62+.2*(1-f),0,1),np.zeros(n)
def hair(x):
    from chargen import R_HAIR
    h=x['s'].sp.get('hair',('2a1c12','4a3220','6b4a2c'));return _strand(x,R_HAIR,*h,3)
def beard(x):
    from chargen import R_BRD
    s=x['s'].sp;b=s.get('beardhair') or s.get('brow',{}).get('strand') or ('2a1c12','4a3220','6b4a2c')
    c,h,r,m=_strand(x,R_BRD,*b,9)
    if s.get('beard') and 'col2' in s['beard'] and x['p'].kind=='face' and s.get('beard_grey'):
        pass
    return c,h,np.full(len(c),.7),m
def fuzzy(col,amp=.0012,dark=.55,rough=.92):
    def f(x):
        P=x['P'];n=len(P);a=noise(P,220,3,3);b=noise(P,45,4,2);c=full(n,col)*(dark+(1.05-dark)*np.clip(a*.9+b*.4,0,1.2))[:,None];return c,(a-.5)*amp*2+(b-.5)*amp*2,np.full(n,rough),np.zeros(n)
    return f
def hat(x):
    c,h,r,m=fuzzy(x['s'].sp.get('hatcol','c4121c'),.0007,.62)(x);P=x['P'];sn=(noise(P,130,21,1)>.86)*(x['N'][:,1]>-.2);c=mix(c,np.array([.95,.96,1]),sn*.8);return c,h,r,m
trim=lambda x:fuzzy(x['s'].sp.get('trimcol','f4f1ea'),.0022,.66)(x)
def knit(u,v,sw=.0085,sh=.0075):
    i=np.floor(u/sw);j=np.floor(v/sh);fu=u/sw-i;fv=v/sh-j;s=np.abs(fu-.5)*2;t=(fv+s*.55)%1;h=(np.sin(np.pi*np.clip(s,0,1))**.7)*(.35+.65*np.sin(np.pi*t)**.6);return i.astype(int),j.astype(int),h
def scarf(x):
    from chargen import R_SCARF
    s=x['s'].sp;uv=x['uv'];u=(uv[:,0]-R_SCARF[0])/R_SCARF[2];v=(uv[:,1]-R_SCARF[1])/R_SCARF[3];i,j,h=knit(u*.22,v*.30,.0095,.0085);cols=s.get('scarf',['b8141d']);n=len(u);k=np.floor(v*s.get('scarf_bands',6)).astype(int)%len(cols);c=np.array([hx(q) for q in cols])[k];rib=(np.sin(u*2*np.pi*12)*.5+.5);c=c*(.55+.35*h+.2*rib)[:,None];c*=(.85+.3*noise(np.c_[u*40,v*40,0*u],1,2,2))[:,None];return c,h*.0012+rib*.0012,np.full(n,.93),np.zeros(n)
MOT={'flake':["...X...X...","....X.X....","X....X....X",".X.X.X.X.X.","..XX.X.XX..",".XXXXXXXXX.","..XX.X.XX..",".X.X.X.X.X.","X....X....X","....X.X....","...X...X..."],
'star':[".....X.....","..X..X..X..","..XX.X.XX..","...XXXXX...",".XXX...XXX.","XXXX.X.XXXX",".XXX...XXX.","...XXXXX...","..XX.X.XX..","..X..X..X..",".....X....."],
'deer':["X..X.X..X......","XX.X.X.XX......",".XXX.XXX.......","...X.X.........","...XXX.........","..XXXXX........",".X.XXXX......X.","...XXXXXXXXXX..","....XXXXXXXXX..","....XXXXXXXXX..","....XXXXXXXX...","....X.X..X.X...","....X.X..X.X...","....X.X..X.X...","...X..X.X..X..."],
'tree':["....X....","...XXX...","..XXXXX..","...XXX...","..XXXXX..",".XXXXXXX.","....X...."],'zig':["X...","XX.X",".XX.","..X."],'dots':["X..."],'line':["X"],'gap':["."],'dia':["..X..",".X.X.","X...X",".X.X.","..X.."],'small':["......","..X...",".XXX..","..X...","......"],'horn':["X.....X","X.....X",".X.X.X.",".XXXXX.","..XXX..","...X..."]}
def bands(L):
    R=[]
    for m,bg,fg in L:
        for q in MOT[m]: R.append((q,hx(bg),hx(fg)))
    return R
def _bodyuv(x):
    import chargen as cg
    C=x['C'];arm=x['I'](cg.ARM);at=cg.armt(C);isarm=(arm>.5)&(at>-.05);X=np.abs(C[:,0]);Q=np.c_[X,C[:,1:]];a,b,c=cg.cJ['armL'],cg.cJ['foreL'],cg.cJ['handL'];ax=np.where((at>1)[:,None],(c-b)/np.linalg.norm(c-b),(b-a)/np.linalg.norm(b-a));o=np.where((at>1)[:,None],b,a);d=Q-o;al=(d*ax).sum(1);r=d-al[:,None]*ax;e1=np.cross(ax,[0,0,1.]);e1/=np.linalg.norm(e1,axis=1)[:,None];e2=np.cross(ax,e1);ang=np.arctan2((r*e2).sum(1),(r*e1).sum(1));L1=np.linalg.norm(b-a);
    ut=np.arctan2(C[:,0],C[:,2]-.1)*.165;vt=(5.9-C[:,1])*.1
    ua=ang*.058;va=(np.where(at>1,L1,0)+al)*.1+.03
    return isarm,at,np.where(isarm,ua,ut),np.where(isarm,va,vt)
def sweater(x,L,cuff,sleeve_end=2.0,hem=.55,collar=None,amp=.0014,sw=.0085,sh=.0078,plain=None):
    C=x['C'];n=len(C);isarm,at,u,v=_bodyuv(x);i,j,h=knit(u+50*sw*200,v,sw,sh);R=bands(L);c=np.zeros((n,3));jr=j%len(R)
    for k,(q,bg,fg) in enumerate(R):
        m=jr==k
        if m.any(): p=np.array([ch=='X' for ch in q]);c[m]=np.where(p[i[m]%len(q)][:,None],fg,bg)
    y=C[:,1];rib=np.where(isarm,ss(sleeve_end-.20,sleeve_end-.17,at),np.maximum(1-ss(hem+.55,hem+.6,y),ss(5.62,5.66,y)*(np.abs(C[:,0])<1.2)));rh=np.sin(u*2*np.pi/.014)*.5+.5;c=mix(c,hx(cuff),rib);h=h*(1-rib)+rib*(rh*1.7+h*.25);c*=(.50+.5*np.clip(h,0,1)+.25*(noise(C,18,3,3)-.3))[:,None]
    fold=noise(C*np.array([1,2.2,1]),2.2,31,2)-.5;return c,h*amp+fold*.004,np.full(n,.93),np.zeros(n)
def denim(x,col='2c4468',worn=.5,rough=.85):
    C=x['C'];n=len(C);n1=noise(C,1.8,4,3);n2=noise(C,30,5,2);tw=np.sin((C[:,0]+C[:,1]*.9+C[:,2])*95)*.5+.5;c=full(n,col);X=np.abs(C[:,0]);th=np.exp(-((X-1.25)/.5)**2)*(C[:,2]>.4)*np.exp(-((C[:,1]+1.8)/1.6)**2)+.8*np.exp(-((C[:,1]+3.7)/.5)**2)*(C[:,2]>.5);c=mix(c,np.clip(hx(col)*1.7+.12,0,1),np.clip(th*worn*(.5+n1),0,.8));c*=(.72+.3*tw*.5+.35*n2)[:,None]
    fo=_legfold(C);sm=seam(C);c*=(1-.3*sm)[:,None];return c,tw*.0002+fo*.006+sm*.0012,np.full(n,rough),np.zeros(n)
def _legfold(C):
    k=np.exp(-((C[:,1]+3.8)/.7)**2)+np.exp(-((C[:,1]+7.0)/.8)**2)+.7*np.exp(-((C[:,1]-.2)/.6)**2);return (noise(C*np.array([1,3.2,1]),1.7,14,3)-.5)*(.35+k)
def legang(C):
    X=np.abs(C[:,0]);return np.arctan2(C[:,2]-.12,X-np.interp(C[:,1],[-7.6,-3.7,.4],[2.22,1.58,1.0]))
def seam(C): return np.exp(-(legang(C)/.05)**2)*(C[:,1]<1)
def cargo(x,col='4a4a3a',pocket=True):
    c,h,r,m=denim(x,col,.12,.9);C=x['C'];X=np.abs(C[:,0])
    if pocket:
        a=legang(C);px=(a+.1)/.85;py=(C[:,1]+2.9)/.75;b=np.maximum(np.abs(px),np.abs(py));k=1-ss(.94,1.0,b);ed=np.exp(-((b-.93)/.03)**2);fl=np.exp(-((py-.45)/.04)**2)*(b<.95);h=h+k*.005;c*=(1-.35*ed-.3*fl)[:,None]
    return c,h,r,m
def shoe(x):
    s=x['s'].sp['shoes'];uv=x['uv'];C=x['C'];n=len(C);t=C[:,0];p=C[:,1];y=C[:,2];so=y<.026;c=full(n,s.get('col','3a2a1e'));P=x['P'];n1=noise(P,60,1,3);n2=noise(P,300,1,2)
    up=np.exp(-((p-.5)/.16)**2);lace=(up>.45)*(t>.42)*(t<.8)*(np.sin(t*95)>.1);c=mix(c,hx(s.get('lace','d8d0c0')),lace*1.);tc=ss(.84,.86,t)*(1-so);c=mix(c,hx(s.get('toe',s.get('col','3a2a1e'))),tc)
    if 'stripe' in s: c=mix(c,hx(s['stripe']),((np.sin((t*1.0+np.abs(p-.5)*.8)*52)>.45)&(t>.3)&(t<.62)&(up<.4)&(~so))*1.)
    c*=(.8+.3*n1)[:,None];c=np.where(so[:,None],full(n,s.get('sole','d8d2c6'))*(.75+.25*n1)[:,None],c);h=lace*.002+tc*.001+np.where(so,np.sign(np.sin(t*90))*.0010,0)+(n2-.5)*.0003;return c,h,np.where(so,.85,s.get('rough',.55)),np.zeros(n)
def shoe_shaft(x):
    s=x['s'].sp['shoes'];n=len(x['P']);c=full(n,s.get('shaft',s.get('col','3a2a1e')))*(.75+.35*noise(x['P'],60,1,3))[:,None];return c,(noise(x['P'],40,2,2)-.5)*.002,np.full(n,s.get('rough',.55)),np.zeros(n)
def cloth(x,col,amp=.005,rough=.88,scale=1.8,weave=.0002,seed=1):
    C=x['C'];n=len(C);f=noise(C*np.array([1,2.0,1]),scale,seed,3)-.5;w=noise(C,60,seed+3,2);c=(col if isinstance(col,np.ndarray) and col.ndim==2 else full(n,col))*(.80+.25*w+.25*f)[:,None];return c,f*amp+(w-.5)*weave*2,np.full(n,rough),np.zeros(n)
def leather(col='3a2416',rough=.45,stitch=False):
    def f(x):
        P=x['P'];n=len(P);a=noise(P,110,3,3);b=noise(P,30,4,2);return full(n,col)*(.7+.35*a+.25*b)[:,None],(a-.5)*.0009,np.full(n,rough)+a*.15,np.zeros(n)
    return f
def horn(x):
    s=x['s'].sp;P=x['P'];uv=x['uv'];n=len(P);a=noise(P,60,3,3);r=np.sin(uv[:,1]*s.get('horn_rings',700)+a*2);c=full(n,s.get('horncol','4a3c30'))*(.65+.25*a+.2*r)[:,None];return c,r*.0012+(a-.5)*.001,np.full(n,.45),np.zeros(n)
def plain(col,rough=.85,amp=.0008,f=60,metal=0.):
    def g(x): P=x['P'];n=len(P);a=noise(P,f,3,3);b=noise(P,9,5,2);return full(n,col)*(.72+.35*a+.18*b)[:,None],(a-.5)*amp*2,np.full(n,rough),np.full(n,metal)
    return g
def track(x,main,stripe,zip_='d8d8d8',panel=None,tee=None,open_=0.,rough=.6):
    C=x['C'];n=len(C);isarm,at,u,v=_bodyuv(x);c,h,r,m=cloth(x,main,.006,rough,1.6);X=np.abs(C[:,0]);fr=C[:,2]>.35
    if panel: k=((C[:,1]>4.55+.25*X)&(~isarm))|(isarm&(at<.25));c=mix(c,hx(panel)*(.8+.4*(h/.006+.5))[:,None],k*1.)
    st=isarm&(np.abs(u)>.158)|0*isarm;a2=np.abs(np.abs(u)-.0);
    arm_top=isarm&(np.abs(np.abs(u)-.09)<.034);bars=(np.sin((np.abs(u)-.056)/.068*np.pi*5)>.0);c=mix(c,hx(stripe),(arm_top&bars)*1.)
    if tee is not None: k=(~isarm)&fr&(X<open_*(1+.25*(C[:,1]-1)*.3))&(C[:,1]>.2);c=mix(c,full(n,tee)*(.8+.4*(h/.006+.5))[:,None],k*1.);ed=np.exp(-((X-open_*(1+.25*(C[:,1]-1)*.3))/.05)**2)*fr*(~isarm);h=h+.004*(~k)*(~isarm)*fr;c*=(1-.3*ed)[:,None]
    else: z=np.exp(-(X/.035)**2)*fr*(~isarm);c=mix(c,hx(zip_),z*.9);h+=z*.0015*np.sign(np.sin(C[:,1]*130));m=np.maximum(m,z*.8)
    rib=np.where(isarm,ss(1.84,1.86,at),1-ss(.95,1.0,C[:,1]));c=mix(c,hx(main)*.55,rib*.8);h=h*(1-rib)+rib*.001*np.sin(u*900);return c,h,r,m
def trackpants(x,main,stripe,rough=.62):
    c,h,r,m=cloth(x,main,.007,rough,1.5);C=x['C'];X=np.abs(C[:,0]);a=legang(C);b=(np.abs(a)<.42)&(np.sin((a+.42)/.84*np.pi*5)>0)&(C[:,1]<.9);c=mix(c,hx(stripe),b*1.);h=h+_legfold(C)*.007;return c,h,r,m
def puffer(x,col,col2=None,rough=.38):
    C=x['C'];n=len(C);isarm,at,u,v=_bodyuv(x);w=.052;f=(v/w)%1;q=np.sin(f*np.pi)**.45;wr=noise(np.c_[u*26,v*9,0*u],3.2,3,3)-.5;c=full(n,col)
    if col2: c=np.where((np.floor(v/w)%4==1)[:,None],hx(col2),c)
    c=c*(.45+.5*q+.35*wr+.05)[:,None];X=np.abs(C[:,0]);z=np.exp(-(X/.05)**2)*(C[:,2]>.35)*(~isarm);c=mix(c,np.array([.1,.1,.1]),z);return c,q*.011+wr*.004*q,np.full(n,rough),np.zeros(n)
def stripes(x,cols,w=.018,vert=True,rough=.9,trim=None,amp=.006):
    C=x['C'];n=len(C);isarm,at,u,v=_bodyuv(x);k=np.floor((u if vert else v)/w+100).astype(int)%len(cols);c=np.array([hx(q) for q in cols])[k];c,h,r,m=cloth(x,c,amp,rough,1.3)
    if trim is not None:
        X=np.abs(C[:,0]);z=(X<.16)&(C[:,2]>.2)&(~isarm)&(C[:,1]>1.0);bd=z&((np.abs(X-.13)<.025)|((C[:,1]*4%1<.22)&(X<.07)));c=mix(c,hx(trim),bd*1.);h=h+bd*.002;cf=isarm&(at>1.80);c=mix(c,hx(trim),cf*(np.sin(u*300)>.0)*1.)
    return c,h,r,m
def vest(x,col,tee,open_=.55,sleeve=.12,rough=.8,rag=True,studs=None):
    C=x['C'];n=len(C);isarm,at,u,v=_bodyuv(x);X=np.abs(C[:,0]);nn=noise(C,5,3,2);k=(~(isarm&(at>sleeve+(nn-.5)*.16*rag)))&~((X<open_*(.75+.12*C[:,1]*.5))&(C[:,2]>.2)&(~isarm));a,h,r,m=cloth(x,tee,.006,.9);b,h2,_,_=cloth(x,col,.006,rough,2.2,.0004,7);c=np.where(k[:,None],b,a);h=np.where(k,h2+.006,h);r=np.where(k,rough,.9)
    if studs: s=(noise(np.floor(C*7)/1.0,1,3)>.80)&(np.linalg.norm(((C*7)%1)-.5,axis=1)<.35)&k;c=mix(c,hx(studs),s*1.);m=s*1.;r=np.where(s,.25,r);h+=s*.003
    return c,h,r,m
def flat(x,fn,rect):
    uv=x['uv'];return fn((uv[:,0]-rect[0])/rect[2],(uv[:,1]-rect[1])/rect[3],x)
PAINT=dict(horn=horn,skin=skin,eye=eye,sw=sw,hair=hair,beard=beard,hat=hat,trim=trim,scarf=scarf,shoe=shoe,shoe_shaft=shoe_shaft,strap=leather('2b1d14'),metal=lambda x:(full(len(x['P']),'b8b2a4'),np.zeros(len(x['P'])),np.full(len(x['P']),.3),np.ones(len(x['P']))))
