// De las capas a 960x540 al fotograma 4K en YUV 4:2:0 (BT.709): pixel nitido x4, desenfoque y halo suaves, letrero, viñeta y fundido.
#include <cmath>
#include <cstdint>
#include <vector>
#include <algorithm>
typedef uint8_t u8;
extern "C" void sale(const u8*o,const u8*b,const u8*a,const u8*h,const u8*t,int W,int H,int K,float fade,float dark,u8*Y,u8*U,u8*V){
  int DW=W*K,DH=H*K,hw=W/4,hh=H/4;static const float B4[16]={0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5};
  std::vector<int> x0(DW),hx(DW);std::vector<float> fx(DW),hf(DW),vx(DW);
  for(int x=0;x<DW;x++){float s=(x+.5f)/K-.5f;int i=(int)std::floor(s);fx[x]=s-i;x0[x]=i;float q=(x+.5f)/(K*4)-.5f;int j=(int)std::floor(q);hf[x]=q-j;hx[x]=j;float n=(x+.5f)/DW*2-1;vx[x]=n*n;}
  std::vector<float> L((size_t)DW*2*3);
  for(int y=0;y<DH;y++){float*F=&L[(size_t)(y&1)*DW*3];float s=(y+.5f)/K-.5f;int i=(int)std::floor(s);float fy=s-i;int y0=std::max(0,i),y1=std::min(H-1,i+1);float q=(y+.5f)/(K*4)-.5f;int j=(int)std::floor(q);float hy=q-j;int h0=std::max(0,j),h1=std::min(hh-1,j+1);int yn=y/K;float n=(y+.5f)/DH*2-1,vy=n*n;
    const u8*o_=o+(size_t)yn*W*3,*t_=t?t+(size_t)yn*W*4:0;
    for(int x=0;x<DW;x++){int xn=x/K,xa=std::max(0,x0[x]),xb=std::min(W-1,x0[x]+1),ha=std::max(0,hx[x]),hb=std::min(hw-1,hx[x]+1);float u=fx[x],w00=(1-u)*(1-fy),w10=u*(1-fy),w01=(1-u)*fy,w11=u*fy,g=hf[x],k00=(1-g)*(1-hy),k10=g*(1-hy),k01=(1-g)*hy,k11=g*hy;
      float al=(a[y0*W+xa]*w00+a[y0*W+xb]*w10+a[y1*W+xa]*w01+a[y1*W+xb]*w11)*(1/255.f);float vi=1-.20f*std::max(0.f,vx[x]*.62f+vy*.52f-.28f);float ta=t_?t_[xn*4+3]*(1/255.f):0;
      for(int c=0;c<3;c++){float v=o_[xn*3+c];if(al>.002f){float bb=b[(y0*W+xa)*3+c]*w00+b[(y0*W+xb)*3+c]*w10+b[(y1*W+xa)*3+c]*w01+b[(y1*W+xb)*3+c]*w11;v=v*(1-al)+bb*al;}
        float hl=h[(h0*hw+ha)*3+c]*k00+h[(h0*hw+hb)*3+c]*k10+h[(h1*hw+ha)*3+c]*k01+h[(h1*hw+hb)*3+c]*k11;v=255-(255-v)*(255-hl)*(1/255.f);v*=vi*dark;if(ta>0)v=v*(1-ta)+t_[xn*4+c]*ta;F[x*3+c]=v*fade;}}
    u8*Yr=Y+(size_t)y*DW;for(int x=0;x<DW;x++){float d=(B4[(y&3)*4+(x&3)]+.5f)/16.f;float yy=16+(.2126f*F[x*3]+.7152f*F[x*3+1]+.0722f*F[x*3+2])*(219.f/255.f);Yr[x]=(u8)std::min(235.f,std::max(16.f,std::floor(yy+d)));}
    if(y&1){const float*A=&L[0];const float*C=&L[(size_t)DW*3];u8*Ur=U+(size_t)(y/2)*(DW/2),*Vr=V+(size_t)(y/2)*(DW/2);for(int x=0;x<DW/2;x++){float r=0,g=0,bl=0;for(int k=0;k<2;k++){int p=(x*2+k)*3;r+=A[p]+C[p];g+=A[p+1]+C[p+1];bl+=A[p+2]+C[p+2];}r*=.25f;g*=.25f;bl*=.25f;float yy=.2126f*r+.7152f*g+.0722f*bl;float cb=(bl-yy)/1.8556f*(224.f/255.f)+128,cr=(r-yy)/1.5748f*(224.f/255.f)+128;Ur[x]=(u8)std::min(240.f,std::max(16.f,cb+.5f));Vr[x]=(u8)std::min(240.f,std::max(16.f,cr+.5f));}}
  }}
