shader_type spatial;
render_mode unshaded,depth_draw_never,cull_disabled,shadows_disabled,fog_disabled;
uniform vec3 k=vec3(.8);// intensidad cuerpo, pie izq, pie der
uniform vec4 feet=vec4(0.);
void fragment(){vec2 p=(UV-.5)*2.4;float s=k.x*pow(max(1.-length(p*vec2(1.05,1.05))/1.15,0.),1.4);
	s=max(s,k.y*(1.-smoothstep(.04,.27,length(p-feet.xy))));s=max(s,k.z*(1.-smoothstep(.04,.27,length(p-feet.zw))));ALBEDO=vec3(.004,.003,.012);ALPHA=min(s,.85);}
