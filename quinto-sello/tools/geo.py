import os;GEO=os.environ.get('GEO',os.path.dirname(os.path.abspath(__file__))+'/geo');os.makedirs(GEO,exist_ok=True)
import pyarrow.parquet as pq,pyarrow.fs as fs,pyarrow as pa,sys,os,json
from concurrent.futures import ThreadPoolExecutor as T
from shapely import wkb
th,ty=sys.argv[1:3];B=(-2.975,35.262,-2.918,35.325)
px=dict(host='127.0.0.1')
from urllib.parse import urlparse
u=urlparse(os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy'))
S=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options={'scheme':'http','host':u.hostname,'port':u.port},tls_ca_file_path='/root/.ccr/ca-bundle.crt')
F=[f.path for f in S.get_file_info(fs.FileSelector(f'overturemaps-us-west-2/release/2026-12-16.0/theme={th}/type={ty}')) if f.size]
def hit(p):
    f=pq.ParquetFile(S.open_input_file(p));m=f.metadata;ix={m.row_group(0).column(i).path_in_schema:i for i in range(m.num_columns)}
    R=[]
    for g in range(m.num_row_groups):
        r=m.row_group(g);s=[r.column(ix['bbox.'+k]).statistics for k in('xmin','xmax','ymin','ymax')]
        if s[0].min<=B[2] and s[1].max>=B[0] and s[2].min<=B[3] and s[3].max>=B[1]:R.append(g)
    return p,R
with T(24) as t:H=[x for x in t.map(hit,F) if x[1]]
print(th,ty,len(F),H,flush=True);out=[]
for p,R in H:
    f=pq.ParquetFile(S.open_input_file(p))
    for g in R:
        for r in f.read_row_group(g).to_pylist():
            b=r['bbox']
            if b['xmin']<=B[2] and b['xmax']>=B[0] and b['ymin']<=B[3] and b['ymax']>=B[1]:
                r['geometry']=wkb.loads(r['geometry']).wkt;out.append(r)
json.dump(out,open(f'{GEO}/{ty}.json','w'),default=str,ensure_ascii=False);print(ty,len(out))
