"""Location-specific architecture, shore plants and flood marks."""
import math
import random

from mesh import PI, TAU, Set
from shore import crate
from weather import label, basket

def plant_beds(region,positions):
    rnd=random.Random(31606)
    patch=region.mesh('Salzwiesen, Strandhafer und Grasnelken')
    for x,y,z in positions:
        for i in range(10):
            tx=x+rnd.uniform(-.68,.68);tz=z+rnd.uniform(-.32,.32)
            for k in range(7):
                a=rnd.uniform(0,TAU);dx,dz=math.cos(a),math.sin(a)
                h=rnd.uniform(.16,.51);w=rnd.uniform(.012,.030)
                pts=[]
                for t in (0,.34,.68,1):
                    reach=(.026+t*t*h*.71);wid=w*(1-.94*t)
                    for side in (-1,1):
                        pts.append((tx+dx*reach-side*dz*wid,y+h*(t-.21*t*t),tz+dz*reach+side*dx*wid))
                for j in range(3):
                    n=j*2;v=[pts[n],pts[n+1],pts[n+3],pts[n+2]]
                    patch.quad(v,'leaf_light' if (i+k)%4==0 else 'leaf')
                    patch.quad(v[::-1],'moss_green')
            if i%3==0:
                for k in range(3):
                    xx=tx+rnd.uniform(-.075,.075);zz=tz+rnd.uniform(-.065,.065)
                    h=rnd.uniform(.21,.41)
                    patch.tube((tx,y,tz),(xx,y+h,zz),.007,'leaf',6,.68)
                    for petal in range(5):
                        a=petal*TAU/5
                        patch.blob((xx+math.cos(a)*.021,y+h+.009*(petal%2),zz+math.sin(a)*.021),
                                   (.021,.017,.021),'flower' if petal%2 else 'petal',segments=7,rings=4)

def buildings(region):
    wh=region.mesh('Netzhalle, Dachreiter und Ablufthauben',(13.52,.022,-22.70),-PI/2)
    # A glazed clerestory sits astride the ridge of the existing pitched roof.
    for side in (-1,1):
        for j in range(8):
            x=-1.98+j*.565
            wh.box((x,6.11,side*.553),(.527,.515,.033),'glass_green')
            wh.box((x+.274,6.11,side*.558),(.044,.62,.074),'aged_steel')
        wh.box((0,5.86,side*.55),(4.65,.094,.13),'zinc')
        wh.box((0,6.38,side*.55),(4.65,.092,.13),'wet_iron')
        coords=[(-2.39,6.385,side*.69),(2.39,6.385,side*.69),(2.39,6.65,0),(-2.39,6.65,0)]
        wh.quad(coords if side>0 else coords[::-1],'zinc')
        for q in range(12):
            xx=-2.25+.404*q
            wh.tube((xx,6.40,side*.68),(xx,6.659,0),.017,'aged_steel',7)
    for xx in (-2.28,2.28):
        wh.box((xx,6.03,0),(.07,.67,1.10),'aged_steel')
    for xx,zz in [(-4.83,1.05),(4.39,-1.30)]:
        wh.revolve((xx,5.42,zz),[(0,.207),(.45,.19),(.52,.267),(.58,.274),(.73,.18),(.77,.052)],'zinc',24)
    store=region.mesh('Ladentür, Stoffmarkise und Gemüseauslage',(10.6,.016,-2.7),-PI/2)
    # The shop faces the road; the cloth and brackets hang above head height.
    for i in range(17):
        x=-4.44+.248*i
        points=[(x,2.85,4.29),(x+.25,2.85,4.29),(x+.25,2.47,5.26),(x,2.47,5.26)]
        colour='canvas' if i%2 else 'sea_green'
        store.quad(points,colour);store.quad(points[::-1],colour)
        edge=[(x,2.47,5.26),(x+.25,2.47,5.26),(x+.25,2.35,5.26),(x+.125,2.315,5.26),(x,2.35,5.26)]
        store.add(edge,[(4,3,2,1,0)],colour)
    for xx in (-4.44,-.24):
        store.tube((xx,2.09,4.29),(xx,2.45,5.22),.028,'wet_iron',10)
    for j in range(2):
        xx=-4.07+j*.83
        crate(store,xx,.018,4.77,.74,.50,.40,'driftwood',True)
        for k in range(12):
            store.blob((xx-.24+k%4*.144,.413+.024*math.cos(k*11),4.61+k//4*.132),(.079,.071,.074),
                       'peel' if j else 'moss_green',segments=12,rings=6)
    plant_beds(region,[(4.26,.028,17.4),(-4.02,.022,5.52),(15.96,.032,-8.12),(15.3,.03,-25.17),(-4.55,.02,-28.3)])

def station_architecture(region):
    ceiling=region.mesh('Lüftung und Prüfschreiber im Forschungsgang')
    for z in [8.14,-3.86,-16.2,-28.1,-40.3]:
        ceiling.soft((-.17,3.015,z),(1.24,.185,.88),'sand_enamel',.043)
        for j in range(10):
            ceiling.box((-.66+j*.11,2.909,z),(.047,.036,.69),'aged_steel')
        for xx in (-.70,.36):
            ceiling.tube((xx,2.913,z-.4),(xx,2.913,z+.4),.017,'brass',7)
    sheet=region.mesh('Seismogramm am Messwagen',(-1.85,.012,-6.54))
    sheet.soft((.013,.55,.084),(.44,.40,.093),'deep_steel',.024)
    label(sheet,4,(.013,.55,.135),.39,.31)
    for u in (-1,1):
        sheet.tube((u*.21,.711,.137),(u*.21,.375,.138),.011,'chrome',8)
    sheet.rope([(-.32,.857,-.12),(-.39,.71,-.13),(-.28,.435,-.07),(-.22,.442,0)],.015,'tar',8)

def cave_formations(region):
    m=region.mesh('Kalkfahnen und feuchte Sinterbänke')
    rnd=random.Random(1741)
    for side,z0 in [(-1,8.35),(1,-4.72),(-1,-18.80),(1,-30.33),(-1,-39.81)]:
        for j in range(13):
            z=z0+rnd.uniform(-.73,.73)
            x=side*rnd.uniform(6.26,7.36)
            h=rnd.uniform(.45,1.26);r=rnd.uniform(.095,.22)
            m.revolve((x,.06,z),[(0,r*1.6),(h*.15,r*1.23),(h*.37,r*.86),(h*.65,r*.75),(h*.87,r*.42),(h,.016)],
                      'fieldstone' if j%3 else 'wet_stone',11)
        for k in range(7):
            x=side*rnd.uniform(3.83,5.64);z=z0+rnd.uniform(-.86,.86);h=rnd.uniform(.41,.89)
            m.revolve((x,3.51,z),[(-h,.012),(-h*.73,.045),(-h*.46,.073),(-.15,.151),(.27,.204)],'fieldstone',11)

def storm_bell():
    reg=Set('weather_storm')
    m=reg.mesh('Sturmglocke und historischer Pegel',(21.85,.014,-19.05))
    for sign in (-1,1):
        m.soft((sign*.48,1.22,0),(.126,2.44,.15),'driftwood',.025,solid=True)
        m.box((sign*.48,.18,0),(.176,.35,.195),'wet_iron')
    m.box((0,2.42,0),(1.20,.135,.186),'oak')
    m.beam((-.46,1.97,0),(-.13,2.41,0),.08,.111,'oak')
    m.beam((.46,1.97,0),(.13,2.41,0),.08,.111,'oak')
    bell=reg.mesh('StormBell',(21.85,2.29,-19.05))
    bell.hoop((0,-.045,0),.085,.020,'aged_steel','x',20)
    bell.revolve((0,-.60,0),[(0,.331),(.035,.34),(.071,.316),(.15,.239),(.285,.179),(.393,.14),(.437,.068)],'brass',40,caps=False)
    bell.revolve((0,-.24,0),[(-.41,.054),(-.35,.067),(-.29,.032),(0,.018)],'wet_iron',14)
    bell.rope([(0,-.61,0),(.015,-.92,.025),(.04,-1.14,.043)],.014,'rope',7)
    m.soft((.49,1.10,.10),(.19,1.64,.06),'ivory',.014)
    for j in range(29):
        m.box((.49- (.019 if j%5 else 0),.34+j*.055,.135),(.085 if j%5 else .15,.011,.014),'garnet')
    m.box((.48,1.35,.144),(.30,.051,.035),'signal')
    m.collision((0,1.65,0),(.73,.79,.53))
    return reg
