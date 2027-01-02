shader_type spatial;
render_mode unshaded,cull_disabled,shadows_disabled;
global uniform float bulb;
void fragment(){float f=max(dot(NORMAL,VIEW),0.);ALBEDO=COLOR.rgb*(.7+.7*f)*bulb*.75;}
