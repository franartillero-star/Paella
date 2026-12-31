"""Un fotograma entero: actores, copas, tele, reloj, fuegos, confeti, desenfoque y halo."""
from planos import *
import zlib,ctypes
from camara import _C
r_=rg(77);COL=[(1.,.30,.22),(1.,.78,.25),(.35,.95,.45),(.35,.6,1.),(1.,.4,.85),(1.,.95,.85),(.6,.4,1.),(.3,1.,.95)]
def _bur(): # guion de los cohetes: salen con la musica
    B=[];t=MED-.02
    for x,y,c,k in((380,105,1,1.6),(300,135,0,1.2),(462,128,3,1.25)):B.append((t,x,y,c,k,0));t+=.22
    t=MED+.95
    while t<DUR+.5:
        d=(.16 if t<125 else .42 if t<142 else .15);B.append((t,r_.uniform(245,515),r_.uniform(62,170),int(r_.integers(8)),r_.uniform(.7,1.35),int(r_.integers(4))));t+=r_.uniform(.6,1.5)*d*1.6
    for t,x,y,c in((87.2,300,175,1),(91.4,470,168,3),(98.2,340,172,0),(101.5,430,178,2),(106.,320,170,4),(107.2,450,174,1)):B.append((t,x,y,c,.42,0))
    return sorted(B)
BUR=_bur();PV=[]
for b in BUR:
    n=int(120*min(1.3,b[4]));g=r_;a=g.uniform(0,2*PI,n);h=g.uniform(-1,1,n);R_=np.sqrt(1-h*h);v=np.stack([C(a)*R_,h],1)*(g.uniform(.82,1.,(n,1)) if b[5]!=2 else g.uniform(.3,1.,(n,1)))
    if b[5]==3:v=np.stack([C(a),S(a)*.45],1)*g.uniform(.93,1.,(n,1))
    PV.append((v*78*b[4],g.uniform(.75,1.25,n)))
DEL_A=DEL[...,3:];DEL_C=DEL[...,:3]
def fuegos(t):
    H_,W_=CIE.shape[:2];F_=np.zeros((H_,W_,3));luz=np.zeros(3)
    for b,(v,lf) in zip(BUR,PV):
        u=t-b[0]
        if u<-.7 or u>2.6:continue
        c=np.array(COL[b[3]]);c2=np.array(COL[(b[3]+(3 if b[5]==1 else 0))%8])
        if u<0: # estela que sube
            y0=250;k=(u+.7)/.7;y=y0+(b[2]-y0)*(1-(1-k)**2);x=b[1]+3*S(k*9)
            for j in range(9):yy=int(y+j*3);F_[min(H_-1,max(0,yy)),int(x)%W_]+=np.array([1.,.8,.5])*(1-j/9)*.9
            continue
        luz+=c*b[4]*np.exp(-u*3.4)*1.0
        for j in range(5):
            w=max(0,u-j*.035);k=(1-np.exp(-w*2.6))/2.6*2.6;p=v*k;x=(b[1]+p[:,0]).astype(int);y=(b[2]+p[:,1]*.96+15*w*w*(1.5 if b[5]==1 else 1)).astype(int);br=np.clip(1.35-w/(1.55*lf),0,1)*(1-j*.18)
            if u>.7:br=br*(.55+.45*S(t*40+lf*90))
            m=(x>=0)&(x<W_-1)&(y>=0)&(y<H_-1)&(br>0.02);cc=(c*(1-np.clip(w-.4,0,1))+c2*np.clip(w-.4,0,1));q=(cc[None]*br[m][:,None]*1.35+(br[m][:,None]**4)*.5*(w<.35)*(b[5]!=3))
            np.add.at(F_,(y[m],x[m]),q)
            if j<2:np.add.at(F_,(y[m],x[m]+1),q*.6);np.add.at(F_,(y[m]+1,x[m]),q*.6)
        if u<.14:Y,X=np.ogrid[:H_,:W_];F_+=np.exp(-((X-b[1])**2+(Y-b[2])**2)/(200*b[4]))[...,None]*(1-u/.14)*.7*c
    cie=CIE*(1+luz*.35)+luz*.055;im=cie+F_*1.25+nd.uniform_filter(F_,(15,15,0))*2.2;de=DEL_C*(1+luz*1.0)+luz*.02
    mar=int(H_*.76);re=nd.uniform_filter(F_[60:mar],(5,3,0))[::-1][:H_-mar];de2=de.copy();k=min(re.shape[0],H_-mar);de2[mar:mar+k]+=re[:k]*1.0*(.6+.4*S(np.arange(k)*1.9+t*6))[:,None,None]
    TEX['ciudad']=np.clip(im*(1-DEL_A)+de2*DEL_A,0,1.6).astype(np.float32);return np.clip(luz,0,2.6)
# ------------------------------------------------------------------ tele
from PIL import ImageFont
def _txt(im,s,x,y,px,c,som=(10,6,24)):
    d=ImageDraw.Draw(im);f=ImageFont.truetype(FNT,px);b=d.textbbox((0,0),s,font=f);x=x-(b[2]+b[0])/2;[d.text((x+a,y+b_),s,font=f,fill=som) for a in(-1,0,1,2) for b_ in(-1,0,1,2)];d.text((x,y),s,font=f,fill=c)
CAR=Image.open(GF+'caras.png').convert('RGBA');CJ=json.load(open(GF+'caras.json'))
def tele(t):
    w,h=192,108;Y,X=np.mgrid[:h,:w];seg=MED-t
    if seg>14.8: # gala
        a=np.zeros((h,w,3));p=(X*.06+Y*.03+t*1.1);a[...,0]=70+50*S(p);a[...,1]=24+20*S(p*1.3+1);a[...,2]=120+60*S(p*.7+2)
        for i in range(7):x=14+i*27;m=abs(X-x-(Y-0)*.35*S(t*.8+i))<4+Y*.05;a[m]+=np.array([70,56,30])*(.6+.4*S(t*3+i*2))
        a[Y>82]=(40,20,70);im=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
        for n,x in(('raquel',62),('anselmo',130)):
            k=CJ.index(n);ab=int(S(t*(9 if n=='raquel' else 7.3))>.1)*(1 if (S(t*.9)>0)==(n=='raquel') else 0);c=CAR.crop((k%14*96,(k//14)*288+ab*96,k%14*96+96,(k//14)*288+ab*96+96)).resize((64,64),Image.BOX);im.paste(c,(x-32,28+int(1.5*S(t*3+k))),c)
        ImageDraw.Draw(im).rectangle((0,90,w,h),fill=(150,24,48));_txt(im,'GALA DE NOCHEVIEJA',w/2,92,12,(255,236,190))
    else: # torre del reloj y cuenta
        a=np.zeros((h,w,3));a[...,0]=20+Y*.25;a[...,1]=16+Y*.15;a[...,2]=62+Y*.5;im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im);r=rg(5)
        for i in range(60):x,y=r.integers(0,w),r.integers(0,60);d.point((int(x),int(y)),fill=(220,220,255) if S(t*3+i)>0 else (110,110,170))
        d.rectangle((66,18,126,h),fill=(170,120,84));d.rectangle((62,14,130,20),fill=(214,164,110));d.polygon([(66,14),(96,-8),(126,14)],fill=(120,64,60));d.rectangle((66,18,72,h),fill=(200,148,102));d.rectangle((120,18,126,h),fill=(120,80,66));cx,cy,R_=96,48,23
        d.ellipse((cx-R_-3,cy-R_-3,cx+R_+3,cy+R_+3),fill=(232,190,90));d.ellipse((cx-R_,cy-R_,cx+R_,cy+R_),fill=(255,246,220))
        for i in range(12):q=i*PI/6;d.line((cx+S(q)*18,cy-C(q)*18,cx+S(q)*21,cy-C(q)*21),fill=(60,30,40),width=2)
        T=-max(0,seg);m=2*PI*(T/3600);d.line((cx,cy,cx+S(m)*18,cy-C(m)*18),fill=(30,16,30),width=2);d.line((cx,cy,cx+S(m/12)*11,cy-C(m/12)*11),fill=(30,16,30),width=3);s=2*PI*(np.floor(T)/60);d.line((cx,cy,cx+S(s)*20,cy-C(s)*20),fill=(210,40,50),width=1)
        if 0<seg<=10:n=int(np.ceil(seg-1e-6));f=1-(n-seg);_txt(im,str(n),32,30,int(40+14*(1-min(1,(n-seg)*4))),(255,232,120));_txt(im,str(n),160,30,int(40+14*(1-min(1,(n-seg)*4))),(255,232,120))
        elif seg<=0:
            for i in range(50):x=(i*37.7+t*18*(1+i%3))%w;y=(i*23.3+t*40*(1+i%4*.3))%h;d.rectangle((x,y,x+3,y+2),fill=[(255,90,80),(255,210,80),(90,230,130),(100,170,255)][i%4])
            _txt(im,'¡FELIZ',w/2,18,26,(255,240,180));_txt(im,'2027!',w/2,48,42 if int(t*3)%2 else 40,(255,210,70))
        if seg>0:ImageDraw.Draw(im).rectangle((0,92,w,h),fill=(150,24,48));_txt(im,'¡QUEDAN SEGUNDOS!' if seg<=10 else 'PREPARAD LAS UVAS',w/2,94,11,(255,236,190))
    a=np.asarray(im).astype(np.float32)/255;a[::3]*=.90;TEX['tele']=a;return a.mean((0,1))
# ------------------------------------------------------------------ particulas
NC=620;CX=np.stack([r_.uniform(-62,62,NC),r_.uniform(62,150,NC),r_.uniform(-52,62,NC)],1);CV=r_.uniform(7.5,14.,NC);CF=r_.uniform(0,6.3,(NC,3));CC_=np.array([COL[i%8] for i in range(NC)])
POL=np.stack([r_.uniform(-60,60,90),r_.uniform(16,60,90),r_.uniform(-40,70,90)],1);PF=r_.uniform(0,6.3,(90,2))
def motas(t,out,dep,cam):
    q=[]
    for p,f in zip(POL,PF):b=max(0,S(t*.7+f[0]))*.14;q.append([*(p+V(3*S(t*.13+f[0]),2*S(t*.17+f[1]),0)),.22,1.,.8,.5,b])
    if t>MED:
        u=t-MED;y=CX[:,1]-CV*u*(1+.0*u)-4*np.minimum(u,.6);ci=y%100. if t<143 else y%100.;y=np.where(y<0,(y%86.),y);viva=(u*CV>-1)
        k=np.stack([CX[:,0]+3.*S(u*1.7+CF[:,0]),y,CX[:,2]+2.*C(u*1.4+CF[:,1]),.34+.5*abs(S(u*5.5+CF[:,2])),*(CC_*(.55+.45*abs(S(u*5.5+CF[:,2])))[:,None]).T,0*y],1);q+=[r for r,v in zip(k,(CX[:,1]-CV*u)<78) if v]
        for tc in TC:
            w=t-tc
            if 0<=w<.8 and truco(t):
                for i in range(46):a=i*2.4;s=(6+7*((i*.37)%1))*w;p=CC+V(C(a)*s,3.2+S(i*1.7)*s*.7+4*w-9*w*w,S(a)*s*.6);q.append([*p,.26*(1-w/.8)+.06,1.,.92,.6,1.1*(1-w/.8)])
    if q:a=np.array(q,np.float32);_C.motas(fp(a),len(a),W,H,fp(cam),fp(out),fp(dep))
# ------------------------------------------------------------------ fotograma
def foco3(q,t):
    if q in QUI:return cab(q,t)
    return dict(tele=V(52,41,-57),reloj=V(-46,52,-58),cielo=V(0,60,-150),copas=CC+V(0,1.,0))[q]
def lente(t):# luz de la sala en cada momento
    l=1.;foc=0.
    k=ss_(64.3,65.3,t)*(1-(t>=68.15));l-=.62*k;foc=k
    l-=.14*ss_(80,84,t)*(1-ss_(103,107,t));l-=.16*ss_(119.4,121,t);return l,foc
def monta(i):
    t=TT[i];e=nueva();bo=[];lam,fo=lente(t);fue=fuegos(t);tv=tele(t)
    for q in QUI:
        p=pose(q,i);o=ponactor(e,q,p);bo.append(o['boca']);sg=DIR.COPA[q];k='d' if sg>0 else 'i';ml=any(a<=t<b for a,b in TCO[q]);e.ob=8;tip='vino' if q=='joserra' else 'flauta'
        if ml:
            c=o['m'+k];Rm=o['R'+k];ej=p['eje'] if 'eje' in p else c-Rm[:,2]*1.0+Rm[:,1]*.55;R0=ry(p['yaw']);be=[ss_(a+.3,a+.75,t)*ss_(b+.1,b-.35,t) for a,b,g,_ in DIR.MANOS[(q,sg)] if g=='bebe'];ti=1.0*max(be+[0]);Rc=R0@rx(-ti)@rz(.10*S(t*1.9+sg)*(0 if 'eje' in p else 1)-(0 if 'eje' in p else .06*sg))
            if 'eje' in p:dq=p['eje']-CC;Rc=rz(dq[0]*.045)@rx(-dq[2]*.045)
            copa(e,ej-Rc@V(0,3.1,0),Rc,COPAS_[q],nivel(q,t),tip)
        else:
            h,d,n,f=gesto('copa',sg,0,t,q,None);R0=ry(p['yaw']);
            if t<PIE:b=sitio(q)[0]+R0@(np.array(h)+V(-sg*1.0,-3.2,.55));b[1]=YT+.12;copa(e,b,I3,COPAS_[q],nivel(q,t),tip)
        for s2,k2 in((1,'d'),(-1,'i')): # tenedor cuando come
            for a,b,g,_ in DIR.MANOS.get((q,s2),[]):
                if g=='come' and a+.15<t<b+.2:
                    u=t-a;c_=(u%2.6)/2.6;Rm=o['R'+k2];h=o['cab'];d=(o['bo']-o['m'+k2]);k_=ss_(.18,.42,c_)*ss_(.80,.58,c_);d=d/np.linalg.norm(d)*k_+(ry(p['yaw'])@V(-s2*.35,-.75,.6))*(1-k_);e.ob=9;tenedor(e,o['m'+k2]+d/np.linalg.norm(d)*1.9,d,V(0,1,0),'gam' if .12<c_<.52 else None)
    bombillas(e,t);llamas(e,t);reloj(e,MED-t);k,pl=plano(t);u=(t-pl[0])/(pl[1]-pl[0]);pos,mi,fv=pl[2](min(1,u),t)
    # el golpe en la mesa y los petardos mueven un poco la camara
    sac=sum(a*np.exp(-(t-b)*7)*S((t-b)*48) for b,a in((44.6,.35),(45.2,.3),(MED,.8),(CH,.12)) if t>=b);pos=pos+V(sac*.5,sac,0);cam=camara(pos,mi,fv)
    L=luces(t,fue*.95,tuple(tv*.62),lam);L[2,3:6]*=1+0*fo
    if fo>0:hq=cab('joaquin',t);L=np.vstack([L,[[hq[0]-7,54,hq[2]+34,1.75*fo,1.55*fo,1.15*fo,46,0,.1,7]]]).astype(np.float32)
    return e,bo,cam,t,fue,L,pl,lam
def rueda_(i,S_=2):
    e,bo,cam,t,fue,L,pl,lam=monta(i);out,dep,ob=rodar(e,bo,cam,t,fue*.5,lam=lam,S_=S_,L=L);out=np.nan_to_num(out,nan=0.,posinf=1.,neginf=0.);motas(t,out,dep,cam)
    # desenfoque con profundidad
    f=foco3(pl[3],t);zf=float((f-cam[:3])@cam[9:12]);X,Y=np.meshgrid((np.arange(W)+.5-W/2)/cam[12],(np.arange(H)+.5-H/2)/cam[12]);z=dep/np.sqrt(1+X*X+Y*Y);co=np.abs(1/np.maximum(z,1)-1/zf)*zf;fr=(z<zf);co=np.clip((co-(.24 if pl[3]!='copas' else .30))*1.7*pl[4],0,1);co=np.where(fr,co*.75,co)
    far=(co>.06).astype(np.float32);hdr=np.minimum(out,2.2);bl=np.zeros_like(out);pe=np.zeros((H,W,1),np.float32)
    if far.mean()>.004:
        wt=(far*(.25+hdr.max(2)**2))[...,None];g=lambda s:(nd.uniform_filter(nd.uniform_filter(hdr*wt,(s,s,0)),(s|1,s|1,0)),nd.uniform_filter(nd.uniform_filter(wt,(s,s,0)),(s|1,s|1,0)));a1,w1=g(5);a2,w2=g(13);b1=a1/(w1+1e-4);b2=a2/(w2+1e-4);k=np.clip(nd.uniform_filter(co,5)*1.25,0,1)[...,None];bl=b1*(1-k)+b2*k
    al=nd.uniform_filter(np.clip(co*4,0,1),3)*far;al=np.where(co>.06,np.maximum(al,.55*np.clip(co*6,0,1)),0)
    # halo
    br=np.maximum(0,hdr-.78);b4=br[:H//4*4,:W//4*4].reshape(H//4,4,W//4,4,3).mean((1,3));ha=nd.gaussian_filter(b4,(2.2,2.2,0))*.9+nd.gaussian_filter(b4,(8,8,0))*1.3+nd.gaussian_filter(b4,(22,22,0))*1.1
    u8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8);return u8(out),u8(bl),u8(al),u8(ha*.8)
def compone(c,k=1): # version rapida para revisar
    o,b,a,h=[x.astype(np.float32)/255 for x in c];h=np.asarray(Image.fromarray(c[3]).resize((W,H),Image.BICUBIC)).astype(np.float32)/255;x=o*(1-a[...,None])+b*a[...,None];return 1-(1-np.clip(x,0,1))*(1-h)
if __name__=='__main__':
    from multiprocessing import Pool
    ts=[float(x) for x in sys.argv[2:]];f=lambda t:0
    def uno(t):
        import time;a=time.time();c=rueda_(int(round(t*FPS)));return t,(np.clip(compone(c),0,1)*255).astype(np.uint8),time.time()-a
    with Pool(4) as p:R=p.map(uno,ts,1)
    n=int(sys.argv[1]);w=960//(2 if len(ts)>2 else 1);h=w*9//16;im=Image.new('RGB',(w*n,h*((len(ts)+n-1)//n)))
    for k,(t,a,s) in enumerate(R):x=Image.fromarray(a).resize((w,h),Image.LANCZOS if w<960 else 0);ImageDraw.Draw(x).text((4,4),f'{t:.1f}s  {s:.1f}',fill=(255,255,0));im.paste(x,(k%n*w,k//n*h))
    im.save('/tmp/claude-0/s/191856514490/scratchpad/hoja.png')
