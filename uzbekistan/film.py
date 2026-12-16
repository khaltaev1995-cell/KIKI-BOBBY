"""Both Uzbekistan reels share the stage, camera, cast and cue format."""
from .tea import *
from .city import park
from scooter.art import parasol

def draw(story,t,width=1080):
    def k(*pairs):return track(t,*pairs)
    def pick(*beats):return next(val for end,val in beats if t<end)
    def cam(*shots):return next((x,y,z) for end,x,y,z in shots if t<end)
    res=3 if width>=720 else 2
    if story['uzbekistan']=='tea':
        focus=cam((1.4,180,373,k((0,1.62),(.8,1.12))),
                  (3.56,180,333,k((1.4,1),(3.56,1.12))),
                  (4.8,258,335,1.75),(5.91,100,346,1.82),
                  (7.73,180,351,1.07),(9.3,k((7.9,136),(8.7,215)),395,1.78),
                  (11.1,169,386,k((9.3,1.41),(11.1,1.81))),
                  (12.8,180,325,1),(14.25,180,365,2.12),
                  (16.9,180,348,k((14.25,1.03),(16.3,1.39))),
                  (17.62,180,383,1.94),(20.05,180,338,1.045),
                  (21.29,180,383,1.66),(24,180,373,1.62))
        s=init(t,width,focus)
        paste(garden(res),res)
        for x in (70,287):lantern(x,92,.8,t)
        for i in range(14):
            x=180+107*sin(i*23+t*.51)
            y=262-(i*37+t*14)%175
            spark(x,y,2.6*sin(t*2+i*9))
        sip=k((2.11,0),(2.79,1),(3.48,1),(3.73,.69),(4.53,0),
              (16.95,0),(17.81,1),(18.06,1),(18.4,0))
        offer=k((14.35,0),(15.36,.63),(15.88,.74),(16.14,1),(16.83,1),(17.78,0))
        tip=k((9.88,0),(10.46,1),(10.55,1),(11.23,0))
        recoil=sum(leap(t,a,.51,1) for a in (.12,3.53,6.39,8,11.1,20.3))
        lean=k((.1,0),(1.67,.7),(2.54,0),(4.62,0),(5.41,.65),(6.46,.42),
               (7.45,.9),(8.08,0),(10.72,1),(11.38,0),(14.3,.34),(16.12,1),(17.89,0),(19.84,.61),(20.6,0))
        x0=k((0,180),(6.36,180),(6.98,144),(7.88,144),(8.65,220),(8.95,180))
        hops=sum(leap(t,a,d,h) for a,d,h in [(.04,.45,24),(3.46,.37,16),(6.3,.39,12),(7.88,.44,19),(8.44,.53,12),(21.98,.4,15)])
        cups=[]
        for tag,side in [('k',1),('b',-1)]:
            cat=tag=='k'
            x=180-side*(94+7*recoil-11*lean)
            y=(423 if cat else 432)+9*lean-18*recoil
            px=180-side*((96 if cat else 94)-59*offer-(6 if cat else 17)*sip)
            py=404-(24 if cat else 41)*sip+11*offer-5*recoil*sip
            mood=pick((.1,'proud'),(1.36,'stunned'),(2.15,'suspicious'),(3.5,'relieved'),
                      (4.54,'amazed'),(6.35,'curious' if cat else 'determined'),(7.11,'alarmed'),
                      (7.92,'teasing' if cat else 'worried'),(9.2,'nervous'),(11.11,'focused'),
                      (12.13,'stunned'),(13.71,'delighted'),(14.66,'laughing'),(16.22,'shy' if cat else 'hopeful'),
                      (17.66,'thrilled'),(18.38,'relieved'),(19.91,'happy'),(20.76,'amazed'),(21.39,'laughing'),(24,'curious'))
            gaze= .24 if 11.21<t<12.5 else .8
            reach=None
            if cat and tip>0:reach=(115+37*tip,395-24*tip)
            elif sip+offer>.06:reach=(px-20*side,py+7)
            hero(story,t,tag,x,y,1.34 if cat else 1.32,mood,sh=False,squeeze=.955,
                 look=(.66+.24*sin(t*3.8)-.49*sip,gaze),reach=reach,
                 tilt=.17*lean-.21*recoil+.059*sin(5*t)-.14*sip,closed=sip**7)
            cups.append((px,py,side))
        table()
        for x,y,side in cups:
            shadow(180-side*95,420,25,4,.37-.24*min(1,sip+offer))
            if sip+offer>.06:m.paw(x-20*side,y+7,12,W)
            cup(x,y,1.01,-side*sip*.17)
        shadow(x0,451,53,7,.54)
        if hops>0:
            for j in (-1,1):
                line(INK,5,x0+j*8,448-hops,(x0+j*11,448))
                line("ff9123",2.7,x0+j*8,448-hops,(x0+j*11,448))
                e(x0+j*11,448-abs(4*sin(t*29+j)),8,4,'ff9123',INK,1.5,r=j*.15)
        # The duck comes up under the bowl, then wears it as a hat.
        rise=k((11.07,0),(11.33,1),(20.34,1),(20.56,0))
        jump=leap(t,11.18,.85,39)+leap(t,13,.31,8)+leap(t,13.31,.36,13)+leap(t,19.85,.6,21)
        if rise>0:
            push(180,449,0,1,.39+.61*rise)
            m.c.translate(-180,-449)
            face=1 if 12.8<t<14.21 or 17<t<19.46 else -1
            duck(t,180,449,.76,pick((12.49,'amazed'),(13.64,'smug'),(15.42,'happy'),
                 (17.5,'laughing'),(19.59,'wink'),(24,'happy')),face,.08+.62*min(1,jump/12),.13*sin(5*t),
                 lift=jump,hit=12.06,sh=False)
            pop()
            small=k((14.4,0),(14.82,1),(19.63,1),(20.21,0))
            if small>.01:
                h=k((15.25,0),(16.18,23),(16.78,23),(17.98,22),(18.4,0))
                cup(180,443-h,.61*small,.052*sin(12*t))
            glint(180,383,t,11.39)
            glint(180,402,t,16.12)
        high=leap(t,11.07,1.18,130)+leap(t,19.91,.67,64)
        rock=.13*sin(t*29)*min(1,hops/5)+.11*rise*sin(5*t)+.35*sin(6*t)*high/130
        kosa(x0,452-hops-71*rise-high-jump*.49,1.01-.36*rise,rock)
        if tip>.84:rays(140,388,t)
        if .08<t<.62 or 3.47<t<3.91 or 7.9<t<8.35:rays(x0+51,417-hops,t)
        for j in range(3):
            u=clamp((t-16.35-.27*j)/2.05)
            heart(180+47*sin(j*2.6+u),343-117*u,.77*sin(pi*u),.23*sin(j+5*u))
    else:
        focus=cam((2.72,180,330,k((0,1.12),(.87,1))),
                  (4.1,236,367,1.44),(6.26,180,340,1.035),
                  (7.17,95,389,1.79),(7.77,180,320,1),
                  (8.31,254,375,1.83),(10.94,180,320,1),
                  (12.18,125,447,1.74),(13,186,395,1.21),
                  (14.02,180,333,1.09),(15.1,244,414,1.54),
                  (16.45,177,447,k((15.1,1.52),(16.39,2.24))),
                  (18.95,180,320,1),(20.12,180,415,1.35),(24,180,326,1.008))
        s=init(t,width,focus)
        # Integral of a trapezoidal walk velocity. The camera and feet share distance.
        v=1-ease(t,4.53,5.44)+ease(t,20.02,20.8)
        def ramp(a,b):
            u=clamp((t-a)/(b-a))
            return (b-a)*(u**3-.5*u**4)+max(0,t-b)
        d=149*(t-ramp(4.53,5.44)+ramp(20.02,20.8))
        park(story,t,res,d)
        for tag in ('k','b'):
            cat=tag=='k'
            face=1 if cat or t<5.14 or t>=20.36 else -1
            x=(85 if cat else 262)+v*(10*sin(2.54*t+2*cat)-9)
            y=(503 if cat else 491)+v*7*sin(t*1.8+cat)
            if cat:
                jump=pick((4,(1.7,.5,22)),(8,(6.38,.74,52)),(14,(9.24,.75,69)),(24,(16.57,.84,57)))
            else:
                jump=pick((4,(3,.77,42)),(7,(4.93,.47,35)),(9.66,(7.83,.79,64)),
                          (14,(10.18,.66,55)),(19,(16.58,.8,51)),(24,(20.16,.44,29)))
            mood=pick((.45,'eager'),(1.54,'amazed'),(2.75,'delighted'),(4,'thrilled'),(5.29,'happy'),
                      (6.45,'smug' if cat else 'curious'),(7.66,'proud' if cat else 'amazed'),
                      (9.04,'amazed' if cat else 'determined'),(10.91,'thrilled'),(11.65,'laughing'),
                      (13.15,'curious'),(14,'stunned'),(15.42,'hopeful' if cat else 'worried'),(16.47,'focused'),
                      (17.53,'stunned'),(18.94,'delighted'),(19.67,'bracing'),(20.52,'laughing'),(24,'happy'))
            glance=k((0,-.1),(.57,-.95),(3.95,-.61),(5.43,.2),(6.91,-.79),(10.95,-.8),(11.77,.86),(16.36,.87),
                     (17,-1),(18.4,-.74),(19.5,.7),(20.8,.2),(22.3,-.51))
            hero(story,t,tag,x,y,1.26 if cat else 1.29,mood,face=face,phase=d/94+.31*cat,run=.55*v,
                 jump=jump,look=((.62 if cat or face<0 else -.41),glance),
                 tilt=.19*glance+.071*sin(6*t+cat)+.14*sin(26*t)*(19.16<t<20.04))
        dx=k((11.32,-51),(12.62,181),(19.96,181),(22.5,173))
        run=leap(t,11.34,1.29,1)+ease(t,20,20.64)*.9
        lift=leap(t,12.92,.48,24)+leap(t,16.23,.64,54)+leap(t,18.33,.48,14)
        if t>11.31:
            duck(t,dx,532,.94,pick((13.41,'happy'),(14.83,'worried'),(16.29,'smug'),(17.7,'amazed'),(20.33,'wink'),(24,'happy')),
                 1,.31+.28*cos(15*t)+.22*run,.13*sin(t*6),run,lift,up=-.45,hit=16.89)
        if 13.09<t<13.41 or 16.28<t<16.74:rays(dx+36,475-lift,t)
        glint(180,234,t,16.46)
        if t>18.27:
            u=ease(t,18.27,18.72)
            hy=526-111*u-lift+2*sin(8*t)
            line(INK,5,dx-27,hy,(dx-27,505),(dx-21,511,dx-17,510,dx-16,501))
            line('ffb632',2.5,dx-27,hy,(dx-27,505),(dx-21,511,dx-17,510,dx-16,501))
            parasol(dx-15,hy,.76*u,t,RED,.081*sin(5*t))
        for j in range(44):
            u=(t-18.51-.64*(j*19%47)/47)/.77
            if 0<u<1:
                x=180+sin(9*j)*153*u
                y=172+u*u*234
                e(x,y,2.61,5.3,'57d9ff',NAVY,1,r=-.43*sin(j*9))
                e(x,y-1,1,2,MILK)
            if 1<u<1.32 and j%2:
                spark(180+sin(9*j)*153,402,6*sin((u-1)*pi/.32))
    return endframe(s,t)
