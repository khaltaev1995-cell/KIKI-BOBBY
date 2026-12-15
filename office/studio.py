"""Daylight, glossy materials and layered office in 640 x 360 coordinates."""
from math import pi,sin,cos,sqrt,atan2
from functools import lru_cache
import characters as m
from characters import C,e,line,p,K,G,B,A,W,L,D,push,pop,clamp,box
from art import PALETTE,glow,shadow,rgb,ramp
from locations.artwork import rect,skyline
from locations.landmarks import burj,emirates
from locations.traffic import jet
from shorts.stage import panel,veil,ease
from motion import track,leap,settle

INK='30214d'
TEAL='0fccbc'
SUN='ffb918'
RED='ff3a59'
PINK='ff6bba'
VIO='8052ec'
NAVY='323070'
WOOD='ff9856'
MILK='fffcf6'
SKY='13adff'
LEAF='29db86'

# Soft core shading and a cool bounced edge, applied locally to the old rig.
COLORS={**PALETTE,
 A:('d8b3ff','9772de','6744a5','412777','7960c7'),
 G:('fff59c','ffbe30','ff8e15','e24a2b','ffab53'),
 B:('ffae55','da632d','983047','643258'),
 L:('f1cbff','b482f6','8964c0'),
 W:('ffffff','fff6de','ffdd9e','fdb092'),
 'fffdf4':('ffffff','ffffff','f6f8ff','c3b5e6'),
 K:('4d3054','281735','190f30'),
 '148e84':('94fffd','18c5b3','165a94'),
 '935133':('ffcc71','c7521f','682d4c'),
 'fb3449':('ff9b63','ff3440','ce1057','771c58'),
 'df213d':('ff7957','e31156','8f1440'),
 'ffcd24':('fffed7','fff149','ffae0e','f57123','ffb943'),
 TEAL:('bdfff2','32f4d1','04b6ba','056690','2b98c8'),
 SUN:('fffab1','ffcf1b','ff8812','d34532'),
 RED:('ffced2','ff5963','ee1546','a40959','fc4c77'),
 PINK:('ffd7f0','ff69af','eb2075','b52379'),
 VIO:('e3caff','9166ff','6240c4','392486'),
 NAVY:('7972b8','413978','241f54','241735'),
 WOOD:('ffe8a6','ffac5d','db6356'),
 SKY:('a6f6ff','32d4ff','048bea','284aba'),
 LEAF:('edff7c','5ce284','01a877','007580'),
 MILK:('ffffff','fffdfa','d2ecff','96bada')}
@lru_cache(None)
def rgb3(f):return rgb(f)
def paint(f):
    if f not in COLORS:
        m.c.set_source_rgb(*rgb3(f))
        return
    x,y,r,b=m.c.path_extents()
    w,h=max(.01,r-x),max(.01,b-y)
    g=C.RadialGradient(.36,.23,.01,.44,.36,.74)
    g.set_matrix(C.Matrix(xx=1/w,yy=1/h,x0=-x/w,y0=-y/h))
    colors=COLORS[f]
    for i,v in enumerate(colors):g.add_color_stop_rgb(i/(len(colors)-1),*rgb3(v))
    m.c.set_source(g)

def alpha(col,a):
    m.c.set_source_rgba(*rgb3(col),clamp(a))

def slab(x,y,w,h,col,a):
    alpha(col,a)
    m.c.rectangle(x,y,w,h)
    m.c.fill()

def shine(x,y,r,ang=-.35):
    e(x,y,r,r*.39,'ffffff',r=ang)

def spark(x,y,z,col='fffef4'):
    if z<=0:return
    glow(x,y,z*2,'ffda66',.62)
    push(x,y,0,z,z)
    p(col,None,0,0,-1,(.12,-.17),(.77,0),(.11,.14),(0,1),(-.13,.13),(-.81,0),(-.11,-.13))
    pop()

def start(t,w):
    surface=C.ImageSurface(C.FORMAT_RGB24,w,w*9//16)
    c=m.c=C.Context(surface)
    c.scale(w/640,w/640)
    c.set_line_join(1)
    c.set_line_cap(1)
    m.painter=paint
    m.t=t
    return surface

def pin(x,y,col,z=1):
    shadow(x+1,y+3,z*8,z*5,.53)
    e(x,y,4*z,4*z,col,INK,.7*z)
    shine(x-z,y-z,1.4*z)

def plant(x,y,z,flip=1):
    push(x,y,0,z*flip,z)
    shadow(0,1,66,9,.6)
    for i in (0,6,1,5,2,4,3):
        a=(i-3)*.39
        h=74-abs(i-3)*8+12*sin(i*2.5)
        push(0,-33,a)
        line('05626b',3,0,4,(0,-h*.68))
        p(LEAF,'116d60',1.4,0,-7,(-7,-9,-27,-h*.71,1,-h),(28,-h*.8,17,-22,0,-7))
        line('b1f683',1.3,0,-11,(-3,-h*.55,2,-h*.75,1,-h*.9))
        for j in (-1,1):line('85ee88',1,0,-h*.52,(8*j,-h*.64))
        pop()
    p(RED,INK,2,-24,-36,(-19,-6),(-17,2,17,2,19,-6),(24,-36))
    panel(-27,-40,54,10,4,SUN,INK,2)
    line('ffa482',3,-16,-25,(-14,-14))
    pop()

def lamp(x,h,z,col):
    push(x,0,0,z,z)
    line('323457',2,0,-20,(0,h))
    panel(-7,h-6,14,12,3,SUN,INK,1)
    p(col,INK,1.5,-29,h+24,(-28,h-8,26,h-8,29,h+24))
    e(0,h+24,29,5,'fff9ab',INK,1.2)
    e(0,h+25,9,7,'ffffe9')
    shine(-12,h+10,6,-.7)
    glow(0,h+31,61,'fff888',.58)
    pop()

def shelf(x,y,z):
    push(x,y,0,z,z)
    panel(-3,-5,144,149,8,'693656')
    panel(0,0,138,144,6,'ff9960')
    for i in range(2):
        panel(6,6+69*i,126,62,3,'923964')
        for j in range(6):
            push(17+17*j,67+69*i,.21 if j==5 else 0)
            h=39+17*abs(sin(18*j+3*i))
            panel(-7,-h,15,h,2,(TEAL,RED,SUN,VIO,SKY,PINK)[(i+j)%6])
            panel(-5,6-h,11,14,2,MILK)
            e(0,-9,3,3,INK)
            pop()
    plant(45,-5,.76)
    pop()

@lru_cache(maxsize=4)
def studio(kind,res):
    old=m.c
    s=C.ImageSurface(C.FORMAT_RGB24,900*res,360*res)
    c=m.c=C.Context(s)
    c.scale(res,res)
    c.set_line_join(1);c.set_line_cap(1)
    dusk=kind in (3,4)
    rect(0,0,900,302,*(['7357e5','ff789d','ffce67','fff5af'] if dusk else ['116fee','39dcff','aefaff','fff6a1']))
    glow(570,125,178,'fff58c',.89)
    e(570,125,32,32,'fffed4')
    for j in range(13):
        x=j*74+19
        y=53+42*sin(4*j)
        for k in range(5):
            a=8+8*(k%3)
            e(x+16*k,y+4*sin(2*k),a*1.23,a*.53,'ffdbbb' if dusk else 'e7ffff')
    for x in (0,338,675):
        push(x,0)
        skyline(0,0,218,102,dusk)
        pop()
    burj(424,216,.79,0)
    emirates(625,219,.66,-1);emirates(678,219,.71,1)
    rect(0,216,900,36,'51eee0','038ec2')
    for j in range(73):
        e(31*j%900,219+17*abs(sin(j)),9,1,'e1fffa')
    slab(0,0,900,256,'ffd7c2' if dusk else 'd6f6ff',.20)
    for x in range(-5,980,168):
        c.move_to(x+9,0);c.line_to(x+77,0);c.line_to(x-56,243);c.line_to(x-123,243)
        alpha('ffffff',.12);c.fill()
        rect(x-5,0,12,260,'20488b','2ba4c8','d5ffff',side=True)
    rect(0,229,900,12,'ffffff','71e6e3')
    rect(0,241,900,42,'1a97b6','1e6ea6','34448e')
    rect(0,281,900,79,'a45465','ff9265','ffc277','ff9256')
    for i in (283,293,311,343):
        line('ed805e',1,0,i,(900,i))
        line('ffcb83',1,0,i+2,(900,i+2))
    for x in range(-280,1200,75):
        line('dd7864',1.1,x,282,(x+(x-450)*.49,365))
    for j in range(130):
        e(j*127%900,287+(j*37)%74,7+6*cos(j),.45,'ffb469')
    for x in range(40,900,169):
        c.move_to(x,282);c.line_to(x+144,282);c.line_to(x+70,360);c.line_to(x-122,360)
        alpha('fff5b9',.28);c.fill()
    rect(0,0,900,10,'222451','1975a7')
    if kind in (0,2,4):
        shelf(54,124,1.08);shelf(713,137,1)
        plant(237,280,1.14,-1)
        plant(697,281,1.49)
        for x,h,z,col in [(270,24,.97,RED),(507,15,1.15,SUN),(624,37,.87,TEAL)]:
            lamp(x,h,z,col)
    elif kind==1:
        for i in range(3):
            x=30+i*293
            panel(x,203,129,70,6,'265487')
            panel(x-5,195,139,11,4,WOOD)
            plant(x+29,194,.6)
            panel(x+56,145,61,45,5,NAVY)
            panel(x+61,150,51,34,2,TEAL)
            panel(x+81,185,9,10,2,INK)
            plant(x+202,280,1.15)
            lamp(x+149,32,.92,(PINK,SUN,TEAL)[i])
    else:
        for x in (114,758):plant(x,287,1.8)
        for j in range(7):
            x=55+j*130
            lamp(x,13,1,(RED,SUN,TEAL)[j%3])
    glow(573,102,220,'ffe989',.3)
    m.c=old
    return s

def background(kind,t,res,offset=0):
    push(0,0,0,1/res,1/res)
    m.c.set_source_surface(studio(kind,res),-(130+offset)*res,0)
    m.c.paint()
    pop()
    if kind in (0,1,3,4):jet(810-t*67,73-2.1*t,.47,-1)
    for j in range(23):
        x=(j*191+t*6)%690-22
        y=150+143*sin(j*22+t*.24)
        r=1.1+.67*sin(j+t*1.8)
        alpha('fffbd1',.51)
        m.c.arc(x,y,r,0,pi*2);m.c.fill()

def finish(t):
    # Corners cool off while the key light stays honey coloured.
    g=C.RadialGradient(322,156,174,322,167,380)
    g.add_color_stop_rgba(0,.22,.08,.48,0)
    g.add_color_stop_rgba(1,.18,.04,.35,.27)
    m.c.set_source(g);m.c.paint()
    for j in range(5):
        glow(18+608*(j%2),110+j*53+13*sin(t+j),14+8*j,'fff89d',.16)

paint.rim=True
