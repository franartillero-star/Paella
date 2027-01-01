shader_type spatial;
render_mode diffuse_lambert,specular_disabled,cull_back,ambient_light_disabled,depth_draw_opaque;
#include "res://shaders/luz3.gdshaderinc"
uniform sampler2D atl:filter_linear_mipmap,repeat_disable;
uniform sampler2D atll:filter_linear_mipmap,repeat_disable;
uniform float dentro=0.0;
varying vec3 wp; varying vec3 wn; varying vec4 ct;
void vertex(){ ct=CUSTOM0/255.0; float an=floor(CUSTOM0.a/256.0); ct.a=(CUSTOM0.a-an*256.0)/255.0; if(m_otra>.5) ct.rgb*=vec3(.72,.62,1.0); VERTEX.y=solo_otra(VERTEX.y,an); wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL); }
void fragment(){
	vec4 t=texture(atl,UV); if(t.a<.5||(m_cort.z<.5&&tapa(wp,FRAGCOORD.xy))) discard;
	vec3 n=normalize(wn); vec3 c=lin(t.rgb*ct.rgb)*.84; float vi=texture(atll,UV).r; float no=m_amb.w; float lz=ct.a>.01?smoothstep(ct.a*.8,ct.a*.8+.06,no):0.0;
	vec3 V=normalize(CAMERA_POSITION_WORLD-wp); float fr=pow(1.0-max(dot(V,n),0.0),2.0); c=mix(c,c*.7+vec3(.10,.17,.27)*(1.0-no)*(.5+fr),vi*(1.0-dentro));
	float fu=fuera(wp); ALBEDO=sal(c*fu); vec3 ca=mix(vec3(1.0,.62,.26),vec3(1.0,.80,.50),fract(ct.a*37.0));
	EMISSION=sal((c*(m_amb.rgb*.80+lucecitas(wp,n))+vi*lz*ca*(.45+t.r*.9)*(dentro>.5?.5:1.0))*fu);
}
