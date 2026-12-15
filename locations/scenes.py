"""Stage registry and layer composition. Stage coordinates 360 × 640."""
from dataclasses import dataclass
from math import sin,cos,pi
import art
import characters as m
from characters import push,pop,e,p,line,box
from . import landmarks as lm
from .artwork import rect,sky,sea,skyline,walk,railing,flower,garden,palm,sparkle
from .traffic import jet,car,giraffe,train,MILK,BLUE,PINK,TEAL,SUN

DAY=('1787ee','55d8ff','fff6c2')
SUNRISE=('6754d1','ef89b5','ffbd56')
COAST=('008ce5','57e8ff','ffffd4')

@dataclass(frozen=True)
class Place:
    title: str
    view: object
    colors: tuple
    sun: tuple
    floor: int
    extra: tuple
    idea: str


def downtown(t,d,live):
    skyline(t,d,284,121)
    lm.burj(178-d*.065,286,1.03,t)
    sea(t,d,286)
    lm.fountain(t,d)
    walk(t,d,371,0)
    railing(t,d,367)


def beach(t,d,live):
    skyline(t,d,281,31)
    lm.sail(219-d*.07,282)
    sea(t,d,284)
    for j,color in enumerate(('ecffff','ffdf90')):
        m.c.move_to(-1,422)
        for x in range(-4,369,4):
            m.c.line_to(x,325+x*.17+7*j+5*sin(t*2+x*.04)+2*cos(x*.09-t))
        m.c.line_to(366,422)
        m.end(color,None,0)
    walk(t,d,397,2)
    push(57-(d*.46)%550,395,-.12)
    line(BLUE,6,0,0,(0,-111))
    line('ffe5ac',3,0,0,(0,-109))
    for i in range(6):
        u=(i-3)*23
        p(PINK if i%2 else MILK,'bb4860',1.1,0,-116,
          (u*.55,-112,u,-87,u,-79),(u+11,-61,u+23,-75,u+23,-79),
          ((u+23)*.79,-106,(u+23)*.45,-112,0,-116))
    e(0,-116,4,5,SUN)
    pop()
    if live:
        push(83+17*sin(t*1.8),135+16*cos(t*2.3),-.26+.31*sin(t*2))
        line(PINK,2,0,26,(11,59,-35,57,4+16*sin(t*4),90))
        for i in range(4):
            p([PINK,SUN,TEAL,'9350e8'][i],MILK,.9,0,0,(0,-28),(21,0))
            m.c.rotate(pi/2)
        pop()


def bluewaters(t,d,live):
    skyline(t,d,289,53,True)
    lm.wheel(t,151-d*.063,161)
    sea(t,d,289,True)
    walk(t,d,376,1)
    railing(t,d)


def marina(t,d,live):
    skyline(t,d,293,172)
    lm.twisted(238-d*.094,293)
    sea(t,d,294)
    if live:
        lm.boat(t,(227+t*14-d*.23)%560-97,351,.98)
        lm.boat(t+.9,(420+t*10-d*.23)%520-75,319,.56)
    walk(t,d,383,4)
    railing(t,d,380)


def park(t,d,live):
    skyline(t,d,290,69)
    lm.burj(186-d*.053,292,.48,t)
    rect(0,289,360,138,'62cb43','c0e644','2bb867')
    lm.frame(178-d*.11,309,t)
    for i in range(21):
        x=(i*29-d*.17)%451-45
        h=16+12*cos(i*2.14)
        box(x,316-h,4,h,'8d5552')
        e(x,316-h,15,h*.79,'099b65')
        e(x-4,313-h,10,h*.56,'66c932')
    p('ffdc9a',None,0,157,311,(191,311),(54,351,396,326,257,400),
      (35,400),(277,351,38,352,157,311))
    for x in (52,316):
        garden(x,357,.92,t)
    walk(t,d,388,0)


def metro(t,d,live):
    skyline(t,d,328,132)
    lm.emirates(121-d*.085,289,1.07,1)
    lm.emirates(219-d*.085,288,.89,-1)
    train(t,d,visible=live)
    box(0,326,360,66,'4a5679')
    for j in range(10):
        box(61*j-d*.6%61,361,35,3,'fff3cc')
    box(0,328,360,3,SUN)
    if live:
        for j,col in enumerate(('fff2ba','ff4459','0cdbcb')):
            car(t,(t*82-d*.6+181*j+98)%540-90,354,.57,col,1,j==0)
        for j,col in enumerate(('ffb429','f7fdff')):
            car(t,(276-t*124-d*.73+j*270)%540-90,387,.84,col,-1)
    walk(t,d,394,0)
    railing(t,d,394)


def creek(t,d,live):
    skyline(t,d,289,52)
    for i in range(-1,6):
        lm.old_town(i*88+10-(d*.14)%88,289,(.68,1.02,.8,1.26,.83)[i%5])
    sea(t,d,290)
    if live:
        lm.boat(t,(t*12+218-d*.28)%600-110,357,1.13,True)
        lm.boat(t+.5,(t*10+370-d*.28)%540-77,319,.61,True)
    walk(t,d,384,0)
    railing(t,d,382)


def palm_resort(t,d,live):
    lm.atlantis(182-d*.08,276)
    for j in range(17):
        palm(t,j*25-(d*.13)%25,284,.12+.06*cos(j*2))
    sea(t,d,282)
    if live:
        lm.boat(t,(t*12+318-d*.28)%540-80,336,.61)
    walk(t,d,373,2)


def miracle(t,d,live):
    skyline(t,d,294,49)
    rect(0,290,360,125,'48af5c','d7ee67')
    lm.heart(183-d*.05,313,.46,t)
    lm.heart(180-d*.1,353,1.15,t)
    for i in range(8):
        garden(59*i-d*.23%59,349,.75,t)
    walk(t,d,381,4)
    if live:
        for j,col in enumerate((PINK,SUN,'6d46df')):
            x=180+89*sin(t*.72+j*2.5)
            push(x,187+50*cos(t*1.7+j*1.6),.42*sin(t*3+j))
            for side in (-1,1):
                w=4+3.6*cos(t*14+j)
                e(side*w,-4,w,9,col,BLUE,1.3,side*.6)
                e(side*w*.86,4,w*.7,5,col,BLUE,1.3)
                e(side*w,-5,1.7,2,MILK)
            e(0,0,1.7,7,BLUE)
            pop()


def desert(t,d,live):
    for i,col in enumerate(('e7906a','d36750','c05149','ee8c43','fca939')):
        x=190+127*sin(i*5)-18*sin(d*.004*(i+1))
        y=234+i*46
        p(col,None,0,-2,y+57,(44,y+52,x-86,y+35,x,y),
          (x+70,y+23,315,y+2,365,y+35),(365,646),(-2,646))
        p('ffcc65' if i%2 else 'ffdf80',None,0,-2,y+57,
          (44,y+52,x-86,y+35,x,y),(x-65,y+26,x-30,y+59,-2,y+93))
        line('ffed9e',2,-1,y+57,(44,y+52,x-86,y+35,x,y))
    p('fca939',None,0,-2,459,(66,426,98,482,193,459),(265,440,325,423,362,453),
      (362,485),(-2,485))
    rect(0,476,360,165,'fca939','ffc76b','ff9c52')
    for j in range(18):
        u=(j*53-d)%437-35
        v=475+(j*21)%167
        line('f58b4d',1.8,u,v,(u+8,v+3,u+14,v+3,u+31,v-2))
    for j,(x,y,z,c) in enumerate([(94,171,1.04,PINK),(264,138,.77,TEAL),
                                   (199,212,.43,'a64bd7'),(312,226,.31,'fc4b40')]):
        lm.balloon(t if live else 0,x+10*sin(t*.42+j)*live-d*.036,y,z,c)


LOCATIONS={
    'downtown': Place('Downtown · Dubai Fountain',downtown,DAY,(280,93),517,
                      ('jet','scooters'),'Кики дирижирует фонтанами. Последняя струя повторяет чих Бобби.'),
    'kite_beach': Place('Kite Beach · Burj Al Arab',beach,COAST,(85,71),505,
                        ('kite',),'Хвост воздушного змея щекочет нос спящему Бобби.'),
    'bluewaters': Place('Bluewaters · Ain Dubai',bluewaters,SUNRISE,(286,240),516,
                        ('scooters',),'Краб считает кабинки и снова и снова приветствует одну и ту же.'),
    'marina': Place('Dubai Marina Walk',marina,DAY,(74,112),514,
                    ('jet','yachts'),'Бобби машет каждой яхте. Из последней машет Кики.'),
    'zabeel': Place('Zabeel Park · Dubai Frame',park,COAST,(281,72),512,
                    ('scooters',),'Кики пытается сделать портрет. В рамку каждый раз въезжает жираф.'),
    'sheikh_zayed': Place('Sheikh Zayed Road · Emirates Towers',metro,DAY,(290,134),533,
                          ('jet','train','cars'),'Кики и Бобби ищут жёлтую машину с тротуара за оградой.'),
    'creek': Place('Dubai Creek · Al Fahidi',creek,('3e9afe','ffd18f','fff4b5'),(249,87),518,
                   ('abra',),'Краб управляет лодкой из скорлупы и обгоняет настоящую абру.'),
    'atlantis': Place('Palm Jumeirah · Atlantis',palm_resort,COAST,(63,95),516,
                      ('jet','yachts'),'Бобби строит дворец из песка. Утёнок требует бассейн.'),
    'miracle': Place('Dubai Miracle Garden',miracle,DAY,(288,62),517,
                     ('butterflies','scooters'),'Бабочка садится на шлем. Жираф ищет её на каждом цветке.'),
    'dunes': Place('Dubai Desert · Hot Air Balloons',desert,('5553ca','ff907c','ffdb76'),(173,134),521,
                   ('balloons',),'Кики пытается поймать тень воздушного шара, а Бобби ложится в неё спать.'),
}


def background(t,place='downtown',scroll=0,*,live=True,riders=True,decor=True):
    """Draw into characters.c. Returns a suggested baseline. Caller draws heroes next."""
    loc=LOCATIONS[place]
    push()
    prev=m.painter,m.t if hasattr(m,'t') else 0
    m.painter=art.paint
    m.t=t
    try:
        sky(t,scroll,loc.colors,loc.sun,place=='bluewaters')
        if live and 'jet' in loc.extra:
            jet((t*43-scroll*.042+(197 if place=='marina' else 328))%650-109,
                54+8*cos(t*.36),.68)
        loc.view(t,scroll,live)
        if decor and place not in ('miracle','dunes','sheikh_zayed'):
            # Deliberately frame the landmarks from different sides.
            left,right,height={
                'downtown':(-28,439,1.35), 'kite_beach':(-57,452,1.07),
                'bluewaters':(-111,384,1.04), 'marina':(-29,477,1.12),
                'zabeel':(-23,391,.72), 'creek':(-39,431,.83),
                'atlantis':(-71,479,1.15)
            }[place]
            for i,origin in enumerate((left,right)):
                x=(origin-scroll*.44+180)%960-180
                if -165<x<525:
                    palm(t,x,366,height,-1 if i else 1)
        if live and riders and 'scooters' in loc.extra:
            face=-1 if place in ('miracle','bluewaters') else 1
            for j in (0,1):
                x=(t*92-scroll*.73+161-j*123)%720-85
                giraffe(t,x if face==1 else 360-x,416+10*j,.73+.13*j,face,j==0,92)
        if decor and place in ('kite_beach','atlantis'):
            for i in range(5):
                x=(37+i*81-scroll)%405-15
                y=577+32*sin(i*7)
                push(x,y,i*1.25)
                for j in range(5):
                    m.c.rotate(2*pi/5)
                    e(0,-7,4,10,'fc805a')
                    e(0,-9,1.1,2,'ffd879')
                pop()
        if decor and place not in ('kite_beach','atlantis','dunes'):
            for i in range(3):
                x=(i*358+5-scroll+105)%1074-105
                if -96<x<456:
                    garden(x,634,1.42,t)
    finally:
        pop()
        m.painter,m.t=prev
    return loc.floor
