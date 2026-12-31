"""La interpretacion: labios, risas, miradas, cejas, parpados, cuerpo, pasos y manos de los once en los 3840 fotogramas."""
from camara import *
import soundfile as sf
from scipy.signal import butter,sosfiltfilt
from reparto import *
import direccion as DIR
NF=int(FPS*DUR);TT=np.arange(NF)/FPS
def ss_(a,b,x):x=np.clip((x-a)/(b-a+1e-9),0,1);return x*x*(3-2*x)
def suave(x,s):return nd.gaussian_filter1d(np.asarray(x,float),s*FPS,axis=0,mode='nearest')
def muelle(x,fr=2.2,z=.75):
    x=np.asarray(x,float);o=np.zeros_like(x);p=x[0].copy() if x.ndim>1 else x[0];v=p*0;w=2*PI*fr;h=1/FPS/4
    for i in range(len(x)):
        for _ in range(4):a=w*w*(x[i]-p)-2*z*w*v;v=v+a*h;p=p+v*h
        o[i]=p
    return o
def ruidoL(s,f,n=NF):r=rg(s);k=r.normal(size=int(DUR*f)+6);x=np.arange(n)/FPS*f;i=x.astype(int);u=x-i;u=u*u*(3-2*u);return k[i]*(1-u)+k[i+1]*u
# ------------------------------------------------------------------ sitio de cada uno, fotograma a fotograma
POS={};TRZ={};I_=lambda t:int(np.ceil(t*FPS-1e-6))
for q in QUI:
    p=np.zeros((NF,4));tr=np.zeros(NF,int);mov=np.zeros(NF);sid=np.zeros(NF,int)
    for k,s in enumerate(SEG[q]):
        a,b=max(0,I_(s[0])),min(NF,I_(s[1]))
        if b<=a:continue
        n0=np.array(s[2],float);n1=np.array(s[3],float) if len(s)>3 else n0;u=np.clip((TT[a:b]-s[0])/(s[1]-s[0]),0,1);d=np.hypot(*(n1-n0)[:2]);v=d/(s[1]-s[0]);u=u if v>30 else u*u*(3-2*u)*.6+u*.4;p[a:b]=n0+(n1-n0)*u[:,None];mov[a:b]=v if d>6 else 0;sid[a:b]=k
    c=[0]+[i for i in range(1,NF) if np.hypot(*(p[i]-p[i-1])[:2])>9. or any(abs(TT[i]-x)<.5/FPS for x in (S6,GR,S3,S4,S4B,S5) )]+[NF];TRZ[q]=[(a,b) for a,b in zip(c[:-1],c[1:]) if b>a]
    for a,b in TRZ[q]:p[a:b,2]=muelle(p[a:b,2],1.5,.85);p[a:b,3]=np.clip(suave(p[a:b,3],.10),0,1) # los giros y el levantarse, con peso
    vel=np.zeros(NF);ds=np.r_[0,np.hypot(*np.diff(p[:,:2],axis=0).T)]
    for a,b in TRZ[q]:ds[a]=0
    vel=np.concatenate([suave(ds[a:b]*FPS,.05) for a,b in TRZ[q]]);POS[q]=(p,vel,np.cumsum(ds))
fi=lambda t:min(NF-1,max(0,int(t*FPS+1e-6)))
TARIMA=10.6;ALTOS={'isaac','olivero','bernal','pepe','riano','pozuelo'}
def lugar(q,t):p=POS[q][0][fi(t)];return V(p[0],TARIMA if q in ALTOS and t>=GR else 0,p[1]),p[2]
def cabeza(q,t):p,w=lugar(q,t);d=POS[q][0][fi(t)][3];return p+V(S(w)*1.2,25.6+4.9*d,C(w)*1.2)
# ------------------------------------------------------------------ labios
def labios(f):
    x,sr=sf.read(f);x=x if x.ndim==1 else x.mean(1);n=int(sr*.045);B=lambda a,b:sosfiltfilt(butter(2,[a/(sr/2),b/(sr/2)],'band',output='sos'),x)
    E_=[B(200,480),B(580,1150),B(1250,1750),B(1850,3100)];N=int(len(x)/sr*FPS)+3;o=np.zeros((N,3))
    for i in range(N):
        c=int((i/FPS+.02)*sr);a,b=max(0,c-n//2),min(len(x),c+n//2)
        if b-a<50:continue
        e=[np.sqrt((y[a:b]**2).mean())+1e-6 for y in E_];o[i]=[np.sqrt((x[a:b]**2).mean()),e[1]*1.25/(e[0]+e[1]*1.25),e[3]*2.2/(e[1]+e[3]*2.2)]
    g=o[:,0]/np.percentile(o[:,0],92);op=np.clip(g,0,1.2)**.75*(.30+.85*np.clip((o[:,1]-.25)/.5,0,1));op[g<.10]=0;an=1.05+1.0*np.clip((o[:,2]-.12)/.45,0,1)+.25*np.clip(op,0,1);return np.clip(op,0,1.05),an,np.clip(g,0,1.2)
A_={q:{} for q in QUI};z0=lambda:np.zeros(NF)
for q in QUI:
    c=A_[q];c.update(boca=z0(),ancho=z0()+1.5,ene=z0(),risa=z0(),pul=z0(),son=z0()+.18,ced=z0(),cei=z0(),cea=z0(),ciego=z0(),tor=z0(),incl=z0()+.03,lado=z0(),cy=z0(),cx=z0(),cz=z0(),homb=z0(),bota=z0(),resp=z0(),x=z0(),z=z0(),dien=z0()+.9,habla=z0())
def mete(d,k,i,v,op=np.maximum):n=len(v);a=max(0,i);b=min(NF,i+n);d[k][a:b]=op(d[k][a:b],v[a-i:b-i])
for k,q,a,d,f in FR:o,an,g_=labios(f);i=int(round(a*FPS))-1;mete(A_[q],'boca',i,o);mete(A_[q],'ancho',i,an,lambda p,n:n);mete(A_[q],'ene',i,g_);mete(A_[q],'habla',i,np.ones(len(o)))
for k,qs,a,d,f in J.get('coro',[]):
    for q,ff in zip(QUI,f):o,an,g_=labios(ff);i=int(round(a*FPS))-1;mete(A_[q],'boca',i,np.clip(o*1.15,0,1.1));mete(A_[q],'ancho',i,an,lambda p,n:n);mete(A_[q],'ene',i,g_)
for q,a,d,f,fu in RIS:
    o,an,g_=labios(f);i=int(round(a*FPS))-1;n=len(o);n2=n+int(.9*FPS);t=np.arange(n2)/FPS;e2=ss_(-.1,.2,t)*ss_(d+.9,d-.2,t)
    mete(A_[q],'risa',i,e2*fu);mete(A_[q],'pul',i,np.r_[g_,np.zeros(n2-n)]*fu);mete(A_[q],'boca',i,(np.r_[.30+.62*np.clip(g_,0,1),np.zeros(n2-n)])*np.minimum(1,.5+.5*fu)*e2);mete(A_[q],'ancho',i,1.95+0*o,lambda p,n_:np.maximum(p,n_))
# ------------------------------------------------------------------ miradas
RELOJ=V(56,55,ZB+2)
def fijo(ta,q,t,h,w):
    f=V(S(w),0,C(w));l=V(C(w),0,-S(w));s=set_t(t)
    if ta=='equipo':a=t*.42+.8*S(t*.23);return h+f*30+l*26*S(a*2.1)+V(0,-1.5,0) if s=='ofi' else h+f*30+l*34*S(a*2.0)+V(0,-1.,0)
    if ta=='papel':return h+f*7.5+V(0,-7.5,0)
    if ta=='papel2':return cabeza('riano',t)+V(0,-6,7)
    if ta=='papel_alto':return h+f*8+l*(-6)+V(0,5,0)
    if ta=='pantalla':return h+f*12+l*(5 if q!='maria' else -5)+V(0,-4,0)
    if ta=='telefono':return h+f*8+l*4+V(0,-9,0)
    if ta=='plano':return h+f*9+V(0,-14,0)
    if ta=='pesa':return h+f*7-l*6+V(0,-4,0)
    if ta=='suelo':return h+f*8+V(0,-13,0)
    if ta=='reloj':return RELOJ
    if ta=='atras':return V(-3,29,-90)
    if ta=='arriba':return h+f*30+V(l[0]*0,11,0)
    if ta=='lejos':return h+f*24+l*5+V(0,2.5+2*S(t*1.3),0)
    if ta=='tarea':return h+f*10+l*2+V(0,-6.5,0)
    return h+f*30+V(0,-.5,0) # frente
habl=[(a,a+d,q,k) for k,q,a,d,f in FR];LAT={q:.12+.03*((i*7)%6) for i,q in enumerate(QUI)};CAM_={}
def mirar(planos): # se llama cuando ya se conocen las camaras
    CAM_['f']=planos
VEC=dict(matarin='frente',bernal='pantalla',olivero='bustos',riano='sergio',sergio='riano',pozuelo='bustos',bustos='pozuelo',pepe='pozuelo',maria='tarea',isaac='pepe',eli='tarea')
def grupo(k): # quien puede oir la frase
    t=A0[k];s=set_t(t);return s
for n_,q in enumerate(QUI):
    c=A_[q];ob=[None]*NF
    for i in range(NF):
        t=TT[i];s=set_t(t);ta=('tarea' if S(t*.41+n_*2)>-.2 else VEC[q]) if s=='ofi' else 'frente' if s!='fie' else 'matarin' if S(t*.31+n_)>0 else QUI[(n_+3)%11];act=[h for h in habl if h[0]+LAT[q]<=t<h[1]+.9 and (set_t(h[0])==s or h[3]=='m1')]
        if act:
            h=act[-1];ta=h[2]
            if h[2]==q:ta=DIR.A_QUIEN.get(h[3],'frente')
        ob[i]=ta
    for a,b,quien,ta in DIR.MIRADAS:
        if q in quien.split():
            for i in range(max(0,int((a+LAT[q]*.6)*FPS)),min(NF,int(b*FPS))):ob[i]=ta if ta!=q else 'frente'
    c['ob']=ob
def resuelve(camaras):
    """camaras: posicion de camara por fotograma"""
    for n_,q in enumerate(QUI):
        c=A_[q];ob=c['ob'];Y_=np.zeros((NF,2))
        for i in range(NF):
            t=TT[i];h=cabeza(q,t);w=POS[q][0][i,2];ta=ob[i];p=cabeza(ta,t) if ta in QUI else camaras[i] if ta=='camara' else fijo(ta,q,t,h,w);d=p-h;ya=np.arctan2(d[0],d[2])-w;ya=(ya+PI)%(2*PI)-PI;li=9. if t<S3 or ta=='atras' else .72 if t<S4 else .86 if t<S4B else 1.05 if t<S6 else .92;Y_[i]=[np.clip(ya,-1.9,1.9) if li>8 else li*np.tanh(ya/li),np.clip(-np.arctan2(d[1],np.hypot(d[0],d[2])),-.8,.8)]
        L=np.zeros_like(Y_);tz=TRZ[q]
        for a,b in tz:L[a:b]=muelle(Y_[a:b]*np.array([.76 if TT[a]<S6 else .62,.70]),1.5,.85)
        tor=np.concatenate([suave(Y_[a:b,0]*.26,.35) for a,b in tz]);c['tor']+=np.clip(tor,-.42,.42);cy=np.clip(L[:,0]-c['tor'],-1.10,1.10);c['cy']+=cy;c['cx']+=np.minimum(np.clip(L[:,1],-.45,.5),.5-.36*np.clip(suave(c['habla'],.30)*1.4,0,1))
        c['mx']=suave(np.clip((Y_[:,0]-c['tor']-cy)*1.7,-1,1),.03);c['my']=suave(np.clip(-(Y_[:,1]-L[:,1])*2.2,-1,1),.03);cuerpo(n_,q)
# ------------------------------------------------------------------ cuerpo vivo
AG=dict(matarin=.70,bernal=1.1,olivero=1.2,riano=1.35,sergio=.65,pozuelo=.95,bustos=1.,pepe=1.05,maria=1.,isaac=1.25,eli=1.)
def cuerpo(n_,q):
    c=A_[q];r=lambda k,f:ruidoL(n_*17+k,f);en_=suave(c['ene'],.05);ri=suave(c['risa'],.06);pu=suave(c['pul'],.025);ag=AG[q];v=POS[q][1];co_=ss_(35,70,v);an_=ss_(4,18,v)*(1-co_);fa=2*PI*POS[q][2]/np.where(co_>.5,23.,13.)
    c['resp']=S(TT*(1.5+.07*n_)+n_);c['homb']+=.10*c['resp']+pu*.75*ri;c['bota']+=pu*.55*ri+co_*(1.9*abs(S(fa))-.6)+an_*.35*abs(S(fa));c['incl']+=.018*r(1,.35)-ri*.13*(1+.5*S(TT*1.7+n_))+.05*suave(c['habla'],.25);c['lado']+=.03*r(2,.3)+ri*.05*S(TT*2.3+n_*1.7)+an_*.03*S(fa);c['tor']+=.16*co_*S(fa)+.06*an_*S(fa)
    c['cx']+=.028*r(3,.6)+(en_-.45)*.16*ag*suave(c['habla'],.08)-ri*.24+pu*.13*ri;c['cy']+=.035*r(4,.5)+.06*ag*suave(c['habla'],.1)*r(5,1.6);c['cz']+=.035*r(6,.4)+.055*ag*suave(c['habla'],.12)*r(7,1.1)+ri*.10*S(TT*2.1+n_*2.2)
    c['ced']+=.10*r(8,.5)+.55*suave(c['habla'],.08)*np.clip(r(9,1.5),-.6,1.2)+ri*.5;c['cei']+=.10*r(10,.5)+.55*suave(c['habla'],.08)*np.clip(r(9,1.5)*.6+r(11,1.5)*.5,-.6,1.2)+ri*.5
    b=rg(50+n_);t=b.uniform(.5,2.5)
    while t<DUR:i=int(t*FPS);c['ciego'][i:i+4]=np.maximum(c['ciego'][i:i+4],[.6,1.,1.,.45][:len(c['ciego'][i:i+4])]);t+=b.uniform(1.6,4.6)
    for a,z_,qs,d in DIR.CARAS:
        if q in qs.split():
            w=ss_(a,a+.22,TT)*ss_(z_+.3,z_,TT)
            for k,v_ in d.items():c[k]=c[k]*(1-w)+(c[k]*(0 if k in('son','dien') else 1)+v_)*w
    c['son']=np.clip(suave(c['son'],.05)+ri*.55,-1,1);c['depie']=POS[q][0][:,3].copy();sal=np.zeros(NF)
    for a,b_ in DIR.SALTOS:t=(TT-a+.05*n_);w=(t>0)*(TT<b_);sal+=w*abs(S(t*7.2+n_*.5))*1.4*ss_(b_,b_-.8,TT)
    c['bota']+=sal
    for a,z_,qs,d in DIR.CUERPO:
        if q in qs.split():
            w=muelle(((TT>a)&(TT<z_)).astype(float),1.9,.7)
            for k,v_ in d.items():c[k]=c[k]+w*v_
    yw=c['cy']+c['tor'];vy=np.gradient(suave(yw,.04))*FPS;vx=np.gradient(suave(c['bota']+c['cx']*3,.04))*FPS;c['cox']=np.clip(muelle(-vy*1.0,1.6,.35),-3,3);c['coz']=np.clip(muelle(-vx*.10-np.clip(v,0,90)*.022,1.6,.35),-2.6,2)
    c['_co'],c['_an'],c['_fa']=co_,an_,fa
# ------------------------------------------------------------------ manos
AN={q:1+max(0,F[q].get('an',1.)-1)*.8 for q in QUI}
SOLO_SENTADO=('tecla','sella')
def gesto(g,sg,u,t,q,ex):
    """posicion en coordenadas del asiento (lado, alto, frente), dedos, dorso, forma. u: segundos desde el inicio"""
    s=float(sg);o=S(u*2*PI*1.6);o2=S(u*2*PI*.9+.6);w=AN[q];cs=DIR.CS[q]==sg
    if g=='cae':return (s*(6.3*w+.1*o2),8.6,1.2),(s*.08,-1,.18),(s,.05,.25),'relax'
    if g=='mesa':return (s*4.5,YT+1.0,6.1),(-s*.35,-.12,1),(0,1,0),'relax'
    if g=='tecla':k=S(t*19+sg*1.7)*(S(t*2.3+sg)>-.55);return (s*2.3+.5*S(t*3.1+sg),YT+1.5+.35*k,8.3),(-s*.18,-.30,1),(0,1,.1),'relax'
    if g=='sella':k=(u%1.1)/1.1;h=ss_(0,.35,k)*ss_(.62,.45,k);return (s*3.4,YT+1.6+5.5*h,8.6),(-s*.5,-.55+.3*h,.8),(s*.2,1,.1),'puno'
    if g=='alza':return (s*7.7+.3*o2,23.4+.5*o2,6.2),(-s*.1,.25,1),(s,.1,.1),'copa'
    if g=='sost':return (s*(4.6*w)+.2*o2,15.4+.35*o2,6.6),(-s*.25,.2,1),(s,.1,.1),'copa'
    if g=='aupa':return (s*5.2*w+.2*o2,20.6+.6*o,7.8),(-s*.2,.2,1),(s,.1,.1),'copa'
    if g=='brinda':return (s*(6.2*w)+.3*o2,27.6+.9*o2,6.0),(-s*.25,.35,1),(s,.1,.2),'copa'
    if g=='senala':
        d=ex;return (s*4.8*w+d[0]*3.2,17.3-(1.7 if abs(d[0])>.8 else 0)+.4*o+d[1]*4.,5.6+d[2]*4.2),tuple(d+V(0,.06*o,0)),(0,1,0),'senala'
    if g=='senala_up':return (s*(5.4*w),21.6+.7*o,6.6),(-s*.1,1,.25),(s*.3,0,-1),'senala'
    if g=='senala_lado':return (s*7.8*w,17.4+.3*o,3.6),(s*.9,.15,-.45),(0,1,0),'senala'
    if g=='senala_pap':return (s*.6+.5*S(u*5),15.6+.8*S(u*3.7),9.2),(-s*.85,.35,.2),(s*.3,.2,1),'senala'
    if g=='senala_pl':return (s*3.+1.5*S(u*2.2),YT+2.-4.9,9.2),(-s*.3,-.5,1),(0,1,.3),'senala'
    if g=='ordena':return (s*(5.2*w)+.8*S(u*4.4),18.4+.7*S(u*5.8),7.4),(-s*.15,.45,1),(0,1,-.4),'plana'
    if g=='abre':return (s*(8.0*w+.4*o2),18.2+.8*abs(S(u*4.2)),5.2),(s*.75,.45,.65),(s*.1,-.85,-.5),'abierta'
    if g=='ofrece':return (s*(5.6*w),15.4+.5*o,7.6),(s*.15,.15,1),(s*.1,-1,.1),'abierta'
    if g=='explica':return (s*(5.8*w+.4*o2),17.0+1.0*o,7.2),(-s*.25,.55,1),(s*.55,.25,-.35),'abierta'
    if g=='junta':return (s*3.0*w,17.6+.7*o,7.8),(-s*.1,.85,.55),(s*.9,0,.3),'pinza'
    if g=='pinza':return (s*4.6*w,19.0+.2*o,7.4),(-s*.25,.9,.3),(s*.8,0,-.4),'pinza'
    if g=='golpe':k=abs(S(u*2*PI*1.75));return (s*4.6,YT+1.1+3.2*k,7.2),(-s*.2,.1+.3*k,1),(0,1,-.1),'plana'
    if g in('cabeza','cabeza_no','tel','gafas'):
        c=A_[q];k=min(NF-1,max(0,int(t*FPS)));v=lambda n,d=0.:float(c[n][k]) if n in c else d;Rc=rx(v('incl'))@rz(v('lado'));Rt=Rc@ry(v('tor'));Rh=Rc@ry(v('tor')*.35)@ry(v('cy'))@rx(v('cx')-v('incl')*.75)@rz(v('cz'))
        P=V(v('x'),10.4+v('bota'),v('z'))+Rt@V(0,9.3*.93+1.2,0)+Rh@V(0,5.6,.5);D=V(v('x'),v('bota')*.8,v('z'))
        if g=='tel':return P+Rh@V(s*7.0,-1.6,1.9)-D,Rh@V(-s*.25,.9,-.2),Rh@V(s,.2,0),'copa'
        if g=='gafas':
            if u<.42:return P+Rh@V(s*4.6,.2,6.4)-D,Rh@V(-s*.8,.5,.1),Rh@V(s*.3,.1,1),'pinza'
            return (s*7.2,18.2+.6*o,7.2),(-s*.4,.6,.5),(s*.5,.1,.6),'pinza'
        d=.7*S(u*3.1) if g=='cabeza_no' else 0;return P+Rh@V(s*1.9+d,1.3+.12*S(u*7),7.7)-D,Rh@V(-s*.62,.78,.06),Rh@V(s*.1,.05,1),'abierta'
    if g=='pecho':return (-s*.2,15.6,5.2),(-s*1,.25,.15),(0,.1,1),'plana'
    if g=='barba':return (s*1.6,19.6+.25*o,6.8),(-s*.5,.85,-.1),(s*.3,-.1,1),'relax'
    if g=='no':return (s*6.4*w,18.6,7.4),(s*.32*S(u*2*PI*2.2),1,.12),(s*.2,0,-1),'senala'
    if g=='uno':return (s*6.4*w,19.4,7.0),(0,1,.1),(s*.2,0,-1),'senala'
    if g=='dicta':return (s*(5.2*w),19.4+1.3*S(u*2*PI*1.35),7.6),(-s*.1,1,.3),(s*.4,0,-1),'senala'
    if g=='pulgar':return (s*4.6*w,17.6+.5*o,6.8),(-s*1,.1,.15),(0,.0,1),'puno'
    if g=='pulgar_puerta':return (s*(8.2*w),17.0+.5*o,1.6+.8*o),(-s*.35,.3,.9),(-s*.9,.2,.2),'puno'
    if g=='arriba':return (s*(8.0*w+.6*o2),28.6+1.2*o,3.6),(s*.2,1,.1),(0,.1,-1),'puno' if ex is None else ex
    if g=='para':return (s*4.4*w,20.4,8.2),(s*.1,1,.15),(0,.1,-1),'abierta'
    if g=='calla':return (s*(6.0*w),17.6+1.6*S(u*2*PI*2.0),7.6),(-s*.1,.25,1),(0,1,-.15),'plana'
    if g=='jarra':return (s*(4.9*w),6.6,1.4),(-s*.55,-.45,.75),(s*.8,.4,.2),'relax'
    if g=='bolsillo':return (s*4.2*w,5.4,2.4),(-s*.25,-1,.25),(s,.1,.4),'relax'
    if g=='cruza':return (-s*2.9*w,13.4+(1.1 if sg>0 else 0),4.9+(1.3 if sg>0 else .3)),(-s*1,.12,.05),(0,.3,1),'relax'
    if g=='papel':return (s*2.8,14.7+.2*o2,8.2),(-s*.15,.9,.45),(s*.95,.05,.3),'pinza'
    if g=='papel_lado':return (s*5.4,15.6+.5*o,8.2),(-s*.1,.9,.45),(s*.95,.05,.3),'pinza'
    if g=='papel_alto':return (s*(6.6*w),28.0+1.2*S(u*2*PI*2.6),5.2),(-s*.1,1,.25),(s*.95,.05,.3),'pinza'
    if g=='rollo':return (s*3.4*w,12.2,4.4),(-s*.55,.1,.85),(s*.3,-.9,.2),'copa'
    if g=='pila':return (s*3.4,10.4,6.6),(-s*.1,0,1),(0,-1,.05),'plana'
    if g=='pila1':return (s*4.8,12.4,5.4),(-s*.3,.2,1),(0,-1,.05),'plana'
    if g=='pesa':k=.5-.5*C(t*2*PI*.62);return (s*(6.6*w),9.4+9.4*k,3.4+4.0*S(PI*k)),(-s*.15,-.75+1.6*k,.8),(s*.15,-.35-.2*k,.9-1.6*k),'puno'
    if g=='biceps':return (s*(8.0*w),22.4,1.4),(-s*.55,.8,.1),(s*.3,.1,-1),'puno'
    if g=='rodilla':return (s*3.7,4.6,6.4),(-s*.1,-.6,.7),(s*.1,.9,.5),'relax'
    if g=='listo':return (s*(5.6),9.2 if sg>0 else 13.6,5.6 if sg<0 else -2.6),(-s*.2,.6 if sg<0 else -.6,.8),(s,0,.1),'puno'
    if g=='reloj_':return (-s*.8,17.,6.4),(-s*1.,.05,.25),(0,.8,.6),'relax'
    if g=='palmas':k=abs(S(u*2*PI*2.3));return (s*(.9+2.4*k),18.6,7.4),(-s*.1,.85,.5),(s,0,.05),'plana'
    if g=='ruega':return (s*1.6,17.8+.8*S(u*2*PI*2.4),7.8),(-s*.1,1,.25),(s,0,-.3),'plana'
    raise KeyError(g)
def reposo(q,sg,i):
    t=TT[i];c=A_[q];d=c['depie'][i];co_,an_,fa=c['_co'][i],c['_an'][i],c['_fa'][i]
    if d<.5:return gesto('tecla' if q in('bernal','maria','eli') else 'mesa',sg,t,t,q,None)
    p,v,n,f=gesto('cae',sg,t,t,q,None);p=np.array(p,float);v=np.array(v,float);n=np.array(n,float);k=-S(fa+PI/2)*sg # brazo contrario a la pierna
    if an_>.02:p=p+V(0,.7*abs(k),3.6*k)*an_
    if co_>.02:p2=V(sg*(5.4-1.3*max(0,k)),12.6+3.9*k,1.4+6.6*k);v2=V(-sg*.25,.25+.6*max(0,k),.9);n2=V(sg,0,.1);p=p*(1-co_)+p2*co_;v=v*(1-co_)+v2*co_;n=n*(1-co_)+n2*co_;f='puno' if co_>.4 else f
    return p,v,n,f
def forma(q,sg,i):
    t=TT[i];G_=DIR.MANOS.get((q,sg),[]);pe=[]
    for a,b,g,ex in G_:
        if a-.02<=t<b+.38:pe.append((ss_(a,a+.28,t)*ss_(b+.38,b,t),g,ex,t-a))
    p,d,n,f=map(lambda x:x,reposo(q,sg,i));p,d,n=map(lambda x:np.array(x,float),(p,d,n))
    for w,g,ex,u in pe:
        if g=='senala':h=cabeza(ex,t)-(cabeza(q,t)-V(0,6.5,0));l=lugar(q,t)[1];h=ry(l).T@h;ex=h/np.linalg.norm(h)
        P2,D2,N2,F2=gesto(g,sg,u,t,q,ex);p=p*(1-w)+np.array(P2)*w+V(0,.9*S(PI*w),0)*(w<1);d=d*(1-w)+np.array(D2)*w;n=n*(1-w)+np.array(N2)*w;f=F2 if w>.38 else f
    return p,d,n,f
def hace_(q,g,t): # intensidad de un gesto en marcha
    return max([ss_(a,a+.28,t)*ss_(b+.38,b,t) for sg in(1,-1) for a,b,g2,_ in DIR.MANOS.get((q,sg),[]) if g2==g]+[0.])
SG0,SG1=S2+1.42,T('s3',-.05) # Antonio, sin gafas
def pose(q,i):
    c=A_[q];t=TT[i];P_=lugar(q,t)[0];w=POS[q][0][i,2];R0=ry(w);p={k:float(v[i]) for k,v in c.items() if k!='ob' and k[0]!='_'};p.update(pos=P_,yaw=w);dep=4.9*p['depie'];co_,an_=c['_co'][i],c['_an'][i]
    if co_+an_>.03:p['paso']=(c['_fa'][i],2.7*an_+5.6*co_,1.7*an_+5.0*co_)
    if q=='riano' and SG0<=t<SG1:p['singafas']=1.
    if q=='riano' and S2<=t<S2+.98:p['sincab']=1.
    for sg,k in((1,'d'),(-1,'i')):h,d,n,f=forma(q,sg,i);h=h+V(p['x'],dep+p['bota']*.8*(1 if p['depie']>.5 else ss_(YT+1.1,YT+4.2,h[1])),p['z']);p['m'+k]=P_+R0@h;p['f'+k]=(f,R0@d,R0@n);p['c'+k]=(.75,-.55,-.6) if h[1]<YT+8 else (.95,-.25,-.35)
    return p
