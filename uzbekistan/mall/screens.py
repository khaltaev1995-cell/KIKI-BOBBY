"""Counter reverse angle. The game and video call run on the handset."""
from .clerk import *

def game(story,t):
    rect(-152,-74,304,148,'17156d','5651e9','1ce2ff','ffd797')
    for i in range(21):
        e((i*73)%298-149,(i*33)%100-69,1,.96,'fbffc7')
    for i in range(10):
        e(34*i-144,82-7*cos(7*i),35,37,JADE,'1378a1',.7)
    taps=story['catch']
    x=track(t,(9.58,-13),(10.12,-57),(10.66,43),(11.2,-23),(11.5,20),
            (17.42,36),(17.68,-29),(17.94,-27),(20.16,-49),(20.6,-6))
    for a,u in zip(taps,[-57,43,-23,-29,42]):
        v=(t-a)/.61
        if -1<v<=0:
            y=37+v*117
            for i in range(1,5):
                e(u+3*sin(i+8*t),y-i*10,5-i,5-i,'ffef77')
            star(u,y,18,SUN,-v*2)
            shine(u-6,y-4,3)
        if 0<v<.55:
            for i in range(8):
                ang=i*pi/4
                spark(u+58*v*cos(ang),33-50*v+42*v*sin(ang),7*sin(v*pi/.55))
    push(x,48-4*sin(8*t))
    p(CORAL,INK,2,-25,-5,(25,-5),(19,15),(-19,15))
    panel(-29,-10,58,9,4,SUN,INK,2)
    for j in (-1,1):e(j*8,3,2,3,INK)
    line(INK,1.6,-4,6,(0,10,4,6,4,5))
    pop()
    for i in range(3):
        heart(86+20*i,-54,.47+.07*sin(9*t+i))

def video(story,t):
    rect(-155,-80,310,160,'7987ff','6dfaff','fff1af')
    for j in range(11):
        e(j*31-150,40+24*sin(j*7),14,18,'bbfff6')
    # Same cast, same t and voice cues. Faces do not freeze during the ring.
    hero(story,t,'k',-67,83,1.17,'teasing' if t<19 else 'delighted',face=1,tilt=.13*sin(8*t),
         sh=False,look=(.09,0),reach=(-5,33+11*sin(16*t)))
    hero(story,t,'b',68,91,1.07,'thrilled',face=-1,tilt=-.15*cos(7*t),
         sh=False,look=(.1,.03))
    call_key(-44,47,16+2*cos(16*t),True)
    call_key(44,47,17+2*cos(16*t),False)

def reverse(story,t):
    # A view past the clerk's lime sleeves, down at the phone.
    rect(0,0,360,650,'fee4b6','fff8da','fffdf9','bedbfe')
    for x in (8,349):
        panel(x-38,13,75,150,16,MILK,'9473bc',1.8)
        phone(x,83,1.9,LILAC if x<100 else BLUE,.17,True)
    shadow(180,116,86,29,.5)
    e(180,96,49,31,RED,INK,2)
    e(180,90,43,29,BRASS,INK,2)
    panel(175,66,10,17,3,BRASS,INK,2)
    e(180,66,13,8,BRASS,INK,2)
    shine(158,79,9)
    for j in (-1,1):
        push(180,0,0,j,1)
        line(INK,75,127,591,(137,481,152,479,135,351))
        line(BLACK,67,127,591,(137,481,152,479,135,351))
        p(LIME,INKCAT,4,47,660,(67,503),(84,481,160,479,206,499),(222,679))
        line('87b716',4,69,516,(109,497,151,499,183,510))
        pop()
    shake=1 if 17.97<t<18.42 else 0
    push(180+shake*4*sin(56*t),318+4*sin(6*t),.042*sin(t*7)+.052*shake*sin(t*40))
    panel(-161,-86,322,172,26,MINT,INK,3)
    panel(-157,-82,314,164,23,INKCAT)
    push()
    panel(-151,-75,302,150,17,None,clip=True)
    if 18.025<t<20.16:video(story,t)
    else:game(story,t)
    if 20.15<t<20.31:slab(-153,-76,306,152,INK,.86)
    pop()
    panel(-146,-16,9,32,4,INKCAT)
    line('f8fbff',2,-25,70,(25,70))
    for j in (-1,1):
        x=147*j
        for n in range(2):mitt(x,-58-14*n,17,.19*j)
        u=track(t,(19.68,0),(20.15,1),(20.32,.4)) if j==1 else 0
        if t<18:
            u=.06+.14*(.5+.5*sin(12*t+j))
        for c,w in [(INKCAT,51),(BLACK,45)]:
            line(c,w,x,58,(j*(113-68*u),38+9*u+4*sin(14*t)))
        e(j*(113-68*u),38+9*u+4*sin(14*t),16,12,'c56687',r=.34*j)
    pop()
    if 17.98<t<18.54:
        rays(293,208,t)
        push(67,208,0,-1,1);rays(0,0,t);pop()
    for j in (-1,1):
        push(180,0,0,j,1)
        p(BLACK,INKCAT,4,-34,692,(41,590,131,539,164,513),(171,550,145,619,133,642),(118,675))
        p('aa5479',INK,2,61,638,(143,543),(135,619))
        pop()

def idea(x,y,t):
    s=ease(t,15.28,15.47)-ease(t,16,16.22)
    if s<.01:return
    push(x,y,.11*sin(t*11),s,s)
    glow(0,0,44,'ffef1a',.91)
    for j in range(7):
        push(0,0,pi*j/5-1.88)
        line(INK,5,0,-22,(0,-30));line('ffdb42',3,0,-22,(0,-30))
        pop()
    e(0,0,16,17,SUN,INK,2.5)
    shine(-7,-6,6,-1)
    panel(-7,13,14,10,3,MILK,INK,2)
    line(INK,1.5,-5,18,(5,18))
    line('fff7ad',2.2,-6,1,(0,12),(6,1))
    pop()

