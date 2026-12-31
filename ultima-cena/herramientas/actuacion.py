"""La interpretacion: a partir de los tiempos de cada frase calcula, para los 3600 fotogramas, labios, risas, miradas, cejas, parpados, cuerpo y manos de los cinco."""
from camara import *
import json,soundfile as sf
from scipy.signal import butter,sosfiltfilt
FPS=24;DUR=150.;NF=int(FPS*DUR);TT=np.arange(NF)/FPS;DAT=os.environ.get('CENA','/tmp/claude-0/s/191856514490/scratchpad/cena/')
J=json.load(open(DAT+'tiempos.json')) # frases: [clave,quien,inicio,dur,archivo]  risas: [quien,inicio,dur,archivo,fuerza]
FR=J['frases'];RIS=J['risas'];T0={k:(a,a+d) for k,q,a,d,f in FR};MED=J['medianoche'];CH=J['brindis']
PIE=J['pie'] # desde aqui estan de pie, juntos
def ss_(a,b,x):x=np.clip((x-a)/(b-a+1e-9),0,1);return x*x*(3-2*x)
def suave(x,s):return nd.gaussian_filter1d(np.asarray(x,float),s*FPS,axis=0,mode='nearest')
def muelle(x,fr=2.2,z=.75): # seguimiento con peso: llega, se pasa un pelo y se asienta
    x=np.asarray(x,float);o=np.zeros_like(x);p=x[0].copy() if x.ndim>1 else x[0];v=p*0;w=2*PI*fr;h=1/FPS/4
    for i in range(len(x)):
        for _ in range(4):a=w*w*(x[i]-p)-2*z*w*v;v=v+a*h;p=p+v*h
        o[i]=p
    return o
def ruidoL(s,f,n=NF):r=rg(s);k=r.normal(size=int(DUR*f)+6);x=np.arange(n)/FPS*f;i=x.astype(int);u=x-i;u=u*u*(3-2*u);return k[i]*(1-u)+k[i+1]*u
# ------------------------------------------------------------------ labios
def labios(f):
    x,sr=sf.read(f);x=x if x.ndim==1 else x.mean(1);n=int(sr*.045);B=lambda a,b:sosfiltfilt(butter(2,[a/(sr/2),b/(sr/2)],'band',output='sos'),x)
    E=[B(200,480),B(580,1150),B(1250,1750),B(1850,3100)];N=int(len(x)/sr*FPS)+3;o=np.zeros((N,3));rm=[]
    for i in range(N):
        c=int((i/FPS+.02)*sr);a,b=max(0,c-n//2),min(len(x),c+n//2)
        if b-a<50:continue
        e=[np.sqrt((y[a:b]**2).mean())+1e-6 for y in E];o[i]=[np.sqrt((x[a:b]**2).mean()),e[1]*1.25/(e[0]+e[1]*1.25),e[3]*2.2/(e[1]+e[3]*2.2)]
    g=o[:,0]/np.percentile(o[:,0],92);op=np.clip(g,0,1.2)**.75*(.30+.85*np.clip((o[:,1]-.25)/.5,0,1));op[g<.10]=0;an=1.05+1.0*np.clip((o[:,2]-.12)/.45,0,1)+.25*np.clip(op,0,1);return np.clip(op,0,1.05),an,np.clip(g,0,1.2)
A_={q:{} for q in QUI};z0=lambda:np.zeros(NF)
for q in QUI:
    c=A_[q];c.update(boca=z0(),ancho=z0()+1.5,ene=z0(),risa=z0(),pul=z0(),son=z0()+.22,ced=z0(),cei=z0(),cea=z0(),ciego=z0(),tor=z0(),incl=z0()+.05,lado=z0(),cy=z0(),cx=z0(),cz=z0(),homb=z0(),bota=z0(),depie=z0(),resp=z0(),x=z0(),z=z0(),dien=z0()+.9,habla=z0())
def mete(d,k,i,v,op=np.maximum):n=len(v);a=max(0,i);b=min(NF,i+n);d[k][a:b]=op(d[k][a:b],v[a-i:b-i])
for k,q,a,d,f in FR:
    o,an,g=labios(f);i=int(round(a*FPS))-1;mete(A_[q],'boca',i,o);mete(A_[q],'ancho',i,an,lambda p,n:n);mete(A_[q],'ene',i,g);mete(A_[q],'habla',i,np.ones(len(o)))
for k,qs,a,d,f in J.get('coro',[]):
    for q,ff in zip(QUI,f):o,an,g=labios(ff);i=int(round(a*FPS))-1;mete(A_[q],'boca',i,np.clip(o*1.15,0,1.1));mete(A_[q],'ancho',i,an,lambda p,n:n);mete(A_[q],'ene',i,g)
for q,a,d,f,fu in RIS:
    o,an,g=labios(f);i=int(round(a*FPS))-1;n=len(o);e=ss_(0,.22,np.arange(n)/FPS)*ss_(d+.35,d-.25,np.arange(n)/FPS);n2=n+int(.9*FPS);e2=np.r_[e,np.zeros(n2-n)];t=np.arange(n2)/FPS;e2=ss_(-.1,.2,t)*ss_(d+.9,d-.2,t)
    mete(A_[q],'risa',i,e2*fu);mete(A_[q],'pul',i,np.r_[g,np.zeros(n2-n)]*fu);mete(A_[q],'boca',i,(np.r_[.30+.62*np.clip(g,0,1),np.zeros(n2-n)])*np.minimum(1,.5+.5*fu)*e2);mete(A_[q],'ancho',i,1.95+0*e,lambda p,n_:np.maximum(p,n_))
# ------------------------------------------------------------------ miradas
FIJ=dict(tele=V(52,40,ZB+4),reloj=V(-46,52,ZB+2),cielo=V(0,60,-150),centro=V(0,21.5,ZC+3),camara=V(0,32,90),brin=V(-9,36,70),publico=V(-6,29,70),copas=V(0,28,2),pub2=V(34,33,70))
GRU=dict(nacho=(-25.5,-9.6,.42),joaquin=(-13.2,-14.2,.18),fran=(0,-15.4,0.),joserra=(13.2,-14.2,-.18),jose=(25.8,-9.6,-.42)) # todos juntos detras de la mesa
TRU=dict(nacho=(-20.4,-13.4,.60),joaquin=(-10.6,-17.,.32),fran=(0,-18.4,0.),joserra=(10.6,-17.,-.32),jose=(20.6,-13.4,-.60));CC=V(0,25.6,-8.);GPO=dict(nacho=(-3.9,-.1,.8),joaquin=(-1.95,.35,-.3),fran=(0,.6,-.8),joserra=(2.05,.35,-.3),jose=(4.1,-.1,.8)) # corro apretado para los primeros planos del brindis
CORT=[(0,PIE),(PIE,121.2),(121.2,122.9),(122.9,143.5),(143.5,DUR)]
def truco(t):return 121.2<=t<122.9 or t>=143.5
def lugar(q,t):
    if truco(t):x,z,w=TRU[q];return V(x,0,z),w
    if t>=PIE:x,z,w=GRU[q];return V(x,0,z),w
    return sitio(q)
def cabeza(q,t):p,w=lugar(q,t);d=ss_(MED+.05,MED+.6,t);return p+V(S(w)*1.2,25.6+4.9*d,C(w)*1.2)
import direccion as DIR
habl=[(a,a+d,q,k) for k,q,a,d,f in FR];LAT=dict(fran=.16,jose=.34,joserra=.22,nacho=.27,joaquin=.12)
for n_,q in enumerate(QUI):
    c=A_[q];ob=[None]*NF
    for i in range(NF):
        t=TT[i];ta='plato' if S(t*.37+n_*2)>.55 else 'centro';act=[h for h in habl if h[0]+LAT[q]<=t<h[1]+1.1]
        if act:
            h=act[-1];ta=h[2]
            if h[2]==q:ta=DIR.A_QUIEN.get(h[3],'centro')
        ob[i]=ta
    for a,b,quien,ta in DIR.MIRADAS:
        if q in (QUI if quien=='todos' else quien.split()):
            for i in range(max(0,int((a+LAT[q]*.6)*FPS)),min(NF,int(b*FPS))):ob[i]=ta if ta!=q else 'centro'
    Y_=np.zeros((NF,2))
    for i in range(NF):
        t=TT[i];h=cabeza(q,t);w=lugar(q,t)[1];ta=ob[i]
        if ta=='plato':p=h+V(S(w)*7,-12,C(w)*7)
        elif ta in QUI:p=cabeza(ta,t)
        else:p=FIJ[ta]
        d=p-h;ya=np.arctan2(d[0],d[2])-w;ya=(ya+PI)%(2*PI)-PI;Y_[i]=[np.clip(ya,-1.9,1.9),np.clip(-np.arctan2(d[1],np.hypot(d[0],d[2])),-.8,.8)]
    TRZ=[(int(np.ceil(a*FPS-1e-6)),int(np.ceil(b*FPS-1e-6))) for a,b in CORT];L=np.zeros_like(Y_) # el corte de sitio no arrastra la mirada
    for a,b in TRZ:L[a:b]=muelle(Y_[a:b]*np.array([.80 if a==0 else .55,.70]),1.3,.85)
    tor=np.concatenate([suave(Y_[a:b,0]*.26,.35) for a,b in TRZ]);c['tor']+=np.clip(tor,-.42,.42);cy=np.clip(L[:,0]-c['tor'],-1.02,1.02);c['cy']+=cy;c['cx']+=np.clip(L[:,1],-.45,.5)
    c['mx']=np.clip((Y_[:,0]-c['tor']-cy)*1.7,-1,1);c['mx']=suave(c['mx'],.03);c['my']=suave(np.clip(-(Y_[:,1]-L[:,1])*2.2,-1,1),.03);c['ob']=ob
# ------------------------------------------------------------------ cuerpo vivo
for n_,q in enumerate(QUI):
    c=A_[q];r=lambda k,f:ruidoL(n_*17+k,f);en_=suave(c['ene'],.05);ri=suave(c['risa'],.06);pu=suave(c['pul'],.025);ag=dict(fran=1.,jose=.75,joserra=1.05,nacho=.85,joaquin=1.35)[q]
    c['resp']=S(TT*(1.5+.13*n_)+n_);c['homb']+=.10*c['resp']+pu*.75*ri;c['bota']+=pu*.55*ri;c['incl']+=.018*r(1,.35)-ri*.13*(1+.5*S(TT*1.7+n_))+.07*suave(c['habla'],.25);c['lado']+=.03*r(2,.3)+ri*.05*S(TT*2.3+n_*1.7)
    c['cx']+=.028*r(3,.6)+(en_-.45)*.16*ag*suave(c['habla'],.08)-ri*.24+pu*.13*ri;c['cy']+=.035*r(4,.5)+.06*ag*suave(c['habla'],.1)*r(5,1.6);c['cz']+=.035*r(6,.4)+.055*ag*suave(c['habla'],.12)*r(7,1.1)+ri*.10*S(TT*2.1+n_*2.2)
    c['ced']+=.10*r(8,.5)+.55*suave(c['habla'],.08)*np.clip(r(9,1.5),-.6,1.2)+ri*.5;c['cei']+=.10*r(10,.5)+.55*suave(c['habla'],.08)*np.clip(r(9,1.5)*.6+r(11,1.5)*.5,-.6,1.2)+ri*.5
    b=rg(50+n_);t=b.uniform(.5,2.5)
    while t<DUR:i=int(t*FPS);c['ciego'][i:i+4]=np.maximum(c['ciego'][i:i+4],[.6,1.,1.,.45][:len(c['ciego'][i:i+4])]);t+=b.uniform(1.6,4.6)
    for a,z_,qs,d in DIR.CARAS:
        if q in(QUI if qs=='todos' else qs.split()):
            w=ss_(a,a+.22,TT)*ss_(z_+.3,z_,TT)
            for k,v in d.items():c[k]=c[k]*(1-w)+(c[k]*(0 if k in('son',) else 1)+v)*w
    c['son']=np.clip(suave(c['son'],.05)+ri*.55,-1,1);c['depie']=ss_(MED+.05,MED+.55+.06*n_,TT);c['depie']+=.10*np.exp(-np.maximum(0,TT-MED-.55)*5)*S(np.maximum(0,TT-MED-.55)*14)*(TT>MED+.55)
    sal=np.zeros(NF)
    for a,b in DIR.SALTOS:t=(TT-a+.05*n_);w=(t>0)*(TT<b);sal+=w*abs(S(t*7.2+n_*.5))*1.5*ss_(b,b-.8,TT)
    c['bota']+=sal
    for a,z_,qs,d in DIR.CUERPO:
        if q in(QUI if qs=='todos' else qs.split()):
            w=muelle(((TT>a)&(TT<z_)).astype(float),1.9,.7)
            for k,v in d.items():c[k]=c[k]+w*v
    # el pelo va detras de la cabeza
    yw=c['cy']+c['tor'];vy=np.gradient(suave(yw,.04))*FPS;vx=np.gradient(suave(c['bota']+c['cx']*3,.04))*FPS;c['cox']=np.clip(muelle(-vy*1.0,1.6,.35),-3,3);c['coz']=np.clip(muelle(-vx*.10,1.6,.35),-2,2)
# ------------------------------------------------------------------ manos
def gesto(g,sg,u,t,q,ex):
    """posicion en coordenadas del asiento (lado, alto, frente), dedos, dorso, forma. u: segundos desde el inicio"""
    s=float(sg);o=S(u*2*PI*1.6);o2=S(u*2*PI*.9+.6)
    if g=='mesa':return (s*4.5,YT+1.0,6.1),(-s*.35,-.12,1),(0,1,0),'relax'
    if g=='copa':return (s*4.9,YT+3.4,7.6),(-s*.15,.05,1),(s,.1,.1),'copa'
    if g=='alza':return (s*7.7+.3*o2,23.4+.5*o2,6.2),(-s*.1,.25,1),(s,.1,.1),'copa'
    if g=='sost':return (s*5.2+.2*o2,17.5+.35*o2,7.2),(-s*.2,.2,1),(s,.1,.1),'copa'
    if g=='aupa':return (s*4.5+.2*o2,20.9+.6*o,8.8),(-s*.2,.2,1),(s,.1,.1),'copa'
    if g=='brinda':return (s*2.6,26.4,8.6),(-s*.45,.2,1),(s,.1,.2),'copa'
    if g=='bebe':k=ss_(.25,.7,u);return (s*(3.2-1.1*k),20.6+1.6*k,7.4),(-s*.55,.2,.9),(s*.8,.1,.5),'copa'
    if g=='senala':
        d=ex;return (s*4.8+d[0]*3.2,17.3-(1.7 if abs(d[0])>.8 else 0)+.4*o+d[1]*4.,5.6+d[2]*4.2),tuple(d+V(0,.06*o,0)),(0,1,0),'senala'
    if g=='abre':return (s*(8.2+.4*o2),19.3+.8*abs(S(u*4.2)),5.2),(s*.75,.55,.65),(s*.15,-.75,-.6),'abierta'
    if g=='explica':return (s*((8.0 if DIR.COPA[q]==sg and (t<120 or t>138) else 5.6)+.4*o2),17.5+1.0*o,6.4 if DIR.COPA[q]==sg else 7.8),(-s*.25,.55,1),(s*.55,.25,-.35),'abierta'
    if g=='junta':return (s*3.0,18.2+.7*o,7.6),(-s*.1,.85,.55),(s*.9,0,.3),'pinza'
    if g=='golpe':k=abs(S(u*2*PI*1.75));return (s*(7.1 if DIR.COPA[q]==sg else 4.4),YT+1.1+3.2*k,6.6),(-s*.2,.1+.3*k,1),(0,1,-.1),'plana'
    if g=='cabeza': # la palma sigue a la cabeza, por delante de las gafas
        c=A_[q];k=min(NF-1,max(0,int(t*FPS)));v=lambda n,d=0.:float(c[n][k]) if n in c else d;from actores import F as FI
        Rc=ry(v('giro'))@rx(v('incl'))@rz(v('lado'));Rt=Rc@ry(v('tor'))@rx(v('pecho'));Rh=Rc@ry(v('tor')*.35)@ry(v('cy'))@rx(v('cx')-v('incl')*.75)@rz(v('cz'));cz=FI[q].get('cz',1.)
        P=V(v('x'),10.4+v('bota'),v('z'))+Rt@V(0,9.3*.93+1.2,0)+Rh@V(0,5.6*cz,.5)+Rh@V(s*1.9,1.3+.12*S(u*7),7.7*cz);return P-V(v('x'),v('bota')*.8,v('z')),Rh@V(-s*.62,.78,.06),Rh@V(s*.1,.05,1),'abierta'
    if g=='pecho':return (-s*.2,16.8,5.0),(-s*1,.25,.15),(0,.1,1),'plana'
    if g=='barba':return (s*1.6,20.6+.25*o,6.6),(-s*.5,.85,-.1),(s*.3,-.1,1),'relax'
    if g=='no':return (s*6.6,19.4,7.4),(s*.32*S(u*2*PI*2.2),1,.12),(s*.2,0,-1),'senala'
    if g=='puno':return (s*1.0,21.2+.25*S(u*2*PI*3.),6.9),(-s*.8,.55,.1),(s*.3,.1,1),'puno'
    if g=='arriba':return (s*(8.3+.6*o2),30.2+1.2*o,4.2),(s*.2,1,.1),(0,.1,-1),'puno' if ex is None else ex
    if g=='hombro':return (s*8.6,20.6,1.2),(s*.8,.1,-.35),(0,1,0),'plana'
    if g=='come':
        c=(u%2.6)/2.6;k=ss_(.18,.42,c)*ss_(.80,.58,c);return (s*(3.4-1.6*k),YT+2.6+6.6*k,8.2-1.4*k),(-s*.75,-.25+.45*k,.55),(s*.25,1,.2),'pinza'
    if g=='para':return (s*4.4,21.6,8.2),(s*.1,1,.15),(0,.1,-1),'abierta'
    if g=='calla':return (s*(7.6 if DIR.COPA[q]==sg else 6.4),19.5+1.6*S(u*2*PI*2.4),7.2),(-s*.1,.25,1),(0,1,-.15),'plana'
    raise KeyError(g)
REP={q:{1:'mesa',-1:'mesa'} for q in QUI}
MAN={q:{} for q in QUI}
def forma(q,sg,i): # mezcla la postura de reposo y los gestos que toquen
    t=TT[i];w0=V(0,0,0);G_=DIR.MANOS.get((q,sg),[]);pe=[];
    for a,b,g,ex in G_:
        if a-.02<=t<b+.42:pe.append((ss_(a,a+.30,t)*ss_(b+.42,b,t),g,ex,t-a))
    p,d,n,f=gesto('mesa',sg,t,t,q,None);p,d,n=map(lambda x:np.array(x,float),(p,d,n));p[1]+=.04*S(t*2+sg)
    for w,g,ex,u in pe:
        if g=='senala':h=cabeza(ex,t)-(cabeza(q,t)-V(0,6.5,0));l=lugar(q,t)[1];h=ry(l).T@h;ex=h/np.linalg.norm(h)
        P2,D2,N2,F2=gesto(g,sg,u,t,q,ex);k=1+.10*S(PI*min(1,w))*(w<1);p=p*(1-w)+np.array(P2)*w+V(0,1.1*S(PI*w),0)*(w<1);d=d*(1-w)+np.array(D2)*w;n=n*(1-w)+np.array(N2)*w;f=F2 if w>.38 else f
    return p,d,n,f
COPAS_=dict(jose='cer',nacho='cav',fran='cav',joserra='vin',joaquin='cav');TC=[CH,144.0]
def tramo_copa(q): # ratos en que la copa va en la mano
    sg=DIR.COPA[q];o=[]
    for a,b,g,ex in DIR.MANOS.get((q,sg),[]):
        if g in('copa','alza','brinda','bebe','sost') or ex=='copa':
            if o and a<=o[-1][1]+.45:o[-1][1]=b
            else:o.append([a,b])
    return [(a+.26,b+.12) for a,b in o]
TCO={q:tramo_copa(q) for q in QUI}
def nivel(q,t):n=dict(fran=.95,jose=.72,joserra=.60,nacho=.80,joaquin=.68)[q];b=sum(.10*ss_(a+.7,b_,t) for a,b_,g,_ in DIR.MANOS.get((q,DIR.COPA[q]),[]) if g=='bebe');return n-b+(.18 if t>102 else 0)
def pose(q,i):
    c=A_[q];t=TT[i];P_,w=lugar(q,t);R0=ry(w);p={k:float(v[i]) for k,v in c.items() if k!='ob'};p.update(pos=P_,yaw=w);dep=4.9*p['depie']
    for sg,k in((1,'d'),(-1,'i')):
        h,d,n,f=forma(q,sg,i);h=h+V(p['x'],dep+p['bota']*.8*ss_(YT+1.1,YT+4.2,h[1]),p['z']);p['m'+k]=P_+R0@h;p['f'+k]=(f,R0@d,R0@n);p['c'+k]=(.75,-.55,-.6) if h[1]<YT+8 else (.95,-.25,-.35)
        if truco(t) and sg==DIR.COPA[q]: # la copa manda y la mano la sigue
            tc=TC[0] if t<123 else TC[1];u=t-tc;ap=5.2*ss_(0,-.62,u)+(.55*abs(S(u*9))*np.exp(-u*3.2)+1.3*ss_(.5,1.5,u) if u>0 else 0);dq=P_-CC;dq[1]=0;dq/=np.linalg.norm(dq);G_=CC+V(*GPO[q])+dq*ap+V(0,.25*S(t*1.7+sg+OB[q])-.5*ap*.25,0);Z_=np.cross(V(0,1,0),dq)*sg*-1.;Z_=Z_*(1 if Z_@(R0@V(sg,0,0))>0 else -1);Y2=-dq*.8+V(0,.12,0);Y2/=np.linalg.norm(Y2)
            p['m'+k]=G_+Z_*1.05-Y2*.55;p['f'+k]=('copa',Y2,Z_);p['eje']=G_
    return p
