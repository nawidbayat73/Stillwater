"""Coastal work, weather observation and signal recording across seven chapters.

Coordinates inside each collection follow the playable scene. Rotating mechanisms
have their own origins, so needles, reels and machinery pivot on their actual axles.
"""
import math
import random

from mesh import Set, SOLID, TAU, PI
from shore import coil
from campaign import meter

SOLID['weather_print']=('d2c8a9',.64,.06,0)
SOLID['receiver_face']=('bbc5ae',.51,.05,0)
SOLID['optic_prism']=('96b9ac',.12,.15,0)

def card_uv(cell,u,v):
    return ((cell%4+.008+.984*u)/4,(1-cell//4+.008+.984*v)/2)

def label(m,cell,at,w,h):
    x,y,z=at
    coords=[(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)]
    m.quad(coords,'weather_print',[card_uv(cell,u,v) for u,v in [(0,0),(1,0),(1,1),(0,1)]])

def profile(m,at,sections,key):
    m.revolve(at,sections,key,36,(0,0,1))

def face(m,cell,at,r,horizontal=False):
    x,y,z=at
    vertices=[at]
    uv=[card_uv(cell,.5,.5)]
    for i in range(65):
        a=TAU*i/64
        dx,dy=math.cos(a),math.sin(a)
        vertices.append((x+dx*r,y if horizontal else y+dy*r,z-dy*r if horizontal else z))
        uv.append(card_uv(cell,.5+.5*dx,.5+.5*dy))
    faces=[(0,i,i+1) for i in range(1,65)]
    m.add(vertices,faces,'weather_print',[[uv[j] for j in f] for f in faces])

def screw(m,x,y,z,r=.012):
    profile(m,(x,y,z),[(0,r),(.003,r),(.005,r*.83)],'brass')
    m.box((x,y,z+.006),(r*1.25,r*.16,.002),'coal')

def dial(m,cell,at,r,angle):
    x,y,z=at
    profile(m,at,[(-r*.34,r*.83),(-r*.27,r*1.04),(-r*.15,r*1.075),(0,r*1.04)],'brass')
    face(m,cell,(x,y,z+.002),r)
    m.hoop((x,y,z+.004),r,.022*r,'brass',segments=56)
    a=math.radians(angle)
    dx,dy=math.sin(a),math.cos(a)
    m.beam((x-.14*r*dx,y-.14*r*dy,z+.009),(x+.79*r*dx,y+.79*r*dy,z+.009),.045*r,.012,'garnet')
    profile(m,(x,y,z+.009),[(0,.084*r),(.013,.066*r)],'brass')
    for deg in (43,139,220,318):
        a=math.radians(deg);screw(m,x+math.sin(a)*r*.93,y+math.cos(a)*r*.93,z+.003,r*.032)

def boat():
    reg=Set('weather_boat')
    m=reg.mesh('Nasskompass und kardanische Aufhängung')
    # The gauge sits directly on the fitted deck mesh, in mesh-local metres.
    x,y,z=.037,1.176,.497
    m.revolve((x,y,z),[(0,.12),(.018,.138),(.033,.13),(.043,.09),(.06,.069)],'brass',36)
    m.revolve((x,y+.055,z),[(0,.059),(.027,.096),(.059,.124),(.075,.128)],'deep_steel',40)
    m.hoop((x,y+.126,z),.133,.008,'brass','y',48)
    face(m,0,(x,y+.130,z),.122,True)
    m.revolve((x,y+.131,z),[(0,.012),(.007,.009)],'brass',12)
    for side in (-1,1):
        m.tube((x+side*.151,y+.016,z),(x+side*.151,y+.108,z),.012,'aged_steel')
        m.tube((x+side*.154,y+.103,z),(x+side*.115,y+.103,z),.009,'brass')
    radio=reg.mesh('Empfänger, Kanalwahl und Sprechtaste')
    # New knurled receiver face on the existing instrument, facing the helmsman.
    radio.soft((-.418,1.256,.343),(.358,.138,.049),'wet_iron',.016)
    for j in range(6):
        radio.box((-.458,1.213+j*.014,.316),(.112,.005,.006),'black')
    for x in [-.552,-.299]:
        radio.revolve((x,1.251,.313),[(0,.024),(.015,.026),(.025,.023)],'aged_steel',16,(0,0,-1))
        for i in range(8):
            a=TAU*i/8
            radio.tube((x+.024*math.cos(a),1.251+.024*math.sin(a),.299),(x+.024*math.cos(a),1.251+.024*math.sin(a),.307),.0025,'brass',5)
    radio.rope([(-.545,1.221,.341),(-.58,1.172,.307),(-.602,1.144,.192),(-.663,1.12,.174)],.009,'tar',8)
    # Printed top panel faces the helmsman. A metal lip shields the readout from spray.
    radio.soft((-.418,1.319,.519),(.349,.026,.314),'coal',.009)
    radio.quad([(-.254,1.333,.373),(-.582,1.333,.373),(-.582,1.333,.665),(-.254,1.333,.665)],
               'receiver_face',[(0,0),(1,0),(1,1),(0,1)])
    for sx in (-.576,-.260):
        for sz in (.380,.657):
            radio.revolve((sx,1.332,sz),[(0,.009),(.003,.008)],'aged_steel',12)
            radio.box((sx,1.336,sz),(.010,.0015,.002),'black',yaw=.46)
    for sz in (.397,.621):
        radio.soft((-.617,1.19,sz),(.057,.039,.071),'wet_iron',.007)
    radio.soft((-.649,1.23,.501),(.118,.108,.237),'tar',.037)
    radio.soft((-.701,1.235,.503),(.020,.063,.104),'garnet',.008)
    for k in range(7):
        radio.soft((-.648,1.286,.445+.014*k),(.080-.004*abs(k-3),.007,.005),'coal',.002)
    cord=[]
    for i in range(93):
        f=i/92; a=f*TAU*11
        cord.append((-.65+.010*math.cos(a)+.045*f,1.211-.114*math.sin(PI*f)+.011*math.sin(a),.391-.138*f))
    radio.rope(cord,.0042,'tar',6)
    rx=reg.mesh('ReceiverLamp')
    rx.revolve((-.553,1.335,.401),[(0,.008),(.005,.007),(.007,.005)],'volt',12)
    return reg

def basket(m,x,y,z,r):
    h=r*1.28
    m.revolve((x,y,z),[(0,r*.69),(.034,r*.73),(h*.77,r*1.025),(h,r*.96)],'cork',32,caps=False)
    m.revolve((x,y+.003,z),[(0,r*.71),(.022,r*.72)],'oak',30)
    for j in range(7):
        f=j/6
        m.hoop((x,y+.025+f*(h-.032),z),r*(.72+.29*math.sin(f*1.64)),.010,'rope' if j%3 else 'walnut','y',30)
    for j in range(20):
        a=j*TAU/20
        m.rope([(x+math.cos(a+.024*k)*r*(.72+.29*math.sin(k/4*1.64)),y+.014+k*(h-.016)/4,
                 z+math.sin(a+.024*k)*r*(.72+.29*math.sin(k/4*1.64))) for k in range(5)],.0075,'fir',5)
    for sign in (-1,1):
        m.rope([(x+sign*r*.95,y+h-.04,z-.068),(x+sign*r*1.02,y+h+.056,z-.051),
                (x+sign*r*1.03,y+h+.069,z+.034),(x+sign*r*.96,y+h-.025,z+.075)],.013,'rope',7)

def harbor():
    reg=Set('weather1')
    m=reg.mesh('Bootsdavit, Kettenzug und Flaschenblock',(19.74,.026,-16.55),PI*.50)
    m.revolve((0,0,0),[(0,.385),(.09,.385),(.116,.294),(.17,.273),(.21,.256)],'wet_iron',32)
    m.revolve((0,.19,0),[(0,.207),(.21,.214),(.24,.182),(1.85,.146),(2.03,.185),(2.17,.145)],'aged_steel',32)
    for i in range(6):
        a=i*TAU/6
        m.revolve((.316*math.cos(a),.084,.316*math.sin(a)),[(0,.034),(.035,.032)],'brass',6)
    for dx in (-.11,.11):
        m.beam((dx,1.85,0),(dx,2.77,.91),.082,.099,'aged_steel')
        m.beam((dx,2.77,.91),(dx,2.87,1.91),.078,.097,'aged_steel')
        m.tube((dx,2.17,0),(dx,2.93,1.91),.020,'zinc',9)
    m.hoop((0,2.80,1.83),.105,.035,'brass','x')
    for side in (-1,1):
        for i in range(14):
            m.hoop((side*.057,2.73-i*.054,1.84),.035,.007,'wet_iron','x' if i%2 else 'z',12)
    m.hoop((0,2.00,1.84),.083,.022,'aged_steel','x',20)
    m.rope([(0,1.96,1.84),(0,1.85,1.79),(0,1.83,1.72),(0,1.90,1.67)],.02,'brass',9)
    m.soft((0,1.12,.21),(.31,.38,.085),'wet_iron',.027)
    label(m,3,(0,1.12,.254),.29,.34)
    m.collision((0,1.08,0),(.46,2.16,.46))
    for j,(x,z) in enumerate([(18.0,-16.91),(18.53,-16.81),(18.12,-17.28)]):
        m2=reg.mesh('Reusenkorb '+str(j),(x,.044,z))
        basket(m2,0,0,0,.24)
        if j==0:
            for i in range(7):
                a=i*2.39
                m2.blob((.13*math.cos(a),.245+.025*(i%2),.12*math.sin(a)),(.06,.07,.07),'garnet' if i%3 else 'cork',segments=12,rings=6)
        m2.collision((0,.14,0),(.39,.28,.39))
    return reg

def blackcliff():
    reg=Set('weather2')
    x,y,z=40.19,5.36,-52.44
    m=reg.mesh('Wetterwarte, Isolatoren und Messmast',(x,y,z))
    for side in (-1,1):
        for end in (-1,1):
            m.tube((side*.36,.02,end*.30),(side*.071,3.98,end*.06),.039,'aged_steel',9,.61)
            m.revolve((side*.36,0,end*.30),[(0,.11),(.072,.11),(.083,.071)],'wet_iron',12)
        for j in range(5):
            f=j/5;g=(j+1)/5
            m.tube((side*(.36-.289*f),f*3.98,.30-.24*f),(-side*(.36-.289*g),g*3.98,.30-.24*g),.017,'zinc',8)
    m.revolve((0,3.95,0),[(0,.12),(.09,.095),(.13,.041),(.38,.035)],'brass',18)
    m.collision((0,1.37,0),(.48,2.74,.42))
    m.soft((0,1.46,.14),(.37,.45,.16),'sea_green',.034)
    dial(m,2,(0,1.47,.232),.145,48)
    rotor=reg.mesh('WindCups',(x,y+4.32,z))
    for i in range(3):
        a=TAU*i/3;u,v=math.cos(a),math.sin(a)
        rotor.tube((0,0,0),(.49*u,0,.49*v),.022,'chrome',10)
        # Hollow, open cups with rolled rims and a dark inner bowl.
        coord=(.48*u,0,.48*v);axis=(-v,0,u)
        rotor.revolve(coord,[(-.13,.017),(-.108,.076),(-.067,.119),(-.018,.142),(0,.145),(.007,.138)],'brass',24,axis,caps=False)
        rotor.revolve(coord,[(0,.135),(-.046,.117),(-.085,.072),(-.103,.012)],'deep_steel',24,axis,caps=False)
    rotor.revolve((0,-.045,0),[(0,.07),(.077,.085),(.125,.038)],'wet_iron',18)
    return reg

def ship():
    reg=Set('weather3')
    m=reg.mesh('Brückentelegraf, Glocke und Sprechrohr',(75.70,5.46,-47.47),-.17)
    m.revolve((0,0,0),[(0,.335),(.046,.342),(.087,.281),(.124,.231),(.22,.18),(.37,.123),(1.01,.102),(1.14,.167),(1.23,.20)],'brass',40)
    m.revolve((0,.30,0),[(0,.147),(.07,.141),(.085,.124),(.57,.112),(.61,.14)],'aged_steel',36)
    dial(m,1,(0,1.39,.108),.34,-41)
    profile(m,(0,1.39,-.10),[(0,.27),(.026,.324),(.065,.34),(.173,.341)],'aged_steel')
    m.rope([(-.017,1.41,.148),(-.154,1.61,.156),(-.289,1.77,.153),(-.319,1.80,.157)],.020,'brass',12)
    m.soft((-.326,1.795,.158),(.171,.060,.065),'walnut',.025)
    m.revolve((.284,1.12,0),[(0,.145),(.022,.151),(.037,.129),(.076,.108),(.124,.054),(.132,.043)],'brass',30)
    m.tube((.104,1.09,0),(.286,1.18,0),.026,'brass')
    for x in (-.18,.18):
        for z in (-.18,.18): m.revolve((x,.056,z),[(0,.036),(.026,.032)],'wet_iron',6)
    m.collision((0,.80,0),(.56,1.6,.41))
    return reg

def pump():
    reg=Set('weather4');x,y,z=-3.64,.017,-6.77
    m=reg.mesh('Kolbenpumpe P2, Öler und Manometer',(x,y,z))
    m.soft((0,.13,0),(2.05,.26,.87),'concrete',.07,solid=True)
    m.soft((0,.315,0),(1.86,.13,.68),'wet_iron',.035)
    for j,dx in enumerate([-.56,.0,.55]):
        m.revolve((dx,.36,0),[(0,.185),(.061,.208),(.095,.154),(.41,.148),(.44,.181),(.49,.178),(.54,.129)],'aged_steel',26)
        for i in range(8):
            a=TAU*i/8
            m.revolve((dx+.16*math.cos(a),.818,.16*math.sin(a)),[(0,.023),(.033,.02)],'brass',6)
        m.tube((dx,.866,0),(dx,1.021,-.11),.056,'copper',16)
        m.revolve((dx-.055,.916,.092),[(0,.035),(.024,.049),(.116,.049),(.137,.033)],'glass_amber',18)
    m.tube((-.76,1.08,-.13),(.85,1.08,-.13),.089,'rust',20)
    m.tube((.53,1.10,-.13),(.53,1.31,-.13),.029,'brass')
    dial(m,2,(.53,1.45,-.099),.170,33)
    wheel=reg.mesh('PumpFlywheel',(x-.43,y+.626,z+.33))
    wheel.hoop((0,0,0),.366,.052,'garnet',segments=48)
    wheel.hoop((0,0,.046),.356,.026,'aged_steel',segments=48)
    for j in range(6):
        a=j*TAU/6
        wheel.rope([(0,0,0),(.18*math.cos(a+.17),.18*math.sin(a+.17),0),(.334*math.cos(a),.334*math.sin(a),0)],.029,'garnet',10)
    profile(wheel,(0,0,0),[(-.057,.086),(.072,.079),(.105,.058)],'brass')
    m.collision((0,.68,.01),(1.73,.80,.63))
    m.light((-.20,1.88,.8),'#edbb8d',.87,4.7,False)
    for name,xx in [('InletIndex',-4.65),('BypassIndex',-2.64)]:
        zz=-10.78+.427
        valves=reg.mesh(name+'Plate',(xx,.918,zz))
        profile(valves,(0,0,0),[(0,.108),(.007,.111),(.014,.104)],'brass')
        profile(valves,(0,0,.014),[(0,.096),(.005,.096)],'porcelain')
        for k in range(13):
            a=(-.82+k*.14)
            valves.beam((.076*math.sin(a),.076*math.cos(a),.021),(.090*math.sin(a),.090*math.cos(a),.021),
                        .005,.005,'garnet' if k<4 else 'ink')
        pointer=reg.mesh(name,(xx,.918,zz+.027))
        pointer.beam((0,-.026,0),(0,.081,0),.010,.007,'garnet')
        profile(pointer,(0,0,0),[(0,.015),(.012,.012)],'brass')
    return reg

def recorder():
    reg=Set('weather5')
    # A portable instrument trolley at the side of the main laboratory passage.
    x,y,z=-1.85,.012,-6.54
    m=reg.mesh('Hydrofonwagen, Bandführung und Andruckrolle',(x,y,z))
    for sx in (-.43,.43):
        for sz in (-.222,.222):
            m.hoop((sx,.080,sz),.058,.023,'tire','x',16)
            m.tube((sx,.14,sz),(sx,.82,sz),.029,'chrome',10)
    m.soft((0,.24,0),(.96,.075,.49),'aged_steel',.029)
    m.soft((0,.81,0),(1.01,.069,.60),'sand_enamel',.032)
    m.soft((0,1.20,-.026),(.94,.73,.265),'deep_steel',.048)
    m.soft((0,1.20,.12),(.897,.68,.032),'sand_enamel',.017)
    for j in range(2):
        xx=-.212+j*.425
        wheel=reg.mesh('TapeSupply' if j==0 else 'TapeTakeup',(x+xx,y+1.348,z+.167))
        profile(wheel,(0,0,0),[(-.030,.160),(-.012,.163),(.011,.148),(.032,.15)],'walnut')
        wheel.hoop((0,0,.033),.159,.008,'chrome',segments=48)
        wheel.hoop((0,0,.033),.109,.007,'aged_steel',segments=40)
        for k in range(3):
            a=TAU*k/3
            wheel.beam((.027*math.cos(a-.37),.027*math.sin(a-.37),.037),
                       (.148*math.cos(a),.148*math.sin(a),.037),.031,.028,'chrome')
        profile(wheel,(0,0,.030),[(0,.045),(.025,.038),(.033,.021)],'black')
    m.rope([(-.35,1.274,.183),(-.295,1.148,.183),(-.206,1.077,.183),(.198,1.077,.183),(.297,1.148,.183),(.352,1.274,.183)],.006,'walnut',6)
    for xx in (-.296,-.189,.192,.294):
        profile(m,(xx,1.13,.14),[(0,.032),(.059,.026)],'chrome')
    m.soft((0,1.093,.165),(.24,.102,.056),'wet_iron',.016)
    for j in range(6):
        m.soft((-.31+.098*j,.966,.151),(.082,.043,.039),'garnet' if j==5 else 'ivory',.011)
    label(m,5,(.327,.996,.143),.156,.136)
    m.collision((0,.79,0),(.95,1.52,.53))
    m.light((-.16,2.14,.47),'#a2cec3',.69,4.0,False)
    return reg

def market():
    reg=Set('weather6');x,y,z=-19.20,.08,4.87
    m=reg.mesh('Marktwagen am Morgenkai',(x,y,z),-.19)
    for xx in (-.51,.51):
        m.hoop((xx,.374,0),.34,.039,'tire','x',42)
        m.hoop((xx,.374,0),.308,.017,'zinc','x',40)
        for i in range(14):
            a=TAU*i/14
            m.tube((xx,.374,0),(xx,.374+.301*math.cos(a),.301*math.sin(a)),.009,'chrome',6)
        for end in (-.68,.64):
            m.beam((xx*.91,.42,end),(xx*.91,.77,end),.06,.062,'oak')
    m.tube((-.59,.374,0),(.59,.374,0),.038,'wet_iron',12)
    for i in range(7):
        m.soft((-.401+i*.132,.711,0),(.122,.094,1.56),'driftwood',.018)
    for side in (-1,1):
        m.beam((side*.43,.596,.07),(side*.43,.816,1.21),.056,.058,'walnut')
        m.box((side*.469,.809,0),(.045,.15,1.51),'sea_green')
    label(m,6,(0,.771,.795),.537,.231)
    for j,(xx,zz,r) in enumerate([(-.185,-.40,.207),(.19,-.29,.19),(-.03,.22,.262)]):
        basket(m,xx,.762,zz,r)
        for i in range(4):
            fy=.765+r*1.12+.031*(i%2)
            fx=xx-.086+.049*i;fz=zz-.028+.032*(i%3)
            m.blob((fx,fy,fz),(.034,.031,r*.65),'chrome',segments=12,rings=6)
            m.add([(fx,fy,fz-r*.49),(fx-.041,fy+.006,fz-r*.82),(fx+.039,fy+.008,fz-r*.78)],[(0,1,2),(2,1,0)],'glass_green')
            m.blob((fx+.024,fy+.011,fz+r*.40),(.006,.006,.006),'ink',segments=8,rings=4)
    m.collision((0,.52,0),(.99,.97,1.58))
    # A timber canopy with a scalloped, sagging cloth roof and tied corners.
    for sign in (-1,1):
        m.tube((sign*.455,.83,-.65),(sign*.455,2.09,-.65),.026,'walnut',10)
        m.tube((sign*.455,2.07,-.65),(sign*.455,1.90,.64),.018,'brass')
        m.rope([(sign*.455,.85,.67),(sign*.455,1.89,.64),(sign*.455,2.04,-.65)],.007,'rope')
    for j in range(10):
        a,b=-.575+j*.115,-.575+(j+1)*.115
        mat='canvas' if j%2 else 'garnet'
        def roof(u,v):
            return (u,2.12-.19*v-.047*math.sin(v*PI)-.033*max(0,1-(u/.57)**2),-.72+1.47*v)
        for k in range(5):
            q=[roof(a,k/5),roof(a,(k+1)/5),roof(b,(k+1)/5),roof(b,k/5)]
            m.quad(q,mat);m.quad(list(reversed(q)),mat)
        pts=[roof(a,1),roof(b,1),(b,1.85,.75),((a+b)*.5,1.823,.755),(a,1.85,.75)]
        m.add(pts,[tuple(reversed(range(5))),tuple(range(5))],mat)
    return reg

def lantern():
    reg=Set('weather7')
    m=reg.mesh('Fundament und Kühlleitungen der Signaloptik',(0,0,-1.82))
    m.revolve((0,.15,0),[(0,.69),(.18,.67),(.22,.55),(.41,.49),(.51,.42),(.76,.38),(.80,.46)],'aged_steel',48)
    for step in range(7):
        m.hoop((0,.41+step*.055,0),.473-.011*step,.026,'copper','y',40)
    for i in range(6):
        a=i*TAU/6;u,v=math.cos(a),math.sin(a)
        m.rope([(u*1.54,.166,v*1.54),(u*.83,.19,v*.82),(u*.58,.39,v*.59),(u*.51,.77,v*.51)],.054,'wet_iron',10)
        m.revolve((u*.52,.31,v*.52),[(0,.073),(.048,.072)],'brass',6)
    optic=reg.mesh('FresnelDrum',(0,1.0,-1.82))
    for y,r in [(0,.45),(.12,.487),(1.32,.497),(1.41,.46)]:
        optic.revolve((0,y,0),[(0,r),(.028,r+.026),(.054,r+.014)],'brass',54)
    # Stepped annular prisms on both halves of a fourth-order drum lens.
    for j in range(20):
        h=.161+j*.057
        r=.438-.133*(abs(j-9.5)/9.5)**1.5
        optic.revolve((0,h,0),[(0,r-.020),(.035,r+.027),(.053,r+.033),(.056,r-.021)],'optic_prism',64,caps=False)
    emitter=reg.mesh('FresnelEmitter',(0,1.0,-1.82))
    emitter.revolve((0,.39,0),[(0,.126),(.18,.158),(.45,.159),(.71,.118)],'bulb',30)
    for i in range(6):
        a=TAU*i/6
        optic.tube((.482*math.cos(a),.13,.482*math.sin(a)),(.482*math.cos(a),1.32,.482*math.sin(a)),.021,'brass',10)
    label(m,7,(0,.44,.495),.358,.223)
    return reg

def islands():
    reg=Set('weather_bay')
    coast=reg.mesh('TidalHeadlands')
    rng=random.Random(384317)
    # Ridges are shaped along a spine. The same fissures carry from the tidal rock
    # benches to the cap, with a different windward and sheltered face.
    for n,(x,z,length,width,height,yaw) in enumerate([
        (55,-82,35,10,7.3,.15),(81,-78,18,6,3.8,-.4),(108,-50,21,6,5.5,.9),
        (74,19,19,6,3.6,.47),(65,25,11,3,1.64,.18),(31,-71,9,3,2.2,-.37),
        (57,10,6,2.6,1.45,.42),(81,-62,5.1,2.2,1.26,.3)]):
        phases=[rng.uniform(-PI,PI) for i in range(4)]
        ring_count=80
        rows=[]
        for j,(radius,lift) in enumerate([(1.11,-2.9),(1.03,-.52),(.97,.03),(.93,.22),(.94,.30),(.85,.55),(.76,.71),(.58,.88),(.30,.97),(.04,1.0)]):
            for i in range(ring_count):
                a=i*TAU/ring_count;ca,sa=math.cos(a),math.sin(a)
                ledge=1+.09*math.sin(5*a+phases[0])+.057*math.cos(9*a+phases[1])+.036*math.sin(17*a+phases[2])
                xx=length*.5*ca*radius*ledge
                zz=width*.5*sa*radius*ledge+.09*width*math.sin(2.4*ca+phases[3])
                ht=(.64+.16*ca+.12*math.sin(3*a+phases[2])+.055*math.cos(9*a))*(height if j>=2 else 1)
                yy=(lift*ht if j>=2 else lift)+.036*math.sin(7*a+j)
                rows.append((x+xx*math.cos(yaw)-zz*math.sin(yaw),yy,z+zz*math.cos(yaw)+xx*math.sin(yaw)))
        for j in range(9):
            for i in range(ring_count):
                k=(i+1)%ring_count
                ids=[j*ring_count+i,(j+1)*ring_count+i,(j+1)*ring_count+k,j*ring_count+k]
                vertices=[rows[t] for t in ids]
                key='moss' if j>=7 else ('wet_stone' if j<=2 or j==4 else 'cliff')
                coast.add(vertices,[(0,1,2),(0,2,3)],key,smooth=True)
        for i in range(1,ring_count-1):
            coast.add([rows[9*ring_count+k] for k in (0,i+1,i)],[(0,1,2)],'moss')
        for q in range(11):
            a=rng.uniform(-PI,PI);ca=math.cos(a);sa=math.sin(a)
            xx=length*.56*ca;zz=width*.64*sa
            coast.blob((x+xx*math.cos(yaw)-zz*math.sin(yaw),-.34,z+zz*math.cos(yaw)+xx*math.sin(yaw)),
                (rng.uniform(.43,1.20),rng.uniform(.38,.84),rng.uniform(.39,1.35)),'wet_stone',rng,13,6,.22)
    return reg

def build():
    from weather_places import buildings, cave_formations, plant_beds, station_architecture, storm_bell
    pier=harbor()
    buildings(pier)
    tunnel=pump()
    cave_formations(tunnel)
    laboratory=recorder()
    station_architecture(laboratory)
    quay=market()
    plant_beds(quay,[(-31,.04,-19.12),(-16.1,.04,-20.3),(-1.26,.04,-19.55),(18.74,.04,-19.44),
                     (-17.8,.035,6.85),(14.55,.038,7.25),(32.4,.035,-6.39)])
    return [boat(),pier,blackcliff(),ship(),tunnel,laboratory,quay,lantern(),storm_bell(),islands()]
