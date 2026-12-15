"""Eight-second loop. t=8 and t=0 have identical poses."""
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
    m.painter=art.paint
    def k(*keys):return track(t,*keys)
    if 1.06<=t<1.91:camera(c,104,426,2.46)
    elif 1.91<=t<2.59:camera(c,252,294,1.85)
    elif 3.77<=t<5.06:camera(c,190,422,2.25)
    elif 7.1<=t or t<.71:camera(c,118,380,1.62)
    else:camera(c,180,368,1.03)
    background(3+.6*sin(pi*t/4),'jbr')
    x=k((0,126),(1,90),(2,70),(5.4,70),(6.76,126))
    gx=k((0,32),(.42,85),(1.41,209),(2.27,256),(3.2,288),(4.6,304),(5.8,281),(6.92,464))
    gy=k((0,327),(.42,416),(1.39,249),(2.13,260),(3.24,349),(4.8,386),(5.65,451),(6.9,174))
    if t>=7:
        gx=k((7,-111),(8,32));gy=k((7,156),(8,327))
    cx=k((1.6,435),(3.2,182),(4.4,195),(5.76,181),(7.2,445))
    cy=503-leap(t,2.29,1.05,100)+14*settle(t,3.34)+19*leap(t,4.94,.43,1)-leap(t,5.37,.64,69)
    dy=500-leap(t,.48,.57,48)-leap(t,5.86,.65,58)
    for a,r in [(x,68),(cx,74),(gx,43)]:art.shadow(a,502,r,12,.53)
    m.t=t
    def pulse(a,b,d):return k((a,0),(b,1),(d,0))
    def marks(x,y,start):
        u=clamp((t-start)/.34)
        if 0<u<1:
            for j in range(3):
                a=-2.55+j*.49
                r=15+21*u
                for col,w in [(K,6),('fff575',3)]:
                    line(col,w,x+r*cos(a),y+r*sin(a),(x+(r+17)*cos(a),y+(r+17)*sin(a)))
    duck_mood=('happy' if t<.42 else 'stunned' if t<1.04 else 'sad' if t<1.5
               else 'angry' if t<3.15 else 'amazed' if t<4.39 else 'laughing' if t<5.53
               else 'stunned' if t<6.24 else 'laughing' if t<7.09 else 'happy')
    puff=pulse(1.46,1.69,2.25)
    x+=3*puff*sin(55*t)
    dy-=9*abs(sin(20*t))*(duck_mood=='laughing')
    animal('duck',x,dy,1.24+.1*puff,phase=x/72,run=int(.7<t<1.01 or 1.72<t<2 or 5.5<t<6.71),
           gaze=k((0,-.86),(.72,.02),(1.05,.85),(1.27,-.38),(1.64,1),(6,.8),(7.71,-.86)),
           up=k((0,-.82),(1,-.9),(1.34,.44),(1.61,-.9),(5,-.1),(6,-.82)),
           mood=duck_mood,flap=int(.44<t<1 or 1.56<t<2 or 5.48<t<6.6),
           action=.12,tilt=.1*sin(2*pi*t)+.29*pulse(.97,1.32,1.56)-.16*puff)
    marks(x-4,dy-123,1.51)
    m.t=t if t<6.98 else t-8
    gull_mood=('smug' if t<1.69 else 'wink' if t<2.28 else 'panic' if t<4 else 'sad' if t<5.6 else 'smug')
    animal('gull',gx,gy,.91,-1 if 2.85<t<5.93 else 1,flap=1-.8*pulse(1.88,2.13,2.29),
           gaze=.72,up=-.9 if 2.3<t<2.9 else .65,mood=gull_mood,
           tilt=.08*sin(4*m.t)-.28*pulse(1.85,2.1,2.28)+.39*pulse(2.29,2.42,2.75))
    marks(gx-10,gy-97,2.31)
    m.t=t
    frantic=pulse(4.37,4.62,5.53)
    cx+=frantic*4*sin(57*t)
    animal('crab',cx,cy,.96,phase=cx/68,run=int(t<3.4 or t>5.8),flap=k((2,0),(2.64,1),(3.46,0),(4.43,0),(4.57,1)),
           gaze=.9*sin(6*t) if t<3.8 else .24,up=-.46,
           mood='determined' if t<3.2 else 'proud' if t<4.44 else 'panic' if t<5.9 else 'sad',
           action=.8 if 3.68<t<4.44 else (1+sin(36*t))/2,tilt=.05*sin(5*t)+.13*settle(t,3.34)+frantic*.14*sin(35*t))
    marks(cx-12,cy-115,4.42)
    if t<.42 or t>=6.22:
        cap(x,dy-99,-.1,1.13)
    elif t<2.32:
        cap(gx+36,gy-12,.2,1.1)
    elif t<3.14:
        u=(t-2.32)/.82
        cap(292+(cx-292)*u,257+(cy-82-257)*u-115*sin(pi*u),2*pi*u,1.1)
    elif t<5.52:
        cap(cx,cy-83+36*k((4.32,0),(4.48,1),(5.36,1),(5.52,0)),.11*sin(t*9),1.13)
    else:
        u=(t-5.52)/.7
        cap(181+(x-181)*u,370+(dy-99-370)*u-170*sin(pi*u),-2*pi*u,1.13)
    return s

if __name__=='__main__':
    for i in range(192):
        im=draw(i/24);sys.stdout.buffer.write(im.get_data())
