"""An illustrated evening promenade with layered skyline and musical fountains."""
from .stage import *

def glass(x,y,w,h,tone,slope=0):
    push(x,y)
    push()
    p(tone,None,0,0,0,(0,-h),(w,-h+slope),(w,0))
    m.c.move_to(0,0);m.c.line_to(0,-h);m.c.line_to(w,-h+slope);m.c.line_to(w,0);m.c.clip()
    rect(0,-h-20,w,h+20,tone,'30347f','170e4b')
    for i in range(int(w/5)+1):
        x0=i*5
        box(x0,-h,1,h,'6872bf')
        for j in range(int(h/6)):
            v=sin((i+2)*7.623+(j+5)*23.62+x)
            if v>.18:box(x0+1,-j*6-4,3.5,2.8,'ffdc82' if v>.71 else '78c7ed')
    for i in range(int(h/6)):box(0,-6*i,w,.86,'3f3e85')
    pop()
    line('9df9ff',1,0,0,(0,-h),(w,-h+slope),(w,0))
    pop()

def nest(x,y):
    push(x,y)
    glass(-36,0,46,214,'428bdd',-16)
    glass(10,0,28,230,'604faa',15)
    for x in [-36,-27,-16,-5,8,11,23,36]:
        h=230-(10-x)*.35 if x<10 else 230-(x-10)*.54
        line('ffb067',2.3,x,0,(x,-h))
        line('ffe6ad',.86,x+.4,0,(x+.4,-h))
    for h in (9,14,19,104,108,110):
        line('fdca73',1.33,-35,-214+h,(10,-230+h),(37,-215+h))
    line('fff4b4',2,-36,-214,(10,-230),(38,-215))
    glow(10,-230,15,'ffc479',.68)
    e(10,-230,2,2,'ffface')
    pop()

def skyline_scene():
    rect(0,0,660,335,'20145c','4245bf','d458cf','ff856e','ffdb89')
    for i in range(92):
        e((49*i)%660,(i*109+19*sin(i*4))%163,.35+.58*abs(cos(i)),.78,'fffbda')
    glow(246,92,87,'ffc39e',.58)
    e(246,92,23,23,'ffefbb')
    for i in range(29):
        x=25*i
        h=45+42*abs(sin(i*29))
        box(x,293-h,32,h,'7461a3')
    for i in range(17):
        x=i*41
        glass(x,298,37,61+42*abs(sin(i*1.42)),'a16aba',6*sin(i))
    for i in range(4):
        glass(73+i*42,306,37,113+26*sin(.83*i),'609ce9')
    nest(365,301)
    # Hotel slab with a stepped crown and an illuminated side return.
    glass(195,298,90,137,'3867c7',-12)
    glass(285,298,25,149,'6653af',11)
    for i in range(12):
        y=171+i*9
        line('87caff',1.35,196,y,(285,y-12),(309,y-1))
    for j in (0,5):
        line('ffe89a',2,195,160+j,(285,148+j),(310,159+j))
    for j in range(3):
        x=434+47*j
        glass(x,307,39,122+28*cos(j*3),'473b99',-9)
        for i in range(3):
            line('f99cff',1.6,x+2+i*14,298,(x+2+i*14,199-22*cos(j*3)))
    rect(0,279,660,40,'2a3874','171238')
    for i in range(70):
        x=i*10
        e(x,287,9,11+12*abs(sin(1.5*i)),'143557')
        e(x,285,7,10,'19646d')
    for j in range(56):
        x=12*j
        line('495370',1,x,296,(x,278))
        e(x,277,1.4,1.7,'fff4b7')
        glow(x,277,7,'ffb436',.72)
    rect(0,299,660,121,'131e59','2d52bf','614aa8','112452')
    for j in range(1300):
        x=2+655*abs(sin(74*j))
        y=300+111*abs(cos(j*.392))
        col=['ffaf6a','ef83da','5edcfb','5961b6','445fb3'][j%5]
        e(x,y,1+4*abs(cos(j)),.61,col)
    for i in range(50):
        glow(i*14,303,22,'ff8c68',.38)
    rect(0,405,660,238,'52468b','9771c1','e58ea9','7545a2')
    for i,y in enumerate([410,420,436,462,505,562,638]):
        line('67528e',1.2,0,y,(660,y))
        line('f4aecd',1,0,y+1.6,(660,y+1.6))
    for j in range(24):
        x=j*31
        line('76538b',.92,x,406,(x+(x-330)*2.6,645))
    for i in range(6):glow(63+108*i,419,83,'feb06e',.44)

@lru_cache(2)
def base(res):return cache_layer(res,660,skyline_scene)

def canopy(x,y,z):
    push(x,y,0,z,z)
    box(-4,-107,8,110,'35264b')
    for j in (-1,1):
        line('35264b',5,0,-42,(j*28,-96))
    for i in range(15):
        u=30*cos(2*i)
        v=-105+34*sin(i*7.42)
        e(u,v,24,33,'225070' if i%2 else '126573')
        for j in range(3):
            a=u+14*sin(i*5+j);b=v+18*cos(j*11-i)
            e(a,b,1.5,1.65,'ffde83')
            glow(a,b,6,'fcb650',.69)
    pop()

def lamp(x,y,z):
    push(x,y,0,z,z)
    line(INK,4.5,0,0,(0,-150))
    line('985eb7',1,1,0,(1,-150))
    for j in (-1,1):
        line(INK,3,0,-113,(j*11,-122,j*16,-123,j*16,-136))
        e(j*16,-144,8,11,'ffedaf',INK,2)
        glow(j*16,-144,33,'ffac34',.84)
        e(j*16,-144,4,9,'ffffeb')
    panel(-7,-19,14,21,4,NAVY)
    pop()

def water(t,story):
    # Each beat's central plume and two parabolic fans decay separately.
    hits=[(at,level,col) for at,level,col in story['jets'] if 0<=t-at<2.7]
    power=0
    colors=('ff50b7','05ddff','ffce3a','92ffb3')
    pulses=[]
    for at,level,col in hits:
        u=(t-at)/2.7
        g=level*ease(u,0,.14)*(1-ease(u,.26,1))
        pulses.append((g,col))
    power,index=max(pulses,default=(0,0))
    for i in range(-9,10):
        a=i/9
        x=180+17.4*i
        y=339+13*cos(a*2)
        h=11+12*sin(t*4+i*.73)**2+power*(.8+.2*cos(2.4*i))*(1-.74*abs(a))
        col=colors[(index+abs(i)//3)%4] if power>16 else '9695ff'
        glow(x,y,24,col,.49)
        for j in range(6):
            w=3.2+3*abs(sin(i+j*9+t*6))
            alpha(col,.46-.05*j)
            m.c.rectangle(x-w,y+5*j+1,w*2,1.9);m.c.fill()
        if i%3==0:
            path=(x,y,(x-5,y-h*.83,x+6,y-h*.94,x,y-h))
        else:
            side=1 if i<0 else -1
            w=side*(18+29*power/218)
            path=(x,y,(x+w*.42,y-h*1.24,x+w*.75,y-h*1.24,x+w,y-5))
        line(col,3.2,*path)
        line('e4fbff',1.09,*path)
        for j in range(4):
            r=(j*.25+t*1.36+i*.12)%1
            if i%3==0:
                xx=x+4.6*sin(15*r+i);yy=y-h*r
            else:
                xx=x+w*r;yy=y-h*3.78*r*(1-r)
            e(xx,yy,1.1,1.6,'ffffff')
        if i%3==0:
            glow(x,y-h,12,col,.69)
            for k in range(4):
                dx=8*sin(k*13.7+3*t+i)
                e(x+dx,y-h-5*cos(i+9*t+k),1,1.8,'fff8fc')
    if 16.61<t<20.72:
        u=ease(t,16.61,17.77)
        fade=1-ease(t,19.46,20.72)
        for i in range(80):
            a=i*pi/40
            if i/80>u:break
            x=180+6.1*16*sin(a)**3
            y=165-5.3*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))
            y+=165*(1-fade)+2*sin(8*t+i)
            col=colors[(i//10)%4]
            if fade>.05:
                glow(x,y,12,col,.76*fade)
                e(x,y,2.6*fade,2.6*fade,'fff6c0')
                if not i%8:spark(x,y,(4+3*cos(i+t*5))*fade)

def park(story,t,res,d):
    paste(base(res),res,76+179*sin(.00172*d))
    water(t,story)
    for i in range(4):
        x=37+273*i-(d*.71)%819
        if -80<x<432:canopy(x-45,407,.82)
        if -30<x<392:lamp(x,410,.79)
    for j in range(17):
        x=j*25-(d*.81)%25
        line(INK,3,x,412,(x,373));line('b0beeb',.82,x,412,(x,373))
    for h in (373,401):
        line(INK,4.8,0,h,(360,h));line('f5c6fc',.96,0,h-1,(360,h-1))
    for i in range(22):
        x=(i*88-d)%427-34
        y=428+(i*43)%217
        e(x,y,11,1.4,'f9bbac')
    for i in range(14):
        x=i*34-(d*1.32)%34
        for j in range(3):
            e(x-17,641-j*9,21,13,'135578' if j%2 else '0c7581')
        rosette(x-19,612+6*sin(i*3.14),.92,PINK if i%2 else RED,SUN)

