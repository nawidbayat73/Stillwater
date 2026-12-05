extends SceneTree
## Exercise a return to the menu and reload using the on-disk campaign save.
var game: Node
var late: Node
var failures := 0

func _initialize() -> void:
	call_deferred("run")

func expect(ok: bool, label: String) -> void:
	if ok:
		print("PASS ",label)
	else:
		printerr("FAIL ",label)
		failures+=1

func reopen() -> void:
	game.close_late()
	await process_frame
	game.open_late()
	late=game.current
	await physics_frame

func run() -> void:
	game=load("res://main.tscn").instantiate()
	root.add_child(game)
	await process_frame
	game.open_late()
	late=game.current
	late.act("ebb")
	late.act("inlet")
	await reopen()
	expect(late.badges.get("inlet",false) and (not late.scene_data.has("inlet") or late.scene_data.inlet.rotation.z>0),"pump inlet survives reopening the campaign")
	late.task=0
	late.build(1)
	late.act("coupler")
	late.act("phase")
	await reopen()
	expect(late.past and late.scene_data.rubble.position.y>4,"archive phase and physical passage survive reopening")
	if not late.past: late.act("phase")
	late.act("archive")
	late.overlay("Pause","",[])
	for i in 550: await physics_frame
	expect(is_instance_valid(late.film) and late.task==1,"pause freezes the archive film until resumed")
	late.dismiss()
	for i in 550: await physics_frame
	expect(late.task==2,"archive completes after resuming")
	late.task=0
	late.build(2)
	for id in ["log","photo","family","mara","mara"]: late.act(id)
	await reopen()
	expect(late.story_index==2,"Mara resumes at the next line after reopening")
	late.task=3
	late.build(3)
	late.body.position=Vector3(7,.13,-16.5)
	for i in 6: await physics_frame
	await reopen()
	expect(late.escaped_ward and late.body.position.z< -15.4,"the escape through house Ward resumes behind the barrier")
	late.task=4
	late.build(3)
	late.act("digit0")
	late.act("digit1")
	await reopen()
	expect(late.digits==[1,1,0] and late.scene_data.value1.text=="1","physical dials and their labels survive reopening")
	quit(1 if failures>0 else 0)
