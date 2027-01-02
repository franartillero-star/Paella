shader_type canvas_item;
// indice de color (L8) -> paleta. ghost: silueta de un solo color; flash: destello blanco
uniform sampler2D pal:filter_nearest;
uniform float row=0.;
uniform vec4 flash:source_color=vec4(1.,1.,1.,0.);
uniform vec4 tint:source_color=vec4(1.);
void fragment(){
	float i=floor(texture(TEXTURE,UV).r*255.+.5);
	if(i<.5)discard;
	vec4 c=texelFetch(pal,ivec2(int(i),int(row)),0);
	c.rgb*=tint.rgb;c.rgb=mix(c.rgb,flash.rgb,flash.a);c.a=1.;
	COLOR=vec4(c.rgb,COLOR.a*c.a);
}
