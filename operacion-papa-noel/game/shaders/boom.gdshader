shader_type spatial;
render_mode unshaded,blend_add,cull_disabled,shadows_disabled,depth_draw_never;
instance uniform vec4 col=vec4(1.);instance uniform float k=0.;
void vertex(){float s=length(MODEL_MATRIX[0]);MODELVIEW_MATRIX=VIEW_MATRIX*mat4(INV_VIEW_MATRIX[0]*s,INV_VIEW_MATRIX[1]*s,INV_VIEW_MATRIX[2]*s,MODEL_MATRIX[3]);}
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void fragment(){vec2 u=UV*2.-1.;float r=length(u);float q=n(u*3.+k*2.)*.6+n(u*7.-k*3.)*.4;float R=.25+.7*sqrt(k);float f=smoothstep(R,R*.35,r+(q-.5)*.55)*smoothstep(k*1.15-.15,k*1.15+.15,q+.25*(1.-r));ALBEDO=mix(col.rgb,vec3(1.,.95,.75),(1.-smoothstep(0.,.55,r+k*.5)))*f*3.4;}
