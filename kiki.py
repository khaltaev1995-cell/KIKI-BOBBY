"""Kiki's choice. Two portions, one hesitant thief."""
import sys
from math import sin,pi
import characters as m,art
from characters import C,p,e,line,box,K,W,push,pop
from motion import track,leap
from director import camera

def bite(x,y,w):
    for color,size in [(K,24),('b74539',20),('fb7956',16)]:
        line(color,size,x-w/2,y,(x-w/5,y+6,x+w/5,y+6,x+w/2,y))
    for j in [-1,0,1]:
        line('ffca86',2.6,x+w*j*.32-2,y,(x+w*j*.32+1,y+6))

def cat(t,x,y,zoom,pose,act=None,reach=None,gaze=(0,.5),tilt=0,tail=.7):
    push(x,y,0,zoom,zoom)
    m.cat(0,0,1,0,0,0,0,mood=pose,look=gaze,gesture=act,reach=reach,lean=tilt,tail=tail)
    pop()

def draw(t):
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=C.Context(s);m.t=t;m.painter=art.paint
    c.scale(3,3);c.set_line_join(1);c.set_line_cap(1)
    def key(*args):return track(t,*args)
    if t<1: camera(c,104,334,1.82)
    elif 2.33<=t<3.17:camera(c,268,330,1.83)
    elif 3.17<=t<4.17:camera(c,107,342,2.16)
    elif t>=6.25:camera(c,104,326,1.86)
    else:camera(c,180,340,1.04)
    art.scene(30)
    # Bobby notices the missing snack.
    sad=key((1.6,0),(2.34,1),(4.8,1),(5.4,0))
    push(268,309+sad*15,0,.78,.78)
    m.dog(0,0,-1,0,.25*sad,0,look=(.72,.65 if t<2.5 else .14),
          mood='sleepy' if t<1.79 else 'curious' if t<2.18 else 'sad' if t<5.15 else 'delighted')
    pop()
    if 2.38<t<3.2:
        e(217,322+19*(t-2.38),5,7,'90eaff',K,1)
        e(216,321+19*(t-2.38),1,2,'ffffff')
    x=104;y=353

    big=key((0,217),(1.42,217),(2.04,108),(4.29,108),(5.15,236))
    small=151
    # Move the larger piece behind the smaller one on its way back.
    lift=leap(t,4.25,.95,33)
    pose='teasing' if t<2.22 else 'amazed' if t<3.28 else 'worried' if t<3.92 else 'happy' if t<5.6 else 'smug' if t<6.45 else 'laughing'
    gaze=(.8,.72) if t<2.12 else (.94,-.49) if t<3.54 else (.06,.1) if t<4.1 else (.68,.6) if t<5.6 else (0,0)
    tilt=key((0,-.1),(1,.04),(2,.16),(2.28,-.23),(3.56,-.21),(4,.18),(4.67,.05),(6,-.1))
    cat(t,x,y-abs(sin(17*t))*4*(t>6.45),1.13,pose,'scheme' if t<1 else 'giggle' if t>6.45 else None,
        gaze=gaze,tilt=tilt,tail=key((0,.46),(1,.95),(2,.7),(3,.13),(4,.3),(5.25,1),(6.35,.86),(7,.5)))
    box(0,401,360,244,'e67961')
    for i in range(10):box(i*42,401,21,240,'fcaf86')
    for i in range(6):
        box(0,401+42*i,360,21,'f99a77')
        for j in range(10):box(j*42,401+42*i,21,21,'ffddab')
    line(K,3,0,401,(360,401))
    art.shadow(180,454,164,25,.7)
    e(180,441,139,31,'44a8a8',K,3);e(180,434,141,31,W,K,2)
    e(180,434,123,23,'fcce98','13b2b0',3)
    bite(small,438,24);bite(big,418-lift,63)
    if 1<t<2.28 or 4.14<t<5.55:
        arm=key((1,0),(1.42,1),(2.05,1),(2.28,0),(4.14,0),(4.29,1),(5.15,1),(5.55,0))
        u=133+(big-133)*arm;v=388+(19-lift)*arm
        line(K,19,131,388,(u,v));line(m.A,14,131,388,(u,v));m.paw(u,v,12,W)
    if t>5.27:
        f=min(1,(t-5.27)*4)
        push(194,261-42*(t-5.27),0,f,f)
        p('fb4360',K,2,0,16,(-45,-13,-10,-27,0,-10),(12,-27,43,-13,0,16))
        pop()
    return s

if __name__=='__main__':
    for i in range(168):
        s=draw(i/24)
        sys.stdout.buffer.write(s.get_data())
