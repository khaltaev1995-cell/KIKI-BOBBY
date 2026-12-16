"""A vine-shaded courtyard, carved wood, suzani, cotton-pattern porcelain."""
from .stage import *

def lantern(x,y,z,t):
    push(x,y,.057*sin(2*t+x),z,z)
    line('512553',3,0,-192,(0,0))
    e(0,-5,4,9,None,BRASS,2)
    p(BRASS,INK,2,0,-3,(-15,11),(-21,37),(0,54),(21,37),(15,11))
    p('ffef98',INK,1,-13,12,(13,12),(18,35),(0,45),(-18,35))
    e(0,27,10,14,'fff6ac')
    for j in (-1,1):line('9e4931',1.8,7*j,12,(9*j,39))
    for h in (10,38):panel(-19,h-2,38,5,2,BRASS,INK,1)
    e(0,55,4,5,SUN,INK,1.3)
    glow(0,29,52,'ffca46',.49+.13*sin(4*t+x))
    pop()

def vine(x,y,z):
    push(x,y,0,z,z)
    for j in range(5):
        for i in range(5-j):
            u=i*10-20+j*5
            e(u,9*j+2*sin(i*4),6.3,6.8,VIO,'4c216c',.94)
            shine(u-1,9*j-2,1.62)
    for j in (-1,1):
        push(0,-6,.31*j,j,1)
        p(LEAF,'106454',1,1,1,(5,-21),(14,-13),(28,-18),(27,-9),(42,-5),(23,5),(27,12),(9,12))
        line('99fb84',1,4,1,(28,-5))
        pop()
    pop()

def pillow(x,y,z,a,col):
    push(x,y,a,z,z)
    panel(-58,-44,116,88,14,col,INK,2)
    panel(-52,-38,104,76,11,None,'ffdf76',2)
    for i in (-1,1):
        for j in (-1,1):
            rosette(39*i,25*j,.93,TEAL,PLUM)
            e(i*48,j*36,4,4,BRASS)
    rosette(0,0,2.86,CREAM,RED,12)
    rosette(0,0,1.5,PLUM,SUN)
    pop()

def courtyard():
    rect(0,0,360,645,'4ad8fc','ffe8b4','fff0ab','df975d')
    glow(215,172,138,'ffea95',.9)
    e(217,153,33,33,'fff6c1')
    for i in range(4):
        x=43+i*91;y=91+66*abs(sin(i*6.92))
        for u,v,r in [(-12,0,13),(9,-6,20),(18,2,17),(1,9,44)]:e(x+u,y+v,r,r*.36,'fff8dd')
    # The tiled dome and sunlit walls behind the courtyard.
    for x in (107,260):
        rect(x-8,174,16,125,'efa561','fff6bb','d58264',side=True)
        for j in range(5):box(x-9,183+18*j,18,3,'358f9e')
        e(x,170,11,10,TEAL);line('b66939',2,x,170,(x,151))
        panel(x-12,174,24,7,1,'3e7699')
    e(181,237,79,69,JADE)
    for i in range(-8,9):
        u=i/8
        line('39eacc' if i%2 else '128bb2',1.5,181,169,(181+66*u,173,181+78*u,203,181+80*u,235))
    rect(99,227,165,58,'3bb6b8','226ca6','194e84')
    for x in range(110,263,16):
        p('ffc365','5a6081',1,x-5,256,(x-5,240),(x,235),(x+5,240),(x+5,256))
    for x in (12,81,279,342):
        for j in range(21):
            e(x+42*sin(5.1*j),236+33*cos(3*j),23,29,LEAF)
    for x in range(0,360,7):
        e(x,280+6*sin(x*2),5,7,(PINK,SUN,RED)[x%3])
    # Pointed wooden opening lined with blue and gold ceramic stars.
    for side in (-1,1):
        push(180,0,0,side,1)
        p('733147',INK,2,0,43,(80,69,131,107,137,166),(137,315),(194,315),(194,-10),(0,-10))
        for col,width in [('be6141',34),('f5ab51',24),('1962ae',21),('08adb8',15)]:
            line(col,width,0,43,(80,69,131,107,137,166),(137,310))
        for i in range(17):
            s=i/16
            x=3*(1-s)**2*s*80+3*(1-s)*s*s*131+s**3*137
            y=(1-s)**3*43+3*(1-s)**2*s*69+3*(1-s)*s*s*107+s**3*166
            rosette(x,y,.43,CREAM,'eb4255',6)
        for x in (151,165,178):
            line('b9643f',3,x,0,(x,344))
        for i in range(8):rosette(137,180+16*i,.59,'fffaca',PLUM)
        for y in (167,278):
            for j,w in enumerate([47,40,32]):
                panel(152-w/2,y+6*j,w,7,2,WOOD,INK,1)
        pop()
    for j in range(59):
        x=7*j-18
        e(x,18+21*sin(j*.28),21,27,LEAF,r=.46*sin(j))
    for i,x in enumerate((17,87,149,232,299,348)):vine(x,35+15*sin(i*6.97),.8+.19*sin(i))
    rect(0,291,360,147,'e28849','823246')
    for i in range(13):
        x=30*i
        line('f7ad50',5,x-13,325,(x+16,296))
        line('f7ad50',5,x-13,296,(x+16,325))
    panel(-16,326,392,204,23,PLUM,INK,3)
    for i in range(9):rosette(i*46,348,.92,'ffd887',TEAL)
    pillow(36,350,1.15,-.29,VIO);pillow(323,344,1.18,.3,TEAL)
    pillow(171,350,1.1,-.06,RED)
    rect(0,411,360,237,'e91c62','871345')
    for j in range(3):
        for i in range(10):
            rosette(42*i,526+43*j,1.41,'ff9570',NAVY)

@lru_cache(2)
def garden(res):return cache_layer(res,360,courtyard)

def cotton(x,y,z):
    push(x,y,0,z,z)
    for j in (-1,0,1):e(3.4*j,-1+abs(j),3.5,4.35,'fffbed')
    for j in (-1,1):line('80e3ff',1.2,0,6,(6*j,3,7*j,1,7*j,-1))
    pop()

def cup(x,y,z,a=0,empty=False):
    push(x,y,a,z,z)
    panel(-10,12,20,5,2,MILK,INK,1.5)
    p(COBALT,INK,1.7,-23,-5,(-20,23,20,23,23,-5))
    e(0,-5,23,5,CREAM,INK,1.4)
    e(0,-5,19,3.4,'8b3918' if not empty else 'badaff')
    if not empty:e(-6,-5,8,.94,'ffb435')
    cotton(0,6,.9)
    for i in (-1,1):cotton(i*13,4,.54)
    pop()

def teapot(x,y,z):
    push(x,y,0,z,z)
    shadow(2,0,51,9,.63)
    e(-25,-28,19,17,None,K,10)
    e(-25,-28,19,17,None,COBALT,6.6)
    p(COBALT,K,2,14,-27,(33,-30,28,-46,42,-49),(53,-49),(35,-39,54,-17,19,-11))
    line('fffeb6',2,40,-47,(50,-47))
    panel(-20,-8,40,8,3,MILK,INK,1.5)
    e(0,-26,30,23,COBALT,INK,2)
    e(0,-47,23,6,MILK,INK,1.5)
    e(0,-49,21,6,COBALT,INK,1.2)
    e(0,-56,6,5,SUN,INK,1.4)
    line('ffcf4e',1.6,-24,-37,(0,-33,20,-37,25,-37))
    for i in (-1,1):cotton(i*18,-26,.97)
    cotton(0,-22,1.87)
    line('baf2ff',1.6,-21,-12,(-6,-7,14,-9,20,-12))
    pop()

def non(x,y,z):
    push(x,y,0,z,z*.76)
    e(0,5,37,35,BREAD,'743242',2)
    e(0,0,36,35,BREAD,'a14a24',2)
    e(0,0,21,20,'ba5725')
    e(0,1,18,17,'ffbc55')
    for i in range(22):
        push(0,0,2*pi*i/22)
        line('e07a27',1.6,0,-22,(2,-32))
        e(0,-26,1,2,CREAM,r=.4)
        e(4,-31,.7,1.6,CREAM,r=.8)
        e(0,-14,1.5,1.5,'953626')
        if i%2==0:e(0,-8,1,1,'612432')
        pop()
    pop()

def table():
    for x in (47,313):
        panel(x-14,517,28,66,5,WOOD,INK,2.4)
        for y in (540,568):panel(x-17,y,34,8,3,BRASS,INK,2)
    panel(10,430,340,102,24,WOOD,INK,3)
    p('fff8df',INK,3,32,391,(328,391),(340,391,365,504,344,510),(16,510),(-6,510,17,391,32,391))
    push();m.c.rectangle(21,394,318,112);m.c.clip()
    for i in range(5):
        y=394+i*27
        line('ffdfad',1,20,y,(341,y))
    pop()
    panel(9,498,342,34,6,JADE,INK,1.6)
    for j in range(15):
        x=17+j*23
        p('ffed9a',None,0,x,501,(x+11,515),(x,529),(x-9,515))
        p('dd2256',None,0,x,506,(x+6,515),(x,523),(x-5,515))
        e(x,515,2.5,3,CREAM)
        line('ffdd88',2,x,533,(x,544))
    teapot(61,486,1.07)
    e(280,478,54,15,COBALT,INK,1.8);e(280,475,50,13,CREAM)
    non(288,459,1.06)
    for j in range(10):
        e(238+14*cos(1.9*j),466+11*sin(3*j),6.4,7.5,VIO,'662769',.9)
    e(234,449,12,6,LEAF,r=.45)

def kosa(x,y,z,a):
    push(x,y,a,z,z)
    panel(-23,-49,46,9,3,COBALT,INK,2)
    p(COBALT,INK,2.1,-51,-5,(-45,-59,43,-59,51,-5))
    for i in range(-2,3):cotton(17*i,-18+abs(i),1.18 if not i else .88)
    line('e2faff',2,-38,-27,(-11,-32,14,-32,39,-27))
    panel(-53,-10,106,9,4,MILK,INK,2)
    line('ffa82c',2,-48,-6,(48,-6))
    pop()

