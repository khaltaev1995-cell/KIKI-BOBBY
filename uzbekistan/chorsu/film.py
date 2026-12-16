"""Two stand-alone market shorts. All action uses seconds on the same clock."""
from .props import *

def draw(story,t,width=1080):
    def k(*items):return track(t,*items)
    def pick(*items):return next(v for end,v in items if t<end)
    def cam(*items):return next((x,y,z) for end,x,y,z in items if t<end)
    res=3 if width>=720 else 2
    inside=story['uzbekistan']=='inside'
    if not inside:
        focus=cam((1.72,180,355,k((0,1.09),(.86,1.19),(1.7,1))),
                  (2.96,246,391,1.66),(4.66,180,329,1),
                  (5.65,112,379,1.55),(7.02,180,332,1.025),
                  (8.72,224,348,1.32),(10.91,180,322,1),
                  (11.74,180,401,1.24),(13.31,149,450,1.62),
                  (14.89,180,363,1.03),(16.27,185,421,1.64),
                  (19.83,180,320,k((16.27,1.08),(17.48,1))),
                  (21.59,180,389,1.18),(24,180,320,1))
    else:
        focus=cam((1.47,159,375,k((0,1.38),(.85,1.04))),(2.52,180,320,1),
                  (3.74,254,338,1.59),(5.49,180,336,1.03),
                  (6.43,107,363,1.79),(8.51,180,348,1.1),
                  (10.16,180,320,1),(11.55,106,382,1.78),
                  (12.65,180,354,1.03),(13.77,246,373,1.61),
                  (15.97,180,349,1.03),(16.76,107,366,1.59),
                  (18.64,255,293,1.96),(20.05,180,337,1.01),
                  (21.39,180,351,1.18),(24,180,321,1))
    s=init(t,width,focus)
    place(story['uzbekistan'],res,t)
    if not inside:
        # The melon rolls in, springs up from Bobby's nose and uncurls its ribbon.
        bx=k((0,-52),(.88,194),(1.65,175),(2.35,188),(3.85,154),(4.93,212),
             (5.9,153),(6.7,230),(7.84,219),(8.8,136),(9.85,185),(10.7,161),
             (12.91,186),(13.51,167),(14.1,151),(15.1,206),(16.83,174),
             (18.29,202),(19.84,161),(21.65,183),(22.5,180))
        by=k((0,466),(.52,461),(.88,390),(1.83,236),(2.86,258),(3.93,221),(5.02,265),
             (5.73,231),(6.33,181),(7.31,238),(7.92,176),(8.97,251),(9.93,230),
             (10.42,157),(11.85,205),(13.24,253),(13.64,263),(14.1,321),
             (15.29,314),(16.77,307),(17.99,165),(18.41,169),(19.84,313),
             (21.41,291),(22.48,337))
        by+=4*sin(6.7*t)-leap(t,.06,.75,16)
        r=k((0,37),(.8,37),(.89,32),(1.13,39),(3.4,36),(21.52,36),(22.48,414))
        # A tug lifts the duck, and the ribbon stays attached to its wing.
        caught=t>=13.57
        dx=k((11.3,-51),(12.73,173),(13.5,185),(14.31,175),(16.92,182),
             (18.29,198),(19.94,175),(21.5,180))
        dy=514-leap(t,13.24,.79,58)-k((16.77,0),(18,134),(18.46,131),(19.83,0))
        extent=ease(t,2.82,3.8)
        tip=None
        if extent>0:
            tx,ty=bx+15*sin(t*4.7),by+r+119*extent
            hold=ease(t,13.17,13.57)
            tip=(tx*(1-hold)+(dx-20)*hold,ty*(1-hold)+(dy-32)*hold)
        for tag in ('k','b'):
            cat=tag=='k'
            x=k(*([ (0,74),(1.16,74),(2.11,93),(4.68,74),(5.88,109),(6.8,73),
                (7.58,90),(8.86,64),(10.18,119),(10.85,87),(12.8,70),(15.82,89),
                (18.34,81),(19.91,92),(22.5,82)] if cat else
                [(0,270),(.88,270),(1.25,287),(2.54,265),(4.39,254),(5.14,280),
                 (6.45,243),(7.8,282),(8.98,241),(10.18,237),(10.88,275),(13,292),
                 (15.77,267),(18.26,281),(19.94,265),(22.5,273)]))
            y=499 if cat else 492
            jump=pick((3,(.09,.76,78) if cat else (1.07,.46,26)),
                      (7,(5.78,.71,76) if cat else (4.63,.42,21)),
                      (9.4,(8.6,.39,20) if cat else (7.57,.79,88)),
                      (15,(9.89,.83,80) if cat else (9.97,.77,86)),
                      (24,(17.3,.66,37) if cat else (18.24,.73,45)))
            mood=pick((.8,'alarmed' if cat else 'curious'),(1.37,'stunned'),(3,'suspicious' if cat else 'worried'),
                      (4.46,'amazed'),(5.68,'teasing' if cat else 'eager'),(7,'determined' if cat else 'happy'),
                      (8.32,'curious' if cat else 'determined'),(9.59,'nervous'),(10.66,'determined'),
                      (11.06,'stunned'),(11.86,'laughing'),(13.28,'curious'),(14.16,'amazed'),
                      (17.12,'thrilled'),(17.94,'stunned'),(19.82,'delighted'),(21.35,'laughing'),(24,'happy'))
            gaze=k((0,.9),(.8,.1),(1.57,-1),(11.41,-.94),(11.82,.76),(13.23,.68),(13.68,-.2),
                   (14.38,.77),(16.99,.5),(17.89,-.88),(18.8,-.72),(19.96,.58),(21.34,.2),(22.1,-.9))
            aim=clamp(.5+(.006 if cat else -.006)*((dx if 11.63<t<20.4 else bx)-x))*1.9-.9
            jumping=leap(t,*jump)
            reach=None
            if (5.74<t<6.49 and cat or 7.56<t<8.36 and not cat or 9.89<t<10.75):
                u=jumping/jump[-1]
                reach=(x+(1 if cat else -1)*(37+22*u),y-jumping-12-71*u)
            run=sum(leap(t,a,d,.76) for a,d in [(1.16,1.06),(4.33,1.46),(6.5,1.13),(8.39,1.42),(10.66,.56),(11.96,.81),(14.47,1.16),(19.46,.77)])
            hero(story,t,tag,x,y,1.155 if cat else 1.18,mood,run=run,phase=t*2.5+.35*cat,
                 jump=jump,tilt=gaze*.19+.078*sin(6*t),reach=reach,look=(aim,gaze),hit=.91 if not cat else -9)
        if t>11.3:
            shadow(dx,514,47,7,.57/(1+(514-dy)/46))
            duck(t,dx,dy,.79,pick((13.21,'happy'),(14.19,'amazed'),(16.82,'smug'),(17.92,'stunned'),
                 (19.86,'laughing'),(21.46,'wink'),(24,'happy')),1,.19+.63*clamp((514-dy)/60),
                 .16*sin(t*6),leap(t,11.3,1.43,1),up=-.63,sh=False,hit=14.06 if t<17 else 19.88)
        shadow(bx,505,64,9,.47/(1+abs(466-by)/70))
        balloon(bx,by,r,t,tip,3.7*t if t<.89 else 3.29+.25*sin(4*t))
        if .88<t<1.25:rays(241,371,t)
        glint(bx,by,t,3.87)
        glint(168,438,t,13.56)
        if 15.91<t<17.34:heart(180,391-59*(t-15.91),.72*sin(pi*(t-15.91)/1.43))
        # A near foreground of fruit moves against the fixed dome.
        for side in (-1,1):
            push(180+side*(155+12*sin(2.8*t)),627,0,side,1)
            for i in range(5):
                if side<0:melon(-35+35*i,13+10*cos(i*3),31,i*.88)
                else:fruit(-36+i*23,7+11*sin(i*4),22)
            pop()
    else:
        # Three pomegranates level the two pans. A butterfly keeps changing sides.
        tilt=k((0,.002),(.6,0),(.89,-.409),(1.4,-.361),(3.21,-.36),(3.44,-.232),(4.98,-.237),
               (5.23,-.127),(6.86,-.13),(7.12,.043),(7.62,0),(10.94,0),(11.34,-.335),(12.51,-.335),
               (12.91,0),(13.44,0),(13.79,.338),(14.53,.338),(14.97,0),(15.39,0),(15.76,-.335),
               (16.51,-.335),(17.11,0))
        for a in (.84,3.41,5.19,7.06,11.25,12.82,13.7,14.9,15.68,17.01):
            tilt+=.073*settle(t,a,18,4.5)
        def fruit_pose(i,at):
            u=ease(t,at-.84,at)
            # Clear the rim before pulling the fruit towards the middle.
            v=ease(t,at-.56,at-.06)
            x=(1-v)*335+v*(180+88*cos(tilt)+[-15,15,0][i])
            y=(1-u)*410+u*(436+88*sin(tilt)-[14,14,39][i])-leap(t,at-.84,.84,49)-leap(t,at,.23,6)
            return x,y
        drops=(3.22,4.98,6.86)
        palm=None
        for i,at in enumerate(drops):
            if at-1.19<t<at-.03:
                x,y=fruit_pose(i,at)
                a=ease(t,at-1.19,at-.84)*(1-ease(t,at-.35,at-.03))
                palm=(245+(x-12-245)*a,370+(y-5-370)*a)
        for tag,x in [('k',86),('b',270)]:
            cat=tag=='k'
            mood=pick((.59,'happy'),(1.53,'stunned'),(2.72,'curious'),(3.6,'eager'),(4.7,'suspicious' if cat else 'nervous'),
                 (5.77,'curious'),(6.98,'teasing' if cat else 'determined'),(8.1,'amazed'),(9.51,'thrilled'),
                 (11.09,'curious'),(12.89,'stunned' if cat else 'worried'),(13.5,'focused'),(14.15,'amazed'),
                 (15.28,'laughing'),(16.45,'alarmed'),(17.52,'curious'),(18.25,'teasing' if cat else 'nervous'),
                 (18.66,'stunned' if cat else 'bracing'),(19.59,'amazed'),(20.83,'delighted'),(24,'laughing'))
            gaze=k((0,.86),(3,.73),(6.82,.86),(8.49,.29),(9.59,-.77),(10.84,.74),
                   (16.34,.87),(17.63,-.1),(18.38,.07),(18.91,-1),(20.36,.44))
            look=k((0,.13),(2.81,.84),(6.89,.8),(9.11,.6),(10.89,.12),(13.43,.95),
                   (15.35,.13),(17.67,.92),(19.27,.78)) if cat else k((0,.99),(2.8,.18),(8.91,.52),
                   (10.88,.91),(13.45,.06),(15.48,.89),(17.44,.42),(19.53,.8))
            take=sum(leap(t,a,.86,1) for a in (2.39,4.15,6.03))
            recoil=sum(leap(t,a,.49,1) for a in (.67,11.14,13.55,15.49,18.22))
            tilt_head=.115*sin(5*t)+.14*gaze-.24*recoil
            if not cat:tilt_head*=1-ease(t,17.04,17.64)+ease(t,18.18,18.37)
            y=391-16*recoil+6*sin(3.6*t)-12*take*(not cat)
            hero(story,t,tag,x,y,1.13 if cat else 1.12,mood,look=(look,gaze),tilt=tilt_head,sh=False,
                 hit=18.31 if not cat else -9,reach=palm if not cat else None)
        counter()
        (ax,ay),(bx,by)=scales(tilt)
        dux=k((0,-33),(.28,-26),(.62,92),(.96,ax))
        lift=leap(t,0,.62,86)+leap(t,13.67,.58,19)+leap(t,19.03,.65,29)+leap(t,21.31,.6,33)
        duck(t,dux,ay,.67,pick((.88,'amazed'),(3.25,'smug'),(5.32,'happy'),(7.76,'worried'),(9.9,'laughing'),
             (11.23,'wink'),(12.57,'stunned'),(14.11,'amazed'),(15.49,'laughing'),(16.64,'smug'),(24,'happy')),
             1,.19+.57*clamp(lift/18),.12*sin(7*t),lift=lift,up=-.71 if t>9.2 else -.18,sh=False,hit=.68)
        if palm and palm[1]>389:
            for col,w in [(INK,20),(G,15)]:line(col,w,279,386,palm)
            m.paw(*palm,11,W)
        for i,at in enumerate(drops):
            u=ease(t,at-.84,at)
            if u<=0:continue
            x,y=fruit_pose(i,at)
            fruit(x,y,15.55)
        rim(ax,ay);rim(bx,by)
        glint(180,489,t,7.75)
        if 7.78<t<8.71:spark(180,493,14*sin((t-7.78)*pi/.93))
        if t>9.09:
            x=k((9.1,-22),(9.79,164),(10.17,182),(10.94,ax),(12.49,ax),(13.44,bx),(14.5,bx),
                  (15.41,ax),(16.48,ax),(17.15,173),(17.65,221),(18.32,221),(18.88,173),
                  (19.5,194),(20.61,160),(22.49,187))
            y=k((9.1,157),(9.93,218),(10.41,249),(10.94,ay-68),(12.49,ay-68),(12.96,279),
                (13.44,by-61),(14.5,by-61),(14.92,276),(15.41,ay-68),(16.48,ay-68),
                (17.13,239),(17.65,290),(18.32,290),(18.94,176),(19.55,204),(20.82,233),(22.49,147))
            perched=any(a<t<b for a,b in [(10.94,12.49),(13.44,14.5),(15.41,16.48),(17.65,18.32)])
            butterfly(x,y+2.2*sin(t*8),.83,t,perched)
            if 18.29<t<18.65:rays(223,300,t)
            glint(180,213,t,19.53)
            if t>19.69:heart(180,281-36*(t-19.69),.85*sin(1.27*(t-19.69)))
    return endframe(s,t)
