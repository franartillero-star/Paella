"""Hojas de personajes 2.0: gfx/p_*.png (celda 48x54, 5 direcciones) y w_*.png (arma, celda 96x96, 4 niveles x 5 direcciones). uso: gente2.py [nombres]"""
import sys,os,json;from multiprocessing import Pool
from figuras import *
from fichas import F
from poses import *
G=os.path.dirname(os.path.abspath(__file__))+'/../game/gfx/';HE=('fran','jose','joserra','nacho','joaquin');W,H,OX,OY=48,54,24,48;AW,AH,AX,AY=96,96,48,66;CONARMA=('a1','a2','a3','car','maz')
def cuadros(A):
    o={};n=0;L=[]
    for k,v in A.items():o[k]=[n,len(v)];n+=len(v);L+=[(k,q) for q in v]
    return o,L
def hoja(nom):
    s=F[nom];h=nom in HE;A=anima(nom) if h else anima_gente();o,L=cuadros(A);im=np.zeros((H*5,W*len(L),4),np.uint8)
    for i,(k,q) in enumerate(L):
        for d in range(5):
            q2={a:b for a,b in q.items() if a!='arma'};
            if h:s['ram'].update(ARM)
            im[d*H:(d+1)*H,i*W:(i+1)*W]=figura(s,q2,0 if k in('ens','cai') else d,W,H,OX,OY)[0]
    Image.fromarray(im).save(G+'p_%s.png'%nom,optimize=True)
    if h:
        F_=[(i,k,q) for i,(k,q) in enumerate(L) if k in CONARMA];wi=np.zeros((AH*20,AW*len(F_),4),np.uint8)
        for n in range(4):
            LL=[q for k,q in cuadros(anima(nom,n+1))[1] if k in CONARMA]
            for j,q in enumerate(LL):
                for d in range(5):
                    e=persona(s,q);a,mk,pr=pixela(e,s['ram'],AW,AH,AX,AY,-d*np.pi/4,.45,4,peso={**PESO,**{k:2.6 for k in('hoj','lev','qui','mad','gar','fle')}});idx=[e.M.index(m)+1 for m in ARM if m in e.M and m not in('esm','esr')];w=np.isin(mk,idx);
                    v=w.copy()
                    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):v|=des(w,dy,dx)&(mk==0)
                    a[~v]=0;wi[(n*5+d)*AH:(n*5+d+1)*AH,j*AW:(j+1)*AW]=a
        Image.fromarray(wi).save(G+'w_%s.png'%nom,optimize=True);return nom,o,[len(L),[i for i,_,_ in F_]]
    return nom,o,[len(L)]
if __name__=='__main__':
    N=sys.argv[1:] or list(F)
    with Pool(4) as p:R_=p.map(hoja,N,1)
    J={'heroe':next((o for n,o,_ in R_ if n in HE),None),'arma':next((x[1][0] for n,o,x in R_ if n in HE),None),'gente':next((o for n,o,_ in R_ if n not in HE),None)}
    if len(N)==len(F):json.dump(J,open(G+'gente.json','w'))
    print(J)
