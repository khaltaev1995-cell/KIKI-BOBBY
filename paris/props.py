"""World-space snow, a knitted scarf, headwear and a wood toboggan."""
from .city import *
from office.cast import actor,duck,heart
from scooter.timing import LINES

def beret(x=0,y=0,z=1,a=0):
    push(x,y,a,z,z)
    panel(-5,-23,7,11,3,RASP,K,1.8)
    p(RASP,K,2.3,-28,1,(-49,-10,-23,-23,5,-18),(31,-15,35,-6,25,2),(12,7,-11,8,-28,1))
    line('ffca91',2.7,-26,-9,(-21,-15,-11,-16,-6,-15))
    panel(-26,-1,51,7,3,'bc124c',K,1.5)
    e(-19,1,3.6,3.6,SUN,K,.8)
    pop()

def knit():
    push(-4,-64,-.09)
    p(PEACOCK,K,4,-61,-4,(-71,-75,55,-81,62,1),(2,6))
    for j in range(-2,3):
        line('4983ce',2,14*j,-48,(j*18,-39,j*23,-29,j*23,-12))
    push(-3+4*sin(m.t*9),-60)
    for j in range(8):e(10*sin(j*pi/4),10*cos(j*pi/4),8,8,ICE,K,2)
    e(0,0,16,16,ICE);pop()
    panel(-67,-16,134,25,10,TEAL,K,3.8)
    for j in range(-5,6):line('0483ad',2,11*j,-11,(11*j-1,4))
    line('b4ffdf',3,-55,-12,(54,-12))
    e(34,-3,10,10,SUN,K,1.8);spark(34,-3,7)
    pop()

def kitty():beret(-3,-38,.96,.15+.032*sin(6*m.t))

def player(story,t,tag,x,y,z,mood='happy',*,hat=True,**kwargs):
    mouth=0
    for at,who,key in story['calls']:
        v=(t-at)/LINES[key][0]
        if tag==who and 0<v<1:
            mouth=sin(pi*v)**.61
    headgear=(kitty if tag=='k' else knit) if hat else None
    return actor(0,t,tag,x,y,z,mood,voice=mouth,hat=headgear,**kwargs)

def powder(x,y,t,start,z=1,back=0):
    dt=t-start
    if not 0<=dt<1:return
    for i in range(26):
        v=dt/(.45+.024*i)
        if v>=1:continue
        r=(2+7*abs(sin(i*7)))*z*(1-v*v)
        u=x+v*z*((45+36*cos(i))*sin(i*11)+back)
        h=y-(.27+.73*abs(sin(i*2.42)))*95*4*v*(1-v)*z
        e(u,h,r,r,ICE)

def ribbon(t,x,y,length,angle=0,w=18,wave=1):
    # Tangents set the stripe normals so the width is stable while it twists.
    if length<2:return
    push(x,y,angle)
    coords=[]
    for i in range(41):
        u=i/40
        dy=wave*sin(7*u-8*t)*min(21,.11*length)*sin(pi*u)
        coords.append((u*length,dy))
    for col,r in ((K,w+4),('ed1547',w),('ff5159',w*.56)):
        line(col,r,*coords[0],*coords[1:])
    for i in (3,6,33,36):
        u,v=coords[i]
        a,b=coords[i-1];c,d=coords[i+1]
        push(u,v,atan2(d-b,c-a))
        line('ffdb67',3,0,-w*.43,(0,w*.43));pop()
    for j in range(-2,3):
        line('99174f',2.5,length+w*.4,w*j*.17,(length+w*.83,w*j*.24+2*sin(t*13+j)))
    pop()

def loop(x,y,z,t):
    push(x,y,0,z,z)
    ribbon(t,11,0,28,.98+.14*sin(t*4),13,.21)
    panel(-32,-7,65,16,7,RASP,K,2)
    line('ffbc60',2,-25,-3,(19,-3))
    for a in (16,21):line('ffde67',2,a,-6,(a-3,7))
    e(18,2,8,8,RASP,K,1)
    pop()

def snowman(x,y,t,swing=0,wink=0):
    shadow(x,y,77,11,.58)
    push(x,y,swing)
    for j in (-1,1):
        line('6c3450',5,26*j,-51,(53*j,-68),(64*j,-91))
        line('6c3450',4,54*j,-70,(73*j,-72))
    e(0,-43,52,48,ICE,'70699f',2.4)
    for h in (-51,-28):e(0,h,5,5,NAVY,K,1.5)
    push(0,-108,-swing*.77)
    e(0,0,41,39,ICE,'776c9a',2.5)
    for j in (-1,1):
        e(26*j,6,7,4,'ff9ca1')
        if j>0 and wink:line(K,3,9,-4,(16,-11,21,-8,23,-6))
        else:
            e(16*j,-6,5.1,6.4,K)
            shine(16*j-1,-8,1.9)
    p('ff761d','934246',1.6,-5,0,(1,-6,5,-4,8,-3),(28,4),(7,7),(-4,10,-7,5,-5,0))
    for i in range(-3,4):e(i*5.1,19-.71*i*i,1.9,1.9,K)
    push(-1,-29,-.11)
    panel(-30,-42,56,43,7,NAVY,K,2.3)
    panel(-30,-18,56,14,2,TEAL,K,1.4)
    panel(-44,-7,89,12,6,NAVY,K,2)
    line(SNOW,6,-27,-41,(-14,-45,17,-44,23,-42))
    line('9e95d4',3,-23,-32,(-23,-23))
    pop();pop();pop()

def mound(x,y,z):
    push(x,y,0,z,z)
    shadow(0,0,65,8,.28)
    p(ICE,'a8cbea',1,-56,-4,(-44,-5,-40,-24,-22,-18),(-13,-39,18,-37,25,-18),(43,-21,45,-8,58,-4),(29,3,-37,5,-56,-4))
    pop()

def sled(x,y,z):
    push(x,y,0,z,z)
    for j in (-1,1):
        panel(69*j-5,-31,10,29,3,WOOD,K,2)
    for col,w in ((INK,11),('c44135',7),('ffbb47',3)):
        line(col,w,-99,-3,(86,-3),(125,-3,132,-32,116,-33),(109,-35,103,-27,110,-22))
    panel(-103,-37,205,16,6,WOOD,K,3)
    line('fff0b2',2,-95,-33,(93,-33))
    for j in range(-4,5):e(j*22,-27,2,2,'b8563c')
    pop()

def pennant(x,y):
    line(K,8,x,y,(x,y-176));line('ffcd63',4,x,y,(x,y-176))
    e(x,y-178,7,7,RED,INK,1.8)
    for i in range(5):
        for j in range(3):
            box(x-60+12*i,y-171+j*12,12.3,12.3,INK if (i+j)%2 else SNOW)
    line('3c2d5e',1,x-60,y-171,(x,y-171),(x,y-135),(x-60,y-135),(x-60,y-171))

