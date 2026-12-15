"""Office furniture, button travel and framing props."""
from .cast import *

def desk(y=258):
    push(0,y)
    rect(-20,0,680,135,'ffba74','ffdb8d','f78b51','cd5254')
    for i in range(3):
        a=i*31+12
        line('f39e64',1,-10,a,(650,a))
        line('ffe6a6',1,-10,a+2,(650,a+2))
    for j in range(67):
        e(57*j%640,7+(17*j)%83,11+9*sin(j),.63,'ffb76a')
    panel(-12,79,664,42,6,WOOD,INK,2)
    line('ffe490',2,0,82,(640,82))
    pop()

def pencils(x,y,z):
    push(x,y,0,z,z)
    shadow(2,0,48,6,.54)
    for i in range(4):
        push(-14+i*9,-29,(i-1.4)*.21)
        panel(-4,-62,8,58,1,[RED,VIO,SKY,SUN][i],INK,1.2)
        p(W,INK,1,-4,-62,(0,-73),(4,-62))
        p(INK,None,0,-2,-68,(0,-73),(2,-68))
        line('ffffdb',1,-2,-59,(-2,-35))
        pop()
    panel(-25,-46,50,46,9,TEAL,INK,2)
    panel(-27,-49,54,9,4,MILK,INK,1.6)
    heart(0,-22,.68)
    pop()

def mug(x,y,z):
    push(x,y,0,z,z)
    shadow(1,0,46,8,.66)
    e(25,-21,15,14,MILK,INK,2);e(25,-21,8,7,WOOD,INK,1)
    panel(-27,-49,54,48,10,SUN,INK,2)
    e(0,-48,27,6,MILK,INK,2);e(0,-47,22,3,B)
    line('fffcd0',3,-20,-38,(-20,-22))
    heart(3,-23,.68)
    pop()

def computer(x,y,z,kind='b'):
    push(x,y,0,z,z)
    shadow(3,0,121,10,.66)
    panel(-15,-46,30,42,5,MILK,INK,3)
    panel(-47,-9,94,9,4,MILK,INK,2)
    panel(-102,-167,204,141,14,VIO,INK,3)
    panel(-101,-166,198,136,12,NAVY,INK,2)
    panel(-94,-157,184,112,6,SKY)
    photo(kind,0,-102,.64,-.058)
    for i,col in enumerate((RED,TEAL,SUN)):
        pin(-81,-141+i*16,col)
    e(0,-37,3,3,'97ffbc')
    line('8781c3',2,-86,-161,(79,-161))
    pop()

def keys(x,y,z,t):
    push(x,y,0,z,z)
    shadow(1,1,99,12,.65)
    panel(-84,-25,168,32,7,'514784',INK,2)
    panel(-84,-29,168,31,6,MILK,INK,2)
    for i in range(12):
        for j in range(2):
            panel(-78+13*i,-25+12*j+2*max(0,sin(23*t+i+j)),11,8,2,(TEAL if i==10 else VIO if i==0 else '6071b1'))
    pop()

def printer(x,y,z,t,press=0,buzz=0,left=False):
    push(x,y,0,z,z)
    shadow(2,1,106,13,.68)
    push(0,0,.018*sin(48*t)*buzz,1+.014*sin(56*t)*buzz,1-.021*sin(56*t)*buzz)
    panel(-63,-129,126,71,7,NAVY,INK,2.5)
    for i in range(3):
        push(0,-88,(i-1)*.079)
        panel(-49,-51+i*4,98,81,2,MILK,'5f6aa4',1.3)
        pop()
    panel(-82,-90,164,88,18,TEAL,INK,3)
    panel(-82,-96,164,52,13,MILK,INK,2.6)
    panel(-32,-83,64,24,7,NAVY,INK,1.5)
    for j in range(5):e(-24+12*j,-71,3.6,3.6,'9dff79' if (int(t*10)-j)%6<3 else '148990')
    panel(-57,-53,114,27,8,'34305e',INK,2)
    panel(-52,-45,104,11,4,'180f34')
    panel(-62,-26,124,17,5,NAVY,INK,2)
    panel(-57,-26,114,8,4,MILK)
    push(0,0,0,-1 if left else 1,1)
    e(-40,-96,24,7,NAVY,INK,1.6)
    panel(-58,-109,36,13,5,RED,INK,1.8)
    e(-40,-108,17,5,RED,INK,1.25)
    shine(-47,-109,5)
    e(40,-96,29,8,NAVY,INK,1.9)
    push(40,-105+press*7)
    if buzz:glow(0,0,38,'ff7948',.65)
    panel(-22,-5,44,14,6,RED,INK,2)
    e(0,-4,21,6,RED,INK,1.5)
    shine(-9,-6,7,-.1)
    pop();pop();pop();pop()

def chair(x,y,z,angle,front=False):
    push(x,y,0,z,z)
    if not front:
        shadow(0,1,111,10,.6)
        panel(-8,-91,16,75,5,MILK,INK,2.3)
        for j in (-1,0,1):
            line(INK,10,0,-23,(52*j,-16));line('8898c8',5,0,-24,(52*j,-17))
            push(53*j,-9,angle)
            e(0,0,10,10,NAVY,INK,1.6)
            line('fcffc3',1.5,-5,0,(5,0))
            e(0,0,3,3,SUN)
            pop()
        panel(-84,-206,113,143,28,VIO,INK,3)
        panel(-74,-198,94,123,25,PINK,INK,2)
        line('ffbcc2',4,-68,-159,(-71,-204,-31,-189,-25,-192))
        panel(-82,-86,164,30,13,VIO,INK,3)
        panel(-79,-88,157,20,10,PINK,INK,2)
    else:
        panel(-45,-111,10,46,4,NAVY,INK,2)
        panel(-61,-121,53,15,6,TEAL,INK,2)
    pop()

def board(winner=False):
    shadow(330,254,260,16,.7)
    panel(93,27,454,217,19,NAVY,INK,4)
    panel(92,22,451,215,18,WOOD,INK,3)
    panel(103,33,429,192,9,'c45b4e','963851',2)
    panel(105,36,425,187,8,'ef995e')
    for j in range(245):e(112+j*79%410,41+j*43%175,1+j%4*.3,.81,'da7850')
    for x,y,z,k,a in [(189,111,.67,'k',-.16),(453,116,.63,'b',.17),(320,128,.89,'pair',.018)]:
        photo(k,x,y,z,a);pin(x,y-68*z,RED,1.32)
    for x,y,col in [(162,175,TEAL),(483,182,PINK),(223,180,SUN)]:
        push(x,y,.13*sin(x))
        panel(-19,-13,38,37,1,col)
        pin(0,-10,RED)
        pop()
    if winner:
        photo('all',320,128,1.13,-.035);pin(315,48,RED,1.42)

def camera(x,y,z,lit=0):
    push(x,y,0,z,z)
    shadow(3,0,82,10,.53)
    for j in (-1,1,0):
        line(INK,10,0,-96,(j*46,-5))
        line('869cd2',5,0,-96,(j*46,-5))
        e(j*46,-5,9,5,NAVY)
    panel(-24,-182,48,28,6,MILK,INK,2)
    panel(-65,-167,130,83,16,SUN,INK,3)
    panel(-65,-142,130,39,7,RED,INK,2)
    panel(33,-175,17,8,3,RED,INK,1.8)
    e(0,-124,39,39,MILK,INK,2)
    for r,col in [(33,NAVY),(27,VIO),(21,INK),(13,'18326a')]:e(0,-124,r,r,col,INK,1.4)
    e(-9,-135,8,7,MILK)
    e(9,-119,4,4,TEAL)
    e(-47,-153,7,7,RED,INK,2)
    if lit:
        glow(-47,-153,33,'ff280b',lit)
        e(-47,-153,5,5,'ffffab')
    pop()

def bunting(t,q=1):
    push(0,-133*(1-q))
    line(INK,2,0,2,(220,93,444,93,640,2))
    for j in range(13):
        x=20+50*j
        u=x/640
        push(x,2+273*u*(1-u),.37*(1-2*u)+.081*sin(4*t+j))
        p((RED,SUN,SKY,TEAL,PINK)[j%5],INK,1,-18,0,(16,0),(-1,32))
        shine(-6,6,4,.07)
        pop()
    pop()

def corners(wait):
    for i in (-1,1):
        for j in (-1,1):
            push(320+i*260,180+j*143,0,-i,-j)
            line(INK,7,0,29,(0,0),(32,0));line('ffffff',4,0,29,(0,0),(32,0))
            pop()
    for i in range(3):
        e(97+24*i,29,7,7,'84ffac' if i<wait else RED,INK,1.5)

def balloons(t,k=1):
    for i in range(6):
        side=i%2
        x=(74 if side==0 else 566)+(i//2-1)*33
        y=320-(190+43*sin(2*i+1))*k+6*sin(t*2+i)
        a=.12*sin(t*3+i)
        line('fff8cd',1.5,x,320,(x+32*sin(3*t+i),230,x-44,190,x,y))
        e(x,y,29,36,[PINK,TEAL,SKY,RED,SUN,VIO][i],INK,1.4,a)
        shine(x-12,y-17,9,-.89)
        p([PINK,TEAL,SKY,RED,SUN,VIO][i],INK,1,x,y+33,(x+6,y+42),(x-6,y+42))

