"""Fetch the credited CC0 scans and simplify their mesh topology before Blender import."""
import argparse
import json
from pathlib import Path
import subprocess

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('directory',type=Path)
parser.add_argument('--gltfpack',default='gltfpack')
args=parser.parse_args()
args.directory.mkdir(parents=True,exist_ok=True)

def metadata(name):
    raw=subprocess.check_output(['curl','-fsSL','--retry','2','https://api.polyhaven.com/files/'+name])
    return json.loads(raw)

def download(url,path):
    path.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(['curl','-fsSL','--retry','2',url,'-o',str(path)],check=True)

for name in ['coast_rocks_05','rock_09']:
    entry=metadata(name)['gltf']['1k']['gltf']
    folder=args.directory/name
    source=folder/(name+'.gltf')
    download(entry['url'],source)
    for filename,asset in entry['include'].items():
        download(asset['url'],folder/filename)
    subprocess.run([args.gltfpack,'-i',str(source),'-o',str(args.directory/(name+'-low.glb')),
                    '-si','0.008','-sa','-noq'],check=True)
fir=metadata('fir_tree_01')
for field in ('twig_diff','twig_alpha'):
    download(fir[field]['1k']['jpg']['url'],args.directory/(field+'.jpg'))
for name in ('belfast_sunset_puresky','kloofendal_overcast_puresky'):
    download(metadata(name)['hdri']['2k']['hdr']['url'],args.directory/(name+'.hdr'))
