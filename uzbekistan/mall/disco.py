"""Tashkent City Mall after hours. Reuse the shop, cast, clothes and phone."""
from .crowd import friends,watchers
from .club import *

def draw(story,t,width=1080):
    out,drop,back=story['lights_out'],story['drop'],story['lights_on']
    if out<=t<drop:
        s=init(t,width,(180,320,1))
        darkness(t)
        return endframe(s,t)
    party=drop<=t<back
    real=t
    if story['freeze']<t<story['restart']:t=story['freeze']
    beat=(t-drop)/story['beat']
    def k(*keys):return track(t,*keys)
    pulse=.5+.5*cos(beat*2*pi)
    focus=next((x,y,z) for end,x,y,z in [
        (1.95,180,314,k((0,2.16),(.34,1.97),(1.83,1.04))),
        (3.04,180,327,1.045),(5,178,338,1.21),
        (6.53,180,462,k((5,1.02),(5.5,1.135),(6.51,1.07))),
        (8,180,323,k((6.53,1.03),(7.78,1.16))),
        (10.44,180,320,1.006),(12.29,177,341,1.22+.037*pulse),
        (13.86,180+17*sin(beat*pi*.5),342,1.11),
        (15.26,180,316,1.006),(16.04,180,414,1.26),
        (17.47,180,320,1),(19.31,180,329,1.16),
        (20.92,180,322,1),(22.27,180,322,1.05+.029*pulse),
        (23.12,180,324,1.32),(25,180,323,1.012)] if real<end)
    s=init(t,width,focus)
    res=3 if width>=720 else 2
    paste(scenery(1,res),res,370)
    if party:club(t,beat)
    elif t<2.5:
        glow(180,328,152,'fff1af',.66)
    watchers(t,beat,party)
    perform(story,t,beat,party)
    if t<1.34:
        push()
        m.c.rectangle(90,214,180,193);m.c.clip()
        push(180,215,0,1.1,1.58)
        doors(0,ease(t,.21,1.04))
        pop();pop()
    friends(story,t,beat,party)
    if party:confetti(t,beat)
    if t<1.22:spark(180,315,9*leap(t,.02,.49,1))
    if 22.4<t<23.1:rays(247,226,t)
    if t>23.16:rays(224,514,t)
    return endframe(s,t)

