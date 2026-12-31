"""Hojas de contacto de toda la pelicula: hojas.py paso [desde hasta]"""
from imagen import *
from multiprocessing import Pool
O='/tmp/claude-0/s/191856514490/scratchpad/cena/hj/'
def uno(t):
    c=rueda_(int(round(t*FPS)),1);x=Image.fromarray((np.clip(compone(c),0,1)*255).astype(np.uint8)).resize((384,216),Image.BOX);ImageDraw.Draw(x).text((3,2),f'{t:.1f}',fill=(255,255,0));return x
if __name__=='__main__':
    p=float(sys.argv[1]);a,b=(float(sys.argv[2]),float(sys.argv[3])) if len(sys.argv)>3 else (0,DUR)
    ts=np.arange(a+p/2,b,p)
    with Pool(4) as q:
        for k,im in enumerate(q.imap(uno,ts,2)):
            if k%25==0:h=Image.new('RGB',(1920,1080))
            h.paste(im,(k%5*384,k%25//5*216))
            if k%25==24 or k==len(ts)-1:h.save(O+f'h{k//25:02d}.jpg',quality=88)
