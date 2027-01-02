shader_type spatial;
render_mode diffuse_lambert,specular_disabled,cull_back,ambient_light_disabled,depth_draw_opaque;
#include "res://shaders/luz3.gdshaderinc"
uniform sampler2D atl:filter_linear_mipmap,repeat_disable;
uniform sampler2D atll:filter_linear_mipmap,repeat_disable;
uniform float dentro=0.0;
uniform vec3 neo=vec3(16.0,9.0,999.0); // casillas del atlas y la primera que es rotulo de tienda: de noche se enciende
varying vec3 wp; varying vec3 wn; varying vec4 ct;
void vertex(){ ct=CUSTOM0/255.0; float an=floor(CUSTOM0.a/256.0); ct.a=(CUSTOM0.a-an*256.0)/255.0; if(m_otra>.5) ct.rgb*=vec3(.72,.62,1.0); VERTEX.y=solo_otra(VERTEX.y,an); wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL); }
void fragment(){
	vec4 t=texture(atl,UV); if(t.a<.5||(m_cort.z<.5&&tapa(wp,FRAGCOORD.xy))) discard;
	vec3 n=normalize(wn); vec3 c=lin(t.rgb*ct.rgb)*.84; float vi=texture(atll,UV).r; float no=m_amb.w; float lz=ct.a>.01?smoothstep(ct.a*.8,ct.a*.8+.06,no):0.0;
	vec3 V=normalize(CAMERA_POSITION_WORLD-wp); float fr=pow(1.0-max(dot(V,n),0.0),2.0); c=mix(c,c*.7+vec3(.10,.17,.27)*(1.0-no)*(.5+fr),vi*(1.0-dentro));
	float fu=fuera(wp); ALBEDO=sal(c*fu); vec3 ca=mix(vec3(1.0,.62,.26),vec3(1.0,.80,.50),fract(ct.a*37.0));
	vec2 q_=floor(UV*neo.xy); float ro=step(neo.z-.5,q_.y*neo.x+q_.x)*step(.25,lz); vec3 ne=lin(t.rgb); float yy=max(max(ne.r,ne.g),ne.b); ne=mix(vec3(yy),ne,1.35)*ro*(.55+1.5*yy)*no; vi*=1.0-ro;
	EMISSION=sal((ne+c*(sombra(wp,n)+lucecitas(wp,n))+vi*lz*ca*(.45+t.r*.9)*(dentro>.5?.5:1.0))*fu);
}
