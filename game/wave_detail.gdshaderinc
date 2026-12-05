// Surface slopes in metres. Fade capillary detail below the pixel footprint.
uniform sampler2D reflected_scene : hint_screen_texture, repeat_disable, filter_linear;
uniform sampler2D scene_depth : hint_depth_texture, repeat_disable, filter_nearest;

float hash_wave(vec2 p) {
	vec3 v=fract(p.xyx*vec3(.1031,.11369,.13787));
	v+=dot(v,v.yzx+19.19);
	return fract((v.x+v.y)*v.z);
}
float breakup(vec2 p) {
	vec2 i=floor(p),u=fract(p);
	u=u*u*(3.-2.*u);
	return mix(mix(hash_wave(i),hash_wave(i+vec2(1,0)),u.x),mix(hash_wave(i+vec2(0,1)),hash_wave(i+vec2(1)),u.x),u.y);
}
vec2 wind_slope(vec2 p,float t) {
	float domain=breakup(p*.39+vec2(t*.06,-t*.04))*5.2;
	float lod=1.0-smoothstep(.04,.31,max(length(dFdx(p)),length(dFdy(p))));
	vec2 slope=vec2(.65,.39)*cos(dot(p,vec2(.71,.55))+domain+t*1.07)*.060
		+vec2(.51,-.99)*cos(dot(p,vec2(.44,-.89))-domain*.53-t*1.43)*.048;
	vec2 chop=vec2(breakup(p*vec2(1.71,3.8)+t*.31),breakup(p.yx*vec2(2.94,1.31)-t*.23))-.5;
	return slope+chop*(.115+.063*lod)+lod*vec2(.029,.020)*sin(p*3.4+domain+t*1.6);
}

vec3 reflect_local(vec3 water,vec3 direction,mat4 proj,mat4 inv_proj,vec3 fallback) {
	// Test the opaque coast, pilings and buildings along the reflected ray.
	// Off-screen rays fall back to the same sky that lights the scene.
	float distance_along=.36;
	for(int i=0;i<12;i++){
		vec3 sample_point=water+direction*distance_along;
		vec4 clip=proj*vec4(sample_point,1.);
		if(clip.w<=0.) break;
		vec2 uv=clip.xy/clip.w*.5+.5;
		if(any(lessThan(uv,vec2(.004)))||any(greaterThan(uv,vec2(.996))))break;
		float depth=textureLod(scene_depth,uv,0.).r;
		float ndc=mix(CLIP_SPACE_FAR,1.,depth);
		vec4 actual=inv_proj*vec4(uv*2.-1.,ndc,1.);
		float difference=actual.z/actual.w-sample_point.z;
		if(depth>.0001 && difference>0. && difference<.22+distance_along*.087){
			float edge=min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y));
			return mix(fallback,textureLod(reflected_scene,uv,0.).rgb,
				.91*smoothstep(.006,.069,edge)*(1.-smoothstep(20.,36.,distance_along)));
		}
		distance_along=distance_along*1.34+.31;
	}
	return fallback;
}

vec2 rain_rings(vec2 p,float t){
	vec2 grid=p*2.1;
	vec2 id=floor(grid);
	vec2 local=fract(grid)-.5;
	float seed=fract(sin(dot(id,vec2(31.7,168.3)))*41563.43);
	float age=fract(t*1.18+seed);
	vec2 radial=local-(vec2(seed,fract(seed*18.57))-.5)*.24;
	float radius=length(radial);
	float wave=radius-age*.46;
	float edge=1.0-smoothstep(.27,.44,radius);
	return radial/max(.025,radius)*sin(wave*79.0)*exp(-abs(wave)*25.0)*edge*(1.0-age);
}

vec3 photo_reflection(sampler2D panorama,vec3 direction,float turn){
	vec2 uv=vec2(atan(direction.z,direction.x)/TAU+.5+turn,
		min(.492,acos(clamp(direction.y,-1.,1.))/PI));
	return textureLod(panorama,uv,1.8).rgb;
}
