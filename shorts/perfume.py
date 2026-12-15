"""A flower trail, a hiding spot and a surprise butterfly crown."""
from math import pi,sin,cos
import art
import characters as m
from characters import W,K,e,p,line,box,push,pop,clamp
from locations import background
from locations.artwork import flower,rect,sparkle
from director import camera
from motion import track,leap,settle
from pail import burst
from .stage import start,hero,panel,ease,cue

ROSE='fa2776'
METAL='ffcd5c'
art.PALETTE.update({'glassPink':('fff4ff','ffb6ec','fc4291','a51372'),
                    'glassGold':('fffda2','ffcc3c','db712c'),
                    'petal':('fffcca','ff8f2d','fc417e')})

def bottle(t):
    push(175,490)
    art.shadow(0,18,72,9,.42)
    panel(-6,-1,12,22,4,'a44c51',K,2.5)
    e(0,18,29,5,'d06c59',K,2)
    box(-7,0,14,18,'ac6a52')
    e(0,1,61,9,'fb936d',K,2)
    e(0,-5,62,8,'ffdf95',K,2)
    press=leap(t,.04,.41,1)
    push(0,-6,0,1,1-.039*press)
    line(K,6,0,-71,(35,-92,22,-56,44,-66))
    line('ffcd89',3,0,-71,(35,-92,22,-56,44,-66))
    e(46,-68,17-5*press,13,'glassPink',K,2)
    e(43,-74,6,2,'fff2f8',r=-.2)
    panel(-11,-78,22,29,4,'glassGold',K,2)
    panel(-16,-65,32,8,3,METAL,K,1.7)
    panel(-22,-80,24,10,2,'glassGold',K,1.8)
    panel(-13,-87+press*4,26,8,3,METAL,K,1.7)
    e(-21,-75,2,3,K)
    panel(-34,-56,68,55,16,'glassPink',K,2.5)
    panel(-28,-50,56,42,12,None,'fff3cc',1.5)
    line('fffdfb',4,-23,-35,(-23,-42,-19,-45,-15,-45))
    e(0,-28,15,15,'fff9cd','b65247',1.8)
    flower(0,-28,1.35,0)
    pop()
    pop()


def butterfly(t,x,y,z,i,still=0):
    colors=[ROSE,'ffbc15','9153fa','31e5e2','ff6f28']
    push(x,y,.19*sin(6*t+i),z,z)
    w=.72+.32*cos((9 if still else 28)*t+i)
    for j in (-1,1):
        push(0,0,0,w*j,1)
        e(9,-7,8.6,13,colors[i%5],K,2,.59)
        e(8,6,7,8.7,'petal',K,1.8,-.46)
        e(10,-8,4,6,'fff2c7',r=.65)
        e(10,6,2,2,W)
        line(K,1.5,0,-6,(4,-14))
        pop()
    e(0,1,2.8,10,K)
    pop()


def aroma(t,x,y,z,i):
    if z<=.01:
        return
    push(x,y,t*2+i,z,z)
    art.glow(0,0,19,'ff71ea',.67)
    if i%3:
        flower(0,0,1,i*3)
    else:
        sparkle(0,0,12)
    pop()


def shrub(t,x,y,index,shake):
    hue=['2b9c62','199f83','47a548'][index]
    art.shadow(x,y,64,9,.46)
    push(x,y,.08*shake*sin(t*24))
    for j in (-1,1):
        e(j*27,-32,31,36,'156958',K,1.9)
    e(0,-59,46,49,hue,'157354',2)
    e(0,-35,52,40,hue)
    for i in range(21):
        a=i*2.396
        u=cos(a)*(18+7*(i%5))
        v=-45+sin(a)*(24+6*(i%5))
        e(u,v,6,14,['0c875f','92d445','57b84f'][i%3],r=a+.45*sin(t+i))
    for i in range(7):
        flower(42*cos(i*12.7+index*2+i*5),-48+37*sin(i*5.52+index),1.02+.26*sin(i),[1,2,0][index])
    pop()


def draw(s,t,width):
    image=start(t,width)
    camera_c=m.c
    k=lambda *pairs:track(t,*pairs)
    cat=cue(t,s['kiki'])
    dog=cue(t,s['bobby'])
    if t<4.55:
        camera(camera_c,k((0,173),(1.62,182),(2.54,105),(3.48,180)),
               402,k((0,2.02),(1.14,1.03),(1.7,1.07),(2.58,1.66),(3.42,1.04)))
        background(t,'miracle',live=False,riders=False)
        reach=(164-55*ease(t,.49,.96),393+4*leap(t,.04,.42,1)+54*ease(t,.49,.96)) if t<.97 else None
        hero(True,t,78,469,1.19,cat,(.85,.2),tilt=.11*sin(t*4),
             reach=reach,gesture='scheme' if t>3.23 else None)
        hero(False,t,277,469,.645,dog,(.93,.57),tilt=.19*sin(t*3),closed=ease(t,3.54,3.78),
             reach=(252,366) if t>3.78 else None)
        bottle(t)
        if .22<t<1.94:
            for i in range(18):
                f=clamp((t-.22-i*.023)/1.11)
                aroma(t,154-69*f+f*14*sin(i*4),409+22*f+11*sin(i*7)*f,
                      (.65+.3*sin(i*4))*sin(pi*f)**.6,i)
        if t>1.24:
            x=k((1.24,362),(1.81,226),(2.55,95),(3.05,95),(4.55,-48))
            y=k((1.24,250),(1.81,301),(2.55,438),(3.05,438),(4.55,131))
            butterfly(t,x,y+8*sin(8*t),1,0)
        return image

    if t<7.32:
        # Run from the display to the hedge. Phase is driven by distance.
        camera(camera_c,180,377,1.045)
        d=track(t,(4.55,0),(7.32,92))
        background(t,'miracle',d,live=False,riders=False)
        f=ease(t,4.55,7.17)
        x=48+244*f
        lift=leap(t,6.18,.99,119)

        for i in range(14):
            u=(t*1.44+i/14)%1
            aroma(t,x-32-202*u,415-lift*.5+25*sin(8*u+i*5),1.52*(1-u)**.55,i)
        push()
        m.c.rectangle(0,0,360,525-67*ease(t,6.82,7.1))
        m.c.clip()
        hero(True,t,x,474+58*ease(t,6.81,7.19),1.12,cat,(.96,.36),walk=1,phase=(x+d)/117,
             lift=lift,hit=7.17)
        pop()
        for i in range(3):
            shrub(t,65+i*115+(1-f)*396,492,i,(i==2)*leap(t,7.09,.77,1))
        return image

    if t<13.88:
        camera(camera_c,k((7.3,180),(8.32,90),(9.1,180),(11.23,180),(12.55,249)),
               424,k((7.3,1.01),(8.33,1.33),(9.35,1.01),(11.37,1.02),(12.74,1.39),(13.8,1.025)))
        background(t,'miracle',92,live=False,riders=False)
        # Three possible hiding places. The scented trail turns up at the last bush.
        h=leap(t,9.36,1.21,1)
        r=ease(t,12.91,13.29)
        if h or r:
            lift=leap(t,12.96,.88,71)
            push()
            m.c.rectangle(219,0,150,459)
            m.c.clip()
            hero(True,t,292,532-77*h-112*r,1.08,cat,(-.91,.64),
                 lift=lift,tilt=-.12,shadow=False,face=-1)
            pop()
        for i in range(3):
            shrub(t,65+i*115,492,i,(i==2)*(leap(t,7.3,.6,1)+leap(t,12.67,.82,1)))
        push()
        m.c.set_source_rgba(1,.4,.86,.77*clamp((12.85-t)*3))
        m.c.set_line_width(7)
        for i in range(1+int(110*ease(t,7.33,10.76))):
            u=i/110
            m.c.line_to(31+260*u,475+18*sin(9*u+t)-88*u**6)
        m.c.stroke()
        pop()
        for i in range(16):
            u=i/15
            z=clamp((t-7.32-3.38*u)*4)*clamp((12.85-t)*3)
            aroma(t,31+260*u,475+18*sin(9*u+t)-88*u**6,1.24*z*(.8+.17*sin(i+6*t)),i)
        bx=k((7.3,-59),(8.18,47),(8.55,47),(9.55,96),(10.22,96),(11.53,173),(12.58,180),(13.46,133))
        speed=leap(t,7.3,.94,1)+leap(t,8.56,1,.6)+leap(t,10.22,1.33,.74)
        tilt=.32+.11*sin(23*t) if t<11.57 else -.19+.09*sin(7*t)
        hero(False,t,bx,553,.596,dog,(.96,.67 if t<11 else -.86),face=1,
             tilt=tilt,walk=speed,phase=(bx+60)/93,lift=leap(t,12.99,.62,44),hit=13.61)
        if t>=10.57:
            for i in range(4):
                f=ease(t,10.57+i*.19,11.89+i*.18)
                a=t*3+i*1.57
                butterfly(t,407-119*f+43*cos(a)*f,254+98*f+22*sin(a)-112*ease(t,12.95,13.31),.75,i)
        burst(291,370,t-12.96)
        return image

    zoom=k((13.88,1),(14.81,1.14),(15.62,1.91),(16.68,1.72),(17.34,1),(18.14,1.31),(19.97,1.07))
    camera(camera_c,k((14.53,180),(15.48,105),(16.86,111),(17.44,180)),381,zoom)
    background(t,'miracle',92,live=False,riders=False)
    bx=97-17*leap(t,16.92,.44,1)
    nose_y=404+4*sin(t*4)
    hero(False,t,bx,501,.68,dog,(.89,.09),face=1,tilt=-.14*leap(t,16.06,.88,1)+.15*settle(t,16.96),
         hit=17.35,cross=15.46<t<16.76,lift=leap(t,16.97,.44,34))
    hero(True,t,277,495,1.23,cat,(.87,-.58 if t>17.3 else -.13),face=-1,
         tilt=.14*sin(t*5),gesture='giggle' if cat=='laughing' else None,
         lift=leap(t,17.02,.62,39),hit=17.64)
    for i in range(5):
        f=ease(t,14.03+i*.12,15.53+i*.21)
        g=ease(t,16.96+i*.03,17.65+i*.064)
        a=t*3+i*1.27
        x0=264+68*cos(a)
        y0=304+41*sin(a)
        x1=138 if i==0 else 106+75*cos(a)
        y1=nose_y-26 if i==0 else 311+39*sin(a)
        x=(x0+(x1-x0)*f)*(1-g)+(bx+(i-2)*26)*g
        y=(y0+(y1-y0)*f)*(1-g)+(311+3.1*(i-2)**2+2*sin(t*6))*g
        y-=leap(t,16.96+i*.03,.72,62)
        butterfly(t,x,y,.89 if i==0 else .72,i,g>.9)
    if 16.96<t<17.52:
        for i in range(8):
            u=(t-16.96)/.56
            aroma(t,149+u*154,370-76*u+u*32*sin(i*5),.96*sin(pi*u),i)
    burst(bx,318,t-17.85)
    return image
