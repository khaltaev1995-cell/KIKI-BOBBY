"""Sunset palette and parallax layers. Coordinates in 360 x 640 stage units."""
from math import sin, pi
import characters as m
from characters import C, e, p, line, box, push, pop

def rgb(hexcolor):
    return tuple(int(hexcolor[i:i+2],16)/255 for i in (0,2,4))

def ramp(pattern, colors):
    for i, color in enumerate(colors):
        pattern.add_color_stop_rgb(i/(len(colors)-1),*rgb(color))
    m.c.set_source(pattern)

PALETTE={
    m.G:('fff2a8','ffb337','e0732c','af4336'),
    m.B:('ed9751','b65434','68304a'),
    m.A:('bda0ea','7766ad','48396f','30214a'),
    m.L:('f5dfff','9481cc','604e98'),
    m.W:('fffdf1','fff1cd','eaa885'),
    'fffdf4':('ffffff','fffcf2','e0c6e6'),
    '15bfae':('6dffe6','24c4b8','086880'),
    'fc7070':('ffbaa4','fa4a60','b23152'),
    'ffcf38':('fffbb2','ffcd31','e37b21'),
}

def paint(fill):
    if fill not in PALETTE:
        m.color(fill)
        return
    x,y,r,b=m.c.path_extents()
    ramp(C.LinearGradient(x,y,r,b),PALETTE[fill])

def glow(x,y,r,color,alpha):
    g=C.RadialGradient(x,y,0,x,y,r)
    g.add_color_stop_rgba(0,*rgb(color),alpha)
    g.add_color_stop_rgba(1,*rgb(color),0)
    m.c.set_source(g)
    m.c.arc(x,y,r,0,2*pi)
    m.c.fill()

def shadow(x,y,w,h,alpha):
    push(x,y,0,w,h)
    glow(0,0,1,'3b153b',alpha)
    pop()

def wash(y,h,*colors):
    ramp(C.LinearGradient(0,y,0,y+h),colors)
    m.c.rectangle(0,y,360,h)
    m.c.fill()

def pine(x,y,height,color):
    push(x,y,0,height/100,height/100)
    box(-2,-78,4,78,color)
    for k in range(4):
        a=-100+k*17
        w=12+4*k
        p(color,None,0,0,a,(-w*.25,a+19,-w,a+32,-w,a+32),(0,a+28),(w,a+32),(w*.28,a+14))
    pop()

def scene(scroll):
    wash(0,365,'473974','ab6994','ff9980','ffe8a1')
    sx=112-scroll*.055
    glow(sx,210,172,'ffc675',.9)
    e(sx,210,43,43,'fff8bf')
    for x,y in [(75,163),(355,119),(222,228)]:
        x-=scroll*.1
        for i,j,w in [(-44,5,44),(-8,0,37),(24,8,29),(0,12,96)]:
            e(x+i,y+j,w,16 if j==0 else 5,'ffbd9b')
    for i,(base,rate,color) in enumerate([(315,.13,'b86b85'),(335,.23,'725681')]):
        for j in range(7):
            x=j*123-rate*scroll
            y=base-41-38*sin(j*7.9+i)
            p(color,None,0,x-136,base,(x-42,y+26,x-18,y,x,y),(x+32,y,x+68,base-24,x+138,base),(x+138,356),(x-136,356))
    wash(342,128,'ffc09b','8a78a0','494977')
    for i in range(19):
        e(sx+16*sin(i*14),345+i*4,12+22*abs(sin(i*4)),1,'ffe8aa')
    for j in range(22):
        x=j*31-scroll*.45
        if j%9<5:
            e(x,359,45,12,"58456b")
            e(x,368,34,3,"624d77")
            pine(x,363+8*sin(j),77+46*sin(j*8),'473966')
    for i in range(8):
        x=i*150-scroll*.78-15
        box(x-6,371,12,92,'51314b')
        e(x,371,9,4,'eba06d')
        line('51314b',4,x,386,(x+38,422,x+112,422,x+150,386))
    wash(449,191,'ffbc76','df795a','984456')
    for i,y in enumerate([449,474,513,565,634]):
        line('793749',2,0,y,(360,y))
        line('ffc07e',1,0,y+2,(360,y+2))
        for j in range(6):
            x=j*211-scroll+i%2*99-50
            line('853f45',1.7,x,y,(x+(x-180)*.11,y+[25,39,52,69,20][i]))
            for k in range(4):
                e(x+28+41*k,y+11+5*sin(j+k*7),17+10*sin(k),.82,'cd6952')
    for j in range(7):
        x=j*168-scroll*.81-75
        line('43243e',3,x,17,(x+52,81,x+116,81,x+168,17))
        for k in range(4):
            u=(k+.5)/4
            a=x+168*u
            b=17+192*u*(1-u)
            if -25<a<385:
                line('43243e',4,a,b,(a,b+9))
                glow(a,b+13,24,'ffb739',.63)
                e(a,b+14,5,7,'fff8be')
