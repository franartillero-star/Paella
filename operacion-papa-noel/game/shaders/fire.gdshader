shader_type spatial;
render_mode unshaded,blend_add,cull_disabled,shadows_disabled,depth_draw_never;
instance uniform vec4 col:source_color=vec4(1.,.45,.1,1.);
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void vertex(){vec3 s=vec3(length(MODEL_MATRIX[0]),length(MODEL_MATRIX[1]),1.);MODELVIEW_MATRIX=VIEW_MATRIX*mat4(INV_VIEW_MATRIX[0]*s.x,vec4(0.,s.y,0.,0.),INV_VIEW_MATRIX[2],MODEL_MATRIX[3]);}
void fragment(){vec2 u=UV*2.-1.;float y=1.-UV.y;float q=n(vec2(u.x*2.5,-y*3.+0.)+vec2(0.,TIME*-3.5))*.7+n(vec2(u.x*6.,TIME*-6.+y*-7.))*.3;float w=(1.-y)*.75+.05;float f=smoothstep(w,0.,abs(u.x+(q-.5)*.9*y)+y*.25-.1)*smoothstep(0.,.08,y);f*=smoothstep(.15,.6,q+.55*(1.-y));ALBEDO=mix(col.rgb,vec3(1.,.95,.75),smoothstep(.5,1.,f))*2.6*f;}
