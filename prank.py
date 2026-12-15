"""Red nose. Render 5 seconds at 24 fps."""
import sys
from math import sin
import characters as m
from characters import C
from motion import track, bounce, settle

def draw(t):
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=C.Context(s)
    m.t=t
    c.scale(3,3)
    c.set_line_cap(1)
    c.set_line_join(1)
    g=C.LinearGradient(0,0,0,560)
    g.add_color_stop_rgb(0,.09,.19,.32)
    g.add_color_stop_rgb(1,.19,.63,.61)
    c.set_source(g)
    c.paint()
    for x in range(0,370,45):
        m.box(x,0,2,550,'225369')
        for y in range(35,555,120):
            m.e(x+20,y,2,4,'599898')
    m.box(0,522,360,125,'e4ac71')
    for x in range(-240,650,100):
        m.line('bc8057',2,180+(x-180)*.45,522,(x,640))
    m.box(0,514,360,13,'763f40')
    m.box(0,514,360,4,'ffcf85')
    m.box(227,192,133,24,'75383c')
    m.box(220,183,140,16,'f8ac59')
    m.box(220,183,140,4,'ffdf89')
    giggle=t>3.62
    m.cat(290,146-(abs(sin(16*t))*10 if giggle else 0),-1,0,0,.73,0,
          look=(.65,.89),blink=giggle or .68<t<.8,laugh=giggle)
    lift,stretch,ear=bounce(t,2.24,.8,135)
    x=141
    scale=.88/stretch**.5
    m.e(x,563,88-lift*.26,12-lift*.04,'b67451')
    m.push(x,562-lift,0,scale,.88*stretch)
    m.dog(0,-178,1,0,0,0,look=(.58,-.8 if t<2.64 else .92),
          pant=t<1.9,blink=2.56<t<2.86 or 3<t<3.22,cross=t>=2.64,ear=ear)
    m.pop()
    nx=x+64*scale
    ny=562-lift-163*.88*stretch
    bx=track(t,(0,247),(.55,262),(1.15,215),(1.7,269),(2.52,258),(2.64,nx))
    by=track(t,(0,294),(.5,341),(1,277),(1.71,338),(2.24,323),(2.64,ny))
    if t>=2.64:
        bx,by=nx,ny
    if t<2.92:
        m.line('fff3c9',2,200,162,(bx,by-20-85*track(t,(2.64,0),(2.92,1))))
    squash=1+.28*settle(t,2.64)+.18*settle(t,3.04)
    m.push(bx,by,0,squash,1/squash)
    m.e(0,0,27,27,'b51239',m.K,3)
    m.e(-2,-4,23,21,'ff3643')
    m.e(-10,-13,8,5,'fff0d1',r=-.55)
    m.pop()
    return s

if __name__=='__main__':
    for i in range(120):
        surface=draw(i/24)
        sys.stdout.buffer.write(surface.get_data())
