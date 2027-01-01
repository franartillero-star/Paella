shader_type spatial;
render_mode diffuse_lambert_wrap,specular_disabled,cull_disabled,ambient_light_disabled,shadows_disabled;
#include "res://shaders/luz3.gdshaderinc"
uniform sampler2D cls:filter_nearest,repeat_disable;
uniform vec2 org=vec2(0.0);
uniform vec4 tin=vec4(1.0);
uniform vec4 pie1=vec4(0.0,0.0,-9.0,0.0); uniform vec4 pie2=vec4(0.0,0.0,-9.0,0.0);
varying vec3 co; varying vec3 wp;
vec2 apa(vec2 w,vec4 q){ vec2 d=w-q.xy; float l=length(d); return d/(l+.05)*smoothstep(.75,.15,l)*.5*step(-1.0,q.z); }
void vertex(){
	vec3 o=(MODEL_MATRIX*vec4(0.0,0.0,0.0,1.0)).xyz; vec2 ce=floor(o.xz/.34+.5); float r1=az(ce),r2=az(ce+17.3),r3=az(ce*1.7+5.1); o.xz+=(vec2(r1,r2)-.5)*.34;
	ivec2 s=textureSize(cls,0); ivec2 i=ivec2(floor(o.xz*4.0))-ivec2(org); vec2 q=any(lessThan(i,ivec2(0)))||any(greaterThanEqual(i,s))?vec2(0.0):texelFetch(cls,i,0).rg*255.0; int k=int(q.x+.5)-8; float g=q.y/127.0; if(k<0||k==0||q.y>127.5) g=0.0;
	float h=g>.04&&r3<g*1.5+.12?(.16+g*.78)*(.65+.7*r2):0.0; if(k==4) h*=.72; if(k==15) h=min(h,.16);
	float an=r1*6.283; mat2 R=mat2(vec2(cos(an),sin(an)),vec2(-sin(an),cos(an))); vec3 v=VERTEX; v.xz=R*v.xz*(.7+.6*r3); float y=v.y; float t=m_var.x;
	vec2 vi=vec2(sin(t*1.6+o.x*.5+o.z*.3)+.5*sin(t*3.7+o.x*1.9),cos(t*1.2+o.z*.5))*(.05+.13*m_var.z); v.xz+=(vi+apa(o.xz,m_hoyo.xzyw)+apa(o.xz,pie1)+apa(o.xz,pie2))*y*y*h*1.3;
	wp=vec3(o.x+v.x*step(.001,h),y*h,o.z+v.z*step(.001,h)); if(h<=0.0) wp=vec3(o.x,-5.0,o.z); VERTEX=(inverse(MODEL_MATRIX)*vec4(wp,1.0)).xyz; NORMAL=normalize(vec3((r1-.5)*.6,1.0,(r2-.5)*.6+.2));
	vec3 a=k==12?vec3(.66,.58,.30):(k==4||k==15?vec3(.40,.50,.20):(k==13?vec3(.38,.44,.20):(k==14?vec3(.56,.54,.25):vec3(.64,.55,.30)))); a=mix(a,vec3(.72,.62,.32),step(.72,r2)*.55); co=a*(.62+.78*y)*(.84+.36*r3);
}
void fragment(){ vec3 c=lin(co)*tin.rgb; ROUGHNESS=.5; if(tapa(wp,FRAGCOORD.xy)) discard; ALBEDO=sal(c); EMISSION=sal(c*(sombra(wp,vec3(0.0,1.0,0.0))*.95+lucecitas(wp,vec3(0.0,1.0,0.0)))); }
