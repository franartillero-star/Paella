shader_type spatial;
render_mode diffuse_lambert,specular_disabled,cull_back,ambient_light_disabled;
#include "res://shaders/luz3.gdshaderinc"
uniform sampler2DArray mur:filter_linear_mipmap,repeat_enable;
uniform vec4 tin=vec4(1.0);
uniform float alfa=1.0;
uniform float ver=1.0; // se deja transparentar delante del protagonista
varying vec3 wp; varying vec3 wn; varying vec4 ct; varying vec2 uv2_;
void vertex(){ ct=CUSTOM0/255.0; wp=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wn=normalize(mat3(MODEL_MATRIX)*NORMAL); vec3 a=abs(NORMAL); uv2_=(a.y>.6?VERTEX.xz:(a.x>a.z?vec2(VERTEX.z,-VERTEX.y):vec2(VERTEX.x,-VERTEX.y)))/5.0; }
void fragment(){
	if(ver>.5&&tapa(wp,FRAGCOORD.xy)) discard;
	if(alfa<.99&&bay(FRAGCOORD.xy)>=alfa) discard;
	vec3 n=normalize(wn); float k=floor(ct.a*255.0+.5); bool luz=k>190.0; vec3 tx=luz?vec3(.5):texture(mur,vec3(uv2_,k)).rgb; vec3 c=lin(clamp(ct.rgb*tx*2.0,0.0,1.0))*tin.rgb;
	float fu=fuera(wp); ALBEDO=sal(c*fu); float no=m_amb.w; EMISSION=sal((c*(m_amb.rgb*(.72+.28*n.y)+lucecitas(wp,n))+(luz?c*mix(.35,1.7,no):vec3(0.0)))*fu);
}
