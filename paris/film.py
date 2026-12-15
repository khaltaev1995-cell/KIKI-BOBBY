"""Snowy Paris. Seconds on a vertical 360 x 640 stage."""
from .props import *

def draw(story,t,width=1080):
    def k(*keys):return track(t,*keys)
    def q(a,b):return ease(t,a,b)
    def pick(*beats):return next(v for end,v in beats if t<end)
    def cam(*cuts):return next((x,y,z) for end,x,y,z in cuts if t<end)
    def Kiki(x,y,z,mood,**kw):return player(story,t,'k',x,y,z,mood,**kw)
    def Bobby(x,y,z,mood,**kw):return player(story,t,'b',x,y,z,mood,**kw)
    d=0
    if story['paris']=='scarf':
        gust=q(.21,1.29)
        grab=q(4.25,5.09)
        release=q(6.21,7.08)
        hide=1-q(6.23,6.6)
        focus=cam((1.67,180,320,1.0),(3.12,266,393,1.92),(4.28,88,394,1.73),
                  (6.37,180,425,1.17),(8.56,180,335,1),(10.46,183,482,1.31),
                  (12.61,178,493,2.25),(14.77,180,434,1.32),(16.63,184,470,1.81),
                  (18.4,180,316,1.84),(20.98,180,382,1.04),(25,180,451,1.17))
        s=view(story,t,width,focus,d)
        snowman(180,418,t,.11*settle(t,.36)+.11*settle(t,17.73),17.4<t<17.98)
        if t<.245:
            loop(180,350,1.02,t)
        if t<1.38:
            for i in range(3):
                x=-154+470*t-37*i
                line('fffffa',1.5,x,313+19*i,(x+36,290+20*i,x+105,330+21*i,x+133,310+22*i))
        # Tug at the end by hand. Hide the free length behind the paw.
        kx=k((0,82),(3.92,85),(5.18,105),(6.14,94),(6.72,64),(8.4,84),(11,69),(12.41,69),(14.21,91),(15.51,72),(20,82))
        bx=k((0,277),(1.39,267),(1.6,282),(2.7,268),(4.34,284),(6.16,249),(6.91,290),(8.53,271),(12,287),(14.22,264),(16,276))
        tug=q(4.22,5.09)*(1-q(6.15,6.57))
        offer=q(12.36,13.29)*(1-q(14.42,15))
        hand=(kx+37+29*tug+28*offer,494-72*tug-8*offer)
        blizzard=leap(t,18.64,.68,28)
        km=pick((1.49,'stunned'),(4.21,'laughing'),(6.22,'determined'),(7.43,'stunned'),(9.6,'curious'),(12.75,'worried'),(15,'hopeful'),(18.57,'delighted'),(19.83,'stunned'),(24,'laughing'))
        bm=pick((1.15,'happy'),(3.4,'alarmed'),(6.34,'worried'),(8.01,'amazed'),(10.13,'curious'),(12.97,'sad'),(14.56,'hopeful'),(17.95,'thrilled'),(19.62,'stunned'),(24,'laughing'))
        tilt=.21*sin(17*t)*q(1.35,1.74)*(1-q(3.53,4.29))
        b=Bobby(bx,512,1.27,bm,tilt=tilt+.09*sin(4*t),hit=1.3 if t<7 else 19.21,
                look=(.67,.73 if 9.7<t<16.3 else -.52),jump=(6.28,.67,49) if t<17 else (18.64,.68,28),
                squeeze=1-.18*q(9.52,10.67)*(1-q(14.49,15.72)))
        sy=350+(b[1]-11-350)*gust-56*sin(gust*pi)
        if tug:hand=(hand[0],494+(sy-494)*tug)
        if offer:hand=(kx+44+12*offer,k((12.36,479),(12.65,543),(13.8,497),(14.45,497),(15,486)))
        a=Kiki(kx,516,1.3,km,gesture='giggle' if 2.21<t<4 else None,
               reach=hand if tug or offer else None,look=(.86,.57 if 10<t<16 else -.52),
               tilt=.12*sin(5*t)-tug*.31,hit=6.21 if t<16 else 19.19,
               squeeze=1-.15*offer,jump=(6.23,.62,33) if t<17 else (18.64,.68,28))
        sx=180+(b[0]-180)*gust
        if .24<=t<=6.21:
            left=sx-56+(hand[0]-(sx-56))*tug
            right=sx+54
            if t<1.29:
                left-=19*(1-gust);right+=16*(1-gust)
            ribbon(t,left,sy,right-left,tilt*.45,26,1-.96*gust)
            if tug>.8:m.paw(*hand,14,W)
            if t<1.23 and t>.3:powder(176,350,t,.32,.51,101)
        # The striped scarf drifts down beside a very cold duckling.
        if 6.21<t<14.37:
            fx=k((6.21,177),(6.95,96),(7.74,183),(8.57,257),(9.87,160),(10.48,153),(12.5,151),(13.5,165),(14.37,180))
            fy=k((6.21,sy),(7.1,224),(7.83,196),(8.76,267),(10.45,552),(12.5,552),(13.66,498),(14.37,496))
            ln=k((6.21,134),(7.64,127),(9.61,115),(10.35,86),(13.54,80),(14.37,51))
            angle=k((6.21,0),(6.93,1.12),(7.69,-.56),(8.73,1.06),(9.93,.25),(10.46,-.05),(12.4,-.05),(13.37,.53),(14.37,0))
            def fabric():
                ribbon(t,fx-ln*.5*cos(angle),fy-ln*.5*sin(angle),ln,angle,17+8*(1-release),.8*(1-q(9.6,10.5))+.22)
            if t<=9.09:fabric()
        if t>9.09:
            shiver=(1-q(13.89,14.56))
            dy=525+123*(1-q(9.09,10.03))
            push()
            m.c.rectangle(0,0,360,555);m.c.clip()
            dx=182+3*sin(43*t)*shiver
            up=leap(t,15.06,.71,48)+leap(t,20.01,.61,29)
            duck(t,dx,dy,.98,'sad' if t<14.16 else 'amazed' if t<15.29 else 'happy' if t<19.87 else 'laughing',
                 flap=.23+.67*(1-shiver),look=.8*sin(3*t),tilt=.09*sin(t*5),up=-.64,lift=up,hit=15.77)
            pop()
            if 9.09<=t<14.29:
                fabric()
                if offer>.42:m.paw(*hand,13,W)
            if t>=14.29:
                loop(dx,dy-up-24,.88,t)
            if 10<t<13.79:
                for side in (-1,1):
                    push(dx+side*53,474,.07*sin(t*38),side,1)
                    line('2661ab',2.4,1,-14,(6,-7),(0,0),(5,9));pop()
            if t>14.56:heart(179,409-30*q(14.56,15.92),sin(pi*q(14.56,16.34)),.22*sin(4*t))
        if 8.12<t<10.84:mound(183,607-46*q(8.12,9.21)+54*q(9.74,10.84),1.29)
        powder(176,551,t,9.6,.63)
        if 17.41<t<18.05:spark(206,295,14*sin(pi*q(17.41,18.05)))
        # Their friend's wink shakes the snow off his hat.
        if t>17.85:
            powder(177,254,t,17.86,.74)
            for j,(px,py) in enumerate([a,b]):
                u=q(18.03+j*.13,19.14+j*.12)
                z=1-q(20.31+j*.2,21.02+j*.19)
                if z:
                    mound(180+(px-180)*u,241+(py-51-241)*u-36*sin(pi*u),.95*z)
                powder(px,py-58,t,19.11+j*.12,.69)
            for j in range(3):heart(147+35*j,349-66*q(20.6,22.36),.73*sin(pi*q(20.28+j*.16,22.45)),.23*cos(j*4))
    else:
        # The duck turns Kiki's beret upside down and rides it like a sled.
        u=max(0,min(2.2,t-13.6))
        d=153*(min(t,13.6)+u-u**3/2.2**2+.5*u**4/2.2**3)
        speed=1-q(13.6,15.8)
        tx=k((0,98),(1.18,188),(2.42,165),(4.49,197),(6.72,220),(8.45,182),(10,152),(13.42,127),(14.5,143),(15.69,156),(16.45,141),(23,137))
        jump=leap(t,.1,.72,49)+leap(t,2.52,1.04,94)+leap(t,8.56,.86,48)+leap(t,12.26,.73,62)
        ty=462+speed*(13*sin(t*2.3)+4*sin(t*12))-jump
        roll=speed*(-.074+.08*sin(t*5))-.33*settle(t,15.29)
        focus=cam((1.46,166,338,1.12),(3.72,180,354,1.03),(5.31,126,314,1.37),
                  (7.31,96,488,1.75),(9.7,180,384,1.02),(11.27,198,371,1.34),
                  (14.69,180,373,1.03),(16.45,239,441,1.26),(17.88,182,357,1.03),
                  (19.4,152,322,1.09),(25,142,343,1.24))
        s=view(story,t,width,focus,d)
        if t<14.78:
            for j in range(7):
                x=390-(t*350+j*91)%493
                y=411+12*j
                line('fffefe',1.4,x,y,(x+20+7*sin(j),y))
        if 10.7<t<16.9:
            xf=405-102*(t-11.82)
            pennant(xf,453)
            line('ea4d79',3,xf,452,(xf-35,580))
        # A moving carriage with a separate bob and inertia for each passenger.
        shadow(tx,462,121,14,.51/(1+jump/27))
        push(tx,ty,roll)
        sled(0,0,.99)
        khead=Kiki(-53,-36,1.12,pick((2.54,'teasing'),(4.33,'stunned'),(6.47,'worried'),(8.61,'curious'),(11.5,'alarmed'),(14.08,'determined'),(16.5,'stunned'),(19.4,'amazed'),(24,'laughing')),
             face=1,tilt=.097*sin(t*6),look=(.8,.55 if 5<t<15 else -.55),sh=False,hat=t<2.79,
             squeeze=1+.046*sin(12*t)*speed,hit=3.56 if t<12 else 15.23)
        Bobby(50,-37,1.1,pick((3.9,'thrilled'),(6.33,'curious'),(8.57,'eager'),(11.84,'stunned'),(13.47,'determined'),(16.38,'alarmed'),(18.9,'curious'),(25,'laughing')),
             face=1,tilt=.13*sin(4*t),look=(.62 if t<4 or t>8 else -.83,.54 if t<17.1 else -.74),
             reach=(93,-71+4*sin(8*t)),hit=3.56 if t<12 else 15.28,sh=False)
        pop()
        if t<15.43:
            for j in range(14):
                h=(t*2.8+j*.179)%1
                r=4.8*(1-h)
                e(tx-87-68*h,ty-5-23*h-26*h*(1-h)+10*sin(j*7),r,r,ICE)
        for beat in (.82,3.56,9.42,12.99,15.56):powder(tx-39,ty-4,t,beat,.65,-71)
        # Local head position transformed into world space for the returning hat.
        hx=tx+khead[0]*cos(roll)-(khead[1]-48)*sin(roll)
        hy=ty+khead[0]*sin(roll)+(khead[1]-48)*cos(roll)
        dx=k((4.66,-45),(5.91,57),(6.4,81),(7.87,97),(9.14,128),(11.04,201),(12.4,220),(13.89,276),(14.78,321),(15.49,286),(16.62,278),(17.91,194),(18.84,90),(21,85))
        dx+=q(18,18.85)*(hx-dx)
        dy=536-18*q(10.41,12.07)+8*speed*sin(t*7)-leap(t,10.04,.71,44)-leap(t,12.27,1.07,91)
        flight=q(16.83,18.94)
        dy=dy*(1-flight)+hy*flight-leap(t,16.83,2.11,179)
        if t>=2.79:
            v=q(2.79,5.78)
            x=hx*(1-v)+dx*v-66*sin(pi*v)
            y=hy*(1-v)+dy*v-78*sin(pi*v)
            beret(x,y,1.14-.16*flight,.12+pi*q(2.79,5.76)+pi*q(16.93,18.88)+.1*sin(t*6))
        if t>4.75:
            fx=dx-61*(1-q(5.38,6.55))
            fy=dy+4-leap(t,17.09,1.67,44)+19*(1-q(5.58,6.56))-leap(t,5.62,.92,65)
            z=.76-.12*flight
            if t<16.9:shadow(dx,546,53,6,.47)
            duck(t,fx,fy,z,'happy' if t<10.4 else 'amazed' if t<14 else 'smug' if t<16.8 else 'laughing',
                 flap=.61+.35*sin(8*t),tilt=.1*sin(6*t),run=1-q(5.6,6.56),look=sin(4*t),sh=False,hit=6.54 if t<16 else 18.93)
        if 6.53<t<16.4:
            for j in range(8):
                a=(t*2.95+.23*j)%1
                r=(1-a)*4
                e(dx-26-63*a,dy-12*sin(3.14*a),r,r,ICE)
        powder(dx,dy,t,6.56,.38)
        powder(hx,hy,t,18.99,.44)
        if t>14.3:
            for j in range(21):
                f=(t-14.32-.05*j)/1.8
                if 0<f<1:
                    push(298+173*f*sin(j*8),445+150*f-4*f*(1-f)*(94+84*abs(sin(j))),f*(j+4))
                    panel(-3,-6,6,12,2,(RASP,SUN,TEAL,MILK)[j%4]);pop()
        if t>19:
            for j in range(4):
                spark(114+83*cos(j*1.61),238+65*sin(j*1.61),6+5*sin(t*6+j))
            heart(177,256-45*q(19.37,21.92),.93*sin(pi*q(19.13,22.49)),-.2)
        for j in range(5):
            x=644+805*j-d*1.66
            if -130<x<494:mound(x,627,1.19)
    for i in range(9):
        x=(48+91*i-d*1.23)%523-83
        e(x,649+12*sin(i*5),85,37+12*sin(i),ICE)
    finish(t,d)
    return s
