"""Articulated shop assistant. Planted sneakers, bent knees, offset hip and torso beats."""
from .clerk import *

DENIM='452688'
COLORS[DENIM]=('b395ff','855be0','6039ba','312369','3f2770')

def glasses(x,y,z,rot,beat):
    push(x,y,rot,z,z)
    line(INKCAT,8,-53,-4,(53,-4))
    for j in (-1,1):
        u=26*j
        panel(u-23,-12,46,28,11,INKCAT,'ff62d9',2.2)
        push()
        panel(u-20,-10,40,23,9,INKCAT,clip=True)
        rect(u-21,-11,42,27,'3a2a97','961edf','ff5dd8')
        for i in range(2):line('89edff',5-i*2,u-21+11*i,15,(u-3+11*i,-12))
        pop()
        spark(u+10,-6,4+3*beat)
    pop()

def shoe(x,y,a,j):
    push(x,y,a,j,1)
    panel(-17,-9,37,12,5,MILK,INKCAT,2.7)
    p(MINT,INKCAT,2.6,-17,-4,(-16,-16),(-1,-20),(5,-13),(18,-12,21,-6,19,-4))
    for i in (0,6):line('fffcf4',2.3,-4+i,-15,(-6+i,-9))
    line('ff40ab',2,-14,-4,(15,-4))
    pop()

def back_head(t,tilt):
    push(0,0,tilt)
    for j in (-1,1):
        push(j*48,-27,j*(.13+.075*sin(6*t+j)),j,1)
        p(BLACK,INKCAT,3,-26,-7,(15,-61,27,-56,22,22))
        line('736c94',2,-8,-21,(9,-40,15,-40,16,-36))
        pop()
    p(BLACK,INKCAT,3,-69,-8,(-64,-73,64,-73,69,-8),(78,5),(70,8),(77,15),(65,18),
      (48,60,-48,60,-65,18),(-77,15),(-70,8),(-78,5))
    for i in (-1,0,1):
        x=21*i
        p('282439',None,0,x-9,-43,(x,-16-5*abs(i)),(x+10,-43))
    line('646483',2.4,-53,-25,(-33,-47,-19,-49,-8,-49))
    push(-48,-49,-.25+.11*sin(t*7))
    for j in (-1,1):
        e(j*11,0,12,13,PINK,INKCAT,2,r=.34*j)
        line('bf1959',2,5*j,2,(14*j,-3))
    e(0,0,7,7,PINK,INKCAT,2);pop();pop()

def perform(story,t,beat,party):
    def k(*keys):return track(t,*keys)
    walk=1-ease(t,1.32,1.86)
    glide=ease(t,.32,1.92)
    dance=ease(t,1.51,2.11)*(1-ease(t,22.22,22.32))
    hold=1-ease(t,.29,.87)+ease(t,22.32,22.84)
    phase=beat*pi
    swing=sin(phase+.37)
    pulse=.5+.5*cos(2*phase)
    # The turns lead into a low, double-time hip bounce, then a reach and a hop.
    turn=k((0,0),(2.73,0),(3.07,1),(4.68,1),(5.03,0),
           (6.8,0),(7.06,-1),(7.78,-1),(8,0),(10.35,0),(10.73,-1),(12,-1),
           (12.4,0),(17.38,0),(17.7,1),(19.02,1),(19.39,0))
    low=abs(turn)
    back=3.04<t<4.74 or 10.68<t<12.07 or 17.68<t<19.08
    bounce=dance*((1-low)*pulse+low*(.5+.5*sin(phase*4-.62)))
    punch=ease(t,8.63,8.79)-ease(t,10.25,10.56)+ease(t,12.33,12.73)-ease(t,14.6,14.96)+ease(t,19.22,19.62)-ease(t,22.09,22.32)
    step=sin(14.14*t)
    jump=sum(leap(t,a,d,h) for a,d,h in [(1.39,.46,12),(8.67,.48,38),(12.17,.44,27),(15.71,.46,36),(20.9,.48,33),(21.75,.49,39)])
    x=180+walk*5*step+dance*k((9,0),(11,-10),(12.1,8),(13.2,-39),(14,39),(15.28,0),(16.48,-18),(17.45,2),(19,13),(20,-24),(21.3,19),(22.21,0))
    y=385+85*glide
    z=.65+.41*glide
    shadow(x,y,97*z,16*z,.69/(1+jump/30))
    for a in (-1,1):
        shadow(x+33*a,y,31*z,7*z,.55/(1+jump/20))
    push(x,y-jump,0,z,z)
    # Separate hip, shoulder and head transforms keep the shoes in contact.
    hx=dance*(17+5*low)*swing+turn*9
    hy=-72-4*abs(step)*walk+low*7+bounce*(13+10*low)
    sx=-turn*21-dance*7*sin(phase-.5)+low*hx*.34+walk*4*step
    sy=hy-62+low*10+3*sin(2*phase-.4)*dance
    head_x=sx-10*turn+dance*6*sin(phase-.99)
    head_y=sy-39+4*dance*sin(2*phase-1.1)+4*hold
    tilt=.058*walk*step+dance*(.143*sin(phase-.78)-.12*turn)+.035*sin(t*4)
    # Tail is delayed relative to the hips.
    def tail():
        side=k((6.42,1),(6.91,-1),(7.85,-1),(8.22,1),(10,1),(10.64,-1),(12.2,-1),(12.62,1))
        wag=sin(phase-1.25)*dance
        for col,w in [(INKCAT,18),(BLACK,12)]:
            line(col,w,hx+side*15,hy-2,(hx+side*82,hy+30+23*wag,hx+side*102,hy-32+13*wag,hx+side*73,hy-45-29*wag))
        line('77628c',2,hx+side*78,hy-41-29*wag,(hx+side*82,hy-33-23*wag))
    if not back:tail()
    soles=[]
    for j in (-1,1):
        lift=max(0,j*step)*18*walk+max(0,j*sin(phase))*punch*14+abs(jump)*.17
        fx=j*(29+17*dance+2*jump/10)-turn*6+punch*10*sin(phase)
        fy=-lift
        knee=(.49*(hx+fx)+j*(16+16*dance+11*bounce)-turn*16,(hy+fy)/2+.3*lift)
        for c,w in ((INKCAT,28),(BLACK,21)):
            line(c,w,hx+j*20,hy,knee,(fx,fy-10))
        soles.append((fx,fy,.018*j*lift,j))
    for args in soles:shoe(*args)
    push(hx,hy,-.17*dance*swing)
    p(DENIM,INKCAT,3,-40,-24,(-47,-4,-42,16,-40,25),(-6,24),(0,14),(6,24),(40,25),
      (44,4,46,-12,40,-24))
    for j in (-1,1):
        line('d3d8ff',3,9*j,20,(38*j,20),(40*j,-6))
        if back:
            p('4e30a3','b2a0ff',1.5,j*11,-4,(j*31,-4),(j*30,7),(j*20,11),(j*11,7))
    pop()
    # Construct sleeves and forearms from the moving shoulder and wrist positions.
    arms=[]
    for j in (-1,1):
        ax=sx+31*j
        ay=sy+10
        wrist_x=hx+j*51+walk*12*step
        wrist_y=hy-3+walk*19*j*step
        wrist_x+=j*17*dance*sin(phase*2+j)
        wrist_y-=dance*(12+13*cos(phase*2+j))
        if low:
            wrist_x=(1-low)*wrist_x+low*(hx+j*46-turn*18)
            wrist_y=(1-low)*wrist_y+low*(hy+20)
        weight=punch*(.56+.44*sin(phase*j+.3))
        wrist_x+=(sx+j*(99+7*pulse)-wrist_x)*weight
        wrist_y+=(sy-45-36*pulse-wrist_y)*weight
        wrist_x=(1-hold)*wrist_x+hold*(sx+37*j)
        wrist_y=(1-hold)*wrist_y+hold*(sy+32)
        elbow=(.5*(ax+wrist_x)+j*15,.5*(ay+wrist_y)+10)
        for col,w in ((INKCAT,23),(BLACK,18)):line(col,w,ax,ay,elbow,(wrist_x,wrist_y))
        for col,w in ((INKCAT,36),(LIME,30)):
            line(col,w,ax,ay,(ax*.25+elbow[0]*.75,ay*.25+elbow[1]*.75))
        arms.append((wrist_x,wrist_y,j))
    p(LIME,INKCAT,3,sx-22,sy-17,(sx-42,sy+8),(sx-40,sy+34,hx-46,hy-28,hx-43,hy-9),
      (hx-17,hy+1,hx+20,hy+1,hx+43,hy-9),(hx+46,hy-28,sx+40,sy+34,sx+42,sy+8),(sx+22,sy-17))
    line('7ac220',2,hx-39,hy-14,(hx-14,hy-5,hx+13,hy-5,hx+40,hy-14))
    if back:tail()
    push(head_x,head_y)
    twist=max(leap(t,a-.14,.28,1) for a in (3.04,4.74,10.68,12.07,17.68,19.08))
    m.c.scale(1-.25*twist,1+.03*twist)
    if back:back_head(t,tilt)
    else:
        voice=max((sin(pi*(t-a)/LINES[key][0]) for a,who,key in story['calls']
                   if who=='s' and 0<t-a<LINES[key][0]),default=0)
        head(t,(k((.1,.2),(.79,-.45),(1.6,.61),(3,-.55),(4.96,.86),(6.81,-.71),
             (9,.12),(21.8,.17),(22.41,.94),(22.99,0)),.87*hold+.15),tilt,.7+.24*hold,voice)
        if party:
            shift=k((8.75,-45),(9.06,4),(9.24,0),(21.94,0),(22.25,-5))
            glasses(0,shift,1,tilt,pulse)
    pop()
    if hold>.18:
        phone(sx,sy+32+2*sin(t*11),1.29*hold,MINT,pi/2+.06*sin(7*t))
    for u,v,j in arms:
        mitt(u,v,13,j*.24)
        if hold>.83:e(u-6*j,v-10+2*sin(28*t+j),5,8,BLACK,INKCAT,1.5)
    pop()

