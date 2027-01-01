shader_type spatial;
render_mode diffuse_lambert,specular_disabled,cull_back,ambient_light_disabled;
#include "res://shaders/luz3.gdshaderinc"
uniform sampler2DArray mur:filter_linear_mipmap,repeat_enable;
uniform float dentro=0.0;
varying vec3 wp; varying vec3 wn; varying vec4 ct; varying vec2 uv2_;
void vertex(){ ct=CUSTOM0/255.0; wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL); vec3 a=abs(wn); uv2_=(a.y>.8?wp.xz:(a.y>.25?vec2(wp.x,wp.z/max(a.y,.3)):(a.x>a.z?vec2(wp.z,-wp.y):vec2(wp.x,-wp.y))))/8.0; }
void fragment(){
	if(tapa(wp,FRAGCOORD.xy)) discard;
	vec3 n=normalize(wn); float la=floor(ct.a*255.0+.5); vec3 tx=texture(mur,vec3(uv2_,la)).rgb; vec3 c=lin(clamp(ct.rgb*tx*2.0,0.0,1.0));
	float ma=rui(wp.xz*.35+wp.y*.6)*.5+rui(vec2(wp.x+wp.z,wp.y)*1.1)*.5; c*=.84+.30*ma;
	float ao=abs(n.y)<.5?mix(.60,1.0,smoothstep(0.0,1.1,wp.y)):1.0; c*=mix(1.0,.86+.14*step(.5,fract(ma*7.0)),.35);
	if(n.y>.5) c*=1.0-.30*m_var.y;
	float fu=fuera(wp); ALBEDO=sal(c*fu); EMISSION=sal(c*(m_amb.rgb*(.74+.26*n.y)*ao+lucecitas(wp,n))*fu);
}
