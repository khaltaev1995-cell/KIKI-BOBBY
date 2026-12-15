"""The same red pail in two family photographs."""
from math import sin,cos,pi
from functools import lru_cache
import art
import characters as m
from characters import C,K,W,e,line,p,box,push,pop
from coast import animal
from locations import background
from locations.artwork import rect,sky,sea,skyline,walk,sparkle
from locations.landmarks import wheel
from pail import pail,burst
from motion import track,leap,settle
from director import camera
from .stage import start,cue,ease,panel,hero,veil


def heart(x,y,z,angle=0):
    push(x,y,angle,z,z)
    p('ff4572','a63555',1,0,12,(-30,-7,-7,-20,0,-7),(8,-20,29,-7,0,12))
    e(-7,-6,3,1.7,'fff0da',r=-.6)
    pop()


def afternoon(t):
    sky(t,0,('44c5f4','ffddb4','ffe396'),(275,163),False)
    skyline(t,0,291,46)
    wheel(t,160,161)
    sea(t,0,291)
    walk(t,0,374,2)
    for i in range(4):
        e(37+i*85,554+18*cos(i),13,5,'f6bf6b')


def friends(t,kiki,bobby,child=False,posed=False):
    if child:
        arrive=ease(t,4.41,6)
        ax=79*arrive-5*(1-arrive)+18*leap(t,6.06,.85,1)
        bx=281+91*(1-arrive)-20*leap(t,6.18,.82,1)
        walk=leap(t,4.4,1.59,1)
        phase=arrive*1.3
        y=476
        z=1.1
        gaze=(.98,.63)
    else:
        hug=ease(t,18.07,18.98)
        apart=ease(t,13.1,14.31)
        ax=98-27*apart+17*hug
        bx=269+20*apart-18*hug
        walk=leap(t,13.11,1.18,.56)+leap(t,18.07,.91,.71)
        phase=apart*.57+hug*.62
        y=487
        z=1.27
        gaze=(.84,.82-1.72*ease(t,12.84,14.4))
    if posed or (child and t>9.15) or t>18.85:
        gaze=(.13,0)
    for cat,x,mood in [(True,ax,kiki),(False,bx,bobby)]:
        hit=7.62 if child else 16.76
        height=leap(t,hit-.55,.55,32 if cat else 43)
        hero(cat,t,x,y,z if cat else z*.518,mood,gaze,tilt=.13*sin(t*3+cat),
             walk=walk,phase=phase,lift=height,hit=hit,gesture='giggle' if cat and mood=='laughing' else None)


def little(t,posed=False):
    # Feet become visible as the shell lifts, then the bird and hat bounce together.
    h=ease(t,6.86,7.21)
    dy=leap(t,6.89,.76,57)+leap(t,8.79,.53,25)
    y=482-dy
    art.shadow(180,482,42,7,.5)
    if h:
        animal('duck',180,y,.54,flap=.04+.21*dy/60,gaze=.14,up=-.09,
               mood='wink' if posed or t>9.82 else 'amazed',tilt=.08*sin(5*t),action=.52)
    pail('red',180,y-48*h,.59,.1*sin(t*6)*h+.08*leap(t,6.1,.82,1)*sin(26*t),1-.12*settle(t,7.65))
    burst(180,453,t-6.9)


def big(t,posed=False):
    # Expanding perspective as the old friend waddles towards us.
    if t<13.5:
        return
    f=ease(t,13.5,15.77)
    z=.25+1.96*f
    x=180+sin(t*9)*(1-f)*12
    y=386+32*f-6*abs(sin(t*9))*(1-f)
    y-=leap(t,16.23,.63,32)
    art.shadow(x,386+32*f,z*60,z*7,.48)
    animal('duck',x,y,z,phase=t*1.42,run=(1-f)*.85,
           mood='wink' if posed or t>18.87 else 'laughing' if 16.8<t<18.54 else 'amazed',
           tilt=.076*sin(4*t),action=.29,flap=.04+.16*leap(t,16.23,.63,1))
    pail('red',x+2*z,y-87*z,z*.267,.11*sin(4*t)-.14,1-.1*settle(t,16.86))


def pose(now):
    t=19.37 if now else 10.32
    if now:
        background(t,'bluewaters',riders=False)
        big(t,True)
    else:
        afternoon(t)
    friends(t,'delighted','laughing',not now,True)
    if not now:
        little(t,True)
        veil('ffbf69',.16)


@lru_cache(maxsize=4)
def print_image(now,width):
    # Only the two photographs are stills. Draw them once at master resolution.
    old=m.c,m.t,m.painter
    image=start(19.37 if now else 10.32,width)
    pose(now)
    m.c,m.t,m.painter=old
    return image


def photo(x,y,z,angle,now=False):
    push(x,y,angle,z,z)
    panel(-187,-210,383,460,5,'7c4252')
    panel(-192,-217,384,460,5,'fffbee' if now else 'ffe5b4','ffd993',3)
    push()
    m.c.rectangle(-180,-205,360,395)
    m.c.clip()
    m.c.translate(-180,-330)
    m.c.scale(1/3,1/3)
    m.c.set_source_surface(print_image(now,1080),0,0)
    m.c.paint()
    pop()
    heart(0,216,1.03,-.13)
    if not now:
        line('c89767',2,-190,98,(-151,54),(-111,27))
        line('fff9d7',1.6,-190,100,(-151,56),(-111,29))
        p('e9b77d',None,0,-192,-215,(-164,-215),(-192,-187))
    pop()


def desk(t):
    rect(0,0,360,640,'592753','b55158','712143')
    for i in range(9):
        line('762e48',2,0,i*82,(360,i*82-72))
    for i in range(14):
        x=180+171*sin(2.4*i)
        y=320+296*cos(2.4*i)
        art.glow(x,y,36,'ffba53',.68)
        e(x,y,4,4,'fff4ac')
        sparkle(x,y,7+5*sin(t*4+i))
    for j in range(3):
        heart(31+j*43,570+24*sin(j*4),.71,j*1.6)


def draw(s,t,width):
    image=start(t,width)
    a=cue(t,s['kiki'])
    b=cue(t,s['bobby'])
    if t<1.96:
        desk(t)
        f=ease(t,0,1.86)
        photo(180,302+42*(1-f),.76+.089*f,-.16+.1*f)
        for j in (-1,1):
            m.paw(180+141*j,409+32*(1-f)-11*j,22,W)
    elif t<4.36 or 11.27<=t<19.38:
        if t<4.36 or t<13.05:
            camera(m.c,119,406,1.38+.34*leap(t,1.96,2.4,1))
        elif t<15.48:
            camera(m.c,180,368,1.28-.24*ease(t,13.1,15.48))
        elif 15.48<=t<16.56:
            camera(m.c,180,292,1.56)
        else:
            camera(m.c,180,349,1+.12*ease(t,17.43,19.36))
        background(t,'bluewaters',riders=False)
        big(t)
        friends(t,a,b)
        if t<4.36 or t<14.08:
            lower=ease(t,12.9,14.07)
            x=142-103*lower
            y=498+214*lower
            photo(x,y,.254,.09*sin(t*3))
            m.paw(x-39,y+12,12,W)
            if t<4.36:
                f=ease(t,2.96,3.72)
                e(133,415+15*f,4+f,5+2*f,'74dcf5','286dae',1)
                e(132,413+15*f,1.3,1.8,'ffffff')
                veil('ffecc5',ease(t,3.99,4.36))
        if 16.9<t<19.38:
            for i in range(3):
                f=(t-16.9-i*.45)/1.45
                if 0<f<1:
                    heart(167+37*sin(i*5+f),228-73*f,.94*sin(pi*f),.21*sin(t*5))
    elif t<11.27:
        camera(m.c,180,385,1+.13*leap(t,4.45,5.86,1)+.37*leap(t,6.2,1.53,1))
        afternoon(t)
        friends(t,a,b,True)
        little(t)
        veil('ffbe6a',.15)
        # Gate weave, warm film edge and a few drifting dust specks.
        for i in range(27):
            e((i*73+t*9)%360,(i*41+t*12)%640,.9,.9,'fff3c3')
        for j in (-1,1):
            for i in range(15):
                panel(174+171*j,(i*47+12*t)%680-20,12,18,2,'ffe6ad')
        veil('ffecc5',1-ease(t,4.36,4.83))
        if t>=10.33:
            veil('fffce6',1-ease(t,10.33,10.87))
    else:
        desk(t)
        ease_in=ease(t,19.38,20.72)
        photo(117,173+53*(1-ease_in),.58,-.124)
        photo(220,417+300*(1-ease_in),.61,.126-.07*settle(t,20.72))
        heart(72,485,.96*ease_in,.19)
        veil('fffce6',1-ease(t,19.38,19.91))
    return image
