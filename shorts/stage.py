"""Foot anchors, world-space paw targets and shared camera utilities."""
from math import sin,pi
import art
import characters as m
from characters import C,K,push,pop
from motion import track,settle,leap
from rig import FACES


def ease(t,a,b):
    return track(t,(a,0),(b,1))


def cue(t,beats):
    return next(v for at,v in reversed(beats) if at<=t)


def start(t,width):
    image=C.ImageSurface(C.FORMAT_RGB24,width,width*16//9)
    c=m.c=C.Context(image)
    c.scale(width/360,width/360)
    c.set_line_cap(1)
    c.set_line_join(1)
    m.painter=art.paint
    m.t=t
    return image


def panel(x,y,w,h,r,fill,rim=None,lw=2,clip=False):
    c=m.c
    c.new_sub_path()
    for i,(u,v) in enumerate(((x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r))):
        c.arc(u,v,r,(i-1)*pi/2,i*pi/2)
    c.close_path()
    if clip:
        c.clip()
    else:
        m.end(fill,rim,lw)


def veil(color,alpha):
    if alpha<=0:
        return
    m.c.set_source_rgba(*art.rgb(color),min(alpha,1))
    m.c.paint()


def hero(cat,t,x,y,z,mood,gaze=(.68,.18),*,face=None,tilt=0,walk=0,phase=0,lift=0,
         hit=-10,reach=None,gesture=None,closed=0,cross=False,shadow=True):
    if face is None:
        face=1 if cat else -1
    lag=settle(t,hit,20,6)
    bounce=abs(sin(2*pi*phase))*walk
    h=1+.014*sin(5*t+face)-.14*lag+.043*sin(22*t)*(mood=='laughing')
    feet=y-lift-z*(3 if cat else 9)*bounce
    if shadow:
        art.shadow(x,y,z*(74 if cat else 131),12,.56/(1+lift/52))
    sx=face*z/h**.48
    sy=z*h
    off=48 if cat else 178
    push(x,feet,0,sx,sy)
    blink=max(float(closed),m.eyelids((t+(.0 if cat else 1.3))%7,(1.26,3.32,6.08)))
    target=None
    if reach is not None:
        target=((reach[0]-x)/sx,(reach[1]-feet)/sy+off)
    args=dict(mood=mood,look=gaze,blink=blink,phase=phase if walk>.02 else None,reach=target)
    if cat:
        m.cat(0,-off,1,walk,min(1,lift/95),0,0,gesture=gesture,
              lean=tilt+.11*lag,tail=.59+.31*sin(4*t),**args)
    else:
        m.dog(0,-off,1,walk,tilt,0,ear=.69*lag+.05*sin(t*8),cross=cross,**args)
    pop()
    return feet-sy*(122 if cat else 262)


def validate(s):
    if not 20<=s['duration']<=25 or s['duration']*24%1:
        raise ValueError('Check length')
    for key in ['kiki','bobby']:
        beats=s[key]
        if beats[0][0]!=0 or any(a[0]>=b[0] for a,b in zip(beats,beats[1:])):
            raise ValueError('Unordered cues')
        if any(v not in FACES or at>=s['duration'] for at,v in beats):
            raise ValueError('Check acting')
    for at,*_ in s['fx']:
        if not 0<=at<s['duration']:
            raise ValueError('Check sound timing')
