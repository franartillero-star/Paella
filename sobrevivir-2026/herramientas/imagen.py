"""Un fotograma entero: decorado, actores, atrezo, fuegos, polvo, confeti, desenfoque y halo."""
from planos import *
import zlib
from camara import _C
r_=rg(77);COL=[(1.,.30,.22),(1.,.78,.25),(.35,.95,.45),(.35,.6,1.),(1.,.4,.85),(1.,.95,.85),(.6,.4,1.),(.3,1.,.95)];CIE,DEL=SEV[1];DEL_A=DEL[...,3:];DEL_C=DEL[...,:3];TARDE=TEX['ciudad'].copy();NOCHE=CIE*(1-DEL_A)+DEL_C*DEL_A
def _bur():
    B=[];t=MN-.05
    for x,y,c,k in((380,95,1,1.6),(290,130,0,1.2),(466,120,3,1.25)):B.append((t,x,y,c,k,0));t+=.22
    t=MN+.9
    while t<DUR+.5:d=.17 if t<VU else .15;B.append((t,r_.uniform(230,530),r_.uniform(52,165),int(r_.integers(8)),r_.uniform(.75,1.45),int(r_.integers(4))));t+=r_.uniform(.6,1.5)*d*1.6
    for t,x,y,c in((S6+1.4,300,165,1),(T('m8',2.6),440,160,3),(T('m9',.8),330,150,0),(T('o3',1.),420,168,2),(T('b6',1.5),350,150,4),(T('m11',1.5),430,160,1),(T('m11',4.4),310,150,3),(T('m12',1.2),450,152,0),(T('m12',3.4),340,160,2)):B.append((t,x,y,c,.45,0))
    return sorted(B)
BUR=_bur();PV=[]
for b in BUR:
    n=int(120*min(1.3,b[4]));g=r_;a=g.uniform(0,2*PI,n);h=g.uniform(-1,1,n);R_=np.sqrt(1-h*h);v=np.stack([C(a)*R_,h],1)*(g.uniform(.82,1.,(n,1)) if b[5]!=2 else g.uniform(.3,1.,(n,1)))
    if b[5]==3:v=np.stack([C(a),S(a)*.45],1)*g.uniform(.93,1.,(n,1))
    PV.append((v*78*b[4],g.uniform(.75,1.25,n)))
def fuegos(t):
    H_,W_=CIE.shape[:2];F_=np.zeros((H_,W_,3));luz=np.zeros(3);hay=False
    for b,(v,lf) in zip(BUR,PV):
        u=t-b[0]
        if u<-.7 or u>2.6:continue
        hay=True;c=np.array(COL[b[3]]);c2=np.array(COL[(b[3]+(3 if b[5]==1 else 0))%8])
        if u<0:
            y0=250;k=(u+.7)/.7;y=y0+(b[2]-y0)*(1-(1-k)**2);x=b[1]+3*S(k*9)
            for j in range(9):F_[min(H_-1,max(0,int(y+j*3))),int(x)%W_]+=np.array([1.,.8,.5])*(1-j/9)*.9
            continue
        luz+=c*b[4]*np.exp(-u*3.4)
        for j in range(5):
            w=max(0,u-j*.035);k=1-np.exp(-w*2.6);p=v*k;x=(b[1]+p[:,0]).astype(int);y=(b[2]+p[:,1]*.96+15*w*w*(1.5 if b[5]==1 else 1)).astype(int);br=np.clip(1.35-w/(1.55*lf),0,1)*(1-j*.18)
            if u>.7:br=br*(.55+.45*S(t*40+lf*90))
            m=(x>=0)&(x<W_-1)&(y>=0)&(y<H_-1)&(br>0.02);cc=(c*(1-np.clip(w-.4,0,1))+c2*np.clip(w-.4,0,1));qq=(cc[None]*br[m][:,None]*1.35+(br[m][:,None]**4)*.5*(w<.35)*(b[5]!=3));np.add.at(F_,(y[m],x[m]),qq)
            if j<2:np.add.at(F_,(y[m],x[m]+1),qq*.6);np.add.at(F_,(y[m]+1,x[m]),qq*.6)
        if u<.14:Y,X=np.ogrid[:H_,:W_];F_+=np.exp(-((X-b[1])**2+(Y-b[2])**2)/(200*b[4]))[...,None]*(1-u/.14)*.35*c
    if not hay:TEX['ciudad']=NOCHE.astype(np.float32);return luz
    luz=1.3*np.tanh(luz/1.3);F_=F_/(1+.35*F_.max(2,keepdims=True));im=CIE*(1+luz*.22)+luz*.03+F_*1.05+nd.uniform_filter(F_,(15,15,0))*1.3;de=DEL_C*(1+luz*.42)+luz*.012;mar=284;re=nd.uniform_filter(F_[60:mar],(5,3,0))[::-1][:H_-mar];de2=de.copy();k=min(re.shape[0],H_-mar);de2[mar:mar+k]+=re[:k]*(.6+.4*S(np.arange(k)*1.9+t*6))[:,None,None]
    TEX['ciudad']=np.clip(im*(1-DEL_A)+de2*DEL_A,0,1.6).astype(np.float32);return np.clip(luz,0,2.6)
# ------------------------------------------------------------------ particulas
NC=620;CX=np.stack([r_.uniform(-62,62,NC),r_.uniform(62,150,NC),r_.uniform(-40,70,NC)],1);CV=r_.uniform(7.5,14.,NC);CF=r_.uniform(0,6.3,(NC,3));CC_=np.array([COL[i%8] for i in range(NC)])
POL=np.stack([r_.uniform(-60,60,90),r_.uniform(10,60,90),r_.uniform(-40,70,90)],1);PF=r_.uniform(0,6.3,(90,2))
def motas(t,s,out,dep,cam):
    q=[];cz=cam[2] if s=='pas' else 0
    for p,f in zip(POL,PF):
        b=max(0,S(t*.7+f[0]))*(.16 if s!='cal' else .22);p2=p*V(.4,.8,1.) if s=='pas' else p;q.append([*(p2+V(3*S(t*.13+f[0]),2*S(t*.17+f[1]),cz-50 if s=='pas' else 0)),.22,1.,.86,.66,b])
    if s=='pas' and RS<=t<RJ+.8:
        for who,fin in(('pepe',RP+.15),('olivero',RJ)):
            for j in range(60):
                tj=RS+j*.055
                if tj>min(t,fin):break
                a=t-tj
                if a<.75:p=POS[who][0][fi(tj)];rr=rg(j*7+ord(who[0]));q.append([p[0]+rr.uniform(-2,2)+a*rr.uniform(-6,6),1.+a*rr.uniform(3,8),p[1]-3+a*rr.uniform(-6,3),.5+1.7*a,.95,.88,.76,.30*(1-a/.75)])
    if t>MN and s=='fie':
        u=t-MN;y=CX[:,1]-CV*u-4*np.minimum(u,.6);viva=y<78;y=np.where(y<0,(y%86.),y);k=np.stack([CX[:,0]+3.*S(u*1.7+CF[:,0]),y,CX[:,2]+2.*C(u*1.4+CF[:,1]),.34+.5*abs(S(u*5.5+CF[:,2])),*(CC_*(.55+.45*abs(S(u*5.5+CF[:,2])))[:,None]).T,0*y],1);q+=[r for r,v in zip(k,viva) if v] if t<VU+.5 else []
    if q:a=np.array(q,np.float32);_C.motas(fp(a),len(a),W,H,fp(cam),fp(out),fp(dep))
# ------------------------------------------------------------------ atrezo
_pz=rg(12);HO=[(_pz.uniform(-1,1),_pz.uniform(.4,1.),_pz.uniform(-1,1),_pz.uniform(0,6.3),_pz.uniform(2,6),_pz.uniform(0,1)) for _ in range(34)]
def hoja(e,c,R_,w=2.6,h=3.4,m='pap'):e.grupo();e.caja(c,(w,h,.07),m,.02,0,R_)
def vuelan(e,t): # folios que levanta el que pasa corriendo
    if RS<=t<RJ+1. or DA<=t<S6:
        pas=t<S4;e.ob=18
        for i,(a,b,c,f,w,s) in enumerate(HO):
            if pas:z0=-190+i*6.6;x0=17*(1 if i%2 else -1);t0=RS+(z0+200)/170*(RP-.55-RS);y0=14.
            else:x0=-76+i*4.6;z0=22+10*a;t0=DA+.05+(x0+80)/162*1.2;y0=13.
            u=t-t0
            if u<0 or u>2.4:continue
            y=y0+(26*b)*u-15*u*u*.8;y=max(.3,y) if y<.3 else y;x=x0+((-x0*.5+9*a)*min(u,.8) if pas else 14*u*(.5+s)+3*S(u*4+f));z=z0+c*12*min(u,1.2)+(14*u if pas else 0);hoja(e,V(x,y,z),ry(f+u*w)@rx(f*2+u*w*1.3)@rz(u*w*.7) if y>.4 else ry(f)@rx(PI/2))
def oficio_(e,c,Y,Z,k=1.):Y=Y/np.linalg.norm(Y);Z=Z-Y*(Z@Y);Z=Z/np.linalg.norm(Z);R_=np.stack([np.cross(Y,Z),Y,Z],1);e.ob=14;e.fl=0;e.grupo();e.caja(c,(3.7*k,4.93*k,.07),'t_ofi',.02,0,R_)
def pila(e,c,R_,n=5):
    for i in range(n):e.grupo();e.caja(c+R_@V(.18*S(i*2.3),.55+i*1.05,.12*C(i*3.1)),(3.6,.46,2.6),('azu','roj','ver','alb','tur2')[i%5],.12,0,R_@ry(.06*S(i*5)));e.grupo();e.caja(c+R_@V(.18*S(i*2.3),.55+i*1.05,2.7),(1.6,.26,.1),'bla',.04,0,R_)
def casco(e,o,k=1.17):R_=o['Rh'];p=o['cab'];e.ob=13;e.grupo();e.esf(p+R_@V(0,2.9,-.3)*k,V(5.9,4.5,5.9)*k,'que',.3,R_);e.grupo();e.cil(p+R_@V(0,2.7,.5)*k,6.5*k,6.3*k,.22*k,'que',0,R_,.1);e.grupo();e.cap(p+R_@V(0,7.3,-3.)*k,p+R_@V(0,7.3,2.2)*k,.6*k,.6*k,'que')
def copa_(e,o,q,t):
    sg=DIR.CS[q];k='d' if sg>0 else 'i';c=o['m'+k];Rm=o['R'+k];ej=c-Rm[:,2]*1.0+Rm[:,1]*.55;R0=ry(POS[q][0][fi(t)][2]);Rc=R0@rz(.10*S(t*1.9+sg)-.06*sg);e.ob=12;copa(e,ej-Rc@V(0,3.1,0),Rc,DIR.TIPO.get(q,'cav'),.78-.05*(QUI.index(q)%4))
def entre(t,L):return any(a<=t<b for a,b in L)
PAP=[(S2-1,S3),(S4-1,T('r7',.62)),(S5-1,S6)]
def atrezo(e,s,t,O):
    if 'riano' in O and s in('ofi',) and entre(t,PAP):
        o=O['riano'];a=[hace_('riano',g,t) for g in('papel','papel_lado','papel_alto')];R0=ry(POS['riano'][0][fi(t)][2]);i=o['mi'];d=o['md'];dos_=ss_(.0,1.,a[0]) if hace_dos(t) else 0.;alto=a[2]
        Y=R0@V(0,1,1.35*(1-ss_(.2,.8,alto)));Y=Y/np.linalg.norm(Y);c=(i*(1-dos_*.5)+d*dos_*.5)+R0@V(1.6*(1-dos_)*(1-alto)+1.2*alto,0,.5)+Y*(3.6+.4*alto+(1.9 if S2<=t<S2+.98 else 0));Z=(o['cab']-c) if alto<.5 else R0@V(0,.1,1);oficio_(e,c,Y,Z,1.18 if alto>.5 else 1.)
    elif s=='ofi' and T('r7',.62)<=t<S4B:e.ob=14;e.fl=0;P0=V(33,0,-28)+ry(-.22)@V(-1.5,YT+.2,13.4);hoja(e,P0,ry(-.1)@rx(-PI/2),3.4,4.4)
    if 'riano' in O and SG0<=t<SG1:
        o=O['riano'];c=o['md'];Rm=o['Rd'];p=c+Rm[:,1]*1.6-Rm[:,2]*.6;R0=ry(POS['riano'][0][fi(t)][2]);e.ob=14
        if hace_('riano','gafas',t)>.3:R1=R0@rz(.35+.2*S(t*5));e.grupo();[e.toro(p+R1@V(x*2.3,.0,0),1.75,.27,'riano.mon',0,R1@rx(PI/2)) for x in(-.2,1.7)];e.grupo();e.cap(p+R1@V(1.3,.2,0),p+R1@V(2.2,.2,0),.25,.25,'riano.mon');e.cap(p+R1@V(-2.2,.4,0),p+R1@V(-2.6,.4,-4.),.22,.22,'riano.mon')
    if 'maria' in O and s=='ofi' and S5<=t<T('x1',.5):o=O['maria'];c=o['mi'];Rh=o['Rh'];e.ob=14;Ra=Rh@rx(PI/2);auricular(e,c-o['Ri'][:,2]*.2-Rh@V(0,0,0),Ra) if hace_('maria','tel',t)>.35 else 0
    if 'bernal' in O and s=='pas' and S3-1<=t<S4:o=O['bernal'];Rm=o['Ri'];e.ob=14;mancuerna(e,o['mi']-Rm[:,2]*.7+Rm[:,1]*.5,np.stack([Rm[:,0],Rm[:,1],np.cross(Rm[:,0],Rm[:,1])],1),1.3)
    if 'bustos' in O and s=='ofi' and hace_('bustos','rollo',t)>.4:o=O['bustos'];Rm=o['Ri'];p=o['mi']-Rm[:,2]*.6;d=V(.25,.95,.1);d/=np.linalg.norm(d);e.ob=14;e.grupo();e.cap(p-d*3.4,p+d*8.,.95,.95,'azu');e.grupo();e.cap(p+d*2.,p+d*2.7,1.08,1.08,'roj')
    if 'pepe' in O and s=='ofi' and(S5<=t<S5+1.8 or DA<=t<S6):
        o=O['pepe'];R0=ry(POS['pepe'][0][fi(t)][2]);e.ob=14;c=(o['md']+o['mi'])/2 if t<DA else o['md']+R0@V(-2.4,0,.6);pila(e,c+R0@V(0,.6,1.0),R0,5 if t<DA else 3)
    if 'olivero' in O and s=='ofi' and S5<=t<S6:casco(e,O['olivero'])
    if 'isaac' in O and s=='pas' and S4B<=t<S5:o=O['isaac'];Rm=o['Ri'];p=o['mi']-Rm[:,2]*.6;e.ob=14;e.grupo();e.cap(p+V(0,-3,.5),p+V(1.,8,.5),.9,.9,'azu')
    if s=='fie':[copa_(e,o,q,t) for q,o in O.items()]
    if s in('ofi','fie'):
        e.ob=15;e.fl=0;seg=18*1200 if s=='ofi' else 43200+t-MN;seg=(6*3600+22*60+t) if s=='ofi' else seg%43200;reloj(e,V(56,53.5,ZB+1.6) if s=='ofi' else V(-43.4,55,ZB+1.6),seg)
    if s=='ofi': # el plano que no termina de salir
        l=3+7*ss_(S4,DA,t);e.ob=15;R1=ry(.55);p=V(-77,13.2,-40)+R1@V(-1.2,0,4.6);e.grupo();e.caja(p+R1@V(0,-l/2+1,.6),(8.4,l/2,.08),'t_pl2',.02,0,R1@rx(.12))
        if t>=DA+.25: # carpeta al suelo
            u=t-DA-.25;y=max(.8,17-40*u*u);k=min(1,u/.62);e.grupo();e.caja(V(17+6*k,y,-40+12*k),(3.6,.8,4.6),'roj',.1,0,rx(1.9*k)@rz(.8*k)if y>.9 else ry(.5))
    if s=='pas' and S3<=t<S4:
        e.ob=15;e.fl=1
        if t<RP+.54:e.grupo();e.caja(V(0,41.5,24),(13,3.3,.3),'t_met',.03);e.grupo();[e.cap(V(x,44.5,24),V(x,54,24),.2,.2,'bla') for x in(-12,12)]
        if t<RP+1.2: # cinta de llegada
            y=15.5;e.grupo()
            if t<RP-.05:P0=[V(-22+4.4*i,y-1.2*S(PI*i/10)+.25*S(t*6+i),24) for i in range(11)];[e.cap(a,b,.42,.42,'roj',.2) for a,b in zip(P0[:-1],P0[1:])]
            else:
                x,z=POS['pepe'][0][fi(t)][:2];u=t-RP
                for sg in(1,-1):P0=[V(x+sg*(3.+i*2.2),19-1.1*i*min(1,u*1.6)+.8*S(t*14+i*1.3),z+2.4-i*(2.0*(1-u*.4))) for i in range(6)];e.grupo();[e.cap(a,b,.42,.40,'roj',.2) for a,b in zip(P0[:-1],P0[1:])]
    vuelan(e,t)
    if s=='fie' and t>=GR-.01:e.ob=18;e.fl=0;e.grupo();e.caja(V(0,TARIMA/2-.1,19.5),(56,TARIMA/2,6.2),'mes',.3);e.grupo();e.caja(V(0,2.4,26.6),(56,2.5,2.6),'mes',.3);e.grupo();e.caja(V(0,7.6,25.5),(55.2,1.9,.3),'roj',.2);e.grupo();e.caja(V(0,2.4,29.1),(55.2,1.7,.3),'roj',.2)
    if s=='fie':bombillas(e,t);llamas(e,t)
def hace_dos(t): # las dos manos en el papel
    return max([ss_(a,a+.28,t)*ss_(b+.38,b,t) for a,b,g,_ in DIR.MANOS[('riano',1)] if g=='papel']+[0.])>.35
# ------------------------------------------------------------------ fotograma
def foco3(f,t):
    if isinstance(f,tuple):k=ss_(f[2],f[2]+f[3],t);return cab(f[0],t)*(1-k)+cab(f[1],t)*k
    if isinstance(f,str):return cab(f,t) if f in QUI else cab('riano',t)+V(0,-5,5)
    return f
def visible(q,s,t,cam):
    x,_=lugar(q,t);d=x+V(0,24,0)-cam[:3];z=d@cam[9:12]
    if z<3:return False
    f=cam[12];return abs(d@cam[3:6])*f/z<W/2+15*f/z and abs(d@cam[6:9])*f/z<H/2+26*f/z and z<520
def monta(i):
    t=TT[i]+1e-6;k,pl=plano(t);tc=(pl[0]+pl[1])/2 if pl[1]<DUR else t;s=set_t(max(t,pl[0]+.01));pos,mi,fv=camara_t(t)
    sac=sum(a*np.exp(-(t-b)*6)*S((t-b)*48) for b,a in((RP-.75,.7),(RP,.4),(RJ,.3),(DA+.55,.5),(MN,.8)) if t>=b);pos=pos+V(sac*.4,sac,0);cam=camara(pos,mi,fv);e=nueva(s);bo=[];fue=fuegos(t) if s=='fie' else np.zeros(3)
    if s!='fie':TEX['ciudad']=TARDE
    O={}
    if s!='cal' and t<VU+.6:
        for q in QUI:
            if q not in TAP[k] and visible(q,s,t,cam):o=ponactor(e,q,pose(q,i));bo.append(o['boca']);O[q]=o
    atrezo(e,s,t,O) if s!='cal' else None;f=foco3(pl[3],t);pj=f if s!='pas' else (cam[:3]+cam[9:12]*46);L=luces(s,t,fue*.95 if s=='fie' else (0,0,0),pj)
    if s=='fie' and GR<=t:L[0,:3]=0,60,58;L[0,6]=78;L[0,3:6]*=.66;L[2,3:6]=.46,.36,.32;L[3,3:6]=.34,.27,.30
    return s,e,bo,cam,t,fue,L,pl,f
def rueda_(i,S_=2):
    s,e,bo,cam,t,fue,L,pl,f=monta(i);out,dep,ob=rodar(s,e,bo,cam,t,tuple(fue*.5),S_=S_,L=L);out=np.nan_to_num(out,nan=0.,posinf=1.,neginf=0.);motas(t,s,out,dep,cam)
    zf=max(4,float((f-cam[:3])@cam[9:12]));X,Y=np.meshgrid((np.arange(W)+.5-W/2)/cam[12],(np.arange(H)+.5-H/2)/cam[12]);z=dep/np.sqrt(1+X*X+Y*Y);co=np.abs(1/np.maximum(z,1)-1/zf)*zf;fr=(z<zf);co=np.clip((co-.24)*1.7*pl[4],0,1);co=np.where(fr,co*.75,co);far=(co>.06).astype(np.float32);hdr=np.minimum(out,2.2);bl=np.zeros_like(out)
    if far.mean()>.004:
        wt=(far*(.25+hdr.max(2)**2))[...,None];g=lambda s_:(nd.uniform_filter(nd.uniform_filter(hdr*wt,(s_,s_,0)),(s_|1,s_|1,0)),nd.uniform_filter(nd.uniform_filter(wt,(s_,s_,0)),(s_|1,s_|1,0)));a1,w1=g(5);a2,w2=g(13);b1=a1/(w1+1e-4);b2=a2/(w2+1e-4);k=np.clip(nd.uniform_filter(co,5)*1.25,0,1)[...,None];bl=b1*(1-k)+b2*k
    al=nd.uniform_filter(np.clip(co*4,0,1),3)*far;al=np.where(co>.06,np.maximum(al,.55*np.clip(co*6,0,1)),0)
    br=np.maximum(0,hdr-(.78 if s=='fie' else .86));b4=br[:H//4*4,:W//4*4].reshape(H//4,4,W//4,4,3).mean((1,3));ha=nd.gaussian_filter(b4,(2.2,2.2,0))*.9+nd.gaussian_filter(b4,(8,8,0))*1.3+nd.gaussian_filter(b4,(22,22,0))*1.1
    if s!='fie':ha=ha*.62
    u8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8);return u8(out),u8(bl),u8(al),u8(ha*.8)
def compone(c,k=1):
    o,b,a,h=[x.astype(np.float32)/255 for x in c];h=np.asarray(Image.fromarray(c[3]).resize((W,H),Image.BICUBIC)).astype(np.float32)/255;x=o*(1-a[...,None])+b*a[...,None];return 1-(1-np.clip(x,0,1))*(1-h)
def uno(t):
    import time;a=time.time();c=rueda_(int(round(t*FPS)));return t,(np.clip(compone(c),0,1)*255).astype(np.uint8),time.time()-a
if __name__=='__main__':
    from multiprocessing import Pool
    n=int(sys.argv[1]);ts=[]
    for x in sys.argv[2:]:
        if ':' in x:a,b=map(int,x.split(':'));ts+=[P[k][0]+(min(P[k][1],DUR)-P[k][0])*.5 for k in range(a,min(b,len(P)))] # planos a:b por su mitad
        else:ts.append(float(x))
    [set_(s) for s in {set_t(t+.05) for t in ts}]
    with Pool(int(os.environ.get('PROC','4'))) as p:R=p.map(uno,ts,1)
    w=1920//n;h=w*9//16;im=Image.new('RGB',(w*n,h*((len(ts)+n-1)//n)))
    for k,(t,a,s) in enumerate(R):x=Image.fromarray(a).resize((w,h),Image.LANCZOS if w<960 else 0);ImageDraw.Draw(x).text((4,4),f'{plano(t)[0]}: {t:.2f}s {s:.1f}',fill=(255,255,0));im.paste(x,(k%n*w,k//n*h))
    im.save(os.environ.get('SAL','/tmp/claude-0/s/191856514490/scratchpad/hoja.png'))
