import sys,art,trip,characters as m
from characters import C,p,e,box,push,pop,line,K,W
from motion import track,leap,settle
from math import sin,cos,pi
green='00cb74';white='fffefa';pink='ff376b';yellow='ffcf27'
def kite(x,y,z,r):
    push(x,y,r,z,z)
    for j in range(9):
        a=j*8
        line(pink,3,-a,44+6*sin(j*.7-m.t*9)+a*.4,(-a-8,44+6*sin((j+1)*.7-m.t*9)+(a+8)*.4))
    pts=[(0,-45),(43,-9),(0,47),(-43,-9),(0,-45)]
    for j,col in enumerate([yellow,pink,'974af6','1bcce7']):p(col,K,2,0,-9,pts[j],pts[j+1])
    pop()
def bike(x,y,cat,emotion,gaze,duck,phase):
    art.shadow(x,y,82,8,.48)
    push(x,y)
    def rod(col,w,a,b):
        line(K,w+3,*a,b);line(col,w,*a,b)
    for j in [-48,48]:
        push(j,-29,phase*2.3)
        e(0,0,27,27,None,K,6);e(0,0,24,24,None,'b7fce5',2)
        for i in range(8):line('e0f7ee',1,0,0,(24*cos(i*pi/4),24*sin(i*pi/4)))
        e(0,0,5,5,green,K,2);e(19,0,3,5,yellow);pop()
    push(0,1.3*sin(phase*2))
    rod(green,6,(-48,-29),(-16,-67));rod(green,6,(-48,-29),(0,-30))
    rod(green,8,(-20,-78),(0,-30));rod(green,9,(0,-30),(37,-67))
    rod(green,6,(48,-29),(33,-88));rod(K,4,(22,-89),(43,-89))
    rod(K,6,(-33,-78),(-9,-78))
    e(0,-30,12,12,'148668',K,2)
    for j in [-1,1]:
        if j==1:
            push()
            m.c.rectangle(-130,-230,250,150);m.c.clip()
            if cat:
                push(-13,-100,0,.68,.68);m.cat(0,0,1,0,0,0,0,mood=emotion,lean=.07*sin(phase),look=gaze,tail=.25);pop()
            else:
                push(-16,-138,0,.47,.47);m.dog(0,0,1,0,.07*sin(phase),0,mood=emotion,look=gaze,ear=.57+.21*sin(15*m.t));pop()
            pop()
            fur=m.A if cat else m.G
            rod(fur,10,(-6,-94),(26,-89));e(28,-89,9,7,W,K,2)
            push(-11,-147 if cat else -165,.05*sin(phase))
            p(pink if cat else '17bcfa',K,2,-32,0,(-33,-36,28,-37,32,-4),(42,0),(39,4),(-32,4))
            for i in range(3):e(-18+12*i,-10,3,6,K,r=.5)
            pop()
        u,v=15*j*cos(phase),-30+15*j*sin(phase)
        rod('abb6c8',3,(0,-30),(u,v))
        knee=(10+11*j*cos(phase),-57+7*j*sin(phase))
        rod(fur if j==1 else '675472',10,(-18,-79),knee)
        rod(m.A if cat else m.G,9,knee,(u,v-7));e(u+2,v-6,11,6,W,K,2);line(K,4,u-8,v,(u+9,v))
    if duck:trip.duck(57,-101,.72)
    p(green,K,3,38,-94,(82,-94),(76,-67),(43,-67))
    for i in range(5):line('9affcf',2,47+6*i,-87,(48+6*i,-75))
    pop();pop()
def draw(t):
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920);c=m.c=trip.c=C.Context(s);c.scale(3,3);c.set_line_cap(1);c.set_line_join(1)
    m.painter=art.paint;m.t=trip.t=t
    def k(*q):return track(t,*q)
    def mood(*q):return next(v for end,v in q if t<end)
    a=k((0,213),(1.6,112),(3,236),(5,89),(6.8,98),(8.9,168),(10.8,250),(12.7,95),(14,111),(15.5,214),(17.4,96),(20,157))
    b=k((0,79),(1.5,231),(3.1,86),(4.9,214),(6.8,219),(9,76),(10.8,95),(12.7,247),(14.5,232),(15.8,117),(17.5,228),(20,199))
    ay=405+7*settle(t,13.6);by=588
    if 5.3<t<6.85:zoom,x,y=1.55,239,393
    elif 7.8<t<8.86:zoom,x,y=1.31,143,384
    elif 13.57<t<14.75:zoom,x,y=1.83,135,290
    elif 16.1<t<16.9:zoom,x,y=1.5,b,451
    else:zoom,x,y=1,180,320
    c.translate(180,320);c.scale(zoom,zoom);c.translate(-max(180/zoom,min(360-180/zoom,x)),-max(320/zoom,min(640-320/zoom,y)))
    d=t*245
    trip.sky(12)
    push(253-d*.036,295,0,.73,.73)
    p(white,'397698',3,-45,0,(0,-198),(102,-148,88,-44,58,0))
    p('42b3d3',None,0,-29,-6,(4,-173),(66,-128,67,-61,40,-6))
    for i in range(9):line(white,4,-28+i*4,-14-i*15,(43-i*2,-14-i*15))
    line(white,6,-46,0,(4,-220));line(white,6,-26,-148,(31,-148));pop()
    art.wash(290,77,'108bc0','39dfd2')
    for i in range(23):e((i*49-d*.16)%380,300+47*abs(sin(i*3)),8,1,white)
    trip.water(350,white);trip.water(357,'ffda8d');box(0,379,360,244,'cc6854')
    for y in (381,609):box(0,y,360,5,W)
    for i in range(5):box(126*i-d%126,475,62,4,W)
    for i in range(3):trip.palm(470*i-(d*.61)%470,389,.88)
    for i in range(3):kite((i*180-d*.03)%530-84,87+50*sin(i*7+t),.32,-.3)
    flight=6.92<=t<13.6
    dx=k((6.92,272),(7.7,184),(9,81),(10.4,208),(11.3,262),(12.6,133),(13.6,163))
    dy=k((6.92,487),(7.78,252),(9,208),(10.6,243),(11.8,195),(12.9,233),(13.6,304))
    if 4<t<13.6:
        tx,ty=(dx,dy) if flight else (b+57,487)
        q=k((4.2,0),(5.64,1))
        hx=k((4,485),(5.65,218),(6.92,221)) if not flight else dx-48+25*sin(t*4)
        hy=k((4,76),(5.65,259),(6.92,295)) if not flight else dy-134+11*sin(t*5)
        line(K,1.8,hx,hy,(hx-22,hy+65,tx-39,ty-27-(1-q)*350,tx,ty-(1-q)*350))
        kite(hx,hy,.92,.19*sin(t*7))
    elif t>=13.6:kite(116-(t-13.6)*193,210-(t-13.6)*83,.92,-.3)
    bike(a,ay,True,mood((2,'determined'),(4.3,'teasing'),(7.4,'suspicious'),(10,'amazed'),(13.5,'determined'),(14.7,'stunned'),(16,'smug'),(20,'laughing')),(.86,-.9 if 7<t<13 else .63),t>=13.6,(d+a)/62)
    bike(b,by,False,mood((2,'teasing'),(3.5,'determined'),(5.7,'proud'),(7,'curious'),(8.8,'alarmed'),(12.6,'determined'),(14.7,'amazed'),(16.88,'stunned'),(20,'laughing')),(.9 if t<11 else -.65,-.8 if t>7 else .26),t<6.92,(d+b)/62)
    if flight:trip.duck(dx,dy,.82)
    return s
if __name__=='__main__':
    for i in range(480):
        f=draw(i/24);sys.stdout.buffer.write(f.get_data())
