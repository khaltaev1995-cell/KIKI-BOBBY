"""Seven-second silent-comedy acting test, with a quiet ambience track."""
from math import sin
import sys
import characters as m,art
from characters import C,K,e,p,line,push,pop
from acting import act
from dubai import background
from motion import track,settle
from director import camera
CAT=[(0,'scheme'),(.55,'mock'),(1.55,'laugh'),(2.32,'watch'),(3.14,'shock'),(3.63,'panic'),(4.24,'deadpan'),(5.5,'angry'),(6.21,'laugh')]
DOG=[(0,'watch'),(1.09,'shock'),(1.7,'envy'),(2.21,'scheme'),(2.73,'mock'),(3.98,'shock'),(4.41,'shy'),(5.55,'panic'),(6.28,'laugh')]

def tongue(start,control,tip,w):
    for color,width in [(K,w+4),('ef5579',w),('ff96a2',w*.46)]:
        line(color,width,*start,(*control,*tip))
def draw(t):
    m.t=t;m.painter=art.paint
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=C.Context(s);c.scale(3,3);c.set_line_cap(1);c.set_line_join(1)
    if t<1.45:camera(c,249,412,1.94)
    elif 1.45<=t<2.68:camera(c,108,353,1.64)
    elif 4.36<=t<5.42:camera(c,249,399,1.92)
    else:camera(c,181,366,1.07)
    background(t)
    for x in (97,251):art.shadow(x,500,86,17,.65)
    dx,dy,_,_,_=act('dog',t,97,500,.81,1,DOG,[.27,1.61,1.92,2.78,4.33,4.71,5.96])
    kick=settle(t,3.54,19,4)
    x,y,_,_,_=act('cat',t,251+17*kick,500,1.19,-1,CAT,[.31,1.39,2.57,3.65,4.73,5.04,5.87],-.23*kick)
    if .68<t<1.43:
        u=track(t,(.68,0),(.82,1),(1.26,1),(1.43,0))
        tongue((x-8,y+30),(x-13,y+34,x-26*u-14,y+59*u+21),(x-13-37*u,y+25+14*u+4*sin(27*t)),12)
    if 2.91<t<4.17:
        u=track(t,(2.91,0),(3.53,1),(3.87,1),(4.17,0))
        v=track(t,(3.49,0),(3.88,1),(4.13,0))
        tongue((dx+28,dy+40),(dx+52,dy+52+82*u,181,469+15*u-134*v),
               (dx+28+u*(x-dx-36),dy+40+u*(y-dy-18-85*v)),23)
    if 3.81<t<6.1:
        q=track(t,(3.81,0),(4,1),(5.64,1),(6.1,0))
        push(x-6,y-44,0,q,q)
        p(m.A,K,2,-14,0,(-19,-20,5,-15,0,-45),(18,-29,23,-7,12,2))
        line(m.L,3,-4,-5,(1,-15,10,-12,6,-28))
        pop()
        for j in range(3):

            e(x+18*j-22,y-13+18*j+15*q,3*q,6*q,'b9f5ff')
    return s
if __name__=='__main__':
    for i in range(168):
        s=draw(i/24);sys.stdout.buffer.write(s.get_data())
