"""Silent jump and reaction study. Pipe BGRA frames into ffmpeg."""
import math
import sys
import characters as m
from characters import C

def ease(t, start, end):
    return (1-math.cos(math.pi*m.clamp((t-start)/(end-start))))/2

def frame(t, width=1080):
    surface = C.ImageSurface(C.FORMAT_RGB24, width, width*16//9)
    c = m.c = C.Context(surface)
    m.t = t
    c.scale(width/405,width/405)
    c.set_line_cap(1)
    c.set_line_join(1)
    sky = C.LinearGradient(0,0,0,620)
    sky.add_color_stop_rgb(0,.23,.73,.82)
    sky.add_color_stop_rgb(1,1,.94,.76)
    c.set_source(sky)
    c.paint()
    for x,y in [(30,150),(378,230)]:
        for j in (-1,1,0):
            m.e(x+j*45-t*6,y+15*abs(j),58,38,'fffbec')
    for i in range(8):
        m.e(i*68,530,88,112+42*math.sin(i*4),'65bb97')
    m.box(0,542,405,180,'ffdf99')
    u = m.clamp((t-.85)/.88)
    arc = 4*u*(1-u)
    impact = ease(t,1.72,1.81)-ease(t,1.81,2.09)
    tilt = -.27*ease(t,2.18,2.54)+.52*ease(t,2.72,3.12)-.25*ease(t,3.36,3.8)
    m.e(266,582,109,13,'e5aa65')
    m.push(266,582,0,.92+impact*.1,.92-impact*.1)
    m.dog(0,-181,-1,0,tilt,0,look=(.85,-ease(t,2,2.5)),blink=.67<t<1.98,pant=t<.67 or t>3.6)
    m.pop()
    x = 93+163*u-75*tilt
    y = 577-242*u-227*arc+26*impact+36*tilt**2
    squash = .29*(ease(t,.36,.76)-ease(t,.76,.89))+.19*impact-.12*arc
    if u<1:
        m.e(93,581,64*(1-u),8*(1-u),'e5aa65')
    m.push(x,y,0,.8+squash,.8-squash)
    m.cat(0,-48,1,0,arc,ease(t,3.1,3.45),0,look=(.9,.1 if t<1.7 else .8),blink=.57<t<.8 or 1.72<t<1.9)
    m.pop()
    return surface

if __name__ == '__main__':
    for index in range(240):
        image = frame(index/60)
        sys.stdout.buffer.write(image.get_data())
