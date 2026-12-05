"""Pack the photographed occlusion and roughness channels for Godot materials."""
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from pathlib import Path
import json
import subprocess
import sys
import numpy as np
from PIL import Image
from photographic import SOURCES

def fetch(url):
    return subprocess.check_output(['curl','-fsSL','--retry','2',url])

def prepare(spec):
    kind,source=spec
    data=json.loads(fetch('https://api.polyhaven.com/files/'+source))
    record=data.get('arm',{}).get('1k',{}).get('jpg')
    if not record: raise ValueError(f'No packed scan for {source}')
    raw=Image.open(BytesIO(fetch(record['url']))).convert('RGB').resize((512,512),Image.Resampling.LANCZOS)
    channels=np.asarray(raw,dtype=float)/255
    # Godot multiplies the roughness map by the authored material roughness.
    # Retain pits and scratches without making dry paint look like a mirror.
    rough=channels[:,:,1]
    center=np.median(rough)
    gain=1.5 if kind in ('metal','corrugated','stone') else 1.04
    response=np.clip(.87+gain*(rough-center),.34,1.)
    occlusion=.46+.54*channels[:,:,0]
    packed=np.stack((occlusion,response,np.zeros_like(response)),axis=2)
    Image.fromarray((packed*255).astype('uint8')).save(out/(kind+'_ar.jpg'),quality=92,subsampling=0,optimize=True)
    print(source,flush=True)
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
with ThreadPoolExecutor(max_workers=4) as executor:
    list(executor.map(prepare,SOURCES.items()))
