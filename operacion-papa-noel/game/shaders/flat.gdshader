shader_type spatial;
render_mode cull_disabled,diffuse_lambert;
#include "res://shaders/env.gdshaderinc"
void fragment(){vec3 a=COLOR.rgb;vec3 g=FRONT_FACING?NORMAL:-NORMAL;NORMAL=g;ALBEDO=a*tint;ROUGHNESS=.55;AO=0.;AO_LIGHT_AFFECT=0.;EMISSION=bl(a,g,g,VIEW,.55,0.,1.,UV2,VIEW_MATRIX)*tint;}
