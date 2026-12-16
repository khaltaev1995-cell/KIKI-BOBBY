"""Shared face rig, ears, paws and lime tee for the two shop clerks."""
from .sets import *

LIME='b4fb16'
INKCAT='100f22'
COLORS[LIME]=('f2ff89','cfff28','adfa00','82e400','68b512')

def mitt(x,y,r,a=0):
    push(x,y,a,r/14,r/14)
    e(0,0,14,12,BLACK,INKCAT,2.1)
    for u in (-4,3):line('7977a0',1.3,u,10,(u-1,6))
    pop()

def eye(sign,t,dx,dy,lid,blink,tomcat=False):
    push(26*sign,-3,0,sign,1)
    # Outer lash rises while the inner corner sinks to form the scowl.
    outer=-21+lid*13
    inner=-7+lid*14
    if blink>.9:
        line('edd9e4',3,-21,3,(-11,7,12,8,22,-3))
    else:
        push()
        m.c.translate(0,4*blink)
        m.c.scale(1,1-blink)
        push()
        m.c.move_to(-26,inner)
        m.c.curve_to(-11,inner,11,outer,25,outer)
        m.c.line_to(30,32);m.c.line_to(-28,32);m.c.close_path();m.c.clip()
        e(0,0,23,24,MILK,'080822',3)
        push()
        m.c.save()
        m.c.scale(22,23);m.c.arc(0,0,1,0,2*pi);m.c.restore();m.c.clip()
        u=7*dx*sign-2;v=7*dy
        e(u,v,16,18,SUN,'915023',1.9)
        e(u,v,10.5,14,INKCAT)
        e(u+5*sign-2,v-5,4.5,4.6,'ffffff')
        e(u-6*sign,v+5,2.5,2.5,'fff9bb')
        pop();pop()
        if tomcat:
            line('080816',3.6,-24,inner,(-11,inner,11,outer,24,outer))
        else:
            line('080816',4.3,-24,inner,(-11,inner,11,outer,24,outer),(29,outer-5))
            line('080816',2.5,20,outer+4,(28,outer+2))
        pop()
    y=-16+lid*9
    line('070615',9 if tomcat else 7,-18,y,(-11,y,7,-30+lid*8,20,-29+lid*5))
    line('928bbb',2.1,-18,y-2,(-11,y-2,7,-32+lid*8,20,-31+lid*5))
    pop()

def forelock(t,back=False):
    # The same three tips are visible in both views.
    push(0,-47,.052*sin(8*t),-1 if back else 1,1)
    p(BLACK,INKCAT,2.5,-28,2,(-24,-10,-16,-21,-2,-25),(-6,-14),
      (4,-21,14,-26,31,-23),(17,-10),(32,-10),(23,-4,17,1,14,9))
    p('33334e',None,0,-28,1,(-6,-11),(17,-10),(23,0),(0,13),(3,4),(-17,12),(-12,5))
    line('8281a2',2.2,-19,-5,(-16,-12,-12,-15,-9,-17))
    line('666588',2,-4,-9,(3,-14,11,-18,18,-18))
    pop()

def head(t,look,angle,irritated,voice,*,tomcat=False):
    push(0,0,angle)
    for j in (-1,1):
        push(j*47,-28,j*(.11+.06*sin(7*t+j)+irritated*.17),j,1)
        p(BLACK,INKCAT,3,-28,-7,(15,-61,27,-56,22,22))
        p('ed799c','a45274',1.9,-9,-8,(17,-40,19,-42,14,9))
        p('ffb6b8',None,0,-5,-8,(15,-30),(9,-5))
        pop()
    p(BLACK,INKCAT,3.3,-70,-7,(-66,-46,-39,-57,0,-57),
        (43,-57,65,-40,70,-5),(79,5),(70,7),(78,16),(64,18),
        (53,59,-50,59,-66,18),(-78,15),(-69,7),(-78,5))
    line('615d83',2,-61,-28,(-55,-41,-29,-54,2,-54))
    if tomcat:forelock(t)
    else:p('33334d',None,0,-29,-45,(-21,-51,-13,-60,7,-61),(-3,-55),(16,-53),(2,-38),(3,-48),(-12,-39),(-8,-49))
    for j in (-1,1):
        if tomcat:
            for x,y in ((34,21),(39,26),(31,29)):e(j*x,y,1.65,1.65,'9691a9')
        else:e(j*50,20,9,4,'cd6889',r=.12*j)
        for y in (18,25):
            line('aca8d5',1.68,44*j,y,(83*j,y-6+(y-18)*1.24+2*sin(4*t)))
    blink=m.eyelids(t,(9.64,12.22,14.63,16.91,20.83,22.68))
    for j in (-1,1):eye(j,t,*look,irritated,blink,tomcat)
    e(0,28,31 if tomcat else 29,15,'5a5b73' if tomcat else '484860')
    p('211e33' if tomcat else 'ff8da2',INKCAT,2,-7,19,(-10,13,10,13,7,19),(2,26,-3,26,-7,19))
    shine(-3,17,2)
    if voice>.01:
        e(0,33,7+6*voice,3+5*voice,'080817')
        e(0,35+voice*2,6,1+2*voice,'fb8cad')
    else:
        line('0b0a1b',3.8,-14,36,(-8,26-irritated*6,7,26-irritated*6,15,36))
        line('afa6be',1.33,-5,35,(0,33,5,35,6,36))
    if tomcat:
        pop()
        return
    # Small satin bow above the right ear.
    push(48,-50,.31+.05*sin(6*t))
    for j in (-1,1):
        push(0,0,0,j,1)
        p(PINK,INKCAT,2.2,0,0,(22,-26,25,-13,19,11),(16,16,6,8,0,0))
        line('a51a66',2,5,1,(14,-3))
        pop()
    e(0,0,7,7,PINK,INKCAT,2);shine(-2,-3,2.3)
    pop();pop()

def clerk(story,t):
    def k(*pairs):return track(t,*pairs)
    vex=k((8,.24),(12,.29),(12.99,.9),(14.96,1),(15.56,.48),(18.26,.37),
          (18.68,.8),(20.81,1),(22.51,.96),(23.37,.34))
    brush=ease(t,13.16,13.53)-ease(t,14.21,14.68)
    stare=ease(t,20.22,20.67)-ease(t,22.69,23.02)
    playing=1-max(stare,brush)
    drop=7*brush+12*stare
    hx=180+4*sin(5*t)*playing+4*sin(t*9)*stare
    hy=189+2.2*sin(4*t)-stare*11-5*brush+3.8*settle(t,12.64)
    angle=.045*sin(t*8)*playing-.08*brush+stare*.075*sin(t*7)
    dx=k((8,0),(13,.1),(13.65,-.8),(14.34,-.73),(14.65,0),
         (20.1,0),(20.81,-.88),(21.37,.83),(21.85,.61),(22.12,-.29),(22.84,0))
    dy=k((8,.94),(13,.96),(13.7,.24),(14.55,.93),(20.16,.91),(20.6,.34),(21.65,.5),
         (22.15,-.78),(22.52,-.78),(22.92,.89))
    dx+=.33*sin(9*t)*playing
    # Tail, short sleeves, ribbed collar and contrasting hem.
    for c,w in [(INKCAT,18),(BLACK,12)]:
        line(c,w,221,320,(253,270,282,321,288,266+12*sin(6*t)))
    push(180,234)
    p(LIME,INKCAT,3,-24,-20,(-70,6),(-79,45),(-49,55),(-45,42),(-44,99),
      (44,99),(45,42),(49,55),(79,45),(70,6),(24,-20))
    for j in (-1,1):
        line('609622',2.3,j*51,48,(j*77,40))
        line('eeff9b',2.1,j*48,42,(j*51,20))
        line('77bd1c',2.3,j*43,58,(j*32,49))
    e(0,-2,28,16,BLACK,'70a51e',3)
    line('ecff77',2,-28,4,(-14,23,14,23,28,4))
    pop()
    voice=max((sin(pi*(t-a)/LINES[key][0]) for a,who,key in story['calls']
               if who=='s' and 0<t-a<LINES[key][0]),default=0)
    push(hx,hy)
    head(t,(dx,dy),angle,vex,voice)
    pop()
    if 13.32<t<14.28 or 20.54<t<21.33:
        push(hx-69,hy-60,.12*sin(22*t))
        for j in range(4):
            push(0,0,pi*j/2)
            for c,w in [(INK,5),('ff3d52',3)]:
                line(c,w,2,13,(3,6,5,3,12,2))
            pop()
        pop()
    xx=180+brush*22+sin(t*9)*4*playing
    yy=289+3*sin(t*14)*playing+drop
    phi=.11*sin(8*t)*playing-.12*brush
    for j in (-1,1):
        u,v=xx+j*38*cos(phi),yy+j*38*sin(phi)
        if j==-1:
            u+=brush*(-46+14*sin(t*27))
            v+=brush*(-58+9*cos(t*27))
        for c,w in [(INKCAT,23),(BLACK,18)]:
            line(c,w,180+j*63,279,(180+j*61,305,u+j*13,v+10,u,v))
        if j==-1 and brush>.16:
            mitt(u,v,15,.3*sin(t*28))
            for n in (-1,0,1):e(u+8*n,v-12+3*abs(n),4.5,5,BLACK,INKCAT,1)
            e(u,v,7,5,'ea839a')
        else:mitt(u,v,14,.3*j)
    phone(xx,yy,1.27,MINT,phi+pi/2)
    for j in (-1,1):
        if j==-1 and brush>.16:continue
        u=xx+36*j*cos(phi);v=yy+36*j*sin(phi)
        mitt(u,v+6,10,j*.14)
        e(u-j*4,v-10+playing*4*cos(t*30+j),5.2,8,BLACK,INKCAT,1.75,r=j*.51)
    glow(xx,yy-16,61,'50e5ff',.14+.09*sin(t*13)*playing)

def desk(t,press):
    rect(0,351,360,66,'ffc98c','e19262','b45959')
    for j in range(31):box(j*12,366,3,45,'d27e51')
    panel(-5,312,370,56,7,MILK,'765687',2)
    panel(-7,366,375,11,4,WOOD,INK,1.6)
    line('ffe7af',3,0,368,(360,368))
    for j in (-1,1):
        for i in range(3):
            x=180+j*(78+i*34)
            y=345+5*cos(i*4)
            shadow(x,y,24,5,.5)
            line('9ea3b8',3,x,y-10,(x+13,y-6,x+18,y-5,x+18,y-16))
            panel(x-12,y-4,24,5,2,MILK,'858ba9',1)
            phone(x,y-27,.81,((BLUE,LILAC,CORAL) if j==1 else (LILAC,MINT,PINK))[i],.06*j,i%2==0)
    push(180,361)
    shadow(0,1,39,6,.54)
    panel(-28,-6,56,10,4,RED,INK,2)
    line('fff19b',1.7,-21,-3,(21,-3))
    push(0,0,0,1,1-.21*press)
    panel(-3,-35,6,11,2,BRASS,INK,1.8)
    e(0,-35,9,3,BRASS,INK,1.7)
    p(BRASS,INK,2,-24,-7,(-23,-38,22,-38,24,-7))
    shine(-9,-20,6,-.63)
    line('ce6025',2,-20,-11,(20,-11))
    pop();pop()

