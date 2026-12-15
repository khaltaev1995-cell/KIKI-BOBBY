"""The hat thief. A short acting study at JBR."""
import sys
from math import sin,cos,pi
import characters as m,art
from characters import C,K,e,p,line,push,pop
from dubai import background
from coast import animal
from motion import track,settle,leap
from director import camera

def cap(x,y,a,z):
    push(x,y,a,z,z)
    p('e83852',K,2.6,-30,1,(-30,-41,28,-40,30,1))
    line('ff9274',2,-18,-4,(-17,-20,-8,-25,0,-27))
    line(K,9,-29,1,(45,1));line('ff4d49',5,-29,1,(45,1))
    e(0,-29,5,3,'ffb034',K,2)
    e(13,-12,7,7,'ffdf74')
    pop()

def draw(t):
    m.t=t;m.painter=art.paint
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=C.Context(s);c.set_line_cap(1);c.set_line_join(1);c.scale(3,3)
    def k(*pts):return track(t,*pts)
    camera(c,k((0,133),(1.6,180),(5,180),(6.6,208),(8,180)),380,k((0,1.49),(1.65,1),(5.3,1),(6.42,1.53),(7.43,1)))
    background(t,'jbr')
    x=k((0,84),(1.9,129),(2.6,121),(4.1,72),(7.5,73),(9,67))
    a=k((0,-125),(1.55,-42),(2.5,76),(3.78,245),(4.6,266),(5.6,300),(7,281),(8.93,281))
    b=k((0,234),(1.56,260),(2.5,420),(3.53,242),(4.39,289),(5.8,385),(7,375),(8.85,483))
    face=1 if t<4.76 else -1
    cx=k((0,440),(3.2,397),(4.82,183),(5.72,224),(6.9,207),(8.85,171))
    cy=501-leap(t,4.65,1.01,99)+18*settle(t,5.68)
    art.shadow(x,499,61,10,.58);art.shadow(cx,503,64,10,.63)
    art.shadow(a,491,65,9,.33)
    animal('duck',x,498,1.22,phase=x/76,run=1 if t<1.9 or 2.8<t<4.1 or t>7.5 else 0,
           gaze=.7,up=-.87 if 2.4<t<6 else -.2,mood='stunned' if 2.51<t<4.5 else 'angry' if t<7 else 'laughing',
           flap=1 if t>2.5 else 0,action=.32+.32*sin(t*18),tilt=.1*sin(t*4))
    animal('gull',a,b,.94,face,phase=t*2,flap=1-k((7,0),(8.6,1)),gaze=.8,up=.64,
           mood='smug' if t<4.94 else 'stunned',tilt=.1*sin(4*t))
    animal('crab',cx,cy,.94,phase=cx/60,run=1,flap=k((4.1,0),(4.8,1),(5.5,1),(6,0)),
           gaze=.84*sin(4*t),up=-.54,mood='determined' if t<5.24 else 'smug',
           action=(1+sin(17*t))/2,tilt=.07*sin(5*t))
    if t<2.52:cap(x,401,-.11,1.07)
    elif t<4.55:cap(a+36,b-12,.28,1.04)
    elif t<5.35:
        u=(t-4.55)/.8
        cap(302+(cx-302)*u,280+(cy-83-280)*u-118*sin(pi*u),2*pi*u,1.04)
    else:cap(cx,cy-83+4*settle(t,5.35),-.18+.09*sin(t*5),1.12)
    return s
if __name__=='__main__':
    for i in range(216):
        s=draw(i/24);sys.stdout.buffer.write(s.get_data())
