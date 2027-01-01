// Campo de distancias de una escena de volumenes, con union y resta suaves por grupos, y ruido con valor. gcc -O3 -march=native -ffast-math -shared -fPIC
#include <math.h>
#include <string.h>
#include <stdlib.h>
typedef struct{float t,mat,grp,k; float c[3]; float m[9]; float p[4]; float a[3],b[3];} P;
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float sd0(const P*q,const float*w){
  int t=(int)q->t;
  if(t==1){float ba[3],pa[3];for(int i=0;i<3;i++){ba[i]=q->b[i]-q->a[i];pa[i]=w[i]-q->a[i];}
    float l2=ba[0]*ba[0]+ba[1]*ba[1]+ba[2]*ba[2]+1e-6f,h=cl((pa[0]*ba[0]+pa[1]*ba[1]+pa[2]*ba[2])/l2,0,1);
    float x=pa[0]-ba[0]*h,y=pa[1]-ba[1]*h,z=pa[2]-ba[2]*h;return sqrtf(x*x+y*y+z*z)-(q->p[0]+(q->p[1]-q->p[0])*h);}
  float d[3]={w[0]-q->c[0],w[1]-q->c[1],w[2]-q->c[2]},l[3];for(int i=0;i<3;i++)l[i]=q->m[i*3]*d[0]+q->m[i*3+1]*d[1]+q->m[i*3+2]*d[2];
  if(t==0){float k0=sqrtf(l[0]*l[0]/(q->p[0]*q->p[0])+l[1]*l[1]/(q->p[1]*q->p[1])+l[2]*l[2]/(q->p[2]*q->p[2]));
    float a=l[0]/(q->p[0]*q->p[0]),b=l[1]/(q->p[1]*q->p[1]),c=l[2]/(q->p[2]*q->p[2]);float k1=sqrtf(a*a+b*b+c*c)+1e-6f;return k0<1e-3f?-fminf(q->p[0],fminf(q->p[1],q->p[2])):k0*(k0-1.f)/k1;}
  if(t==2){float r=q->p[3],x=fabsf(l[0])-q->p[0]+r,y=fabsf(l[1])-q->p[1]+r,z=fabsf(l[2])-q->p[2]+r;float a=fmaxf(x,0),b=fmaxf(y,0),c=fmaxf(z,0);return sqrtf(a*a+b*b+c*c)+fminf(fmaxf(x,fmaxf(y,z)),0)-r;}
  if(t==3){float h=q->p[2],f=cl((l[1]+h)/(2*h),0,1),r=q->p[0]+(q->p[1]-q->p[0])*f;float x=sqrtf(l[0]*l[0]+l[2]*l[2])-r,y=fabsf(l[1])-h;float a=fmaxf(x,0),b=fmaxf(y,0);float s=1.f/sqrtf(1.f+(q->p[1]-q->p[0])*(q->p[1]-q->p[0])/(4*h*h));return (sqrtf(a*a+b*b)+fminf(fmaxf(x,y),0))*s-q->p[3];}
  if(t==4){float x=sqrtf(l[0]*l[0]+l[2]*l[2])-q->p[0];return sqrtf(x*x+l[1]*l[1])-q->p[1];}
  return 1e9f;}
static inline float sd(const P*q,const float*w){float d=sd0(q,w);return q->t==1?d:d*q->b[0];}
// centro y radio de cada volumen, para saltarse los que quedan lejos
static void bola(const P*q,float*c,float*r){int t=(int)q->t;if(t==1){float d=0;for(int k=0;k<3;k++){c[k]=(q->a[k]+q->b[k])*.5f;d+=(q->a[k]-q->b[k])*(q->a[k]-q->b[k]);}*r=sqrtf(d)*.5f+fmaxf(q->p[0],q->p[1]);}
  else{memcpy(c,q->c,12);*r=t==0?fmaxf(q->p[0],fmaxf(q->p[1],q->p[2])):t==2?sqrtf(q->p[0]*q->p[0]+q->p[1]*q->p[1]+q->p[2]*q->p[2]):t==3?sqrtf(q->p[2]*q->p[2]+fmaxf(q->p[0],q->p[1])*fmaxf(q->p[0],q->p[1]))+q->p[3]:q->p[0]+q->p[1];*r*=1.25f;}}
// un grupo (union suave en orden, k<0 resta). d: distancia, id: volumen que manda
void campo(const float*pr,int n,const float*w,int N,float*D,int*I){
  const P*L=(const P*)pr;float*bc=malloc(sizeof(float)*n*4);for(int i=0;i<n;i++)bola(&L[i],bc+i*4,bc+i*4+3);
  for(int j=0;j<N;j++){const float*x=w+j*3;float d=1e9f,dn=1e9f;int m=0;
    for(int i=0;i<n;i++){const P*q=&L[i];float u=x[0]-bc[i*4],v=x[1]-bc[i*4+1],z=x[2]-bc[i*4+2],r=bc[i*4+3]+fabsf(q->k)+.01f;float l2=u*u+v*v+z*z;
      if(d<1e8f){float o=(q->k<0?-d:d)+r;if(q->k<0?(l2>(r+fabsf(d)+.5f)*(r+fabsf(d)+.5f)):(o>0&&l2>o*o))continue;}
      float e=sd(q,x);
      if(q->k<0){float kk=-q->k,h=fmaxf(kk-fabsf(d+e),0)/kk;d=fmaxf(d,-e)+h*h*kk*.25f;}
      else{if(e<dn){dn=e;m=i;}if(q->k>0&&d<1e8f){float h=fmaxf(q->k-fabsf(d-e),0)/q->k;d=fminf(d,e)-h*h*q->k*.25f;}else d=fminf(d,e);}}
    D[j]=d;if(I)I[j]=m;}
  free(bc);}
void todas(const float*pr,int n,const float*w,int N,float*D){const P*L=(const P*)pr;for(int j=0;j<N;j++)for(int i=0;i<n;i++)D[j*n+i]=sd(&L[i],w+j*3);}
static inline float hs(int x,int y,int z){unsigned h=(unsigned)x*374761393u+(unsigned)y*668265263u+(unsigned)z*2147483647u;h=(h^(h>>13))*1274126177u;h^=h>>16;return (h&0xffffff)/16777215.f;}
static float rv(float x,float y,float z){int i=(int)floorf(x),j=(int)floorf(y),k=(int)floorf(z);x-=i;y-=j;z-=k;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
  #define M(a,b,t) ((a)+((b)-(a))*(t))
  return M(M(M(hs(i,j,k),hs(i+1,j,k),x),M(hs(i,j+1,k),hs(i+1,j+1,k),x),y),M(M(hs(i,j,k+1),hs(i+1,j,k+1),x),M(hs(i,j+1,k+1),hs(i+1,j+1,k+1),x),y),z);}
void ruido(const float*w,int N,float*D,int oct){for(int j=0;j<N;j++){float s=0,a=.5f,f=1;for(int o=0;o<oct;o++){s+=a*rv(w[j*3]*f+17.3f*o,w[j*3+1]*f+5.1f*o,w[j*3+2]*f-9.7f*o);a*=.5f;f*=2.03f;}D[j]=s/(1-powf(.5f,oct));}}
