"""Grade Poly Haven's 2K PureSky panoramas for the compatibility renderer."""
from pathlib import Path
import subprocess
import sys
import numpy as np
from PIL import Image

folder, output = map(Path, sys.argv[1:])
output.mkdir(parents=True, exist_ok=True)
for source, name, exposure, tint in [
    ('belfast_sunset_puresky','sundown',.44,(1.02,.96,.92)),
    ('kloofendal_overcast_puresky','squall',.36,(.84,.93,1.04)),
]:
    raw = subprocess.check_output(['ffmpeg','-v','error','-i',str(folder/(source+'.hdr')),
        '-frames:v','1','-pix_fmt','gbrpf32le','-f','rawvideo','-'])
    rgb = np.frombuffer(raw,'<f4').reshape(3,1024,2048)[[2,0,1]].transpose(1,2,0)
    # Anchor exposure to the upper hemisphere, then roll off high cloud highlights.
    lum = rgb @ np.array([.2126,.7152,.0722])
    rgb = rgb * exposure / np.median(lum[60:480]) * tint
    lum = rgb @ np.array([.2126,.7152,.0722])
    rgb *= (1 / (1 + lum[...,None]*.83))
    srgb = 1.055*np.maximum(rgb,0)**(1/2.4)-.055
    Image.fromarray((np.clip(srgb,0,1)*255).astype('uint8')).save(output/(name+'.jpg'),quality=94,subsampling=0,optimize=True)
