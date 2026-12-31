"""Letreros, montaje a 4K y codificacion por tramos. uso: master.py ancho(3840|1920) crf salida.mp4 [desde hasta]   |   master.py ver t1 t2 ... (muestra)"""
import sys,os,subprocess,ctypes,numpy as np;sys.path.insert(0,'/home/user/Paella/quinto-sello/tools')
from logo2 import letra,baja,bloque;from PIL import Image,ImageDraw,ImageFont
AQ=os.path.dirname(os.path.abspath(__file__));SC=os.environ.get('SOB','/tmp/claude-0/s/191856514490/scratchpad/sob/');O=SC+'f/';W,H,FPS,NF,DUR=960,540,24,3840,160.
SO='/tmp/sale_%d.so'%os.path.getmtime(AQ+'/sale.cpp')
if not os.path.exists(SO):subprocess.run(['g++','-O3','-march=native','-ffast-math','-shared','-fPIC',AQ+'/sale.cpp','-o',SO+'.%d'%os.getpid()],check=True);os.replace(SO+'.%d'%os.getpid(),SO)
_L=ctypes.CDLL(SO);P8=ctypes.POINTER(ctypes.c_uint8);pt=lambda a:a.ctypes.data_as(P8)
import zlib
def lee(i):
    b=np.frombuffer(zlib.decompress(open(O+f'{i:04d}.z','rb').read()),np.uint8);n=W*H*3;h=H//4;w=W//4;return b[:n],b[n:2*n],b[2*n:2*n+W*H],b[2*n+W*H:]
ORO='fff8c8 ffec90 ffd458 fcb03c f08838 dc5c40 b83850';PLA='ffffff f4f4ff d8dcf8 b8bcec';ROJ='fff0d8 ffc890 ff8c60 f05048 c02c48 8c1c44'
def B(t,tam,arco,co,ex,**k):return bloque(baja(letra(t,tam,arco)),co,ex,**k)
def junta(L,sep):
    w=max(a.shape[1] for a in L);h=sum(a.shape[0] for a in L)+sum(sep);im=Image.new('RGBA',(w,h));y=0
    for a,s in zip(L,list(sep)+[0]):im.alpha_composite(Image.fromarray(a),((w-a.shape[1])//2,max(0,y)));y+=a.shape[0]+s
    return im
def fino(ls,px,c=(255,250,236)):
    f=ImageFont.truetype(AQ+'/../../quinto-sello/game/fonts/bungee.ttf',px);w=int(max(f.getlength(l) for l in ls))+16;h=int(px*1.28*len(ls))+14;im=Image.new('L',(w,h));d=ImageDraw.Draw(im)
    for i,l in enumerate(ls):d.text((w/2,6+i*px*1.28),l,255,font=f,anchor='ma')
    m=np.array(im)>120;from scipy.ndimage import binary_dilation as bd;y,x=np.ogrid[-2:3,-2:3];o=np.zeros((h,w,4),np.uint8);o[bd(m,x*x+y*y<=5)|np.roll(bd(m,x*x+y*y<=5),2,0)]=(30,10,48,255);o[m]=(*c,255);return Image.fromarray(o)
from guion import ROT
from reparto import T,E,S_PAS,VU,S3,S4,MN
BLA='ffffff fffbe8 ffeec0 ffd890 e8b070 c08058'
TIT=junta([B('OPERACIÓN:',38,0,BLA,5),B('SOBREVIVIR A 2026',72,.14,ORO,8),fino(['SUIGE 2 — SEVILLA','NEGOCIADO DE INFRAESTRUCTURA'],23)],[-10,-10]) if 0 else None
def pila_(L,sep):
    L=[x if isinstance(x,Image.Image) else Image.fromarray(x) for x in L];w=max(x.size[0] for x in L);h=sum(x.size[1] for x in L)+sum(sep);im=Image.new('RGBA',(w,h));y=0
    for x,s_ in zip(L,list(sep)+[0]):im.alpha_composite(x,((w-x.size[0])//2,max(0,y)));y+=x.size[1]+s_
    return im
TIT=pila_([B('OPERACIÓN:',40,0,BLA,5),B('SOBREVIVIR A 2026',74,.13,ORO,8),fino(['SUIGE 2 — SEVILLA','NEGOCIADO DE INFRAESTRUCTURA'],23)],[-14,-6])
F1=fino(['SUIGE 2 — SEVILLA','NEGOCIADO DE INFRAESTRUCTURA'],25,(255,236,170));F2=fino(['2027 — SEGUIMOS CONSTRUYENDO EQUIPO.'],25);F3=fino(['GRACIAS POR VUESTRO TRABAJO,','COMPROMISO Y COMPAÑERISMO.'],20,(226,232,255));FA=pila_([B('¡FELIZ AÑO NUEVO 2027!',56,.10,ORO,7)],[])
COL_=dict(matarin='c8a040',bernal='e05040',olivero='e08030',riano='d8b440',sergio='6c8cc8',pozuelo='c88848',bustos='50a070',pepe='3c98d8',maria='d86c88',isaac='78b048',eli='28a4b0')
def placa(q):
    n_,c=ROT[q];a=fino([n_],27);b=fino([c],15,(255,255,255));w=max(a.size[0],b.size[0])+34;h=62;im=Image.new('RGBA',(w+18,h));d=ImageDraw.Draw(im);k=tuple(int(COL_[q][i:i+2],16) for i in(0,2,4))
    for y in range(h):x0=int((h-y)*.22);d.line([(x0,y),(w-14+x0,y)],fill=(24,20,40,214 if y<h-4 else 255));d.line([(x0,y),(x0+7,y)],fill=(*k,255))
    d.rectangle([4,h-4,w-14,h-1],fill=(*k,255));im.alpha_composite(a,(18,-0));im.alpha_composite(b,(16,33));return im
PLACAS=[('matarin',6.72,8.80,0),('bernal',12.10,14.9,1),('riano',T('r1',.1),E('r1',-.02),0),('sergio',T('s3',-.02),E('s3',.10),1),('olivero',S3+.10,T('p1',-.12),0),('pepe',T('p1',.0),E('p1',.18),1),('pozuelo',S4+.10,T('e1',-.10),0),('eli',T('e1',.0),E('e1',.05),1),('bustos',T('c1',.15),T('c1',2.4),0),('isaac',T('i1',-.02),E('i1',-.02),1),('maria',T('a1',.05),T('a1',2.4),1)]
PL_={q:placa(q) for q,*_ in PLACAS}
def cae(im,t,t0,cx,cy,d=.34,brilla=None): # cae hacia la pantalla, rebota y brilla
    u=(t-t0)/d
    if u<=0:return None
    if u<1:z=1+1.25*(1-u)**2.2;al=min(1,u*2.2)
    else:z=1+.05*np.exp(-(u-1)*3.2)*np.cos((u-1)*8);al=1
    w,h=im.size;q=im.resize((max(1,int(round(w*z))),max(1,int(round(h*z)))),Image.NEAREST if z==1 else Image.BILINEAR) if abs(z-1)>.004 else im;a=np.array(q)
    if u>1.3: # destello que cruza las letras
        v=((t-t0-d*1.3)%2.6)/.7
        if v<1:Y,X=np.mgrid[:a.shape[0],:a.shape[1]];s=X+Y*.6-v*(a.shape[1]+a.shape[0]*.6+60)+30;m=(abs(s)<13)&(a[...,3]>200)&(a[...,:3].sum(2)>330);a[m,:3]=np.minimum(255,a[m,:3]*.45+150).astype(np.uint8)
    if al<1:a[...,3]=(a[...,3]*al).astype(np.uint8)
    return Image.fromarray(a),int(cx-a.shape[1]/2),int(cy-a.shape[0]/2)
def pone(L,r,al=1.):
    if r is None:return
    q,x,y=r
    if al<1:a=np.array(q);a[...,3]=(a[...,3]*al).astype(np.uint8);q=Image.fromarray(a)
    L.alpha_composite(q,(max(0,x),max(0,y)),(max(0,-x),max(0,-y)))
def letrero(t):
    if .20<=t<3.05:L=Image.new('RGBA',(W,H));pone(L,cae(TIT,t,.22,W/2,150),1 if t<S_PAS-.02 else 0);return np.array(L),1.
    for q,a,b,lado in PLACAS:
        if a<=t<b:
            im=PL_[q];u=np.clip((t-a)/.20,0,1);v=np.clip((b-t)/.16,0,1);k=1-(1-u)**3;k=min(k,1-(1-v)**3);L=Image.new('RGBA',(W,H));w=im.size[0];x=34-(w+60)*(1-k) if lado==0 else W-34-w+(w+60)*(1-k);pone(L,(im,int(x),H-62-34),1.);return np.array(L),1.
    t0=VU+.30
    if t>=t0:
        L=Image.new('RGBA',(W,H))
        for im,y,a in((F1,22,0.),(F2,96,.42),(F3,138,.84)):
            k=float(np.clip((t-t0-a)/.30,0,1))
            if k>0:pone(L,(im,W//2-im.size[0]//2,y+int(10*(1-k)**2)),k)
        pone(L,cae(FA,t,t0+1.30,W/2,243));return np.array(L),1-.26*float(np.clip((t-t0+.1)/.6,0,1))
    return None,1.
def fundido(t):return float(np.clip(t/.35,0,1)**1.2*np.clip((159.92-t)/.62,0,1))
def monta4(i,K):
    o,b,a,h=lee(i);t=i/FPS;l,dk=letrero(t);DW,DH=W*K,H*K;f=np.empty(DW*DH*3//2,np.uint8);Y=f[:DW*DH];U=f[DW*DH:DW*DH*5//4];V=f[DW*DH*5//4:]
    l=None if l is None else np.ascontiguousarray(l);_L.sale(pt(o),pt(b),pt(a),pt(h),None if l is None else pt(l),W,H,K,ctypes.c_float(fundido(t)),ctypes.c_float(dk),pt(Y),pt(U),pt(V));return f
def argx(K,crf,sal,pre,hilos):return ['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W*K}x{H*K}','-r',str(FPS),'-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-i','-','-c:v','libx264','-preset',pre,'-crf',str(crf),'-tune','animation','-profile:v','high','-pix_fmt','yuv420p','-g','48','-bf','2','-threads',str(hilos),'-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',sal]
def tramo(z):
    a,b,K,crf,sal=z;p=subprocess.Popen(argx(K,crf,sal,'fast' if K==4 else 'medium',2),stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(monta4(i,K).data)
    p.stdin.close();assert p.wait()==0;return sal
def aimg(f,K):Yp=f[:W*K*H*K].reshape(H*K,W*K).astype(np.float32);U=f[W*K*H*K:W*K*H*K*5//4].reshape(H*K//2,-1).repeat(2,0).repeat(2,1).astype(np.float32)-128;V=f[W*K*H*K*5//4:].reshape(H*K//2,-1).repeat(2,0).repeat(2,1).astype(np.float32)-128;Yp=(Yp-16)*255/219;U*=255/224;V*=255/224;return Image.fromarray(np.clip(np.stack([Yp+1.5748*V,Yp-.1873*U-.4681*V,Yp+1.8556*U],2),0,255).astype(np.uint8))
if __name__=='__main__':
    if sys.argv[1]=='ver':
        ts=[float(x) for x in sys.argv[2:]];n=2 if len(ts)>1 else 1;im=Image.new('RGB',(960*n,540*((len(ts)+n-1)//n)))
        for k,t in enumerate(ts):im.paste(aimg(monta4(int(round(t*FPS)),2),2).resize((960,540),Image.BOX),(k%n*960,k//n*540))
        im.save('/tmp/claude-0/s/191856514490/scratchpad/ver.png');sys.exit()
    from multiprocessing import Pool
    K=int(sys.argv[1])//W;crf=float(sys.argv[2]);sal=sys.argv[3];NT=25;D=SC+f't{K}/';os.makedirs(D,exist_ok=True);c=[int(round(NF*k/NT/48)*48) for k in range(NT)]+[NF];Z=[(a,b,K,crf,D+f'{k:02d}.mp4') for k,(a,b) in enumerate(zip(c[:-1],c[1:]))]
    sl=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 and sys.argv[4]!='-' else [k for k,z in enumerate(Z) if not os.path.exists(z[4])]
    with Pool(int(os.environ.get('PROC','3'))) as p:
        for r in p.imap_unordered(tramo,[Z[k] for k in sl]):print(r[-6:],flush=True)
    if len(sys.argv)>5:sys.exit()
    open(D+'l.txt','w').write(''.join(f"file '{z[4]}'\n" for z in Z))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',D+'l.txt','-i',SC+'mezcla.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k' if K==4 else '192k','-ar','48000','-t','160','-movflags','+faststart','-metadata','title=Operación: Sobrevivir a 2026','-metadata','language=spa','-metadata:s:a:0','language=spa',sal],check=True)
