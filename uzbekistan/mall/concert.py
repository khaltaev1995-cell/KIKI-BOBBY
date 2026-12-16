"""Concert Escape. The soloist brings the discarded jacket to the dance floor."""
from .escape import *
from .club import club,confetti
from .crowd import friends,watchers

def finale(s,t,beat,res):
    # Preserve the phase of the original MallDisco choreography on entry.
    b=beat-12
    clock=8.75+s['beat']*b
    pause=15<=beat<16
    duet=ease(beat,15.7,16.94)
    paste(scenery(1,res),res,370)
    club(t,beat)
    watchers(t,beat,True)
    push(180+71*duet,451-duet*14,0,1-.24*duet,1-.24*duet)
    m.c.translate(-180,-451)
    perform(s,clock,b,True)
    pop()
    if duet>0:
        singer(t,-102+211*duet,431,.762,True,beat)
        glint(125,315,t,20.44)
    if pause:rays(93,248,t)
    push(0,22*duet)
    friends(s,clock,b,True)
    pop()
    confetti(t,beat)
    if beat>24:
        glint(246,269,t,23.77)
        glint(107,266,t,23.78)

def draw(s,t,width=1080):
    beat=(t-s['drop'])/s['beat']
    res=3 if width>=720 else 2
    def k(*args):return track(t,*args)
    if t<3.01:
        f=ease(t,.35,2.53)
        focus=(180+8*sin(1.76*t),231+89*f,1.91-.91*f)
    elif t<5.44:focus=(180,335,k((3,1.1),(4.46,1.38),(5.44,1.27)))
    elif t<7.53:focus=(180,307,1.08+.18*ease(t,5.5,7.52))
    elif t<9.8:focus=(181+8*sin(1.76*t),238,1.65+.31*ease(t,7.54,9.41))
    elif t<11.31:focus=(205,323,k((9.8,1.37),(10.17,1.77),(10.78,1.64),(11.31,1.33)))
    elif t<14.04:focus=(180,337,k((11.3,1.03),(11.88,1.13),(12.57,1.62),(12.95,1.59),(13.25,1),(13.96,1.17),(14.5,1)))
    elif t<15.38:focus=(180,261,k((14.04,1.38),(14.51,1.59),(15.34,1.79)))
    elif beat<12:focus=(180,336,k((15.38,1),(15.99,1.26),(16.48,1.22),(17.21,1),(18.45,1.06)))
    else:focus=(180,320,k((18.46,1),(19.77,1.13),(20.2,1.16),(20.59,1),(21.71,1.06),(22.52,1.02),(23.89,1.14),(24.57,1)))
    frame=init(t,width,focus)
    if t<3.01 or 5.44<=t<9.8:concert_view(t,res)
    elif t<14.04:audience(t,res,beat)
    elif t<15.38:
        concert_view(t,res)
        if t>14.45:rays(245,161,t)
        if t>14.71:note_icon(293,246-104*(t-14.71),.84*sin((t-14.71)*4.6),-.34)
    elif beat<12:run_hall(t,res,beat)
    else:finale(s,t,beat,res)
    return endframe(frame,t)
