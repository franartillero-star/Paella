import numpy as np,sys
def load(f):
    L=open(f).read().split('\n');names=[];par=[];off=[];ch=[];st=[];i=0;end=False
    while True:
        p=L[i].split();i+=1
        if not p: continue
        if p[0] in('ROOT','JOINT'): names.append(p[1]);par.append(st[-1] if st else -1);st.append(len(names)-1);off.append(None);ch.append([])
        elif p[0]=='End': end=True
        elif p[0]=='OFFSET':
            if end: pass
            else: off[-1]=[float(x) for x in p[1:]]
        elif p[0]=='CHANNELS': ch[-1]=p[2:]
        elif p[0]=='}':
            if end: end=False
            else: st.pop()
        elif p[0]=='MOTION': break
    n=int(L[i].split()[1]);dt=float(L[i+1].split()[2]);D=np.array([[float(x) for x in l.split()] for l in L[i+2:i+2+n]]);return names,par,np.array(off),ch,D,dt
def rot(a,ax):
    a=np.radians(a);c,s=np.cos(a),np.sin(a);M=np.zeros(a.shape+(3,3));i=ax;j=(i+1)%3;k=(i+2)%3;M[...,i,i]=1;M[...,j,j]=c;M[...,k,k]=c;M[...,j,k]=-s;M[...,k,j]=s;return M
def fk(b):
    names,par,off,ch,D,dt=b;n=len(D);G=np.zeros((n,len(names),3,3));P=np.zeros((n,len(names),3));c=0
    for j in range(len(names)):
        R=np.tile(np.eye(3),(n,1,1));t=np.tile(off[j],(n,1))
        for q in ch[j]:
            v=D[:,c];c+=1
            if q[1:]=='position': t[:,'XYZ'.index(q[0])]=v
            else: R=R@rot(v,'XYZ'.index(q[0]))
        if par[j]<0: G[:,j]=R;P[:,j]=t
        else: G[:,j]=G[:,par[j]]@R;P[:,j]=P[:,par[j]]+np.einsum('nij,nj->ni',G[:,par[j]],t)
    return names,G,P,dt
if __name__=='__main__':
    for c in sys.argv[1:]:
        s,t=c.split('_');b=load(__import__('os').environ.get('CMU','/opt/w/src/cmu')+f'/data/{int(s):03d}/{c}.bvh');n,G,P,dt=fk(b);I=n.index;P=P*.056444
        hip=P[:,0];o=[]
        for lab,e,r in(('RH','RightHand','RightArm'),('LH','LeftHand','LeftArm'),('RF','RightFoot','RightUpLeg'),('LF','LeftFoot','LeftUpLeg')):
            v=np.linalg.norm(np.gradient(P[:,I(e)]-hip,axis=0),axis=1)/dt;ext=np.linalg.norm(P[:,I(e)]-P[:,I(r)],axis=1)
            pk=[i for i in range(8,len(v)-8) if v[i]==v[i-8:i+9].max() and v[i]>(3.4 if 'H' in lab else 5.0)];o.append(lab+':'+' '.join(f'{i}({v[i]:.1f},y{P[i,I(e),1]:.1f})' for i in pk[:26]))
        print(c,'frames',len(P),'dt',round(dt,4),'hipY %.2f-%.2f'%(hip[:,1].min(),hip[:,1].max()),*o,sep='\n  ')
