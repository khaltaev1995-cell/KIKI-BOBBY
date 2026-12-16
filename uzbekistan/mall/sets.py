"""Three original mall sets in vertical stage coordinates."""
from ..stage import *
from ..city import nest,glass
from office.studio import plant

MINT='34dbbf'
CORAL='ff5942'
LILAC='996ef6'
BLACK='171929'
BLUE='1156a7'
COLORS.update({
    MINT:('effffa','9fffd7','3cddda','1182bd'),
    CORAL:('ffe9aa','ff9960','fc563b','cc2660'),
    LILAC:('efdeff','ba9aff','8061f2','5638aa'),
    BLACK:('545575','292a42','171828','080a18','292340'),
    BLUE:('92eaff','36a2f9','1347b6','243482')})

def star(x,y,r,col=SUN,rot=0):
    pts=[(x+r*(.49 if j%2 else 1)*sin(j*pi/5+rot),
          y-r*(.49 if j%2 else 1)*cos(j*pi/5+rot)) for j in range(10)]
    p(col,'9b4350',r*.078,*pts[0],*pts[1:])
    shine(x-r*.23,y-r*.27,r*.19,-.7)

def phone(x,y,z,col,a=0,front=False,icon=False):
    push(x,y,a,z,z)
    panel(-15.7,-30,31.4,61,5.8,col,INK,1.24)
    panel(-14.6,-29.2,29.2,57.8,5.1,None,'fff8e6',.8)
    for j in (0,1):panel(-16.6,-14+j*7,1.4,5,1,col,INK,.42)
    panel(15.1,-11,1.5,9,1,col,INK,.38)
    if front:
        push()
        panel(-14.4,-29,28.8,57.8,5,INK,clip=True)
        rect(-15,-30,30,60,'191263','8860ee','f778c0','fcc368')
        for i,c in enumerate(('fffac5','fbb1ff','6733eb','191964')):
            e(-6,32+i*2,19-i,34,c,r=.69)
        e(12,-25,15,27,TEAL,r=.58)
        panel(-5.7,-27.8,11.4,3.08,1.5,'181731')
        line('ffffff',.65,-4,26,(4,26))
        if icon:call_key(0,5,8,True)
        pop()
    else:
        panel(-13.2,-27.7,20.6,21.5,5,col,'ffefdf',.78)
        for u,v in ((-7.8,-22),(-7.8,-12),(1.9,-17)):
            e(u,v,4.6,4.6,'252146','ebeaff',.65)
            e(u,v,3.4,3.4,'100e29','726db8',.52)
            e(u+.3,v+.4,1.66,1.66,'1f4496')
            e(u-1,v-1,.84,.84,'c4e7ff')
        e(2,-24,1.85,1.85,'fffac7')
        e(2,-9.9,1.57,1.57,INK)
    pop()

def call_key(x,y,r,yes):
    push(x,y,0,r/16,r/16)
    e(0,0,16,16,LEAF if yes else RED,MILK,1)
    if yes:
        panel(-9,-5,12,10,2,'ffffff')
        p('fffdfb',None,0,4,-3,(9,-6),(9,6),(4,3))
    else:
        line('ffffff',3,-8,2,(-6,-4,6,-4,8,2))
        for j in (-1,1):e(j*7,2,3,2,'ffffff')
    pop()

def plaza():
    rect(0,0,770,430,'153887','4a75f1','fd78a1','ffb260','fff0a1')
    for i in range(72):
        e((131*i)%770,9+(93*i)%138,.65,.65,'fff2cc')
    glow(96,100,91,'ffd59e',.53)
    e(96,100,23,23,'fff8cf')
    for j in range(18):
        glass(j*48,288,47,103+52*sin(j*28),'5747c3',7*cos(j))
    nest(228,299)
    for j in (0,1,2):
        glass(427+55*j,302,51,203+43*cos(2*j),'499bda',5.5)
    # Long mall facade, pleated copper cladding and a glazed portal.
    rect(0,222,770,197,'372956','34204a','872348')
    for x in range(0,765,51):
        rect(x+2,288,47,125,'ffbd68','fd7a63','6d4db3','213575')
        line('362257',2.2,x+25,288,(x+25,414))
        for j in range(3):
            panel(x+6+j*12,319+10*(j%2),8,32,4,('ffa884','ff98ce','6cdef7')[j])
        for h in (303,366,390):line('451e4a',2,x+1,h,(x+48,h))
        e(x+24,296,11,2,'fffac7')
        glow(x+24,296,27,'ffad42',.65)
    for j in range(116):
        x=j*7
        y=206+21*sin(x*.011)-22*expfall(x-548)
        p('7b3c55' if j%2 else '9c4848',None,0,x,y,(x+7,y-1),(x+7,280),(x,280))
        line('eca55a',2.6,x,y,(x,277))
        line('ffe19a',1,x+1,y,(x+1,268))
        e(x,y,3.8,1.32,'fff2c2')
    for y in (278,284):line('ffefac',3,0,y,(770,y))
    for i in range(53):
        x=15*i
        e(x,283,2.2,2.2,'fffacb')
        glow(x,283,16,'fdad44',.85)
    rect(0,411,770,235,'c3889d','945d90','53436e','76548a')
    # Reflections taper towards the camera.
    for j in range(51):
        x=j*16
        for i in range(13):
            w=5+3.8*cos(j+i*2)
            slab(x-w,414+i*6,w*2,4,'ffbf7d',.06+.2*(1-i/13))
    for j in range(8):
        h=413+10*j+j*j*3.9
        line('efa496',1,0,h,(770,h))
    for j in range(-8,24):
        line('e4a4a3',1,38*j,411,(j*91-502,646))
    push(548,0)
    panel(-123,163,246,254,16,INK,'ffb25e',5)
    panel(-113,172,226,241,13,None,'ffe4a1',2)
    rect(-106,187,212,225,'314880','4486c3','b4f8ff','f9ad73')
    for i in range(11):
        x=-99+19*i
        line('302961',2,x,187,(x,317))
        for y in (206,235,263):e(x+7,y,1.7,1.7,'fff7cf')
    for y in (224,266):line('252455',2,-105,y,(105,y))
    for i in range(3):
        line('75ddff',2,-90+i*40,268,(-31+i*40,187))
    panel(-122,273,244,13,4,BRASS,INK,2)
    for x in range(-107,111,14):
        glow(x,282,18,'ffaf36',.94)
        e(x,282,3,2,'fffedd')
    for x in (-91,91):
        panel(x-8,288,16,122,2,INK)
        line('fff19b',2,x-5,293,(x-5,403))
    rect(-82,290,164,123,'ffc56a','fffbc1','ffc69e')
    for j in range(5):
        for side in (-1,1):
            line('ffffff',2.7,81*side,295+j*9,(38*side,313+j*5))
            line('c4614c',1.3,81*side,408-j*8,(25*side,365-j*2))
    for j in (-1,1):
        for i in range(4):
            panel(j*(55+i*7)-2,338-i*3,5,45+i*4,2,('b34d7a','842353','569cca','3965a1')[i])
    for j in range(5):e(0,297+9*j,10-j,2,'ffffff')
    panel(-98,409,196,6,3,MILK)
    pop()
    for x in (25,187,376,709):
        for j in range(6):
            e(x+14*sin(j*21),333+19*cos(j*4),17,27,LEAF)
        line('783750',6,x,350,(x,405))
        panel(x-20,381,40,31,6,BLUE,INK,1)
        for i in range(22):
            e(x+sin(i*31)*22,331+32*cos(i*2),1.4,1.4,'fff398')

def expfall(x):return 1/(1+(x/83)**2)

def doors(x,u):
    for j in (-1,1):
        push(x+82*j*u,289,0,j,1)
        slab(0,0,82,120,'478ade',.52)
        for v in (0,79):panel(v,0,3,121,1.4,INK)
        for y in (34,82):
            line('b5f8ff',2,1,y,(80,y))
        line('e3fbff',4,14,69,(14,47))
        for v in (0,8):
            line('bffbff',2,12+v,98,(62+v,8))
        pop()

def floor_tiles(width,y):
    rect(0,y,width,644-y,'d6c0ff','fffceb','ffc1b4','b4caf7')
    for j in range(8):
        b=y+j*9+j*j*4.4
        line('b77e98',1,0,b,(width,b))
        line('fffbe4',1,0,b+2,(width,b+2))
    for j in range(-14,23):
        line('bb8cad',.98,44*j,y,(121*j-510,647))
    for x in range(0,width,41):slab(x,y,6,161,'ffffff',.37)

def escalator(x,y,flip):
    push(x,y,0,flip,1)
    p('8684b9',INK,1.3,-20,0,(20,0),(211,-106),(247,-106),(247,-91),(211,-91),(20,15),(-20,15))
    for j in range(25):
        v=19+j*7.7;h=-4.24*j
        p('d9e8ff',INK,.72,v,h,(v+8,h),(v+8,h-5))
    line('86e4ff',12,-12,-8,(22,-8),(211,-114),(240,-114))
    line('343673',4,-13,-16,(22,-16),(210,-122),(240,-122))
    line('ffffff',1.7,-12,-7,(21,-7),(210,-113),(240,-113))
    pop()

def atrium():
    rect(0,0,780,420,'273267','846cab','ffda99','ff915c')
    for x in (145,565):
        e(x,22,211,88,'0b2047','faf6d6',7)
        e(x,25,191,71,SKY,'ed9153',6)
        for j in range(-5,6):
            line('eefaff',2.5,x+31*j,0,(x+j*17,100))
        for y in (25,53,81):line('fff9ec',2.7,x-165,y,(x+165,y))
    for row in range(3):
        y=134+105*row
        for j in range(19):
            x=44*j
            rect(x,y,40,91,'34436c','2f4177','5b438e')
            panel(x+3,y+21,34,44,2,('ffab81','ffeda5','d6fcff','f48eae')[j%4])
            for i in range(3):
                panel(x+7+10*i,y+29,7,19,3,(CORAL,BLUE,MINT,LILAC)[(i+j+row)%4])
            e(x+20,y+11,11,2,'fffac9')
        for i in range(110):
            x=i*7.25
            h=y-26+18*cos(x*.016+.61*row)
            box(x,h,7.6,32,'ca6c48')
            box(x,h+2,3.5,22,'ffbd77')
            slab(x,h-21,7.6,21,'b4edff',.54)
            e(x,h-20,4.6,1.62,'293255')
            e(x,h+2,4.6,1.45,'fffbcd')
            e(x,h+28,4.6,2,'fff3ad')
            if i%3==0:
                line('ffffff',1.3,x,h-18,(x,h))
                glow(x,h+28,16,'ffef9c',.51)
    escalator(312,286,-1)
    escalator(40,399,1)
    floor_tiles(780,406)
    for x in (12,348,745):
        rect(x,0,21,416,'a96959','fff9c2','d09574','985159',side=True)
        for j in range(3):box(x,393+j*8,21,3,'a95950')
    # Open-front device shop and the big unbranded product window.
    push(550,0)
    panel(-157,168,314,243,9,INK,'fff0c8',4)
    rect(-145,184,290,220,'c2e5ff','fffdf1','f3e8ff','bdc9ea')
    for i in range(9):e(-126+i*31,199,7,2,'ffffff')
    for j in (-1,1):
        panel(117*j-26,202,52,147,2,MILK,'a593ba',1)
        for k in range(4):
            for i in range(3):
                phone(j*117+i*15-15,223+30*k,.33,(BLUE,LILAC,CORAL,MINT)[(k+i)%4],front=i%2)
    phone(37,269,2.01,BLUE,.22,True)
    phone(-24,266,2.24,CORAL,-.21)
    for j in range(2):
        x=-80+j*163
        rect(x-7,348,14,53,'d69672','ffe9ba','d48f67',side=True)
        panel(x-46,343,92,12,4,WOOD,INK,1.2)
        for i in range(3):
            phone(x-26+i*28,327,.54,(BLUE,CORAL,LILAC)[i],front=i%2)
    for j in (-1,1):
        line('a5fbff',2,148*j,192,(148*j,407))
        for i in range(2):
            line('ffffff',2.4,(143-10*i)*j,241,((105-10*i)*j,326))
    pop()
    for x in [33,319,392,716]:plant(x,422,.71)

def shop():
    rect(0,0,360,460,'759dfe','ffd5cb','fff5c9','98ceff')
    floor_tiles(360,408)
    for i in range(3):
        y=10+26*i
        panel(25+i*9,y,310-18*i,5,2,'fffdf4')
        glow(180,y,156,'ffffbf',.24)
    for j in (-1,1):
        push(180,0,0,j,1)
        panel(87,69,92,176,7,MILK,'ce9cb0',1.7)
        panel(91,74,84,166,4,BLUE if j==1 else LILAC)
        phone(129,156,2.12,CORAL if j==1 else MINT,.22,j==1)
        for y in (273,313):
            panel(75,y,135,7,3,MILK,INK,.72)
            for i in range(4):
                phone(103+20*i,y-16,.47,[CORAL,LILAC,MINT,BLUE][i],front=(i+y)%2)
        pop()
    panel(94,76,172,156,16,'fff9df','f5b779',2)
    for y in (104,143,182):
        line('edbc88',4,100,y,(260,y))
        for j in range(6):
            x=111+j*27
            panel(x-8,y-13,17,27,4,[MINT,BLUE,PINK,LILAC,CORAL,TEAL][(j+y)%6])
            e(x-3,y-8,3,3,'f6eee9',INK,.55)
    for i in range(6):
        line('f8c99f',1,8+i*61,76,(8+i*61,58))
        e(8+i*61,61,5,7,'fff6c1')
        glow(8+i*61,61,22,'ffea6a',.76)
    for x in (-2,362):plant(x,656,1.08)

@lru_cache(6)
def scenery(n,res):
    return cache_layer(res,[770,780,360][n],(plaza,atrium,shop)[n])

