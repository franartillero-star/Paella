shader_type spatial;
render_mode unshaded,blend_add,cull_disabled,shadows_disabled,depth_draw_never;
instance uniform vec4 col=vec4(1.);instance uniform float k=0.;
void vertex(){float s=length(MODEL_MATRIX[0]);MODELVIEW_MATRIX=VIEW_MATRIX*mat4(INV_VIEW_MATRIX[0]*s,INV_VIEW_MATRIX[1]*s,INV_VIEW_MATRIX[2]*s,MODEL_MATRIX[3]);}
void fragment(){vec2 u=UV*2.-1.;float r=length(u);float a=atan(u.y,u.x);float s=pow(abs(cos(a*3.+1.)),7.)*.75+pow(abs(cos(a*5.+.4)),16.)*.6;float f=smoothstep(s*(.35+.75*k)+.12,0.,r)*(1.-k);f+=smoothstep(.45*(1.-k),0.,r);ALBEDO=mix(col.rgb,vec3(1.),(1.-smoothstep(0.,.5,r)))*f*2.6*col.a;}
