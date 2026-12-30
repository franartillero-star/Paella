"""Retratos grandes (seleccion, dialogos, intro de supers): 4 expresiones por luchador -> ui/r_<id>.png (indices, 4 en fila) usando paleta propia."""
import sys,bake;from bake import *
bake.PM,bake.W,bake.H=300,230,220
def one(cid):
    fs=[];q=dict(lh=[.22,1.02,.34],rh=[-.24,1.0,.30])
    for e,k in(('serio',dict(hr=[-20,2,0],hd=[-10,0,0],sp=[-2,6,0])),('grito',dict(hr=[-30,6,0],hd=[-14,-6,0],sp=[-8,14,0],rh=[-.40,1.42,.30],re=[-1,-.6,-.2])),('feliz',dict(hr=[-10,0,0],hd=[-4,4,4],sp=[2,2,0])),('dolor',dict(hr=[-20,0,0],hd=[8,18,10],sp=[10,-6,4]))):fs.append(fr({**BASE,**{a:np.array(b,float) for a,b in {**q,**k}.items()}},e,e,4))
    for f in fs:f['yaw']=38
    m,A=render2(cid+'_r',cid,fs);P,_=px.palette(A);PT=(P,_);keep=json.load(open(f'/opt/m/glb/{cid}.json'))['keep'];o=np.zeros((220,230*4),np.uint8)
    for i in range(4):o[:,i*230:i*230+230]=px.shade(A[i,0],A[i,1],PT)
    o[o==1]=1;Image.fromarray(o).save(f'{UI}r_{cid}.png');rows=[px.ramp(q) for q in alts(P,keep)];Image.fromarray(np.stack(rows)).save(f'{UI}r_{cid}_pal.png')
    v=rows[0][o];Image.fromarray(v).save(f'/opt/m/r_{cid}.png');print(cid,flush=True)
UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../game/ui/')
def render2(tag,glb,fr,off=1.10,pm=268,w=230,h=220):
    f=f'{T}/{tag}';json.dump(dict(bones=[b for b,_ in BONES],frames=fr),open(f+'.in.json','w'));r=subprocess.run(['xvfb-run','-a','godot','--audio-driver','Dummy','--path','/opt/m/spr','--fixed-fps','60','-s','shoot.gd','--',f'/opt/m/glb/{glb}.glb',f+'.in.json',f,str(pm),str(w),str(h),str(off)],capture_output=True,text=True)
    if not os.path.exists(f+'.json'):raise SystemExit(r.stdout[-400:]+r.stderr[-800:])
    return px.load(f)
if __name__=='__main__':
    for c in sys.argv[1:]:one(c)
