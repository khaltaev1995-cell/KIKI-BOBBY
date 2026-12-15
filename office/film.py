"""Local chapter time in seconds, positions in landscape stage units."""
from .props import *

def flash(t,a):
    if a<=t<a+.4:veil('fffdee',.99*(1-(t-a)/.4)**2)

def forearm(x,y,tx,ty,cat=True):
    # Keep the near forearm above the paper tray and the camera body.
    h=-7 if cat else -12
    mx=(x+tx)*.5
    for col,width in ((K,23 if cat else 22),(A if cat else G,16 if cat else 16)):
        line(col,width,x,y,(mx,y+h,mx,ty+h,tx,ty))
    m.paw(tx,ty,16 if cat else 15,W)

def rays(x,y,t):
    for i in range(3):
        a=-1.23+i*.54
        push(x,y,a)
        r=16+3*sin(t*19)
        line(INK,6,r,0,(r+14,0))
        line('ffec54',3,r,0,(r+14,0))
        pop()

def draw(n,t,w=1920):
    s=start(t+15*n,w)
    def tr(*pairs):return track(t,*pairs)
    def q(a,b):return ease(t,a,b)
    def at(*pairs):return next(value for end,value in pairs if t<end)
    def act(tag,*args,**kwargs):return actor(n,t,tag,*args,**kwargs)
    def cam(*shots):
        end,x,y,z=next(shot for shot in shots if t<shot[0])
        z*=1+.017*(1+sin(2.36*t))
        cx=min(640-320/z,max(320/z,x))
        cy=min(360-180/z,max(180/z,y))
        m.c.translate(320,180);m.c.scale(z,z);m.c.translate(-cx,-cy)
        return cx
    def bg(kind,x=320,move=0):
        background(kind,t,3 if w>=1200 else 2,move+.063*(320-x))
    push()
    if n in (0,1):
        # First print, then an impostor and a flood of portraits.
        first=n==0
        if first:
            x=cam((1.03,278,203,2.18-.83*q(.23,.94)),(2.48,310,181,1),(4.22,484,138,1.76),
                  (6.12,193,172,1.7),(7.45,313,246,2),(9,287,190,1.11),
                  (10.57,477,134,1.91),(12.55,185,172,1.65),(16,324,178,1.01))
            a=tr((0,0),(.27,1),(.56,0),(5.32,0),(5.56,1),(5.87,0))
            buzzing=q(.28,.4)*(1-q(8,8.3))
            km=at((.84,'focused'),(3.8,'teasing'),(5.57,'smug'),(7.48,'curious'),(16,'stunned'))
            bm=at((1.45,'curious'),(2.63,'proud'),(4.2,'thrilled'),(7.6,'happy'),(10.47,'stunned'),(12.04,'worried'),(16,'laughing'))
            arm=tr((0,1),(.48,1),(.97,0),(4.6,0),(5.35,1),(5.72,1),(6.28,0))
            kx=185+12*arm-9*settle(t,8.13)
            bx=497+14*settle(t,8.31)
        else:
            x=cam((1.36,490,150,1.66),(3.62,325,169,1),(5.65,175,168,1.67),(6.68,310,180,1.03),
                  (8.05,358,201,1.89),(9.47,320,233,1.62),(12.4,320,185,1),(13.53,489,130,1.71),(16,317,177,1))
            a=abs(sin((t-6.32)*8.5))**2*q(6.25,6.54)*(1-q(8,8.3))
            buzzing=q(6.37,6.55)
            km=at((4.13,'smug'),(6.1,'laughing'),(8.49,'suspicious'),(10.11,'stunned'),(16,'terrified'))
            bm=at((1.08,'focused'),(2.74,'terrified'),(4.72,'curious'),(6,'teasing'),(8.1,'determined'),(9.4,'proud'),(12,'stunned'),(16,'terrified'))
            kx=184+18*sin(8*t)*(1-q(3.7,4.5))
            bx=489-52*q(5.75,6.44)+54*q(8.16,8.82)
            arm=0
        bg(0,x)
        pawx=186+84*arm
        pawy=tr((0,176),(.19,186),(.25,192),(.42,192),(.63,165),(1.21,277),(4.57,277),(5.21,163),(5.55,192),(5.74,192),(6,162),(6.41,260))+7*a
        if not first:pawy=265
        ba=q(5.75,6.42)*(1-q(8.03,8.63)) if not first else 0
        by=253-67*ba+9*a*ba
        px=bx-59-27*ba
        face=act('k',kx,271,1.51,km,tilt=.12*sin(t*6)+.19*arm,look=(.85,.49 if arm or t>5 else -.34),
                  hit=8.11 if first else 4.05,reach=(pawx,pawy) if arm or first and t<1.2 else None,
                  jump=None if first else (9.36,.6,37),sh=False,gesture='giggle' if km=='laughing' else None)
        act('b',bx,270,1.48,bm,look=(.65,.09 if bm not in ('proud','thrilled') else -.25),
            tilt=.16*sin(4*t)+.12*ba,reach=(px,by) if ba else None,jump=(2.61,.6,28) if first else (1.19,.66,44),
            hit=8.31 if first else 9.59,sh=False)
        desk();computer(43,292,.78);keys(174,302,.87,t)
        push(310,301)
        printer(0,0,1,t,a,buzzing,first);pop()
        if arm:
            forearm(kx+35,238,pawx,pawy)
        if ba:
            forearm(bx-30,205,px,by,False)
        pencils(606,318,1.04);mug(458,312,.86)
        if first:
            if t<.7 or 5.43<t<5.98:rays(289,178,t)
            f=q(6.02,7.19)
            v=q(7.19,8.12)
            fx,fy=face
            if f:
                photo('b',310+(fx-310)*v,262+29*f+(fy-291)*v-leap(t,7.19,.93,102),.51*f+.55*v,-.05*f+v*(pi*2+.12)+.16*settle(t,8.14),.42+.58*v)
            if 8.12<=t<8.69:rays(261,110,t)
            if 8.69<t<9.77:rays(515,51,t)
        else:
            v=q(3.61,4.63)
            if v<1:photo('b',face[0]+17*v,face[1]+269*v,1.06,.07+.23*sin(t*8)+2*v)
            for i in range(24):
                d=t-8.24-.238*i
                if not 0<d<2.55:continue
                u=d/2.55
                fx=310+(-1 if i%2 else 1)*u*(236+177*sin(4*i))
                fy=262+163*u-(226+74*sin(12*i))*sin(u*pi)
                photo('b',fx,fy,(.31+.25*u)*clamp(d*5),u*(5+3*sin(i)),.74+.24*sin(d*7+i))
            if 9.08<t<9.82:rays(260,103,t)
            if t>13.84:photo('b',316,199-56*sin((t-13.84)*4),.41+4.2*q(13.84,14.98),.23*sin(5*t))

    elif n==2:
        # Race along the windows. Tracking speed differs for glass, props and wheels.
        cx=tr((0,305),(3.4,397),(6.3,323),(9.1,395),(10.56,496),(11.54,475))
        kx=tr((0,-34),(2.5,156),(5.87,114),(8.73,186),(10.71,247),(11.83,222))
        dx=tr((0,547),(3.6,497),(6,523),(9.5,491),(11.78,331))
        dy=tr((0,132),(1.4,85),(3,151),(5,92),(6.4,49),(8,144),(9.73,77),(11.1,116),(12.6,228),(13.6,243))
        x=cam((1.86,cx,163,1.47),(4.1,320,175,1.01),(5.42,dx,dy+30,1.71),
              (6.5,cx,161,1.59),(7.65,kx,204,1.53),(10.99,320,180,1),(12,461,212,1.25),(16,334,231,1.79))
        run=1-q(10.04,11.28)
        d=t-10.04 if t>10.04 else 0
        dist=(min(t,10.04)+(d-1.24*(d/1.24)**3+.62*(d/1.24)**4 if d<1.24 else .62))*239
        bg(1,x,-102+.073*dist)
        for i in range(6):
            u=733+475*i-dist
            if -110<u<710:
                if i%2:shelf(u,161,.83)
                else:plant(u,303,1.25)
        chair(cx,317,1,dist/10)
        act('b',cx+8,231,1.26,at((4,'eager'),(6,'determined'),(9,'thrilled'),(11.23,'alarmed'),(16,'curious')),
            face=1 if t<10.93 else -1,tilt=.18*sin(4*t),hit=10.7,roll=.095*sin(5*t)*run,
            jump=(4.61,.77,51),reach=(cx+86,164+20*sin(6*t)) if t<9.5 else None,sh=False)
        chair(cx,317,1,dist/10,True)
        act('k',kx,332,1.36,'determined' if t<10.2 else 'curious',run=run,phase=dist/110,hit=11,
            jump=(6.76,.82,73),roll=.079*run,look=(1,-.58))
        if t>9:
            duck(t,329+411*(1-q(8.98,10.68)),320,1.02,'stunned' if t<12.9 else 'curious',flap=.42,up=-.8,hit=12.63)
        photo('b',dx,dy,.56-.16*q(10,13),.56*sin(5*t)*(1-q(11.4,13))-.08,.69+.31*cos(5*t)**2 if t<11.1 else 1)
        if t<.66:photo('b',316+740*q(0,.66),242,4.61,.04+t)
        for j in range(4):
            u=940+875*j-dist*1.46
            if -115<u<755:plant(u,517,2.3)

    elif n==3:
        x=cam((1.8,323,239,1.81),(4.58,317,151,1.13),(6.76,320,257,2.3),(8.25,321,198,1.08),
              (10.26,394,236,1.52),(11.9,209,154,1.55),(13.25,302,216,1.14),(16,321,246,1.75))
        bg(2,x)
        board()
        kx=tr((0,106),(4,116),(6.7,168),(9.8,194),(12,176),(14.9,199))
        bx=tr((0,579),(3.4,543),(5.8,494),(8.4,451),(10,461),(15,449))
        act('k',kx,316,1.32,at((4.6,'happy'),(10.8,'worried'),(11.95,'curious'),(16,'delighted')),
            look=(.85,.49 if t>4 else -.65),run=.4*q(3,4)*(1-q(6,7)),tilt=-.19+.23*sin(t*2.8),jump=(12.14,.56,42))
        v=q(7.52,8.46)*(1-q(9.86,10.53))
        act('b',bx,317,1.22,at((4,'happy'),(8.2,'worried'),(11.7,'hopeful'),(16,'thrilled')),
            reach=(bx-52-53*v,284-56*v) if v else None,squeeze=1-.17*v,look=(.79,.39),tilt=-.21*v+.13*sin(3*t),run=.38*q(2,3)*(1-q(6,7)))
        duck(t,321,319,1.01,at((2.76,'curious'),(9.7,'sad'),(12.36,'amazed'),(16,'happy')),tilt=-.17*sin(3*t),
             flap=.15+.68*q(11.8,13),lift=leap(t,13.19,.65,36),look=sin(3*t),up=-.83,hit=13.84)
        photo('b',331+54*q(.23,1.7),245+70*q(.23,1.7),.4-.11*q(.23,1.7),-.08+.33*q(.23,1.7),1-.71*q(.8,1.7))
        if 5.5<t<7.94:
            u=q(5.5,7.94)
            e(308,271+36*u,3*u,6*u,SKY,'397bca',.65)
        if 11.17<t<12.97:
            # A camera-shaped thought, then a match cut to the real camera.
            f=q(11.17,11.6)
            e(230,141,8*f,8*f,MILK,INK,1.4)
            e(277,101,57*f,52*f,MILK,INK,2)
            if f>.01:camera(277,144,.43*f,1)
            spark(315,77,10*f)
        if t>13.35:
            heart(323,184-35*q(13.35,14.98),q(13.35,13.64)*1.31,.16*sin(6*t))

    elif n==4:
        x=cam((1.18,320,175,1.73),(3.42,320,180,1),(5.22,494,174,1.46),
              (7.64,320,141,1.11),(9.47,315,256,1.87),(11.62,225,153,1.42),(13.26,344,196,1.69),(16,318,178,1))
        bg(3,x)
        kx=tr((0,162),(1.44,110),(3.06,196),(5.4,164),(8.7,150),(10.72,203),(13.37,179),(15,199))
        bx=tr((0,729),(3,494),(4,524),(6.3,461),(9.5,529),(12.8,458),(15,465))
        bunting(t,q(3.4,4.68))
        balloons(t,q(4.75,6.7)+.055*settle(t,6.7))
        act('b',bx,315,1.52,at((2.95,'eager'),(4.58,'focused'),(9,'thrilled'),(16,'happy')),tilt=.15*sin(t*4),
            look=(.53,-.7 if t<6.7 else .29),jump=(3.48,.92,69),run=.93*(1-q(2.43,3.05)),hit=3.02)
        camx=tr((0,320),(1.94,260),(3.26,330),(4,320))
        a=q(10,10.78)*(1-q(11.39,12))
        act('k',kx,319,1.42,at((3.09,'determined'),(5,'happy'),(7.9,'teasing'),(11,'focused'),(16,'thrilled')),
            run=.65*(1-q(2.72,3.17)),jump=(10.42,.92,91) if t<11.95 else (12.1,.68,48),hit=3.29,tilt=.18*sin(t*4),look=(.76,-.43),
            reach=(kx+65+7*a,281-151*leap(t,10.42,.92,1)) if a else None)
        dx=tr((0,-102),(6,-81),(7.6,180),(8.23,303),(9,338),(10,436),(12,397),(15,318))
        if t<7.47:duck(t,dx,321,.87,'happy',flap=.43,run=1)
        push(camx,316,0,-1,1);camera(0,0,1.08,1 if t>10.78 and int(t*6)%2 else 0);pop()
        if a>.78:forearm(kx+34,287-91*leap(t,10.42,.92,1),kx+65+7*a,281-151*leap(t,10.42,.92,1))
        if t>=7.47:duck(t,dx,338,.87,'amazed' if t<11 else 'happy',flap=.8,run=1-q(8,9),lift=leap(t,8.17,.68,38),up=-.7,hit=8.85)
        if t>11:
            for j in range(4):
                u=q(11+j*.82,11.58+j*.82)
                if 0<u<1:spark(319,186,37*sin(u*pi))


    elif n==5:
        # First attempt: the viewfinder is too high for the little duck.
        x=cam((2.2,321,186,1),(4.81,320,132,1.37),(7.23,320,182,1),
              (8.83,462,148,1.78),(10.45,318,255,2.09),(12.2,225,183,1.41),(16,320,206,1.1))
        bg(3,x)
        bunting(t);balloons(t)
        kx=tr((0,174),(1.7,220),(5,220),(8.7,135),(10.32,183),(13.05,221))
        bx=tr((0,459),(2,409),(5,409),(7.3,514),(10.1,491),(12.2,438),(15,420))
        dx=320+28*sin(4*t)*(1-q(1.45,2.09))
        examine=q(6.95,8.14)
        act('k',kx,294,1.59,at((1.6,'proud'),(4.98,'delighted'),(7,'thrilled'),(10.1,'worried'),(12.74,'hopeful'),(16,'happy')),
            look=(.19+.74*examine,-.16+.91*examine),tilt=.15*sin(3*t),squeeze=1-.21*q(9.86,11.25),
            run=.57*(1-q(1.03,1.63)),reach=(267,245) if t>12.18 else None)
        act('b',bx,296,1.56,at((2,'happy'),(6.9,'thrilled'),(8.65,'stunned'),(11.8,'worried'),(16,'determined')),
            look=(.17+.67*examine,-.13+.81*examine),tilt=-.16+.09*sin(t*4),
            squeeze=1-.28*q(10.82,12.8),hit=7.29,run=.48*q(4.65,5.1)*(1-q(6,6.7)))
        up=leap(t,1.44,.56,43)+leap(t,2.61,.63,50)+leap(t,3.49,.63,63)+leap(t,4.93,.7,63)
        duck(t,dx,340,.81,at((4.84,'happy'),(6.94,'amazed'),(10.81,'sad'),(16,'curious')),
            tilt=.18*sin(4*t),flap=.18+up/50,lift=up,up=-.64,look=.46*sin(t*3),hit=5.64)
        if 2.2<=t<4.81:
            pop();push();corners(int((t-2.2)*1.25))
        if 4.77<t<9.18:
            r=q(4.77,5.19)
            a=q(6.23,7.41)
            b=q(8.1,9.18)
            photo('miss',320+49*a,178+93*a+184*b,(1.58-.86*a)*r,-.12+.1*r-.06*a-.41*b)
            if 6.62<t<7.26:rays(370,215,t)
        if 9.42<t<10.36:
            e(308,299+14*q(9.42,10.36),2.61,4.2,SKY,INK,.51)
        if 12.95<t<14.59:
            rays(451,124,t)
            spark(458,121,15*sin((t-12.95)*pi/1.64))
        flash(t,4.67)

    elif n==6:
        x=cam((1.78,413,224,1.39),(3.79,321,229,1.13),(5.79,347,186,1.07),
              (7.48,393,111,1.62),(10.13,320,178,1.01),(12.05,320,180,1),(16,320,175,1.04))
        bg(3,x);bunting(t);balloons(t)
        kx=tr((0,202),(2,175),(4.9,158),(7.8,227),(9,239),(10.02,239),(11.93,120),(15,123))
        bx=tr((0,433),(2,417),(5,401),(7.9,383),(9.8,383),(12.8,499))
        crouch=tr((0,.8),(.87,.94),(1.42,.76),(2.2,.93),(3.39,.72),(4.5,.81),(5.32,.71),(6.36,1),(10,1),(12,.91))
        bhead=act('b',bx,308,1.35,at((.89,'focused'),(3.15,'hopeful'),(5.42,'bracing'),(6.73,'stunned'),(10,'thrilled'),(16,'delighted')),
            tilt=.08*sin(5*t),squeeze=crouch,hit=5.19,look=(.43,-.76 if t>4.5 else .56))
        act('k',kx,306,1.44,at((2.39,'curious'),(4.05,'eager'),(6.28,'amazed'),(9.92,'delighted'),(16,'happy')),
            tilt=.11+.1*sin(t*5),jump=(6.37,.65,44),look=(.71,-.55 if t>4 else .35),run=.54*q(4.98,5.3)*(1-q(6.2,7.4)),
            reach=(309,254) if 7.69<t<10.09 else None)
        u=q(4.14,5.21)
        dx=(289+15*sin(t*6))*(1-u)+(bx+3)*u
        top=bhead[1]-(308-bhead[1])*.46
        y=329*(1-u)+top*u
        duck(t,dx,y,.91,at((2.25,'curious'),(5.18,'amazed'),(6.6,'stunned'),(9.48,'happy'),(16,'laughing')),
            tilt=.1*sin(6*t),face=-1 if t>=5.65 else 1,flap=.35+.61*q(3.2,4.09),sh=t<4.83,
            lift=leap(t,2.17,.56,38)+leap(t,4.14,1.06,81),up=-.37 if t<4.2 else .11,hit=5.21)
        if 4.45<t<5.68:
            for j in range(5):
                spark(372+72*cos(j*1.2),133+53*sin(j*1.2),10*sin((t-4.45)*pi/1.23))
        if 7.48<t<10.13:
            pop();push();corners(int((t-7.48)*1.28))
        if t>=10.1:
            u=q(10.1,10.54)
            k=q(11.6,13.1)
            photo('all',320,178+28*k,u*(1.65-.67*k),.12-.19*u+.09*k)
            for j in range(12):
                a=t*2+j*5
                spark(320+(164-56*k)*cos(a),177+28*k+(121-37*k)*sin(a),8+5*sin(7*t+j))
            for i in range(5):
                f=((t-10)+i*.7)%2/2
                heart(167+i*77+16*sin(8*f+i),348-340*f,.68*sin(f*pi),.22*sin(8*f))
        flash(t,9.96)
    elif n==7:
        if t<5.33:
            x=cam((2.35,320,124,1.87-.37*q(.41,2.31)),(4.12,320,184,1),(6,321,240,1.78))
            bg(4,x);board(True)
            act('k',151,325,1.32,'delighted',look=(.84,-.49),tilt=.14*sin(4*t),jump=(2.55,.67,39))
            act('b',488,326,1.24,'happy',look=(.69,-.61),tilt=-.17*sin(4*t),jump=(3.26,.62,34))
            duck(t,320,330,1.08,'happy' if t<4 else 'smug',flap=.91,tilt=.2*sin(3*t),lift=leap(t,2.83,.72,59),look=sin(4*t),up=-.59,hit=3.57)
            for j in range(3):spark(205+112*j,54+j*17,6+6*sin(6*t+j))
            heart(319,195-45*q(2.1,4.09),1.09*sin(pi*q(2.1,4.09)))
        else:
            x=cam((6.49,318,184,1),(7.88,313,177,1.87),(9.66,306,215,1.27),
                  (11.05,131,155,1.73),(12.25,507,138,1.66),(16,316,174,1.02))
            bg(4,x)
            k=act('k',147,271,1.49,at((6.8,'curious'),(9.32,'stunned'),(12.5,'terrified'),(16,'laughing')),
                  look=(.86,.03),tilt=.14*sin(t*4),hit=9.63,sh=False)
            b=act('b',497,271,1.42,at((7.1,'happy'),(11.98,'stunned'),(16,'laughing')),
                  look=(.86,.07),tilt=-.16*sin(t*4),hit=9.91,sh=False)
            desk();keys(144,313,.94,t);pencils(589,314,.95);mug(47,302,.9)
            press=q(6.94,7.04)*(1-q(7.21,7.44))
            printer(313,303,1,t,press,q(7,7.3)*(1-q(9.55,10.17)))
            duck(t,313+39*q(6.13,7.02),312-112*q(6.13,7)+7*press,.99,'smug' if t<8.04 else 'laughing',
                 flap=.84,tilt=.15*sin(4*t),lift=leap(t,6.13,.88,89)+leap(t,12.33,.59,38),hit=7.02,sh=t<6.45)
            for j,(fx,fy) in enumerate((k,b)):
                a=8.04+.32*j
                u=q(a,a+1.56)
                d=q(12.22+.3*j,13.09+.3*j)
                if t>a and d<1:
                    photo('d',313+(fx-313)*u+(j*2-1)*22*d,263+(fy-263)*u-leap(t,a,1.56,87)+310*d,
                          (.44+.55*u)*q(a,a+.38),(2*j-1)*(.14+pi*2*u+d))
            if 9.51<t<10.17:rays(232,108,t)
            if 12.27<t:
                for j in range(21):
                    u=(t-12.27)/2.64
                    x=320+u*(389*sin(j*3.87))
                    y=205+121*u-4*u*(1-u)*(127+99*abs(sin(6*j)))
                    spark(x,y,8*sin(pi*u),[MILK,'fff230','ff69ab'][j%3])
                heart(318,106-34*q(12.88,14.94),1.33*q(12.88,13.41),.17*sin(6*t))
    else:
        raise ValueError(n)
    pop()
    finish(t)
    return s

