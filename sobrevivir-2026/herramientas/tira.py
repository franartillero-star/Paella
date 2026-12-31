"""Hoja de contactos de lo ya rodado: tira.py desde hasta cada columnas salida"""
import sys;A=sys.argv[1:];sys.argv=['x']
from rodaje import lee,compone;import numpy as np,os
from PIL import Image,ImageDraw
from rodaje import O
a,b,c,n=float(A[0]),float(A[1]),float(A[2]),int(A[3]);T=np.arange(a,b,c);I=[i for i in(int(round(t*24)) for t in T) if os.path.exists(O+f'{i:04d}.z')];w=1920//n;h=w*9//16;im=Image.new('RGB',(w*n,h*((len(I)+n-1)//n)))
for k,i in enumerate(I):x=Image.fromarray((compone(lee(i)).clip(0,1)*255).astype(np.uint8)).resize((w,h),Image.LANCZOS);ImageDraw.Draw(x).text((3,3),f'{i/24:.2f}',fill=(255,255,0));im.paste(x,(k%n*w,k//n*h))
im.save(A[4])
