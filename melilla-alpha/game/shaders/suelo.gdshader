shader_type canvas_item;
// suelo en perspectiva exacta: cada fila se desplaza segun su distancia. cam en pixeles del plano de lucha
uniform vec2 cam;uniform float vw=640.;uniform float fy=350.;uniform float y0=270.;
varying vec2 p;
void vertex(){p=VERTEX;}
void fragment(){
	vec2 s=floor(p)+.5;float r=(s.y+80.-295.)/(1.+cam.y/104.);float k=r/104.;
	vec2 im=vec2(600.+(s.x-vw*.5)+cam.x*k,295.+r-fy);vec2 sz=vec2(textureSize(TEXTURE,0));
	COLOR=texelFetch(TEXTURE,ivec2(int(clamp(im.x,0.,sz.x-1.)),int(clamp(im.y,0.,sz.y-1.))),0)*COLOR;
}
