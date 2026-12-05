extends SceneTree
## Photograph the shipped scenes from reachable eye-level positions.
var game: Node
var original: Node
var late: Node
var review: Camera3D
var output: String

func _initialize() -> void: call_deferred("run")

func shot(label: String) -> void:
	for i in 3: await RenderingServer.frame_post_draw
	var status:=root.get_texture().get_image().save_jpg(output.path_join(label+".jpg"),.94)
	if status!=OK: push_error(error_string(status))
	print("SHOT ",label)

func view(label: String,eye: Vector3,focus: Vector3,env: Environment,field: float) -> void:
	review.environment=env
	review.global_position=eye
	review.look_at(focus)
	review.fov=field
	review.make_current()
	await shot(label)

func local_view(label: String,eye: Vector3,focus: Vector3,field: float) -> void:
	late.body.position=eye-Vector3.UP*1.57
	late.camera.look_at(late.to_global(focus))
	late.camera.fov=field
	await shot(label)

func run() -> void:
	output=OS.get_cmdline_user_args()[0]
	DirAccess.make_dir_recursive_absolute(output)
	root.size=Vector2i(1280,800)
	game=load("res://main.tscn").instantiate()
	root.add_child(game)
	original=game.original
	original.start_new()
	original.interface.fade.color.a=0
	await process_frame
	game.direction.finish_intro(false)
	original.interface.hide()
	review=Camera3D.new()
	root.add_child(review)
	var harbor: Environment=game.direction.harbor_env
	var launch: Node3D=original.arrival.launch
	await view("01-hafenfahrt",launch.to_global(Vector3(0,1.88,-1.62)),Vector3(24,1.20,-14.51),harbor,71)
	var compass: Node3D=launch.find_child("Nasskompass*",true,false)
	if compass:
		await view("02-kompass",compass.to_global(Vector3(.11,1.64,.15)),compass.to_global(Vector3(-.14,1.26,.53)),harbor,66)
	original.arrival.hear_signal()
	original.arrival.elapsed=15.1
	original.arrival.tick(.01)
	original.arrival.land()
	await view("03-nordkai",Vector3(23.8,1.80,-14.17),Vector3(18.9,1.01,-16.53),harbor,71)
	game.direction.look_and_lighting("play",2,10,Vector3(40,5,-54))
	await view("04-blackcliff",Vector3(40.49,7.06,-47.48),Vector3(41.15,9.59,-52.62),game.direction.hill_env,75)
	game.direction.look_and_lighting("play",3,13,Vector3(75,5,-44))
	await view("05-telegraf",Vector3(74.85,7.01,-45.37),Vector3(75.69,6.70,-47.35),game.direction.ship_env,66)
	game.open_late()
	late=game.current
	late.layer.hide()
	late.set_physics_process(false)
	late.task=2
	late.build(0)
	await local_view("06-pumpwerk",Vector3(-2.62,1.62,-4.52),Vector3(-3.77,.89,-6.77),74)
	late.task=1
	late.build(1)
	late.act("phase")
	await local_view("07-hydrofon",Vector3(-.98,1.60,-5.06),Vector3(-1.85,1.19,-6.53),68)
	late.task=0
	late.build(2)
	await local_view("08-marktwagen",Vector3(-16.24,1.67,2.38),Vector3(-20.12,1.22,5.48),69)
	await local_view("09-kuestenlinie",Vector3(4,1.71,-19.05),Vector3(16,3,-48),75)
	late.task=3
	late.build(3)
	late.surge=33
	await local_view("10-sturmflut",Vector3(-14.76,1.68,1.27),Vector3(-23.69,1.09,4.52),74)
	await local_view("10b-sturmglocke",Vector3(23.75,1.68,-17.38),Vector3(21.83,1.58,-19.10),67)
	late.task=4
	late.build(3)
	await local_view("11-resonanz",Vector3(-2.01,1.69,2.98),Vector3(.06,1.90,-1.75),68)
	game.queue_free()
	await process_frame
	quit()
