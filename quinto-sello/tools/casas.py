"""Fachadas, azoteas, murallas y monumentos de Melilla, en piezas de 16 px."""
from arte import *
BL=R('b8b4c0 d4d0d4 ece8e4 fbf8f0 ffffff')
# paredes: rampa oscura->clara
PW=[R(s) for s in('a86a58 cc8a70 e8ac8c f4c8a8 fce0c8','b08a3c d0a850 ecc870 f8dc94 fff0bc','6c9080 88b09c a8ccb4 c4e0cc e0f2e4','7088a8 8ca8c8 acc4dc c8dcec e4f0f8','a87c8c c898a4 e0b8bc f0d0d0 fce8e4','a89c88 c4b8a0 dcd2bc ece4d2 f8f4e8','b0704c d09064 e8b080 f4cc9c fce4c0','90887c b0a898 ccc4b4 e0dacc f2eee4')]
PA=[R(s) for s in('2c2048 40305c 564474 6c5a8c 8674a4','1c2c50 2a4068 3a5680 506e98 6c8cb4','382048 4c305c 624474 7c5a8c 9a78a8','242444 363660 4a4a7a 626294 8080b0')]
VEN=R('1c2c44 2c4a68 4a7c9c 8cc0d4 d8f0f4');VEA=R('0c1028 141a3c 1e4a58 34a0a0 8cf4e0');MAD=R('4c2818 6c3c20 8c5430 ac7444 cc9864')
def ventana(z,x,y,w,h,V,M,luz=0,pers=None):
    z.r(x-1,y-1,w+2,h+2,M);z.r(x,y,w,h,V[1]);z.r(x,y,w,1,V[0]);z.r(x+w//2,y,1,h,M)
    if luz:z.r(x,y+1,w,h-1,R('ffd878')[0]);z.r(x+w//2,y,1,h,M)
    else:z.l((x+1,y+h-2),(x+w//2-1,y+2),V[2]);z.p(x+w-2,y+1,V[3])
    if pers is not None:
        for yy in range(y,y+h//2+1):z.r(x,yy,w,1,pers[2+(yy%2)])
def balcon(z,y,H,x=1,w=14):
    z.r(x-1,y,w+2,1,H[2]);z.r(x-1,y+6,w+2,2,BL[1]);z.r(x-1,y+7,w+2,1,BL[0])
    for i in range(x,x+w,2):z.r(i,y+1,1,5,H[1])
    z.p(x+w//2,y+3,H[3])
HI=R('1a2028 2c343c 485058 8a7038')
def fach(st,p,row,n,v,ei,ed,al=False,luz=0):
    """st estilo, p paleta, row 0 abajo, n filas, v variante, ei/ed borde izquierdo/derecho"""
    z=Pz(16,16);P=(PA[p%len(PA)] if al else PW[p%len(PW)]);V=VEA if al else VEN;B=BL if not al else R('4a4468 645e84 847ea4 a8a2c4 ccc8e0');M=MAD if not al else R('1c1230 2c1c44 40305c 584878 746494')
    z.r(0,0,16,16,P[2]);top=row==n-1
    if st in('F','S'): # sillares de fortaleza
        t=adoquin(REAL['ado'] if not al else ALTE['ado'],3);z.im=Image.fromarray(np.dstack([sillar(al)[(row%2)*16:(row%2)*16+16,(v%2)*16:(v%2)*16+16],np.full((16,16),255,np.uint8)]));z.d=ImageDraw.Draw(z.im);S=REAL['ado'] if not al else ALTE['ado']
        if st=='F' and row==1 and v%4==1:z.r(6,4,4,9,S[0]//2);z.r(7,3,2,11,S[0]//2);z.r(5,13,6,1,S[4])
        if row==0:z.r(0,14,16,2,S[0]);z.r(0,13,16,1,S[1])
        if top:z.r(0,0,16,2,S[4]);z.r(0,2,16,1,S[0])
    elif st=='M': # modernista: guirnaldas blancas, molduras y balcon
        if row==0:
            z.r(0,0,16,2,B[3]);z.r(0,2,16,1,B[0]);z.r(0,13,16,3,B[1]);z.r(0,13,16,1,B[2]);
            if v%3==0:puerta(z,4,3,8,12,M,B,al)
            elif v%3==1:tienda(z,v,V,M,B,al,p)
            else:ventana(z,4,4,8,8,V,B[3],luz);z.r(3,12,10,1,B[1])
        else:
            if top:z.r(0,0,16,1,B[4]);z.r(0,1,16,2,B[3]);z.r(0,3,16,1,B[0]);[z.p(i,2,B[0]) for i in range(1,16,3)]
            y=5 if top else 2;ventana(z,5,y+1,6,9 if not top else 8,V,B[3],luz and v%2,None if v%4 else M);z.r(4,y-1,8,1,B[4]);z.p(3,y,B[3]);z.p(12,y,B[3]);z.r(7,y-2 if not top else y-1,2,1,B[4]);z.p(2,y+2,B[2]);z.p(13,y+2,B[2]);z.p(2,y+4,B[3]);z.p(13,y+4,B[3])
            if v%2==0:balcon(z,y+6 if not top else 9,HI)
            else:z.r(4,15 if top else 13,8,1,B[1])
    elif st=='R': # casa baja con zocalo de color
        zc=(R('a84c3c c46450'),R('2c7090 4090b0'),R('3c8058 549c70'),R('b8842c d0a048'))[p%4] if not al else R('1c4858 2c6474')
        if row==0:
            z.r(0,10,16,6,zc[1]);z.r(0,10,16,1,zc[0]);z.r(0,15,16,1,zc[0])
            if v%3==0:puerta(z,4,1,8,14,M,B,al)
            elif v%3==1:ventana(z,4,2,8,6,V,B[3],luz);[z.r(i,2,1,6,HI[1]) for i in range(5,12,2)]
            else:z.r(3,4,3,2,P[1])
        else:
            if top:z.r(0,0,16,2,P[4]);z.r(0,2,16,1,P[1])
            if v%3!=2:ventana(z,5,5,6,7,V,B[3],luz,zc.repeat(2,0) if v%2 else None);z.r(4,13,8,1,P[1]);z.r(4,14,1,1,R('c04838')[0]) if v%5==0 else None
            else:z.r(0,14,16,1,P[1])
    elif st=='P': # bloque de pisos con toldos
        z.r(0,15,16,1,P[1])
        if row==0:
            z.r(0,0,16,1,P[0])
            if v%3==1:puerta(z,3,2,10,13,M,B,al)
            else:tienda(z,v+p,V,M,B,al,p)
        else:
            if top:z.r(0,0,16,2,P[4]);z.r(0,2,16,1,P[1])
            tc=(R('3c8c5c 58ac74'),R('d07830 e89848'),R('3868a8 5088c8'))[p%3] if not al else R('2c5c70 3c7c88')
            z.r(1,4,14,8,V[0]);z.r(2,5,12,6,V[1]);z.l((3,10),(7,5),V[2]);z.r(8,4,1,8,B[2])
            if v%2==0:[z.r(1,4+i,14,1,tc[i%2]) for i in range(4)];z.r(0,8,16,1,tc[0])
            z.r(0,11,16,4,P[3]);z.r(0,11,16,1,B[3]);z.r(0,14,16,1,P[0])
            if v%4==1:z.r(11,12,4,3,B[0]);z.r(12,13,2,1,B[2])
    elif st=='I': # nave de puerto
        for x in range(0,16,4):z.r(x,0,1,16,P[1]);z.r(x+1,0,1,16,P[3])
        if row==0:
            z.r(0,14,16,2,P[0])
            if v%3==0:
                z.r(1,2,14,14,HI[1]);[z.r(2,y,12,1,HI[2]) for y in range(3,15,2)]
        elif top:z.r(0,0,16,2,P[4]);z.r(0,2,16,1,P[0])
        if row==1 and v%2:ventana(z,3,6,10,4,V,HI[1],luz)
    elif st=='V': # casa encalada de la ciudad vieja
        Q=BL if not al else B;z.r(0,0,16,16,Q[2]);S=REAL['ado'] if not al else ALTE['ado']
        if row==0:
            z.r(0,12,16,4,S[2]);z.r(0,12,16,1,S[3]);[z.r(i,12,1,4,S[1]) for i in(4,11)];z.r(0,15,16,1,S[0])
            if v%3==0:z.r(3,1,10,14,S[1]);z.r(4,0,8,1,S[3]);puerta(z,4,2,8,13,M,S[3:],al)
            elif v%3==1:ventana(z,5,3,6,6,V,M[2],luz)
        else:
            if top:z.r(0,0,16,2,R('b85c3c')[0] if not al else B[0]);[z.r(i,1,2,2,R('d47c54')[0] if not al else B[1]) for i in range(0,16,4)];z.r(0,3,16,1,Q[0])
            if v%3!=2:ventana(z,5,6,6,7,V,M[2],luz);[z.r(i,6,1,7,HI[1]) for i in range(6,11,2)] if v%2 else None;z.r(4,14,8,1,S[2])
    D=np.array([30,16,50])
    if ei:z.r(0,0,1,16,P[4] if st not in('F','S') else REAL['ado'][4])
    if ed:
        a=z.a();a[:,14:,:3]=(a[:,14:,:3]*.72+D*.28).astype(np.uint8);z.im=Image.fromarray(a)
    a=z.a();a[...,3]=255;return a
def puerta(z,x,y,w,h,M,B,al):
    z.r(x-1,y-1,w+2,h+1,B[2] if len(B)>2 else B[0]);z.r(x,y,w,h,M[1]);z.r(x+1,y+1,w-2,h-1,M[2]);z.r(x+w//2,y,1,h,M[0]);z.r(x+1,y+1,w//2-1,3,M[3]);z.r(x+w//2+1,y+1,w-w//2-2,3,M[3]);z.p(x+w//2+1,y+h//2+1,R('ffd860')[0]);z.r(x-1,y+h-1,w+2,1,R('8a8070')[0])
def tienda(z,v,V,M,B,al,p):
    t=(R('c83c3c f4ece0'),R('2c78a8 f4ece0'),R('2c8c5c f8e8a0'),R('d88828 fff0d0'))[(v+p)%4] if not al else R('2c6478 1c3c58')
    z.r(1,6,14,9,V[0]);z.r(2,7,12,7,V[1]);z.l((3,13),(8,7),V[2]);z.l((4,13),(9,7),V[2]);z.r(9,7,1,8,M[1])
    for i in range(0,16):z.r(i,1,1,5 if (i//2)%2 else 6,t[(i//2)%2])
    z.r(0,1,16,1,t[0]);z.r(0,0,16,1,B[1])
_S={}
def sillar(al):
    if al not in _S:
        P=(ALTE if al else REAL)['ado'];im=np.zeros((32,32,3),np.uint8);r=np.random.default_rng(5)
        for j in range(4):
            for i in range(-1,3):
                x=i*16+(8 if j%2 else 0);c=int(r.choice([2,2,3]))
                for yy in range(8):
                    for xx in range(16):
                        k=1 if yy==7 or xx==15 else(min(4,c+1) if yy==0 or xx==0 else c);im[(j*8+yy)%32,(x+xx)%32]=P[k]
        for _ in range(26):x,y=r.integers(0,32,2);im[y,x]=P[1]
        _S[al]=im
    return _S[al]
AZ=[R(s) for s in('a85c40 bc6c4c cc8060 e0a080','98948c aca89e c0bcb0 dcd8cc','8c9ca4 a0b0b4 b8c6c8 d8e4e4','b89c70 ccb084 dcc498 f0dcb4')];AA=[R(s) for s in('30244c 40325e 524270 6c5a8c','242c50 323c64 424e7a 5a6a98')]
def azotea(k,x,y,N,S,E,O,al,deco,muro): # N,S,E,O: hay borde; muro: rampa de la pared
    P=(AA[k%2] if al else AZ[k%4]);z=Pz(16,16);z.r(0,0,16,16,P[1])
    if k%4==0:
        for j in range(0,16,4):z.r(0,j,16,1,P[0]);[z.r((i*8+(4 if j%8 else 0))%16,j,1,4,P[0]) for i in range(2)]
        z.r(1,1,3,1,P[2])
    elif k%4==1:[z.p(int(a),int(b),P[2]) for a,b in np.random.default_rng(x%2+y%2*2).integers(0,16,(7,2))]
    elif k%4==2:
        for i in range(0,16,8):z.r(i,0,1,16,P[0]);z.r(0,i,16,1,P[0]);z.r(i+1,0,1,16,P[2])
    else:[z.r(0,j,16,1,P[0]) for j in(7,15)];z.r(7,0,1,8,P[0]);z.r(15,8,1,8,P[0])
    m=muro
    if deco==1:z.r(4,5,8,8,P[0]);z.e(4,2,9,5,BL[2] if not al else P[3]);z.r(4,4,9,6,BL[1] if not al else P[2]);z.r(10,4,3,6,BL[0] if not al else P[1]) # aljibe
    if deco==2:z.r(0,4,16,1,BL[0]);[z.r(x0,5,4,6,c) for x0,c in((1,R('e05848')[0]),(6,R('f0f0f4')[0]),(11,R('4c88c8')[0]))] # ropa tendida
    if deco==3:z.r(8,3,1,10,HI[1]);z.r(4,4,9,1,HI[2]);z.r(5,6,7,1,HI[2]);z.r(6,13,5,1,P[0]) # antena
    if deco==4:z.r(4,4,9,8,BL[1]);z.r(4,11,9,2,BL[0]);z.e(6,5,5,5,HI[1]);z.e(7,6,3,3,HI[2]) # aire
    if N:z.r(0,0,16,3,m[4]);z.r(0,3,16,1,m[1]);z.r(0,4,16,2,P[0])
    if O:z.r(0,0,3,16,m[4]);z.r(3,3 if N else 0,1,16,m[1]);z.r(4,4 if N else 0,2,16,P[0])
    if E:z.r(13,0,3,16,m[3]);z.r(12,3 if N else 0,1,16,P[2]);z.r(15,0,1,16,m[1])
    if S:z.r(0,12,16,1,P[2]);z.r(0,13,16,3,m[3]);z.r(0,13,16,1,m[4])
    a=z.a();a[...,3]=255;return a
# ------------------------------------------------------------------ monumentos (imagenes grandes RGBA)
def merlones(z,x,w,y,S):
    for i in range(x,x+w,8):z.r(i,y,5,5,S[3]);z.r(i,y,5,1,S[4]);z.r(i+4,y,1,5,S[1])
def muro(z,x,y,w,h,al,):
    s=sillar(al);a=np.dstack([np.tile(s,(h//32+1,w//32+1,1))[:h,:w],np.full((h,w),255,np.uint8)]);z.im.paste(Image.fromarray(a),(x,y));z.d=ImageDraw.Draw(z.im)
def faro(al=0):
    z=Pz(48,112);S=(ALTE if al else REAL)['ado'];B=BL if not al else R('4a4468 645e84 847ea4 a8a2c4 ccc8e0');muro(z,6,84,36,28,al);merlones(z,6,36,79,S);z.r(18,94,12,18,MAD[1]);z.r(19,95,10,17,MAD[2]);z.r(24,95,1,17,MAD[0])
    for y in range(30,84):
        w=9+(y-30)*4//54
        for x in range(-w,w):q=(x+w)/(2*w);z.p(24+x,y,B[4 if q<.25 else 3 if q<.55 else 2 if q<.8 else 1])
        if (y-30)%18<7:
            for x in range(-w,w):q=(x+w)/(2*w);z.p(24+x,y,(R('e85848 c83c38 a02c34') if not al else R('5a4c9c 44388c 2c2468'))[0 if q<.3 else 1 if q<.75 else 2])
    z.r(12,26,24,4,B[1]);z.r(12,26,24,1,B[4]);[z.r(i,20,1,6,HI[1]) for i in range(12,36,3)];z.r(12,20,24,1,HI[2]);L=R('fff8d0 ffe070') if not al else R('d0fff0 60e8d0');z.r(17,10,14,16,HI[1]);z.r(18,11,12,14,L[1]);z.r(20,12,4,12,L[0]);z.r(24,10,1,16,HI[1]);z.g([(15,10),(32,10),(27,3),(20,3)],(R('a02c34') if not al else R('2c2468'))[0]);z.r(23,0,2,4,HI[1]);return contorno(z.a(),(24,14,40))
def ayto(al=0): # Palacio de la Asamblea: dos torres y curva
    P=PW[1] if not al else PA[0];B=BL if not al else R('4a4468 645e84 847ea4 a8a2c4 ccc8e0');V=VEN if not al else VEA;z=Pz(176,112)
    z.r(8,40,160,72,P[2]);z.r(8,36,160,5,B[3]);z.r(8,41,160,1,B[0]);z.r(8,64,160,2,B[3]);z.r(8,86,160,2,B[3]);z.r(8,106,160,6,B[1])
    for x in range(14,164,14):
        if 72<=x+4<=104:continue
        ventana(z,x+2,46,7,13,V,B[3]);z.r(x+1,43,9,2,B[4]);ventana(z,x+2,69,7,13,V,B[3]);z.r(x+1,66,9,2,B[4]);ventana(z,x+1,91,9,12,V,B[3])
    for x in(30,122): # torres
        z.r(x,10,24,102,P[3]);z.r(x+20,10,4,102,P[1]);z.r(x-1,8,26,4,B[3]);z.r(x-1,12,26,1,B[0]);z.g([(x,8),(x+24,8),(x+18,1),(x+6,1)],R('8c5c3c')[0] if not al else P[0]);ventana(z,x+8,16,8,14,V,B[4]);z.r(x-1,34,26,3,B[3]);ventana(z,x+8,42,8,16,V,B[4]);ventana(z,x+8,69,8,13,V,B[4]);ventana(z,x+8,91,8,14,V,B[4])
    z.r(66,28,44,84,P[3]);z.g([(64,28),(112,28),(104,20),(72,20)],B[3]);z.r(64,28,48,3,B[4]);z.e(80,31,16,16,B[4]);z.e(82,33,12,12,V[4]);z.r(88,35,1,5,HI[0]);z.r(88,39,4,1,HI[0])
    for x in(70,84,98):z.r(x,88,9,24,B[4]);z.r(x+1,90,7,22,MAD[1]);z.r(x+4,90,1,22,MAD[0]);ventana(z,x+1,54,7,24,V,B[4])
    balcon(z,79,HI,67,42);z.r(88,8,1,12,HI[1]);z.r(89,8,12,2,R('c83c38')[0]);z.r(89,10,12,3,R('f0c040')[0]);z.r(89,13,12,2,R('c83c38')[0])
    if al:z.l((60,60),(76,111),(16,8,40));z.l((61,60),(50,100),(16,8,40));z.r(86,30,5,20,(96,240,216))
    return contorno(z.a(),(24,14,40))
def templo(al=0): # iglesia del centro, dos agujas (diseno propio)
    P=PW[5] if not al else PA[3];B=BL if not al else R('4a4468 645e84 847ea4 a8a2c4 ccc8e0');z=Pz(80,112);z.r(8,44,64,68,P[2]);z.r(8,44,64,2,B[4])
    for x in(6,56):z.r(x,28,18,84,P[3]);z.r(x+15,28,3,84,P[1]);z.g([(x,28),(x+18,28),(x+9,6)],R('6c4c74')[0] if not al else P[0]);z.g([(x,28),(x+9,28),(x+9,6)],R('8c6c94')[0] if not al else P[1]);z.r(x+6,34,6,12,VEN[0]);z.r(x+5,33,8,1,B[4]);z.r(x+6,60,6,14,VEN[1])
    z.e(30,50,20,20,B[4]);z.e(32,52,16,16,(R('c04858') if not al else R('40c8b8'))[0]);z.e(36,56,8,8,R('f0c858')[0]);z.g([(28,84),(40,74),(52,84)],B[3]);z.r(30,84,20,28,MAD[1]);z.r(39,84,2,28,MAD[0]);z.r(8,108,64,4,P[0]);return contorno(z.a(),(24,14,40))
def plaza_toros(al=0):
    P=PW[1] if not al else PA[2];B=BL if not al else R('4a4468 645e84 847ea4 a8a2c4 ccc8e0');z=Pz(144,128);z.e(2,2,140,96,P[1]);z.e(6,4,132,88,P[3]);z.e(18,12,108,70,R('b87048')[0] if not al else P[1]);z.e(26,18,92,58,(REAL if not al else ALTE)['are'][2]);z.e(50,34,44,26,(REAL if not al else ALTE)['are'][3]);z.r(2,50,140,1,P[1])
    for x in range(2,142):
        h=int(48*np.sqrt(max(0,1-((x-72)/70)**2)));z.r(x,50+h,1,28,P[2 if x<100 else 1]);z.r(x,50+h,1,2,B[3]);z.r(x,50+h+26,1,2,P[0])
        if x%12 in(4,5,6,7,8):z.r(x,50+h+10,1,14,MAD[0] if x%12 not in(4,8) else B[3])
    z.r(60,86,24,42,P[3]);z.r(58,82,28,5,B[3]);z.r(66,98,12,30,MAD[1]);z.r(71,98,2,30,MAD[0]);z.r(64,90,16,4,R('c83c38')[0]);return contorno(z.a(),(24,14,40))
def kiosco(al=0):
    z=Pz(48,56);C=R('28604c 3c8464 58a884 88ccac') if not al else R('242050 383070 54489c 7c70c8');B=BL if not al else R('4a4468 645e84 847ea4 a8a2c4 ccc8e0');z.r(4,46,40,10,B[1]);z.r(4,46,40,2,B[3]);z.r(4,54,40,2,B[0])
    for x in(6,16,30,40):z.r(x,24,2,22,B[3]);z.r(x+1,24,1,22,B[0])
    [z.r(i,40,1,6,HI[2]) for i in range(8,42,2)];z.r(6,40,36,1,HI[3]);z.g([(1,24),(46,24),(32,10),(15,10)],C[1]);z.g([(1,24),(15,10),(20,10),(12,24)],C[3]);z.g([(28,10),(32,10),(46,24),(36,24)],C[0]);z.r(0,24,48,2,B[3]);z.g([(18,10),(29,10),(24,2)],C[2]);z.r(23,0,2,3,R('ffd860')[0]);return contorno(z.a(),(24,14,40))
def carrillo(al=0): # quiosco de chucherias
    z=Pz(40,44);C=R('b82c3c e04c50 f4f0e4') if not al else R('28245c 40388c 80e8d8');z.r(4,16,32,28,C[1]);z.r(30,16,6,28,C[0]);z.r(4,28,32,2,C[2]);z.r(8,18,20,10,VEN[0]);z.r(9,19,18,8,R('ffe8a0')[0] if not al else VEA[2])
    for i,c in enumerate(('e84848','48b858','f0c030','5080e0','e070b0')):z.r(10+i*3,23,2,4,hx(c));z.p(10+i*3,22,hx('ffffff'))
    for i in range(0,40):z.r(i,8,1,8 if (i//4)%2 else 9,C[2] if (i//4)%2 else C[1])
    z.r(2,4,36,4,C[0]);z.r(2,4,36,1,C[2]);z.r(6,32,10,9,C[2]);z.r(8,34,6,2,C[0]);return contorno(z.a(),(24,14,40))
def fuente(al=0):
    z=Pz(64,56);S=BL if not al else R('4a4468 645e84 847ea4 a8a2c4 ccc8e0');A=R('2c7cb8 58b0dc a8e4f4 ffffff') if not al else R('1c5c78 2c9ca4 80f0e0 e0fff8');z.e(2,22,60,34,S[0]);z.e(2,18,60,34,S[3]);z.e(6,21,52,27,A[0]);z.e(10,23,44,20,A[1]);z.r(29,14,6,24,S[2]);z.r(34,14,1,24,S[0]);z.e(18,10,28,12,S[1]);z.e(18,8,28,11,S[3]);z.e(21,9,22,7,A[1])
    for x in(20,43):z.r(x,14,1,16,A[2]);z.r(x+1,17,1,14,A[3])
    z.r(31,2,2,8,A[3]);z.r(29,4,1,6,A[2]);z.r(34,4,1,6,A[2]);return contorno(z.a(),(24,14,40))
def portico(al=0): # puerta de muralla
    z=Pz(64,64);S=(ALTE if al else REAL)['ado'];muro(z,0,8,64,56,al);merlones(z,0,64,3,S);z.r(0,8,64,1,S[4]);z.r(16,28,32,36,S[1]);z.e(16,14,32,30,S[1]);z.e(19,17,26,28,(18,10,30));z.r(19,30,26,34,(18,10,30));z.r(14,26,4,2,S[4]);z.r(46,26,4,2,S[4]);z.r(28,6,8,12,S[3]);z.r(30,8,4,6,R('c83c38 40c8b8')[1 if al else 0]);return contorno(z.a(),(24,14,40))
def boca(al=0): # bajada subterranea
    z=Pz(32,32);S=(ALTE if al else REAL)['ado'];z.r(0,0,32,32,S[1]);z.r(1,1,30,30,S[3]);z.r(1,1,30,2,S[4]);z.r(4,4,24,28,(18,10,30))
    for i in range(5):z.r(5,9+i*5,22,3,S[min(4,i)]);z.r(5,12+i*5,22,2,S[0])
    return z.a()
def barco(al=0):
    z=Pz(144,88);C=R('5c2c2c 8c3c34 b85444 d87c58') if not al else R('241c3c 382c50 50406c 6c5a88');M=MAD if not al else R('1c1230 2c1c44 40305c 584878 746494');z.g([(4,44),(140,36),(126,80),(18,84)],C[1]);z.g([(4,44),(140,36),(138,44),(8,52)],C[3]);z.g([(18,84),(126,80),(128,72),(14,76)],C[0]);z.g([(12,40),(134,32),(140,37),(4,45)],M[3])
    for i in range(14,132,8):z.l((i,41-(i-12)//15),(i-2,44-(i-12)//15),M[1])
    z.r(40,16,44,24,BL[1] if not al else C[2]);z.r(40,14,44,3,BL[3] if not al else C[3]);[z.r(x,22,7,7,VEN[1]) for x in(44,54,64,74)];z.r(92,2,14,34,C[2]);z.r(92,2,14,5,HI[1]);z.r(94,8,3,28,C[3]);z.l((120,34),(116,0),M[1],2);[z.e(x,56,7,7,HI[1]) for x in range(24,120,18)];z.g([(58,60),(76,56),(80,74),(60,78)],(18,10,30));return contorno(z.a(),(24,14,40))
def bus(al=0):
    z=Pz(72,48);C=R('1c5c9c 2c80c4 f4f4f0 d0d4d8');z.r(2,8,68,32,C[2]);z.r(2,28,68,8,C[1]);z.r(2,35,68,5,C[0]);z.r(2,8,68,3,C[3]);z.r(5,13,56,12,VEN[0])
    for x in range(6,60,11):z.r(x,14,9,10,VEN[2]);z.l((x+1,22),(x+6,15),VEN[3])
    z.r(62,13,7,16,VEN[2]);z.r(30,13,9,26,VEN[1]);z.r(34,13,1,26,C[3]);[(z.e(x,34,12,12,HI[0]),z.e(x+3,37,6,6,HI[2])) for x in(9,50)];z.r(66,30,3,4,R('ffe070')[0]);z.r(44,29,3,1,C[2]);[z.r(x,30,1,4,C[2]) for x in(44,48,50,54,56)];return contorno(z.a(),(24,14,40))
def parada():
    z=Pz(48,40);z.r(4,4,40,3,R('2c80c4')[0]);z.r(4,4,40,1,R('8cc8f0')[0]);z.r(5,7,2,31,HI[1]);z.r(41,7,2,31,HI[1]);z.r(8,8,32,20,(140,192,212));z.l((12,26),(24,9),(216,240,244));z.r(10,28,28,3,MAD[3]);z.r(12,31,2,6,HI[1]);z.r(34,31,2,6,HI[1]);return contorno(z.a(),(24,14,40))
def obra():
    z=Pz(32,24)
    for i in range(32):z.r(i,6,1,6,R('f0f0e8 e04830')[((i+0)//5)%2]);z.r(i,14,1,4,R('f0f0e8 e04830')[((i+2)//5)%2])
    z.r(3,4,2,19,HI[2]);z.r(27,4,2,19,HI[2]);z.e(2,0,5,5,R('ffc830')[0]);z.e(26,0,5,5,R('ffc830')[0]);return contorno(z.a(),(24,14,40))
def coche(k,al=0):
    C=[R('a82c30 d04840 ec7c68'),R('24548c 3878b8 70a8dc'),R('b0b0b8 d4d4d8 f4f4f4'),R('c09020 e0b438 f8dc78'),R('2c3038 484c58 70747c')][k%5];z=Pz(32,24)
    z.r(2,9,28,10,C[1]);z.r(2,17,28,3,C[0]);z.r(7,2,17,8,C[1]);z.r(7,2,17,1,C[2]);z.r(9,4,6,5,VEN[2]);z.r(16,4,6,5,VEN[2]);z.p(10,7,VEN[4]);z.r(2,9,28,1,C[2]);z.e(5,15,7,7,HI[0]);z.e(20,15,7,7,HI[0]);z.r(7,17,3,3,HI[2]);z.r(22,17,3,3,HI[2]);z.r(28,11,2,3,R('ffe898')[0]);z.r(2,11,1,3,R('e83030')[0]);return contorno(z.a(),(24,14,40))
def banco():
    z=Pz(32,16);z.r(3,4,26,3,MAD[3]);z.r(3,8,26,3,MAD[2]);z.r(3,4,26,1,MAD[4]);z.r(5,11,2,4,HI[1]);z.r(25,11,2,4,HI[1]);return contorno(z.a(),(24,14,40))
def sombrilla(k=0):
    z=Pz(32,32);C=[R('e04848 f8f0e0'),R('2c80c4 f8f0e0'),R('f0b030 f8f0e0')][k%3]
    for i in range(8):an=i*np.pi/4;z.d.pieslice((3,1,28,24),i*45,i*45+45,fill=tuple(C[i%2])+(255,))
    z.r(15,12,2,18,HI[2]);z.e(13,10,5,4,C[0]);return contorno(z.a(),(24,14,40))
def barca(k=0):
    z=Pz(40,24);C=[R('2c6ca4 4890cc'),R('b83c3c d86450'),R('38885c 58ac78')][k%3];z.g([(2,8),(38,8),(32,20),(8,20)],C[0]);z.g([(2,8),(38,8),(36,12),(4,12)],BL[3]);z.g([(6,9),(34,9),(32,11),(8,11)],MAD[1]);z.r(12,9,2,3,MAD[3]);z.r(24,9,2,3,MAD[3]);z.r(8,16,24,1,C[1]);return contorno(z.a(),(24,14,40))
