"""Hoja con fotogramas YA dibujados y montados: tira.py desde hasta paso [columnas]"""
from master import *
a,b,p=map(float,sys.argv[1:4]);n=int(sys.argv[4]) if len(sys.argv)>4 else 5;ts=[t for t in np.arange(a,b-1e-6,p) if os.path.exists(O+'%04d.z'%int(round(t*FPS)))];w=1920//n;h=w*9//16;im=Image.new('RGB',(w*n,h*((len(ts)+n-1)//n)))
for k,t in enumerate(ts):
    x=aimg(monta4(int(round(t*FPS)),2),2).resize((w,h),Image.BOX);ImageDraw.Draw(x).text((3,2),f'{t:.2f}',fill=(255,255,0));im.paste(x,(k%n*w,k//n*h))
im.save('/tmp/claude-0/s/191856514490/scratchpad/tira.png');print(len(ts))
