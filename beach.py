"""Episode 01. The sea plays fetch."""
import sys
from math import sin,cos,pi
import characters as m, trip as bg, art
from characters import C,e,p,line,push,pop,box,K,W,clamp
from director import camera
from motion import track,settle

def key(*points):return track(t,*points)
def arc(a,b,pt,end,height):
    u=clamp((t-a)/(b-a))
    return (pt[0]+(end[0]-pt[0])*u,pt[1]+(end[1]-pt[1])*u-4*height*u*(1-u))
def ball(x,y,r=29):
    push(x,y,t*4,r/30,r/30)
    e(0,0,30,30,'fff8de',K,2.7)
    for j,col in enumerate(('ef3450','17c7c5','ffb127')):
        push(0,0,j*pi*2/3)
        p(col,None,0,0,0,(-8,-11,-5,-24,0,-29),(13,-29,22,-21,25,-14),(12,-12,8,-10,0,0))
        pop()
    e(0,0,5,5,'fef0d7',K,1)
    pop()
    e(x-r*.35,y-r*.6,r*.19,r*.09,'ffffff',r=-.48)

def kiki(x,y,pose,look,gesture=None,tilt=0,z=1):
    push(x,y,tilt,z,z)
    m.cat(0,0,-1,0,0,0,0,mood=pose,gesture=gesture,look=look,tail=.63,blink=abs(t-7.35)<.06)
    pop()
def bob(x,y,pose,look,angle=0,z=.77):
    push(x,y,0,z,z)
    m.dog(0,0,1,0,angle,0,mood=pose,look=look,ear=.18*sin(t*6),blink=abs(t-7.35)<.06)
    pop()

def sand():
    bg.ocean()
    bg.water(405+5*sin(4*t),'efffff',6)
    bg.water(417+5*sin(4*t),'ffdc8e',5)
    for j in range(23):
        e((71*j)%360,447+(43*j)%192,4+j%8,1.7,'edb46a')
    bg.palm(-20,450,1.33)
    bg.palm(376,432,1.07)
    art.shadow(91,501,93,15,.6)
    art.shadow(266,501,72,12,.58)

def rally():
    camera(c,180,350,key((0,1.1),(.68,1),(3.9,1.07),(4.85,1)))
    sand()
    pts=[(0,176,181),(.6,99,204),(1.62,257,311),(2.59,99,204),(3.48,257,311),(4.26,99,204),(5.6,232,378)]
    for i,((a,x,y),(b,u,v)) in enumerate(zip(pts,pts[1:])):
        if t<=b:break
    bx,by=arc(a,b,(x,y),(u,v),[44,127,138,154,146,203][i])
    def kick(hits):
        return sum(68*max(0,1-((t-at)/.29)**2) for at in hits)
    dh=kick([.6,2.59,4.26]);kh=kick([1.62,3.48])
    bob(91,364-dh,'thrilled' if t<5.15 else 'stunned',((bx-91)/130,-.83),-.22*dh/68)
    kiki(260,451-kh,'delighted' if t<4.65 else 'alarmed',((260-bx)/120,-.92),tilt=kh*.003)
    if t<5.6:ball(bx,by,29-15*clamp((t-4.55)/1.05))
    bg.spray(232,378,t-5.47)
def waiting():
    camera(c,182,359,key((6,1),(7.44,1.22),(8.2,1)))
    sand()
    bob(91,365,'curious',(.97,.25),.19*sin(4*t))
    kiki(261,451,'suspicious',(.86,-.54),tilt=-.18*sin(4*t))
    for j in range(3):
        r=(t-5.65-j*.4)*21
        if 0<r<52:e(185,381,r,r*.18,None,'ffffff',2)
def little():
    camera(c,key((8,180),(9.57,117),(10.38,117),(11.38,180),(12.5,176),(13.75,180)),338,
           key((8,1),(8.95,1),(9.65,1.54),(10.52,1.54),(11.3,1),(13.2,1.18),(14,1)))
    sand()
    dip=22*settle(t,9.35)+key((12,0),(12.68,14),(12.94,-20),(13.3,0))
    bob(91,364+dip,'amazed' if t<9.35 else 'stunned' if t<12.5 else 'bracing' if t<13.24 else 'curious',
        (.68,-.97),key((11,0),(12.6,-.26),(12.97,.55),(13.49,0)))
    kiki(254,450-abs(sin(17*t))*6,'amazed' if t<10.5 or t>12.82 else 'laughing',(.75,-.64),'giggle' if 10.5<t<12.82 else None)
    if t<9.35:
        x,y=arc(8,9.35,(184,377),(91,286),158)
    elif t<12.9:x,y=91+4*sin(8*t),286+dip
    else:x,y=arc(12.9,14.14,(91,272),(182,378),183)
    if t<14.14:bg.duck(x,y,key((8,.45),(9.35,1.16),(12.94,1.16),(14.14,.44)))
    bg.spray(182,378,t-8);bg.spray(182,378,t-14)
def wave():
    sand()
    h=key((15.11,0),(16.68,1))
    z=key((15.38,.1),(17.53,6.6))
    if t>15.38:bg.duck(181,377-205*h,z)
    bg.water(398-135*h,'ffffff',7+11*h)
    bg.water(408-135*h,'00aed6',7+11*h)
    if t<17.6:
        bg.water(423-116*h,'ffda91',5)
    bob(91,363-18*h,'curious' if t<15.8 else 'terrified',(.8,-h),-.3*h)
    kiki(255,450-22*h,'smug' if t<15.76 else 'terrified',(.85,-h),tilt=.23*h)
    if t>16.77:
        level=660-750*clamp((t-16.77)/.82)
        bg.water(level,'ffffff',27);bg.water(level+19,'22c9dd',27)
def ride():
    bg.ocean()
    bg.water(401,'31cfdf')
    push(180,433+11*sin(5*t),.07*sin(4*t))
    bob(-91,-117,'delighted' if t<21.28 else 'stunned',(.6,-.95),-.09,.57)
    bg.duck(0,0,4.72)
    kiki(-1,-82,'happy' if t<22.32 else 'laughing',(.75,-.62),'giggle' if t>22.32 else None,z=.68)
    if t>20.8:
        x,y=arc(20.8,21.98,(-145,-551),(-57,-109),63)
        ball(x,y-23*abs(sin((t-21.98)*11))*max(0,1-(t-21.98)/.65) if t>21.98 else y,28)
    pop()
    bg.water(472,'fffbe9',9);bg.water(483,'03a4ca',9)
    for j in range(4):bg.duck((120*j+t*93)%540-85,530+17*sin(5*t+j),.89)
    bg.water(563,'0089b8',7)
    if t<18.5:
        level=-40+760*(t-17.6)/.9
        bg.water(level,'ffffff',17);bg.water(level+14,'22c9dd',17)
def frame(i):
    global c,t
    t=m.t=bg.t=i/24
    image=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=bg.c=C.Context(image)
    m.painter=art.paint
    c.scale(3,3);c.set_line_cap(1);c.set_line_join(1)
    (rally if t<6 else waiting if t<8 else little if t<14.6 else wave if t<17.6 else ride)()
    return image
if __name__=='__main__':
    for i in range(600):
        im=frame(i)
        sys.stdout.buffer.write(im.get_data())
