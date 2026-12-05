extends RefCounted

const GROUPS := {
	"timber":["Walnut","Oak","Fir","Parquet","Driftwood"],
	"siding":["Blue siding","Sea green","Olive siding","Ivory","Garnet"],
	"stone":["Wet stone","Cliff","Fieldstone"],
	"plaster":["Plaster","Sage plaster","Concrete"],
	"metal":["Aged steel","Deep steel","Wet iron","Rust","Diamond plate","Vehicle paint","Cargo panel"],
	"corrugated":["Zinc"], "brick":["Brick","Brick dark"], "roof":["Roof slate","Roof russet"],
	"road":["Asphalt"], "sand":["Sand","Cork","Moss"], "bark":["Bark"],
	"leather":["Teal leather","Green cloth","Rouge cloth","Canvas"]
}
static var maps := {}

static func apply(mat: StandardMaterial3D, kind: String) -> void:
	if not maps.has(kind):
		var scan:=Image.load_from_file("res://weather/"+kind+"_ar.jpg")
		scan.generate_mipmaps()
		maps[kind]=ImageTexture.create_from_image(scan)
	mat.roughness_texture=maps[kind]
	mat.roughness_texture_channel=BaseMaterial3D.TEXTURE_CHANNEL_GREEN
	mat.ao_enabled=true
	mat.ao_texture=maps[kind]
	mat.ao_texture_channel=BaseMaterial3D.TEXTURE_CHANNEL_RED
	mat.ao_light_affect=.22

static func finish_set(model: Node) -> void:
	var seen: Dictionary={}
	for view: MeshInstance3D in model.find_children("*","MeshInstance3D",true,false):
		for index in view.mesh.get_surface_count():
			var mat:=view.mesh.surface_get_material(index) as StandardMaterial3D
			if not mat or seen.has(mat): continue
			seen[mat]=true
			if mat.resource_name=="Silver fir needles":
				mat.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
				mat.alpha_scissor_threshold=.19
				mat.cull_mode=BaseMaterial3D.CULL_DISABLED
				mat.backlight_enabled=true
				mat.backlight=Color("#3a4536")
			mat.texture_filter=BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC
			for kind: String in GROUPS:
				if mat.resource_name in GROUPS[kind]:
					apply(mat,kind)
					break
