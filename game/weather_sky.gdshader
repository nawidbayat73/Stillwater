shader_type sky;
uniform sampler2D clouds : source_color, filter_linear_mipmap, repeat_enable;
uniform vec3 exposure_tint : source_color = vec3(1.0);
uniform float turn = 0.67;
uniform float strength = 1.0;

void sky() {
	vec3 d=normalize(EYEDIR);
	vec2 uv=vec2(atan(d.z,d.x)/TAU+0.5+turn,acos(clamp(d.y,-1.0,1.0))/PI);
	vec3 sky=texture(clouds,vec2(uv.x,min(uv.y,.495))).rgb;
	float underside=smoothstep(-.26,.025,d.y);
	COLOR=sky*exposure_tint*strength*mix(.17,1.0,underside);
}
