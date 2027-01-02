shader_type canvas_item;
uniform vec3 tint=vec3(1.);uniform float flash=0.;uniform vec3 fcol:source_color=vec3(1.);uniform vec4 aura=vec4(0.);
void fragment(){
	vec4 c=texture(TEXTURE,UV);
	c.rgb=mix(c.rgb*tint,fcol,flash);
	if(aura.a>.01&&c.a<.6){float m=0.;for(int i=0;i<8;i++){float a=float(i)*.7854;m=max(m,texture(TEXTURE,UV+vec2(cos(a),sin(a))*TEXTURE_PIXEL_SIZE*5.).a);}c=mix(vec4(aura.rgb,m*aura.a),c,c.a);}
	COLOR=c*COLOR.a;COLOR.a=c.a*COLOR.a;COLOR.rgb=c.rgb*mix(vec3(1.),vec3(1.),1.);
}
