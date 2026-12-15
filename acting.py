"""Timed character performances. Coordinates are anchored at the feet."""
from math import sin
from motion import track,settle
from rig import FACES

# face, gaze x/y, head roll, vertical scale, ear lift, tail lift, tremor
POSES={
 'watch':('curious',.85,0,0,1,0,.45,0),
 'envy':('jealous',1,.2,-.13,.94,-.23,.08,0),
 'scheme':('smug',.84,-.3,.16,.93,.21,.98,0),
 'panic':('terrified',.04,-.95,-.22,1.16,1.04,1,2.3),
 'angry':('determined',1,.42,.21,.88,.35,.75,1.4),
 'shy':('shy',-.86,.94,.28,.84,-.38,.08,0),
 'mock':('teasing',1,0,-.1,1.05,.45,.97,0),
 'shock':('stunned',0,0,0,1.12,.81,.94,0),
 'deadpan':('calm',0,0,0,.98,-.21,.2,0),
 'laugh':('laughing',.3,.34,-.16,.92,.55,.85,0),
}

def performance(t,beats):
    i=max((i for i,(at,_) in enumerate(beats) if at<=t),default=0)
    start,name=beats[i]
    old=POSES[beats[max(0,i-1)][1]]
    new=POSES[name]
    dt=max(0,t-start)
    duration=.13 if name in ('panic','shock') else .28
    # Eyes lead the head. Ears and tail arrive last.
    values=[]
    for j,(a,b) in enumerate(zip(old[1:],new[1:])):
        lag=0 if j<2 else .09 if j in (4,5) else .042
        mix=track(dt,(lag,0),(lag+(.078 if j<2 else duration),1))
        if j in (2,3,4,5): mix+=.18*settle(dt,lag+duration)
        values.append(a+(b-a)*mix)
    return name,new[0],values

def act(kind,t,x,floor,scale,face,beats,blinks,tilt=0):
    import characters as m
    name,mood,(gx,gy,roll,h,ear,tail,shake)=performance(t,beats)
    laughing=name=='laugh'
    h+=.015*sin(t*5+face)+(.07*sin(t*22) if laughing else 0)
    direction=-1 if kind=='cat' else 1
    x+=shake*sin(t*64)
    m.push(x,floor,0,scale*face/h**.45,scale*h)
    params=dict(mood=mood,look=(gx,gy+direction*.42*abs(gx)),blink=m.eyelids(t,blinks))
    if kind=='cat':
        m.cat(0,-48,1,0,0,0,0,gesture='giggle' if laughing else 'scheme' if name=='scheme' else None,
              lean=roll+tilt,tail=tail,**params)
    elif kind=='dog':
        m.dog(0,-178,1,0,roll+tilt,0,ear=ear,**params)
    else: raise ValueError(kind)
    m.pop()
    return x, floor-scale*h*(66 if kind=='cat' else 178),scale*face/h**.45,scale*h,roll+tilt
