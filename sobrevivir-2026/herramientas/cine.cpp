// Camara de cine para las figuras del escultor de Quinto Sello: perspectiva, luces de color con sombra suave, cristal, gafas que reflejan, bocas articuladas y tono por rampas de pixel art.
// g++ -O3 -march=native -ffast-math -shared -fPIC
#include <immintrin.h>
#include <math.h>
#include <string.h>
#include <stdlib.h>
#include <vector>
#include <algorithm>
typedef __m512 F;typedef __mmask16 M;typedef __m512i I;
struct P{float t,mat,grp,k,c[3],m[9],p[4],a[3],b[3],obj,fl;}; // 28 floats. fl: 1 no da sombra, 2 cristal
struct Mt{float r[8][3];float n,gloss,refl,emi,tex,tmode,tsc,piel;}; // 32 floats
struct Lz{float p[3],c[3],rad,som,wrap,dura;}; // 10 floats
struct Bo{float obj,c[3],R[9],z,abre,ancho,sonr,dien,leng,tor,barba,labio;}; // 22 floats
struct Tx{const float*d;int w,h;};
#define V1(x) _mm512_set1_ps(x)
#define MIN _mm512_min_ps
#define MAX _mm512_max_ps
#define ABS _mm512_abs_ps
#define SQ _mm512_sqrt_ps
#define LT(a,b) _mm512_cmp_ps_mask(a,b,_CMP_LT_OQ)
#define SEL(m,a,b) _mm512_mask_blend_ps(m,b,a)
static inline F rsq(F x){return SQ(x);}
static inline F cl(F x,F a,F b){return MIN(MAX(x,a),b);}
static inline F sd(const P&q,F x,F y,F z){
  int t=(int)q.t;const F O=V1(0);
  if(t==1){float bx=q.b[0]-q.a[0],by=q.b[1]-q.a[1],bz=q.b[2]-q.a[2],i=1.f/(bx*bx+by*by+bz*bz+1e-6f);F px=x-V1(q.a[0]),py=y-V1(q.a[1]),pz=z-V1(q.a[2]);
    F h=cl((px*V1(bx)+py*V1(by)+pz*V1(bz))*V1(i),O,V1(1));px=px-V1(bx)*h;py=py-V1(by)*h;pz=pz-V1(bz)*h;return SQ(px*px+py*py+pz*pz)-(V1(q.p[0])+V1(q.p[1]-q.p[0])*h);}
  F dx=x-V1(q.c[0]),dy=y-V1(q.c[1]),dz=z-V1(q.c[2]);const float*m=q.m;
  F lx=V1(m[0])*dx+V1(m[1])*dy+V1(m[2])*dz,ly=V1(m[3])*dx+V1(m[4])*dy+V1(m[5])*dz,lz=V1(m[6])*dx+V1(m[7])*dy+V1(m[8])*dz;F e=V1(q.b[0]);
  if(t==0){F ix=V1(1/q.p[0]),iy=V1(1/q.p[1]),iz=V1(1/q.p[2]);F a=lx*ix,b=ly*iy,c=lz*iz;F k0=SQ(a*a+b*b+c*c);a=a*ix;b=b*iy;c=c*iz;F k1=SQ(a*a+b*b+c*c)+V1(1e-6f);return k0*(k0-V1(1))/k1*e;}
  if(t==2){F r=V1(q.p[3]),a=ABS(lx)-V1(q.p[0])+r,b=ABS(ly)-V1(q.p[1])+r,c=ABS(lz)-V1(q.p[2])+r;F A=MAX(a,O),B=MAX(b,O),C=MAX(c,O);return (SQ(A*A+B*B+C*C)+MIN(MAX(a,MAX(b,c)),O)-r)*e;}
  if(t==3){float h=q.p[2],s=1.f/sqrtf(1.f+(q.p[1]-q.p[0])*(q.p[1]-q.p[0])/(4*h*h));F f=cl((ly+V1(h))*V1(.5f/h),O,V1(1)),r=V1(q.p[0])+V1(q.p[1]-q.p[0])*f;F a=SQ(lx*lx+lz*lz)-r,b=ABS(ly)-V1(h);F A=MAX(a,O),B=MAX(b,O);return ((SQ(A*A+B*B)+MIN(MAX(a,b),O))*V1(s)-V1(q.p[3]))*e;}
  if(t==4){F a=SQ(lx*lx+lz*lz)-V1(q.p[0]);return (SQ(a*a+ly*ly)-V1(q.p[1]))*e;}
  return V1(1e9f);
}
static inline F mapa(const P*L,const int*ix,int n,F x,F y,F z,I*wi){
  F best=V1(1e9f);I bi=_mm512_set1_epi32(-1);int i=0;
  while(i<n){float g=L[ix[i]].grp;F d=V1(1e9f),dn=d;I m=bi;
    while(i<n&&L[ix[i]].grp==g){const P&q=L[ix[i]];F e=sd(q,x,y,z);
      if(q.k<0)d=MAX(d,V1(0)-e);
      else{if(wi){M l=LT(e,dn);dn=SEL(l,e,dn);m=_mm512_mask_set1_epi32(m,l,ix[i]);}
        if(q.k>0){F K=V1(q.k),h=MAX(K-ABS(d-e),V1(0))/K;d=MIN(d,e)-h*h*V1(q.k*.25f);}else d=MIN(d,e);}
      i++;}
    if(wi){M l=LT(d,best);bi=_mm512_mask_mov_epi32(bi,l,m);best=SEL(l,d,best);}else best=MIN(best,d);
  }
  if(wi)*wi=bi;return best;
}
static inline float dot(const float*a,const float*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static inline float cf(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){x=cf((x-a)/(b-a),0,1);return x*x*(3-2*x);}
#define G 36
struct Rej{std::vector<int> c[G*G];float o[3];};
static void dcel(int i,float fx,float fy,float*d){int x=i%G,y=i/G;float u=(x+fx)/G*2-1,v=(y+fy)/G*2-1;float z=1-fabsf(u)-fabsf(v);if(z<0){float a=(1-fabsf(v))*(u<0?-1:1),b=(1-fabsf(u))*(v<0?-1:1);u=a;v=b;}float l=1/sqrtf(u*u+v*v+z*z);d[0]=u*l;d[1]=-z*l;d[2]=v*l;}
static int celda(float x,float y,float z){float s=1/(fabsf(x)+fabsf(y)+fabsf(z)+1e-9f);float u=x*s,v=z*s;if(y>0){float a=(1-fabsf(v))*(u<0?-1:1),b=(1-fabsf(u))*(v<0?-1:1);u=a;v=b;}int i=(int)cf((u*.5f+.5f)*G,0,G-1),j=(int)cf((v*.5f+.5f)*G,0,G-1);return j*G+i;}
struct Esf{float x,y,z,r;};
static void rejilla(Rej&R,const P*L,const Esf*b,int n,const float*o){
  memcpy(R.o,o,12);static float D[G*G][4];static bool ok=false;
  if(!ok){for(int i=0;i<G*G;i++){dcel(i,.5f,.5f,D[i]);float w=0;for(int k=0;k<4;k++){float e[3];dcel(i,k&1?1.f:0.f,k&2?1.f:0.f,e);w=std::max(w,acosf(cf(dot(e,D[i]),-1,1)));}D[i][3]=w*1.05f;}ok=true;}
  for(int i=0;i<G*G;i++)R.c[i].clear();
  for(int j=0;j<n;j++){if(((int)L[j].fl)&3)continue;float v[3]={b[j].x-o[0],b[j].y-o[1],b[j].z-o[2]},l=sqrtf(dot(v,v)),r=b[j].r;if(l>400)continue;
    if(l<=r){for(int i=0;i<G*G;i++)R.c[i].push_back(j);continue;}float a=asinf(r/l),il=1/l;v[0]*=il;v[1]*=il;v[2]*=il;
    for(int i=0;i<G*G;i++){float w=a+D[i][3];if(w>3.1f||dot(v,D[i])>cosf(w))R.c[i].push_back(j);}}
}
struct Env{float d[3],u[3],v[3],a,b,c[3];}; // rectangulos de luz que se ven reflejados: 14 floats
static void entorno(const Env*E,int ne,const float*r,float*o){o[0]=o[1]=o[2]=0;for(int i=0;i<ne;i++){float w=dot(r,E[i].d);if(w<=.05f)continue;float x=dot(r,E[i].u)/w/E[i].a,y=dot(r,E[i].v)/w/E[i].b;if(fabsf(x)<1&&fabsf(y)<1&&(fabsf(x)>.09f)&&(fabsf(y)>.09f))for(int k=0;k<3;k++)o[k]+=E[i].c[k];}}
extern "C" void rueda(const float*pr,int n,int W,int H,const float*cam,const float*lz,int nl,const float*mt,const float*bo,int nb,const float*env,int ne,const float**txd,const int*txs,const float*amb,float*out,float*dep,int*obj,int S){
  const P*L=(const P*)pr;const Lz*Q=(const Lz*)lz;const Mt*MT=(const Mt*)mt;const Bo*BO=(const Bo*)bo;const Env*EN=(const Env*)env;
  const float*O=cam,*Rr=cam+3,*Uu=cam+6,*Ff=cam+9;float foc=cam[12];// foc: pixeles por tangente
  std::vector<Esf> B(n);std::vector<int> all(n);int hay=0;
  for(int i=0;i<n;i++){const P&q=L[i];float r;int t=(int)q.t;Esf&e=B[i];if(((int)q.fl)&2)hay=1;
    if(t==1){e.x=(q.a[0]+q.b[0])*.5f;e.y=(q.a[1]+q.b[1])*.5f;e.z=(q.a[2]+q.b[2])*.5f;float d=0;for(int k=0;k<3;k++)d+=(q.a[k]-q.b[k])*(q.a[k]-q.b[k]);r=sqrtf(d)*.5f+std::max(q.p[0],q.p[1]);}
    else{e.x=q.c[0];e.y=q.c[1];e.z=q.c[2];r=t==0?std::max(q.p[0],std::max(q.p[1],q.p[2])):t==2?sqrtf(q.p[0]*q.p[0]+q.p[1]*q.p[1]+q.p[2]*q.p[2]):t==3?sqrtf(q.p[2]*q.p[2]+std::max(q.p[0],q.p[1])*std::max(q.p[0],q.p[1]))+q.p[3]:q.p[0]+q.p[1];}
    e.r=r+fabsf(q.k)*.5f+.05f;}
  static thread_local Rej RJ[3];int nr=0,qr[3];for(int l=0;l<nl&&nr<3;l++)if(Q[l].som>0){rejilla(RJ[nr],L,B.data(),n,Q[l].p);qr[nr++]=l;}
  const int T=16;std::vector<int> ti(n),wd(n),pk(n),ao(n),gl(n),su(n);std::vector<int> sello(n,-1);int sel=0;std::vector<float> tt(T*T);
  std::vector<int> pi_(W*H);std::vector<float> gt(W*H,1e9f),gn(W*H*3);
  auto dir=[&](float x,float y,float*d){float u=(x-W*.5f)/foc,v=-(y-H*.5f)/foc;for(int k=0;k<3;k++)d[k]=Ff[k]+Rr[k]*u+Uu[k]*v;float l=1/sqrtf(dot(d,d));for(int k=0;k<3;k++)d[k]*=l;};
  int nsub=S*S;
  for(int ty=0;ty<H;ty+=T)for(int tx=0;tx<W;tx+=T){
    float ax[3];dir(tx+T*.5f,ty+T*.5f,ax);float ca=1;for(int k=0;k<4;k++){float e[3];dir(tx+(k&1?T:0),ty+(k&2?T:0),e);ca=std::min(ca,dot(e,ax));}float sa=sqrtf(1-ca*ca);
    int nt=0,nw=0,ng=0;for(int i=0;i<n;i++){float v[3]={B[i].x-O[0],B[i].y-O[1],B[i].z-O[2]},a=dot(v,ax),r=B[i].r;if(a<-r)continue;float p=sqrtf(std::max(0.f,dot(v,v)-a*a));float d=p*ca-a*sa;if(d<r+6.5f){if(((int)L[i].fl)&2){if(d<r)gl[ng++]=i;}else{wd[nw++]=i;if(d<r)ti[nt++]=i;}}}
    // rayos: bloques de 16 muestras
    int px=16/nsub,bw=S==2?2:4,bh=S==2?2:4;
    for(int y0=ty;y0<ty+T&&y0<H;y0+=bh)for(int x0=tx;x0<tx+T&&x0<W;x0+=bw){
      alignas(64) float X[16],Y[16],Z[16];int j=0;float c[3]={0,0,0};
      for(int b=0;b<px;b++)for(int s=0;s<nsub;s++){float d[3];dir(x0+b%bw+(S==2?(.25f+.5f*(s&1)):.5f),y0+b/bw+(S==2?(.25f+.5f*(s>>1)):.5f),d);X[j]=d[0];Y[j]=d[1];Z[j]=d[2];for(int k=0;k<3;k++)c[k]+=d[k];j++;}
      float l=1/sqrtf(dot(c,c));for(int k=0;k<3;k++)c[k]*=l;float cc=1;for(int i=0;i<16;i++)cc=std::min(cc,X[i]*c[0]+Y[i]*c[1]+Z[i]*c[2]);float sc=sqrtf(std::max(0.f,1-cc*cc))+1e-4f;
      auto corre=[&](const int*lis,int nl_,F&t,I&w,M&hit){int np=0;float t0=1e9f;for(int u=0;u<nl_;u++){int i=lis[u];float v[3]={B[i].x-O[0],B[i].y-O[1],B[i].z-O[2]},a=dot(v,c),r=B[i].r;float p=sqrtf(std::max(0.f,dot(v,v)-a*a));if(p<r+a*sc+.02f){pk[np++]=i;t0=std::min(t0,a-r-.1f);}}
        t=V1(std::max(2.f,t0));hit=0;w=_mm512_set1_epi32(-1);if(!np)return;M act=0xffff;F dx=_mm512_load_ps(X),dy=_mm512_load_ps(Y),dz=_mm512_load_ps(Z),ox=V1(O[0]),oy=V1(O[1]),oz=V1(O[2]);
        for(int s=0;s<96&&act;s++){I q;F d=mapa(L,pk.data(),np,ox+dx*t,oy+dy*t,oz+dz*t,&q);M h=LT(d,t*V1(.00022f))&act;hit|=h;w=_mm512_mask_mov_epi32(w,h,q);act&=~h;t=_mm512_mask_add_ps(t,act,t,d*V1(s<60?.93f:.8f));act&=LT(t,V1(900.f));if(s==95){M h2=LT(d,V1(.35f))&act;hit|=h2;w=_mm512_mask_mov_epi32(w,h2,q);}}};
      F t;I w;M h;corre(ti.data(),nt,t,w,h);alignas(64) float ta[16];alignas(64) int wa[16];_mm512_store_ps(ta,t);_mm512_store_si512(wa,w);
      for(int b=0;b<px;b++){int x=x0+b%bw,y=y0+b/bw;if(x>=W||y>=H)continue;int bs=-1,bv=-1;for(int s=0;s<nsub;s++){int k=b*nsub+s;if(!(h>>k&1))continue;int v=0;for(int u=0;u<nsub;u++){int q=b*nsub+u;if((h>>q&1)&&L[wa[q]].mat==L[wa[k]].mat&&L[wa[q]].obj==L[wa[k]].obj)v++;}if(v>bv||(v==bv&&ta[k]<ta[bs])){bv=v;bs=k;}}
        int o=y*W+x;if(bs<0){pi_[o]=-1;dep[o]=1e4f;}else{pi_[o]=wa[bs];dep[o]=ta[bs];}
        // direccion usada, para recomponer el punto
        if(bs>=0){out[o*3]=X[bs];out[o*3+1]=Y[bs];out[o*3+2]=Z[bs];}}
      if(ng){F t2;I w2;M h2;corre(gl.data(),ng,t2,w2,h2);if(h2){alignas(64) float tb[16];alignas(64) int wb[16];_mm512_store_ps(tb,t2);_mm512_store_si512(wb,w2);
          F dx=_mm512_load_ps(X),dy=_mm512_load_ps(Y),dz=_mm512_load_ps(Z),x=V1(O[0])+dx*t2,y=V1(O[1])+dy*t2,z=V1(O[2])+dz*t2;int np=0;for(int u=0;u<ng;u++)pk[np++]=gl[u];F e=V1(.05f);
          F nx=mapa(L,pk.data(),np,x+e,y,z,0)-mapa(L,pk.data(),np,x-e,y,z,0),ny=mapa(L,pk.data(),np,x,y+e,z,0)-mapa(L,pk.data(),np,x,y-e,z,0),nz=mapa(L,pk.data(),np,x,y,z+e,0)-mapa(L,pk.data(),np,x,y,z-e,0);F k=V1(1)/(SQ(nx*nx+ny*ny+nz*nz)+V1(1e-9f));alignas(64) float a0[16],a1[16],a2[16];_mm512_store_ps(a0,nx*k);_mm512_store_ps(a1,ny*k);_mm512_store_ps(a2,nz*k);
          for(int b=0;b<px;b++){int xx=x0+b%bw,yy=y0+b/bw,o=yy*W+xx,v=0,q=-1;if(xx>=W||yy>=H)continue;for(int s=0;s<nsub;s++){int k2=b*nsub+s;if(h2>>k2&1){v++;q=k2;}}if(v*2>=nsub&&tb[q]<dep[o]){gt[o]=tb[q];gn[o*3]=a0[q];gn[o*3+1]=a1[q];gn[o*3+2]=a2[q];}}}}
    }
    // luz: bloques de 4x4 pixeles
    for(int y0=ty;y0<ty+T&&y0<H;y0+=4)for(int x0=tx;x0<tx+T&&x0<W;x0+=4){
      alignas(64) float X[16],Y[16],Z[16],DX[16],DY[16],DZ[16];int id[16];float c[3]={0,0,0};int v=0,o1=-1;
      for(int j=0;j<16;j++){int x=std::min(W-1,x0+j%4),y=std::min(H-1,y0+j/4),o=y*W+x;id[j]=pi_[o];if(id[j]<0)continue;DX[j]=out[o*3];DY[j]=out[o*3+1];DZ[j]=out[o*3+2];X[j]=O[0]+DX[j]*dep[o];Y[j]=O[1]+DY[j]*dep[o];Z[j]=O[2]+DZ[j]*dep[o];c[0]+=X[j];c[1]+=Y[j];c[2]+=Z[j];v++;o1=j;}
      if(!v){for(int j=0;j<16;j++){int x=x0+j%4,y=y0+j/4;if(x<W&&y<H){int o=y*W+x;out[o*3]=out[o*3+1]=out[o*3+2]=0;obj[o]=-1;}}continue;}
      for(int k=0;k<3;k++)c[k]/=v;for(int j=0;j<16;j++)if(id[j]<0){X[j]=X[o1];Y[j]=Y[o1];Z[j]=Z[o1];DX[j]=DX[o1];DY[j]=DY[o1];DZ[j]=DZ[o1];}
      float rr=0;for(int j=0;j<16;j++){float d=(X[j]-c[0])*(X[j]-c[0])+(Y[j]-c[1])*(Y[j]-c[1])+(Z[j]-c[2])*(Z[j]-c[2]);rr=std::max(rr,d);}rr=sqrtf(rr);
      int na=0,nn=0;for(int u=0;u<nw;u++){int i=wd[u];float a=B[i].x-c[0],b=B[i].y-c[1],d=B[i].z-c[2],q=a*a+b*b+d*d,r=B[i].r+rr+5.5f;if(q<r*r){ao[na++]=i;r-=5.f;if(q<r*r)pk[nn++]=i;}}
      F x=_mm512_load_ps(X),y=_mm512_load_ps(Y),z=_mm512_load_ps(Z);F e=V1(.045f),me=V1(-.045f);
      F a=mapa(L,pk.data(),nn,x+e,y+me,z+me,0),b=mapa(L,pk.data(),nn,x+me,y+me,z+e,0),cc=mapa(L,pk.data(),nn,x+me,y+e,z+me,0),d=mapa(L,pk.data(),nn,x+e,y+e,z+e,0);
      F nx=a-b-cc+d,ny=cc-a-b+d,nz=b-a-cc+d;F k=V1(1)/(SQ(nx*nx+ny*ny+nz*nz)+V1(1e-9f));nx=nx*k;ny=ny*k;nz=nz*k;
      F oc=V1(0);{const float hh[4]={.6f,1.5f,2.9f,4.8f},pe[4]={.55f,.34f,.2f,.13f};for(int s=0;s<4;s++){F q=V1(hh[s]);oc=oc+MAX(q-mapa(L,ao.data(),na,x+nx*q,y+ny*q,z+nz*q,0),V1(0))*V1(pe[s]);}}oc=cl(V1(1)-oc*V1(.62f),V1(.12f),V1(1));
      alignas(64) float A[16],NX[16],NY[16],NZ[16],SH[3][16];_mm512_store_ps(A,oc);_mm512_store_ps(NX,nx);_mm512_store_ps(NY,ny);_mm512_store_ps(NZ,nz);
      for(int q=0;q<nr;q++){const Lz&l=Q[qr[q]];F lx=V1(l.p[0])-x,ly=V1(l.p[1])-y,lz_=V1(l.p[2])-z;F D=SQ(lx*lx+ly*ly+lz_*lz_);F iD=V1(1)/D;lx=lx*iD;ly=ly*iD;lz_=lz_*iD;M act=LT(V1(-.25f),nx*lx+ny*ly+nz*lz_);F sh=V1(1);
        if(act&&l.c[0]+l.c[1]+l.c[2]>.02f){sel++;int ns=0;int ult=-1;for(int j=0;j<16;j++){int ce=celda(X[j]-l.p[0],Y[j]-l.p[1],Z[j]-l.p[2]);if(ce==ult)continue;ult=ce;for(int i:RJ[q].c[ce])if(sello[i]!=sel){sello[i]=sel;su[ns++]=i;}}
          std::sort(su.begin(),su.begin()+ns);F of=V1(.30f);F px_=x+nx*of,py=y+ny*of,pz=z+nz*of,t=V1(.5f),fin=D-V1(l.dura);F K=V1(l.wrap>0?9.f:7.f);
          if(ns)for(int s=0;s<26&&act;s++){F d=mapa(L,su.data(),ns,px_+lx*t,py+ly*t,pz+lz_*t,0);M h=LT(d,V1(.02f))&act;sh=_mm512_mask_mov_ps(sh,h,V1(0));act&=~h;sh=_mm512_mask_min_ps(sh,act,sh,K*d/t*V1(1));t=t+MAX(d*V1(.9f),V1(.35f));act&=LT(t,fin);}}
        sh=cl(sh,V1(0),V1(1));sh=sh*sh*(V1(3)-V1(2)*sh);_mm512_store_ps(SH[q],sh);}
      for(int j=0;j<16;j++){int px2=x0+j%4,py2=y0+j/4;if(px2>=W||py2>=H)continue;int o=py2*W+px2;if(id[j]<0){out[o*3]=out[o*3+1]=out[o*3+2]=0;obj[o]=-1;continue;}
        const P&q=L[id[j]];int m=(int)q.mat;const Mt*mm=&MT[m];obj[o]=(int)q.obj;float N[3]={NX[j],NY[j],NZ[j]},p[3]={X[j],Y[j],Z[j]},D[3]={DX[j],DY[j],DZ[j]};float esc=1;
        if(mm->tmode==2){ // uniforme pixelado y canas: dibujo pegado a la pieza
          float l[3];if((int)q.t==1){float ax[3]={q.b[0]-q.a[0],q.b[1]-q.a[1],q.b[2]-q.a[2]},il=1/(sqrtf(dot(ax,ax))+1e-5f);for(int k2=0;k2<3;k2++)ax[k2]*=il;float v[3]={p[0]-q.a[0],p[1]-q.a[1],p[2]-q.a[2]};l[1]=dot(v,ax);float w[3]={ax[1],-ax[0],0};float wl=1/(sqrtf(dot(w,w))+1e-4f);for(int k2=0;k2<3;k2++)w[k2]*=wl;float u[3]={ax[1]*w[2]-ax[2]*w[1],ax[2]*w[0]-ax[0]*w[2],ax[0]*w[1]-ax[1]*w[0]};l[0]=dot(v,w);l[2]=dot(v,u);}
          else{float v[3]={p[0]-q.c[0],p[1]-q.c[1],p[2]-q.c[2]};for(int k2=0;k2<3;k2++)l[k2]=dot(v,q.m+3*k2);}
          float ce=mm->tsc,n1=0;for(int k2=0;k2<3;k2++)l[k2]=floorf(l[k2]/ce)*ce*.36f/ce*.55f+q.p[0]*3.1f+k2*7.3f;
          auto hs=[](int a,int b,int c){unsigned h=a*374761393u+b*668265263u+c*2147483647u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&1023)/1023.f;};
          float f=1,am=.62f;for(int oc2=0;oc2<2;oc2++){float g[3];int i0[3];for(int k2=0;k2<3;k2++){float z=l[k2]*f;i0[k2]=(int)floorf(z);g[k2]=z-i0[k2];g[k2]=g[k2]*g[k2]*(3-2*g[k2]);}float s2=0;for(int c8=0;c8<8;c8++){float w=1;for(int k2=0;k2<3;k2++)w*=(c8>>k2&1)?g[k2]:1-g[k2];s2+=w*hs(i0[0]+(c8&1),i0[1]+(c8>>1&1),i0[2]+(c8>>2&1)+oc2*57);}n1+=am*s2;f*=2.3f;am*=.6f;}
          if(n1>.60f)mm=&MT[m+1];else if(n1<.37f)mm=&MT[m+2];}
        // boca pintada sobre la piel o la barba
        if(mm->piel>0)for(int bb=0;bb<nb;bb++)if(BO[bb].obj==q.obj){const Bo&g=BO[bb];float v[3]={p[0]-g.c[0],p[1]-g.c[1],p[2]-g.c[2]};float lx=dot(v,g.R)/g.z,ly=dot(v,g.R+3)/g.z,lz2=dot(v,g.R+6)/g.z;
          if(lz2>1.6f&&ly<-1.2f&&ly>-7.2f){float w=g.ancho,u=(lx-g.tor*.25f)/w,u2=u*u;if(u2<1.25f){float f=std::max(0.f,1-u2),ym=-2.92f+g.sonr*(u2-.35f)*.95f+g.tor*u*.3f,yu=ym+(.10f+.16f*g.abre)*sqrtf(f),yl=ym-g.abre*2.15f*powf(f,.62f)-.02f;
              if(u2<1){if(ly<yu&&ly>yl&&g.abre>.05f){float al=yu-yl;if(ly>yu-g.dien*.62f&&al>.35f)mm=&MT[(int)g.labio+1],esc=ly>yu-.12f?.75f:1.f;else{float tx2=lx-g.tor*.25f;float tl=(ly-(yl+.12f*al))/(al*.42f+.01f);if(g.leng>0&&tl*tl+(tx2*tx2)/(w*w*.42f)<g.leng)mm=&MT[(int)g.labio+2];else mm=&MT[(int)g.labio];}}
                else if(ly>=yu&&ly<yu+.20f)mm=&MT[(int)g.labio+3];else if(ly<=yl&&ly>yl-(.26f))mm=&MT[(int)g.labio+3],esc=1.12f;else if(ly<=yl-.26f&&ly>yl-.6f&&g.barba<.5f&&u2<.5f)esc=.86f;}
              else if(fabsf(ly-(ym+g.sonr*.1f))<.26f&&fabsf(u)<1.12f)mm=&MT[(int)g.labio+3];}}}
        float E[3];float cie=.5f+.5f*N[1];for(int k2=0;k2<3;k2++)E[k2]=(amb[k2]*(1-cie)+amb[3+k2]*cie)*A[j];int is=0;float spe[3]={0,0,0};if(mm->refl>=1){float rm=std::max(q.p[0],q.p[1]);for(int k2=0;k2<3;k2++)N[k2]+=.46f*(p[k2]-q.c[k2])/rm;float l2=1/sqrtf(dot(N,N));for(int k2=0;k2<3;k2++)N[k2]*=l2;}float dn=dot(D,N);float R[3]={D[0]-2*dn*N[0],D[1]-2*dn*N[1],D[2]-2*dn*N[2]};
        for(int l=0;l<nl;l++){const Lz&g=Q[l];float v[3]={g.p[0]-p[0],g.p[1]-p[1],g.p[2]-p[2]},dd=sqrtf(dot(v,v)),i=1/dd;for(int k2=0;k2<3;k2++)v[k2]*=i;float df=dot(N,v),wr=g.wrap;df=cf((df+wr)/(1+wr),0,1);float at=1/(1+dd*dd/(g.rad*g.rad)),s=1;if(g.som>0&&is<nr){s=1-g.som*(1-SH[is][j]);is++;}else s=.35f+.65f*A[j];for(int k2=0;k2<3;k2++)E[k2]+=g.c[k2]*df*at*s;
          if(mm->gloss>0){float h=std::max(0.f,dot(R,v));h=powf(h,mm->refl>0?70.f:22.f)*mm->gloss*at*s;for(int k2=0;k2<3;k2++)spe[k2]+=h*g.c[k2];}}
        float fr=1+dn;fr=fr*fr*fr;for(int k2=0;k2<3;k2++)E[k2]+=amb[6+k2]*fr*(.35f+.65f*std::max(0.f,N[1]*.6f+.5f))*A[j];
        float col[3];float lu=(E[0]*.34f+E[1]*.42f+E[2]*.24f);float tn[3];for(int k2=0;k2<3;k2++)tn[k2]=1+(E[k2]/(lu+1e-4f)-1)*.62f;
        float bx[3];const float*tex=0;if(mm->tex>=0){const float*tdat=txd[(int)mm->tex];int tw=txs[(int)mm->tex*2],th=txs[(int)mm->tex*2+1];float u=0,v2=0;bool si=false;
          if(mm->tmode<1){float v[3]={p[0]-q.c[0],p[1]-q.c[1],p[2]-q.c[2]};float lx=dot(v,q.m),ly=dot(v,q.m+3),nzl=dot(N,q.m+6);if(nzl>.6f){u=cf(lx/q.p[0]*.5f+.5f,0,.9999f)*tw;v2=cf(.5f-ly/q.p[1]*.5f,0,.9999f)*th;si=true;}}
          else{float ax2=fabsf(N[0]),ay=fabsf(N[1]),az=fabsf(N[2]);if(ay>ax2&&ay>az){u=p[0];v2=p[2];}else if(az>ax2){u=p[0];v2=-p[1];}else{u=p[2];v2=-p[1];}u=u*mm->tsc;v2=v2*mm->tsc;u-=floorf(u/tw)*tw;v2-=floorf(v2/th)*th;u=cf(u,0,tw-1);v2=cf(v2,0,th-1);si=true;}
          if(si)tex=tdat+(((int)v2)*tw+(int)u)*3;}
        if(mm->emi>0&&(mm->tex<0||tex)){float lv=mm->tex>=0?mm->emi:mm->emi*(.72f+.28f*std::max(0.f,-dn));for(int k2=0;k2<3;k2++)col[k2]=(tex?tex[k2]:mm->r[(int)mm->n-1][k2])*lv;}
        else{int nn2=(int)mm->n;float vv=lu*esc;float idf=(vv-.12f)/1.02f*nn2;int ii=(int)cf(idf,0,nn2-1);float so=vv>1.05f?1+(vv-1.05f)*.55f:1.f;if(vv<.30f)so*=.42f+.58f*vv/.30f;
          if(tex){float lv=.16f+floorf(cf(vv,0,1.4f)*9)/9.f*.98f;for(int k2=0;k2<3;k2++)bx[k2]=tex[k2]*lv;so=1;}else for(int k2=0;k2<3;k2++)bx[k2]=mm->r[ii][k2];
          for(int k2=0;k2<3;k2++)col[k2]=bx[k2]*tn[k2]*so;
          if(mm->gloss>0){float sm=spe[0]*.4f+spe[1]*.4f+spe[2]*.2f;float qz=sm>.55f?1.f:sm>.22f?.45f:0;for(int k2=0;k2<3;k2++)col[k2]+=qz*spe[k2]/(sm+1e-3f)*.62f;}
          if(mm->refl>0){float en[3];entorno(EN,ne,R,en);float f=mm->refl*(.55f+.45f*fr);for(int k2=0;k2<3;k2++)col[k2]+=en[k2]*f;}}
        for(int k2=0;k2<3;k2++)out[o*3+k2]=col[k2];}
    }
  }
  // contornos: el de detras se oscurece junto al de delante
  std::vector<float> c0(out,out+W*H*3);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int o=y*W+x;float d=dep[o];int bq=-1;float bd=0;const int dx[4]={1,-1,0,0},dy[4]={0,0,1,-1};for(int k=0;k<4;k++){int a=x+dx[k],b=y+dy[k];if(a<0||b<0||a>=W||b>=H)continue;int q=b*W+a;float e=d-dep[q];float th=obj[q]!=obj[o]?.9f+d*.004f:1.5f+d*.005f;if(e>th&&e>bd){bd=e;bq=q;}}
    if(bq<0||obj[bq]<0)continue;int ob=obj[bq];bool fig=ob>=1&&ob<=11;if(o>=0&&pi_[o]>=0&&MT[(int)L[pi_[o]].mat].emi>0&&!fig)continue;if(ob!=obj[o]){float s=fig?.80f:.55f;static const float ct[3]={.055f,.03f,.09f};for(int k=0;k<3;k++){float v=c0[bq*3+k]*.26f+ct[k];out[o*3+k]=out[o*3+k]*(1-s)+v*s;}}else for(int k=0;k<3;k++)out[o*3+k]*=.60f;}
  if(hay)for(int o=0;o<W*H;o++)if(gt[o]<dep[o]){float D[3],N[3]={gn[o*3],gn[o*3+1],gn[o*3+2]};dir(o%W+.5f,o/W+.5f,D);float dn=dot(D,N),R[3];for(int k=0;k<3;k++)R[k]=D[k]-2*dn*N[k];float fr=1-fabsf(dn);fr=fr*fr;fr=fr>.62f?1.f:fr>.36f?.55f:fr>.18f?.2f:.06f;float en[3];entorno(EN,ne,R,en);float sp[3]={0,0,0};float p[3];for(int k=0;k<3;k++)p[k]=O[k]+D[k]*gt[o];
      for(int l=0;l<nl;l++){float v[3]={Q[l].p[0]-p[0],Q[l].p[1]-p[1],Q[l].p[2]-p[2]},i=1/sqrtf(dot(v,v));float at=1/(1+1/(i*i)/(Q[l].rad*Q[l].rad));float h=std::max(0.f,dot(R,v)*i);h=powf(h,60);for(int k=0;k<3;k++)sp[k]+=h*Q[l].c[k]*at;}
      float ms=sp[0]+sp[1]+sp[2];float qs=ms>1.1f?1.f:ms>.35f?.5f:0;static const float ti2[3]={.80f,.88f,1.f};for(int k=0;k<3;k++)out[o*3+k]=out[o*3+k]*(.93f-.25f*fr)+ti2[k]*fr*.42f+en[k]*.55f+(ms>0?sp[k]/ms*3*qs*.8f:0);if(fr>.5f)dep[o]=gt[o];}
}
// particulas con profundidad: x y z tam r g b mezcla(0 tapa,1 suma)
extern "C" void motas(const float*q,int n,int W,int H,const float*cam,float*out,const float*dep){for(int i=0;i<n;i++,q+=8){float v[3]={q[0]-cam[0],q[1]-cam[1],q[2]-cam[2]};float z=dot(v,cam+9);if(z<30)continue;float x=dot(v,cam+3)/z*cam[12]+W*.5f,y=-dot(v,cam+6)/z*cam[12]+H*.5f,s=std::max(.5f,q[3]/z*cam[12]*.5f);if(s>60)continue;float d=sqrtf(dot(v,v));int x0=(int)roundf(x-s),x1=std::max(x0+1,(int)roundf(x+s)),y0=(int)roundf(y-s),y1=std::max(y0+1,(int)roundf(y+s));
  for(int b=std::max(0,y0);b<y1&&b<H;b++)for(int a=std::max(0,x0);a<x1&&a<W;a++){int o=b*W+a;if(dep[o]<d)continue;for(int k=0;k<3;k++)out[o*3+k]=q[7]>0?out[o*3+k]+q[4+k]*q[7]:q[4+k];}}}
