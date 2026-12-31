shader_type canvas_item;
render_mode blend_mul;
// Noche y oscuridad con luces a escalones tramados, como en los 16 bits
uniform vec4 L[32]; uniform vec4 C[32]; uniform int n=0; uniform vec3 amb=vec3(1.0); uniform vec2 tam; uniform float t;
void fragment(){
	vec2 p=floor(UV*tam); int x=int(p.x)&3; int y=int(p.y)&3; float b=(float((x^y)*4+(y&1)*1+(x&1)*2)-6.0)/16.0;
	vec3 c=amb;
	for(int i=0;i<n;i++){ float d=distance(p,L[i].xy)/L[i].z; if(d<1.0){ float k=clamp(1.15-d*d*1.15,0.0,1.0); k=floor(k*5.0+.5+b*.8)/5.0; c+=C[i].rgb*k*L[i].w; } }
	COLOR=vec4(min(c,vec3(1.12)),1.0);
}
