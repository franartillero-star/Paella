"""Carga de la malla base CC0 de MakeHuman, sus "targets" morfologicos y pesos."""
import numpy as np, json, os, functools
MH=os.environ.get('MH','/opt/w/src/makehuman/makehuman/data')
@functools.lru_cache(None)
def base():
    V=[];VT=[];F=[];FT=[];G=[];g='';names=[]
    for l in open(f'{MH}/3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': V.append([float(x) for x in p[1:4]])
        elif p[0]=='vt': VT.append([float(x) for x in p[1:3]])
        elif p[0]=='g': g=p[1]; names.append(g) if g not in names else None
        elif p[0]=='f':
            q=[x.split('/') for x in p[1:]]
            if len(q)==3: q.append(q[2])
            F.append([int(x[0])-1 for x in q]);FT.append([int(x[1])-1 for x in q]);G.append(names.index(g))
    return dict(V=np.array(V),VT=np.array(VT),F=np.array(F),FT=np.array(FT),G=np.array(G),names=names)
@functools.lru_cache(None)
def target(path):
    f=f'{MH}/targets/{path}.target'; I=[];D=[]
    for l in open(f):
        if l[0]=='#': continue
        p=l.split()
        if len(p)==4: I.append(int(p[0]));D.append([float(x) for x in p[1:]])
    return np.array(I,int),np.array(D).reshape(-1,3)
def apply(V,path,w):
    if abs(w)<1e-6: return
    i,d=target(path); V[i]+=d*w
@functools.lru_cache(None)
def weights():
    w=json.load(open(f'{MH}/rigs/default_weights.mhw'))['weights'];return w
@functools.lru_cache(None)
def skel():
    return json.load(open(f'{MH}/rigs/default.mhskel'))
