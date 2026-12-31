// Escultor: figuras hechas de volumenes sencillos (distancia con signo) vistas en ortografica. gcc -O3 -march=native -ffast-math -shared -fPIC
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct{float t,mat,grp,k; float c[3]; float m[9]; float p[4]; float a[3],b[3];} P; // 26 floats
static inline float clampf(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float sd0(const P*q,const float*w){
  int t=(int)q->t;
  if(t==1){ // cono redondo a-b, radios p0 p1
    float ba[3],pa[3];for(int i=0;i<3;i++){ba[i]=q->b[i]-q->a[i];pa[i]=w[i]-q->a[i];}
    float l2=ba[0]*ba[0]+ba[1]*ba[1]+ba[2]*ba[2]+1e-6f,h=clampf((pa[0]*ba[0]+pa[1]*ba[1]+pa[2]*ba[2])/l2,0,1);
    float x=pa[0]-ba[0]*h,y=pa[1]-ba[1]*h,z=pa[2]-ba[2]*h;return sqrtf(x*x+y*y+z*z)-(q->p[0]+(q->p[1]-q->p[0])*h);
  }
  float d[3]={w[0]-q->c[0],w[1]-q->c[1],w[2]-q->c[2]},l[3];
  for(int i=0;i<3;i++)l[i]=q->m[i*3]*d[0]+q->m[i*3+1]*d[1]+q->m[i*3+2]*d[2];
  if(t==0){float k0=sqrtf(l[0]*l[0]/(q->p[0]*q->p[0])+l[1]*l[1]/(q->p[1]*q->p[1])+l[2]*l[2]/(q->p[2]*q->p[2]));
    float a=l[0]/(q->p[0]*q->p[0]),b=l[1]/(q->p[1]*q->p[1]),c=l[2]/(q->p[2]*q->p[2]);float k1=sqrtf(a*a+b*b+c*c)+1e-6f;return k0<1e-3f?-fminf(q->p[0],fminf(q->p[1],q->p[2])):k0*(k0-1.f)/k1;}
  if(t==2){float r=q->p[3],x=fabsf(l[0])-q->p[0]+r,y=fabsf(l[1])-q->p[1]+r,z=fabsf(l[2])-q->p[2]+r;float a=fmaxf(x,0),b=fmaxf(y,0),c=fmaxf(z,0);return sqrtf(a*a+b*b+c*c)+fminf(fmaxf(x,fmaxf(y,z)),0)-r;}
  if(t==3){float h=q->p[2],f=clampf((l[1]+h)/(2*h),0,1),r=q->p[0]+(q->p[1]-q->p[0])*f;float x=sqrtf(l[0]*l[0]+l[2]*l[2])-r,y=fabsf(l[1])-h;float a=fmaxf(x,0),b=fmaxf(y,0);float s=1.f/sqrtf(1.f+(q->p[1]-q->p[0])*(q->p[1]-q->p[0])/(4*h*h));return (sqrtf(a*a+b*b)+fminf(fmaxf(x,y),0))*s-q->p[3];}
  if(t==4){float x=sqrtf(l[0]*l[0]+l[2]*l[2])-q->p[0];return sqrtf(x*x+l[1]*l[1])-q->p[1];}
  return 1e9f;
}
static inline float sd(const P*q,const float*w){float d=sd0(q,w);return q->t==1?d:d*q->b[0];}
static float mapa(const P*L,const int*ix,int n,const float*w,int*mt){
  float best=1e9f;int bm=0;int i=0;
  while(i<n){ // grupos seguidos
    int g=(int)L[ix[i]].grp;float d=1e9f,dn=1e9f;int m=0;
    while(i<n&&(int)L[ix[i]].grp==g){const P*q=&L[ix[i]];float e=sd(q,w);
      if(q->k<0){float kk=-q->k;d=-(-d<e?e:-d)+0*kk; if(0)dn=d;} // hueco: resta
      else{ if(e<dn){dn=e;m=(int)q->mat;} if(q->k>0&&d<1e8f){float h=fmaxf(q->k-fabsf(d-e),0)/q->k;d=fminf(d,e)-h*h*q->k*.25f;}else d=fminf(d,e);} i++;}
    if(d<best){best=d;bm=m;}
  }
  if(mt)*mt=bm;return best;
}
// salida por muestra: mat(u8) luz(f) prof(f) nx ny nz
void rinde(const float*pr,int n,int W,int H,int S,float ox,float oy,float pitch,const float*lz,unsigned char*mat,float*luz,float*prof,float*nor){
  const P*L=(const P*)pr;float cp=cosf(pitch),sp=sinf(pitch);float D[3]={0,-sp,-cp},U[3]={0,cp,-sp};int w=W*S,h=H*S;
  int T=8*S,tw=(w+T-1)/T,th=(h+T-1)/T;int*id=malloc(sizeof(int)*n),*all=malloc(sizeof(int)*n);for(int i=0;i<n;i++)all[i]=i;
  float*bx=malloc(sizeof(float)*n*4),*lx=malloc(sizeof(float)*n*3);int*sl=malloc(sizeof(int)*n);
  for(int i=0;i<n;i++){const P*q=&L[i];float c[3],r;int t=(int)q->t;if(t==1){for(int k=0;k<3;k++)c[k]=(q->a[k]+q->b[k])*.5f;float d=0;for(int k=0;k<3;k++)d+=(q->a[k]-q->b[k])*(q->a[k]-q->b[k]);r=sqrtf(d)*.5f+fmaxf(q->p[0],q->p[1]);}
    else{memcpy(c,q->c,12);r=t==0?fmaxf(q->p[0],fmaxf(q->p[1],q->p[2])):t==2?sqrtf(q->p[0]*q->p[0]+q->p[1]*q->p[1]+q->p[2]*q->p[2]):t==3?sqrtf(q->p[2]*q->p[2]+fmaxf(q->p[0],q->p[1])*fmaxf(q->p[0],q->p[1]))+q->p[3]:q->p[0]+q->p[1];}
    r+=fabsf(q->k)+1.5f;memcpy(lx+i*3,c,12);bx[i*4]=c[0];bx[i*4+1]=c[1]*U[1]+c[2]*U[2];bx[i*4+2]=r;}
  for(int ty=0;ty<th;ty++)for(int tx=0;tx<tw;tx++){
    float cx=((tx+.5f)*T)/S-ox,cy=oy-((ty+.5f)*T)/S,R=T*.7072f/S;int m=0;for(int i=0;i<n;i++){float a=bx[i*4]-cx,b=bx[i*4+1]-cy;float r=bx[i*4+2]+R;if(a*a+b*b<r*r)id[m++]=i;}
    for(int y=ty*T;y<(ty+1)*T&&y<h;y++)for(int x=tx*T;x<(tx+1)*T&&x<w;x++){
      int o=y*w+x;mat[o]=0;luz[o]=0;prof[o]=1e6f;if(!m)continue;
      float u=(x+.5f)/S-ox,v=oy-(y+.5f)/S;float p0[3]={u-D[0]*90,U[1]*v-D[1]*90,U[2]*v-D[2]*90};float t=0;int mt=0;int hit=0;float q[3];
      for(int s=0;s<90;s++){for(int k=0;k<3;k++)q[k]=p0[k]+D[k]*t;float d=mapa(L,id,m,q,&mt);if(d<.02f){hit=1;break;}t+=d*.92f;if(t>190)break;}
      if(!hit)continue;
      float e=.05f,N[3];for(int k=0;k<3;k++){float a[3]={q[0],q[1],q[2]},b[3]={q[0],q[1],q[2]};a[k]+=e;b[k]-=e;N[k]=mapa(L,id,m,a,0)-mapa(L,id,m,b,0);}
      float l=1.f/(sqrtf(N[0]*N[0]+N[1]*N[1]+N[2]*N[2])+1e-9f);for(int k=0;k<3;k++)N[k]*=l;
      float ao=0,sc=1;for(int k=1;k<=4;k++){float hh=k*.75f;float a[3]={q[0]+N[0]*hh,q[1]+N[1]*hh,q[2]+N[2]*hh};float d=mapa(L,id,m,a,0);ao+=(hh-d)*sc;sc*=.7f;}ao=clampf(1-ao*.22f,0,1);
      float df=N[0]*lz[0]+N[1]*lz[1]+N[2]*lz[2];float sh=1;if(df>0){float tt=.6f;int ns=0;for(int i=0;i<n;i++){float a=lx[i*3]-q[0],b=lx[i*3+1]-q[1],c=lx[i*3+2]-q[2],r=bx[i*4+2]+1.5f,t0=a*lz[0]+b*lz[1]+c*lz[2];if(t0<-r)continue;float d2=a*a+b*b+c*c-t0*t0;if(d2<r*r)sl[ns++]=i;}if(ns)for(int s=0;s<16&&tt<26;s++){float a[3]={q[0]+N[0]*.2f+lz[0]*tt,q[1]+N[1]*.2f+lz[1]*tt,q[2]+N[2]*.2f+lz[2]*tt};float d=mapa(L,sl,ns,a,0);if(d<.02f){sh=0;break;}sh=fminf(sh,6*d/tt);tt+=fmaxf(d,.35f);}sh=clampf(sh,0,1);}
      float cie=.5f+.5f*N[1];float fr=1+(N[0]*D[0]+N[1]*D[1]+N[2]*D[2]);
      luz[o]=(.30f+.24f*cie)*ao+clampf(df,0,1)*.62f*(.25f+.75f*sh)+fr*fr*fr*.10f*(N[1]>0);prof[o]=t;mat[o]=(unsigned char)mt;nor[o*3]=N[0];nor[o*3+1]=N[1];nor[o*3+2]=N[2];
    }}
  free(id);free(all);free(bx);free(lx);free(sl);
}
