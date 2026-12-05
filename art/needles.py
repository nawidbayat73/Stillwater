"""Compose sampled fir twigs along a single woody bough for an alpha-tested foliage card."""
import math
from pathlib import Path
import random
import sys
import numpy as np
from PIL import Image, ImageDraw

folder=Path(sys.argv[1])
src=Image.open(folder/'twig_diff.jpg').convert('RGBA')
src.putalpha(Image.open(folder/'twig_alpha.jpg').convert('L'))
# UV islands of the three photographed fronds, excluding the bark strip.
twigs=[src.crop(tuple(int(c/440*src.width) for c in box)) for box in [
    (135,174,281,341),(279,196,422,365),(282,10,419,163),(78,16,185,138)]]
out=Image.new('RGBA',(640,896))
d=ImageDraw.Draw(out)
d.line([(319,882),(313,730),(325,547),(316,292),(326,89)],fill=(91,80,54,255),width=10)
rng=random.Random(6316)
for i in reversed(range(17)):
    t=i/17
    yy=820-t*669
    for side in (-1,1):
        twig=twigs[rng.randrange(len(twigs))]
        size=round((.50+.67*math.sin((1-t)*1.54))*200)
        part=twig.resize((int(size*.85),size),Image.Resampling.LANCZOS)
        angle=side*(45+23*(1-t)+rng.uniform(-8,8))
        part=part.rotate(angle,Image.Resampling.BICUBIC,expand=True)
        theta=math.radians(angle)
        pos=(int(320-size*.40*math.sin(theta)-part.width*.5),int(yy-size*.40*math.cos(theta)-part.height*.5))
        out.alpha_composite(part,pos)
top=twigs[1].resize((128,178),Image.Resampling.LANCZOS);out.alpha_composite(top,(260,28))
bounds=out.getbbox();out=out.crop(bounds)
# Dilate edge colours into transparent texels to keep distant mip levels green.
arr=np.asarray(out).copy()
empty=arr[:,:,3]<8
arr[empty,:3]=np.array([60,72,48],dtype=np.uint8)
Image.fromarray(arr).save(folder/'fir_bough.png',optimize=True)
