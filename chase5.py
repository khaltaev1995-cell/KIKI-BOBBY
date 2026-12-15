"""Single continuous tracking shot on the beach at JBR."""
from math import pi,sin,cos
import sys
import characters as m,art
from characters import C,K,W,e,p,line,box,push,pop
from dubai import background
from movement import Path,Move,follow,pivot
from motion import track,leap,settle

cat=Path(362,495,Move(0,1.22,247,495),Move(2.18,5.97,1050,494,.09),
         Move(7.48,8.45,1088,380),Move(9.37,10.53,862,505))
dog=Path(93,508,Move(2.53,6.68,1141,528,.1),Move(6.68,7.47,1251,528,.09),
         Move(8.76,9.38,1215,516),Move(9.56,10.62,1011,517))

def castle(x):
    push(x,515)
    art.shadow(0,0,137,21,.72)
    for dx,top,w in [(0,-145,42),(-59,-108,27),(59,-108,27)]:
        push(dx,0)
        p('d88849','8f4938',3,-w-7,0,(-w,top),(w,top),(w+7,0))
        box(-w+2,top+2,w*1.35,-top-3,'ffbf63')
        for i in range(3):
            box(-w+2+i*(w*.72),top-8,w*.48,15,'ffe191')
        line('a05636',4,-w,top+9,(w,top+9))
        line('ffe497',3,-w,top+12,(w,top+12))
        if dx:
            line('85402d',10,0,top+34,(0,top+49))
        pop()
    line('81412e',39,0,-34,(0,-13))
    e(0,1,101,12,'eda14e')
    for i in range(19):e(i*10-90,3+sin(i)*6,4,2,'ffdc86')
    pop()

def rear(feline):
    if feline:
        for j in (-1,1):
            p(m.A,K,3,j*46,-17,(j*49,-73),(j*10,-42))
            m.paw(j*27,38,11,W)
        e(0,14,48,27,m.A,K,3);e(0,-15,54,40,m.A,K,3)
        line('f33749',10,-39,15,(0,27,21,21,37,16))
        line(K,17,0,33,(-22,56,-68,32,-63,-18))
        line(m.A,12,0,33,(-22,56,-68,32,-63,-18))
    else:
        for j in (-1,1):m.paw(j*38,156,22,W)
        e(0,109,65,55,m.G,K,4);e(0,68,65,18,'15bfae',K,4)
        e(0,-4,81,81,m.G,K,4)
        for j in (-1,1):e(75*j,-16,32,64,m.B,K,4,-j*.32)
        line(K,22,0,128,(24,164,77,120,65,89))
        line(m.G,15,0,128,(24,164,77,120,65,89))
        e(65,89,9,11,W,K,2)

def draw(t):
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=C.Context(s);m.t=t;m.painter=art.paint
    c.scale(3,3);c.set_line_cap(1);c.set_line_join(1)
    cx,cy,cp,cv=cat.pose(t,72)
    dx,dy,dp,dv=dog.pose(t,95)
    scroll,z=follow(cx,dx,360,98)
    background(t,'jbr',scroll)
    push(0,500,0,z,z);c.translate(-scroll,-500)
    for j in range(53):
        x=33*j
        e(x,554+33*sin(j),9,2.5,'e8a257')
        if j%5==0:e(x,588,5,3,'fff8dc')
    for x,y in [(cx,cy),(dx,dy)]:
        art.shadow(x,max(y,492),82,14,.54)
    for x,y,v in [(cx,cy,cv),(dx,dy,dv)]:
        if v>120:
            for j in range(6):
                u=(t*2.4+j/6)%1
                e(x+(-1 if t<9 else 1)*(29+84*u),y-u*28,11*(1-u),7*(1-u),'ffefbf')
    if t>=9.38:castle(1050)
    if t<9.25:cf,scale,back=pivot(t,1.86,.38,-1)
    else:cf,scale,back=pivot(t,9.26,.28,1)
    lift=leap(t,4.97,.86,124)+leap(t,7.48,.97,54)+leap(t,9.37,1.16,136)
    crouch=track(t,(0,.79),(1.17,.8),(1.59,1.05),(2.05,.76),(2.31,1),(5.64,1),(5.97,.61),(7.47,.61),(7.92,1))
    h=.89*crouch
    if t>8.45:cy-=10*track(t,(8.45,0),(8.63,1),(9.4,1),(10.5,0))
    push(cx,cy-lift,0,.89*cf*scale,h)
    c.translate(0,-48)
    tap=track(t,(1.04,0),(1.28,1),(1.46,0),(1.63,1),(1.78,0))
    if back:rear(True)
    else:
        mood='smug' if t<1.7 else 'teasing' if t<2.35 else 'thrilled' if t<5.9 else 'alarmed' if t>9.33 else 'laughing' if t>8.2 else 'curious'
        reach=(25+61*tap,21-74*tap) if tap>0 else None
        m.cat(0,0,1,min(1,cv/220),min(1,lift/90),0,0,phase=cp if cv>5 and not lift else None,
              mood=mood,reach=reach,gesture='giggle' if 8.21<t<9.24 else None,
              look=(.83,-.69 if t<2 else .27),tail=.42,lean=.12*sin(9*t))
    pop()
    if t<9.38:castle(1050)
    df,scale,back=pivot(t,1.78,.48,-1) if t<8 else pivot(t,8.64,.45,1)
    jump=leap(t,1.54,.73,99)+leap(t,4.15,.62,65)+leap(t,6.65,.81,64)+leap(t,9.44,.94,143)
    spin=2*pi*track(t,(6.67,0),(7.48,1))
    speed=min(1,dv/229)
    push(dx,dy-jump-abs(sin(dp*2*pi))*10*speed,0,.71*df*scale,.71*(1+.22*settle(t,7.48)))
    push(0,-90,spin-.15*speed)
    c.translate(0,-88)
    if back:rear(False)
    else:
        mood='happy' if t<1.38 else 'alarmed' if t<2.24 else 'determined' if t<6.51 else 'bracing' if t<7.54 else 'stunned' if t<8.74 else 'teasing'
        m.dog(0,0,1,speed,.19*sin(t*4),0,phase=dp if dv>3 else None,mood=mood,
              look=(.99 if t<8 else -.94 if t<9 else .72,.32),ear=settle(t,1.56)+.38*sin(dp*6)*speed)
    pop();pop();pop()
    return s

if __name__=='__main__':
    for i in range(264):
        im=draw(i/24);sys.stdout.buffer.write(im.get_data())
