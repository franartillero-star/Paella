"""Letreros, montaje a 4K y codificacion por tramos. uso: master.py ancho(3840|1920) crf salida.mp4 [desde hasta]   |   master.py ver t1 t2 ... (muestra)"""
import sys,os,subprocess,ctypes,numpy as np;sys.path.insert(0,'/home/user/Paella/quinto-sello/tools')
from logo2 import letra,baja,bloque;from PIL import Image,ImageDraw,ImageFont
AQ=os.path.dirname(os.path.abspath(__file__));SC=os.environ.get('CENA','/tmp/claude-0/s/191856514490/scratchpad/cena/');O=SC+'f/';W,H,FPS,NF,DUR=960,540,24,3600,150.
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
TIT=junta([B('LA ÚLTIMA CENA',74,.16,ORO,8),B('DEL 2026',46,0,ROJ,6)],[-16]);FA=junta([B('FELIZ AÑO NUEVO 2027',52,.10,ORO,7)],[]);QU=fino(['QUE NUNCA NOS FALTEN LOS AMIGOS, LAS RISAS','Y LAS GANAS DE SEGUIR DANDO GUERRA.'],22);AB=junta([B('¡UN ABRAZO, CABRONES!',38,0,ROJ,6)],[])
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
    if 12.12<=t<15.25:L=Image.new('RGBA',(W,H));pone(L,cae(TIT,t,12.14,W/2,148),1 if t<14.95 else max(0,1-(t-14.95)/.28));return np.array(L),1.
    if t>=144.7:
        L=Image.new('RGBA',(W,H));pone(L,cae(FA,t,144.72,W/2,52));k=np.clip((t-145.3)/.35,0,1)
        if k>0:pone(L,(QU,W//2-QU.size[0]//2,92+int(8*(1-k)**2)),float(k))
        pone(L,cae(AB,t,145.86,W/2,189,.16));return np.array(L),1-.16*float(np.clip((t-144.6)/.8,0,1))
    return None,1.
def fundido(t):return float(np.clip(t/.7,0,1)**1.2*np.clip((149.85-t)/.75,0,1))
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
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',D+'l.txt','-i',SC+'mezcla.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k' if K==4 else '192k','-ar','48000','-t','150','-movflags','+faststart','-metadata','title=La Última Cena del 2026','-metadata','language=spa','-metadata:s:a:0','language=spa',sal],check=True)
