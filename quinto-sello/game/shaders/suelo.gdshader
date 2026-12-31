shader_type canvas_item;
// Casillas de mazmorras e interiores. alfa 128 = agua, 64 = vacio, 250 = luz propia
#include "res://shaders/comun.gdshaderinc"
uniform sampler2D idx:filter_nearest; uniform sampler2D atl:filter_nearest;
uniform vec2 cam; uniform vec2 tam; uniform int cols=64; uniform bool fondo=true; uniform vec4 sala=vec4(0.0);
void fragment(){
	ivec2 p=ivec2(cam)+ivec2(floor(UV*tam)); ivec2 c=ivec2(p.x>>4,p.y>>4); ivec2 q=ivec2(p.x&15,p.y&15);
	vec4 o=vec4(0.0); ivec2 W=textureSize(idx,0); vec3 l=luces(SCREEN_UV);
	if(p.x>=0&&p.y>=0&&c.x<W.x&&c.y<W.y){ vec4 k=texelFetch(idx,c,0); int n=int(k.r*255.0+.5)+int(k.g*255.0+.5)*256; if(n>0||fondo) o=texelFetch(atl,ivec2((n%cols)*16+q.x,(n/cols)*16+q.y),0); }
	vec2 f=vec2(p)+.5;
	if(fondo&&o.a>.4&&o.a<.6) o=vec4(agua(f,o.r,l),1.0);
	else if(fondo&&o.a>.2&&o.a<.3){ float n=texture(nub,f/170.0+vec2(t*.012,t*.02)).r+texture(nub,f/90.0-vec2(t*.01,0.0)).r; vec3 v=mix(vec3(.03,.015,.06),vec3(.13,.07,.22),smoothstep(.85,1.4,n)); if(azar(floor(f/2.0))>.996) v+=.3*vec3(.6,.8,1.0)*(.5+.5*sin(t*2.0+f.x)); o=vec4(v,1.0); }
	else if(o.a>.9){ if(!(o.a>.97&&o.a<.995)) o.rgb*=l; o.a=1.0; }
	else o.a=0.0;
	if(sala.z>0.0){ vec2 d=max(sala.xy-f,f-(sala.xy+sala.zw)); float e=max(d.x,d.y); if(e>0.0) o.rgb*=e<2.0?.35:.10; }
	if(fondo&&o.a<.5) o=vec4(.02,.01,.04,1.0);
	COLOR=o;
}
