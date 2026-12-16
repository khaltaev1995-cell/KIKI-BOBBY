"""One 24 second short with three locations and two phone inserts."""
from .screens import *
from .walk import enter

def travel(story,t,n,res):
    a,b,_=story['cuts']
    dt=t-(b if n else a)
    def k(*keys):return track(dt,*keys)
    # Accelerate through the mall, then brake at each doorway.
    u=clamp((dt-2.46)/1.2)
    d=120*(min(2.46,dt)+1.2*(u-u**3+.5*u**4))
    paste(scenery(n,res),res,d)
    if n==0:
        doors(548-d,ease(t,2.49,3.24))
        if dt<2.05:
            x=-38+240*dt
            y=85+64*sin(1.35*dt)
            for j in range(13):
                q=dt-j*.026
                spark(x-j*6,85+64*sin(1.35*q),6*(1-j/13))
            star(x,y,15,SUN,t*5)
        for i in range(11):
            x=i*47-(d*1.08)%47
            spark(x,286,5*sin(t*5+i*1.31))
    else:
        for j in range(3):
            x=47+118*j-d*.68
            y=88+17*sin(2*t+j*2)
            line('fffdf0',1,x,-5,(x,y))
            star(x,y,13+2*sin(6*t+j),SUN,sin(3*t+j)*.25)
        for i in range(3):
            spark(492-d+44*i,213+23*i,10*cos(i*2.7+t*9))
    for tag in ('b','k'):
        cat=tag=='k'
        x=(87 if cat else 232)+8*sin(dt*3+2*cat)+k((0,-6),(2.13,12),(3.06,8),(4,46 if cat else -9))
        y=k((0,501),(2.41,505),(3.21,477),(4,394))+(11 if cat else -3)
        z=k((0,1.17),(2.52,1.16),(3.43,1.05),(4,.68))
        if dt>=3.24:
            enter(t,cat,x,y,z)
            continue
        run=.58+.09*sin(dt*5)
        gaze=k((0,-.22),(.46,-.94),(1.68,-.82),(2.32,.1),(3,-.95),(4,-.3))
        mood='eager'
        if dt<.69:mood='delighted' if not n else 'curious'
        elif dt<1.78:mood='amazed'
        elif dt<2.6:mood='happy' if not n else 'amazed'
        elif dt<3.48:mood='thrilled'
        if n:jump=(6.32,.68,43) if cat else (6.65,.55,30)
        else:jump=(.53,.68,42) if cat else (.03,.68,50)
        # A short mirrored reflection on the polished floor.
        push(x,y+6,0,1,-.38)
        m.c.push_group()
        hero(story,t,tag,0,0,z,mood,face=1,run=run,phase=(d+x)/82,sh=False,jump=jump)
        m.c.pop_group_to_source();m.c.paint_with_alpha(.107 if n else .128);pop()
        hero(story,t,tag,x,y,z,mood,face=1,run=run,phase=(d+x)/82,jump=jump,
             tilt=.14*gaze+.053*sin(t*7+cat),look=(.64,gaze))
    if not n:
        for j in range(14):
            x=38*j-(d*1.73)%38-33
            e(x,647,30,31,LEAF)
            rosette(x,619+5*sin(j),1.23,PINK if j%2 else SUN,CREAM)
    if n and dt<.64:
        for side in (-1,1):
            x=180+side*(146+201*ease(dt,0,.64))
            panel(x-13,0,26,650,4,BLUE,INK,2)
            line('efffff',2,x,0,(x,646))
    # Match the doorway lighting across the cut.
    light=1-ease(abs(t-b),0,.235)
    if light>0:slab(0,0,360,640,'fff6d9',.88*light)

def customers(story,t):
    def k(*pairs):return track(t,*pairs)
    def pick(*beats):return next(v for end,v in beats if t<end)
    hold=k((15.93,0),(16.47,1),(20.48,1),(21.31,0))
    tap=leap(t,16.83,.5,1)
    px=179+2*sin(t*4)
    py=522-79*hold+2*sin(t*7)
    for tag in ('k','b'):
        cat=tag=='k'
        x=k(*([(8,4),(8.79,82),(11.42,82),(12.97,66),(14.91,86),(16.47,96),
              (20.44,96),(21.68,77),(23.98,90)] if cat else
              [(8,350),(8.68,274),(11.57,274),(12.25,235),(12.83,239),(13.27,284),
               (14.68,274),(16.88,261),(20.37,265),(21.57,281),(23.76,272)]))
        y=515 if cat else 530
        mood=pick((8.99,'happy'),(9.7,'curious'),(11.83,'suspicious' if cat else 'determined'),
                  (13.14,'amazed' if cat else 'eager'),(14.65,'stunned'),
                  (15.34,'suspicious' if cat else 'sad'),(16.51,'teasing' if cat else 'curious'),
                  (17.55,'focused' if cat else 'hopeful'),(20.28,'delighted'),
                  (21.51,'stunned'),(22.43,'nervous'),(23.04,'teasing' if cat else 'amazed'),(25,'laughing'))
        dy=k((8,-.65),(8.4,-.93),(11.7,-.89),(12.33,-.52),(13.47,-.89),
             (14.46,-.69),(15.23,.07),(15.63,-.6 if cat else .04),(16.26,.05),(17.09,.36),
             (17.47,-.24),(20.38,-.84),(21.93,-.93),(22.36,.04))
        reach=None
        jump=None
        if cat:
            wave=ease(t,8.53,8.92)-ease(t,9.36,9.66)
            if wave>0:reach=(x+41+34*wave,y-10-wave*(71+15*sin(t*21)))
            if hold>.015:reach=(x+35+(px-19-x-35)*hold,py+12)
            if t>21.38:jump=(22.74,.54,19)
        else:
            if 11.51<t<13.49:
                jump=(11.93,1.04,94)
                up=leap(t,*jump)
                touch=max(leap(t,a-.21,.42,1) for a in story['bell'])
                base=ease(t,11.8,12.12)-ease(t,12.77,13.07)
                if base>.01:
                    rx=(x-27)*(1-base)+182*base
                    ry=(y-22-up)*(1-base)+(307+23*touch)*base
                    reach=(rx,ry)
            if t>21.4:jump=(22.96,.64,31)
        run=.64*(1-ease(t,8.31,8.81))+.4*leap(t,12.87,.42,1)
        hero(story,t,tag,x,y,1.19 if cat else 1.17,mood,look=(.77,dy),tilt=.16*dy+.08*sin(6*t+cat),
             run=run,phase=1.91*t+.27*cat,jump=jump,reach=reach,
             gesture='scheme' if cat and 15.39<t<15.9 else None,hit=13.43)
    if hold>.015:
        push(px,py,.035*sin(t*5),hold,hold)
        phone(0,0,1.65,LILAC,front=True,icon=True)
        if tap>.02:
            m.paw(-28+28*tap,22-13*tap,11,W)
        if 17.08<t<17.53:rays(25,-44,t)
        pop()
    idea(137,326,t)

def draw(story,t,width=1080):
    _,b,c=story['cuts']
    res=3 if width>=720 else 2
    def k(*pairs):return track(t,*pairs)
    if t<c:
        d=t if t<b else t-b
        def k(*keys):return track(d,*keys)
        focus=(180,k((0,325),(2.94,320),(4,346)),k((0,1.015),(.65,1),(3.239,1),(3.24,1.21),(4,1.48)))
        s=init(t,width,focus)
        travel(story,t,int(t>=b),res)
    elif 9.75<=t<11.44 or 17.54<=t<20.34:
        s=init(t,width,(180,320,1))
        reverse(story,t)
    else:
        focus=next((x,y,z) for end,x,y,z in [
          (9.14,180,320,1),(9.75,181,215,k((9.14,1.46),(9.75,1.72))),
          (11.94,250,415,1.54),(13.26,193,325,1.14),
          (14.58,175,224,k((13.25,1.48),(14.54,1.77))),
          (15.29,180,333,1.03),(16.03,105,407,1.61),
          (16.59,180,361,1.12),(17.54,177,433,k((16.59,1.41),(17.54,1.92))),
          (21.67,180,211,k((20.34,1.56),(21.5,1.82))),
          (22.28,180,320,1),(23.02,180,420,1.18),(25,180,321,1)] if t<end)
        s=init(t,width,focus)
        paste(scenery(2,res),res)
        clerk(story,t)
        press=max(leap(t,a-.09,.18,1) for a in story['bell'])
        desk(t,press)
        customers(story,t)
        for a in story['bell']:
            if 0<t-a<.28:rays(203,325,t)
        if 23.55<t<23.93:spark(195,270,10*sin((t-23.55)*pi/.38))
    return endframe(s,t)

