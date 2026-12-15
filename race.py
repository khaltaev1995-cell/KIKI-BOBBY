import sys,art,trip,characters as m
from characters import C,e,p,box,line,push,pop,K,W,clamp
from coast import animal
from math import sin,cos,pi
from motion import track,leap,settle
from director import camera
red='ff3862';blue='13bcea';gold='ffcb20'
def checks(x,y,w,h,n,b):
    for i in range(n):
        for j in range(b):box(x+w*i,y+h*j,w+.2,h+.2,W if (i+j)%2 else K)
def draw(t):
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=trip.c=C.Context(s);c.scale(3,3);c.set_line_cap(1);c.set_line_join(1)
    m.painter=art.paint;m.t=trip.t=t
    def k(*keys):return track(t,*keys)
    def mood(*pairs):return next(v for end,v in pairs if t<end)
    a=k((0,62),(1.3,178),(2.3,92),(3.45,147),(4.82,113),(6.2,264),(7.1,389),(8.6,252),(10,155),(11.2,230),(12.4,154),(14,170),(15.4,127),(16.55,162),(17.75,74))
    b=k((0,256),(1.3,211),(2.3,252),(3.62,235),(4.6,223),(5.9,99),(6.8,109),(7.55,63),(9.1,177),(10,112),(11.2,189),(12.4,89),(14,94),(15.4,106),(16.55,146),(17.75,90))
    z=k((12.63,0),(13.47,1),(14.17,1),(14.44,0))
    rx=b+65+81*z if t<14.18 else k((14.18,240),(14.95,302),(16.55,259),(17.8,249))
    ry=491-leap(t,14.18,.91,113)+k((14.18,0),(15.09,30))
    if t<.84:camera(c,174,422,1.09)
    elif 2.38<t<3.77:camera(c,117,306,1.54)
    elif 4.1<t<5.53:camera(c,224,436,1.72)
    elif 6.34<t<7.43:camera(c,107,444,2.03)
    elif 9.31<t<10.18:camera(c,172,413,1.37)
    elif 12.71<t<14.13:camera(c,178,464,1.58)
    elif 17.95<t<18.91:camera(c,249,476,2.47)
    else:camera(c,180,362,1.02)
    d=340*min(t,15)+105*max(0,min(1.6,t-15))+335*(1-(1-clamp((t-16.6)/1.3))**2)
    trip.sky(9);trip.towers(d*.022-57)
    box(0,323,360,317,'465777')
    for j in range(3):
        y=405+j*99
        for i in range(5):box(i*137-(d*(.83+j*.12))%137,y,83,5,'eefaff')
    for i in range(13):
        x=i*36-d%72
        box(x,312,36,19,red if i%2 else W)
        box(x,593,36,16,gold if i%2 else K)
    for i in range(3):trip.palm(i*265-(d*.51)%265,311,.69)
    line(K,4,0,332,(360,332))
    fx=264+5268-d
    if -90<fx<420:
        checks(fx,333,13,13,3,20)
        line(K,6,fx,330,(fx,142))
        checks(fx-78,146,13,13,6,4)
    if t<16.6:
        for i in range(12):
            x=440-(d*1.63+97*i)%540
            line('91a7c2',1.5,x,345+21*i,(x+26+i*2,345+21*i))
    def kart(x,y,cat):
        col=red if cat else blue
        brake=0 if cat else leap(t,4.58,1,1)
        art.shadow(x,y,78,9,.55)
        push(x,y+1.7*sin(32*t+cat),.14*brake-.08*leap(t,7.41,.52,1)*(not cat))
        for j in range(3):
            if t<16.75 and (cat or not 4.85<t<7.45):
                line(gold if not brake else W,4,-66,-18-j*7,(-80-(1+sin(t*37+j))*15,-18-j*7))
        line(K,15,-50,-23,(-56,-66))
        if cat:
            face=mood((2,'determined'),(3,'smug'),(4.76,'teasing'),(7.19,'laughing'),(9.1,'proud'),(10.8,'alarmed'),(13.8,'determined'),(17.9,'stunned'),(20,'laughing'))
            if 2.5<t<5.21:
                push(-41,-65,-.19+.25*sin(12*t),1,k((2.5,.01),(2.83,1),(4.9,1),(5.21,.01)))
                line(K,5,0,0,(0,-116));checks(-63,-115,10.5,10.5,6,4);pop()
            push(-9,-62,0,.71,.71)
            m.cat(0,0,1,0,0,0,0,mood=face,look=(-.9 if 2<t<4.5 else .85,.46),lean=.1*sin(7*t),tail=.58,reach=(-45,-2) if 2.5<t<5.21 else (54,24))
            pop()
        else:
            face=mood((3.7,'thrilled'),(4.54,'amazed'),(5.52,'laughing'),(6.45,'proud'),(7,'stunned'),(8.28,'determined'),(10.43,'focused'),(12.34,'smug'),(14.33,'teasing'),(17.8,'alarmed'),(20,'laughing'))
            push(-12,-79-5*abs(sin(18*t))*(face=='laughing'),0,.51,.51)
            c.rectangle(-200,-200,400,295);c.clip()
            m.dog(0,0,1,0,.09*sin(t*7)-.25*brake,0,mood=face,look=(.81 if t<3 or t>5.6 else -.89,-.74 if 3<t<6 else .25),ear=.3*sin(t*16))
            pop()
        line(K,7,43,-33,(31,-58));line(K,8,24,-53,(37,-64))
        p(col,K,4,-66,-15,(-66,-51),(-45,-55),(0,-36),(53,-42),(73,-26),(75,-14),(-66,-15))
        line(W,4,-56,-45,(-14,-34),(45,-34))
        e(63,-28,8,4,gold,K,2)
        for j in [-1,1]:
            push(j*45,-17,(d if cat else d-340*min(2.6,max(0,t-4.85)))*.055)
            e(0,0,18,18,K);e(0,0,11,11,'abbdd3');e(0,0,7,7,col,K,2)
            for i in range(3):e(8*cos(i*2.094),8*sin(i*2.094),2,2,W)
            pop()
        p(gold,K,1.5,-3,-33,(-13,-20),(-3,-20),(-7,-10),(13,-26),(2,-26),(7,-33))
        pop()
    kart(a,390,True);kart(b,534,False)
    if z:
        for i in range(11):
            x=b+65+i*7.4*z
            line(K,5,x,511+8*(-1)**i,(x+7.4*z,511-8*(-1)**i))
            line(W,2,x,511+8*(-1)**i,(x+7.4*z,511-8*(-1)**i))
    if t>14.18:art.shadow(rx,534,39,6,.5)
    line(K,9,rx-32,ry+3,(rx+32,ry+3));line(gold,5,rx-32,ry+3,(rx+32,ry+3))
    for j in (-1,1):e(rx+22*j,ry+10,6,6,K);e(rx+22*j,ry+10,3,3,red)
    animal('crab',rx,ry,.53 if t<14.18 else k((14.18,.53),(15,.74)),flap=float(t>14.18),gaze=-.6,up=-.5,mood=mood((12.6,'smug'),(14.23,'wink'),(15.3,'panic'),(16.44,'stunned'),(17.5,'proud'),(20,'laughing')),action=.5+.5*sin(15*t))
    if t>16.39:
        for i in range(95):
            u=t-16.39
            x=(i*79+30*sin(i+t*6))%360;y=(i*23%600)-610+u*(185+i%100)
            push(x,y,i+8*t);box(-2,-5,5,10,[gold,blue,red,W][i%4]);pop()
    return s
if __name__=='__main__':
    for i in range(480):
        frame=draw(i/24);sys.stdout.buffer.write(frame.get_data())
