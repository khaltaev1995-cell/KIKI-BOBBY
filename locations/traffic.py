"""Independently placeable Dubai traffic and scooter riders. Positions in stage units."""
from math import sin, cos, pi
import art
import characters as m
from characters import e,p,line,box,push,pop,K,W,eye
from motion import track

MILK='fffdf1'
BLUE='143860'
PINK='ff3475'
SUN='ffbd23'
TEAL='00d6bf'


def jet(x,y,z,face=1,accent=PINK):
    push(x,y,-.14*face,face*z,z)
    for j in (-1,1):
        line('e1feff',1.4,-45,3*j,(-116,3*j))
    p('c0e5fd',BLUE,1.6,-16,-4,(-35,-25),(-26,-25),(15,-6))
    p(accent,BLUE,1.6,-44,-4,(-53,-24),(-45,-24),(-27,-4))
    p('fffdf9',BLUE,1.7,-52,-7,(26,-9),(39,-10,45,-3,51,2),
      (57,10,21,10,13,10),(-20,9),(-43,7,-51,3,-52,-7))
    p('97d4fa',None,0,-44,2,(-17,7,29,6,51,3),(50,10,18,9,5,9),(-24,8))
    p(BLUE,None,0,31,-6,(40,-6),(46,-1),(32,-1))
    for n in range(10):
        e(23-5.7*n,-2,1.7,2.15,'1676a9')
    line(accent,2.2,-50,-11,(-69,-17))
    p(MILK,BLUE,1.6,12,5,(-23,29),(-34,29),(-14,5))
    e(6,12,10,5,accent,BLUE,1)
    e(13,12,3,4,BLUE)
    pop()


def wheel(x,y,r,a):
    push(x,y,a)
    e(0,0,r,r,BLUE,K,1.6)
    e(0,0,r*.63,r*.63,'cfebff')
    for j in range(3):
        m.c.rotate(2*pi/3)
        line('6390b9',r*.18,0,0,(0,-.52*r))
    e(0,0,r*.25,r*.25,MILK)
    pop()


def car(t,x,y,z,colour,face=1,taxi=False):
    art.shadow(x,y,56*z,6*z,.48)
    push(x,y,0,z*face,z)
    push(0,.54*sin(15*t))
    p(colour,BLUE,2.1,-49,-11,(-48,-20),(-46,-25,-36,-24,-29,-27),
      (-19,-45,11,-47,23,-30),(29,-25),(48,-22,53,-18,50,-10),
      (49,-5),(-44,-5))
    p('275889',BLUE,1.4,-23,-26,(-16,-40,9,-43,22,-26))
    p('9fe8ff',None,0,-18,-28,(-13,-35,-4,-38,2,-37),(-8,-28))
    line(colour,3,0,-38,(1,-26))
    line('fff2b8',1.7,-38,-22,(23,-22))
    line('275889',1.3,1,-23,(2,-12))
    line(BLUE,1.5,5,-19,(10,-19))
    e(44,-16,5,3,'fffbc2')
    e(-44,-17,3,4,'ff4757')
    if taxi:
        box(-9,-45,16,5,SUN)
        line('eb474c',3,-25,-32,(-17,-45,10,-47,20,-34))
    pop()
    for dx in (-31,31):
        wheel(dx,-9,9,t*12)
    pop()


def train(t,scroll,visible=True):
    push(0,0)
    for i in range(-1,5):
        x=i*120-scroll*.33%120
        box(x,280,12,59,'7786b4')
        box(x,280,6,59,'e7e2d8')
        p('f8e2be','686994',1,x-12,283,(x+25,283),(x+11,307),(x+1,307))
    box(0,279,360,11,'adb6cf')
    box(0,279,360,5,'fff0cc')
    box(0,289,360,2,'536a93')
    if not visible:
        pop()
        return
    x=(t*99-scroll*.33+175)%720-60
    push(x,279)
    for j in range(3):
        w=-j*96
        push(w,0)
        p('f2fbff',BLUE,1.4,-95,-1,(-95,-28),(-26,-28),
          (-10,-28,0,-11,0,-5),(0,-1))
        p('127cd2',None,0,-94,-24,(-25,-24),(-13,-24,-3,-12,-1,-6),(-94,-6))
        for k in range(4):
            box(-89+17*k,-21,14,11,BLUE)
            line('7fd9fd',1,-87+k*17,-12,(-80+k*17,-19))
        p(BLUE,None,0,-19,-21,(-13,-21,-6,-14,-5,-10),(-17,-10))
        line(TEAL,2,-94,-4,(-2,-4))
        pop()
    pop()
    pop()


def giraffe(t,x,y,z=1,face=1,pink=False,speed=94,*,phase=None,go=1,mood="happy",gaze=(.61,-.04),tilt=0):
    """One kick per cycle. Front hoof grips the bar, rear hoof pushes then coasts."""
    accent=PINK if pink else TEAL
    phase=t*speed/104+(0 if pink else .31) if phase is None else phase
    a=2*pi*phase
    kick=go*track(phase%1,(0,0),(.19,1),(.38,.8),(.81,0))
    art.shadow(x,y,63*z,7*z,.42)
    push(x,y,0,z*face,z)
    for dx in (-39,40):
        wheel(dx,-9,9,t*speed/9)
    def stroke(col,w,*pts):
        line(K,w+3.8,*pts)
        line(col,w,*pts)
    stroke(accent,5,-40,-12,(-28,-9),(22,-9),(36,-23))
    stroke(accent,4,40,-10,(30,-61))
    stroke(BLUE,5,21,-61,(39,-61))
    e(38,-61,4,4,SUN,K,1.4)
    push(0,1.4*sin(a))
    stroke('ffbc24',4,-18,-49,(-40,-46,-34,-67+6*sin(a),-46,-61))
    e(-46,-61,5,3,'a35633',K,1.4,-.5)
    stroke('ffa521',8,4,-46,(3,-29),(8,-17-1.4*sin(a)))
    e(10,-16-1.4*sin(a),7,4,'734049',K,1.7)
    e(-6,-50,23,16,'ffcf38',K,2.6,-.18)
    e(-2,-44,14,8,'fff1ae')
    for u,v in [(-20,-52),(-10,-58),(-6,-49)]:
        e(u,v,4.2,3.6,'cc672c')
    u=-13-26*kick
    v=-17-15*kick-1.4*sin(a)
    stroke('ffbc21',8,-13,-46,(-14-10*kick,-32),(u,v))
    e(u+1,v,7,4,'734049',K,1.8,.45*kick)
    for i in range(5):
        e(-4-i,-67-8*i,6,6,'d4612f',K,1.6)
    p('ffcf38',K,2.7,-5,-55,(-6,-103),(12,-108),(14,-59),(8,-53))
    for i in range(4):
        e(2+4*(i%2),-66-i*9,3.9,3.4,'ca6328')
    stroke('ffb927',7,5,-61,(13,-55),(29,-61))
    e(30,-61,5,5,'7f4850',K,1.6)
    push(3,-114,.07*sin(a-.6)+tilt)
    for j in (-1,1):
        e(24*j,-3,11,6,'ffcf38',K,2.1,j*-.46)
        e(25*j,-3,6,3,'ff9255',r=j*-.46)
    e(0,3,25,24,'ffcf38',K,2.7)
    e(-16,10,5,3,'ff8983')
    blink=m.eyelids((t+pink*.74)%3.7,(1.62,))
    for j in (-1,1):
        eye(5+j*10,2,9,11,*gaze,False,1 if mood=="laughing" else blink)
        if mood in ("sad","worried","stunned"):
            line(K,2.4,5+j*5,-9,(5+j*16,-5))
            if mood=="sad":
                e(5+j*15,11,3,4,'63dffd','2692c1',.7)
        elif mood=="smug":
            line(K,2.3,5+j*5,-6,(5+j*16,-10))
    e(9,17,19,11,'ffe69a',K,2)
    for j in (-1,1):
        e(13+7*j,13,1.5,1.3,'924433')
    if mood in ("sad","worried"):
        line(K,2.4,3,23,(8,17,16,17,20,23))
    elif mood in ("stunned","amazed"):
        e(11,21,4,4,K)
    else:
        p(K,None,0,1,18,(10,21,15,21,21,17),(18,27,5,27,1,18))
        e(11,22.6,4,1.7,'ff818d')
    p(accent,K,2.6,-28,-5,(-26,-41,19,-41,27,-10),(30,-6),(-8,-11),(-25,0))
    for i in range(2):
        line(BLUE,3.6,-17+i*8,-18,(-14+i*8,-14))
    line(MILK,3,-10,-25,(-3,-28,7,-26,11,-23))
    line(K,3,-8,-10,(29,-7))
    for j in (-1,1):
        stroke('ffb12c',3.6,9*j,-28,(13*j,-36))
        e(13*j,-36,5,4,'a45b38',K,1.8)
    pop()
    pop()
    pop()
