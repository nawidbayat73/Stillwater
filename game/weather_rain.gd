extends RefCounted
const RAIN=preload("res://weather_rain.gdshader")

static func street(parent: Node3D, at: Vector3, span: float, width: float, count: int) -> void:
	var sheet:=QuadMesh.new()
	sheet.size=Vector2.ONE
	var material:=ShaderMaterial.new()
	material.shader=RAIN
	material.set_shader_parameter("span",span)
	material.set_shader_parameter("width",width)
	sheet.material=material
	var drops:=MultiMesh.new()
	drops.transform_format=MultiMesh.TRANSFORM_3D
	drops.use_custom_data=true
	drops.mesh=sheet
	drops.instance_count=count
	var random:=RandomNumberGenerator.new()
	random.seed=18061998
	for i in count:
		drops.set_instance_transform(i,Transform3D.IDENTITY)
		drops.set_instance_custom_data(i,Color(random.randf(),random.randf(),random.randf(),random.randf()))
	drops.custom_aabb=AABB(Vector3(-span*.5-1,-.2,-width*.5-.4),Vector3(span+2,7,width+.8))
	var rain:=MultiMeshInstance3D.new()
	rain.multimesh=drops
	rain.position=at
	rain.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	parent.add_child(rain)
