shader_type spatial;
render_mode cull_disabled, specular_disabled;

#include "res://wave_detail.gdshaderinc"
uniform sampler2D sky_map : source_color, filter_linear_mipmap, repeat_enable;
uniform float wind=0.24;
uniform bool street=false;
varying vec3 world;

float ripple(vec2 p, float time) {
	return sin(p.x*.67+p.y*.71+time)*.066
		+sin(p.x*.88-p.y*1.29-time*1.49)*.048
		+sin(-p.x*2.2+p.y*2.23+time*1.81)*.018;
}

float lamp_glint(vec3 local_point,vec3 reflected_dir,vec3 lamp) {
	vec3 d=lamp-local_point;
	float peak=pow(max(0.,dot(normalize(d),reflected_dir)),85.);
	return peak/(1.+.039*dot(d,d));
}

void vertex() {
	vec3 p=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz;
	float amp=street ? .42 : .98;
	VERTEX.y+=ripple(p.xz,TIME*1.2)*wind*amp;
	world=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz;
}

void fragment() {
	vec2 p=world.xz;
	float tx=TIME*1.2;
	float e=.085;
	float h0=ripple(p,tx);
	float amp=wind*(street ? .42 : .98);
	float spectral=sin(p.y*19.0+p.x*8.0+sin(p.x*3.1)+TIME*4.9);
	vec2 small=-wind_slope(p,tx)*.44;
	if(wind>.6){
		float close=1.-smoothstep(.035,.13,max(length(dFdx(p)),length(dFdy(p))));
		small+=rain_rings(p,TIME)*close*(street ? .22 : .09);
	}
	vec3 n=normalize(vec3(amp*(h0-ripple(p+vec2(e,0),tx))/e+small.x*wind,1.0,
		amp*(h0-ripple(p+vec2(0,e),tx))/e+small.y*wind));
	NORMAL=normalize((VIEW_MATRIX*vec4(n,0.0)).xyz);
	float sheen=pow(1.0-max(dot(NORMAL,VIEW),0.0),3.0);
	vec3 deep=street ? vec3(.073,.116,.129) : vec3(.068,.195,.225);
	vec3 light=street ? vec3(.22,.282,.30) : vec3(.38,.48,.49);
	float crest=smoothstep(.083,.131,h0)*wind;
	float foam=street ? 0.0 : crest*exp(-abs(world.z+27.0)*.27)*.67;
	vec3 eye=normalize((INV_VIEW_MATRIX*vec4(VIEW,0.0)).xyz);
	vec3 reflected=photo_reflection(sky_map,reflect(-eye,n),wind>.6 ? .18 : .68);
	reflected=reflect_local(VERTEX,reflect(-VIEW,NORMAL),PROJECTION_MATRIX,INV_PROJECTION_MATRIX,reflected);
	float fresnel=.043+.63*sheen;
	ALBEDO=mix(deep,light,sheen*.38)*(1.-fresnel)*.71+vec3(.29,.32,.30)*foam;
	EMISSION=reflected*fresnel*(wind>.6 ? .46 : .84);
	if(street){
		// In shallow water the submerged road is still visible under the reflections.
		vec2 offset=clamp(NORMAL.xy*.0019,vec2(-.005),vec2(.005));
		vec3 bed=textureLod(reflected_scene,clamp(SCREEN_UV+offset,vec2(.002),vec2(.998)),0.).rgb;
		float thickness=max(.035,world.y-.018)/max(.16,abs(eye.y));
		EMISSION+=bed*exp(-thickness*vec3(2.4,1.8,1.55))*.48*(1.-fresnel);
		vec3 local=world-MODEL_MATRIX[3].xyz;
		local.y=world.y;
		vec3 reflected_dir=reflect(-eye,n);
		float shine=0.;
		for(int j=0;j<5;j++){
			float along=j==0 ? -33. : (j==1 ? -18. : (j==2 ? 0. : (j==3 ? 17. : 34.)));
			shine+=lamp_glint(local,reflected_dir,vec3(along+.72,3.202,-5.82));
			shine+=lamp_glint(local,reflected_dir,vec3(along-.72,3.202,5.82));
		}
		EMISSION+=vec3(.69,.43,.22)*shine+vec3(.021,.034,.039)*(.6+sheen);
	}
	ROUGHNESS=.22+spectral*.035;
	METALLIC=.065;
}
