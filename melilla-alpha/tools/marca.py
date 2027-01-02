"""Logotipo, icono y vehiculos originales de Melilla a Guantazos (dibujados por codigo)."""
import os,math,json,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageChops,ImageFilter
A=os.path.dirname(os.path.abspath(__file__));U=A+'/../game/ui/'
from fontTools.ttLib import TTFont
def fnt(n,z):
    p=f'/dev/shm/{n}.ttf'
    if not os.path.exists(p):f=TTFont(f'{A}/../game/fonts/{n}.woff2');f.flavor=None;f.save(p)
    return ImageFont.truetype(p,z)
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
def grad(w,h,cs,dith=1.):
    c=np.array([[int(x[i:i+2],16) for i in(0,2,4)] for x in cs],float);n=len(c);y=np.linspace(0,n-1,h)[:,None]+B[np.arange(h)%4][:,np.arange(w)%4]*dith
    k=np.clip(np.round(y),0,n-1).astype(int);return Image.fromarray(c[k].astype('uint8'),'RGB')
def mask(t,f,z,sk=0.,pad=14):
    F=fnt(f,z);x0,y0,x1,y1=F.getbbox(t);im=Image.new('L',(x1-x0+pad*2+int(abs(sk)*(y1-y0)),y1-y0+pad*2));d=ImageDraw.Draw(im);d.fontmode='1';d.text((pad-x0,pad-y0),t,255,font=F)
    if sk:im=im.transform(im.size,Image.AFFINE,(1,sk,-sk*(im.height-pad) ,0,1,0),Image.NEAREST)
    return im
def dil(m,n):
    for _ in range(n):m=m.filter(ImageFilter.MaxFilter(3))
    return m
def star(d,c,r,col,rot=0):
    for a in(0,45):d.polygon([(c[0]+r*math.cos(math.radians(a+rot+90*i)),c[1]+r*math.sin(math.radians(a+rot+90*i))) for i in range(4)],fill=col)
def teapot(d,x,y,s,c=('d8deea','ffffff','8a94b0')):
    C=['#'+q for q in c];O='#140818'
    d.ellipse((x-13*s,y-10*s,x+13*s,y+12*s),fill=O);d.line((x+10*s,y+3*s,x+22*s,y-9*s),fill=O,width=int(7*s));d.arc((x-23*s,y-8*s,x-7*s,y+9*s),90,270,fill=O,width=int(5*s));d.polygon([(x-8*s,y-8*s),(x+8*s,y-8*s),(x,y-21*s)],fill=O)
    d.ellipse((x-11*s,y-8*s,x+11*s,y+10*s),fill=C[0]);d.pieslice((x-11*s,y-8*s,x+11*s,y+10*s),20,130,fill=C[2]);d.ellipse((x-8*s,y-6*s,x-1*s,y+0*s),fill=C[1]);d.line((x+10*s,y+3*s,x+21*s,y-8*s),fill=C[0],width=int(4*s));d.arc((x-21*s,y-6*s,x-8*s,y+7*s),90,270,fill='#e0a030',width=int(2*s));d.polygon([(x-6*s,y-8*s),(x+6*s,y-8*s),(x,y-15*s)],fill='#e0a030');d.ellipse((x-2*s,y-19*s,x+2*s,y-15*s),fill='#ffe080')
def logo():
    W,H=440,190;im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);d.fontmode='1'
    star(d,(220,84),90,'#140818');star(d,(220,84),86,'#f0b040');star(d,(220,84),80,'#7a1030');star(d,(220,84),66,'#a81c38');star(d,(220,84),56,'#7a1030')
    m=mask('MELILLA','tit',84,.16);x=(W-m.width)//2+2;y=32
    for n,c,o in((7,'140818',(0,3)),(5,'ffffff',(0,0)),(3,'5a0c2c',(0,0))):
        q=dil(m,n);im.paste(Image.new('RGB',m.size,'#'+c),(x+o[0],y+o[1]),q)
    im.paste(Image.new('RGB',m.size,'#3a0820'),(x+2,y+4),m);g=grad(m.width,m.height,['fff8c0','fff8c0','ffe860','ffc030','ff8a20','f04a28','c81840','c81840']);im.paste(g,(x,y),m)
    hi=ImageChops.subtract(m,ImageChops.offset(m,1,2));im.paste(Image.new('RGB',m.size,'#fffff0'),(x,y),hi)
    P=[(96,124),(372,112),(356,156),(80,168)];d.polygon([(a-4 if a<200 else a+4,b-4 if i<2 else b+5) for i,(a,b) in enumerate(P)],fill='#140818');d.polygon(P,fill='#0c8a80');d.polygon([(P[0][0],P[0][1]),(P[1][0],P[1][1]),(P[1][0]-1,P[1][1]+4),(P[0][0]-1,P[0][1]+4)],fill='#70f0d0')
    m=mask('A GUANTAZOS','tit',29);n=Image.new('RGBA',m.size)
    for k,c in((3,'140818'),):n.paste(Image.new('RGB',m.size,'#'+c),(0,2),dil(m,k))
    n.paste(grad(m.width,m.height,['ffffff','ffffff','d8fff0','a0f0e0','a0f0e0']),(0,0),m);n=n.transform((m.width+60,m.height),Image.AFFINE,(1.0,0,0,.043,1,-4),Image.NEAREST);im.alpha_composite(n,(132,111));teapot(d,116,147,.95)
    im.save(U+'logo.png')
def icono():
    r=Image.open(U+'r_fran.png').convert('L');p=np.array(Image.open(U+'r_fran_pal.png').convert('RGBA'))[0];a=np.array(r)[:,230:460];c=p[a];c[...,3]=np.where(a>0,255,0);f=Image.fromarray(c.astype('uint8'),'RGBA')
    S=128;im=grad(S,S,['ffd860','ffb038','ff7a28','e03838','a81440']).convert('RGBA');d=ImageDraw.Draw(im)
    star(d,(64,58),62,'#ffe890');star(d,(64,58),56,'#0c8a80');star(d,(64,58),44,'#0a6a70')
    k=f.crop((20,0,200,180)).resize((132,132),Image.LANCZOS);al=k.split()[3].point(lambda v:255 if v>110 else 0);k.putalpha(al);o=dil(al,2);im.paste(Image.new('RGB',k.size,'#140818'),(-2,2),o);im.paste(k,(-2,2),al)
    m=mask('MG','tit',36);x,y=S-m.width+8,S-m.height+6;im.paste(Image.new('RGB',m.size,'#140818'),(x,y),dil(m,4));im.paste(grad(m.width,m.height,['fff8c0','ffe860','ffb030','f04a28']),(x,y),m)
    im=im.convert('RGB').resize((512,512),Image.NEAREST);im.save(U+'icon.png')
    im.resize((192,192),Image.LANCZOS).save(U+'icon192.png');g=Image.new('RGBA',(432,432));q=im.resize((300,300),Image.LANCZOS);g.paste(q,(66,66));g.save(U+'icon_fg.png');grad(108,108,['ffd860','ffb038','ff7a28','e03838','a81440']).resize((432,432),0).save(U+'icon_bg.png')
def veh():
    # coche, taxi, furgoneta de reparto, motillo, autobus urbano
    S=[];
    def car(c,t=0):
        im=Image.new('RGBA',(104,42));d=ImageDraw.Draw(im);O='#120a1a';C='#'+c[0];D='#'+c[1];L='#'+c[2]
        d.polygon([(4,30),(4,20),(18,17),(32,4),(66,4),(82,17),(98,20),(101,30),(98,35),(6,35)],fill=O);d.polygon([(6,30),(6,21),(19,19),(33,6),(65,6),(81,19),(97,22),(99,30),(97,33),(8,33)],fill=C);d.rectangle((7,27,98,32),fill=D);d.line((19,19,81,19),fill=L);d.polygon([(24,18),(34,8),(47,8),(47,18)],fill='#1c2c48');d.polygon([(50,18),(50,8),(64,8),(76,18)],fill='#1c2c48');d.line((28,16,35,9),fill='#a0d0f0');d.line((55,16,61,9),fill='#a0d0f0');d.rectangle((95,23,99,26),fill='#fff0a0');d.rectangle((5,23,8,26),fill='#e02030');d.line((49,19,49,31),fill=D);d.rectangle((53,22,57,23),fill=O)
        for x in(22,80):d.ellipse((x-9,24,x+9,41),fill=O);d.ellipse((x-5,28,x+5,38),fill='#a0a8b8');d.ellipse((x-2,31,x+2,35),fill=O)
        if t:d.rectangle((42,0,56,4),fill='#30e070');d.rectangle((26,20,74,22),fill='#1450a0')
        return im
    S+=[car(('e04838','a01c30','ff9080')),car(('f4f4f8','b8bccc','ffffff'),1),car(('3c80d8','1c4898','90c8ff'))]
    im=Image.new('RGBA',(120,60));d=ImageDraw.Draw(im);O='#120a1a';d.polygon([(3,50),(3,5),(84,5),(108,26),(116,34),(116,50)],fill=O);d.polygon([(5,48),(5,7),(83,7),(106,28),(114,35),(114,48)],fill='#f0e8d8');d.rectangle((5,38,114,48),fill='#d8a030');d.polygon([(86,26),(86,11),(103,26)],fill='#1c2c48');d.line((89,24,89,14),fill='#a0d0f0');d.rectangle((110,36,114,40),fill='#fff0a0');d.fontmode='1';d.text((13,15),'CHURROS',fill='#b02030',font=fnt('dia',18))
    for x in(24,94):d.ellipse((x-10,40,x+10,59),fill=O);d.ellipse((x-5,45,x+5,54),fill='#a0a8b8')
    S.append(im)
    im=Image.new('RGBA',(64,58));d=ImageDraw.Draw(im);d.line((14,44,50,44),fill=O,width=7);d.polygon([(10,38),(28,32),(40,38),(38,46),(14,46)],fill='#38c0c0');d.line((48,24,54,46),fill=O,width=4);d.line((44,23,52,22),fill=O,width=3);d.rectangle((51,25,56,30),fill='#fff0a0');d.polygon([(20,32),(24,14),(36,14),(38,26),(48,24),(48,28),(34,31),(34,34)],fill='#e87830');d.ellipse((23,1,38,16),fill='#f0f0f8');d.rectangle((31,6,38,11),fill='#1c2c48');d.polygon([(24,32),(40,32),(42,44),(34,44),(33,37),(24,38)],fill='#304070')
    for x in(12,53):d.ellipse((x-9,38,x+9,56),fill=O);d.ellipse((x-4,43,x+4,51),fill='#a0a8b8')
    S.append(im)
    im=Image.new('RGBA',(230,84));d=ImageDraw.Draw(im);d.rectangle((2,4,227,72),fill=O);d.rectangle((4,6,225,70),fill='#f4f0e8');d.rectangle((4,46,225,58),fill='#1890a8');d.rectangle((4,59,225,70),fill='#c0c0cc')
    for i in range(7):x=12+i*28;d.rectangle((x,14,x+23,40),fill='#1c2c48');d.line((x+3,36,x+12,16),fill='#a0d0f0');d.ellipse((x+8,26,x+18,40),fill='#402838') if i%2 else 0
    d.rectangle((210,12,225,44),fill='#1c2c48');d.rectangle((60,8,160,13),fill='#201020');d.fontmode='1';d.text((62,5),'LLEGA CUANDO LLEGA',fill='#ffb030',font=fnt('mini',8));d.rectangle((221,60,226,65),fill='#fff0a0')
    for x in(44,180):d.ellipse((x-13,58,x+13,83),fill=O);d.ellipse((x-7,64,x+7,77),fill='#a0a8b8')
    S.append(im);W=max(s.width for s in S);H=sum(s.height+2 for s in S);o=Image.new('RGBA',(W,H));y=0;F=[]
    for s in S:o.paste(s,(0,y));F.append([0,y,s.width,s.height]);y+=s.height+2
    o.save(U+'veh.png');json.dump(dict(n=len(S),f=F),open(U+'veh.json','w'))
logo();icono();veh()
