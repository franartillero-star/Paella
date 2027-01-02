"""Genera la hoja de sprites de cada personaje: captura, entinta, recorta y empaqueta."""
import sys,os,json,subprocess,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,pix
from PIL import Image
GLB=os.environ.get('GLB','/opt/t/glb');OUT=os.environ.get('OUT','/home/user/Paella/operacion-te-moruno/game/chars');W,H,PM=480,440,160;TMP='/opt/t/w';os.makedirs(TMP,exist_ok=True);os.makedirs(OUT,exist_ok=True)
E_=':::62:esfuerzo'
def c(n,f,t0='',t1='',y='',e='serio',al=''): return f'{n}:{f}:{t0}:{t1}:{y}:{e}:{al}'
AT=dict(jab=c('jab',17,'','',60,'esfuerzo'),cross=c('cross',17,'','',60,'esfuerzo'),hook=c('hook',16,'','',58,'esfuerzo'),body=c('body',15,'','',60,'esfuerzo'),upper=c('upper',15,'','',58,'grito'),kick=c('kick',15,'','',72,'esfuerzo'),round=c('round',14,'','',68,'grito'),side=c('side',14,'','',72,'grito'),spin=c('spin',14,'','',68,'grito'),jumpkick=c('jumpkick',15,'','',74,'grito'),bash=c('bash',13,'','',62,'grito'),smash=c('smash',12,'','',62,'grito'),swing=c('swing',14,'','',62,'esfuerzo'),swing2=c('swing2',14,'','',62,'grito'),lariat=c('lariat',14,'','',50,'grito'),claw=c('claw',13,'','',62,'grito'),throw=c('throw',14,'','',62,'esfuerzo'),wheel=c('wheel',13,'','',75,'esfuerzo'),flip=c('flip',13,'','',75,'esfuerzo'),leap=c('leap',12,'','',68,'grito'),pickup=c('pickup',9,'','',60),grab=c('grab',12,'','',62,'esfuerzo'),shout=c('shout',10,'','',35,'grito'),roar=c('roar',9,'','',45,'grito'),laugh=c('laugh',8,.5,2.5,40,'rie'),scared=c('scared',8,'',1.8,45,'sorpresa'),block=c('block',6,'','',56,'esfuerzo'),run=c('run',15,'','',62),roll=c('roll',14,'','',75),stun=c('stun',7,'','',50,'sorpresa'),getupF=c('getupF',9))
B=[c('idle',8,'','',50),c('walk',11,'','',58),c('hitA',9,'','',58,'dolor'),c('hitB',9,'','',58,'dolor'),c('hitC',8,'','',62,'dolor'),c('knock',12,'','',68,'dolor'),c('getup',9,'','',62,'dolor')]
a=lambda s:[AT[x] for x in s.split()]
HB=B+a('run block roll jab cross hook body upper kick round side spin jumpkick bash smash swing swing2 grab throw pickup')+[c('jump',12,'','',60),c('fall',6,'','',60,'grito'),c('land',11,'','',60),c('calm',5,'','',42,'habla'),c('calm',3,'',.4,38,'feliz','sit'),c('calm',3,'',.4,38,'rie','sit2'),c('calm',3,'',.4,38,'sorpresa','sit3')]
L=dict(veterano=HB+a('shout')+[c('win_happy',8,.6,2.6,35,'rie','win')],rockero=HB+a('shout')+[c('win_horns',8,.6,2.6,35,'rie','win')],profe=HB+a('leap')+[c('win_maca',8,1.,3.4,35,'feliz','win')],tanque=HB+a('lariat')+[c('win_flex',8,.8,2.8,35,'serio','win')],rubio=HB+a('flip wheel')+[c('win_chicken',8,.6,2.8,35,'rie','win')],
 chandal=B+a('run jab cross hook upper block laugh'),gorrilla=B+a('run jab kick side laugh'),plumas=B+a('cross hook bash laugh'),especias=B+a('body jab throw laugh'),babuchas=B+a('run kick spin wheel throw'),cresta=B+a('run jab upper round swing laugh'),tapon=B+a('run jab body jumpkick laugh'),mole=B+a('bash smash lariat roar'),patines=B+a('run side kick round laugh'),sensei=B+a('kick round spin side block roll'),sombra=B+a('run jumpkick spin cross flip roll'),chapuzas=B+a('swing swing2 smash laugh'),jefa=B+a('run kick hook shout laugh'),portero=B+a('cross bash block grab throw'),yaya=B+a('body swing throw laugh'),
 churrero=B+a('run bash smash cross swing2 throw roar laugh stun'),guia=B+a('run swing swing2 kick leap throw shout laugh stun'),patron=B+a('run bash swing2 smash spin throw roar laugh stun'),casero=B+a('run cross hook swing throw shout laugh stun roll'),primo=B+a('run cross bash smash lariat grab throw roar win_flex stun'.replace('win_flex ',''))+[c('win_flex',8,.8,2.8,40,'grito','laugh')],
 hassan=B+a('run jab cross hook kick round spin smash throw shout laugh stun scared block roll leap')+[c('calm',5,'','',42,'habla'),c('win_flex',8,.8,2.8,40,'rie','pose')],
 vecina=[c('walk',11,'','',62,'feliz'),c('calm',5,'','',35,'feliz')]+a('scared run'),turista=[c('walk',11,'','',62,'feliz'),c('calm',5,'','',35,'feliz')]+a('scared run'),camarero=[c('walk',11,'','',62,'feliz'),c('calm',5,'','',35,'feliz')]+a('laugh'))
INK=np.array([9,5,13],np.uint8)
def pack(fr,mw):
    o=sorted(range(len(fr)),key=lambda i:-fr[i].shape[0]);x=y=sh=0;pos={}
    for i in o:
        h,w=fr[i].shape[:2];w+=4;h+=4;w=(w+3)//4*4;h=(h+3)//4*4
        if x+w>mw: x=0;y+=sh;sh=0
        pos[i]=(x+2,y+2);x+=w;sh=max(sh,h)
    return pos,(y+sh+3)//4*4
def run(n):
    t=time.time();p=f'{TMP}/{n}';r=subprocess.run(['xvfb-run','-a','godot','--audio-driver','Dummy','--path','/opt/w/spr','--fixed-fps','60','-s','shoot.gd','--',f'{GLB}/{n}.glb',p,str(PM),str(W),str(H),'50']+L[n],capture_output=True,text=True)
    if 'OK' not in r.stdout: print('FALLO',n,r.stdout[-600:],r.stderr[-900:]);return
    t1=time.time();m,A=pix.load(p);PT=pix.palette(A,28);fr=[];off=[]
    for i in range(len(A)):
        s=pix.shade(A[i,0],A[i,1],PT);ys,xs=np.where(s[...,3]>4);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;q=s[y0:y1,x0:x1].copy();q[q[...,3]==0,:3]=INK;fr.append(q);off.append((int(x0),int(y0)))
    best=None
    for mw in(2048,3072,4096):
        pos,h=pack(fr,mw)
        if h<=4096: break
    S=np.zeros((h,mw,4),np.uint8);S[...,:3]=INK;J=dict(o=m['o'],a={})
    for i,q in enumerate(fr):
        x,y=pos[i];S[y:y+q.shape[0],x:x+q.shape[1]]=q;f=m['f'][i];d=J['a'].setdefault(f[0],dict(fps=f[9],loop=f[10],f=[]));ox,oy=m['o']
        rel=lambda k:[round(f[k][0]-ox,1),round(f[k][1]-oy,1)];d['f'].append([x,y,q.shape[1],q.shape[0],round(off[i][0]-ox,1),round(off[i][1]-oy,1)]+rel(2)+rel(4)+rel(6)+rel(7)+rel(8)+[f[11]])
    Image.fromarray(S).save(f'{OUT}/{n}.png',compress_level=6);json.dump(J,open(f'{OUT}/{n}.json','w'),separators=(',',':'));os.remove(p+'.bin');print(n,len(fr),S.shape,f'{t1-t:.0f}+{time.time()-t1:.0f}s',flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]: run(n)
