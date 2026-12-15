"""Fin prank on Jumeirah Beach."""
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
    t=time%20
    C=m.C
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=C.Context(s);c.set_line_cap(1);c.set_line_join(1);c.scale(3,3)
    from characters import e,p,push,pop,W
    m.painter=art.paint
    m.t=t
    def k(*keys):return track(t,*keys)
    def mood(*pairs):return next(v for end,v in pairs if t<end)
    def fin(x,y,z,d):
        push(x,y,0,z*d,z)
        p('527ea8',K,2.6,-35,1,(-13,-9,-16,-40,-32,-57),(3,-53,23,-31,34,1))
        p('9ad9ea',None,0,-22,-52,(7,-39,14,-16,18,-3),(30,-2),(22,-30,-5,-48,-22,-52))
        e(0,1,36,4,'2b4875',K,2)
        e(4,-2,14,1,'9ad9ea')
        pop()
    if t<1.25:camera(c,185,414,1.31)
    elif 2.3<t<3.25:camera(c,81,400,2)
    elif 4.32<t<5.72:camera(c,248,407,1.57)
    elif 6.1<t<7.13:camera(c,71,415,2.35)
    elif 10.1<t<11.05:camera(c,274,409,1.9)
    elif 12.55<t<13.98:camera(c,180,392,1.08)
    elif 15.35<t<16.24:camera(c,179,384,1.68)
    elif t>18.13:camera(c,180,441,1.13)
    else:camera(c,180,345,1.01)
    background(t,'jumeirah')
    # The dune hides the prankster until the leap.
    dx=k((0,96),(1.27,104),(1.97,56),(3.23,82),(4.21,52),(5.84,79),(6.93,64),(7.75,-96),(8.12,-92),(9.92,158),(10.96,142),(11.6,85),(12.4,91),(13.5,73),(14.3,64),(15.7,58),(16.5,32),(17.4,55),(18.4,87),(20,81))
    cx=k((0,307),(1.32,190),(2.3,235),(3.21,181),(4.18,247),(5.93,249),(7.52,211),(8.13,260),(9.68,291),(10.88,262),(11.55,243),(12.62,275),(13.5,255),(14.4,278),(15.74,293),(16.5,328),(17.4,284),(18.4,260),(20,268))
    dy=501-leap(t,1.31,.84,143)-leap(t,3.32,.85,93)-leap(t,10.94,.66,75)-leap(t,15.95,.84,111)
    cy=499-leap(t,3.32,.88,118)-leap(t,9.05,.87,143)-leap(t,11,.69,57)-leap(t,15.95,.84,108)
    dm=mood((1.25,'proud'),(2.28,'panic'),(3.27,'worried'),(4.43,'stunned'),(5.9,'sad'),(6.48,'angry'),(7.3,'wink'),(10.93,'smug'),(12.33,'laughing'),(13.5,'proud'),(14.5,'worried'),(16.88,'panic'),(18.1,'amazed'),(20,'laughing'))
    cm=mood((4.2,'wink'),(5.93,'laughing'),(7.75,'proud'),(9,'smug'),(10.04,'panic'),(10.92,'worried'),(11.74,'stunned'),(12.5,'angry'),(13.4,'sad'),(14.58,'amazed'),(16.82,'panic'),(18.1,'stunned'),(20,'laughing'))
    if dm=='laughing':dy-=11*abs(sin(t*18))
    if cm=='laughing':cy-=9*abs(sin(t*18+.8))
    if dm=='angry':dx+=3*sin(t*53)
    if cm=='angry':cx+=3*sin(t*53)
    if 14.4<t<16:
        dx+=3*sin(62*t);cx-=3*sin(62*t)
    def duck():
        animal('duck',dx,dy,1.18,phase=dx/66,run=float(7<t<10 or 16<t<18.4),flap=float(dy<488),gaze=.9,up=-.82 if 13.75<t<16.74 else .18,tilt=.13*sin(6*t)+.25*(dm=='sad'),mood=dm)
        if t>7.8:fin(dx+3,dy-112,1,1)
    def crab():
        animal('crab',cx,cy,1.06,phase=cx/54,run=.8,flap=float(cy<480 or cm=='laughing'),gaze=-.8,up=-.94 if 13.65<t<16.8 else -.1,action=.5+.5*sin(t*15),mood=cm,tilt=.09*sin(t*8))
        fin(cx,cy-96,.82,-1)
    hideC=t<3.32
    hideD=7.8<t<10.94
    if hideC:fin(cx,440+3*sin(14*t),.82,-1)
    if hideD:fin(dx,437+3*sin(14*t),1,1)
    big=k((12.48,533),(13.55,438),(14.6,449),(15.37,439),(15.95,442))
    bx=k((12.4,422),(13.51,170),(14.23,204),(15.17,154),(16,180),(18,179),(20,185))
    if 12.48<t<15.95:fin(bx,big,2.23,-1)
    p('ffda93',None,0,-5,473,(50,423,300,415,365,467),(365,519),(-5,519))
    line('ffefb8',5,-5,473,(50,423,300,415,365,467))
    for i in range(15):e(24*i,468+10*sin(i*8),4,1.5,'edb465')
    if not hideD:art.shadow(dx,505,58,10,.48)
    if not hideC:art.shadow(cx,505,58,10,.48)
    if not hideC:crab()
    if not hideD:duck()
    if t>=15.95:
        y=514-leap(t,15.95,.85,124)-leap(t,17.46,.48,32)-leap(t,18.18,.53,40)-leap(t,19.02,.48,33)
        art.shadow(bx,517,34,7,.5)
        animal('duck',bx,y,.53,phase=t*3,flap=float(y<510),gaze=sin(t*5),mood='wink' if t<17.6 else 'laughing',tilt=.16*sin(t*7))
        fin(bx,y-51,k((15.95,2.23),(16.4,1.74)), -1)
    for at,x,y in [(1.26,90,378),(6.48,84,381),(9,273,384),(14.14,68,380),(14.14,277,380),(16.83,181,390)]:
        u=(t-at)/.39
        if 0<u<1:
            for j in range(3):
                a=-2.27+.71*j
                for col,w in [(K,7),('ffed46',3)]:
                    line(col,w,x+(17+24*u)*cos(a),y+(17+24*u)*sin(a),(x+(32+24*u)*cos(a),y+(32+24*u)*sin(a)))
    return s

if __name__=='__main__':
    for i in range(480):
        im=draw(i/24);sys.stdout.buffer.write(im.get_data())
