"""Two beach shorts, each eight seconds."""
import sys
from characters import clamp,line,K
from math import cos
from math import pi, sin
import art, characters as m
from coast import animal
from dubai import background
from hat import cap
from director import camera
from motion import track,leap,settle

def draw(time):
    t=time%8
    C=m.C
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=C.Context(s);c.set_line_cap(1);c.set_line_join(1);c.scale(3,3)
    from characters import e,p,push,pop,W
    import tickle
    m.painter=art.paint
    tickle.t=m.t=t
    def k(*keys):return track(t,*keys)
    def mood(*pairs):return next(v for end,v in pairs if t<end)
    def ball(x,y,r,rot):
        push(x,y,rot,r/30,r/30)
        e(0,0,30,30,W,K,2)
        for i,color in enumerate(['ff4662','ffd525','13c5da']):
            push(0,0,i*2*pi/3)
            p(color,None,0,0,0,(3,-12,11,-23,22,-20),(15,-27,6,-30,-5,-29),(-9,-21,-8,-11,0,0))
            pop()
        e(0,0,5,5,'ffffff',K,1)
        pop()
        e(x-r*.44,y-r*.51,r*.16,r*.08,W,r=-.55)
    if game=='Volley':
        if 3.33<t<4.18:camera(c,248,368,1.76)
        elif 5.15<t<5.92:camera(c,265,410,1.86)
        else:camera(c,180,370,1.04)
        background(t,'jbr')
        dx=k((0,130),(.45,77),(1.4,50),(2,120),(3.2,64),(5,70),(6.5,102),(8,59))
        cx=k((0,300),(1.24,244),(2,279),(3,237),(4,243),(5,263),(6,244),(7,269),(8,231))
        dy=501-leap(t,.24,.42,29)-leap(t,1.77,.46,48)-leap(t,4.25,.64,66)
        cy=501-leap(t,1,.48,40)-leap(t,2.68,.64,62)
        dm=mood((.44,'panic'),(1.41,'wink'),(2,'determined'),(3.2,'proud'),(4.31,'worried'),(5.95,'stunned'),(8,'laughing'))
        cm=mood((.64,'amazed'),(1.3,'determined'),(2,'smug'),(3,'angry'),(4.19,'proud'),(5.22,'panic'),(6,'sad'),(8,'laughing'))
        for a in (dx,cx):art.shadow(a,503,63,10,.5)
        animal('duck',dx,dy-9*(dm=='laughing')*abs(sin(t*19)),1.23,phase=dx/60,run=.8,flap=float(dy<499),gaze=.65,up=-.9 if t<5 else .4,mood=dm,tilt=.13*sin(t*8))
        animal('crab',cx,cy-7*(cm=='laughing')*abs(sin(t*22)),1.19,phase=cx/47,run=.88,flap=k((2.5,0),(3,1),(4.22,1),(4.4,0)),action=float(t>4.16),gaze=-.35,up=-1 if t<5 else .7,mood=cm,tilt=.07*sin(9*t))
        if t<4.18:
            for (a,x,y),(b,X,Y),h in zip([(0,181,182),(.45,82,323),(1.24,244,323),(2,125,304)],[(.45,82,323),(1.24,244,323),(2,125,304),(3,237,303)],[28,133,154,182]):
                if a<=t<b:
                    u=(t-a)/(b-a)
                    ball(x+(X-x)*u,y+(Y-y)*u-4*h*u*(1-u),31,t*8)
            if t>=3:
                r=k((3,31),(3.45,45),(4.18,63))
                ball(cx,cy-111-r,r,24+sin(14*t)*.13)
        else:
            u=t-4.18
            for j in range(13):
                a=j*2*pi/13
                if u<.37:
                    r=44+u*218
                    line('fffbaa',5*(1-u/.37),cx+r*cos(a),328+r*sin(a), (cx+(r+30)*cos(a),328+(r+30)*sin(a)))
                x=243+(-316+j*41)*u
                x=16+328-abs((x-16)%656-328)
                floor=498+j%4*17
                v=190+23*(j%6)
                hit=(v+(v*v+2080*(floor-327))**.5)/1040
                y=327-v*u+520*u*u if u<hit else floor-(86+13*(j%5))*abs(sin((u-hit)*(4+.22*j)))
                ball(x,y,10+j%4*2,j+t*5)
    else:
        if 1.23<t<2.35:camera(c,250,415,2)
        elif 3.6<t<4.68:camera(c,89,421,2.2)
        elif t>6.74:camera(c,180,412,1.2)
        else:camera(c,180,368,1.04)
        background(t,'jumeirah')
        dx=k((0,48),(.72,138),(1.4,102),(2.4,88),(3,143),(3.6,85),(5,88),(6,115),(7,72))
        gx=k((0,376),(1.24,257),(2.35,257),(3,235),(3.62,273),(5,244),(6,279),(7,242))
        dy=500-leap(t,.32,.69,96)-leap(t,2.61,.8,128)-leap(t,5.04,.58,42)
        gy=500-leap(t,0,1.22,163)-leap(t,2.42,.8,98)-leap(t,6.45,.63,71)
        dm=mood((1.1,'determined'),(2.34,'angry'),(3.5,'panic'),(4.77,'sad'),(5.67,'amazed'),(6.68,'wink'),(8,'laughing'))
        gm=mood((1.25,'amazed'),(2.33,'smug'),(3.44,'panic'),(4.76,'laughing'),(5.67,'stunned'),(6.1,'worried'),(8,'panic'))
        for a in (dx,gx):art.shadow(a,502,62,11,.51)
        dy-=10*(dm=='laughing')*abs(sin(21*t))
        animal('duck',dx,dy,1.32,phase=dx/63,run=float(t<3.6 or 5<t<7),flap=float(dy<497),gaze=.9,up=.6 if 3.5<t<4.7 else -.6,mood=dm,tilt=.25 if dm=='sad' else .1*sin(7*t))
        animal('gull',gx,gy,1.27,-1,phase=gx/64,run=float(t>5),flap=float(gy<499 or t>6),gaze=.85,up=-.72,mood=gm,tilt=.12*sin(t*9))
        bx=k((0,45),(.65,174),(1.24,225),(2.35,225),(3,182),(4,152),(4.9,122),(5.6,150),(6.5,210),(7,212))
        by=k((0,357),(.62,238),(1.24,388),(2.35,388),(3,176),(4,240),(4.9,387),(5.6,255),(6.5,292),(7,388))
        tickle.wings(bx,by+4*sin(t*12),1.04,.25*sin(6*t))
        for j in range(10):
            u=clamp((t-5.32-.105*j)/.98)
            a=j*2*pi/10
            x=gx+65*cos(a)
            y=gy-86+65*sin(a)
            tickle.wings((-50 if j%2 else 410)*(1-u)+x*u,(130+j*19)*(1-u)+u*y+7*sin(t*8+j),.72,.45*sin(t*6+j),j+1)
    return s

if __name__=='__main__':
    game=sys.argv[1]
    for i in range(192):
        im=draw(i/24);sys.stdout.buffer.write(im.get_data())
