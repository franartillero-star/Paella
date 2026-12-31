"""Personajes en pixel art de 24x32 (cuatro direcciones) y retratos de 48x48, dibujados por piezas."""
from arte import *
SK=[R('8c4c34 c07850 e8a878 f8cca0'),R('6c3824 98583a c07c50 dca070'),R('4c2818 704028 945c3c b47c54'),R('a05c44 d08c68 f4bc94 ffdcb8')]
def H(a):return R(a)
GR,CA,OS,RU,CC,BK,WH=H('545060 7c7888 a8a4b0 d4d0d8'),H('3c2014 5c3420 805030 a87448'),H('1c1420 30242c 483840 64545c'),H('7c5020 a87430 d09c4c f0cc80'),H('54381c 805a30 ac8048 d0a870'),H('14101c 241c2c 382c40 544860'),H('8c8898 b8b4c0 dcd8e0 f8f8fc')
# pelo(col,tipo) barba(col,tipo) gafas tez ancho camisa(rampa) pantalon zapato extra
E=dict(
 fran=dict(p=(GR,'largo'),b=(GR,'corta'),g='redondas',t=3,w=1,c=H('5c1420 942430 c83c40 ec6c60'),n=H('20263c 303c5c 445480 6078a4'),z=H('2c1c14 4c3020 6c4830'),x='cinta',cx=H('8c1c24 d83838')),
 jose=dict(p=(CC,'liso'),b=None,g='cuadradas',t=3,w=3,c=H('143c2c 20604a 308868 54b088'),n=H('1c1c24 2c2c38 40404e 5c5c6c'),z=H('241c1c 40302c 5c4840'),x='bandolera',cx=H('2c1c14 6c4830')),
 joserra=dict(p=(CA,'rizos'),b=(CA,'sombra'),g=None,t=3,w=0,c=H('1c3468 2c5498 4480cc 78b0ec'),n=H('4c3c2c 6c583c 907850 b49c70'),z=H('3c2010 643818 905428'),x='panuelo',cx=H('b8781c f0b83c')),
 nacho=dict(p=(OS,'corto'),b=(H('241c24 40343c 685c68 98909c'),'llena'),g='claras',t=3,w=1,c=H('7c4c10 b47818 e0a42c f8d064'),n=H('28302c 3c4844 54645c 748478'),z=H('201820 382c34 544450'),x='chaleco',cx=H('4c3018 7c5428')),
 joaquin=dict(p=(RU,'ondas'),b=(H('7c6440 b09870 d4c4a4 ece4d0'),'corta'),g='redondas',t=3,w=0,c=H('8c3408 cc5410 f47c28 ffac5c'),n=H('1c4450 286474 388ca0 5cb4c4'),z=H('d8d8e0 f0f0f4 ffffff'),x='banda',cx=H('e8e8f0 ffffff')),
 mohamed=dict(p=(BK,'peinado'),b=(BK,'perilla'),g=None,t=1,w=0,c=H('141428 20223c 303458 485080'),n=H('141420 20202e 303040 484858'),z=H('100c14 20181c 342830'),x='abrigo',cx=H('2c8c84 5ce0cc')),
 karim=dict(p=(BK,'corto'),b=None,g=None,t=1,w=0,nino=1,c=H('3c6c8c 5c98bc 90c8e4 c4ecfc'),n=H('28304c 3c4870 566494 7888b4'),z=H('c83c3c e86060 f89090'),x=None),
 anselmo=dict(p=(WH,'cano'),b=(WH,'bigote'),g='claras',t=0,w=0,c=H('2c2420 4c4038 6c5c50 90806c'),n=H('2c2828 403c3c 585454 747070'),z=H('201414 382424 503838'),x='pajarita',cx=H('8c1c30 c83c50')),
 abuela=dict(p=(WH,'mono'),b=None,g='claras',t=0,w=1,falda=1,c=H('54246c 7c3c98 a45cc0 cc8ce0'),n=H('3c1c4c 5c3070 7c4894 9c68b4'),z=H('241c1c 40302c 5c4840'),x=None),
 yamina=dict(p=(BK,'panuelo'),b=None,g=None,t=1,w=0,falda=1,c=H('0c5c5c 14888c 30b4b0 74dcd0'),n=H('0c4c50 14706c 2c9890 58bcb0'),z=H('5c3018 8c5028 b47840'),x=None,cx=H('b83860 e86088 f898b0')),
 abdel=dict(p=(OS,'corto'),b=(OS,'llena'),g=None,t=1,w=2,c=H('8c8474 b8b0a0 dcd8c8 f8f4ec'),n=H('3c4450 545c6c 707c8c 909cac'),z=H('3c2818 5c4028 80603c'),x='delantal',cx=H('2c5c8c 4888bc')),
 raquel=dict(p=(CA,'melena'),b=None,g=None,t=3,w=0,c=H('8c1c44 c0305c e85c80 f898ac'),n=H('20243c 303858 445078 60709c'),z=H('1c1420 342838 504050'),x=None),
 vijay=dict(p=(BK,'peinado'),b=(BK,'bigote'),g=None,t=2,w=1,c=H('5c3084 8048b4 a870d8 d0a4f0'),n=H('3c3428 544a3c 706450 908468'),z=H('2c1c10 4c301c 6c4830'),x=None),
 samuel=dict(p=(OS,'gorra'),b=(OS,'corta'),g='claras',t=0,w=0,c=H('2c3c5c 405880 5c7ca8 88a8d0'),n=H('20202c 303040 44445a 5c5c74'),z=H('18141c 2c2430 443a48'),x=None,cx=H('1c2c4c 2c4878')),
 pescador=dict(p=(GR,'gorro'),b=(GR,'llena'),g=None,t=0,w=1,c=H('9c7c1c ccac2c f0d44c fcf090'),n=H('1c3c4c 2c5868 40788c 5c9cb0'),z=H('2c5838 408050 5ca870'),x=None,cx=H('1c3c5c 2c5c88')),
 legion=dict(p=(OS,'gorra'),b=(OS,'sombra'),g=None,t=0,w=2,c=H('2c4c38 40684c 5c8c68 84b08c'),n=H('2c4c38 3c6048 507c5c 6c9c78'),z=H('14100c 28201c 40342c'),x=None,cx=H('28442c b83030')),
 chaval=dict(p=(BK,'degradado'),b=None,g=None,t=1,w=0,c=H('1c1c28 303044 484864 68688c'),n=H('5c5c68 7c7c8c a0a0b0 c4c4d0'),z=H('d8d8e0 f0f0f4 ffffff'),x='cadena',cx=H('d8a020 f8d860')),
 chavala=dict(p=(CA,'coleta'),b=None,g=None,t=0,w=0,c=H('b84c84 e078ac f8a4cc ffd0e4'),n=H('28304c 3c4870 566494 7888b4'),z=H('d8d8e0 f0f0f4 ffffff'),x=None),
 senor=dict(p=(GR,'calvo'),b=(GR,'bigote'),g=None,t=0,w=3,c=H('7c8894 a0acb8 c4ccd4 e4ecf0'),n=H('4c3828 6c543c 8c7054 ac9070'),z=H('241c1c 40302c 5c4840'),x='tirantes',cx=H('8c2c2c b84040')),
 taxista=dict(p=(OS,'calvo'),b=(OS,'sombra'),g='cuadradas',t=0,w=2,c=H('d0d0d0 e4e4e4 f4f4f4 ffffff'),n=H('24243c 34345c 48487c 6464a0'),z=H('241c1c 40302c 5c4840'),x=None),
 enfermera=dict(p=(RU,'melena'),b=None,g=None,t=3,w=0,c=H('5ca8a0 80c8c0 a8e4dc d4f8f4'),n=H('5ca8a0 78bcb4 98d4cc b8ece4'),z=H('d8d8e0 f0f0f4 ffffff'),x=None),
 sombra=dict(p=(H('180c34 2c1c54 44307c 6c54ac'),'largo'),b=None,g='brillo',t=0,sk=H('1c1040 2c1c58 402c78 5c44a0'),w=0,c=H('180c34 281850 3c2870 584094'),n=H('140a2c 201444 30205c 483078'),z=H('100824 1c1038 2c1c50'),x=None))
O=(24,14,34)
def figura(k,di,po,s=None):
    """di: 0 abajo 1 arriba 2 derecha. po: dict de pose"""
    s=s or E[k];z=Pz(32,40);S=s.get('sk') if s.get('sk') is not None else SK[s['t']];C,N,Z=s['c'],s['n'],s['z'];w=s['w'];ni=s.get('nino',0);g=lambda n,d=0:po.get(n,d)
    b=g('bob')+(4 if ni else 0);X=16+g('dx');L=g('lf');Rr=g('rf');cr=g('cr') # agachado
    by=22+b+cr;hy=9+b+cr+g('hy')+(1 if ni else 0);hw=6+(w>1);tw=5+w//2+(w>2)-(1 if ni else 0)
    fal=s.get('falda');A=g('ar',0);ex=s.get('x');cx=s.get('cx')
    def pie(x,dy,atras=0):
        y0=28+b//2+cr//2;h=36-y0-max(0,dy);
        if fal:h=2;y0=34-max(0,dy)
        z.r(x,y0,4 if w<2 else 5,max(1,h-2),N[1 if atras else 2]);z.r(x+(3 if w<2 else 4),y0,1,max(1,h-2),N[0 if atras else 1]);z.r(x-(di==0 and 0),y0+max(1,h-2),4 if w<2 else 5,2,Z[1 if not atras else 0]);z.r(x,y0+max(1,h-2),3,1,Z[2 if not atras else 1])
        if di==2:z.r(x+3,y0+max(1,h-2)+1,2,1,Z[1])
    def brazo(x,y,dx,dy,l=0): # hombro y mano
        n=6
        for i in range(n+1):
            q=i/n;xx=round(x+dx*q);yy=round(y+dy*q);z.r(xx-1,yy-1,3,3,C[(1 if l else 2)] if q<.72 else S[2]);z.p(xx+1,yy+1,C[0] if q<.72 else S[1])
        z.r(round(x+dx)-1,round(y+dy)-1,3,3,S[2]);z.p(round(x+dx)-1,round(y+dy)-1,S[3])
    def tronco():
        if di==2:
            q=tw-1;z.r(X-q,by-4,2*q,9,C[2]);z.r(X-q,by-4,2,9,C[1]);z.r(X+q-2,by-4,1,8,C[3]);z.r(X-q,by+4,2*q,1,N[0])
            if fal:z.g([(X-q,by+3),(X+q-1,by+3),(X+q+1,by+12),(X-q-2,by+12)],N[2]);z.r(X-q-1,by+11,2*q+2,2,N[1])
        else:
            z.r(X-tw,by-4,2*tw,9,C[2]);z.r(X-tw,by-4,2,9,C[1]);z.r(X+tw-2,by-4,2,9,C[1]);z.r(X-tw+2,by-4,3,3,C[3]);z.r(X-tw,by+4,2*tw,1,N[0])
            if fal:z.g([(X-tw,by+3),(X+tw-1,by+3),(X+tw+1,by+12),(X-tw-2,by+12)],N[2]);z.r(X-tw-1,by+11,2*tw+2,2,N[1]);z.r(X-2,by+5,1,7,N[1])
            if ex in('chaleco','delantal') and (di==0 or ex=='chaleco'):
                if ex=='chaleco':z.r(X-tw,by-4,3,8,cx[1]);z.r(X+tw-3,by-4,3,8,cx[0]);(z.r(X-tw,by-4,2*tw,8,cx[0]),z.r(X-tw,by-4,2,8,cx[1])) if di==1 else None
                else:z.r(X-tw+2,by-2,2*tw-4,12,cx[1]);z.r(X-tw+2,by-2,2*tw-4,1,cx[0])
            if ex=='abrigo':
                z.g([(X-tw,by+3),(X+tw-1,by+3),(X+tw,by+11),(X-tw-1,by+11)],C[2]);z.r(X-1,by-4,1 if di==0 else 2,15,cx[0] if di==0 else C[1]);z.r(X-tw,by+3,2*tw,1,C[1])
                if di==0:z.r(X-3,by-4,6,2,cx[1])
            if ex=='pajarita' and di==0:z.r(X-2,by-4,4,8,WH[2]);z.r(X-3,by-4,2,2,cx[1]);z.r(X+1,by-4,2,2,cx[1])
            if ex=='tirantes':z.r(X-4,by-4,1,8,cx[1]);z.r(X+3,by-4,1,8,cx[1])
            if ex=='cadena' and di==0:z.r(X-2,by-2,4,1,cx[1]);z.p(X-3,by-3,cx[1]);z.p(X+2,by-3,cx[1])
            if ex=='banda' :z.r(X-tw,by-1,2*tw,2,cx[0])
            if ex=='panuelo' and di==0:z.g([(X-4,by-5),(X+3,by-5),(X-1,by-1)],cx[1])
        if ex=='bandolera':
            for i in range(9):z.r(X-tw+round(i*(2*tw-2)/8),by-4+i,2,1,cx[1])
            if di!=1:z.r(X+(tw-4 if di==0 else -2),by+3,5,4,cx[1]);z.r(X+(tw-4 if di==0 else -2),by+3,5,1,cx[0])
    def cabeza():cab(z,s,di,X+(1 if di==2 else 0),hy,hw,S,g('ojos'),g('boca'))
    la,ra=g('la',None),g('ra',None)
    if di==2:
        la=la or (-2,6);ra=ra or (2,6);brazo(X+1,by-2,la[0],la[1],1)
        pie(X-2+Rr,g('rh'),1);pie(X-2+L,g('lh'));tronco();cabeza();brazo(X-1,by-2,ra[0],ra[1])
    else:
        la=la or (-2,6);ra=ra or (2,6);back=(di==1)
        if back:
            if g('del'):pass
            brazo(X-tw,by-2,la[0],la[1]);brazo(X+tw-1,by-2,ra[0],ra[1],1)
        pie(X-(5 if w<2 else 6),L);pie(X+(1 if w<2 else 1),Rr);tronco()
        if ex=='abrigo' and False:pass
        if not back and (la[1]>=0):brazo(X-tw,by-2,la[0],la[1])
        if not back and ra[1]>=0:brazo(X+tw-1,by-2,ra[0],ra[1],1)
        cabeza()
        if not back:
            if la[1]<0:brazo(X-tw,by-2,la[0],la[1])
            if ra[1]<0:brazo(X+tw-1,by-2,ra[0],ra[1],1)
    a=z.a()
    if g('rot'):a=np.array(Image.fromarray(a).rotate(g('rot'),center=(16,26)));
    if g('rot')==0 and g('esc'):pass
    return contorno(a,O)
def cab(z,s,di,X,y,hw,S,ojos=0,boca=0):
    P,tp=s['p'];B=s['b'];G=s['g'];top=y-7;long=tp in('largo','liso','rizos','ondas','melena')
    # pelo de atras
    if long and di!=1:
        n={'largo':13,'liso':14,'rizos':13,'ondas':14,'melena':13}[tp]
        if di==0:
            for i in range(n):
                q=(1 if i>4 else 0)+(1 if tp in('rizos','ondas') and i>3 and (i//2)%2 else 0);z.r(X-hw-q,top+3+i,2+q,1,P[1 if i%3 else 2]);z.r(X+hw-1,top+3+i,1+q,1,P[1 if i%3 else 0])
        else:z.r(X-hw,top+3,6,n-1,P[1]);z.r(X-hw,top+4,2,n-2,P[2]);[z.r(X-hw-1,top+5+i,1,2,P[1]) for i in range(0,n-3,4 if tp in('rizos','ondas') else 99)]
    if tp=='coleta' and di!=0:z.r(X-(hw+3 if di==2 else 1),top+4,3,9,P[1]);z.r(X-(hw+3 if di==2 else 1),top+4,1,8,P[3])
    if di==1: # nuca
        z.e(X-hw,top,2*hw,13,P[2]);z.r(X-hw,top+5,2*hw,5,P[2]);z.r(X-2,top+12,4,2,S[1])
        if long:
            for i in range(9):z.r(X-hw-(i>2)*(tp in('rizos','ondas') and (i//2)%2),top+6+i,2*hw+(i>2)*(tp in('rizos','ondas') and (i//2)%2)*2,1,P[2])
        [z.r(x,top+4+(x*5)%3,1,(8 if long else 4)-(x*3)%3,P[1]) for x in range(X-hw+2,X+hw-1,3)];[z.p(X-hw+1+(i*5)%(2*hw-2),top+13-(i%2),P[1]) for i in range(5 if long else 0)];z.r(X-hw+2,top+1,5,2,P[3])
        if tp=='calvo':z.e(X-hw+1,top,2*hw-2,9,S[2]);z.r(X-3,top+1,3,2,S[3])
        if tp=='mono':z.e(X-3,top-3,6,6,P[3])
        if tp=='degradado':z.r(X-hw,top+7,2*hw,4,S[1])
    else:
        z.e(X-hw+1,top+1,2*hw-2,13,S[2]);z.r(X-hw+1,top+5,2*hw-2,5,S[2]);z.r(X-hw+1,top+11,2*hw-3,1,S[1]);z.r(X-2,top+12,4,3,S[1])
        fx=X if di==0 else X+3 # centro de cara
        if B is not None:
            Q,bt=B
            if bt in('corta','llena'):
                h=2 if bt=='corta' else 4;z.r(X-hw+1+(2 if di==2 else 0),top+12-h,2*hw-2-(2 if di==2 else 0),h,Q[2]);z.r(X-hw+2+(2 if di==2 else 0),top+12,2*hw-4-(2 if di==2 else 0),1+(bt=='llena'),Q[1]);z.r(fx-2,top+9,4,1,Q[2]);z.r(fx-1,top+10,3 if di==0 else 2,1,(150,60,60));[z.p(X-hw+2+i,top+11-(i%2),Q[3]) for i in range(1,2*hw-4,3)]
            elif bt=='sombra':z.r(X-hw+2+(2 if di==2 else 0),top+10,2*hw-4-(2 if di==2 else 0),2,((S[1].astype(int)*2+Q[1])//3))
            elif bt=='perilla':z.r(fx-2,top+11,4,3,Q[1]);z.r(fx-2,top+9,4,1,Q[1])
            elif bt=='bigote':z.r(fx-3,top+9,6 if di==0 else 4,2,Q[2]);z.r(fx-3,top+10,6 if di==0 else 4,1,Q[1])
        if (B is None or B[1] in('sombra','bigote','perilla')):
            if boca:z.r(fx-1,top+10,3,2,(120,30,40))
            else:z.r(fx-1,top+10,2,1,(168,72,64))
        ey=top+7
        if G is None or G=='claras':
            for x in((X-3,X+2) if di==0 else (X+3,)):
                if ojos:z.r(x-1,ey+1,2,1,O)
                else:z.r(x-(di==0 and x>X),ey,2,2,(250,250,250));z.r(x,ey,1,2,O)
        if G=='redondas':
            for x in((X-4,X+1) if di==0 else (X+2,)):z.r(x,ey-1,3,3,(24,16,28));z.p(x,ey-1,(120,120,150))
            z.r(X-1,ey-1,2,1,(120,84,40)) if di==0 else z.r(X-1,ey-1,3,1,(120,84,40))
        if G=='cuadradas':
            if di==0:z.r(X-5,ey-1,10,1,(16,14,20));z.r(X-5,ey,4,2,(28,26,36));z.r(X+1,ey,4,2,(28,26,36));z.p(X-4,ey,(120,130,160));z.p(X+2,ey,(120,130,160))
            else:z.r(X-1,ey-1,6,1,(16,14,20));z.r(X+1,ey,4,2,(28,26,36));z.p(X+2,ey,(120,130,160))
        if G=='claras':
            for x in((X-5,X+1) if di==0 else (X+2,)):z.r(x,ey-1,4,1,(200,216,232));z.r(x,ey+2,4,1,(170,190,210));z.p(x,ey,(200,216,232));z.p(x+3,ey+1,(170,190,210))
        if G=='brillo':[z.r(x,ey,2,2,(110,250,225)) for x in((X-4,X+2) if di==0 else (X+3,))]
        if di==2:z.p(X+hw-1,top+8,S[2]);z.p(X+hw-1,top+9,S[1]) if B is None or B[1]!='llena' else None
        # pelo por delante
        if tp=='panuelo':
            Q=s['cx'];z.e(X-hw,top-1,2*hw,9,Q[1]);z.r(X-hw,top+3,2,10,Q[1]);z.r(X+hw-2,top+3,2,10,Q[0] if di==0 else S[2]);z.r(X-hw+1,top+12,2*hw-2,3,Q[1]);z.r(X-hw+2,top,5,2,Q[2] if len(Q)>2 else Q[1]);z.r(X-hw+2,top+4,2*hw-4,1,Q[0])
            if di==2:z.r(X-hw,top+3,5,11,Q[1])
        elif tp in('gorra','gorro'):
            Q=s['cx'];z.e(X-hw,top-1,2*hw,10,Q[0]);z.r(X-hw,top+3,2*hw,2,Q[1]);
            if tp=='gorra':z.r(X-hw+(0 if di==0 else 4),top+5,2*hw-(0 if di==0 else 2),1,Q[1])
            else:z.r(X-hw,top+4,2*hw,1,Q[1])
            z.r(X-hw,top+5,2,4,P[1]);z.r(X+hw-2,top+5,2,4,P[1]) if di==0 else None
        elif tp=='calvo':z.r(X-hw+1,top+6,2,4,P[1]);z.r(X+hw-3,top+6,2,4,P[1]) if di==0 else z.r(X-hw,top+6,4,5,P[1]);z.r(X-hw+3,top+1,4,2,S[3])
        else:
            alt={'corto':5,'peinado':5,'cano':4,'mono':5,'degradado':4,'coleta':5}.get(tp,5);z.e(X-hw,top-1,2*hw,10,P[2]);
            fc=S[2];z.r(X-hw+2+(2 if di==2 else 0),top+alt,2*hw-4,9-alt,fc);z.r(X-hw+2,top,6,2,P[3]);z.r(X-hw,top+4,2,4 if not long else 7,P[1]);
            if di==0:z.r(X+hw-2,top+4,2,4 if not long else 7,P[1])
            else:z.r(X-hw,top+4,4,5 if not long else 8,P[1]);z.r(X-hw+1,top+5,1,5,P[2])
            if tp in('largo','ondas','rizos','liso'):z.r(X-1,top,1,alt-1,P[1]);[z.p(x,top+alt,P[1]) for x in range(X-hw+2,X+hw-2,3)]
            if tp=='rizos':[z.p(x,top-1+(x%2),P[2]) for x in range(X-hw+1,X+hw-1,2)];z.r(X+1,top+alt-1,2,2,P[2])
            if tp=='mono':z.e(X-3,top-4,6,5,P[3])
            if tp=='degradado':z.r(X-hw,top+5,2,4,S[1]);z.r(X+hw-2,top+5,2,4,S[1]) if di==0 else None
            if tp=='peinado':z.r(X-hw+1,top+3,2*hw-3,1,P[3])
            if di==0 or G:pass
            # ojos encima del flequillo
            if G in('redondas','cuadradas') or True:reo(z,X,top,di,G,ojos,S)
        if s.get('x')=='cinta':Q=s['cx'];z.r(X-hw,top+4,2*hw,2,Q[1]);z.r(X-hw,top+5,2*hw,1,Q[0])
    if s.get('x')=='cinta' and di==1:Q=s['cx'];z.r(X-hw,top+4,2*hw,2,Q[1]);z.r(X-1,top+5,2,7,Q[1]);z.r(X+2,top+5,1,5,Q[0])
def reo(z,X,top,di,G,ojos,S):
    ey=top+7
    if G=='redondas':
        for x in((X-4,X+1) if di==0 else (X+2,)):z.r(x,ey-1,3,3,(24,16,28));z.p(x,ey-1,(140,140,176))
        z.r(X-1,ey-1,2,1,(140,96,44)) if di==0 else z.r(X-1,ey-1,3,1,(140,96,44))
    elif G=='cuadradas':
        if di==0:z.r(X-5,ey-1,10,1,(16,14,20));z.r(X-5,ey,4,2,(28,26,36));z.r(X+1,ey,4,2,(28,26,36));z.p(X-4,ey,(130,140,176));z.p(X+2,ey,(130,140,176))
        else:z.r(X-1,ey-1,6,1,(16,14,20));z.r(X+1,ey,4,2,(28,26,36));z.p(X+2,ey,(130,140,176))
    elif G=='brillo':[z.r(x,ey,2,2,(110,250,225)) for x in((X-4,X+2) if di==0 else (X+3,))]
    else:
        for x in((X-4,X+2) if di==0 else (X+3,)):
            if ojos:z.r(x,ey+1,2,1,O)
            else:z.r(x,ey,2,2,(250,250,250));z.r(x+(1 if x<X or di==2 else 0),ey,1,2,O)
        if G=='claras':
            for x in((X-5,X+1) if di==0 else (X+2,)):z.r(x,ey-1,4,1,(190,210,230));z.r(x,ey+2,4,1,(150,176,204))
# ------------------------------------------------------------------ poses: nombre -> (abajo/arriba, lado)
W=lambda n:n
PO=[ # cada pose da dict para vista frontal y de lado
('q0',{},{}),('q1',dict(bob=1),dict(bob=1)),
('a0',dict(lf=3,la=(-2,4),ra=(2,6)),dict(lf=4,rf=-4,la=(-5,4),ra=(4,4))),('a1',dict(bob=-1,lf=1),dict(bob=-1,lf=1,rf=-1,rh=2,la=(-2,5),ra=(1,5))),('a2',dict(rf=3,la=(-2,6),ra=(2,4)),dict(lf=-4,rf=4,la=(4,4),ra=(-5,4))),('a3',dict(bob=-1,rf=1),dict(bob=-1,lf=-1,lh=2,rf=1,la=(1,5),ra=(-2,5))),
('g0',dict(la=(-3,3),ra=(5,-7),bob=0,dx=-1),dict(la=(3,3),ra=(-6,-5),lf=2,rf=-3)),('g1',dict(la=(-4,2),ra=(-2,6),bob=1,lf=1),dict(la=(-3,4),ra=(8,-1),lf=4,rf=-4,bob=1)),('g2',dict(la=(-4,1),ra=(-7,4),bob=1,lf=1),dict(la=(-4,3),ra=(6,5),lf=4,rf=-4,bob=1)),
('h0',dict(la=(-6,-3),ra=(6,-3),bob=-1,ojos=1,boca=1,lf=2),dict(la=(-6,-3),ra=(-5,-5),bob=-1,ojos=1,boca=1,dx=-2,lf=3)),
('k0',dict(rot=90,ojos=1),dict(rot=90,ojos=1)),
('e0',dict(la=(4,3),ra=(-4,3),cr=2),dict(la=(6,2),ra=(6,1),cr=2,lf=3,rf=-3)),
('u0',dict(la=(-2,-9),ra=(2,-9)),dict(la=(2,-9),ra=(3,-9))),
('v0',dict(la=(-3,3),ra=(3,-10),bob=-1,boca=1),dict(la=(-3,3),ra=(3,-10))),('v1',dict(la=(-5,-8),ra=(5,-8),bob=-3,boca=1,lf=2,rf=2),dict(la=(-3,-8),ra=(5,-8),bob=-2)),
('p0',dict(la=(1,5),ra=(-1,5),bob=1,lf=2),dict(la=(7,1),ra=(7,2),bob=1,lf=5,rf=-5,dx=-1)),('p1',dict(la=(1,5),ra=(-1,5),bob=1,rf=2),dict(la=(7,1),ra=(7,2),bob=1,lf=-4,rf=3,dx=-1))]
def hoja(k): # 3 filas (abajo, arriba, derecha) x poses + 4 de voltereta
    n=len(PO)+4;a=np.zeros((120,n*32,4),np.uint8)
    for i,(nm,f,l) in enumerate(PO):
        for d in range(3):a[d*40:d*40+40,i*32:i*32+32]=figura(k,d,l if d==2 else f)
    for j in range(4): # rodar
        b=figura(k,2,dict(cr=6,la=(3,3),ra=(3,4),ojos=1));c=np.array(Image.fromarray(b[8:40]).rotate(-90*j,center=(16,18)))
        for d in range(3):a[d*40+8:d*40+40,(len(PO)+j)*32:(len(PO)+j)*32+32]=c if d!=1 else np.array(Image.fromarray(figura(k,1,dict(cr=6))[8:40]).rotate(180 if j%2 else 0,center=(16,18)))
    return a
def retrato(k,ex=0): # 48x48. ex 0 normal, 1 hablando/enfado, 2 risa
    s=E[k];z=Pz(48,48);S=s.get('sk') if s.get('sk') is not None else SK[s['t']];P,tp=s['p'];B=s['b'];G=s['g'];C=s['c'];w=s['w'];ni=s.get('nino',0);sh=O
    X=24;long=tp in('largo','liso','rizos','ondas','melena');fw=11+(w>1)+(w>2)-(ni*1);y0=8+ni*3;wv=tp in('rizos','ondas')
    al=tp in('panuelo','gorra','gorro')
    if long: # melena detras
        for i in range(32):
            q=int(3+min(3,i/5)+(1.6*np.sin(i*.9) if wv else (.5*np.sin(i*.4))));z.r(X-fw-q,y0+5+i,q+5,1,P[1]);z.r(X-fw-q,y0+5+i,2,1,P[2]);z.r(X+fw-5,y0+5+i,q+5,1,P[1]);z.r(X+fw+q-2,y0+5+i,1,1,P[0])
            if i%4<2:z.p(X-fw-q+2,y0+5+i,P[3]);z.p(X+fw+q-4,y0+5+i,P[2])
    if tp=='coleta':z.r(X+fw-1,y0+6,6,20,P[1]);z.r(X+fw+1,y0+7,2,16,P[2])
    # hombros y cuello
    sw=17+w*2;z.g([(X-sw,48),(X-sw+2,40),(X-8,36),(X+8,36),(X+sw-2,40),(X+sw,48)],C[2]);z.g([(X-sw,48),(X-sw+2,40),(X-8,36),(X-6,39),(X-12,48)],C[3]);z.g([(X+sw,48),(X+sw-2,40),(X+8,36),(X+9,48)],C[1]);z.r(X-5,31,10,8,S[1]);z.g([(X-6,36),(X+6,36),(X,42)],S[1]);x_=s.get('x');cx=s.get('cx')
    if x_=='abrigo':z.g([(X-9,35),(X-4,37),(X-3,47),(X-10,47)],C[3]);z.g([(X+9,35),(X+4,37),(X+3,47),(X+10,47)],C[1]);z.r(X-8,36,16,3,cx[1]);z.r(X-8,38,16,1,cx[0])
    if x_=='panuelo':z.g([(X-10,35),(X+10,35),(X+2,45),(X-3,45)],cx[1]);z.g([(X+10,35),(X+2,45),(X,40)],cx[0])
    if x_=='chaleco':z.g([(X-sw+4,39),(X-9,36),(X-7,48),(X-sw+3,48)],cx[1]);z.g([(X+sw-4,39),(X+9,36),(X+7,48),(X+sw-3,48)],cx[0])
    if x_=='bandolera':z.l((X-12,37),(X+8,48),cx[1],3)
    if x_=='banda':z.r(X-sw+1,43,2*sw-2,3,cx[0])
    if x_=='pajarita':z.g([(X-7,37),(X-7,43),(X,40)],cx[1]);z.g([(X+7,37),(X+7,43),(X,40)],cx[1]);z.r(X-1,39,3,3,cx[0])
    if x_=='tirantes':z.r(X-11,37,3,11,cx[1]);z.r(X+8,37,3,11,cx[0])
    if x_=='delantal':z.r(X-9,40,18,8,cx[1])
    if x_=='cadena':z.l((X-7,36),(X,42),cx[1]);z.l((X+7,36),(X,42),cx[1])
    # cara
    z.r(X-fw-1,y0+13,3,6,S[2]);z.r(X+fw-2,y0+13,3,6,S[1]);z.e(X-fw,y0+1,2*fw,28,S[2]);z.r(X-fw,y0+8,2*fw,12,S[2]);z.g([(X+3,y0+28),(X+fw-1,y0+21),(X+fw-1,y0+8),(X+fw-4,y0+8),(X+fw-4,y0+20)],S[1]);z.r(X-fw+2,y0+18,3,2,S[3]);z.r(X-1,y0+12,3,7,S[3]);z.r(X-2,y0+18,5,2,S[1]);z.r(X-1,y0+17,3,2,S[3])
    by=y0+23
    if B is not None:
        Q,bt=B
        if bt in('corta','llena'):
            n=0 if bt=='corta' else 2;z.g([(X-fw,y0+16),(X-fw+3,y0+18),(X-6,y0+20),(X+6,y0+20),(X+fw-3,y0+18),(X+fw,y0+16),(X+fw-1,y0+23),(X+5,y0+29+n),(X-5,y0+29+n),(X-fw+1,y0+23)],Q[2]);z.g([(X+2,y0+29+n),(X+fw-1,y0+23),(X+fw,y0+16),(X+fw-3,y0+20)],Q[1]);r=np.random.default_rng(4)
            for _ in range(46 if bt=='corta' else 26):
                a,b=int(r.integers(X-fw+1,X+fw-1)),int(r.integers(y0+18,y0+29));
                if z.im.getpixel((a,b))[:3]==tuple(int(v) for v in Q[2]):z.p(a,b,Q[3] if r.random()<.6 else Q[1])
            if bt=='corta':z.r(X-6,y0+20,12,2,Q[3]);
            else:z.r(X-6,y0+20,12,2,Q[1])
        elif bt=='sombra':m=(S[1].astype(int)+Q[2].astype(int))//2;z.g([(X-fw+1,y0+19),(X+fw-1,y0+19),(X+5,y0+29),(X-5,y0+29)],m);z.r(X-5,y0+20,10,2,(S[0].astype(int)+Q[1])//2)
        elif bt=='perilla':z.r(X-5,y0+20,10,2,Q[1]);z.r(X-5,y0+20,2,7,Q[1]);z.r(X+4,y0+20,2,7,Q[1]);z.g([(X-5,y0+25),(X+5,y0+25),(X,y0+31)],Q[1])
        elif bt=='bigote':z.g([(X-7,y0+22),(X-2,y0+19),(X+2,y0+19),(X+7,y0+22),(X+5,y0+23),(X-5,y0+23)],Q[2]);z.r(X-5,y0+22,10,1,Q[1])
    bo=(110,24,36)
    if ex==0:z.r(X-3,by,7,1,(136,52,48));z.p(X+4,by-1,(136,52,48))
    elif ex==1:z.e(X-4,by-1,8,5,bo);z.r(X-3,by-1,6,1,(250,246,240))
    else:z.g([(X-6,by-2),(X+6,by-2),(X+3,by+4),(X-3,by+4)],bo);z.r(X-5,by-2,10,2,(252,250,244));z.r(X-2,by+3,4,1,(216,90,96))
    ey=y0+12
    for sg in(-1,1): # cejas y ojos
        x=X+sg*6;q=P[0] if not al and tp!='calvo' else (OS[1] if tp!='panuelo' else BK[1])
        if tp in('cano','mono'):q=P[1]
        ce=-1 if ex==2 else 0
        for i in range(-3,4):z.r(x+i,ey-4+ce+((1 if i*sg<0 else 0) if ex==1 else(1 if i*sg>1 else 0)),1,2,q)
        if G in('redondas','cuadradas'):continue
        if k=='sombra':z.r(x-2,ey,4,3,(110,250,225));continue
        if ex==2:z.r(x-3,ey+1,6,1,O);z.p(x-3,ey+2,O);z.p(x+2,ey+2,O)
        else:z.r(x-3,ey-1,6,4,(250,250,252));z.r(x-3,ey-1,6,1,O);z.r(x-1,ey,3,3,(70,44,30) if s['t']!=3 or k in('joserra','nacho') else (60,110,130));z.r(x,ey,1,2,O);z.p(x-1,ey,(255,255,255))
    # pelo por delante
    if tp=='panuelo':
        Q=cx;z.d.pieslice((X-fw-3,y0-4,X+fw+2,y0+16),180,360,fill=tuple(int(v) for v in Q[1])+(255,));z.r(X-fw-3,y0+6,5,24,Q[1]);z.r(X+fw-2,y0+6,5,24,Q[0]);z.r(X-fw+2,y0+5,2*fw-4,2,Q[0]);z.g([(X-fw-3,y0+28),(X+fw+3,y0+28),(X+10,y0+36),(X-10,y0+36)],Q[1]);z.r(X-8,y0-2,8,3,Q[2]);[z.r(X+sg*6-3,ey-4,6,1,BK[1]) for sg in(-1,1)]
    elif tp in('gorra','gorro'):
        Q=cx;z.d.pieslice((X-fw-2,y0-5,X+fw+1,y0+14),180,360,fill=tuple(int(v) for v in Q[0])+(255,));z.r(X-fw-2,y0+3,2*fw+4,4,Q[1]);z.r(X-fw-3,y0+6,2*fw+6,3 if tp=='gorra' else 2,Q[1] if tp=='gorro' else Q[0]);z.r(X-6,y0-3,6,2,Q[1]);z.r(X-fw-1,y0+8,3,7,P[1]);z.r(X+fw-2,y0+8,3,7,P[1]);[z.r(X+sg*6-3,ey-4,6,2,P[0]) for sg in(-1,1)]
    elif tp=='calvo':z.r(X-fw-2,y0+9,4,8,P[1]);z.r(X+fw-2,y0+9,4,8,P[1]);z.r(X-6,y0+3,7,2,S[3]);z.r(X-7,y0+4,3,2,S[3])
    else:
        z.d.pieslice((X-fw-2,y0-4,X+fw+1,y0+20),180,360,fill=tuple(int(v) for v in P[2])+(255,));lin=y0+8
        z.g([(X-fw-2,lin),(X-fw+2,lin),(X-fw+1,lin+(12 if long else 6)),(X-fw-2,lin+(12 if long else 5))],P[1]);z.g([(X+fw+1,lin),(X+fw-3,lin),(X+fw-1,lin+(12 if long else 6)),(X+fw+1,lin+(12 if long else 5))],P[1])
        r=np.random.default_rng(len(k));c0=X-3 if tp in('largo','liso','ondas') else X+4
        for i in range(-fw,fw): # mechones
            d=abs(X+i-c0);h=int(max(0,min(5,d*.42)))+(int(r.integers(0,2)) if tp!='peinado' else 0);z.r(X+i,y0+4,1,4+(h if long or tp in('corto','coleta','cano') else 1),P[2 if (i//2)%3 else 1])
        for i in range(5):a=X-fw+3+i*4;z.l((a,y0-1+abs(i-2)),(a-2,y0+5),P[3])
        z.r(X-7,y0-3,8,2,P[3])
        if tp=='rizos':
            for i in range(9):z.e(X-fw-2+i*3,y0-5+int(abs(i-4)*1.1),5,5,P[2]);z.p(X-fw+i*3,y0-4+int(abs(i-4)*1.1),P[3])
        if tp=='mono':z.e(X-6,y0-9,12,9,P[2]);z.e(X-4,y0-8,6,4,P[3])
        if tp=='degradado':z.r(X-fw-1,lin,3,6,S[1]);z.r(X+fw-2,lin,3,6,S[1])
    if G=='redondas':
        for sg in(-1,1):x=X+sg*6;z.e(x-5,ey-4,10,9,(132,88,40));z.e(x-4,ey-3,8,7,(22,16,30));z.l((x-3,ey+1),(x,ey-2),(130,130,170))
        z.r(X-2,ey-2,4,1,(132,88,40))
    elif G=='cuadradas':z.r(X-12,ey-3,24,2,(14,12,18));z.r(X-12,ey-3,11,7,(14,12,18));z.r(X+1,ey-3,11,7,(14,12,18));z.r(X-11,ey-1,9,4,(34,32,46));z.r(X+2,ey-1,9,4,(34,32,46));z.l((X-9,ey+1),(X-6,ey-1),(130,140,176));z.l((X+4,ey+1),(X+7,ey-1),(130,140,176))
    elif G=='claras':
        for sg in(-1,1):
            x=X+sg*6;c=(196,214,234)
            for q in((x-5,ey-3,10,1),(x-5,ey+4,10,1),(x-5,ey-3,1,8),(x+4,ey-3,1,8)):z.r(*q,c)
        z.r(X-1,ey-1,2,1,(196,214,234))
    if x_=='cinta':z.r(X-fw-2,y0+4,2*fw+4,4,cx[1]);z.r(X-fw-2,y0+7,2*fw+4,1,cx[0]);z.r(X-fw-6,y0+6,5,3,cx[1]);z.r(X-fw-7,y0+9,3,6,cx[0])
    return contorno(z.a(),O)
if __name__=='__main__':
    import os,json;OUT=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/'
    for k in E:Image.fromarray(hoja(k)).save(f'{OUT}p_{k}.png')
    ks=list(E);R_=np.zeros((48*3,48*len(ks),4),np.uint8)
    for i,k in enumerate(ks):
        for e in range(3):R_[e*48:e*48+48,i*48:i*48+48]=retrato(k,e)
    Image.fromarray(R_).save(OUT+'caras.png');json.dump(ks,open(OUT+'caras.json','w'))
