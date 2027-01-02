"""Version 4: el Ensanche casa por casa. Cada edificio modernista lleva una ficha compuesta a mano (colores, balcones, pilastras,
miradores, cenefa y remate) sacada de fotos de Melilla; las casas vecinas nunca repiten ni modelo ni color.
  reparte(S) pone b['fa']; fachada(...) levanta una cara. Lo llaman ciudad3.py y casas3.py"""
import numpy as np,json,os
import casas3 as cs
from casas3 import Marco,T,hsh
A_=os.path.dirname(os.path.abspath(__file__))
# modelo: p persiana (0 verde 1 madera 2 clara 3 azul), l dintel (0 cornisa 1 fronton 2 cabeza 3 escalonado), bal por planta (i balcon suelto, h hierro corrido, c balaustrada corrida, n ventana)
# pil pilastras (0 no 1 lisas 2 con capitel 3 dobles), mir mirador ('' c centro e puntas x salteado), fri cenefa (0 guirnalda 1 greca 2 azulejo 3 medallones, None), rem remate, esq esquina
M=dict(
 metropol=dict(c='f0e6cc',b='f8f4e8',p=0,l=2,bal='iiii',pil=2,mir='c',fri=0,rem='pin',esq='tor'),
 melul=dict(c='ecd28c',b='f6f6f0',p=0,l=1,bal='cin',pil=1,mir='e',fri=3,rem='cur',esq='tor'),
 telegrama=dict(c='dcb090',b='ecd4bc',p=2,l=0,bal='cn',pil=3,mir='',fri=0,rem='bal',esq='mir'),
 reconq=dict(solo=1,c='e0b048',b='b8582c',p=2,l=1,bal='cii',pil=2,mir='x',fri=0,rem='pin',esq='tor'),
 martinez=dict(c='cfa468',b='e4c48c',p=0,l=0,bal='cii',pil=2,mir='c',fri=3,rem='peto',esq='pla'),
 mapfre=dict(solo=1,c='8c3c38',b='f4ece0',p=1,l=3,bal='cii',pil=3,mir='',fri=1,rem='alm',esq='tor'),
 yuan=dict(c='f0a890',b='fbeee4',p=0,l=2,bal='hi',pil=2,mir='',fri=0,rem='con',esq='mir'),
 factory=dict(c='f8f4ea',b='d8a038',p=1,l=0,bal='ii',pil=1,mir='',fri=4,rem='cor',esq='pla'),
 deco=dict(c='f4f0ea',b='9c3c40',p=2,l=3,bal='nnn',pil=0,mir='e',fri=None,rem='esc',esq='mir'),
 chacel=dict(c='f0c8b0',b='fbf2e8',p=1,l=3,bal='cin',pil=1,mir='e',fri=1,rem='esc',esq='mir'),
 azulon=dict(c='a8c8d8',b='fafaf4',p=2,l=1,bal='iih',pil=1,mir='c',fri=2,rem='bal',esq='tor'),
 menta=dict(c='b4d4b8',b='fbf8ec',p=1,l=2,bal='hii',pil=2,mir='',fri=0,rem='con',esq='mir'),
 moro=dict(c='f6ecd4',b='c87c48',p=0,l=1,bal='cii',pil=1,mir='',fri=2,rem='mor',esq='pla',arc=1),
 rosa=dict(c='e8909c',b='fcf0ec',p=2,l=1,bal='iii',pil=3,mir='c',fri=3,rem='cur',esq='mir'),
 teja=dict(c='d07c50',b='f8e8d0',p=0,l=0,bal='hih',pil=1,mir='x',fri=4,rem='bal',esq='tor'),
 perla=dict(c='d4d0d4',b='fafafa',p=3,l=2,bal='cii',pil=2,mir='c',fri=0,rem='pin',esq='tor'),
 canario=dict(c='f4d468',b='fcf8ec',p=3,l=0,bal='iii',pil=0,mir='e',fri=2,rem='cor',esq='mir'),
 violeta=dict(c='c8b4c0',b='f8f4f8',p=2,l=3,bal='hnh',pil=3,mir='',fri=1,rem='esc',esq='pla'),
 arena=dict(c='dcc49c',b='8c6444',p=1,l=0,bal='iih',pil=1,mir='x',fri=4,rem='cor',esq='mir'),
 wahnon=dict(c='cc8858',b='fbf4e6',p=1,l=1,bal='iii',pil=0,mir='c',fri=0,rem='cor',esq='mir',lad=1), # ladrillo visto y mirador blanco
 balaca=dict(c='ccb890',b='f0e6cc',p=1,l=0,bal='sss',pil=1,mir='e',fri=3,rem='bal',esq='mir'),
 alcalde=dict(c='f0d4c0',b='fbf2e6',p=0,l=1,bal='iii',pil=0,mir='c',mc='2c8c64',fri=0,rem='bal',esq='mir'), # mirador verde de madera
 lazaro=dict(solo=1,c='a8a47c',b='f6f0e2',p=1,l=2,bal='ccc',pil=2,mir='',fri=0,rem='tor2',esq='pla',arc=1), # azulejo verde oliva y dos remates
 seoane=dict(solo=1,c='cc5468',b='fbf4f0',p=1,l=3,t='aero',mir='',esq='cur'),raya=dict(c='ecd6b8',b='fbf4e4',p=1,l=3,t='aero',mir='',esq='cur'),brisa=dict(c='b8d0c8',b='fbfaf2',p=2,l=3,t='aero',mir='',esq='cur'),
 verdon=dict(c='6c9c84',b='f4f0dc',p=2,l=1,bal='cih',pil=2,mir='c',fri=3,rem='bal',esq='tor'))
# las casas del barrio del Real y alrededores: bajas, de mucho color y con el remate mas alto que la pared
B=dict(real1=dict(c='e8a050',b='fbf0dc',p=0,l=1,bal='i',pil=1,mir='',fri=0,rem='cur',esq='pla'),real2=dict(c='8cb8cc',b='fafaf4',p=2,l=0,bal='h',pil=1,mir='',fri=2,rem='bal',esq='pla'),real3=dict(c='f4e8c8',b='b85c38',p=1,l=3,bal='n',pil=0,mir='',fri=1,rem='esc',esq='pla'),
 real4=dict(c='d87c74',b='fcf0e8',p=2,l=2,bal='i',pil=2,mir='',fri=3,rem='con',esq='pla'),real5=dict(c='a8c490',b='fbf8ec',p=1,l=0,bal='i',pil=1,mir='',fri=4,rem='cor',esq='pla'),real6=dict(c='f0d474',b='fcf8ec',p=3,l=1,bal='h',pil=3,mir='',fri=2,rem='mor',esq='pla'),
 real7=dict(c='f4f0e8',b='3c7ca0',p=3,l=0,bal='i',pil=1,mir='',fri=2,rem='cur',esq='pla'),real8=dict(c='c89cb0',b='fbf4f4',p=2,l=2,bal='n',pil=1,mir='',fri=0,rem='bal',esq='pla'))
# las que tienen nombre y foto: modelo y lo que las distingue
N={'Plaza de Toros':('moro',dict(c='f8ecd4',b='c0643c')),'Mezquita del Buen Acuerdo':('moro',dict(c='f8f8f0',b='4c8c6c')),'Casa de David J. Melul':('melul',{}),'Casa de Félix Saénz':('metropol',dict(c='f2ead6')),'Edificio Metropol':('metropol',dict(c='f0e0b0')),'Redacción de El Telegrama del Rif':('telegrama',{}),'Grandes Almacenes La Reconquista':('reconq',{}),'Casa de Vicente Martínez':('martinez',{}),
 'Casa de Lázaro Torres':('lazaro',{}),'Casa Carcaño':('factory',{}),'Edificio Chacel':('chacel',{}),'Casa de Josefa Botella Segarra':('factory',dict(c='f4e4a8',b='fbf4e0',p=1)),'Casa de José Guardiola':('mapfre',{}),'Casa de Manuel Buxedas Aupi':('chacel',dict(c='f4d0bc',mir='c',rem='cur')),
 'Casa de Rafael Rico Albert':('teja',{}),'Casa de los Cristales':('azulon',dict(c='ecd8a8',b='fbf6e8',p=0,mir='x')),'Casa de la viuda de Antonio Ibancos':('verdon',{}),'Casa de Enrique Nieto':('melul',dict(c='e8c890',b='f8f0e0',mir='c',rem='pin')),'Casa de José García Álvaro':('perla',{}),
 'Casa de Antonio Baena Gómez':('rosa',{}),'Casa de Antonio Iraola de Goicochea':('menta',{}),'Casa de José Morely':('metropol',dict(c='e0c8a8',p=1)),'Hotel Reina Victoria':('violeta',dict(c='d8c8d8')),'Hotel Cervantes':('seoane',{}),'Casa de Luis Raya':('raya',{}),'Hotel Nacional':('balaca',{}),
 'Casa de Joaquín Burillo':('moro',{}),'Casa de Amrram J. Wahnon':('wahnon',{}),'Casa de Juan Montes Hoyo':('teja',dict(c='e0a078')),'Casa de María Belso Reich':('alcalde',{}),'Casa de Miguel Gómez Morales':('arena',{}),'Casa de Miguel Meliveo Muñoz':('verdon',dict(c='90b49c')),
 'Casa de José Mascaró Rafols y Julia Iturralde':('deco',{}),'Muebles La Reconquista':('reconq',dict(c='f0d8a0')),'Economato Militar':('arena',dict(c='d8c4a0',b='f4ecd8')),'Consejería Adjunta a la Presidencia':('canario',dict(c='f0dca0')),'Edifico Gaselec':('violeta',dict(c='ece8e4',b='5c7c94')),'Anfora':('deco',dict(c='f0e8d8',b='b0603c')),
 'Cámara Oficial de Comercio, Industria y Navegación':('telegrama',dict(c='f0dcb8',b='fbf4e4')),'Sfera':('azulon',{}),'Rusadir':('deco',dict(c='e8ece8',b='3c6c8c')),'Antiguo Colegio del Buen Consejo':('mapfre',dict(c='a8604c'))}
# bloques de pisos de los sesenta a los ochenta (Batería Jota, Industrial, Tesorillo, Concepción Arenal…)
PI=dict(terr=dict(c='e8dcc4',b='c86440',V=(('f0e8d8','3c7c94'),('ecd8b8','8c4c34'),('f4f0e8','d09038'),('dcd4c8','4c7c5c'))),marco=dict(c='d8a878',b='f8f4ec',V=(('c87858','f8f0e4'),('8cacb4','f8f8f4'),('d8b468','fbf6ea'),('b88c7c','f4f0ea'))),torre=dict(c='b86848',b='f0e8dc',lad=1,V=(('b86040','f4ece0'),('cc8c5c','f4f0e8'),('98503c','ecdcc4'))),
 galer=dict(c='ece4d4',b='c4ccd0',V=(('f0e4cc','c8d0d4'),('e4c8a8','dcdcd8'),('dce0dc','b8c4cc'))),celos=dict(c='f0e4cc',b='d87c4c',V=(('f4ecdc','d07040'),('ece8e0','4c8ca0'),('f0dcb0','7c9c6c'),('e8e0d8','b04c4c'))),banda=dict(c='e8e4dc',b='4c8ca8',V=(('ecE8e0'.lower(),'3c7ca0'),('f0e4cc','c87838'),('e4e4dc','5c8c70'),('f0e0d4','a0485c'))),
 redon=dict(c='f4ecdc',b='b85c40',V=(('f8f0e0','b0583c'),('f0d8b4','6c4c3c'),('e8ece4','3c6c84'))))
# casas bajas de los barrios altos (Cabrerizas, la Cañada, Ataque Seco, el Carmen): cal, zocalo de color y azotea vivida
CA=dict(cubo=dict(c='f8f6f0',b='4c8cb4',V=(('fbf8f0','3c80b0'),('f8f4e4','c87c34'),('f4f8f4','4c9478'),('fbf4f0','b0485c'))),azul=dict(c='f4e8c8',b='f8f4ec',V=(('f4e4bc','fbf8f0'),('d8e4e8','fbfbf8'),('f4d0bc','fbf4ee'),('e0ecd0','fbf8f0'))),porche=dict(c='f0b47c',b='fbf4e4',V=(('f0b070','fbf4e4'),('a8ccd4','fbfbf4'),('e89c8c','fbf0e8'),('f4dc88','fbf6e4'))),terra=dict(c='ecdcc0',b='a86444',V=(('f0e0c4','a05c3c'),('f8f0e4','5c8c94'),('e8c8a4','7c5438'))))
# lo que faltaba en la 5.0: Melilla la Vieja, casetas de patio, naves y edificios publicos
VI=dict(encal=dict(c='f8f4ea',b='8c5c3c',V=(('fbf8f0','7c4c34'),('f8f0e0','5c7c6c'),('f4f0e8','4c6c8c'))),almag=dict(c='ecd8b0',b='a8503c',V=(('f4e4c4','a84c38'),('f0d4a0','9c4434'),('f8ecd8','b86040'))),piedra=dict(c='f0e4cc',b='c8a878',V=(('f4ead8','c4a474'),('e8dcc4','b89868'))),madera=dict(c='f4e8d0',b='6c4830',V=(('f8ecd4','6c4430'),('e8d4b0','4c5c40'),('f4dcc4','3c5870'))))
PE=dict(teja=dict(c='f4e4c8',b='b85c3c',V=(('f8ecd8','b45838'),('e8ccA4'.lower(),'a85034'),('dce4dc','b8603c'))),persi=dict(c='d8dcd4',b='4c7c94',V=(('dce4e4','3c7490'),('f0dcb4','b85c34'),('e4d4cc','5c8458'))),celad=dict(c='f8f4ec',b='3c88a4',V=(('fbf8f0','3c84a8'),('f4f0e0','c8783c'),('f4f4ec','5c9468'))),parra=dict(c='f0d4a8',b='5c8c44',V=(('f4dcb4','5c8844'),('e8c8b4','6c9048'),('f4ecd8','4c7c3c'))),tabla=dict(c='7ca0a4',b='f4f0e4',V=(('7ca4ac','f4f0e4'),('b88c5c','f8f0dc'),('a85c4c','f4ead8'),('8ca878','f8f4e4'))))
NA=dict(diente=dict(c='d8d4c8',b='4c7088',V=(('dcd8cc','446c88'),('e4d4b4','8c4c34'),('c8d4d4','c0703c'))),boveda=dict(c='ece4d0',b='8c9498',V=(('f0e8d4','7c8890'),('e0d0b0','5c7458'))),ladri=dict(c='b8644c',b='ecdcc4',lad=1,V=(('b86048','f0e0c8'),('a8583c','e4d4bc'),('c47c50','f4e8d4'))))
PU=dict(vidrio=dict(c='e8e8e4',b='5c7c8c',V=(('ecece8','547890'),('f0e4d0','8c6c4c'),('dce4e4','44706c'))),clasi=dict(c='f0dcac',b='fbf6ea',V=(('f0d8a4','fbf6ea'),('e8c0a4','fbf4ec'),('dce0cc','fbf8f0'))),aula=dict(c='f4ecdc',b='c86c44',lad=0,V=(('f8f0e0','c86840'),('f4f0e8','4c8cac'),('f8f0dc','6c9c54'),('f4ece4','d8a038'))))
OT={**VI,**PE,**NA,**PU};G5=lambda b:VI if b['st']=='V' else NA if b['st']=='I' else PE if b['g'].area<=9 else PU if b['n'] else PI if b['st']=='P' and b['n_']>=2 else CA
def rgb(h):q=np.array([int(h[i:i+2],16) for i in(0,2,4)],float);return q+(q.mean()-q)*.10 # un punto menos chillon
def tb(h):return T(tuple(int(v*.94) for v in rgb(h)))
def reparte(S):
    import monum3 as mo
    k=0;CE={}
    P=[(i,b,b['g'].representative_point()) for i,b in enumerate(S.ed) if not(b['k'] or b.get('mon') or b.get('den') or b['st']=='S')];R_=[q for q in P if q[1].get('ruina') or q[1]['g'].area<=9 or q[1]['st'] in 'VI'];ya={q[0] for q in R_};P=[q for q in P if q[0] not in ya]
    Q=[q for q in P if q[1]['st'] in 'PRC'];P=[q for q in P if q[1]['n'] in N or q[1]['st']=='M' or q[1]['z']==2 and q[1]['st']=='P' or q[1]['z'] in(6,7,8) and q[1]['st']=='R' and hsh(q[2].x,q[2].y,81)<.62]
    P.sort(key=lambda q:(q[1]['n'] not in N,-q[1]['g'].area))
    for i,b,p in P:
        x,y=p.x,p.y
        if b['n'] in N:m,ex=N[b['n']];f={**M[m],**ex}
        else:
            C=B if b['st']=='R' or b['n_']<3 else M;ce=[w for a in range(-3,4) for c in range(-3,4) for w in CE.get((int(x//12)+a,int(y//12)+c),())];me=1e9
            for e,(m_,q) in enumerate(C.items()):
                if q.get('solo'):continue
                s=hsh(x*3+e*7,y*3-e*5,83)*.5
                if b['n_']<3 and q['mir']:s+=.4
                for X,Y,m2,c2 in ce:
                    d=np.hypot(X-x,Y-y)
                    if m2==m_:s+=6*max(0,1-d/38)
                    s+=2.5*max(0,1-np.abs(rgb(q['c'])-c2).sum()/130)*max(0,1-d/20)
                if s<me:me=s;m=m_
            f=dict(C[m]);v=[(hsh(x,y,84+j)-.5)*18 for j in range(3)];VB=dict(deco=('9c3c40','3c6c8c','5c7c54','8c6444','c08040','6c5c7c'),factory=('d8a038','7c9cac','b87858','8c9c6c'),arena=('8c6444','5c7480','9c5440'),moro=('c87c48','3c7c6c','5c6c9c'),chacel=('fbf2e8','f4e4c0')).get(m);f['b']=VB[int(hsh(x,y,91)*len(VB))%len(VB)] if VB else f['b'];f['c']='%02x%02x%02x'%tuple(int(min(252,max(40,a+q))) for a,q in zip(rgb(f['c']),v)) # ni dos iguales de tono
        if b['n'] in mo.TORR:f['esq']='pla'
        CE.setdefault((int(x//12),int(y//12)),[]).append((x,y,m,rgb(f['c'])));b['fa']=f;b['c']=f['c'];k+=1
        if b['st'] in 'PR':b['st']='M'
    CE={}
    for i,b,p in sorted(Q,key=lambda q:-q[1]['g'].area)+sorted(R_,key=lambda q:-q[1]['g'].area):
        if b.get('fa'):continue
        x,y=p.x,p.y;D=G5(b);ce=[w for a in(-1,0,1) for c in(-1,0,1) for w in CE.get((int(x//16)+a,int(y//16)+c),())];me=1e9
        for e,(m_,q) in enumerate(D.items()):
            if m_ in('porche','terra') and b['n_']>1 and m_=='porche':continue
            for v,(c,d) in enumerate(q['V']):
                s=hsh(x*3+e*7+v,y*3-e*5,86)*.9
                for X,Y,m2,c2 in ce:
                    w=max(0,1-np.hypot(X-x,Y-y)/26)
                    if m2==m_:s+=1.6*w
                    if c2==c:s+=2.5*w
                if s<me:me=s;m=m_;C=(c,d)
        v=[(hsh(x,y,87+j)-.5)*14 for j in range(3)];b['fa']=dict(c='%02x%02x%02x'%tuple(int(min(252,max(40,a+q))) for a,q in zip(rgb(C[0]),v)),b=C[1],t=m,lad=D[m].get('lad',0));b['c']=b['fa']['c'];CE.setdefault((int(x//16),int(y//16)),[]).append((x,y,m,C[0]));k+=1
    print('casas con ficha propia',k,'de',len(S.ed));return k
RO=[(a,b) for a in range(6) for b in range(5)]
def rotulo(F,u0,u1,y,i,al=0): # letrero de tienda con su caja
    a,b=RO[i%30] if i<100 else divmod(i-100+30,5);F.caja(u0,y,0,u1,y+.46,.13,(44,40,48),'liso',sin='NB');F.h(f'rs{a}',(u0+u1)/2,y+.02,u1-u0-.06,.42,.145,110 if not al else 40,rec=(0,1-(b+1)/5+.004,1,1-b/5-.004))
def cenefa(F,L,y,k,h=.42):
    n=max(1,int(round(L/1.5)));w=L/n
    for i in range(n):F.h('fris',(i+.5)*w,y,w,h,.035,rec=(0,1-(k+1)/5+.005,1,1-k/5-.005))
def balaustre(F,u0,u1,y,h,f,b): # pasamanos de piedra con sus barrotes
    n=max(1,int(round((u1-u0)/1.5)));w=(u1-u0)/n
    for i in range(n):F.h('bar3',u0+(i+.5)*w,y,w,h,f,rec=(0,0,1,.4))
    F.caja(u0-.03,y+h-.03,f-.09,u1+.03,y+h+.07,f+.06,b,sin='B')
def fachada(F,L,n,H,H1,hf,f,c,bl,al,hh,j,li,libre,pu_,esq): # una cara entera; F con origen en la esquina izquierda
    if f.get('t')=='aero':return aero(F,L,n,H,H1,hf,f,c,bl,al,hh,j,li,libre,pu_,esq)
    if f.get('t') in OT:return otra(F,L,n,H,H1,hf,f,c,bl,al,hh,j,li,libre,pu_)
    if 't' in f:return barrio(F,L,n,H,H1,hf,f,c,bl,al,hh,j,li,libre,pu_)
    o=F.o;b=tb(f['b']) if not al else T((int(rgb(f['b'])[0]*.66),int(rgb(f['b'])[1]*.62),int(rgb(f['b'])[2]*.80)));nb=max(1,int(round(L/1.98)));a_=L/nb;calle=li>.55;p,l=f['p'],f['l'];bp=f'bp{l}{p}';r_=lambda u,k:hsh(F(u,0)[0]*5+k*3,F(u,0)[2]*5-k,j+17)
    mi=lambda u:int(60+hh(44)*170);mc=tb(f['mc']) if f.get('mc') and not al else b
    # planta baja
    F.caja(0,-.3,0,L,.5,.06,T(c,.66),'sillar',sin='BN')
    if calle and not al and hh(60+j)<.86 and f['c']!='none':
        k=0;ti=int(hh(14)*6)%6;tn=int(hh(61+j)*30)
        while k<nb:
            m=min(nb-k,2 if L>4 else 1);u0,u1=k*a_,(k+m)*a_
            if k<=pu_<k+m and nb>2:F.h('m_pue',(pu_+.5)*a_,0,luz=150);[F.h(f't_esc{ti}',(q+.5)*a_,0,min(1.9,a_-.06),2.62,luz=230) for q in range(k,k+m) if q!=pu_]
            else:
                e=(ti+k)%6
                for q in range(k,k+m):F.h(f't_pue{e}' if q==k and m>1 or m==1 and nb==1 else f't_esc{e}',(q+.5)*a_,0,min(1.95,a_-.05),2.62,luz=230)
                rotulo(F,u0+.16,u1-.16,2.62,(tn+k*7)%30,al)
                if hsh(u0+hh(62)*9,j,5)<.45:t1,t2=cs.TOL[e];cs.toldo(F,u0+.14,u1-.14,2.66,T(t1),T(t2))
            k+=m
    else:
        for q in range(nb):
            u=(q+.5)*a_
            if libre(u)>.6:continue
            F.h('m_pue' if q==pu_ else ('ay_s' if f.get('arc') else f'm_ven{(l+q)%4}'),u,0 if q==pu_ else .05,luz=int(40+r_(u,1)*180) if r_(u,2)<.6 else 0)
    if calle:
        for q in range(nb+1):u=min(L-.15,max(.15,q*a_));F.caja(u-.13,-.3,0,u+.13,H1-.16,.09,T(c,.92) if q%2 else b,'revoco',sin='BNA')
    F.caja(0,H1-.16,0,L,H1+.06,.2,b,sin='BN')
    if n<2:cor(F,L,H,c,b,f,nb,a_,calle,hh,j,esq);return
    # miradores
    top=H1+(n-1)*hf;mw=min(a_*1.02,2.5);U=[]
    if calle and not esq and nb>=3 and n>=3:
        U={'c':[(nb//2+.5)*a_],'e':[a_*.5,L-a_*.5],'x':[(q+.5)*a_ for q in range(1,nb,3)],'':[]}[f['mir']]
        for u in U:
            y1=top-(hf if n>3 and f['mir']=='c' else 0)-.12;cs.mirador(F,u,mw,H1+.14,y1,hf,mc,b,mi(u));y=y1+.16
            if f['mir']=='c' and n>3:balaustre(F,u-mw/2,u+mw/2,y,.62,.58,b)
            elif f['rem'] in('esc','cor'):F.caja(u-mw/2+.1,y,0,u+mw/2-.1,y+.35,.5,b,sin='BN');F.caja(u-mw/2+.5,y+.35,0,u+mw/2-.5,y+.62,.44,b,sin='BN')
            else:F.cupula(u,.1,mw*.42,y,T(f['c'],.8),.55,8,2)
    # esquina en chaflan
    if esq:
        w=min(L-.3,2.9);u=L/2
        if f['esq']=='tor':
            r=min(L/2-.1,1.55);cu=T(('5c8454','b0603c','4c6474','c89c48')[int(hh(49)*4)],.7 if al else 1.);y=H1
            while y<top-.5:
                F.cil(u,-.35,r+.26,y-.12,y+.12,b,'liso',12);F.cil(u,-.35,r+.10,y,y+hf,c,'revoco',12)
                for a in(-64,-32,0,32,64):F.sub(u,0,-.35,a).h('mir',0,y+.15,.92,hf-.3,r+.13,mi(u))
                y+=hf
            F.cil(u,-.35,r+.4,H-.12,H+.16,b,'liso',12);F.cil(u,-.35,r-.15,H+.16,H+1.9,c,'revoco',10);[F.sub(u,0,-.35,a).h('m_ven3',0,H+.35,.72,1.3,r-.12,150) for a in range(-108,109,36)];F.cil(u,-.35,r+.05,H+1.85,H+2.1,b,'liso',10);F.cupula(u,-.35,r-.12,H+2.1,cu,1.1,10,4,'teja');F.cil(u,-.35,.07,H+3.5,H+4.5,b,'liso',4)
        elif f['esq']=='mir':
            cs.mirador(F,u,w,H1+.14,top-.12,hf,b,b,mi(u));F.caja(u-w/2+.2,top+.04,0,u+w/2-.2,H+.9,.3,c,'revoco',sin='BN',ca=b);F.h('meda',u,H-.35,1.1,1.5,.32)
        else:
            for g in range(1,n):
                y=H1+(g-1)*hf;F.h('m_bal%d'%(l if l<4 else 0),u,y+.08,1.5,2.5,luz=mi(u))
                if g==1:F.caja(u-w/2,y-.16,0,u+w/2,y+.02,.72,b,sin='N');balaustre(F,u-w/2,u+w/2,y+.02,.72,.68,b)
                else:cs.balcon(F,u,y+.08,1.7,4,b)
        cor(F,L,H,c,b,f,nb,a_,calle,hh,j,esq);return
    # pilastras
    if f['pil'] and calle:
        for q in range(nb+1):
            u=min(L-.17,max(.17,q*a_))
            if any(abs(u-m)<mw/2+.05 for m in U):continue
            for d in((0,) if f['pil']<3 else(-.11,.11)):F.caja(u+d-(.14 if f['pil']<3 else .065),H1+.06,0,u+d+(.14 if f['pil']<3 else .065),H-.1,.08,b,sin='BNA')
            if f['pil']==2:F.h('capi',u,H-1.55,.5,1.4,.10)
    # plantas
    for g in range(1,n):
        y=H1+(g-1)*hf;t=f['bal'][min(len(f['bal'])-1,g-1)];tr=[];k0=None
        for q in range(nb):
            u=(q+.5)*a_
            if libre(u)>y+.6:continue
            if any(abs(u-m)<mw/2+.2 for m in U):
                if k0 is not None:tr.append((k0,q*a_));k0=None
                continue
            if k0 is None:k0=q*a_
            lz=int(40+r_(u,g)*200) if r_(u,g+9)<.60 else 0;w=min(1.46,a_-.34)
            if f.get('arc') and g==n-1:F.h('mez_v',u,y+.06,w,2.35,.04,lz)
            else:F.h(bp,u,y+(.06 if t!='n' else .04),w,2.42,.04,lz,rec=(0,0,1,1) if t!='n' else(0,.0,1,1))
            if t=='i':cs.balcon(F,u,y+.10,min(w+.18,a_-.1),(4,0,1)[int(hh(15)*3)],b,.6)
            elif t=='s':e=min(w+.24,a_-.08)/2;F.caja(u-e,y-.12,0,u+e,y+.06,.62,b,sin='N');balaustre(F,u-e,u+e,y+.06,.74,.58,b);[F.caja(u+s*e*.6-.08,y-.5,0,u+s*e*.6+.08,y-.12,.4,b,sin='NA') for s in(-1,1)]
            elif t=='n':F.caja(u-w/2-.05,y+.02,0,u+w/2+.05,y+.62,.07,c,'revoco',sin='BN',ca=b);F.caja(u-w/2-.1,y+.62,0,u+w/2+.1,y+.72,.16,b,sin='BN')
            if l!=3 and g==1:F.caja(u-w/2-.06,y+2.36,0,u+w/2+.06,y+2.48,.17,b,sin='BN')
        if k0 is not None:tr.append((k0,L))
        for u0,u1 in tr:
            if t not in 'hc' or not calle:continue
            u0+=.08;u1-=.08;F.caja(u0,y-.1,0,u1,y+.06,.66,b,sin='N')
            if t=='c':balaustre(F,u0,u1,y+.06,.72,.62,b)
            else:
                m=max(1,int(round((u1-u0)/1.5)));e=(u1-u0)/m
                for q in range(m):F.h('bar4',u0+(q+.5)*e,y+.06,e,.9,.63,rec=(0,0,1,.4))
            for q in np.arange(u0+.3,u1,a_):F.caja(q-.07,y-.5,0,q+.07,y-.1,.34,b,sin='NA') # mensulas
        if g>1:F.caja(0,y-.13,0,L,y-.01,.10,b,sin='BN')
    cor(F,L,H,c,b,f,nb,a_,calle,hh,j,esq)
def cor(F,L,H,c,b,f,nb,a_,calle,hh,j,esq): # cenefa, cornisa y remate
    if f['fri'] is not None and calle:cenefa(F,L,H-.56,f['fri'])
    F.caja(0,H-.12,0,L,H+.13,.34 if calle else .14,b,sin='BN')
    if calle:cenefa(F,L,H-.27,4,.16)
    R=f['rem']
    if not calle or L<1.3 or esq and f['esq']=='tor':return
    P=[min(L-.16,max(.16,q*a_)) for q in range(nb+1)];y=H+.13
    ped=lambda u,h,w=.16:F.caja(u-w,y,-.24,u+w,y+h,.10,b,sin='B')
    if R=='bal':
        for u,v in zip(P,P[1:]):balaustre(F,u+.16,v-.16,y,.66,0.,b)
        for u in P:ped(u,.84);F.cupula(u,-.07,.14,y+.84,b,1.5,6,2)
    elif R=='pin':
        for u in P:ped(u,1.05,.14);F.cil(u,-.07,.10,y+1.05,y+1.55,b,'liso',5,.02)
        for u,v in zip(P,P[1:]):F.caja(u+.14,y+.40,-.2,v-.14,y+.58,.04,b,sin='');F.h('guir',(u+v)/2,y+.02,v-u-.3,.46,.05)
    elif R=='con':
        for i,u in enumerate(P):ped(u,.5,.18);F.h('conc',u,y+.42,.72,1.15,.02);F.h('conc',u,y+.42,-.72,1.15,-.1)
        F.caja(0,y,-.2,L,y+.34,.02,c,'revoco',sin='B',ca=b)
    elif R in('cur','mor') :
        for u in P:ped(u,.72)
        F.caja(0,y,-.2,L,y+.5,.02,c,'revoco',sin='B',ca=b);w=min(L*.42,2.6);u=L/2;m=8
        if R=='cur':
            for i in range(m):a0,a1=i/m*np.pi,(i+1)/m*np.pi;X=lambda a:u-np.cos(a)*w;Y=lambda a:y+.5+np.sin(a)*1.15;F.cara([(X(a0),y,.05),(X(a1),y,.05),(X(a1),Y(a1),.05),(X(a0),Y(a0),.05)],c,'revoco');F.cara([(X(a1),y,-.18),(X(a0),y,-.18),(X(a0),Y(a0),-.18),(X(a1),Y(a1),-.18)],c,'revoco');F.cara([(X(a0),Y(a0),.14),(X(a1),Y(a1),.14),(X(a1),Y(a1)+.02,-.22),(X(a0),Y(a0)+.02,-.22)],b,'liso',1);F.cara([(X(a0),Y(a0)-.16,.13),(X(a1),Y(a1)-.16,.13),(X(a1),Y(a1)+.01,.13),(X(a0),Y(a0)+.01,.13)],b,'liso',1)
            F.h('meda',u,y+.02,1.2,1.62,.08);F.cil(u,-.06,.07,y+1.62,y+2.2,b,'liso',4,.03)
        else:
            for k in range(max(2,int(L/.95))):e=L/max(2,int(L/.95));v=(k+.5)*e;F.caja(v-.3,y+.5,-.2,v+.3,y+.78,.02,b,sin='B');F.caja(v-.15,y+.78,-.2,v+.15,y+1.05,.02,b,sin='B')
    elif R=='alm':
        F.caja(0,y,-.2,L,y+.5,.02,c,'revoco',sin='B',ca=b)
        for u in P:ped(u,.95,.3);F.caja(u-.2,y+.95,-.2,u+.2,y+1.12,.06,b,sin='B')
        for u,v in zip(P,P[1:]):F.caja((u+v)/2-.34,y+.5,-.16,(u+v)/2+.34,y+.66,.0,b,sin='B')
    elif R=='esc':
        F.caja(0,y,-.2,L,y+.42,.02,c,'revoco',sin='B',ca=b);u=L/2;w=min(L*.36,2.2)
        for i,(e,h) in enumerate(((1.,.8),(.68,1.2),(.34,1.6))):F.caja(u-w*e,y+.3,-.2+i*.02,u+w*e,y+h,.06+i*.04,c if i<2 else b,'revoco',sin='B',ca=b)
        for s_ in(-.5,0,.5):F.caja(u+s_*w*.5-.05,y,.05,u+s_*w*.5+.05,y+1.5-abs(s_)*.9,.2,b,sin='BN')
    elif R=='tor2': # cuerpo central mas alto con cornisa verde y dos pinaculos
        v=T('3c6c50');u=L/2;w=min(L*.3,2.4);F.caja(0,y,-.2,L,y+.35,.02,c,'revoco',sin='B',ca=b);balaustre(F,.1,L-.1,y+.1,.62,.04,b);F.caja(u-w,y,-.5,u+w,y+1.7,.14,c,'revoco',sin='B');F.caja(u-w-.12,y+1.6,-.6,u+w+.12,y+1.86,.3,v,sin='');[F.h('m_ven3',u+s*w*.42,y+.1,.8,1.35,.16,120) for s in(-1,1)]
        for s in(-1,1):F.caja(u+s*w-.2,y,-.3,u+s*w+.2,y+2.3,.24,b,sin='B');F.cil(u+s*w,-.03,.24,y+2.3,y+2.5,v,'liso',6);F.cil(u+s*w,-.03,.16,y+2.5,y+3.2,b,'liso',6,.03)
    elif R=='peto':
        F.caja(0,y,-.2,L,y+.72,.02,c,'revoco',sin='B',ca=b);[F.h('fris',u+.0,y+.14,min(1.3,a_-.3),.44,.04,rec=(0,1-4/5+.005,1,1-3/5-.005)) for u in((q+.5)*a_ for q in range(nb))];[ped(u,.9) for u in P]
    else:
        F.caja(0,y,-.2,L,y+.6,.02,c,'revoco',sin='B',ca=b);[ped(u,.74,.12) for u in(P[0],P[-1])]
        if nb>=3:F.caja(L/2-1.2,y+.5,-.2,L/2+1.2,y+1.05,.06,c,'revoco',sin='B',ca=b);F.h('guir',L/2,y+.38,1.8,.6,.08)
def aero(F,L,n,H,H1,hf,f,c,bl,al,hh,j,li,libre,pu_,esq): # racionalismo aerodinamico de los treinta: bandas corridas, balcones curvos y franja central
    b=tb(f['b']) if not al else T((int(rgb(f['b'])[0]*.66),int(rgb(f['b'])[1]*.62),int(rgb(f['b'])[2]*.80)));nb=max(1,int(round(L/2.05)));a_=L/nb;calle=li>.55;lz=lambda u,g:int(40+hsh(F(u,g)[0]*5,F(u,g)[2]*5-g,j+23)*200) if hsh(F(u,0)[0]*3,g*7+F(u,0)[2],29)<.6 else 0;tn=int(hh(61+j)*30);e_=int(hh(14)*6)%6
    F.caja(0,-.3,0,L,.5,.06,T(c,.66),'sillar',sin='BN')
    if esq:
        R=min(L/2-.02,1.9);F.cil(L/2,-R*.62,R*1.18,-.3,H+.3,c,'revoco',14);F.h('t_pue%d'%e_,L/2,0,min(1.7,L-.5),2.6,R*.6,230) 
        for g in range(1,n):
            y=H1+(g-1)*hf;F.cil(L/2,-R*.62,R*1.18+.09,y-.05,y+.28,b,'liso',14);F.cil(L/2,-R*.62,R*1.18+.09,y+2.05,y+2.25,b,'liso',14)
            for a in(-52,-26,0,26,52):F.sub(L/2,0,-R*.62,a).h('r_ven%d'%(g%3),0,y-.12,R*.56,2.5,R*1.18+.02,lz(a,g))
        F.cil(L/2,-R*.62,R*1.18+.12,H+.14,H+.42,b,'liso',14);return
    for q in range(nb):
        u=(q+.5)*a_
        if libre(u)>.6:continue
        if q==pu_ or not calle:F.h('m_pue' if q==pu_ else 'm_ven1',u,0 if q==pu_ else .05,luz=140)
        else:F.h(f't_esc{e_}',u,0,min(1.95,a_-.05),2.62,luz=230);rotulo(F,q*a_+.12,(q+1)*a_-.12,2.6,(tn+q*7)%30,al) if q%2==0 or nb<3 else 0
    if calle:F.caja(0,H1-.2,0,L,H1,.34,b,sin='BN')
    for g in range(1,n):
        y=H1+(g-1)*hf
        for q in range(nb):
            u=(q+.5)*a_
            if libre(u)>y+.6:continue
            bo=nb>=3 and q in(0,nb-1) or nb==2 and q==int(hh(29)*2)
            if bo and calle:
                s=-1 if q==0 else 1;F.h('p_ter%d'%int(hh(28)*3),u,y+.06,min(1.7,a_-.2),2.3,luz=lz(u,g));x0,x1=u-a_/2+.06,u+a_/2-.06;P=[(x0,0)]+([(x0,.5),(x0+.12,.74),(x0+.36,.86)] if s<0 else[(x0,.86)])+([(x1-.36,.86),(x1-.12,.74),(x1,.5)] if s>0 else[(x1,.86)])+[(x1,0)]
                for p0,p1 in zip(P,P[1:]):F.cara([(p0[0],y-.16,p0[1]),(p1[0],y-.16,p1[1]),(p1[0],y+.78,p1[1]),(p0[0],y+.78,p0[1])],c,'revoco',1);F.cara([(p0[0],y+.70,p0[1]+.02),(p1[0],y+.70,p1[1]+.02),(p1[0],y+.84,p1[1]+.02),(p0[0],y+.84,p0[1]+.02)],b,'liso',1)
                F.cara([(x0,y+.02,.0),(x0,y+.02,.5),(x1,y+.02,.5),(x1,y+.02,.0)],T(c,.8),'liso',1);F.caja(u-.85,y+2.3,0,u+.85,y+2.44,.4,b,sin='N')
            else:F.h('r_ven%d'%int(hh(26)*3),u,y-.02,min(1.7,a_-.2),2.5,luz=lz(u,g))
        if calle:k=a_ if nb>=3 else .0;F.caja(k,y+.1,0,L-k,y+.5,.12,b,sin='BN');F.caja(k,y+2.16,0,L-k,y+2.32,.16,b,sin='BN')
    F.caja(0,H-.14,0,L,H+.12,.3,b,sin='BN')
    if not calle or L<1.3:return
    y=H+.12;F.caja(0,y,-.2,L,y+.5,.02,c,'revoco',sin='B',ca=b);u=L/2
    if nb>=3:
        F.caja(u-L*.22,y+.4,-.2,u+L*.22,y+1.05,.05,c,'revoco',sin='B',ca=b)
        if nb%2==0 or 1:F.caja(u-.17,H1+.1,0,u+.17,y+1.3,.26,b,sin='BN');F.cil(u,.06,.17,y+1.3,y+1.36,b,'liso',6)
def puertas(o,S): # el rotulo de cada sitio en el que se puede entrar
    D=json.load(open(A_+'/../game/mapa/lugares.json'))['casas'];NO=('bar','archivo','yamina','mercado','pena','hospital','taller','cafe','libros','telas','discos','portal','barbero','churros','ultra','teteria','portal_real','motos','chiringo','casa_abuela')
    for k,(X,Y,co,g,dx,dy) in D.items():
        if k in NO:x,z=(X*16+16+dx)/16,(Y*16+2+dy)/16;n=(np.sin(g),np.cos(g));F=Marco(o,x-n[1]*1.5,z+n[0]*1.5,n);o.an=(*(x-n[0]*2,z-n[1]*2),*(n[1]*2,-n[0]*2),2.) if 0 else o.an;rotulo(F,.1,2.9,2.95,100+NO.index(k))

def otra(F,L,n,H,H1,hf,f,c,bl,al,hh,j,li,libre,pu_): # las cuatro familias de la 5.0
    b=tb(f['b']) if not al else T((int(rgb(f['b'])[0]*.66),int(rgb(f['b'])[1]*.62),int(rgb(f['b'])[2]*.80)));t=f['t'];calle=li>.5;K=T('dcc49c' if not al else '8c7c98');te=T('c46c48' if not al else '7c4c6c');y=H+.13
    nb=max(1,int(round(L/(2.9 if t in NA else 2.05))));a_=L/nb;r_=lambda u,k:hsh(F(u,0)[0]*5+k*3,F(u,0)[2]*5-k,j+23);lz=lambda u,g:int(40+r_(u,g)*200) if r_(u,g+9)<.58 else 0;W=min(1.46,a_-.3);k0=int(hh(16)*3);U=[(q+.5)*a_ for q in range(nb)];pu_=min(pu_,nb-1);esq=lambda w=.34:[F.caja(u,a*.62-.2,0,u+w+(.16 if a%2 else 0) if u<1 else L,a*.62+.34,.05,K if a%3 else T(K,.9),'sillar',sin='BN') if u<1 else F.caja(L-w-(.16 if a%2 else 0),a*.62-.2,0,L,a*.62+.34,.05,K if a%3 else T(K,.9),'sillar',sin='BN') for u in(0,L) for a in range(int((H+.1)/.62))]
    alero=lambda h=.42,s=.5:(F.cara([(-.05,H+.02,s),(L+.05,H+.02,s),(L+.05,H+h,-.35),(-.05,H+h,-.35)],te,'teja',1),F.caja(-.05,H-.08,0,L+.05,H+.03,s,T(te,.72),sin='BN'),F.cara([(0,H,-.34),(L,H,-.34),(L,H+h,-.34),(0,H+h,-.34)],c,'revoco',1))
    if t in VI:
        if t=='piedra' and calle:F.caja(0,-.3,0,L,H1-.1,.08,K,'sillar',sin='BN');F.caja(0,H1-.1,0,L,H1+.06,.14,T(K,1.1),sin='BN')
        else:F.caja(0,-.3,0,L,.9,.05,b if t=='almag' else K,'revoco' if t=='almag' else 'sillar',sin='BN')
        if t=='encal' and calle and L>2.4:esq()
        for q,u in enumerate(U):
            if libre(u)<=.6:
                if q==pu_ or nb==1:F.h(f'v_pue{int(hh(21)*3)}',u,0,f=.10,luz=150);(F.caja(u-1.,0,0,u-.78,2.55,.09,b,sin='BN'),F.caja(u+.78,0,0,u+1.,2.55,.09,b,sin='BN'),F.caja(u-1.,2.5,0,u+1.,2.72,.09,b,sin='BN')) if t=='almag' else 0
                else:F.h(f'v_ven{int(r_(u,3)*4)}',u,.05,W,f=.10,luz=lz(u,0))
            for g in range(1,n):
                w=H1+(g-1)*hf
                if libre(u)>w+.6:continue
                if t=='madera' and calle and (q==nb//2 or nb==1):F.caja(u-.95,w-.1,0,u+.95,w+.72,.72,b,'madera',sin='N');F.h('mir',u,w+.7,1.84,hf-1.,.74,lz(u,g),rec=(0,.35,1,1));[F.caja(u+s*.95-.05,w+.7,0,u+s*.95+.05,w+hf-.3,.72,b,'madera',sin='N') for s in(-1,1)];F.cara([(u-1.1,w+hf-.32,.9),(u+1.1,w+hf-.32,.9),(u+1.1,w+hf+.0,0),(u-1.1,w+hf+.0,0)],te,'teja',1)
                elif calle and t in('encal','piedra') and q%2==0:F.h(f'v_ven{1+2*int(hh(23)*2)}',u,w-.02,luz=lz(u,g));cs.balcon(F,u,w+.06,min(a_-.1,1.7),1,b)
                else:F.h(f'v_ven{int(r_(u,g)*4)}',u,w-.1,luz=lz(u,g));(F.caja(u-.75,w+2.2,0,u+.75,w+2.34,.12,b,sin='BN'),F.caja(u-.75,w+.1,0,u+.75,w+.22,.14,b,sin='BN')) if t=='almag' else 0
        if calle and L>1.3:alero() if t!='piedra' else F.caja(0,H-.1,-.2,L,H+.5,.06,K,'sillar',sin='B')
        return
    if t in PE:
        if t=='celad' and calle:F.caja(0,.72,0,L,1.0,.05,b,sin='BN');F.caja(0,-.3,0,L,.3,.06,b,sin='BN')
        elif t=='tabla' and calle:[F.caja(a*.42,-.3,0,min(L,a*.42+.37),H+.02,.05,T(c,1.06 if a%2 else .96),'madera',sin='BN') for a in range(int(np.ceil(L/.42)))]
        else:F.caja(0,-.3,0,L,.5,.06,b if t!='parra' else T(c,.7),sin='BN')
        for q,u in enumerate(U):
            if libre(u)>.6:continue
            if t=='persi' and q!=pu_ or t=='persi' and nb==1 and hh(51)<.6:F.h(f'gar{int(r_(u,2)*3)}',u,0,min(a_-.1,1.9),f=.08)
            elif q==pu_ and(nb>1 or calle):F.h(f'r_pue{int(hh(21)*4)}',u,0,f=.08,luz=150)
            else:F.h(f'r_ven{int(r_(u,4)*5)}',u,.02,min(W,1.3),2.3,f=.08,luz=lz(u,0))
        if not calle or L<1.15:return
        if t=='teja':alero(.5,.45)
        elif t=='persi':F.caja(0,H-.1,0,L,H+.13,.2,b,sin='BN');F.caja(0,y,-.2,L,y+.62,.06,T(c,1.05),sin='B',ca=b);rotulo(F,.15,L-.15,y+.02,int(hh(61+j)*30)%30,al) if hh(52)<.6 and L>1.8 else 0
        elif t=='celad':
            F.caja(0,y-.13,-.2,L,y+.12,.06,c,sin='B');m=max(2,int(L/.5));[F.caja(a*L/m+.06,y+.12,-.12,(a+1)*L/m-.06,y+.55,.0,b if a%2 else c,sin='B') for a in range(m)];F.caja(0,y+.55,-.2,L,y+.68,.06,c,sin='B')
        elif t=='parra':
            F.caja(0,y-.13,-.2,L,y+.4,.04,c,'revoco',sin='B',ca=bl);vr=T('5c8c3c' if not al else '5c4c84');[F.caja(u-.05,0,1.1,u+.05,2.55,1.2,'8c6844','madera') for u in(.15,L-.15)];F.caja(0,2.5,0,L,2.62,1.25,'8c6844','madera',sin='N')
            for a in range(int(L/.45)+1):w=min(L-.2,.2+a*.45);h=.22+.2*r_(w,7);F.caja(w-.28,2.6,.1+.3*r_(w,8),w+.28,2.6+h,1.3-.25*r_(w,9),T(vr,.85+.4*r_(w,5)),'hoja' if 0 else 'liso',sin='B');(F.caja(w-.07,2.2,1.05,w+.07,2.5,1.2,T('6c3c6c' if r_(w,6)<.6 else 'd86c9c'),sin='') if r_(w,4)<.45 else 0)
        else:F.caja(-.03,H,-.3,L+.03,H+.16,.3,b,sin='');F.cara([(0,H+.16,.3),(L,H+.16,.3),(L,H+.62,-.3),(0,H+.62,-.3)],T(b,.9),'metal',1);F.cara([(0,H+.1,-.3),(L,H+.1,-.3),(L,H+.62,-.3),(0,H+.62,-.3)],c,'liso',1)
        return
    if t in NA:
        F.caja(0,-.3,0,L,.7,.07,b if t!='ladri' else T(c,.7),sin='BN')
        for q,u in enumerate(U):
            if libre(u)>.6:continue
            if q==pu_ or r_(u,1)<.3:F.h(f'gar{int(r_(u,2)*3)}',u,0,min(a_-.3,2.5),3.,f=.09)
            else:F.h('i_alta',u,.55,min(2.1,a_-.4),f=.09,luz=lz(u,0))
            for g in range(1,n):
                if libre(u)<H1+(g-1)*hf+.6:F.h('i_alta',u,H1+(g-1)*hf,min(2.1,a_-.4),2.2,luz=lz(u,g))
        if not calle or L<1.3:return
        for q in range(nb+1):u=min(L-.16,max(.16,q*a_));F.caja(u-.16,0,0,u+.16,H+.1,.16,b if t=='ladri' else T(c,.94),sin='BN')
        F.caja(0,H-.12,0,L,H+.12,.2,b,sin='BN')
        if t=='diente':
            for q in range(nb):u=q*a_;F.cara([(u,y,.02),(u+a_,y,.02),(u+a_,y+1.15,.02),(u+a_*.98,y+1.15,.02)],c,'revoco',1);F.cara([(u,y,.05),(u+a_*.98,y+1.15,.05),(u+a_,y+1.3,.05),(u+a_*.0,y+.16,.05)],b,'liso',1);F.cara([(u+a_,y,.02),(u+a_,y+1.15,.02),(u+a_,y+1.15,-1.2),(u+a_,y,-1.2)],T(c,.85),'revoco',1);F.cara([(u,y,.02),(u+a_,y+1.15,.02),(u+a_,y+1.15,-1.2),(u,y,-1.2)],T('a8acb0' if not al else '6c6488'),'metal',1)
        elif t=='boveda':
            A=[(L/2-np.cos(i/10*np.pi)*(L/2-.1),y+np.sin(i/10*np.pi)*min(1.9,L*.22)) for i in range(11)]
            for a,d in zip(A,A[1:]):F.cara([(a[0],y,.04),(d[0],y,.04),(d[0],d[1],.04),(a[0],a[1],.04)],c,'revoco',1);F.cara([(a[0],a[1],.14),(d[0],d[1],.14),(d[0],d[1],-.5),(a[0],a[1],-.5)],b,'metal',1);F.cara([(a[0],a[1]-.16,.14),(d[0],d[1]-.16,.14),(d[0],d[1]+.02,.14),(a[0],a[1]+.02,.14)],b,'liso',1)
            if L>3.4:F.h('meda',L/2,y+.25,.95,.95,.06)
        else:
            m=max(3,int(L/.62));[F.caja(a*L/m+.08,H-.62,0,(a+1)*L/m-.08,H-.3,.1,b,sin='BN') for a in range(m)];F.caja(0,y,-.2,L,y+.45,.04,c,'ladrillo',sin='B',ca=b);F.caja(L/2-1.3,y+.45,-.2,L/2+1.3,y+1.05,.06,c,'ladrillo',sin='B',ca=b) if L>3.2 else 0
        return
    # edificios publicos
    F.caja(0,-.3,0,L,.6,.07,T(c,.66) if t!='aula' else b,sin='BN')
    for q,u in enumerate(U):
        if libre(u)>.6:continue
        if t=='clasi' and calle:F.h('p_por' if q==pu_ else 'm_ven3',u,0 if q==pu_ else .05,f=.08,luz=lz(u,0) or 120)
        else:F.h('p_por' if q==pu_ or nb==1 else f'r_ven{3+int(r_(u,4)*2)}',u,0 if q==pu_ else .06,W if q!=pu_ else 1.5,2.4,f=.08,luz=lz(u,0) or 90)
    for g in range(1,n):
        w=H1+(g-1)*hf
        if calle:F.caja(0,w-.12,0,L,w+.06,.12,b,sin='BN')
        for q,u in enumerate(U):
            if libre(u)>w+.6:continue
            if t=='vidrio' and calle:F.h('mir',u,w+.12,a_+.01,hf-.3,.05,lz(u,g) or 60,rec=(0,.35,1,1));F.caja(u-a_/2-.05,w,0,u-a_/2+.05,w+hf-.12,.28,b,'metal',sin='N')
            elif t=='clasi' and calle:F.h('m_ven3' if g==n-1 else 'm_bal2',u,w+.04,luz=lz(u,g));(cs.balcon(F,u,w+.06,min(a_-.1,1.7),0,b) if g==1 and q%2==nb//2%2 else 0)
            else:F.h(f'r_ven{k0}',u,w+.05,min(1.75,a_-.08),2.3,luz=lz(u,g));(F.caja(u-a_/2,w+.0,0,u+a_/2,w+.55,.10,b if (q+g)%2 else T(c,1.04),sin='BN') if calle and t=='aula' else 0)
    if not calle or L<1.3:return
    if t=='clasi':
        for q in range(nb+1):u=min(L-.16,max(.16,q*a_));F.caja(u-.16,.6,0,u+.16,H-.1,.13,b,sin='BN')
    F.caja(0,H-.16,0,L,H+.13,.34,b,sin='BN');F.caja(0,y,-.2,L,y+.45,.03,T(c,1.03),'revoco',sin='B',ca=b);u=(pu_+.5)*a_
    if t=='clasi' and L>3.6:F.cara([(L/2-1.7,y+.45,.05),(L/2+1.7,y+.45,.05),(L/2,y+1.35,.05),(L/2,y+1.35,.05)],c,'revoco',1);[F.cara([(L/2-s*1.85,y+.42,.14),(L/2,y+1.4,.14),(L/2,y+1.56,.14),(L/2-s*1.85,y+.58,.14)],b,'liso',1) for s in(-1,1)]
    elif t=='vidrio':F.caja(u-1.3,2.62,0,u+1.3,2.82,1.1,b,'metal',sin='N')
    else:F.caja(u-1.2,2.6,0,u+1.2,2.78,.9,b,sin='N')
    if L>3.6 and hh(53+j)<.6: # banderas en el balcon
        F.cil(u,.5,.045,y+.4,y+2.5,'e8e8ec','metal',5);[F.cara([(u+.05,y+1.75+h0,.5),(u+1.1,y+1.68+h0,.62),(u+1.1,y+1.68+h1,.62),(u+.05,y+1.75+h1,.5)],T(k_,.72 if al else 1.),'tela' if 0 else 'liso',1) for h0,h1,k_ in((0,.18,'c83434'),(.18,.52,'f4c43c'),(.52,.7,'c83434'))]
def barrio(F,L,n,H,H1,hf,f,c,bl,al,hh,j,li,libre,pu_): # bloques y casas bajas; una ficha por tipo
    b=tb(f['b']) if not al else T((int(rgb(f['b'])[0]*.66),int(rgb(f['b'])[1]*.62),int(rgb(f['b'])[2]*.80)));t=f['t'];P_=t in PI;nb=max(1,int(round(L/2.05)));a_=L/nb;calle=li>.5;m='ladrillo' if f['lad'] else 'revoco';r_=lambda u,k:hsh(F(u,0)[0]*5+k*3,F(u,0)[2]*5-k,j+19);lz=lambda u,g:int(40+r_(u,g)*200) if r_(u,g+9)<.58 else 0
    W=min(1.46,a_-.3);k0=int(hh(16)*3);tien=P_ and calle and hh(13)<.5
    # planta baja
    if t=='azul' and calle:
        q=max(1,int(round(L/1.5)));[F.h('fris',(i+.5)*L/q,y,L/q,.42,.06,rec=(0,1-3/5+.005,1,1-2/5-.005)) for i in range(q) for y in(.0,.40)];F.caja(0,.82,0,L,.92,.09,b,sin='BN')
    else:F.caja(0,-.3,0,L,.55 if P_ else .85,.06,b if t in('cubo','terra','porche') else T(c,.66),'revoco',sin='BN')
    for q in range(nb):
        u=(q+.5)*a_
        if libre(u)>.6:continue
        if tien and q!=pu_:e=(k0*2+q//2)%6;F.h(f't_esc{e}',u,0,min(1.95,a_-.05),2.6,luz=230);(rotulo(F,q*a_+.1,(q+1)*a_-.1,2.58,int(hh(61+j)*30+q*7)%30,al) if r_(u,3)<.6 else 0)
        elif q==pu_ or nb==1:F.h('p_por' if P_ else f'r_pue{int(hh(21)*4)}',u,0,luz=150);F.caja(u-.95,2.5,0,u+.95,2.64,.75 if t!='cubo' else .3,b,sin='N')
        elif r_(u,1)<(.35 if P_ else .18):F.h(f'gar{int(r_(u,2)*3)}',u,0,min(a_-.1,1.9))
        else:F.h(f'r_ven{3+int(r_(u,4)*2)}',u,.06,W,2.4,luz=lz(u,0))
    if t=='porche' and calle and nb>1:
        u=(pu_+.5)*a_;F.caja(u-1.2,2.5,0,u+1.2,2.68,1.25,b);[F.cil(u+s*1.08,1.12,.09,0,2.5,b,'liso',6) for s in(-1,1)];balaustre(F,u-1.2,u+1.2,2.68,.6,1.2,b)
    # pisos
    for g in range(1,n):
        y=H1+(g-1)*hf
        if calle:F.caja(0,y-.1,0,L,y+.04,.07,b if t!='terr' else T(c,.9),sin='BN')
        for q in range(nb):
            u=(q+.5)*a_;s=q%2==int(hh(29)*2)
            if libre(u)>y+.6:continue
            if not calle:F.h(f'r_ven{int(r_(u,g)*3)}',u,y-.02,W,2.4,luz=lz(u,g));continue
            if t=='terr':F.h(f'p_ter{k0}',u,y+.05,min(1.9,a_-.1),2.3,luz=lz(u,g));F.caja(q*a_-.06 if q else 0,y,0,q*a_+.06,y+hf-.12,.86,T(c,.96),'revoco',sin='BN')
            elif t=='marco':
                if s or nb==1:F.h(f'p_ter{k0}',u,y+.1,W,2.2,luz=lz(u,g));w=W/2+.14;F.caja(u-w-.1,y+.02,0,u-w+.04,y+hf-.28,.5,b,sin='BN');F.caja(u+w-.04,y+.02,0,u+w+.1,y+hf-.28,.5,b,sin='BN');F.caja(u-w-.1,y+hf-.34,0,u+w+.1,y+hf-.2,.5,b,sin='N');F.caja(u-w-.1,y-.04,0,u+w+.1,y+.1,.5,b,sin='N');F.h('bar1',u,y+.1,2*w-.05,.85,.47,rec=(0,0,1,.4))
                else:F.h(f'r_ven{k0}',u,y-.02,W,2.4,luz=lz(u,g))
            elif t=='torre':
                if s and nb>1:F.h(f'p_ter{k0}',u,y+.06,min(1.9,a_-.1),2.3,luz=lz(u,g));F.caja(q*a_+.1,y-.1,0,(q+1)*a_-.1,y+.9,.72,b,'revoco',sin='N',ca=T(c,.9))
                else:F.h(f'r_ven{k0}',u,y-.02,W,2.4,luz=lz(u,g))
            elif t=='galer':
                if s or nb==1:F.caja(q*a_+.06,y-.08,0,(q+1)*a_-.06,y+.8,.6,c,'revoco',sin='N');F.caja(q*a_+.06,y+.8,0,(q+1)*a_-.06,y+hf-.12,.6,b,'metal',sin='NB');F.h('mir',u,y+.78,a_-.14,hf-.95,.62,lz(u,g),rec=(0,.35,1,1))
                else:F.h(f'r_ven{k0}',u,y-.02,W,2.4,luz=lz(u,g))
            elif t=='celos':
                if q==nb//2 and nb>2:
                    for v in range(3):
                        for w in range(3):F.caja(u-.72+w*.5,y+.25+v*.72,.0,u-.72+w*.5+.44,y+.25+v*.72+.56,.02+.0,T(c,.45),sin='BNOEA')
                    F.caja(u-.95,y-.1,0,u-.80,y+hf-.1,.3,b,sin='BN');F.caja(u+.80,y-.1,0,u+.95,y+hf-.1,.3,b,sin='BN')
                else:F.h(f'r_ven{k0}',u,y+.02,W,2.4,luz=lz(u,g));F.caja(u-W/2,y+.06,0,u+W/2,y+.55,.05,b if (q+g)%2 else T(c,.84),sin='BN')
            elif t=='banda':F.h(f'r_ven{k0}',u,y+.05,a_-.04,2.3,luz=lz(u,g));F.caja(q*a_,y-.06,0,(q+1)*a_,y+.62,.14,b if g%2 else T(c,.98),sin='BN')
            elif t=='redon':
                if s or nb==1:
                    F.h(f'p_ter{k0}',u,y+.06,W,2.3,luz=lz(u,g));R=a_/2-.08;A=[(-np.cos(i/6*np.pi)*R,np.sin(i/6*np.pi)*.85) for i in range(7)]
                    for p,q_ in zip(A,A[1:]):F.cara([(u+p[0],y-.12,p[1]),(u+q_[0],y-.12,q_[1]),(u+q_[0],y+.82,q_[1]),(u+p[0],y+.82,p[1])],b if g%2 else T(c,1.02),'revoco',1);F.cara([(u+p[0],y+.02,p[1]),(u+q_[0],y+.02,q_[1]),(u,y+.02,0),(u,y+.02,0)],T(c,.85),'liso')
                else:F.h(f'r_ven{k0}',u,y-.02,W,2.4,luz=lz(u,g))
            elif t=='terra' and q==nb//2:F.h(f'p_ter{k0}',u,y+.06,W,2.3,luz=lz(u,g));cs.balcon(F,u,y+.06,min(a_,1.9),1,b)
            else:F.h(f'r_ven{int((r_(u,g)*3+k0)%3)}',u,y-.02,W,2.4,luz=lz(u,g));(F.caja(u-W/2,y+.52,0,u+W/2,y+.62,.24,b,sin='BN') if t!='cubo' else 0)
            if r_(u,g+20)>.84:F.caja(u+W/2-.1,y+.15,0,u+W/2+.36,y+.52,.34,'dcd8d0','metal',sin='N')
            elif r_(u,g+20)<.10 and t in('terr','torre','terra'):F.h('sab%d'%int(r_(u,5)*2),u,y+.1,1.2,.8,.9) if 'sab0' in HUE else 0
        if t=='terr' and calle:F.caja(0,y-.12,0,L,y+.03,.88,T(c,.95),sin='N');F.caja(.0,y+.03,.80,L,y+.86,.9,b if (g+int(hh(5)*2))%2 or hh(6)<.5 else T(c,1.02),'revoco',sin='B')
    # remate
    if not calle or L<1.3:return
    y=H+.13;F.caja(0,H-.12,0,L,H+.13,.3 if P_ else .18,b,sin='BN')
    if t in('terr','banda','galer'):F.caja(0,y,-.2,L,y+.5,.02,T(c,.97),'revoco',sin='B',ca=b);F.cil(L/2,-.1,.05,y+.5,y+1.,'8c8c90','metal',4) if hh(50)<.3 else 0
    elif t in('torre','marco','redon'):F.caja(0,y,-.2,L,y+.45,.02,c,m,sin='B',ca=b);u=(pu_+.5)*a_;F.caja(u-1.1,y+.3,-.3,u+1.1,y+1.1,.06,b,'revoco',sin='B')
    elif t=='celos':F.caja(0,y,-.2,L,y+.4,.02,c,'revoco',sin='B',ca=b);u=(nb//2+.5)*a_;F.caja(u-.95,y,-.3,u+.95,y+1.2,.3,b,'revoco',sin='B')
    elif t=='cubo':F.caja(0,y,-.2,L,y+.42,.04,b,'revoco',sin='B')
    elif t=='azul':
        for q in range(nb):F.caja((q+.5)*a_-.62,y,-.2,(q+.5)*a_+.62,y+.5,.02,c,'revoco',sin='B',ca=b);F.caja((q+.5)*a_-.3,y+.5,-.2,(q+.5)*a_+.3,y+.72,.02,b,sin='B')
    elif t=='porche':balaustre(F,.1,L-.1,y,.6,0.,b);[F.caja(u-.12,y,-.2,u+.12,y+.78,.08,b,sin='B') for u in(.13,L-.13)]
    else:F.caja(0,y,-.2,L,y+.3,.02,c,'revoco',sin='B',ca=b);F.h('bar1',L/2,y+.3,L,.6,-.05,rec=(0,0,min(1,L/3),.4))
HUE=json.load(open(A_+'/../game/gfx3/huecos.json'))['c']
