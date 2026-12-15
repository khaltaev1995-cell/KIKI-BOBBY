"""Two players, one mystery driver. An original mini city on the living room TV."""
import art
from math import pi,sin,cos
import characters as m
from characters import K,W,box,p,e,line,push,pop,clamp
from locations.artwork import rect,sky,skyline,palm,sparkle
from locations.landmarks import burj
from pail import star,burst
from director import camera
from coast import animal
from motion import track,leap,settle
from .stage import start,cue,ease,panel,hero,veil

INK='191638'
RED='ff3e65'
CYAN='04eee4'
GOLD='ffcf38'


def pad(x,y,colour,t,angle,pressed,duck=False):
    push(x,y,angle)
    p(colour,INK,3,-39,-1,(-37,-17,-24,-21,-14,-15),(14,-15),
      (24,-21,37,-17,39,-1),(47,30,33,29,20,12),(-20,12),(-33,29,-47,30,-39,-1))
    panel(-33,-12,66,21,9,'38305b')
    for r in (0,pi/2):
        push(-20,-2,r)
        line(W,4,-5,0,(5,0))
        pop()
    for i,c in enumerate(('ffba15',RED,CYAN,'bf8dff')):
        e(21+6*sin(i*pi/2),-2+6*cos(i*pi/2),2.9,2.9,c)
    e(0,-3,3,2,CYAN if pressed else '79748e')
    for j in (-1,1):
        u=26*j
        v=7+3*sin(t*31+j)*pressed
        if duck:
            e(u,v,10,7,GOLD,K,2,-j*.3)
        elif pressed:
            m.paw(u,v,10,W)
    pop()


def road(t):
    # All projection takes place in the 320 by 218 screen rectangle.
    push()
    panel(0,0,320,218,10,None,clip=True)
    rect(0,0,320,102,'4649bb','fa7db2','ffdd7e')
    e(242,43,23,23,'ffdb82')
    d=track(t,(0,0),(5,1),(7.6,1.89),(9.2,2),(10.24,2),(14.4,3.3),(17,4.3),(18.2,4.43))
    skyline(t,d*158,88,37,True)
    burj(163+28*sin(t*.9),88,.314,t)
    box(0,88,320,134,'18bc9d')
    bend=21*sin(t*1.6)
    p('474369',None,0,137+bend,88,(184+bend,88),(362,221),(-40,221))
    for j in (-1,1):
        line('fff09c',2,160+bend+j*24,88,(160+201*j,220))
    for i in reversed(range(10)):
        u=(i*.1+d*1.92)%1
        u=u**2
        x=160+bend*(1-u)
        y=88+133*u
        line('fdfaff',.6+4*u,x,y,(x-bend*.08*u,y+14*u))
        for j in (-1,1):
            e(x+j*(26+178*u),y,.9+5*u,1+4*u,'ff5382' if i%2 else W)
    for i in range(4):
        u=((i*.25+d*.7)%1)**2
        for j in (-1,1):
            palm(t,160+bend*(1-u)+j*(37+228*u),89+131*u,.078+.46*u,j)
    path=lambda a: track(a,(0,160),(.7,92),(1.8,213),(3,94),(4.28,223),
                         (5.74,102),(7.28,216),(8.3,149),(10.18,149),(11.36,217),
                         (12.52,105),(14.2,148),(15.62,216),(16.69,160))
    x=path(t)
    for i,at in enumerate((3,7.28,16.69)):
        if at-1.63<t<at:
            u=((t-at+1.63)/1.63)**2
            a=160+bend+(path(at)-160-bend)*u
            b=89+70*u
            if i==2:
                b-=42*u
            star(a,b,5+18*u,GOLD,'a74248')
            sparkle(a-6,b-5,4)
        if at<=t<at+.46:
            burst(path(at),143,t-at)
    # The car fishtails, stalls, and takes a ramp when the third player arrives.
    if 14.7<t<16.31:
        f=ease(t,14.7,16.31)
        p('ff7b44',INK,1,139-34*f,89+46*f,(187+35*f,89+46*f),
          (207+49*f,95+99*f),(119-48*f,95+99*f))
        for i in range(3):
            line(W,3,150-12*f,93+(51+i*14)*f,(162,92+(48+i*14)*f),(174+12*f,93+(51+i*14)*f))
    lift=leap(t,16.07,1.13,46)
    e(x,187,44-lift/3,7,'282245')
    if 7.55<t<9.4:
        for i in range(10):
            e(x+43*sin(i*3+t*2),174+15*cos(i*2+t*4),8+4*sin(t*8+i),7,'dacced')
    angle=.002*(path(t+.05)-path(t-.05))*6+2*pi*ease(t,7.6,8.53)
    push(x,162-lift,angle,1,1-.08*settle(t,17.2))
    for j in (-32,32):
        panel(j-7,1,14,23,4,INK)
    p('ff3c64',INK,2.3,-42,16,(-42,-4),(-25,-26),(25,-26),(42,-4),(42,16))
    p('283366',INK,2,-32,-7,(-21,-22),(21,-22),(32,-7))
    line(CYAN,2,-22,-19,(19,-19))
    line('ffadc4',2,-37,-4,(37,-4))
    panel(-44,11,88,8,3,INK)
    for j in (-1,1):
        line('fffe95',5,33*j,3,(22*j,3))
        if 10.27<t<17.15:
            p('24fcfc',None,0,j*29,17,(j*18,17),(j*23,34+sin(t*40)*8))
    star(0,4,8,GOLD,INK)
    pop()
    # Circular street map and three star slots, no lettering.
    push(33,34)
    e(0,0,23,23,'127d80',INK,2)
    for j in (-1,1):
        line('9edfd2',3,-14,j*12,(16,j*5))
        line('9edfd2',3,j*7,-19,(j*12,15))
    push(0,0,angle)
    p('ffff81',INK,1.4,0,-10,(8,9),(0,5),(-8,9))
    pop()
    pop()
    for i,at in enumerate((3,7.28,16.69)):
        star(245+25*i,22,11+5*leap(t,at,.39,1),GOLD if t>=at else '7065a4',INK)
    if t>17.2:
        for j in range(46):
            push((j*77+14*sin(t*5+j))%320,((t-17.2)*139+j*17)%240-12,t*8+j)
            box(-2,-4,4,8,[RED,CYAN,GOLD,W][j%4])
            pop()
    pop()


def draw(s,t,width):
    image=start(t,width)
    c=m.c
    k=lambda *keys:track(t,*keys)
    if 3.88<=t<5.46 or 8.46<=t<10.51:
        camera(c,180,407,1.22)
    elif 11.6<=t<14.73:
        camera(c,180,486,1.46+.31*ease(t,11.6,13.5))
    else:
        camera(c,180,260,1+.114*leap(t,.08,3.77,1)+.045*leap(t,14.73,2.5,1))
    rect(0,0,360,640,'161540','6253a9','f781ab')
    for i in range(18):
        line('47408b',1.5,20*i,0,(20*i,332))
    for i in range(13):
        x=i*30
        y=33+16*sin(i*.52)
        if i:
            line(INK,2,x-30,33+16*sin((i-1)*.52),(x,y))
        e(x,y,4,6,GOLD if i%2 else CYAN)
    panel(11,69,338,237,17,INK,'ab8eff',3)
    push(20,78)
    road(t)
    pop()
    box(0,451,360,193,'624c96')
    e(180,561,202,61,'f49ba5',INK,3)
    e(180,561,161,44,None,'ffe094',4)
    panel(-12,326,384,167,35,'7063da',INK,4)
    panel(2,331,356,103,34,'9885f8')
    for x in (63,180,297):
        e(x,383,7,6,'6151bc')
    panel(-11,434,382,63,18,'bd9dff',INK,3)
    panel(-9,483,378,31,13,'7250ab',INK,3)
    for j in (-1,1):
        x=180+j*129
        panel(x-36,513,72,55,14,'332858',INK,2)
        e(x,543,19,19,INK,'936fdd',2)
        e(x,543,12+sin(13*t),12+sin(13*t),'443e7f',INK,2)
        e(x,543,6,6,'795bd6')
        e(x+25,523,2,2,CYAN)
    off=ease(t,9.15,9.97)
    for cat in (True,False):
        side=-1 if cat else 1
        a=cue(t,s['kiki' if cat else 'bobby'])
        x=180+side*(87+9*off)+5*sin(6*t+cat)
        gaze=(.6,-.95) if t<8.5 or 15<t<17.45 else (.91,.74)
        lift=leap(t,8.37,.59,26)+leap(t,17.45+cat*.17,.62,29)
        hero(cat,t,x,456,1.17 if cat else .60,a,gaze,tilt=.12*sin(t*5)+.17*settle(t,8.44)+.18*sin(4*t)*(t<8.1),
             lift=lift,hit=8.96 if t<16 else 18.07+cat*.17)
        py=431-lift+off*73
        px=x+side*25*off
        pad(px,py,RED if cat else CYAN,t,side*.2*sin(t*7)*(1-off),t<9.25)
        if off:
            line(INK,4,px,py+17,(px,py+39,px-side*27,py+32,px-side*24,py+51))
            panel(px-side*24-6,py+48,12,13,2,INK)
            box(px-side*24-4,py+60,8,6,'d5dfff')
    if t>=11.56:
        y=731-158*ease(t,11.56,12.53)-leap(t,17.15,.7,31)
        art.shadow(180,575,86,12,.55)
        animal('duck',180,y,1.15,flap=.06,gaze=.1,up=-.62,
               mood='wink' if 13.38<t<14.12 else 'laughing' if t>18 else 'smug',
               tilt=.13*sin(t*6),action=.2+.16*sin(t*12))
        pad(187,y-19,GOLD,t,.13*sin(t*9),True,True)
        if t>17.22:
            push(180,y-113-83*(1-ease(t,17.22,17.85)),.1*sin(t*4))
            p(GOLD,INK,2,-23,8,(-30,-21),(-11,-9),(0,-30),(12,-9),(29,-21),(23,8))
            e(0,0,5,5,RED,INK,1)
            pop()
            burst(180,y-112,t-17.85)
    return image
