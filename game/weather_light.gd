extends RefCounted
## Use the same photographed sky as the backdrop and the reflected environment.
const SHADER = preload("res://weather_sky.gdshader")
static var maps := {}

static func make_sky(overcast: bool, rotation: float, tint: Color, strength: float) -> Sky:
	var key: String="squall" if overcast else "sundown"
	if not maps.has(key):
		var image:=Image.load_from_file("res://weather/"+key+".jpg")
		image.generate_mipmaps()
		maps[key]=ImageTexture.create_from_image(image)
	var material:=ShaderMaterial.new()
	material.shader=SHADER
	material.set_shader_parameter("clouds",maps[key])
	material.set_shader_parameter("turn",rotation)
	material.set_shader_parameter("exposure_tint",tint)
	material.set_shader_parameter("strength",strength)
	var sky:=Sky.new()
	sky.radiance_size=Sky.RADIANCE_SIZE_128
	sky.sky_material=material
	return sky
