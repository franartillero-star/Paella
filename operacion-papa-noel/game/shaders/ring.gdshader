shader_type spatial;
render_mode unshaded,blend_add,cull_disabled,shadows_disabled,depth_draw_never;
instance uniform vec4 col=vec4(1.);instance uniform float k=0.;
void vertex(){if(abs(MODEL_MATRIX[2].y)<.5*length(MODEL_MATRIX[2])){float s=length(MODEL_MATRIX[0]);MODELVIEW_MATRIX=VIEW_MATRIX*mat4(INV_VIEW_MATRIX[0]*s,INV_VIEW_MATRIX[1]*s,INV_VIEW_MATRIX[2]*s,MODEL_MATRIX[3]);}}
void fragment(){float r=length(UV*2.-1.);float R=.15+.8*sqrt(k);float w=.16*(1.-k)+.02;float f=smoothstep(w,0.,abs(r-R))*(1.-k)*(1.-k*.4);ALBEDO=col.rgb*f*2.2*col.a;}
