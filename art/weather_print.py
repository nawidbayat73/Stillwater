"""Engraved instrument faces, foundry plates and a dated strip-chart for the coastal sets."""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SIZE=512
DIR=Path('/usr/share/fonts/truetype/dejavu')
def lettering(d, at, words, size, ink, face='DejaVuSansCondensed', anchor='mm'):
    name=DIR/(face+'.ttf')
    if not name.exists(): name=DIR/'DejaVuSans.ttf'
    d.text(at,words,fill=ink,font=ImageFont.truetype(str(name),size),anchor=anchor)
def polar(deg,r):
    a=math.radians(deg)
    return 256+math.sin(a)*r,256-math.cos(a)*r
def ring(d,r,colour,width=2):
    d.ellipse((256-r,256-r,256+r,256+r),outline=colour,width=width)
def atlas(path):
    rng=np.random.default_rng(1906)
    result=Image.new('RGB',(SIZE*4,SIZE*2))
    brass=(226,203,152); ink=(40,48,46); rust=(125,51,43)
    for index in range(8):
        dark=index in (0,3,5,7)
        base=[34,48,47] if dark else [214,205,172]
        dirt=rng.normal(0,2.8,(512,512,1))
        paper=Image.fromarray(np.uint8(np.clip(np.array(base)+dirt,0,255)))
        d=ImageDraw.Draw(paper)
        if index in (0,1,2):
            c=brass if dark else ink
            for r in (243,237,189): ring(d,r,c,2)
            for n in range(120):
                d.line([polar(n*3,229 if n%5 else 214),polar(n*3,236)],fill=c,width=2 if n%5 else 4)
            if index==0:
                for i,word in enumerate(['N','NO','O','SO','S','SW','W','NW']):
                    lettering(d,polar(i*45,168),word,27 if i%2 else 43,brass if i else (239,156,111),'DejaVuSerif')
                    a=i*45; length=141 if i%2==0 else 95
                    d.polygon([polar(a,length),polar(a+90,22),(256,256)],fill=brass)
                    d.polygon([polar(a,length),polar(a-90,22),(256,256)],fill=(130,131,105))
            elif index==1:
                for a,w in [(-116,'ZURÜCK'),(-71,'LANGSAM'),(-33,'HALB'),(0,'STOP'),(38,'HALB'),(75,'VOLL'),(117,'VORAUS')]:
                    lettering(d,polar(a,157),w,17,rust if a<0 else ink,'DejaVuSansCondensed-Bold')
                lettering(d,(256,305),'R I G E L',38,ink,'DejaVuSerif')
                lettering(d,(256,348),'MASCHINENTELEGRAF',18,ink)
                lettering(d,(256,379),'W. WARD   •   1967',15,rust)
            else:
                for i,v in enumerate(['0','2','4','6','8','10','12']):
                    lettering(d,polar(-128+i*42.66,166),v,31,ink)
                lettering(d,(256,318),'D R U C K',28,ink,'DejaVuSerif')
                lettering(d,(256,362),'bar   /   P–2',20,rust)
        elif index==4:
            for x in range(14,504,13): d.line((x,15,x,497),fill=(175,154,125),width=2 if x%65==14 else 1)
            for y in range(15,501,13): d.line((13,y,499,y),fill=(179,156,128),width=1)
            lettering(d,(256,52),'STILLWATER    •    REGISTRIERSTREIFEN',20,ink,'DejaVuSansMono')
            for j in range(3):
                pts=[(x,130+113*j+11*math.sin(x*.035+j)+3*math.sin(x*.29)+
                      (37*math.exp(-((x-115-91*j)/13)**2))*math.sin(x*.83)) for x in range(15,497)]
                d.line(pts,fill=ink if j!=1 else rust,width=3)
            lettering(d,(250,467),'17 NOV 1998       WACHE  02:16',18,ink,'DejaVuSansMono')
        else:
            c=brass if dark else ink
            d.rounded_rectangle((14,38,498,474),radius=15,outline=c,width=3)
            d.rounded_rectangle((22,47,490,465),radius=10,outline=c,width=1)
            specs={3:('NORDKAI','SEEZEICHENDIENST','STW   /   B • 04','TRAGLAST   450 kg'),
                   5:('PLATFORM 6','MAGNETTON • LABOR','P6   /   08','17.11.1998   /   BAND II'),
                   6:('FISCHAUKTION','STILLWATER','LOS   /   16','MORGENFANG   •   NORDKAI'),
                   7:('BLACKCLIFF','OPTISCHE WERKE','W–06   /   316','FRESNEL   •   4. ORDNUNG')}
            a,b,e,f=specs[index]
            lettering(d,(256,133),a,48,c,'DejaVuSerif')
            lettering(d,(256,206),b,24,c,'DejaVuSansCondensed-Bold')
            d.line((79,255,433,255),fill=c,width=3)
            lettering(d,(256,308),e,34,c,'DejaVuSansMono')
            lettering(d,(256,389),f,20,c)
        result.paste(paper,((index%4)*512,(index//4)*512))
    path.parent.mkdir(parents=True,exist_ok=True)
    result.save(path,quality=95,subsampling=0,optimize=True)
def radio_panel(path):
    rng=np.random.default_rng(16)
    paint=np.clip(np.array([37,49,49])+rng.normal(0,2.4,(512,640,1)),0,255).astype('uint8')
    plate=Image.fromarray(paint)
    d=ImageDraw.Draw(plate)
    bone=(230,224,200)
    d.rounded_rectangle((14,13,626,499),radius=18,outline=(135,141,123),width=4)
    lettering(d,(62,52),'WARD MARINE',34,bone,'DejaVuSansCondensed-Bold','lm')
    lettering(d,(579,56),'RS–16',26,(194,177,135),'DejaVuSansMono','rm')
    d.rounded_rectangle((38,91,602,288),radius=11,fill=(16,25,24),outline=(160,158,130),width=5)
    d.rounded_rectangle((50,101,590,277),radius=7,fill=(60,68,49))
    led=(225,214,150)
    lettering(d,(75,145),'KANAL',30,led,'DejaVuSansMono','lm')
    lettering(d,(550,191),'16',146,led,'DejaVuSansMono','rm')
    lettering(d,(74,223),'VHF   MHz',23,led,'DejaVuSansMono','lm')
    for i in range(10):
        d.rectangle((76+18*i,245-i//2,86+18*i,254),fill=led if i<7 else (89,96,72))
    lettering(d,(46,328),'156,800   /   SEEWACHE',25,bone,'DejaVuSansMono','lm')
    for i,word in enumerate(('LAUT','RAUSCH','RUF')):
        x=55+i*193
        d.line((x,368,x+112,368),fill=(156,143,109),width=3)
        lettering(d,(x,403),word,23,bone,'DejaVuSansCondensed','lm')
    lettering(d,(316,467),'ECHØ   •   STILLWATER   /   NORDKAI',17,(177,177,153),'DejaVuSansMono')
    plate.save(path,quality=95,subsampling=0,optimize=True)

if __name__=='__main__':
    target=Path(sys.argv[1])
    atlas(target)
    radio_panel(target.with_name('receiver_face.jpg'))
