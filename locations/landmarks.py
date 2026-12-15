"""Recognizable silhouettes, local origin at the base for camera placement."""
from math import sin,cos,pi
import art
import characters as m
from characters import line,p,e,box,push,pop
from .artwork import rect,flower,sparkle
from .traffic import MILK,BLUE,PINK,TEAL,SUN


def burj(x,y,z,t):
    push(x,y,0,z,z)
    line('145785',2.6,0,-256,(0,-174))
    line(MILK,1,-.6,-255,(-.6,-186))
    for side in (-1,1):
        for i in range(7):
            h=67+i*23+side*6
            w=37-i*5
            left=min(0,side*w)
            rect(left,-h,w,h,'2371b6','beffff','529fc4','236ab1',side=True)
            for j in range(0,24 if i<6 else 130,4):
                box(left,-h+j,w,.82,'e4fdff')
            box(left,-h,w,2,'fff6be')
    for i in range(4):
        w=4-i*.83
        rect(-w,-234+i*7,2*w,166,'b6feff','3f92c2','1d63a5',side=True)
    for i in range(7):
        box(-7,-180+i*23,14,1.7,'fff1b3')
    for i in range(3):
        sparkle(2+i*7,-209+i*57,4+3.9*sin(t*3+i*2))
    pop()


def fountain(t,d):
    for i in range(19):
        x=i*21-8-7*sin(d*.019)
        h=(16+62*(.55+.45*sin(t*3-i*.51)))*(.86+.2*cos(i*pi))
        offset=16*sin(t*2.1+i*.33)
        e(x,333,19,4,'aafffb')
        for j in (-1,0,1):
            top=x+offset+j*6
            line('faffff',1.8 if j else 3.6,x+j*2,333,(x,315,top,330-h,top,330-h))
            e(top,328-h-4*sin(t*6+j),1.3,2.5,'ffffff')
        for j in range(4):
            e(x+j*4-8,327-11*abs(sin(t*4+i+j)),1.2,1.6,MILK)


def sail(x,y):
    push(x,y)
    e(0,0,109,6,'225d8a')
    p('eefdff','2872a8',2,-62,0,(-6,-221),(82,-137,73,-25,46,0))
    p('479dda',None,0,-1,-193,(58,-132,59,-30,38,0),(10,0))
    p('195394',None,0,7,-169,(42,-119,51,-41,28,-2),(17,-2))
    for i in range(13):
        yy=-7-i*14
        line('8ed8f6',2.7,-50+i*3.9,yy,(-18+i*1.58,yy-6,0,yy-5,7,yy))
        line('f1ffff',2,6,yy,(42-max(0,i-3)**2*.39,yy))
    for k,w in [('4385a1',7),(MILK,4)]:
        line(k,w,-68,0,(-4,-235))
    line('ffffff',5,-9,-165,(-43,-165))
    e(-44,-168,17,4,'286389','ffffff',2)
    line(MILK,6,31,-135,(72,-135))
    line('509cb8',2,40,-131,(71,-131))
    pop()


def wheel(t,x,y):
    push(x,y)
    for j in (-1,1):
        for col,w in [('463970',13),('fff3c5',8)]:
            line(col,w,0,0,(j*54,126))
    push(0,0,.058*t)
    for j in range(40):
        m.c.rotate(pi/20)
        line('ffe6ec',.83,0,0,(12,-107))
        line('fff9ce',.64,0,0,(-12,-107))
    for r,col,w in [(110,'51257d',7),(110,'ffddcc',4),(104,'fffbda',1.5)]:
        e(0,0,r,r,None,col,w)
    for j in range(32):
        a=pi*j/16
        xx,yy=114*cos(a),114*sin(a)
        e(xx,yy,6,4,'61428a','fff9ec',1.3,a+1.57)
        e(xx,yy,2.5,2.5,'fff686' if j%2 else 'ff7fba')
    e(0,0,10,10,'fff1be','684489',3)
    e(0,0,6,6,'ff7a96')
    pop()
    pop()


def twisted(x,y):
    push(x,y)
    for i in range(47):
        a=i*pi/94
        w=(cos(a)+sin(a))*21
        r=(cos(a)-sin(a))*21
        yy=-i*4.5
        box(-w,yy,w+r+.3,5,'408ccc')
        box(r,yy,w-r+.25,5,'1c517e')
        box(-w-1,yy,2*w+2,1.6,'d5ffff')
        for u in (-w,r,w):
            box(u-1.2,yy,2.4,5,'fcfaff')
    for i in range(5):
        box(-19+9*i,-218,2,11,'e8ffff')
    pop()


def boat(t,x,y,z,abra=False):
    push(x,y+2*sin(3*t),.025*cos(3*t),z,z)
    e(-16,3,97,4,'b7fdfc')
    if abra:
        for a in (-45,44):
            line('71353b',4,a,-12,(a,-50))
        p('f2463c','782941',2,-68,-40,(-42,-56),(44,-56),(66,-40))
        for i in range(5):
            box(-39+i*17,-55,8,15,MILK)
        for i in range(3):
            e(-27+i*27,-27,6,6,'ffae2b','71353b',2)
            box(-33+i*27,-22,12,9,'1a7b81')
    else:
        p('ebfbff',BLUE,1.5,-56,-17,(-39,-45),(7,-45),(47,-16))
        p('2675a3',None,0,-47,-24,(-36,-40),(6,-40),(30,-24))
        line(MILK,3,-17,-43,(-16,-21))
        line(BLUE,2,-26,-46,(-26,-61))
        p(PINK,None,0,-26,-61,(-46,-57),(-26,-52))
    p('df8231' if abra else MILK,BLUE,2,-68,-20,(76,-20),(60,1),(0,4,-51,2,-62,-4))
    line('73384a' if abra else '2b8ec1',4,-59,-9,(59,-9))
    for j in range(4):
        e(j*19-33,-13,3,3,BLUE)
    e(36,-16,8,8,None,'ff4e3b',4)
    pop()


def frame(x,y,t):
    push(x,y)
    for dx in (-80,57):
        box(dx+6,-217,24,217,'ae582a')
        rect(dx,-220,22,220,'f18c24','ffe358','ffb42d',side=True)
        for j in range(11):
            yy=-202+j*19
            e(dx+9,yy,7,7,None,'db7e22',1.7)
            e(dx+17,yy+7,4,4,None,'fff7a1',1.3)
        box(dx,-218,2,218,'fff8c7')
    box(-74,-215,160,23,'ad6236')
    rect(-80,-220,159,23,'ffffa8','ffc939','f1971c')
    for j in range(10):
        e(-71+16*j,-209,7,7,None,'db7e22',1.7)
        e(-64+16*j,-213,4,4,None,'fff8a7',1.4)
    sparkle(-80,-208,9+8*sin(t*3))
    sparkle(78,-93,8-6*sin(t*2))
    pop()


def emirates(x,y,z,face):
    push(x,y,0,z*face,z)
    p('e5fbff','2f679d',1.5,-32,0,(-32,-151),(29,-210),(29,0))
    box(22,-216,3,38,'f5fbff')
    p('3185ba',None,0,-27,0,(-27,-151),(16,-192),(16,0))
    for k in range(19):
        box(-27,-144+k*8,43,2,'afe8f6')
    for k in range(4):
        box(-4+5*k,-166-4*k,2,18+k*4,'b1f4ff')
    box(16,-186,5,186,'234789')
    pop()


def old_town(x,y,z):
    push(x,y,0,z,z)
    box(-45,-86,89,86,'ffcf85')
    box(16,-86,28,86,'da8d59')
    box(-47,-89,93,6,'fff0ad')
    for j in range(7):
        box(-44+j*13,-96,7,8,'ffe39d')
    for j in range(4):
        u=-34+j*19
        for v in [-54,-17]:
            box(u,v,12,17,'733b49')
            e(u+6,v,6,9,'733b49')
            box(u+5,v-7,1,22,'ffa955')
        box(u-2,-37,16,3,'fff3bc')
    box(-23,-146,46,55,'ffdd8c')
    box(9,-146,14,55,'e58b55')
    for k in range(4):
        box(-18+10*k,-141,6,41,'8c5040')
    for k in range(2):
        line('a75c40',3,-32,-138+20*k,(30,-138+20*k))
    box(-28,-151,54,6,'fff2bd')
    pop()


def atlantis(x,y):
    push(x,y)
    for side in (-1,1):
        push(0,0,0,side,1)
        box(53,-121,94,121,'ffaf8e')
        for j in range(7):
            for k in range(10):
                box(67+j*10,-113+k*11,6,8,'2677a3')
        p('ffb38b','cd5a62',1,0,-155,(65,-151),(65,0),(31,0),
          (61,-51,32,-98,0,-117))
        line('fff4bb',5,0,-121,(44,-96,56,-43,35,0))
        for i in range(6):
            box(4+8*i,-144,4,11,'bd5662')
        for xx,h in [(55,161),(142,130),(105,119)]:
            box(xx-10,-h,20,h,'f6987d')
            box(xx-10,-h,4,h,'ffeea3')
            box(xx+6,-h,3,h,'c25357')
            for a in range(8):
                box(xx-3,-h+9+a*14,6,10,'246e92')
            box(xx-12,-h,24,5,'fffbc2')
            p('1fc1b1','336289',1,-11+xx,-h,(xx,-h-24),(xx+11,-h))
            e(xx,-h-23,2,3,'ffba26')
        pop()
    box(-23,-14,46,14,'f38374')
    e(0,-15,23,17,'13b5a6')
    line('ffca47',2,0,-30,(0,-42))
    pop()


def heart(x,y,z,t):
    push(x,y,0,z,z)
    path=(0,0,(-39,-52,-139,-86,-127,-164),
          (-119,-231,-30,-233,0,-175),(30,-233,119,-231,127,-164),
          (139,-86,39,-52,0,0))
    line('006c54',38,*path)
    line('84c43a',29,*path)
    start=path[:2]
    for k,points in enumerate(path[2:]):
        for i in range(21):
            a=i/21
            u,v=[start[j]*(1-a)**3+3*points[j]*a*(1-a)**2+
                 3*points[j+2]*a*a*(1-a)+points[j+4]*a**3 for j in (0,1)]
            for j in (-1,1):
                flower(u+j*7*cos(i*.7),v+j*8,.86+.3*sin(i*7+k),int(i+2*k+j))
        start=points[-2:]
    pop()


def balloon(t,x,y,z,col):
    push(x,y+6*sin(t*1.2+x),.055*sin(t*1.65),z,z)
    for side in (-1,1):
        line(BLUE,2,8*side,38,(13*side,13))
    box(-9,34,18,13,'994336')
    box(-11,33,22,4,'ffb23f')
    for i,(w,color) in enumerate([(45,col),(32,'fff6ac'),(20,'fe8c31'),(9,col)]):
        p(color,'b45152' if i==0 else None,1.5,0,-83,(-w,-82,-w*1.31,-39,-w*.81,-14),
          (-.32*w,21),(.32*w,21),(.81*w,-14),(w*1.31,-39,w,-82,0,-83))
    line('fff2d2',4,-30,-57,(-33,-50,-33,-43,-33,-40))
    box(-13,18,26,5,'b14841')
    pop()
