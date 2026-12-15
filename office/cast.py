"""Foot-anchored performance, prop targets, expressions and synced voices."""
from .studio import *
from coast import animal
from scooter.timing import LINES

CALLS=[
[(.97,'k','tease'),(2.65,'b','arf'),(3.16,'b','woof'),(5.24,'k','chirp'),(7.5,'k','oops'),(9.4,'b','whine'),(12.08,'b','howl')],
[(.41,'b','arf'),(1.66,'k','ask'),(3.36,'b','yip'),(4.79,'k','tease'),(6.78,'b','woof'),(9.73,'k','oops'),(12.9,'b','howl')],
[(.68,'b','howl'),(2.5,'k','call'),(5.18,'b','arf'),(6.87,'k','chirp'),(9.16,'b','whine'),(13.63,'k','ask')],
[(3.92,'b','yip'),(5.72,'k','ask'),(8.36,'b','soft'),(10.35,'k','hush'),(12.42,'k','chirp'),(13.72,'b','yay')],
[(.31,'k','call'),(2.85,'b','woof'),(5.2,'k','tease'),(7.39,'b','arf'),(10.63,'k','chirp'),(12.05,'b','yay')],
[(.82,'b','woof'),(1.71,'k','purr'),(5.52,'k','cheer'),(7.46,'b','whine'),(10.57,'k','hush'),(13.38,'b','soft')],
[(.7,'b','arf'),(2.88,'k','call'),(4.87,'b','yip'),(6.87,'k','cheer'),(8.49,'b','yay'),(12.08,'k','purr'),(13.59,'b','woof')],
[(1.35,'k','purr'),(3.57,'b','soft'),(5.93,'k','ask'),(7.42,'b','yip'),(9.8,'k','oops'),(12.46,'b','yay'),(13.47,'k','cheer')]]

def call(n,t,tag):
    for at,who,key in CALLS[n]:
        u=(t-at)/LINES[key][0]
        if tag==who and 0<u<1:
            return sin(pi*u)**.55
    return 0

def actor(n,t,tag,x,y,z,mood='happy',*,face=None,look=(.64,.09),tilt=0,run=0,phase=None,
          jump=None,hit=-10,reach=None,squeeze=1,roll=0,gesture=None,sh=True,closed=0,voice=None,hat=None):
    cat=tag=='k'
    if face is None:face=1 if cat else -1
    lift=0
    if jump:
        a,d,h=jump
        lift=leap(t,a,d,h)
        squeeze*=track(t,(a-.23,1),(a-.045,.78),(a+.04,1.1),(a+d*.51,1),(a+d-.03,1.08),(a+d+.045,.78),(a+d+.28,1))
        if t>=a+d:hit=a+d+.09
    if phase is None:phase=t*2.56
    lag=settle(t,hit,21,6)
    flop=.38*settle(t,hit,14,4)
    bounce=abs(sin(2*pi*phase))*run
    beat=sin(t*4.4+face)
    H=squeeze*(1+.016*beat-.152*lag+.05*sin(t*21)*(mood=='laughing')+.028*bounce)
    feet=y-lift-z*4*bounce
    if sh:
        for a,b,v in [(83,11,.57),(46,5,.69)]:
            shadow(x,y+1,z*a,z*b,v/(1+lift/35))
    sx=face*z/H**.42
    sy=z*H
    push(x,feet,roll,sx,sy)
    unit=1 if cat else .511
    off=48 if cat else 178
    lid=max(closed,m.eyelids((t+(.37 if cat else 1.17))%7.1,(1.15,3.91,6.38)))
    gaze=(look[0]+.04*sin(4*t),look[1]+.046*sin(5*t+.23))
    target=None
    if reach:
        dx=reach[0]-x
        dy=reach[1]-feet
        target=((dx*cos(roll)+dy*sin(roll))/(sx*unit),(-dx*sin(roll)+dy*cos(roll))/(sy*unit)+off)
    args=dict(mood=mood,look=gaze,blink=lid,phase=phase if run>.02 else None,reach=target,voice=call(n,t,tag) if voice is None else voice,helmet=hat)
    push(0,0,0,unit,unit)
    if cat:
        m.cat(0,-off,1,run,clamp(lift/60),0,0,gesture=gesture,lean=tilt+.13*lag,
              tail=.55+.25*sin(4*t)+.4*lag,**args)
    else:
        m.dog(0,-off,1,run,tilt+.067*beat+.135*lag,0,ear=flop+.31*clamp(lift/49)+.062*sin(9*t),**args)
    pop();pop()
    return (x+sin(roll)*(66 if cat else 91)*sy,feet-cos(roll)*(66 if cat else 91)*sy)

def duck(t,x,y,z,mood='happy',face=1,flap=.1,tilt=0,run=0,lift=0,look=.6,up=0,sh=True,hit=-9):
    lag=settle(t,hit,20,6)
    if sh:shadow(x,y,z*52,z*8,.64/(1+lift/28))
    push(x,y-lift,0,1+.07*lag,1+.019*sin(t*6)-.16*lag)
    animal('duck',0,0,z,face,t*2.76,run,flap,look,up,mood=mood,tilt=tilt+.13*lag,action=.15+.08*sin(19*t))
    pop()

def heart(x,y,z,angle=0):
    if z<=.001:return
    push(x,y,angle,z,z)
    p(RED,'a90d57',1,0,15,(-11,6,-24,-6,-13,-14),(-7,-18,-3,-15,0,-10),(7,-21,20,-14,17,-4),(15,4,6,10,0,15))
    shine(-10,-9,4,-.68)
    pop()

@lru_cache(maxsize=12)
def snapshot(who):
    # Only the printed photograph is frozen. Use the same character models.
    old=m.c,m.t
    s=C.ImageSurface(C.FORMAT_RGB24,720,540)
    c=m.c=C.Context(s)
    c.scale(4,4);c.set_line_cap(1);c.set_line_join(1)
    m.t=1.9
    rect(0,0,180,135,*(['3b69fd','0cdce8','efffa9'] if who in ('b','pair','miss') else ['8e5eff','fe77a6','ffdf7d']))
    for i in range(12):
        a=i*pi/6
        c.move_to(90,74);c.line_to(90+144*sin(a),74+144*cos(a));c.line_to(90+144*sin(a+.23),74+144*cos(a+.23))
        alpha('ffffff',.16);c.fill()
    if who=='b':
        m.dog(96,78,-1,0,-.055,0,mood='thrilled',look=(.1,.05),blink=.03)
    elif who=='d':
        duck(1.9,89,167,1.67,'wink',flap=.9,tilt=-.08,sh=False)
    elif who=='k':
        actor(0,1.9,'k',84,174,1.46,'teasing',tilt=.14,sh=False)
    else:
        win=who=='all'
        actor(0,1.9,'b',132,158 if win else 139,.76 if win else .91,'thrilled',tilt=-.16,sh=False)
        actor(0,1.9,'k',51,143 if win else 130,.87 if win else 1,'delighted',tilt=.16,sh=False)
        if win:
            duck(1.9,111,65,.625,'happy',-1,.78,.08,sh=False)
            heart(51,28,.8,-.2)
        elif who=='miss':
            duck(1.9,90,205,.78,'stunned',sh=False)
    for x,y in [(16,29),(161,18),(169,105)]:spark(x,y,7)
    m.c,m.t=old
    return s

def photo(who,x,y,z=1,a=0,fold=1):
    if z<=.001:return
    push(x,y,a,z,z*max(.02,fold))
    panel(-97,-72,200,156,6,'815791')
    panel(-100,-76,200,157,5,MILK,INK,2)
    push(-90,-68)
    panel(0,0,180,135,3,None,clip=True)
    m.c.scale(.25,.25)
    m.c.set_source_surface(snapshot(who),0,0);m.c.paint()
    pop();pop()

