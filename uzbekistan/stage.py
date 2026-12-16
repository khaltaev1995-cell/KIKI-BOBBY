"""Vertical stage, embroidered doppi and the returning cast."""
from office.studio import *
from office.cast import actor,duck,heart
from shorts.stage import start
from scooter.timing import LINES
from math import floor

COBALT='1549be'
PLUM='ab246d'
BREAD='fbb159'
BRASS='ffc654'
DARK='222249'
CREAM='fff4d3'
JADE='009997'
COLORS.update({
    COBALT:('6df5ff','088bde','1147ac','172370','4437ac'),
    PLUM:('ffc5bf','f33865','b1146a','4c1056'),
    BREAD:('ffeda2','ffbf5e','f37b21','92342c'),
    BRASS:('ffffc4','ffbe3f','e36b21','994241'),
    JADE:('91ffbf','1ddaa6','088a9c','21467a')})

def rosette(x,y,z,outer,inner,n=8):
    push(x,y,0,z,z)
    for j in range(n):
        a=j*2*pi/n
        e(7*cos(a),7*sin(a),5.1,2.43,outer,r=a)
    e(0,0,5,5,inner)
    e(0,0,2,2,CREAM)
    pop()

def doppi(cat):
    z=.88 if cat else 1.58
    push(-2 if cat else -5,-37 if cat else -61,.09 if cat else -.09,z,z)
    p(PLUM if cat else DARK,K,2.6,-31,0,(-29,-22),(0,-30),(29,-22),(31,0),(2,4))
    line('ffcf4f' if cat else MILK,1.35,-28,-21,(0,-28),(28,-21))
    if cat:
        for i in (-1,0,1):rosette(i*17,-14,.63,'ffeea2',RED)
    else:
        for j in (-1,1):
            push(13*j,-15,.12*j,j,1)
            p('fff8dd',None,0,-9,5,(-3,-13,16,-6,8,2),(1,7,3,-6,9,-1),(5,-7,-5,-2,-9,5))
            e(0,3,1.45,1.45,MILK)
            pop()
    panel(-32,-8,64,11,3,'661855' if cat else NAVY,K,2)
    for j in range(-5,6):
        x=5.37*j
        line('ffdb7f' if cat else 'fff7e1',1.55,x-2,-1,(x-2,-6,x+2,-6,x+2,-1))
    pop()

def hero(story,t,tag,x,y,z,mood='happy',*,hat=True,**kw):
    voice=0
    for at,who,key in story['calls']:
        u=(t-at)/LINES[key][0]
        if who==tag and 0<u<1:voice=sin(pi*u)**.65
    return actor(0,t,tag,x,y,z,mood,voice=voice,hat=(lambda:doppi(tag=='k')) if hat else None,**kw)

def init(t,width,focus):
    s=start(t,width)
    m.painter=paint
    x,y,z=focus
    z*=1+.013*(1+sin(2.8*t))
    x=min(360-180/z,max(180/z,x))
    y=min(640-320/z,max(320/z,y))
    push(180,320,0,z,z);m.c.translate(-x,-y)
    return s

def endframe(s,t):
    pop()
    g=C.RadialGradient(180,310,175,180,323,373)
    g.add_color_stop_rgba(0,.17,.03,.29,0)
    g.add_color_stop_rgba(1,.14,.03,.31,.31)
    m.c.set_source(g);m.c.paint()
    return s

def cache_layer(res,width,fn):
    old=m.c
    s=C.ImageSurface(C.FORMAT_RGB24,width*res,640*res)
    c=m.c=C.Context(s)
    c.scale(res,res);c.set_line_cap(1);c.set_line_join(1)
    fn()
    m.c=old
    return s

def paste(s,res,shift=0):
    push(0,0,0,1/res,1/res)
    m.c.set_source_surface(s,-res*shift,0);m.c.paint()
    pop()

def rays(x,y,t,col='fff385'):
    for j in range(3):
        push(x,y,-1.22+.56*j)
        r=12+2*cos(21*t)
        line(INK,5, r,0,(r+10,0));line(col,2.7,r,0,(r+10,0))
        pop()

def glint(x,y,t,a):
    u=(t-a)/.93
    if 0<u<1:
        for i in range(9):
            v=6.28*i/9
            r=23+55*u
            spark(x+r*cos(v),y+r*.73*sin(v),sin(u*pi)*(6+3*sin(6*i)))

