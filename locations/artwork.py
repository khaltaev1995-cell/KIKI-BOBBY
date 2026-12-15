"""Vector scenery shared between the ten Dubai stages."""
from math import pi,sin,cos
import characters as m
from characters import e,p,box,line,push,pop,C
import art
from .traffic import MILK,BLUE,TEAL,SUN,PINK

def rect(x,y,w,h,*colors,side=False):
    art.ramp(C.LinearGradient(x,y,x+w if side else x,y if side else y+h),colors)
    m.c.rectangle(x,y,w,h)
    m.c.fill()


def sparkle(x,y,z):
    push(x,y,0,z,z)
    p('fffef4',None,0,0,-1,(.14,-.21),(.82,0),(.13,.15),(0,1),(-.14,.21),(-.82,0),(-.13,-.16))
    pop()


def sky(t,d,colors,sun,night):
    rect(0,0,360,640,*colors,colors[-1],colors[-1])
    x,y=sun
    art.glow(x,y,127,'ffed87',.87)
    e(x,y,30 if night else 26,30 if night else 26,'fffac6')
    for i in range(8):
        x=(i*139+67-t*(2+i%2)-d*.027)%544-90
        y=49+i*33+18*sin(i*5)
        z=.43+.12*(i%4)
        push(x,y,0,z,z)
        for dx,dy,r in [(-32,-4,19),(-5,-15,28),(25,-7,17),(46,0,11)]:
            e(dx,dy,r,r,'ffd5b3' if night else 'fffdf1')
        e(0,4,66,10,'ffd5b3' if night else 'fffdf1')
        e(7,9,63,6,'ffafa2' if night else 'c4edff')
        pop()
    if night:
        for i in range(22):
            sparkle((23+i*137)%360,10+(i*41)%132,1.5+sin(t*3+i))


def skyline(t,d,floor=292,h=105,night=False):
    for layer in range(2):
        step=(17,32)[layer]
        for j in range(-1,360//step+3):
            x=j*step-d*(.06+.05*layer)%step
            i=j+int(d*(.06+.05*layer)//step)
            ht=h*(.36+.36*(1+sin(i*5.3+layer*3)))*(.75 if not layer else 1)
            y=floor-ht
            if not layer:
                box(x,y,step-1,ht,'9667af' if night else '8dcee7')
                box(x+5,y-6,7,7,'9667af' if night else '8dcee7')
                continue
            a,b,c=('6658a2','343475','ffaf79') if night else (
                ('8bd7ec','3287bd','fef2c4') if i%3 else ('ffd590','d3856b','fffbdd'))
            rect(x,y,step-3,ht,a,b)
            box(x+21,y,8,ht,b)
            if i%3==1:
                box(x+5,y-8,19,9,b)
                line(c,1.5,x+15,y-21,(x+15,y-4))
            elif i%3==2:
                p(a,None,0,x,y+1,(x+21,y-17),(x+29,y+1))
            for r in range(int((ht-5)/8)):
                if i%2:
                    box(x+2,y+4+8*r,17,2,c if r%4 else a)
                else:
                    for k in range(3):
                        box(x+3+k*6,y+4+8*r,3,4,c if (r+k)%4 else b)
            line(c,1.5,x+1,y,(x+1,floor))
    box(0,floor-3,360,5,'72608e' if night else '276d89')


def palm(t,x,y,z,flip=1):
    push(x,y,0,z*flip,z)
    p('a55436','73394b',1.5,-12,0,(-18,-81,5,-118,-2,-172),
      (7,-172),(13,-126,0,-69,10,0))
    line('ef9a46',4,-6,-3,(-15,-80,8,-145,1,-161))
    for j in range(12):
        y=-7-j*13
        x=-2-3*sin(j*.5)
        line('854039',2.7,x-7,y,(x+6,y-5))
    push(2,-170,.042*sin(t*2.6+x))
    for i in range(8):
        push(0,0,-3.58+i*.56,.75+.26*cos(i*3),.84)
        p('007c68' if i%2 else '00996a','116666',1,0,0,(37,-45,92,-33,112,31),
          (89,18),(83,3),(83,15),(65,6),(56,-8),(59,4),(41,0),(33,-10),(35,-1))
        p('8ac83a' if i%2 else '42c659',None,0,1,-1,
          (37,-31,84,-21,108,26),(85,-32,39,-45,1,-1))
        line('b7e24b',1.6,1,-2,(42,-26,86,-14,110,27))
        pop()
    for dx,dy in [(-8,2),(6,5),(-2,10)]:
        e(dx,dy,6,6,'b95825','744039',1.1)
        e(dx-2,dy-2,2,1.4,'ffd55d')
    pop()
    pop()


def flower(x,y,z,i):
    push(x,y,i*1.2,z,z)
    a,b=[('ee2e68','ff8394'),('ff9320','ffdf52'),('9540df','d998ff'),
         ('ff4a8a','ffb9b2'),('fdf2e1','ffffff')][i%5]
    for j in range(5):
        m.c.rotate(2*pi/5)
        e(0,-4,3.2,4.5,a)
        e(-.7,-5.3,1.8,2.1,b)
    e(0,0,3,3,'ffaa1a')
    e(-.7,-.9,1.4,1.4,'fff69a')
    pop()


def garden(x,y,z,t):
    push(x,y,0,z,z)
    for i in range(12):
        e((i*41)%111-55,-(i*31)%27-22,18,17,'086c55' if i%2 else '29ac4c')
    for i in range(32):
        a=i*1.6
        u,v=53*cos(a),-13+(i*37)%29
        e(u,v,5,14,'8bd235' if i%3 else '03965b',r=a+.08*sin(t*2+i))
    for i in range(12):
        flower(54*cos(i*9.3),-21+(i*13)%30,.7+(i%4)*.16,i)
    pop()


def sea(t,d,y=285,night=False):
    colors=('694ba3','b8659d','5659a9') if night else ('0483bc','00bcd2','53e8ce')
    rect(0,y,360,405-y,*colors)
    for i in range(110):
        u=(i*37-d*.19+4*sin(t*2.15+i))%396-18
        v=y+3+(i*53)%int(392-y)
        e(u,v,2+(i%10)*.96,1 if i%3 else 1.6,
          ('ff9d94','ffdf88','685db8')[i%3] if night else ('26eddd','ccffff','1da9c2')[i%3])
    for i in range(23):
        x=(274 if night else 238)+(13+i*.94)*sin(i*51+1.55*t)
        e(x,y+3+i*3.8,6+4*cos(i+t*4),1.1,'fff695' if night else MILK)
        if i%4==0:
            sparkle(x,y+3+i*3.8,3+2.8*sin(t*3+i))


def walk(t,d,y=376,style=0):
    a,b,c,edge=[('ffdeac','ffb472','ee9c63','fff5c3'),('ffc3a5','e77b94','bd6e96','ffeabd'),
                ('ffe9ad','ffca81','ecb36c','ffffcd'),('a1eda1','51c986','45b981','d1ffa5'),
                ('ffdab2','e7a4a9','d49191','fff2c4')][style]
    rect(0,y,360,641-y,a,b)
    box(0,y-3,360,5,edge)
    if style==2 or style==3:
        for i in range(105):
            x=(i*47-d)%384-12
            v=y+(i*19)%int(641-y)
            if style==3 and i%4==0:
                line(c,2,x-4,v-4,(x,v),(x+3,v-5))
            else:
                e(x,v,1.1+i%4,.65+i%2*.38,c if i%2 else edge)
        return
    upper=y
    for i in range(8):
        h=12+i*8
        w=38+13*i
        for j in range(-1,int(360/w)+3):
            x=j*w-(d*(.55+i*.08)+i%2*w/2)%w
            line(c,1.25,x,upper,(x+(x-180)*.087,upper+h))
        line(c,1.26,0,upper,(360,upper))
        line(edge,1,0,upper+1.5,(360,upper+1.5))
        upper+=h


def railing(t,d,y=374):
    for i in range(7):
        x=76*i-(d*.42)%76
        line(BLUE,3.3,x,y-24,(x+27,y-10,x+51,y-10,x+76,y-24))
        box(x-4,y-30,8,32,BLUE)
        box(x-2,y-29,2,26,'498ba3')
        e(x,y-31,5,5,'fff5aa',BLUE,1.7)
        art.glow(x,y-31,12,'fff09e',.76)
