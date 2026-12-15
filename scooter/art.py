"""Wide stage. Three parallax depths and rigged riders in 640x360 units."""
from math import sin,cos,pi
from functools import lru_cache
import art
import characters as m
from characters import K,W,C,p,e,line,box,push,pop,clamp
from locations.traffic import giraffe,wheel,jet
from locations.artwork import rect,palm,skyline,garden,sparkle
from locations import landmarks as lm
from shorts.stage import panel,ease
from motion import track,leap,settle
from pail import star,burst

RED='ff365d'
MINT='16d7bc'
PINK='ff4e99'
BLUE='299dfa'
GOLD='ffcf38'
WHITE='fffeef'
art.PALETTE.update({RED:('ff9990','ff345f','a81a5b'),BLUE:('78faff','239bff','3230ac'),
                    'ruby':('ff9295','ff2755','db085f','a3205d')})
PLACES=['city','beach','beach','garden','park','marina','wheel','palm','palm','palm','wheel','wheel']


@lru_cache(maxsize=2)
def plate(place,res):
    old=m.c
    s=C.ImageSurface(C.FORMAT_RGB24,960*res,360*res)
    m.c=C.Context(s)
    m.c.scale(res,res)
    m.c.set_line_cap(1);m.c.set_line_join(1)
    dusk=place in ('wheel','palm')
    colors=('7453c5','ff849f','ffcf6c') if dusk else ('218aea','59e1ff','fff6cd')
    if place=='palm':colors=('6666cf','ffacac','ffed92')
    rect(0,0,960,211,*colors)
    art.glow(645,86,124,'ffe98a',.9)
    e(645,86,33,33,'fffaca')
    for i in range(16):
        x=(117*i+20)%998
        y=34+99*abs(sin(i*7.11))
        push(x,y,0,.77,.53)
        for dx,dy,r in [(0,0,24),(-26,9,16),(25,7,18),(45,14,10)]:
            e(dx,dy,r,r,'ffdcb5' if dusk else WHITE)
        e(2,16,61,7,'ffc8aa' if dusk else WHITE)
        pop()
    for i in range(3):
        push(347*i,0)
        skyline(0,0,187,{'beach':28,'city':89,'marina':106,'wheel':43}.get(place,48),dusk)
        pop()
    if place=='city':
        lm.burj(475,188,.705,0)
        lm.emirates(260,186,.57,1);lm.emirates(324,186,.5,-1)
    if place=='marina':
        for x,z in ((244,.63),(560,.77),(730,.54)):
            push(x,187,0,z,z);lm.twisted(0,0);pop()
    if place=='beach':
        push(498,188,0,.67,.67);lm.sail(0,0);pop()
    if place=='palm':
        push(487,186,0,.83,.83);lm.atlantis(0,0);pop()
    if place in ('garden','park'):
        rect(0,185,960,65,'7dc941','2da66e')
        if place=='park':
            push(528,203,0,.8,.8);lm.frame(0,0,0);pop()
            lm.burj(531,184,.35,0)
        else:
            for i in range(5):lm.heart(97+191*i,201,.64,0)
        for j in range(16):garden(64*j,213,.79,0)
    else:
        rect(0,188,960,50,*(['a4579b','ffa479','8d5aac'] if dusk else ['007cbf','33ddde','89f8dd']))
        for i in range(160):
            e(i*89%960,191+(i*31)%37,3+i%12,.9,['ffe0ae','ffc164','9b65af'][i%3] if dusk else ['cbffed','00afc7','8efbf8'][i%3])
    m.c=old
    return s


def backdrop(n,t,d,speed,res):
    place=PLACES[n]
    dusk=place in ('wheel','palm')
    shift=160+62*sin(d*.00045-.87)
    push(0,0,0,1/res,1/res)
    m.c.set_source_surface(plate(place,res),-shift*res,0)
    m.c.rectangle(0,0,640*res,226*res)
    m.c.fill()
    pop()
    if place=='wheel':
        push(437-shift,103,0,.66,.66);lm.wheel(t,0,0);pop()
    if place in ('beach','marina','palm','wheel','city'):
        for i in range(18):
            x=(i*47+6*sin(i+t*2)-d*.096)%700-30
            e(x,192+i*13%29,6+3*sin(t*3+i),1,WHITE if not dusk else 'ffe493')
        lm.boat(t,(d*(-.13)+t*9+690)%840-100,213,.49)
    if place in ('city','park','marina'):
        jet((t*47+239+n*87)%890-120,44+9*cos(t*.71),.66)
    if place=='city':
        push(50,-53,0,.83,.79)
        lm.fountain(t,d)
        pop()
    if place not in ('palm','garden'):
        for i in range(3):
            x=310*i+78-(d*.38+75)%310
            palm(t,x,224,.73+.14*(i%2),1 if i%2 else -1)
    if place=='beach':
        for i in range(4):
            x=229*i-((d*.56)%229)
            box(x,172,4,55,'cc684c')
            p('ff484b',K,1,x-43,174,(x,127,x+37,161,x+43,174))
            p(WHITE,None,0,x-14,174,(x,145,x+11,167,x+14,174))
    # Closed path for the race, no traffic on the course.
    base={'beach':('ffdc9c','ffa868'),'garden':('fce897','ffb67c'),'park':('ffddaa','ed9778'),
          'marina':('9ed3ef','7799d0'),'wheel':('ecacc0','bb7cad'),'palm':('ffd79e','f58f81')}.get(place,('99def6','738dd0'))
    rect(0,224,640,136,*base)
    box(0,221,640,5,WHITE)
    for j in range(11):
        x=j*76-(d%76)
        box(x,225,38,5,RED if place!='park' else MINT)
        box(x,347,38,6,WHITE)
        if place not in ('beach','park','garden'):
            box(x,196,4,25,'344d80')
            e(x+2,195,4,4,'fff9ab','48437c',1)
    if place not in ('beach','park','garden'):
        box(0,201,640,3,'fdf5cf')
    for j in range(18):
        x=(j*103-d*1.07)%760-100
        y=244+j*27%93
        line(base[0],2,x,y,(x+8+speed*21,y))
    if speed>.3:
        for j in range(9):
            x=(173*j-d*1.39)%820-130
            y=236+(31*j)%121
            line(WHITE,1.7,x,y,(x+(18+j*7)*speed,y))


def balloon(x,y,t,size=1,tail=None):
    if tail:
        a,b=tail
        line('944164',2,a,b,(a-15,b-47,x+16,y+47,x,y))
        line('fff9d7',.95,a,b,(a-15,b-47,x+16,y+47,x,y))
    push(x,y,.095*sin(4*t),size,size)
    p('ruby',K,1.9,0,0,(-9,-10,-42,-26,-32,-48),(-25,-61,-7,-57,0,-45),
      (10,-62,36,-59,34,-38),(33,-24,12,-9,0,0))
    line('fff4e3',4,-26,-39,(-26,-47,-20,-51,-14,-49))
    e(-23,-31,1.7,2.4,'ffdfed')
    p(RED,K,1,0,-2,(-4,5),(4,5))
    pop()


def parasol(x,y,z,t,col,rot=0):
    if z<.03:return
    push(x,y,rot,z,z)
    for i in range(6):
        a=(i-3)*26
        p(col if i%2==0 else WHITE,K,1.9,0,-47,(a*.72,-37,a,-13,a,0),
          (a+6,12,a+20,12,a+26,0),((a+26)*.87,-20,(a+26)*.66,-39,0,-47))
    e(0,-47,4,5,GOLD,K,1)
    pop()


def horn(x,y,z,face=1):
    push(x,y,0,z*face,z)
    e(-8,0,12,10,RED,K,2.2)
    e(-11,-4,4,2,'ffccbd')
    p(GOLD,K,2,1,-4,(11,-4,17,-6,26,-14),(26,14),(14,5,9,4,1,4))
    e(26,0,5,14,'ffc452',K,2)
    e(27,0,3,10,'b54745')
    pop()


def medal(x,y,z=1):
    push(x,y,0,z,z)
    e(0,0,17,17,GOLD,K,1.6)
    e(0,0,14,14,'ff971c','fff6b8',1.5)
    star(0,0,13,WHITE,'b45525')
    pop()


def prize(x,y,z=1):
    push(x,y,0,z,z)
    for j in (-1,1):
        e(30*j,-56,17,15,None,K,8)
        e(30*j,-56,17,15,None,'ffc239',4.5)
    panel(-26,-15,52,15,3,'533265',K,2)
    box(-7,-32,14,18,'ffb316')
    p(GOLD,K,2,-34,-74,(34,-74),(34,-10,-34,-10,-34,-74))
    panel(-38,-79,76,8,3,GOLD,K,2)
    line('fffce3',4,-25,-65,(-24,-57,-23,-52,-20,-48))
    star(0,-53,15,'ff8e14','fff4b0')
    pop()


def flag(x,y,z,angle):
    push(x,y,angle,z,z)
    line(K,5,0,0,(0,-96))
    e(0,-97,5,5,GOLD,K,1)
    for i in range(6):
        for j in range(4):
            box(2+10*i,-91+10*j,10.25,10.25,K if (i+j)%2 else WHITE)
    pop()


def finish(x,y=224):
    for j in range(2):
        for i in range(14):
            box(x+j*10,y+i*10,10,10,WHITE if (i+j)%2 else K)
    line(K,7,x,y,(x,39))
    line(WHITE,3,x,y,(x,39))
    flag(x,128,1,0)


def rider(tag,t,x,y,z,mood,*,go=1,face=1,lift=0,roll=0,gaze=(.8,.04),
          hit=-7,voice=0,prop=0,heart=False,tilt=0,award=False):
    q=settle(t,hit,19,6)
    phase=t*(1.8 if tag in 'kb' else 1.54)+{'k':.06,'b':.48,'p':.7,'g':.2}[tag]
    if tag in 'gp':
        giraffe(t,x,y-lift,z,face,tag=='p',220*go,phase=phase,go=go,mood=mood,gaze=gaze,tilt=tilt)
        if heart:
            balloon(x-(29+28*go+7*sin(4*t))*face*z,y-lift-z*(177+6*sin(4*t)),t,.76*z,(x+face*29*z,y-lift-59*z))
        if award:medal(x+face*3*z,y-lift-75*z,z*.77)
        return
    cat=tag=='k'
    color=RED if cat else BLUE
    art.shadow(x,y,96*z,11*z,.62/(1+lift/60))
    push(x,y-lift,roll,face*z,z)
    def rod(col,w,a,b):
        line(K,w+3.5,*a,b);line(col,w,*a,b)
    for dx in (-53,60):
        wheel(dx,-12,12,t*go*23)
        e(dx,-12,3,3,GOLD)
    rod(color,7,(-54,-17),(42,-17))
    rod(color,6,(37,-17),(58,-33))
    rod(color,6,(60,-12),(56,-60))
    rod('e2f3ff',4,(56,-59),(55,-72))
    rod('382842',6,(42,-72),(68,-72))
    if cat:
        e(58,-79,7,5,GOLD,K,1.8)
    else:
        horn(66,-79,.77)
    kick=go*track(phase%1,(0,0),(.22,1),(.39,.82),(.81,0))
    h=1+.022*sin(t*7)+.037*kick-.12*q+.053*(mood=='laughing')*sin(21*t)
    zz=.92 if cat else .474
    push(-6,-20,0,zz,zz*h)
    dx=60/zz
    dy=-52/(zz*h)
    blink=m.eyelids((t+(.45 if cat else .66))%6.1,(1.14,3.86,5.58))
    args=dict(mood=mood,look=gaze,blink=blink,kick=kick,voice=voice,helmet=color)
    if cat:
        m.cat(0,-48,1,0,0,0,0,tail=.33+.25*sin(t*4),lean=tilt+.073*sin(t*4)+q*.13,
              reach=(dx,dy+48),**args)
    else:
        m.dog(0,-178,1,0,tilt+.076*sin(t*4)+q*.13,0,ear=.33*go+.26*sin(t*11)*go+.5*q,
              reach=(dx,dy+178),**args)
    pop()
    if award:medal(-5,-48,.83)
    if prop>.03:
        top=-158-7*prop
        rod('ffcd76',3,(55,-69),(56,top))
        parasol(56,top,prop,t,RED if cat else 'ffb72a',-.085+.12*sin(4*t))
    pop()
