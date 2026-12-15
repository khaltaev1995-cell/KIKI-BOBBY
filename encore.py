"""Eight-second loop. t=8 and t=0 have identical poses."""
import sys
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
    if 1.13<=t<1.79:camera(c,100,414,2.26)
    elif 3.86<=t<5.05:camera(c,204,427,2.03)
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
    duck_mood='happy' if t<.42 or t>6.84 else 'stunned' if t<1.63 else 'determined' if t<5.32 else 'amazed' if t<6.21 else 'laughing'
    animal('duck',x,dy,1.24,phase=x/72,run=int(.7<t<2 or 5.5<t<6.71),
           gaze=k((0,-.86),(.72,.02),(1.13,.85),(1.54,-.45),(1.76,.97),(6,.8),(7.71,-.86)),
           up=-.82,mood=duck_mood,flap=int(.44<t<2 or 5.48<t<6.6),action=.17+.17*sin(5*pi*t),tilt=.1*sin(2*pi*t))
    m.t=t if t<6.98 else t-8
    animal('gull',gx,gy,.91,-1 if 2.85<t<5.93 else 1,flap=1,
           gaze=.72,up=.65,mood='stunned' if 2.46<t<5.7 else 'smug',tilt=.08*sin(4*m.t))
    m.t=t
    animal('crab',cx,cy,.96,phase=cx/68,run=int(t<3.4 or t>5.8),flap=k((2,0),(2.64,1),(3.46,0),(4.54,0),(5.42,1)),
           gaze=.92*sin(t*6),up=-.46,mood='determined' if t<3.2 else 'smug' if t<4.48 else 'stunned',
           action=(1+sin(16*t))/2,tilt=.05*sin(5*t)+.13*settle(t,3.34))
    if t<.42 or t>=6.22:
        cap(x,dy-99,-.1,1.13)
    elif t<2.32:
        cap(gx+36,gy-12,.2,1.1)
    elif t<3.14:
        u=(t-2.32)/.82
        cap(292+(cx-292)*u,257+(cy-82-257)*u-115*sin(pi*u),2*pi*u,1.1)
    elif t<5.52:
        cap(cx,cy-83+22*k((4.22,0),(4.48,1),(5.36,1),(5.52,0)),.11*sin(t*9),1.13)
    else:
        u=(t-5.52)/.7
        cap(181+(x-181)*u,370+(dy-99-370)*u-170*sin(pi*u),-2*pi*u,1.13)
    return s

if __name__=='__main__':
    for i in range(192):
        im=draw(i/24);sys.stdout.buffer.write(im.get_data())
