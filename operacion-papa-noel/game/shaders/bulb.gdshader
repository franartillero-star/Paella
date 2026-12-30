shader_type spatial;
render_mode unshaded,cull_back,shadows_disabled;
global uniform float bulb;
void fragment(){float p=UV.x*6.283;float k=.45+.55*smoothstep(-.3,.5,sin(TIME*1.9+p*3.));ALBEDO=mix(COLOR.rgb*COLOR.rgb,COLOR.rgb,.5)*k*bulb*.62;}
