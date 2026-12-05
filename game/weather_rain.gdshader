shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;
uniform float span=73.0;
uniform float width=7.6;
uniform float ceiling=6.4;
varying float strength;
void vertex(){
	vec4 seed=INSTANCE_CUSTOM;
	float cycle=fract(seed.y+TIME*(1.12+seed.w*.51));
	vec3 center=vec3((seed.x-.5)*span+cycle*.91,ceiling*(1.-cycle),(seed.z-.5)*width);
	vec3 side=normalize(INV_VIEW_MATRIX[0].xyz)*.009;
	VERTEX=center+side*(UV.x-.5)+vec3(-.052,.23,-.025)*(UV.y-.5);
	strength=smoothstep(.04,.18,cycle)*(1.-smoothstep(.88,1.,cycle));
}
void fragment(){
	float tip=pow(max(0.,1.-abs(UV.y*2.-1.)),.7);
	ALBEDO=vec3(.62,.72,.74);
	ALPHA=.22*tip*strength*(1.-smoothstep(11.,20.,length(VERTEX)));
}
