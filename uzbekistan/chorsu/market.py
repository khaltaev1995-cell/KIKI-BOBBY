"""Reusable Chorsu exteriors and interior, illustrated in 360 x 640 stage units."""
from ..stage import *
from ..tea import non, cotton
from random import Random

MELON='60be3b'
COLORS[MELON]=('f6ff7d','b1ef36','54ca3e','0c934c','096e52')

def melon(x,y,r,angle=0,balloon=False):
    push(x,y,angle,r/32,r/32)
    if balloon:
        p(MELON,INK,1.4,0,27,(-5,37),(6,37))
    e(0,0,32,32,MELON)
    for j in range(-2,3):
        a=j*.405
        w=6-1.55*abs(j)
        pts=[]
        for side in (1,-1):
            for i in range(19):
                th=(i if side==1 else 18-i)*pi/18
                pts.append(((32*a+side*w*(.75+.22*cos(i*2.83+j)))*sin(th),-31.7*cos(th)))
        p('0c8941' if j%2 else '087c4a',None,0,*pts[0],*pts[1:])
    e(0,0,32,32,None,'164f44',1.8)
    if balloon:
        line('e2ffb9',3,-26,0,(-26,-10,-17,-23,-10,-23))
        shine(-9,-18,5,-.44)
        e(-15,-12,2,2,'fcffd3')
        line('d3ff52',1.5,24,-11,(29,1,24,12,18,17))
    pop()

def fruit(x,y,r,col=RED):
    push(x,y,0,r/10,r/10)
    e(0,0,10,10,col,'81283d',1)
    p(col,'81283d',1,-3,-8,(-5,-14),(-1,-12),(1,-15),(2,-12),(6,-14),(4,-8))
    e(4,-10,6,2.5,LEAF,'067252',.72,r=-.43)
    shine(-4,-4,3,-.76)
    e(-6,0,.94,.94,'fff9c4')
    pop()

def banner(x,y,w,col):
    push(x,y,0,w/130,w/130)
    for i in (-1,1):panel(56*i-2,-2,5,100,2,'9b4b39',INK,1)
    for i in range(8):
        u=-65+16.25*i
        c=col if i%2==0 else MILK
        p(c,'864161',.65,u*.8,-27,((u+16.25)*.8,-27),(u+16.25,0),(u,0))
        p(c,'864161',.72,u,0,(u,16,u+16.25,16,u+16.25,0))
    panel(-53,-30,106,4,2,BRASS,INK,1)
    line('ffd46a',1.7,-65,0,(65,0))
    pop()

def stall(x,y,z,kind):
    push(x,y,0,z,z)
    shadow(0,8,83,10,.55)
    for i in (-1,1):
        e(i*45,-4,14,14,'974745',INK,2)
        for j in range(8):
            a=pi*j/4
            line('ffc270',1.4,i*45,-4,(i*45+11*cos(a),-4+11*sin(a)))
        e(i*45,-4,4,4,SUN)
    banner(0,-94,136,[RED,JADE,PLUM,COBALT][kind])
    panel(-65,-34,130,24,4,WOOD,'993c33',1.7)
    for j in range(8):rosette(-55+15.7*j,-21,.46,'ffefa2',RED)
    panel(-68,-38,136,8,3,BRASS,'87353c',1.5)
    if kind==0:
        for j in range(3):
            for i in range(4-j):
                melon((i-1.5+j*.5)*30,-51-23*j,15,j*.39+sin(i*8))
    elif kind==1:
        for j in range(3):
            for i in range(4):
                non(-46+31*i,-49-14*j,.466)
    else:
        for j in range(4):
            for i in range(8-j):
                fruit((i-3.5+.5*j)*15,-44-j*11,8.35,RED if kind==2 else SUN)
    pop()

def dome():
    # Low tiled cap. Project successive rings of diamonds onto the curved roof.
    def point(theta,u):
        return (180+224*sin(theta)*u,104+113*u*u+15*u*cos(theta))
    for j in range(14):
        a,b=j/14,(j+1)/14
        for i in range(42):
            th=-pi/2+i*pi/42
            dt=pi/42
            l,r=point(th,a),point(th+dt,a)
            v,w=point(th,b),point(th+dt,b)
            c=['159eae','137f9d','1277aa','1093ab'][(i+j*2)%4]
            p(c,'86ece2',.39,*l,r,w,v)
            if j in (2,3,8,9,13) or (i+j)%4==0:
                p('70eadc' if j not in (3,9) else '06589e',None,0,*point(th+.5*dt,a),point(th+dt,(a+b)/2),point(th+.5*dt,b),point(th,(a+b)/2))
    for j in [3,5,10,12,14]:
        pts=[point(-pi/2+pi*i/96,j/14) for i in range(97)]
        line('005a92',2.7,*pts[0],*pts[1:])
        line('8ef4e8',.93,*pts[0],*pts[1:])
    for i in range(-8,9):
        th=i*.15
        x,y=point(th,.469)
        push(x,y,.13*sin(th),cos(th),1)
        p('07589b','9affdf',1.25,0,-10,(10,0),(0,10),(-10,0))
        rosette(0,0,.64,'48ede0','077da1')
        pop()
    for j in range(-13,14):
        x,y=point(j*.094,.786)
        push(x,y,-.12*sin(.094*j),cos(j*.094),1)
        rosette(0,0,1.02,'045b97','6af5db',8)
        pop()
    e(180,103,38,5,'006ca3','06417b',1.3)
    e(180,101,34,3,'5ce5ef')
    line('174377',1.2,180,101,(180,83))
    e(180,83,2.2,2.2,SUN)

def exterior():
    rect(0,0,360,320,'039be7','45e5ff','c5f6f7','ffe89b')
    glow(288,73,96,'fff1a0',.75)
    e(288,73,23,23,'fffbd9')
    for x,y in [(40,107),(317,135),(81,53)]:
        for i in range(6):
            e(x+(i-2.5)*17,y-9*sin(i*pi/5),17+3*sin(2*i),7+12*sin(i*pi/5),'fffaf0')
        e(x,y+3,63,6,'fffaf0')
    dome()
    rect(0,230,360,104,'137593','1d3561','853958')
    for i in range(27):
        x=i*14
        line('a4d1db',1.2,x,239,(x,323))
        if i%3==2:slab(x,252,11,62,'89f7f5',.23)
    for y in (255,278,301):line('ffe6c7',1,0,y,(360,y))
    for i in range(-4,5):
        x=180+54*i
        y=234-7*(i/4)**2
        push(x,y)
        p('fff4cf','905863',1,-27,91,(-32,91),(-32,-7),(32,-7),(32,91),(27,91),
          (26,61,27,26,0,9),(-27,26,-26,61,-27,91))
        line('eeb98b',4,-28,89,(-29,63,-30,23,0,6),(30,23,29,63,28,89))
        line('fffbe7',2,-29,90,(-29,63,-30,23,0,6),(30,23,29,63,29,90))
        panel(-32,74,10,17,1,WOOD)
        pop()
    for j,col in enumerate(('034e87','01abb5','9dfff0','006e94')):
        line(col,3,-4,219+j*2.7,(100,230+j*2.7,260,230+j*2.7,364,219+j*2.7))
    for j in range(7):
        rect(0,320+j*6,360,6,'ffefe1','f6be99','b87875')
    rect(0,362,360,280,'ffdead','ffbf8d','ffc67e','eda072')
    for x in range(-8,9):
        line('da866f',1,180+20*x,362,(180+77*x,646))
    for j in range(8):
        y=362+j*13+3.9*j*j
        line('dd8474',1.18,0,y,(360,y))
        line('ffe5ab',1,0,y+1.4,(360,y+1.4))
    for i in (-1,1):
        for j in range(16):
            e(180+i*(172+30*cos(7*j)),253+sin(11*j)*52,20,28,LEAF)
    for x,z,n in ((98,.42,3),(265,.43,1),(13,.85,0),(344,.87,2)):
        stall(x,399-66*(1-z),z,n)
    glow(74,151,146,'fffabb',.21)

def ceiling():
    rect(0,0,360,267,'3975a6','77cacc','efbd81')
    # Triangulated drum, ring beams and the luminous central oculus.
    def vertex(i,j):
        theta=(i+.5*(j%2))*pi/18
        return 180+cos(theta)*(50+28*j),64+11*j+sin(theta)*(16+12*j)
    for j in range(14):
        for i in range(36):
            a,b=vertex(i,j),vertex(i+1,j)
            c=vertex(i+(j%2),j+1)
            d=vertex(i+(j%2)+1,j+1)
            for idx,(r,s,v) in enumerate(((a,b,c),(b,c,d))):
                paint1=('447994','519ab4','41899b','478baa')[(i+2*j)%4]
                paint2=('8cdac9','70bbb4','75c5ce','72c8bc')[(i+j)%4]
                p(paint1 if idx else paint2,'fbe9bb',1.33,*r,s,v)
    for j in (2,6,9):
        arc=[vertex(i,j) for i in range(37)]
        line('367191',4,*arc[0],*arc[1:])
        line('ffedbe',2,*arc[0],*arc[1:])
    e(180,65,57,21,'408da1','ffe7b4',3)
    e(180,63,52,17,'fffee1','8ce5df',2)
    for j in range(16):
        a=j*pi/8
        line('5ebed5',1.2,180,63,(180+52*cos(a),63+17*sin(a)))
    glow(180,68,104,'ffffdc',.88)
    for x in (22,78,282,338):
        yy=158+22*cos(x)
        line('5b5165',1.4,x,6,(x,yy))
        e(x,yy,8,10,'fff4ba')
        p('1a577e','f6b255',1,x-13,yy,(x-5,yy-12),(x+5,yy-12),(x+13,yy))
        glow(x,yy+5,29,'fff38f',.82)

def spices(x,y,z,seed):
    rng=Random(seed)
    push(x,y,0,z,z)
    for i in range(6):
        c,d=[('bf2440','ff854a'),('ed7b16','ffde42'),('63306c','ca6f91'),
             ('588541','d6db4d'),('96431d','f09f39'),('ffd771','fff0ad')][(i+seed)%6]
        u=i*32
        h=rng.uniform(18,37)
        e(u,0,17,6,'ffd66d',INK,.9)
        p(c,None,0,u-16,0,(u-7,-h*.73,u,-h*1.27,u+5,-h*.83),(u+16,0))
        for j in range(90):
            v=rng.random()
            e(u+rng.uniform(-1,1)*(2+13*v),-h*(1-v),rng.uniform(.34,1.36),.93,d if j%2 else c,r=rng.random())
        p(COBALT,INK,.9,u-17,0,(u-14,13,u+14,13,u+17,0),(u,4))
        line('ffee9d',1.3,u-14,3,(u-9,8,u+7,8,u+14,3))
    pop()

def hall():
    ceiling()
    rect(0,235,360,416,'61305d','ffcd84','feb375','af525f')
    for i in range(-8,9):
        x=180+28*i
        y=205-22*(i/7)**2
        panel(x-15,y,30,137,3,'ffe2a4')
        panel(x-12,y+3,24,105,10,'864565')
        panel(x-9,y+7,18,33,8,'ffeab2')
        line('d08c6d',1,x,y+3,(x,y+41))
        e(x,y+61,8,8,'ffc251')
    for j in range(3):
        spices(7+j*134,246,.82,8+j)
    for i in range(40):
        y=252-24*((i-20)/20)**2
        line('3a5974',1.5,i*9,y-16,(i*9,y+10))
    for offset,w,c in [(7,13,'095877'),(4,7,'ef994c'),(1,4,'ffe794'),(-15,2,'233358')]:
        line(c,w,-4,230+offset,(95,261+offset,265,261+offset,364,230+offset))
    for i in range(5):
        x=17+i*82
        panel(x-4,260,8,101,2,WOOD)
        panel(x-9,262,18,9,2,BRASS)
    for i in range(3):
        spices(0+155*i,316,.97,7+i)
        spices(3+170*i,350,1.12,18+i)
    rect(0,356,360,133,'df7756','b83654','7e2353')
    for i in range(15):
        rosette(26*i,366,.88,CREAM,JADE)
    for side in (-1,1):
        push(180,0,0,side,1)
        for i in range(3):
            x=122+i*25
            line('613951',1.8,x,161,(x,291))
            for j in range(9):
                u=x+5*sin(j*4.88)
                y=219+i*7+j*8
                p(RED if i!=1 else BREAD,'a73738',.72,u,y,(u-16,y+2,u-5,y+16,u+4,y+20),(u+11,y+7,u+6,y+2,u,y))
                e(u,y,4,2,LEAF)
                shine(u-3,y+5,2,-1.2)
        pop()
    for a in (0,1):
        x=176+41*a
        alpha('fff7c5',.106)
        m.c.move_to(x,76);m.c.line_to(x+33,73);m.c.line_to(x-12,367);m.c.line_to(x-140,367);m.c.fill()

@lru_cache(6)
def location(name,res):
    return cache_layer(res,360,{'outside':exterior,'inside':hall}[name])

def place(name,res,t):
    paste(location(name,res),res)
    if name=='outside':
        for i in range(3):
            x=(t*39+32*i)%480-65
            y=88+10*i+7*sin(2*t+2*i)
            w=6*sin(14*t+i)
            line('265685',1.8,x-8,y-w,(x-4,y-w,x,y+2,x,y+4),(x+2,y,x+5,y-w,x+8,y-w))
    else:
        for i in range(23):
            x=184+105*sin(8*i+t*.49)
            spark(x,278-(i*76+18*t)%171,1.8+1.53*sin(t*4+i))

