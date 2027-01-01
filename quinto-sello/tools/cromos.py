"""Junta los dibujos de los cromos en gfx/cromos.webp. Los saca el juego: robot «crom:» (figuras) y «post:n» (sitios).
   uso: cromos.py carpeta   (con cr_<id>.png y sit_<n>.png)"""
import sys,os,glob
from PIL import Image,ImageFilter
D=sys.argv[1];C=112;N=13;A=os.path.dirname(os.path.abspath(__file__))+'/../game'
ids=open(D+'/cr_ids.txt').read().split()
im=Image.new('RGBA',(N*C,((len(ids)+6+N-1)//N)*C));fal=[]
for k,i in enumerate(ids+['m%d'%q for q in range(6)]):
    x,y=(k%N)*C,(k//N)*C
    if i[0]=='s' and i[1:].isdigit():
        q=Image.open(f'{D}/sit_{i[1:]}.png').convert('RGBA');w,h=q.size;s=int(h*.74);q=q.crop(((w-s)//2,int(h*.075),(w+s)//2,int(h*.075)+s)).resize((C,C),Image.LANCZOS)
    else:
        f=f'{D}/cr_{i}.png'
        if not os.path.exists(f):fal.append(i);continue
        g=Image.open(f).convert('RGBA');q=g.resize((C,C),Image.LANCZOS);a=q.getchannel('A')
        o=Image.new('RGBA',(C,C),(255,250,240,0));b=a.filter(ImageFilter.MaxFilter(5));o.paste((255,250,240,255),(0,0),b);o.alpha_composite(q);q=o
    im.paste(q,(x,y))
im.save(A+'/gfx/cromos.webp',quality=88,method=6);print(len(ids),'cromos',im.size,os.path.getsize(A+'/gfx/cromos.webp')//1024,'KB; faltan',fal)
