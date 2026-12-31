"""Dibuja todos los fotogramas y los guarda por capas. rodaje.py [desde hasta] (segundos) ; se puede repetir solo un trozo."""
from imagen import *
from multiprocessing import Pool
import time,zlib
O=os.environ.get('SOB','/tmp/claude-0/s/191856514490/scratchpad/sob/')+'f/'
def hace(i):
    c=rueda_(i);b=zlib.compress(b''.join(x.tobytes() for x in c),1);open(O+f'{i:04d}.t','wb').write(b);os.replace(O+f'{i:04d}.t',O+f'{i:04d}.z');return i
def lee(i):
    b=np.frombuffer(zlib.decompress(open(O+f'{i:04d}.z','rb').read()),np.uint8);n=W*H*3;h=H//4;w=W//4;return b[:n].reshape(H,W,3),b[n:2*n].reshape(H,W,3),b[2*n:2*n+W*H].reshape(H,W),b[2*n+W*H:].reshape(h,w,3)
if __name__=='__main__':
    os.makedirs(O,exist_ok=True);a,b=(float(sys.argv[1]),float(sys.argv[2])) if len(sys.argv)>2 else (0,DUR);I=[i for i in range(int(np.ceil(a*FPS-1e-6)),min(NF,int(np.ceil(b*FPS-1e-6)))) if len(sys.argv)>2 or not os.path.exists(O+f'{i:04d}.z')];t=time.time()
    [set_(s) for s in('cal','pas','ofi','fie')]
    with Pool(int(os.environ.get('PROC','4'))) as p:
        for k,i in enumerate(p.imap(hace,I,4)):
            if k%48==47:print(i,k+1,len(I),'%.2f s/f'%((time.time()-t)/(k+1)),flush=True)
    print('hecho',len(I),'%.0f s'%(time.time()-t))
