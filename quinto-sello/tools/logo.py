"""Logotipo e iconos, pixel a pixel"""
import numpy as np,os
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/'
G={'M':["1000001","1100011","1110111","1111111","1101011","1100011","1100011","1100011"],'E':["111111","110000","110000","111110","110000","110000","110000","111111"],'L':["110000","110000","110000","110000","110000","110000","110011","111111"],'I':["1111","0110","0110","0110","0110","0110","0110","1111"],'A':["001100","011110","110011","110011","111111","110011","110011","110011"]}
def pal(t,z,gr):
    W=sum((len(G[c][0])+1)*z for c in t);H=8*z;a=np.zeros((H,W),bool);x=0
    for c in t:
        g=np.array([[q=='1' for q in r] for r in G[c]]);a[:,x:x+g.shape[1]*z]=np.kron(g,np.ones((z,z),bool));x+=(g.shape[1]+1)*z
    # biseles: quita esquinas sueltas
    return a
def mas(a,n=1):
    a=np.pad(a,n);o=a.copy()
    for dy in range(-n,n+1):
        for dx in range(-n,n+1):o|=np.roll(np.roll(a,dy,0),dx,1)
    return o
def logo():
    a=pal('MELILLA',4,None);H,W=a.shape;P=6;im=np.zeros((H+34,W+2*P+8,4),np.uint8);k=np.pad(a,((P,P),(P,P)))
    def put(m,x,y,c):
        h,w=m.shape;v=im[y:y+h,x:x+w];m=m[:v.shape[0],:v.shape[1]];v[m]=c
    ox=4;b=mas(a,2)
    for d in(4,3,2,1):put(b,ox+P-2+0,P-2+d,(60,18,70,255))
    put(b,ox+P-2,P-2,(24,10,40,255))
    put(mas(a,1),ox+P-1,P-1,(250,226,150,255))
    g=[(255,238,150),(255,222,110),(255,200,80),(250,170,60),(238,130,50),(222,92,54),(200,60,64),(170,40,80)]
    for y in range(H):
        for x in range(W):
            if a[y,x]:
                c=g[min(7,y*8//H)]
                if (x+y)%2 and y%4==3:c=g[min(7,y*8//H+1)]
                if y==0 or not a[y-1,x]:c=(255,252,220)
                elif x==0 or not a[y,x-1]:c=tuple(min(255,q+28) for q in c)
                elif y==H-1 or not a[y+1,x]:c=tuple(q*2//3 for q in c)
                im[y+P,x+ox+P]=c+(255,)
    I=Image.fromarray(im)
    # segunda linea con la letra del juego
    import json,re
    f=open(A+'../fonts/o.fnt',encoding='utf8').read();pg=Image.open(A+'../fonts/o.png').convert('RGBA');ch={int(m[1]):[int(v) for v in m.groups()[1:]] for m in re.finditer(r'char id=(\d+)\s+x=(\d+)\s+y=(\d+)\s+width=(\d+)\s+height=(\d+)\s+xoffset=(-?\d+)\s+yoffset=(-?\d+)\s+xadvance=(\d+)',f)}
    t='LAS CRÓNICAS DEL QUINTO SELLO';w=sum(ch[ord(c)][6] for c in t);x=(I.width-w)//2;y=H+P+9
    ImageB=Image.new('RGBA',I.size);
    if w>I.width-4:
        J=Image.new('RGBA',(w+10,I.height));J.paste(I,((w+10-I.width)//2,0));I=J;x=5
    for c in t:
        q=ch[ord(c)];g_=pg.crop((q[0],q[1],q[0]+q[2],q[1]+q[3]));b=np.array(g_);m=(b[...,:3].sum(-1)>600)&(b[...,3]>0);b[m]=(120,240,220,255);I.alpha_composite(Image.fromarray(b),(x+q[4],y+q[5]));x+=q[6]
    return I
def icono(n=432):
    s=48;im=np.zeros((s,s,4),np.uint8);C=(23.5,23.5)
    for y in range(s):
        for x in range(s):
            r=((x-C[0])**2+(y-C[1])**2)**.5;a=np.arctan2(y-C[1],x-C[0]);v=y/s;c=[int(q+(w-q)*v**1.4) for q,w in zip((30,16,74),(214,84,120))]
            if (int(a/(np.pi/8)+8)%2)and r<40:c=[min(255,q+14) for q in c]
            im[y,x]=(*c,255)
    bg=im.copy();fg=np.zeros_like(im)
    def disc(cx,cy,R,c,b=(20,8,32)):
        for y in range(s):
            for x in range(s):
                r=((x-cx)**2+(y-cy)**2)**.5
                if r<R+1:fg[y,x]=(*b,255)
        for y in range(s):
            for x in range(s):
                r=((x-cx)**2+(y-cy)**2)**.5
                if r<R:k=1.25 if (x-cx)+(y-cy)<-R*.7 else(.72 if (x-cx)+(y-cy)>R*.8 else 1);fg[y,x]=(*[int(min(255,q*k)) for q in c],255)
    disc(23.5,23.5,14.5,(238,180,72));disc(23.5,23.5,10.5,(44,30,84),(120,72,30))
    # estrella de ocho puntas (azulejo)
    for y in range(s):
        for x in range(s):
            u,v=abs(x-23.5),abs(y-23.5)
            if max(u,v)<6.2 or u+v<8.8:fg[y,x]=(64,208,190,255)
            if max(u,v)<3.6 or u+v<5.0:fg[y,x]=(255,244,200,255)
            if u+v<2.2:fg[y,x]=(214,64,80,255)
    for i,c in enumerate([(224,80,56),(72,120,216),(56,176,112),(224,160,48),(176,96,224)]):
        a=-np.pi/2+i*2*np.pi/5;disc(23.5+np.cos(a)*14,23.5+np.sin(a)*14,3.6,c)
    al=np.where(fg[...,3:]>0,fg,bg);q=lambda a,m:Image.fromarray(a).resize((m,m),0)
    q(al[6:42,6:42],432).save(A+'icon.png');q(al[6:42,6:42],192).save(A+'icon192.png');q(fg,432).save(A+'icon_fg.png');q(bg,432).save(A+'icon_bg.png')
L=logo();L.save(A+'logo.png');icono();print(L.size)
z=Image.new('RGB',(900,460),(60,40,90));z.paste(L.resize((L.width*4,L.height*4),0),(20,10),L.resize((L.width*4,L.height*4),0));z.paste(Image.open(A+'icon.png').resize((216,216),0),(20,240));z.paste(Image.open(A+'icon_fg.png').resize((216,216),0),(260,240));z.save('/opt/q/logo.png')
