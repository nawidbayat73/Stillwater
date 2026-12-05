"""Build fir LODs from sampled needles and retain the UVs of the simplified coastal scans."""
from pathlib import Path
import json
import math
import random
import sys
import bpy
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mesh import Set, TAU, MATERIALS
from build_scenery import export_model

source,game,blend=map(Path,sys.argv[sys.argv.index('--')+1:])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
reg=Set('weather_nature')
mat=bpy.data.materials.new('Silver fir needles')
mat.use_nodes=True
mat.use_backface_culling=False
bsdf=mat.node_tree.nodes.get('Principled BSDF')
image=mat.node_tree.nodes.new('ShaderNodeTexImage')
image.image=bpy.data.images.load(str(source/'fir_bough.png'))
image.image.pack()
mat.node_tree.links.new(image.outputs['Color'],bsdf.inputs['Base Color'])
mat.node_tree.links.new(image.outputs['Alpha'],bsdf.inputs['Alpha'])
bsdf.inputs['Roughness'].default_value=.84
MATERIALS['needles']=mat

def pine(name,seed,far):
    rnd=random.Random(seed)
    m=reg.mesh(name)
    h=7.6
    lean=rnd.uniform(-.19,.19)
    m.revolve((0,-.06,0),[(0,.16),(.27,.13),(1.6,.105),(3.86,.074),(5.63,.042),(7.56,.012)],'bark',9)
    levels=11 if far else 16
    for j in range(levels):
        t=(j+.28)/levels
        y=.92+t*6.51
        radius=(1-t)**.70*(1.87 if seed%2 else 1.65)+.10
        spin=rnd.uniform(0,TAU)
        count=4 if far else 6
        for k in range(count):
            angle=spin+k*TAU/count+rnd.uniform(-.24,.24)
            u,v=math.cos(angle),math.sin(angle);dx,dz=-v,u
            length=radius*rnd.uniform(.79,1.14)
            end=y-(1-t)*rnd.uniform(.38,.73)+t*.13
            center=(lean*t,y,0)
            m.tube(center,(lean*t+u*length*.81,end+.034,v*length*.81),.035*(1-t)+.014,'bark',6,.22)
            width=length*(.33 if far else .30)+.07
            # A folded five-column surface gives the frond an arched profile in side view.
            coords=[];uv=[]
            for row in range(4):
                t1=row/3
                for col in range(3):
                    side=col-1;offset=side*width
                    yy=y+(end-y)*t1-.19*math.sin(t1*math.pi)+.08*t1*t1-abs(side)*width*.61
                    coords.append((lean*t+u*length*t1+dx*offset,yy,v*length*t1+dz*offset))
                    uv.append((col*.5,t1))
            for row in range(3):
                for col in range(2):
                    a=row*3+col;f=(a,a+3,a+4,a+1)
                    m.add(coords,[f],'needles',[[uv[i] for i in f]],smooth=True)
            if not far and j<levels-2:
                for side in (-1,1):
                    a=angle+side*.65;ux,vz=math.cos(a),math.sin(a);w=width*.69
                    ox,oz=lean*t+u*length*.34,v*length*.34
                    qu=[(ox+vz*w,y-.14,oz-ux*w),(ox-vz*w,y-.14,oz+ux*w),
                        (ox+ux*length*.69-vz*w,end-.17,oz+vz*length*.69+ux*w),
                        (ox+ux*length*.69+vz*w,end-.17,oz+vz*length*.69-ux*w)]
                    m.quad(qu,'needles',[(0,0),(1,0),(1,1),(0,1)])
for i in range(2):
    pine(f'Fir{i}',106+i,False)
    pine(f'Fir{i}Far',106+i,True)
objects=reg.finish()
for i,src in enumerate(('coast_rocks_05','rock_09')):
    bpy.ops.import_scene.gltf(filepath=str(source/(src+'-low.glb')))
    rock=next(o for o in bpy.context.selected_objects if o.type=='MESH')
    # Bake glTF node transforms into the mesh and centre it on the origin.
    rock.data.transform(rock.matrix_world)
    rock.parent=None
    from mathutils import Matrix
    rock.matrix_world=Matrix.Identity(4)
    lo=Vector([min(v.co[k] for v in rock.data.vertices) for k in range(3)])
    hi=Vector([max(v.co[k] for v in rock.data.vertices) for k in range(3)])
    for v in rock.data.vertices:
        v.co-=Vector(((hi.x+lo.x)/2,(hi.y+lo.y)/2,lo.z))
        v.co/=max(hi.x-lo.x,hi.y-lo.y)
    rock.name=f'CoastRock{i}'
    objects.append(rock)
    distant=rock.copy()
    distant.data=rock.data.copy()
    bpy.context.collection.objects.link(distant)
    distant.name=f'CoastRock{i}Far'
    bpy.context.view_layer.objects.active=distant
    lod=distant.modifiers.new('Fernansicht','DECIMATE')
    lod.ratio=.13
    bpy.ops.object.modifier_apply(modifier=lod.name)
    objects.append(distant)
export_model(game,reg,objects)
(game/'weather_nature.json').write_text('{"colliders":[],"lamps":[],"anchors":{}}\n')
for i,o in enumerate(objects):o.location.x+=i*5.7
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(blend),compress=True)
