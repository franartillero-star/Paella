shader_type spatial;
render_mode unshaded,blend_add,cull_disabled,shadows_disabled,depth_draw_never;
instance uniform vec4 col=vec4(1.);instance uniform float k=0.;
void fragment(){float r=length(UV*2.-1.);float a=(1.-smoothstep(0.,.04,abs(r-.95)))+(1.-smoothstep(.93,.95,r))*(.16+.35*smoothstep(k-.06,k,r)*step(r,k))+(1.-smoothstep(0.,.03,abs(r-k)))*.8;ALBEDO=col.rgb*a*col.a*(1.1+.5*sin(TIME*22.));}
