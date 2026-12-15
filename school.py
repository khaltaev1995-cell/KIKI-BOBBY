import sys,art,trip,characters as m
from characters import C,p,e,box,push,pop,line,K,W
from motion import track,leap
from math import sin,cos,pi
red='f13354';gold='ffc330';white='fffefa'
def word(x,y,s,z,col):
    c=m.c;c.select_font_face('DejaVu Sans',0,1);c.set_font_size(z);m.color(col)
    c.move_to(x-c.text_extents(s)[2]/2,y);c.show_text(s)
def picture(cat):
    if cat:
        p('ffda39',K,3,-33,-23,(-21,16,16,19,32,-29),(38,-28),(43,35,-25,54,-38,-21))
        for j in [-1,1]:
            x=j*26
            p(m.A,K,2,x-11,1,(x,-19),(x+10,1))
            for i in range(3):line(K,1.4,j*19,14,(j*40,8+i*6))
        e(0,36,14,4,red)
    else:
        e(0,5,33,32,'efa361',K,3)
        for j in [-1,1]:e(j*32,6,10,25,m.B,K,2,j*.28)
        e(0,34,17,4,'0bbcb3')
    for j in [-1,1]:
        e(j*11,6,8,10,white,K,1.5);e(j*7,5+j*4,3,4,K)
    e(0,15,5 if cat else 11,4 if cat else 7,red if cat else K)
    e(3,24,5,8,'ff7083',K,1.4)
    line(K,2,-11,20,(-3,26,9,21,12,18))
def draw(t):
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920);c=m.c=trip.c=C.Context(s)
    c.scale(3,3);c.set_line_cap(1);c.set_line_join(1);m.painter=art.paint;m.t=trip.t=t
    def k(*q):return track(t,*q)
    def mood(*q):return next(v for end,v in q if t<end)
    walk=t<4.25
    focus=mood((5,180),(6,89),(7,268),(9.4,180),(10.85,90),(12.42,270),(13.2,180),(14.5,90),(15.7,270),(20,180))
    if focus!=180:
        z=1.72 if t<8 else 1.89
        c.translate(180,320);c.scale(z,z);c.translate(-focus,-(340 if t<8 else 379))
    if walk:
        trip.sky(21);trip.towers(t*31)
        box(0,386,360,254,'ffdc99')
        for i in range(7):box(90*i-(t*145)%90,439,3,201,'efbb84')
        push(610-t*145,0)
        box(-157,253,314,186,'f58b54');box(-85,213,170,226,'ffca60')
        p('de4563',K,3,-107,216,(0,150),(107,216))
        e(0,189,18,18,W,K,2);line(K,2,0,176,(0,189),(9,194))
        word(0,260,'SCHOOL',31,K)
        for j in [-1,1]:
            box(j*122-21,282,42,88,'85e5fa');box(j*122-1,282,3,88,white)
            box(j*33-31,294,62,145,'24567d');e(j*11,370,5,5,gold)
        trip.palm(-194,437,.91);pop()
    else:
        art.wash(0,640,'fff0cc','ffbb83')
        box(0,480,360,170,'c77b55')
        for j in range(6):box(0,490+30*j,360,3,'af664c')
        box(9,95,342,190,'a75635');box(15,101,330,178,'146364')
        word(180,147,'ART CLASS',28,W)
        for j in [-1,1]:
            push(180+j*85,208,0,.91,.91);picture(j==1) if t>=17 else e(0,0,31,31,None,W,2)
            if t<17:
                for i in [-1,1]:e(i*10,-5,3,5,W)
                line(W,2,-13,7,(-5,21,5,21,13,7))
            pop()
        word(180,222,'↔',34,gold)
        box(31,273,41,5,white)
    for cat in [True,False]:
        x=(k((0,33),(1.6,104),(2.8,208),(4.25,262)) if cat else k((0,142),(1.6,244),(2.8,91),(4.25,159))) if walk else (90 if cat else 270)
        face=1 if cat or walk and not 1.6<t<2.8 else -1
        y= (540 if cat else 458) if walk else (402 if cat else 438)
        laugh=t>15.73 or (14.52<t<15.08 and cat)
        lift=leap(t,1.69,.81,68) if walk else leap(t,15.7,.66,7)+leap(t,18,.6,6)
        y-=lift+(6*abs(sin(14*t)) if walk else 5*abs(sin(t*18+cat))*laugh)
        if walk:art.shadow(x,540 if cat else 458,52,10,.45)
        expression=mood((1.6,'thrilled'),(2.8,'teasing' if cat else 'alarmed'),(4.25,'happy'),(5.36,'curious'),(6.95,'smug' if cat else 'suspicious'),(9.35,'focused'),(9.96,'nervous'),(11.14,'thrilled' if cat else 'worried'),(12.6,'proud'),(13.28,'teasing'),(14.5,'smug' if cat else 'stunned'),(15.73,'alarmed' if cat else 'teasing'),(20,'laughing'))
        look=(.86,.87 if 7<t<12.4 else .05)
        if not walk:box(x-22,y-12,44,77,m.A if cat else m.G)
        push(x,y,0,face,1)
        if walk:
            for w,col in [(37,K),(31,'ff4964' if cat else '0ccac4')]:line(col,w,-43,-80,(-43,-39))
            line(gold,5,-57,-50,(-35,-50))
        if cat:
            push(0,-40,0,.79,.79);m.cat(0,0,1,.72 if walk else 0,float(lift>5),0,0,mood=expression,phase=t*2 if walk else None,look=look,gesture='giggle' if laugh else None,lean=.13*sin(12*t) if 7<t<9.4 else .05*sin(t*6));pop()
        else:
            push(0,-103,0,.57,.57);m.dog(0,0,1,.7 if walk else 0,.12*sin(10*t),0,mood=expression,phase=t*2 if walk else None,look=look,ear=.22*sin(t*13));pop()
        pop()
        if walk:continue
        box(x-78,449,156,104,'326699');box(x-73,459,146,88,'479ec3')
        box(x-87,418,174,37,'fdc668');box(x-87,447,174,9,'b75635')
        r=13.2 if cat else 14.48
        u=k((r,0),(r+.37,1))
        stamp=9.86 if cat else 11.32
        h=k((9.33,0),(stamp,1))
        push(x,432+40*h-19*u+4*u*sin(10*t),.07*sin(8*t)*h,1,.23+.77*h)
        box(-56,-62,114,132,'995542');box(-57,-66,114,131,white)
        for i in range(7):box(-49,-29+i*13,97,1,'cae5fb')
        if u:
            push(0,12,0,u,u);picture(not cat);pop()
        if t>=stamp:
            z=1+leap(t,stamp,.27,.44)
            push(0,-43,-.09,z,z);word(0,12,'A+',33,red);e(0,0,36,20,None,red,2);pop()
        pop()
        if 6.92<t<9.34:
            push(x+31*sin(21*t+cat),431+6*sin(29*t),.53*face)
            line(K,10,0,-6,(0,-69));line(gold,7,0,-6,(0,-69));e(0,-68,5,7,red)
            e(0,-23,13,10,W,K,2);pop()
        if h>.6:
            for j in [-1,1]:
                line(K,16,x+j*34,416,(x+j*65,428),(x+j*56,472-19*u))
                line(m.A if cat else m.G,12,x+j*34,416,(x+j*65,428),(x+j*56,472-19*u))
                e(x+j*56,472-19*u,11,10,W,K,2)
    return s
if __name__=='__main__':
    for i in range(480):
        f=draw(i/24);sys.stdout.buffer.write(f.get_data())
