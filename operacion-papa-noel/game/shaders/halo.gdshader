shader_type spatial;
render_mode unshaded,blend_add,cull_disabled,shadows_disabled,depth_draw_never;
instance uniform vec4 col=vec4(1.,.7,.4,.3);
void vertex(){float s=length(MODEL_MATRIX[0]);MODELVIEW_MATRIX=VIEW_MATRIX*mat4(INV_VIEW_MATRIX[0]*s,INV_VIEW_MATRIX[1]*s,INV_VIEW_MATRIX[2]*s,MODEL_MATRIX[3]);}
void fragment(){float r=length(UV*2.-1.);float f=pow(max(1.-r,0.),2.4);ALBEDO=col.rgb*f*col.a*1.6;}
