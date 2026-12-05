"""Export the placed landmark sets and an editable collection per chapter."""
from pathlib import Path
import json
import sys
import bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from build_scenery import export_model
from weather import build

directory,blend=map(Path,sys.argv[sys.argv.index('--')+1:])
directory.mkdir(parents=True,exist_ok=True)
blend.parent.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
for index,region in enumerate(build()):
    objects=region.finish()
    export_model(directory,region,objects)
    (directory/(region.name+'.json')).write_text(json.dumps(region.data,separators=(',',':'))+'\n')
    print(region.name,len(objects),sum(len(o.data.polygons) for o in objects),'faces')
    for obj in objects:
        obj.location.x+=index*38
bpy.context.scene.unit_settings.system='METRIC'
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True)
