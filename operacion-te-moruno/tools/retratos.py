"""Retratos grandes (busto por expresion y cuerpo entero) con el mismo acabado de tinta. uso: retratos.py id..."""
import sys,os,subprocess;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,pix
from PIL import Image
OUT='/home/user/Paella/operacion-te-moruno/game/retratos';os.makedirs(OUT,exist_ok=True);K=1.5;PM=280
H='veterano rockero profe tanque rubio'.split();B='churrero guia patron casero primo hassan'.split()
POSE=dict(veterano='win_happy:1:1.2:1.2:30:rie',rockero='win_horns:1:1.4:1.4:30:rie',profe='idle:1:.3:.3:48:feliz',tanque='idle:1:.2:.2:48:serio',rubio='win_chicken:1:1.3:1.3:32:rie',hassan='shout:1:.62:.62:35:rie',primo='win_flex:1:1.6:1.6:35:grito',churrero='smash:1:.38:.38:45:grito',guia='swing2:1:.2:.2:55:grito',patron='shout:1:.6:.6:35:grito',casero='shout:1:.6:.6:40:furia')
def run(n):
    e=['habla','grito','rie','sorpresa'] if n in H+B else ['habla'];a=[f'calm:1:.4:.4:28:{x}' for x in e]
    if n in POSE:a+=[POSE[n],'idle:1:.3:.3:48:serio']
    p=f'/opt/t/w/r_{n}';r=subprocess.run(['xvfb-run','-a','godot','--audio-driver','Dummy','--path','/opt/w/spr','--fixed-fps','60','-s','shoot.gd','--',f'/opt/t/glb/{n}.glb',p,str(PM),'660','680','30']+a,capture_output=True,text=True,env=dict(os.environ,PITCH='14',EXG='2.0'))
    if 'OK' not in r.stdout:print('FALLO',n,r.stdout[-400:],r.stderr[-600:]);return
    pix.SS=K;m,A=pix.load(p);PT=pix.palette(A,34);k=3/K
    for i in range(len(A)):
        s=pix.shade(A[i,0],A[i,1],PT,1.3);s=np.ascontiguousarray(s)
        if i<len(e):
            hx,hy=[v*k for v in m['f'][i][4]];x0=int(hx-215);y0=int(hy-285);q=np.zeros((440,430,4),np.uint8);ys,xs=slice(max(0,y0),min(s.shape[0],y0+440)),slice(max(0,x0),min(s.shape[1],x0+430));q[ys.start-y0:ys.stop-y0,xs.start-x0:xs.stop-x0]=s[ys,xs];nm=e[i]
        else:
            yy,xx=np.where(s[...,3]>4);q=s[yy.min():yy.max()+1,xx.min():xx.max()+1];nm=['pose','guardia'][i-len(e)]
        q=q.copy();q[q[...,3]==0,:3]=(9,5,13);Image.fromarray(q).save(f'{OUT}/{n}_{nm}.png')
    os.remove(p+'.bin');print(n,len(A),flush=True)
for n in sys.argv[1:]:run(n)
