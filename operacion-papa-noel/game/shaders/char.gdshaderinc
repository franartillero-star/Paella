// Personajes: PBR estilizado con luz envolvente calida (piel/lana), GGX y contraluz de borde.
uniform sampler2D ta:source_color,filter_linear_mipmap;
uniform sampler2D tn:hint_normal,filter_linear_mipmap;
uniform sampler2D tr:filter_linear_mipmap;
#ifdef GONE
uniform float gone=0.;
#endif
void fragment(){
#ifdef GONE
	float n=fract(sin(dot(floor(UV*220.),vec2(12.9898,78.233)))*43758.5453);if(n<gone)discard;EMISSION=vec3(.4,.8,1.)*3.*step(n,gone+.12)*step(.01,gone);
#endif
	vec3 a=texture(ta,UV).rgb;vec3 o=texture(tr,UV).rgb;ALBEDO=a;AO=o.r;ROUGHNESS=clamp(o.g,.16,1.);METALLIC=o.b*.8;NORMAL_MAP=texture(tn,UV).rgb;NORMAL_MAP_DEPTH=1.1;SPECULAR=.45;
}
void light(){
	float nl=dot(NORMAL,LIGHT);vec3 c=LIGHT_COLOR*ATTENUATION/PI;
	vec3 w=max(vec3(nl)+vec3(.34,.20,.15),0.)/(vec3(1.)+vec3(.34,.20,.15));DIFFUSE_LIGHT+=c*w*(1.-METALLIC);
	vec3 h=normalize(LIGHT+VIEW);float nh=max(dot(NORMAL,h),0.),nv=max(dot(NORMAL,VIEW),.05),L=max(nl,0.),al=ROUGHNESS*ROUGHNESS,a2=al*al,d=nh*nh*(a2-1.)+1.;
	float D=a2/max(d*d,1e-4);float k=al*.5;float V=.25/max((L*(1.-k)+k)*(nv*(1.-k)+k),.02);float f=pow(1.-max(dot(VIEW,h),0.),5.);vec3 F0=mix(vec3(.04),ALBEDO,METALLIC);
	SPECULAR_LIGHT+=min(D*V,9.)*(F0+(1.-F0)*f)*L*c*SPECULAR_AMOUNT;
	float r=pow(1.-nv,3.)*smoothstep(-.25,.5,nl);DIFFUSE_LIGHT+=c*r*.55;
}
