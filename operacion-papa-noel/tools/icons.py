"""Iconos de los botones, icono de la app y pantalla de carga."""
import sys,math;from PIL import Image,ImageDraw,ImageFont,ImageFilter
O=sys.argv[1];F=sys.argv[2];N=512
def new(): m=Image.new('L',(N,N),0);return m,ImageDraw.Draw(m)
def out(m,n): a=m.resize((128,128),Image.LANCZOS);i=Image.new('RGBA',(128,128),(255,255,255,0));i.putalpha(a);i.save(f'{O}/i_{n}.png')
R=lambda d,b,r=30,f=255:d.rounded_rectangle(b,r,fill=f)
def fist(d,x=0,y=0,s=1.):
    T=lambda b:[x+b[0]*s,y+b[1]*s,x+b[2]*s,y+b[3]*s]
    for i in range(4): R(d,T([110+i*72,120,176+i*72,270]),28*s)
    R(d,T([110,250,392,400]),50*s);R(d,T([90,235,300,305]),34*s,0);R(d,T([96,243,292,297]),27*s);R(d,T([170,390,340,470]),16*s)
m,d=new();fist(d);out(m,'atk')
m,d=new();fist(d,70,70,.72)
for a in range(0,360,30): c,s=math.cos(math.radians(a)),math.sin(math.radians(a));d.line([256+c*205,256+s*205,256+c*250,256+s*250],fill=255,width=22)
out(m,'str')
m,d=new();d.polygon([(256,50),(410,230),(318,230),(318,330),(194,330),(194,230),(102,230)],fill=255);R(d,[120,380,392,430],24);out(m,'jump')
m,d=new()
for i in range(3): x=60+i*125;d.polygon([(x,110),(x+70,110),(x+165,256),(x+70,402),(x,402),(x+95,256)],fill=255-60*(2-i))
out(m,'dodge')
m,d=new();d.polygon([(256,40),(430,105),(425,270),(380,375),(256,475),(132,375),(87,270),(82,105)],fill=255);d.polygon([(256,95),(380,140),(376,262),(340,345),(256,415)],fill=110);out(m,'block')
m,d=new();d.polygon([(290,20),(110,280),(235,280),(200,492),(405,205),(275,205)],fill=255);out(m,'spec')
m,d=new()
for i,(x,h) in enumerate(((120,150),(190,95),(262,85),(334,120))): R(d,[x,h,x+58,330],29)
R(d,[120,270,392,440],60);d.line([(395,350),(450,250)],fill=255,width=58);d.ellipse([421,222,479,280],fill=255);out(m,'grab')
def star(d,c,r,r2,n=5,f=255): d.polygon([(c[0]+math.sin(i*math.pi/n)*(r if i%2==0 else r2),c[1]-math.cos(i*math.pi/n)*(r if i%2==0 else r2)) for i in range(2*n)],fill=f)
m,d=new();star(d,(256,270),225,95);out(m,'team');m,d=new()
for i in range(5): a=i*2*math.pi/5;star(d,(256+math.sin(a)*150,256-math.cos(a)*150),84,36)
star(d,(256,256),70,30);out(m,'team')
m,d=new();d.arc([90,90,422,422],200,340,fill=255,width=46);d.arc([90,90,422,422],20,160,fill=255,width=46);d.polygon([(380,90),(470,215),(330,215)],fill=255);d.polygon([(132,422),(42,297),(182,297)],fill=255);out(m,'swap')
m,d=new();R(d,[140,100,225,412],20);R(d,[287,100,372,412],20);out(m,'pause')
