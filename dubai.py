"""Stylized waterfronts. The background never prints a place name."""
from math import sin,cos,pi
import art,trip,characters
from characters import e,p,box,line
def background(t,place='jumeirah',scroll=0):
    if place not in ('jumeirah','jbr'):
        from locations import background as stage
        return stage(t,place,scroll)
    trip.t=t;trip.c=characters.c
    trip.sky(3)
    if place=='jumeirah':
        # Sail hotel from the beach.
        p('f6fafa','38769b',3,138,365,(182,161),(244,212,258,310,224,365))
        p('61b9d3',None,0,153,358,(183,183),(219,241,233,306,212,358))
        for j in range(10):
            line('d9ffff',4,157+j*3,348-15*j,(216-j*j*.35,348-15*j))
        line('fdfae4',7,135,365,(186,140))
        line('fdfae4',5,174,208,(140,208))
        e(145,205,16,4,'427d9d')
    elif place=='jbr':
        characters.push(-scroll*.12,0)
        for j in range(15):
            y=291+sin(j*4)*28
            box(43*j,y,39,110,'e7bc8c')
            for i in range(6):box(43*j+4,y+6+12*i,29,6,'5485a1')
        for j in range(24):
            a=j*pi/12
            line('fbf3e3',1.6,180,223,(180+113*cos(a),223+113*sin(a)))
            e(180+113*cos(a),223+113*sin(a),7,4,'367ca1')
        e(180,223,113,113,None,'ffffff',5)
        for x in (120,240):line('fffde6',8,x,360,(180,223))
        characters.pop()
    else:raise ValueError(place)
    art.wash(355,120,'139eca','51ead9')
    for i in range(24): e((i*47+sin(t*2+i)*6)%370,365+i*2.7,8,1.5,'bdfffa')
    trip.water(415+sin(t*2)*4,'f7ffff')
    trip.water(426+sin(t*2)*4,'ffda93')
    for i in range(14):e((i*31-scroll)%434,530+51*sin(i*7),7,1.7,'e8ad61')
    trip.palm(-25-scroll*.47,454,1.31);trip.palm(387-scroll*.47,461,1.18)
    if scroll>140:trip.palm(712-scroll*.47,460,1.1)
