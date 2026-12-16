"""Animated balance, countertop, butterfly and balloon cord."""
from .market import *

def butterfly(x,y,z,t,still=0):
    push(x,y,.23*sin(8*t),z,z)
    for j in (-1,1):
        width=.63+.34*sin(t*(8 if still else 36))+.16*still
        push(0,0,0,j*width,1)
        e(10,6,9,8,PINK,INK,1.7,r=.7)
        p('f82478',INK,2,0,1,(2,-14,26,-25,21,-9),(18,2,6,6,0,1))
        e(12,-6,7,3.9,SUN,r=-.75)
        e(10,6,3,3,CREAM)
        e(17,-11,2,2,MILK)
        line(INK,1.3,0,-4,(4,-10,3,-11,6,-12))
        pop()
    e(0,0,2.4,8,INK)
    pop()

def balloon(x,y,r,t,tip,angle):
    if tip is not None:
        u,v=tip
        h=v-y-r
        s=17*sin(t*5+.2)
        for col,w in [(INK,2.9),('ffdb5a',1.44)]:
            line(col,w,x,y+r-3,(x+s,y+r+.45*h,u-s,v-.37*h,u,v))
        push(u,v,.18*sin(7*t))
        for j in (-1,1):e(j*5,0,6,3,RED,INK,1,r=-.64*j)
        e(0,0,3,3,SUN,INK,1)
        pop()
    melon(x,y,r,angle,tip is not None)

def counter():
    rect(0,391,360,179,'fff2c2','ffce87','f5ab63')
    for j in range(5):
        line('c67850',1,0,391+41*j,(360,391+41*j))
    rect(0,550,360,90,'9b323d','db4534','842749')
    for j in range(12):
        x=31*j+10
        p('ffb743',INK,1.2,x,552,(x+15,589),(x,627),(x-15,589))
        p('0fb2be',None,0,x,558,(x+11,589),(x,618),(x-11,589))
        rosette(x,589,.82,CREAM,PLUM)
    for y in (550,627):panel(-4,y,370,9,3,BRASS,INK,1)
    for x in (2,358):
        push(0,-90 if x==358 else 0)
        shadow(x,537,47,12,.49)
        e(x,519,44,15,COBALT,INK,2)
        for i in range(3):
            for j in range(4-i):
                u=x+(j-1.5+i*.5)*21
                if x==2:non(u,512-13*i,.37)
                else:fruit(u,514-i*19,12,RED)
        p(JADE,INK,2,x-44,519,(x-31,548,x+31,548,x+44,519),(x+13,532,x-13,532,x-44,519))
        for j in range(-2,3):cotton(x+13*j,534-abs(j)*2,.67)
        pop()

def scales(tilt):
    shadow(180,538,99,13,.52)
    panel(127,522,106,17,8,JADE,INK,2.3)
    panel(140,514,80,9,4,BRASS,INK,1.5)
    panel(170,436,20,79,5,COBALT,INK,2.3)
    e(180,496,26,26,BRASS,INK,2)
    e(180,496,21,21,CREAM,INK,1.3)
    for j in range(-4,5):
        a=j*.34
        line(INK,1.3,180+15*sin(a),496-15*cos(a),(180+18*sin(a),496-18*cos(a)))
    line('f72546',3,180,496,(180+15*sin(tilt*3.5),496-15*cos(tilt*3.5)))
    e(180,496,4,4,RED,INK,1)
    push(180,449,tilt)
    panel(-94,-6,188,12,6,BRASS,INK,2)
    line('fff8d4',1.8,-90,-3,(90,-3))
    for x in (-88,88):e(x,0,6,6,JADE,INK,1.7)
    pop()
    e(180,449,13,13,BRASS,INK,1.8)
    e(180,449,8,8,JADE,INK,1.8)
    pans=[]
    for j in (-1,1):
        x=180+j*88*cos(tilt)
        y=449+j*88*sin(tilt)
        panel(x-6,y-11,12,13,3,BRASS,INK,1.6)
        e(x,y-13,48,9,'ffbf54',INK,1.66)
        e(x,y-13,42,6,'b05234')
        pans.append((x,y-13))
    return pans

def rim(x,y):
    p(BRASS,INK,1.7,x-48,y,(x-36,y+22,x+36,y+22,x+48,y),(x+30,y+8,x-30,y+8,x-48,y))
    line('fff596',1.55,x-36,y+6,(x-15,y+14,x+13,y+14,x+36,y+6))

