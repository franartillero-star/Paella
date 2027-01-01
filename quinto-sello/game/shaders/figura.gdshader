shader_type spatial;
render_mode diffuse_lambert,specular_disabled,cull_back,ambient_light_disabled;
#include "res://shaders/luz3.gdshaderinc"
uniform sampler2D hue:filter_nearest,repeat_disable;
uniform vec4 cua=vec4(0.0,0.0,0.0,1.0); // cuadro a, cuadro b, mezcla, escala
uniform vec4 tin=vec4(1.0); // tinte
uniform vec4 des=vec4(0.0); // destello rgb y fuerza
uniform float alfa=1.0;
uniform vec4 propia=vec4(0.0); // luz propia para los menus (w=1)
varying vec3 wp; varying vec3 wn; varying vec3 lo; varying vec4 ct;
void vertex(){
	int s=int(UV.x+.5)*3; int f=int(cua.x+.5); int g=int(cua.y+.5); float k=cua.z;
	vec4 a=mix(texelFetch(hue,ivec2(s,f),0),texelFetch(hue,ivec2(s,g),0),k); vec4 b=mix(texelFetch(hue,ivec2(s+1,f),0),texelFetch(hue,ivec2(s+1,g),0),k);
	vec3 v=VERTEX; vec3 n=NORMAL;
	if(UV.y<.5){
		vec4 c=mix(texelFetch(hue,ivec2(s+2,f),0),texelFetch(hue,ivec2(s+2,g),0),k);
		VERTEX=vec3(dot(a.xyz,v)+a.w,dot(b.xyz,v)+b.w,dot(c.xyz,v)+c.w);
		vec3 x=cross(b.xyz,c.xyz),y=cross(c.xyz,a.xyz),z=cross(a.xyz,b.xyz); float e=dot(a.xyz,x)<0.0?-1.0:1.0;
		NORMAL=normalize(vec3(dot(x,n),dot(y,n),dot(z,n))*e+vec3(0.0,1e-5,0.0));
	}else{
		vec3 d=b.xyz-a.xyz; float l=length(d); d=l>1e-4?d/l:vec3(0.0,1.0,0.0); vec3 u=abs(d.y)<.9?normalize(cross(d,vec3(0.0,1.0,0.0))):normalize(cross(d,vec3(1.0,0.0,0.0))); vec3 w=cross(u,d);
		vec3 q=u*n.x+d*n.y+w*n.z; VERTEX=(UV.y>1.5?b.xyz+q*b.w:a.xyz+q*a.w); NORMAL=q;
	}
	lo=VERTEX; ct=CUSTOM0/255.0; VERTEX*=cua.w*.0625; wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL);
}
void fragment(){
	if(alfa<.99&&bay(FRAGCOORD.xy)>=alfa) discard;
	vec3 c=lin(ct.rgb); float h=fract(sin(dot(floor(lo*1.3+.5),vec3(12.98,78.23,37.71)))*43758.5); c*=.90+.20*h; c*=tin.rgb; c=mix(c,des.rgb,des.w);
	vec3 n=normalize(wn); float lum=1.0-ct.a;
	float ao=.62+.38*smoothstep(0.0,10.0,lo.y); bool pr=propia.w>.5; float fu=pr?1.0:fuera(wp); vec3 am=pr?propia.rgb:m_amb.rgb; vec3 lu=pr?vec3(0.0):lucecitas(wp,n); ALBEDO=sal(c*fu); EMISSION=sal(fu*c*(am*(.62+.38*n.y)*ao+lu)+fu*(c*lum*1.3+des.rgb*des.w*.6));
}
