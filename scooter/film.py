"""Twelve continuous chapters. No captions or external artwork."""
from math import sin,cos,pi
import characters as m
import art
from characters import C,p,e,box,line,push,pop,W,K,clamp
from motion import track,leap,settle
from coast import animal
from shorts.perfume import butterfly
from shorts.stage import ease,panel
from .art import rider,horn,backdrop,flag,prize,finish,balloon,parasol,medal,RED,MINT,GOLD,WHITE,BLUE,PINK
from .timing import mouth
from pail import star,burst

def arcs(x,y,t,color=GOLD):
    for i in range(3):
        r=18+9*i+6*sin(14*t)
        m.c.arc(x,y,r,-.63,.63)
        m.end(None,K,6)
        m.c.arc(x,y,r,-.63,.63)
        m.end(None,color,3)

def splash(x,y,age,size=1):
    if not 0<=age<1.45:return
    u=age/1.45
    for i in range(45):
        a=pi*(.04+.91*i/44)
        r=(135+68*sin(i*6.9))*size
        dx=cos(a)*r*1.86*u
        dy=-4*u*(1-u)*r*sin(a)
        z=(5+3*sin(i*17))*size*(1-u*.68)
        e(x+dx,y+dy,z,1.73*z,'80ecff',WHITE,1.3,a-1.57)
        e(x+dx-1,y+dy-2,z*.43,z*.65,WHITE)

def trackview(c,x,y,z):
    c.translate(320,180)
    c.scale(z,z)
    c.translate(-min(640-320/z,max(320/z,x)),-min(360-180/z,max(180/z,y)))

def draw(n,t,w=1920):
    image=C.ImageSurface(C.FORMAT_RGB24,w,w*9//16)
    c=m.c=C.Context(image)
    c.scale(w/640,w/640)
    c.set_line_cap(1);c.set_line_join(1)
    m.t=t+15*n
    m.painter=art.paint
    def k(*pairs):return track(t,*pairs)
    def q(a,b):return ease(t,a,b)
    def pick(*beats):return next(val for end,val in beats if t<end)
    def cam(*cuts):
        for a,b,x,y,z in cuts:
            if a<=t<b:
                trackview(c,x,y,z*(1+.045*leap(t,a,b-a,1)))
                break
    def bg(d,go=1):
        backdrop(n,t,d,go,3 if w>1000 else 1)
    def R(tag,x,y,z,mood='happy',**kw):
        rider(tag,t,x,y,z,mood,voice=mouth(n,t,tag),**kw)
    def duck(x,y,z,em='proud',flap=0):
        animal('duck',x,y,z,flap=flap,tilt=.16*sin(t*5),mood=em,gaze=.66,action=.4+.3*sin(t*15))

    if n==0:
        # A bell duel. The judge almost takes off.
        run=q(10.17,11.96)
        cam((0,2.8,124,205,1.81),(2.8,5.12,274,193,2.19),
            (5.12,7.68,489,176,1.52),(7.68,10.35,320,180,1.01),
            (10.35,12.82,278,206,1.28))
        bg(266*max(t-10.42,0)*run,run)
        x=534-442*q(10.51,12.29)
        dx=leap(t,5.14,1.68,106)
        if t<12.1:
            prize(x+49,199,.89)
            duck(x,222-dx,.72,'stunned' if dx else 'proud',dx/163)
            flag(x+10,197-dx,.71,.19+.24*sin(t*5)+1.13*q(9.7,10.38))
        R('p',406+102*run,258,.84,'amazed' if dx else 'happy',go=run,heart=True)
        R('g',319+66*run,256,.99,'laughing' if 6<t<8 else 'happy',go=run)
        a=106+40*run
        b=248+29*run
        R('k',a,315,1.1,pick((2.8,'teasing'),(5,'suspicious'),(7.34,'stunned'),(10.4,'smug'),(16,'thrilled')),
          go=run,lift=leap(t,5.19,.85,36),hit=6.04,tilt=.14*sin(t*4))
        R('b',b,300,1.09,pick((3,'curious'),(4.92,'smug'),(6.98,'delighted'),(9,'shy'),(11,'determined'),(16,'thrilled')),
          go=run,hit=5.07,gaze=(-.9,.14) if t<5 else (.9,-.33))
        if .3<t<1 or 1.94<t<2.65:arcs(174,224,t)
        if 5<t<6.17:arcs(349,214,t,RED)
        if 7.75<t<10.73:
            panel(238,33,165,51,23,'382454',K,3)
            for i,col in enumerate((RED,GOLD,MINT)):
                e(270+50*i,58,17,17,col if t>=8.11+i*.99 else '664976',K,2)
        burst(340,206,t-5.05)
    elif n==1:
        # Kiki uses the tail wind. Bobby has a bigger idea.
        a=k((0,126),(2,185),(4,174),(6.8,483),(9.4,474),(12,454),(15,383))
        b=k((0,472),(2.7,426),(5.6,350),(7,207),(10,164),(12,181),(15,215))
        lift=leap(t,11.66,6.68,64)
        cam((0,2.3,414,199,1.45),(2.3,4.36,a,202,2.18),(4.36,6.9,a,168,1.25),
            (7.1,10.23,b,197,1.87),(10.23,11.87,b,155,1.34))
        bg(t*254)
        R('g',367+125*sin(t*.85),243,.91,'happy')
        R('p',268+100*cos(t*.9),259,.79,'happy',heart=True)
        R('k',a,319,1.09,'smug' if t<5 else 'thrilled' if t<11.5 else 'stunned',
          gaze=(.96,-.95) if t>11.5 else (.8,.08),prop=.95*q(3.96,4.58)*(1-q(9.74,10.32)),hit=4.41)
        R('b',b,303,1.04,pick((4.66,'thrilled'),(7.04,'stunned'),(9.1,'jealous'),(11.85,'proud'),(16,'alarmed')),
          prop=1.54*q(10.45,11.27),lift=lift,roll=-.13*q(11.54,13.74),gaze=(.6,-.91 if t>11 else .12))
        burst(a+60,132,t-4.46)
        burst(b+57,97,t-11.12)
    elif n==2:
        a=147+52*sin(.83*t)
        b=421+43*sin(1.25*t)
        h=(53-26*q(2.46,4.31))*(1-q(7.61,9.12))+7*sin(t*2)*(1-q(7,8))
        cam((0,2.22,b,130,1.38),(2.22,4.13,a,207,1.94),(4.13,6.25,b,125,1.37),
            (7.67,9.17,b,214,1.43),(10,12.32,a,219,2.02),(12.32,14.19,b,215,1.84))
        bg(t*192+30)
        R('p',131+34*t,240,.77,'stunned',heart=True)
        R('g',13+34*t,254,.94,'amazed')
        e(415,298,144+38*sin(t),13,'42cee8',WHITE,2)
        e(444,300,73,3,'85fbff')
        R('k',a,322,1.08,pick((4,'curious'),(8.6,'laughing'),(9.82,'alarmed'),(11.03,'stunned'),(13.77,'suspicious'),(16,'laughing')),
          gaze=(.94,-.94 if t<9 else -.15),hit=10.01)
        R('b',b,300,1.0,pick((4.12,'stunned'),(7.41,'worried'),(9.3,'terrified'),(11.2,'shy'),(13,'smug'),(16,'laughing')),
          lift=h,roll=.14*sin(t*3)*(1-q(7.7,9.12)),hit=9.12,gaze=(-.8,-.5) if t>9.4 else (.92,.74))
        ux=b+56+394*q(7.51,9.63)
        uy=300-h-166-167*q(7.57,9.24)
        if t<9.24:
            parasol(ux,uy,1.09,t,'ffb72a',.13*sin(t*3))
            line(K,4,ux,uy,(ux,uy+92))
            animal('gull',ux-496*(1-q(3.49,6.78)),uy-40,.52,flap=.97,mood='smug')
        splash(403,297,t-9.1,1.42)
        if 9.82<t<13.9:
            for i in range(12):
                u=(t*1.45+i*.21)%1
                e(a+58*sin(i*6.8),180+139*u,2.3,4.6,'41d5ff',WHITE,1)
    elif n==3:
        a=k((0,365),(2.5,389),(6.54,299),(8.29,249),(10.5,106),(15,170))
        b=k((0,161),(3.8,133),(6,143),(9.01,178),(11.36,423),(15,458))
        cam((0,2.55,a,196,1.61),(2.55,3.94,b,201,2),
            (3.94,8.22,a,225,1.96),(10.22,12.36,b,206,2.14),(12.36,13.38,a,207,1.94))
        bg(210*t)
        for j,tag in enumerate('gp'):
            R(tag,75+j*127+369*q(7.32,10.68)-53*sin(t),245+j*10,.92-j*.13,
              'smug' if t<8 else 'laughing',heart=bool(j))
        R('k',a,321,1.13,pick((3.32,'delighted'),(6.35,'curious'),(8,'bracing'),(9,'yelling'),(11.6,'stunned'),(16,'laughing')),
          lift=leap(t,7.9,.78,42),hit=8.68,tilt=-.25*leap(t,6.22,1.69,1))
        R('b',b,306,1.04,'teasing' if t<8 else 'stunned' if t<12.51 else 'laughing',
          gaze=(-.8,.15) if t>10 else (.95,-.36))
        for i in range(7):
            f=q(.06+i*.39,2.4+i*.39)
            g=q(7.93+i*.035,10.06+i*.09)
            r=q(12.17,14.12)
            x=(a+4+(i-3)*21)*(1-g)+g*(b+24+10*(i-3))+r*234
            y=(86+29*sin(4*t+i*4))*(1-f)+f*(213+5*(i-3)**2)
            y=y*(1-g)+g*(218+5*abs(i-3))-leap(t,7.95+i*.03,2.34,111)-r*198
            butterfly(t,x+4*sin(t*7+i),y,.65+.1*sin(i),i,g>.93)
        burst(a+44,217,t-7.96)
    elif n==4:
        slow=q(4.51,5.67)-q(12.3,14.27)
        d=t*214-214*max(0,min(7.5,t-5.12))
        a=139+65*slow
        b=315+39*slow
        fx=469+617*(1-q(1.2,5.3))-893*q(12.75,15)
        cam((0,2.3,247,215,1.34),(3.4,5.48,373,182,1.39),(6.13,8.06,270,212,1.54),
            (8.06,10.35,fx,234,2.15),(10.35,11.71,352,199,1.78))
        bg(d,1-slow)
        R('p',53+596*q(5.27,11.97),252,.81,'laughing',heart=True)
        R('g',115+610*q(5.31,11.26),237,.98,'smug')
        R('k',a,318,1.05,pick((3.9,'determined'),(5.48,'thrilled'),(8.7,'suspicious'),(10.31,'stunned'),(12.51,'laughing'),(16,'determined')),go=1-slow,hit=5.49)
        R('b',b,304,1.07,pick((3.4,'eager'),(6.06,'laughing'),(8.25,'proud'),(11.97,'stunned'),(16,'determined')),
          go=1-slow,roll=-.23*leap(t,4.48,1.12,1),hit=5.68)
        if t>1.1:
            u=q(7.3,8.44)
            animal('crab',fx+38,309,.94,mood='wink' if 8<t<10 else 'smug',flap=.45,action=.9)
            push(fx,267-5*sin(t*6),-.09-.08*sin(t*5),1,1-.42*u)
            flag(0,0,1.35,0)
            pop()
            if u:
                push(fx+45,135+59*u,0,u,u)
                e(0,0,26,9,'f59c36',K,2)
                e(0,-6,26,6,'4db638',K,2)
                p('ffce65',K,2,-26,-9,(-22,-32,22,-32,26,-9))
                for i in (-1,0,1):e(i*9,-15-i%2*3,2,1,WHITE)
                pop()
    elif n==5:
        # The first time the little rider takes the lead, her balloon comes loose.
        a=k((0,386),(2.7,457),(6,221),(8.3,313),(12,759))
        b=k((0,183),(4.22,201),(7.72,157),(11.3,509),(14,763))
        pink=k((0,80),(3.01,227),(6.54,475),(7.8,454),(10.26,238),(15,212))
        cam((0,1.68,b,201,1.74),(1.68,3.49,a,216,1.81),
            (4.16,6.62,pink-10,173,1.31),(7.36,9.4,pink,154,1.48),
            (11.9,15,pink,153,2.04))
        slow=q(8,10.5)
        bg(261*min(t,8.1)+221*leap(t,8.1,5.1,1)*(t<10.65)+221*(t>=10.65),1-slow)
        R('g',317+326*q(3.5,8.8)+126*q(8.8,11.9),241,.97,'proud')
        R('p',pink,275,.97,pick((5.51,'happy'),(7.41,'smug'),(9.7,'stunned'),(15.2,'sad')),
          gaze=(.7,-.94) if t>7.33 else (.86,0),go=1-slow,hit=9.89,tilt=.19*slow)
        free=q(7.19,10.28)
        bx=pink-56+410*free
        by=104-69*free+5*sin(t*4)
        anchor=(pink+28,216)
        tail=(anchor[0]*(1-free)+(bx-73)*free,anchor[1]*(1-free)+(by+64)*free)
        balloon(bx,by,t,.76,tail)
        burst(*anchor,t-7.21)
        if 6.28<t<8.68:
            for j in range(8):
                xx=pink+189-((t*182-j*73)%360)
                line(WHITE,2.3,xx,83+j*18,(xx+37,83+j*18))
        R('b',b,301,1.04,'thrilled' if t<8 else 'curious',gaze=(-.95,-.3) if t>9 else (.9,.1))
        R('k',a,323,1.02,'smug' if t<5.46 else 'determined')
        if t>11.18:
            tear=(t-11.18)%1.39
            e(pink-11,178+21*tear,3,4,'6feaff',WHITE,.8)

    elif n==6:
        # Brake in sight of the ribbon, look at each other and turn back.
        slow=q(3.52,5.38)-q(10.53,11.97)
        d=k((0,0),(4.01,731),(10.51,731),(15,56))
        a=k((0,232),(4.43,397),(6.27,405),(10.68,394),(14,91))
        b=k((0,56),(3.79,202),(5.04,227),(8.88,201),(12.1,149),(15,-123))
        cam((0,2.73,350,171,1.13),(4.86,6.41,b,190,2.26),
            (6.41,8.29,a+32,168,1.68),(8.29,10.82,363,196,1.26),(12.39,14.72,181,181,1.06))
        bg(d,1-slow)
        fx=552+731-d
        finish(fx)
        prize(fx+58,210,.91)
        duck(fx-44,212,.73,'stunned' if t>5 else 'proud')
        R('g',416+79*q(0,4.45)-762*q(9.92,14.43),236,.95,'worried' if t>4 else 'happy',
          face=1 if t<10 else -1,go=1-slow,gaze=(-.9,0))
        for cat,x,turn in [(False,b,8.58),(True,a,9.48)]:
            tag='k' if cat else 'b'
            turnlift=leap(t,turn-.32,.64,34)
            look=(.94,.09) if cat and t<6 else (-.96,.03) if t<turn else (.93,.02)
            R(tag,x,320 if cat else 298,1.05,
              pick((3.36,'thrilled'),(5.75,'stunned' if not cat else 'proud'),(8.39,'worried'),(10.3,'hopeful'),(16,'determined')),
              face=1 if t<turn else -1,lift=turnlift,go=1-slow,gaze=look,
              hit=5.19 if t<8 else turn+.33,roll=-.18*leap(t,3.51,.96,1))
            if 3.64<t<5.18:
                for i in range(7):
                    u=(t*2+i*.16)%1
                    e(x-54-85*u,295-28*u,10*(1-u),7*(1-u),WHITE)
        if 6.69<t<8.24:
            bubble(a-76,122,t,leap(t,6.69,1.55,1))
    elif n==7:
        # A second try, just a little higher. The loose ribbon stays out of reach.
        cam((0,2.58,130,175,1.67),(2.58,5.3,270,199,1.49),
            (5.3,7.32,397,147,1.31),(8.94,11.53,399,182,1.66),(11.53,14.34,130,170,1.53))
        bg(0,0)
        knot(t)
        R('p',220,252,.88,'sad' if t<4.23 else 'worried',go=0,gaze=(.74,-.71),tilt=.13)
        a=k((0,-61),(1.54,82),(4,93))
        b=k((0,759),(3.38,401),(6.04,369),(8.2,402),(11.4,381))
        R('g',730-170*q(2.35,5.93),247,.98,'worried',face=-1,go=1-q(3.23,5.9))
        R('k',a,316,1.11,pick((4.2,'shy'),(7.5,'hopeful'),(10.65,'alarmed'),(12.59,'curious'),(16,'smug')),
          gaze=(.94,-.96),go=1-q(.4,1.43),tilt=.15*sin(3*t))
        h=leap(t,6.64,.86,36)+leap(t,8.39,1.07,63)
        R('b',b,312,1.05,pick((5,'worried'),(6.6,'determined'),(7.8,'amazed'),(9.3,'determined'),(12.45,'sad'),(16,'curious')),
          face=-1 if t<5.3 else 1,lift=h,go=1-q(2,3.47),gaze=(.42,-1),hit=7.5 if t<8 else 9.46)
        if t>12.23:
            f=q(12.23,12.64)
            e(a+63,122,54*f,49*f,'fff9dc',K,2)
            e(a+39,165,9*f,9*f,WHITE,K,1.7)
            parasol(a+63,126,.53*f,t,RED)
            if f>.2:line(K,2.5,a+63,126,(a+63,146))
            burst(a+63,98,t-12.44)

    elif n==8:
        # A little red parasol, a gust from Bobby's horn, and a lucky catch.
        cam((0,2.4,204,192,1.49),(2.4,4.41,424,201,1.77),
            (4.41,7.18,296,128,1.38),(7.18,9.12,483,191,1.93),
            (9.12,11.52,337,130,1.32),(11.52,13.08,277,194,1.56))
        bg(0,0)
        knot(t,False)
        a=k((0,98),(4.5,260),(7.8,293),(9.8,311),(13.62,255))
        b=k((0,382),(2.85,485),(7.59,486),(13.46,446))
        R('g',558,242,.91,'amazed' if t<10.3 else 'laughing',face=-1,go=0)
        R('p',121,251,.83,'worried' if t<9.52 else 'amazed',go=0,gaze=(.97,-.78))
        R('b',b,315,1.04,pick((2.44,'curious'),(5,'thrilled'),(7.61,'determined'),(9.2,'yelling'),(12,'amazed'),(16,'laughing')),
          face=-1,go=leap(t,0,2.8,.61),gaze=(.91,-.71),hit=8.12)
        if 7.92<t<9.51:
            push(b-85,232,0,-1,1);arcs(0,0,t,RED);pop()
            for i in range(9):
                xx=b-76-((t*202+31*i)%200)
                line(WHITE,2.5,xx,214-i*15,(xx-28,199-i*15))
        R('k',a,316,1.04,pick((2.7,'smug'),(6.5,'determined'),(9.17,'hopeful'),(10.91,'stunned'),(16,'delighted')),
          go=leap(t,0,4.54,.62),gaze=(.77,-.94))
        size=q(1.21,2.11)*.93
        top=k((1.16,187),(2.21,148),(5.42,105),(7.21,124),(8.51,109),(9.64,104),(12.38,147))
        ux=a+57+18*leap(t,4.83,3.35,1)
        if size>.05:
            line(K,5,a+52,238,(ux,top))
            line('ffd386',2,a+52,238,(ux,top))
            parasol(ux,top,size,t,RED,.06*sin(t*7))
        f=q(8.06,10.3)
        bx=419*(1-f)+(ux-22)*f
        by=65-9*leap(t,8.31,2.34,1)+20*q(10.42,12.39)
        tx=410*(1-f)+ux*f
        ty=(107+7*sin(t*4))*(1-f)+(top-45)*f
        balloon(bx,by,t,.81,(tx,ty))
        burst(356,93,t-10.1)
    elif n==9:
        cam((0,3.82,245,180,1.29),(3.82,6.65,164,156,1.93),
            (6.65,9.59,325,196,1.41),(11.7,13.07,341,173,1.16))
        moving=q(10,12.5)
        bg(198*max(t-10.24,0)*moving,moving)
        a=k((0,255),(3,303),(7.5,295),(10.4,256),(15,331))
        b=k((0,446),(4.31,466),(9.4,436),(15,523))
        x=k((0,121),(2.8,159),(9.8,162),(15,207))
        f=q(.54,3.29)
        R('g',552+230*q(10.8,14.96),243,.94,'happy',face=-1 if t<10.1 else 1,go=moving)
        R('p',x,263,.87,pick((1.86,'amazed'),(5.36,'happy'),(7.6,'laughing'),(16,'happy')),
          go=moving,gaze=(.8,-.41),tilt=.12*sin(4*t))
        R('k',a,315,1.06,pick((2.21,'hopeful'),(4.2,'shy'),(9.7,'laughing'),(16,'thrilled')),
          face=-1 if t<9.6 else 1,go=moving,lift=leap(t,9.35,.55,29),hit=9.9)
        R('b',b,306,1.04,'delighted' if t<8 else 'thrilled',face=-1 if t<10 else 1,
          go=moving,lift=leap(t,9.7,.58,26),hit=10.28)
        ux=a-56
        if t<3.84:
            size=.93*(1-q(3.02,3.84))
            line(K,4,ux,239,(ux,239-91*size))
            parasol(ux,239-91*size,size,t,RED)
        bx=(ux-15)*(1-f)+(x-36-31*moving)*f
        balloon(bx,85+16*f+7*sin(t*3),t,.76,(ux*(1-f)+(x+25)*f,103+108*f))
        burst(x+19,173,t-3.26)
        if 4.91<t<9.72:
            for i in range(4):
                u=(t-4.91-i*.66)/2.7
                if 0<u<1:
                    balloon(241+21*sin(5*u+i*6),186-u*112,t,.44*sin(pi*u))
    elif n==10:
        d=t*245
        cam((0,2,209,199,1.62),(2,4.14,88,190,1.7),(4.14,6.43,432,158,1.39),
            (7.83,10.13,334,201,1.17),(11.14,13.26,327,176,1.04))
        bg(d,1)
        f=q(5.1,10.17)
        fx=696-865*q(9.45,14.4)
        if t>9.41:
            finish(fx)
            duck(fx+66,214,.79,'amazed',.31)
            flag(fx+52,196,.68,.38*sin(15*t))
        for i,(tag,x0,x1,y,z) in enumerate([('g',344,344,240,.91),('p',466,492,260,.82),
                                           ('k',206,209,296,.97),('b',79,73,325,.95)]):
            x=x0+(x1-x0)*f+24*sin(t*1.52+i)*(1-f)
            h=leap(t,6.1+i*.28,.83,31+7*i)+leap(t,10.37+i*.72,.73,31)
            R(tag,x,y,z,'thrilled' if t<12 else 'laughing',heart=tag=='p',lift=h,
              hit=6.93+i*.28 if t<10 else 11.1+i*.72,gaze=(-.86,0) if t<4.7 and i<2 else (.8,.08))
        if t>10.51:confetti(t-10.51)
    else:
        cam((0,2.87,288,218,1.44),(2.87,5.64,410,199,1.68),
            (5.64,7.71,226,168,1.52),(9.25,11.73,327,198,1.63),(12.22,14.55,320,171,1.01))
        bg(0,0)
        f=q(3.1,5.77)
        for i,(tag,x,y,z) in enumerate([('g',68,259,.99),('p',178,224,.86),
                                         ('b',537,296,1.07),('k',215,324,1.02)]):
            R(tag,x,y,z,pick((2,'amazed'),(4.47,'hopeful'),(7.43,'delighted'),(10,'proud'),(11.69,'stunned'),(16,'laughing')),
              go=0,face=-1 if tag=='b' else 1,heart=tag=='p',award=t>7.93+i*.21,
              lift=leap(t,11.56+i*.07,.64,38),hit=12.2+i*.07)
            burst(x,y-69,t-7.93-i*.21)
        lift=leap(t,11.21,1.53,112)
        duck(347,308-lift,.91,'proud' if t<11.1 else 'stunned' if t<13 else 'laughing',.13)
        x=428-145*f
        y=289-86*f-leap(t,3.31,2.49,46)
        if t>7.67:
            x=283+146*q(7.67,9.35)
            y=203+106*q(7.67,9.35)
        if t<9.52:
            prize(x,y,.93)
        if t>9.45:
            h=q(9.45,10.37)
            horn(394,277,1+1.38*h)
            if 11.14<t<12.26:arcs(472,276,t,RED)
        if t>11.24:confetti(t-11.24)
    return image


def knot(t,show=True):
    # The ribbon catches on the low frond.
    from locations.artwork import palm
    palm(t,495,216,.77,-1)
    line('178659',6,488,89,(455,76,422,85,401,109))
    line('b6e352',2,488,88,(455,75,422,84,401,108))
    if show:balloon(419+4*sin(t*2),65,t,.81,(410,107+7*sin(t*4)))


def bubble(x,y,t,z):
    e(x,y,52*z,48*z,WHITE,K,2)
    e(x-52,y+46,9*z,9*z,WHITE,K,2)
    balloon(x,y+23*z,t,.81*z)


def confetti(t):
    for i in range(71):
        u=(t*125+91*i)%414-28
        push((i*131+34*sin(i+3*t))%652,u,i+t*7)
        box(-3,-6,6,10,[RED,GOLD,BLUE,MINT,WHITE][i%5])
        pop()
