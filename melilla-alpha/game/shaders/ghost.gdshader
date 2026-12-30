shader_type canvas_item;
render_mode blend_add;
void fragment(){float i=texture(TEXTURE,UV).r*255.;if(i<.5)discard;COLOR=vec4(COLOR.rgb*COLOR.a*(.55+.45*step(1.5,i)),1.);}
