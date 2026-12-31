"""El terreno real de Melilla: clases de suelo, barrios y la ciudad alterada. Lo usa ciudad.py"""
import os,numpy as np;from scipy import ndimage as nd
A=os.path.dirname(os.path.abspath(__file__));GEO=os.environ.get('GEO',A+'/geo')
MAR,ORI,ARE,ROC,TIE,HIE,CAR,ACE,EDI,RIO,MUE,BOS,MUR,SEN,PIS,MAT,JAR,EST,ADO,VAC,ESC,SOM=range(22)
REG=['mar','vieja','centro','parque','puerto','paseo','real','rastro','fuertes','acantilados','rio','cabrerizas']
def dentro(x,y,P):
    c=np.zeros(x.shape,bool);n=len(P)
    for i in range(n):
        (x1,y1),(x2,y2)=P[i],P[i-1];q=((y1>y)!=(y2>y));c^=q&(x<(x2-x1)*(y-y1)/((y2-y1) or 1e-9)+x1)
    return c
def regiones(H,W):
    y,x=np.mgrid[:H,:W];g=np.full((H,W),REG.index('rio'),np.uint8)
    def z(n,P):g[dentro(x,y,P)]=REG.index(n)
    z('cabrerizas',[(0,200),(235,200),(262,390),(160,372),(100,392),(0,440)]);z('rastro',[(0,440),(100,392),(160,372),(262,390),(236,440),(236,500),(190,520),(0,470)])
    z('fuertes',[(262,390),(470,390),(470,558),(300,558),(270,548),(246,500),(236,500),(236,440)]);z('acantilados',[(0,0),(470,0),(470,390),(262,390),(235,200),(0,200)])
    z('centro',[(236,500),(246,500),(270,548),(300,558),(300,600),(278,612),(262,612),(196,598),(196,580),(262,585),(196,555),(190,520)]);z('parque',[(188,552),(200,552),(264,586),(256,602),(192,592)])
    z('vieja',[(300,556),(470,556),(470,612),(345,612),(322,606),(300,600)]);z('puerto',[(300,600),(322,606),(345,612),(470,612),(470,760),(262,760),(236,662),(258,612),(278,612)])
    z('paseo',[(236,662),(262,760),(262,900),(186,900),(186,700),(200,690)]);z('real',[(0,730),(186,730),(186,900),(0,900)])
    return g
def altera(ter,ids,reg):
    H,W=ter.shape;y,x=np.mgrid[:H,:W];t=ter.copy();r=np.random.default_rng(3)
    d=dentro(x,y,[(268,606),(302,598),(322,612),(330,640),(352,652),(372,700),(330,724),(262,712),(236,672)])&np.isin(ter,(MAR,ORI));t[d]=ARE  # el puerto seco
    t[(reg==REG.index('real'))&(ter==CAR)]=RIO;t[(ter==RIO)&(reg!=REG.index('real'))&(reg!=REG.index('acantilados'))]=SEN
    n=ids.max()+1;ar=np.bincount(ids.ravel(),minlength=n);ru=(r.random(n)<.17)&(ar<60);ru[0]=False;t[ru[ids]&(ter==EDI)]=ESC
    def grieta(P,w):
        for (a,b),(c,e) in zip(P,P[1:]):
            L=int(max(abs(c-a),abs(e-b)))*2
            for i in range(L+1):
                q=i/L;X=a+(c-a)*q+3*np.sin(i*.21)+1.5*np.sin(i*.57);Y=b+(e-b)*q+3*np.cos(i*.17);m=(x-X)**2+(y-Y)**2<=(w+np.sin(i*.31)*.8)**2;t[m&~np.isin(t,(MAR,ORI))]=VAC
    grieta([(0,508),(60,520),(118,512),(150,540),(176,530),(196,545)],2.4);grieta([(196,545),(214,520),(238,496),(262,470),(330,448)],2.2);grieta([(196,545),(188,600),(214,640),(232,690)],2.2);grieta([(0,716),(80,712),(150,724),(186,716),(214,706)],2.4);grieta([(0,372),(80,360),(150,350),(262,352),(330,372)],2.4);grieta([(294,560),(298,580),(296,604)],1.7)
    return t
def hsh(x,y,k=0):return(((x*73856093)^(y*19349663)^(k*83492791))&0x7fffffff)%1000003/1000003.
