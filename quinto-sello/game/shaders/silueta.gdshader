shader_type spatial;
render_mode unshaded,cull_back,depth_draw_never,depth_test_inverted,shadows_disabled,fog_disabled;
#include "res://shaders/luz3.gdshaderinc"
#include "res://shaders/piel3.gdshaderinc"
void vertex(){
	cuerpo(VERTEX,NORMAL,UV,CUSTOM0,CUSTOM1,CUSTOM2); VERTEX*=cua.w*.0625; vec4 v_=MODELVIEW_MATRIX*vec4(VERTEX,1.0); float k_=1.0-1.5/max(length(v_.xyz),2.0); POSITION=PROJECTION_MATRIX*vec4(v_.xyz*k_,1.0);
}
uniform vec4 sil=vec4(1.0,.86,.45,1.0);
void fragment(){ ALBEDO=sil.rgb*(.62+.38*clamp(1.0-abs(dot(normalize(NORMAL),normalize(VIEW))),0.0,1.0)); ALPHA=.999; }
