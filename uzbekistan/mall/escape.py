"""Jacket rig and the trip from the stalls to the mall."""
from .theatre import *

def note_icon(x,y,z,a):
    if z<.01:return
    push(x,y,a,z,z)
    glow(0,0,30,'b4ff00',.72)
    for color,w in [(INKCAT,9),('cbff23',5)]:
        line(color,w,-8,9,(-8,-10),(10,-15),(10,5))
        e(-13,10,w*.52+4,w*.48+2,color,r=-.41)
        e(5,6,w*.52+4,w*.48+2,color,r=-.41)
    pop()

def pants():
    p(DENIM,INKCAT,3,-40,-24,(-47,-4,-42,16,-40,25),(-6,24),(0,14),(6,24),(40,25),
      (44,4,46,-12,40,-24))
    for j in (-1,1):line('d3d8ff',3,9*j,20,(38*j,20),(40*j,-6))

def tee():
    p(LIME,INKCAT,3,-20,-13,(-43,5),(-40,29,-48,47,-43,63),
      (-24,70,23,70,43,63),(48,47,40,29,43,5),(20,-13))
    line('7aba18',2,-40,58,(-14,67,14,67,40,58))

def arm(j,u,v,knee):
    for c,w in [(INKCAT,24),(BLACK,18)]:line(c,w,32*j,9,knee,(u,v))
    for c,w in [(INKCAT,35),(LIME,29)]:
        line(c,w,32*j,9,(8*j+.75*knee[0],2+.75*knee[1]))

def flying_coat(t):
    u=(t-13.53)/.79
    if 0<=u<=1:
        push(180-337*u,383-242*sin(2.55*u),-4.9*u,1.19-.45*u,1.19-.45*u)
        loose(1.02-.88*ease(u,0,.44),u*7)
        pop()

def audience(t,res,beat):
    light(t,False,res)
    hear=ease(t,9.79,10.27)
    dance=ease(t,10.23,11.33)
    turn=ease(t,13.93,14.56)
    depart=ease(t,14.23,14.79)
    opening=ease(t,13.035,13.38)
    coat_on=t<13.53
    zipdown=ease(t,12.34,12.84)
    shrug=ease(t,12.84,13.22)-ease(t,13.43,13.9)
    wow=leap(t,9.83,.61,1)+leap(t,13.06,.4,1)
    rise=ease(t,11.32,11.82)
    hop=leap(t,11.36,.57,38)+leap(t,13.17,.47,18)+leap(t,14.28,.46,26)
    groove=sin(beat*pi)
    pulse=.5+.5*cos(beat*2*pi)
    sway=sin((t-3.04)*6.81)*(1-hear)+groove*dance
    x=180+6*sway+188*depart-10*turn
    y=531-5*(1-rise)
    z=1.24
    shadow(x,y,114,19,.77)
    glow(315,270,208,'acff19',.56*hear*(.57+.42*pulse))
    flying_coat(t)
    push(x,y-hop,0,z,z)
    hy=-52-22*rise+6*pulse*dance
    for c,w in [(INKCAT,19),(BLACK,13)]:line(c,w,-17,hy,(-81,hy+36,-107,hy+3,-83,hy-29+15*sway))
    for j in (-1,1):
        fx=j*(33+7*rise)+12*turn
        fy=-5-(10*dance*pulse if j==1 else 0)-12*turn*(j==-1)
        for c,w in [(INKCAT,29),(BLACK,21)]:line(c,w,j*21,hy,(j*47,hy*.62),(fx,fy-8))
        shoe(fx,fy,.17*sway*j,j)
    push(0,hy);pants();pop()
    sx=4*sway+9*hear+11*turn
    sy=hy-67+6*shrug-8*wow+4*turn
    push(sx,sy,.052*sway+.14*turn)
    if coat_on and opening>0:
        panel(-84*opening,2,168*opening,75,10,'661938',INKCAT,2)
    hands=[]
    for j in (-1,1):
        clap=.5-.5*cos(2*pi*(t-3.29)/.46154)
        u=j*(12+clap*30)
        v=36+9*sway-6*clap
        wait=ease(t,9.8,10.35)
        u+=(j*54-u)*wait
        v+=(54+8*groove*j-v)*wait
        grab=ease(t,11.96,12.31)
        u+=(j*(6 if j==1 else 22)-u)*grab
        v+=((14+54*zipdown if j==1 else 56)-v)*grab
        u+=(j*101-u)*opening
        v+=(-4-v)*opening
        u+=(j*56+turn*18-u)*ease(t,13.53,14.17)
        v+=(45-32*j*turn-v)*ease(t,13.53,14.17)
        elbow=(j*(54+opening*16),37+15*zipdown-27*opening)
        arm(j,u,v,elbow)
        if coat_on:sleeve(32*j,9,elbow,u,v)
        hands.append((u,v,j))
    tee()
    if coat_on:
        coat(opening*1.16)
        if opening<.62:
            panel(-3,10+54*zipdown,6,12,2,BRASS,INKCAT,1)
            e(0,19+54*zipdown,2.5,3,INKCAT,GOLD,1.5)
        for u,v,j in hands:
            for c,w in [(INKCAT,30),(PUFF,25)]:
                line(c,w,u,v,(u*.65+j*(19+opening*8),v*.67+14))
            e(u,v,15,14,'532142',GOLD,2)
    push(5*hear-2*sway,-39+3*sway-6*wow)
    dx=track(t,(3,-.36),(4.1,.37),(5.3,-.24),(9.78,0),(10,.98),(11.8,.83),
             (12.28,-.17),(12.8,.1),(13.16,.92))
    dy=track(t,(5,-.5),(9.77,-.45),(10.11,.08),(11.74,0),(12.31,.93),(12.85,.91),(13.16,-.1))
    head(t+(.64 if t<6 else 0),(dx,dy),-.1*sway+.19*hear-.14*rise,
         .37-.92*hear+1.23*rise-.85*wow,.75*wow,tomcat=True)
    pop()
    for u,v,j in hands:mitt(u,v,13,.3*j)
    pop();pop()
    if 3<t<5.5:
        for i in range(2):
            f=((t-3.41-i*.83)%1.74)/1.74
            heart(86-27*f+17*sin(6*f),303-172*f,.78*sin(pi*f),-.2)
    if 9.78<t<12.33:
        for i in range(4):
            u=(t-9.78-i*.47)/.95
            if 0<u<1:note_icon(337-79*u,268-113*u+12*sin(7*u),1.03*sin(u*pi),.26*sin(9*u))
        if t<10.43:rays(250,215,t)
    if t>13.17:
        glint(x,371,t,13.2)
        spark(x+22,388,12*leap(t,13.47,.51,1))

def sprint(t,x,y,z,phase):
    # Opposite leg/arm phases, toe-off and airborne recovery.
    a=phase*pi*2
    lift=17*sin(a)**2
    shadow(x,y,105*z,15*z,.74-lift*.015)
    push(x,y-lift,.03*sin(a),z,z)
    for c,w in [(INKCAT,19),(BLACK,13)]:
        line(c,w,-21,-77,(-68,-32,-88,-111,-131,-81+14*sin(a-.72)))
    for j in (1,-1):
        stride=cos(a)*j
        swing=max(0,-j*sin(a))
        fx=50*stride-20*swing
        fy=-5-36*swing
        knee=(24+27*stride+13*swing,-38-20*swing)
        for col,w in [(INKCAT,28),(BLACK,21)]:line(col,w,j*8,-70,knee,(fx,fy-9))
        shoe(fx,fy,.8*swing-.26*stride,1)
    push(0,-74,.17, .79,1);pants();pop()
    push(21,-135,.31,.87,1)
    d=cos(a+.22)
    for j in (1,-1):
        if j==-1:tee()
        u=j*(15-66*d)
        v=38-31*abs(d)-j*18*d
        arm(j,u,v,(j*(33-40*d),48-19*abs(d)))
        mitt(u,v,14)
    pop()
    push(37,-170+4*sin(a-.27),.16+.045*sin(a),.9,1)
    head(t,(1,-.03),.03,.89,.48+.27*sin(a),tomcat=True)
    pop();pop()

def run_hall(t,res,beat):
    a=(t-15.38)/3.10
    shift=a*400
    paste(scenery(1,res),res,shift)
    slab(0,0,360,640,'260b55',.34+.42*a)
    for i in range(8):
        x=(152*i-1460*a)%800-128
        if x>402:continue
        c=('ff63f7','8d69ff','32e9ff')[i%3]
        box(x,158,9,260,'432269')
        box(x+3,158,3.2,260,c)
        glow(x,355,73,c,.51)
        for j in range(4):
            line(c,4,x+11+j*26,236,(x+20+j*26,245),(x+11+j*26,254))
    for j in range(6):
        line('ff97f5' if j%2 else '78ebff',1.8,0,429+j*j*9,(360,429+j*j*9))
    glow(360,237,319,'c73dff',.32+.48*a)
    for i in range(3):
        u=(a*3+i/3)%1
        note_icon(400-u*285,190-66*sin(pi*u+i),.81*sin(pi*u),-.23)
    for i in range(11):
        u=(a*11+i*.231)%1
        y=282+i*21
        line('fdfbbb' if i%3 else '84ebff',1.7,124-u*202,y,(167-u*211,y))
    for j in range(4):
        q=(beat+j*.25)%1
        e(110-q*101,468-21*q-16*sin(q*9+j),1+q*14,2+q*7,MILK)
    x=track(a,(0,27),(.14,144),(.39,185),(.62,137),(.83,184),(1,357))
    jump=leap(a,.69,.19,68)
    if a>.53:
        # A small rolling case under the jump.
        u=180-1430*(a-.785)
        for j in (-1,1):e(u+j*22,479,7,7,NAVY,INK,2)
        panel(u-9,408,18,32,3,None,INKCAT,4)
        panel(u-32,428,64,49,9,CORAL,INK,2.6)
        star(u,451,14)
    sprint(t,x,477-jump,1.06-.135*jump/68,(t-14.56)/.43557)
    for i in range(3):
        u=(a*1803+157*i)%511
        line('ffffff',2.4,395-u,516+41*i,(511-u,516+41*i))
