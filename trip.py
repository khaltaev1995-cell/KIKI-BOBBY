"""Kiki flies south. Scene coordinates 360 x 640, time in seconds."""
import sys
from math import sin, cos, pi
import characters as m, art
from characters import C,e,p,box,line,push,pop,K,W,clamp
from motion import track
def leap(t,a,b):
    k=clamp((t-a)/(b-a))
    return 4*k*(1-k)
navy='173657'; coral='fa5148'; gold='ffb729'; white='fffdf1'
def ease(a,b):return track(t,(a,0),(b,1))
def label(x,y,w,s):
    push(x,y)
    line(navy,42,-w/2+20,0,(w/2-20,0))
    c.select_font_face('DejaVu Sans',0,1)
    c.set_font_size(19)
    m.color(white)
    c.move_to(-c.text_extents(s)[2]/2,7);c.show_text(s)
    pop()
def cloud(x,y,z):
    push(x,y,0,z,z)
    for a,h,r in [(-35,0,24),(30,-2,20),(0,-12,32),(57,6,11)]:
        e(a,h,r,r,white)
    e(0,12,68,14,white);pop()
def sky(speed=10):
    art.wash(0,640,'348bde','7ee4f4','ffefbf')
    art.glow(275,124,114,'fff1ae',.85)
    e(275,124,36,36,'fff4aa')
    for i in range(8):
        cloud((i*211-t*speed*(.6+.1*(i%4)))%600-120,86+i%5*66,.48+.14*(i%4))
def towers(offset):
    for i in range(-2,19):
        x=i*29-offset%58
        y=288+42*sin(i*8)
        box(x,y,24,390-y,'61a6c4');box(x,y,8,390-y,'98d6de')
        for j in range(6):box(x+12,y+6+9*j,9,3,'b6e4e3')
    push(220-offset,389)
    line('4076a2',2,0,-319,(0,-209))
    for i in range(7):
        w=34-4.6*i;h=100+30*i
        box(-w,-h,w*2,h,'367aa6');box(-w,-h,w,h,'92d7e5')
        for j in range(5):box(-w,-h+6*j,w*2,1.3,'d4f4ef')
    pop()
    push(86-offset,376)
    p('c1f6ff',navy,2,-25,0,(7,-142),(67,-87,55,-28,23,0))
    for j in range(8):line('61b6cb',4,-16+j*3,-16-12*j,(34-j*j*.35,-16-12*j))
    line(white,6,-30,0,(9,-153));line(white,5,5,-113,(37,-113))
    pop()
def palm(x,y,z):
    push(x,y,0,z,z)
    line('95503e',15,0,0,(-25,-87,-4,-160,1,-172))
    for j in range(9):line('d88a4b',3,-12-5*sin(j*.35),-j*17,(-1-5*sin(j*.35),-j*17-4))
    push(0,-176,.05*sin(t*3+x))
    for j in range(7):
        push(0,0,-2.9+j*.62)
        p(['007e6a','13ac72','007b70'][j%3],None,0,0,0,(40,-36,95,-25,107,32),(58,1,38,16,0,0))
        line('53d68b',2,0,0,(41,-19,76,-6,94,14));pop()
    for a in [-12,5,18]:e(a,6,10,12,'894033')
    pop();pop()
def kitty(x,y,z,mood,run=False,air=0,tilt=0,look=(.6,0),phase=None):
    push(x,y,tilt,z,z)
    m.cat(0,0,1,int(run),air,0,0,look=look,mood=mood,phase=phase if phase!=None else (3*t if run else None),blink=abs(t-6.1)<.07 or abs(t-19.33)<.065)
    pop()
def case(x,y,z):
    push(x,y,0,z,z)
    for a in [-15,15]:e(a,26,5,5,K)
    line(navy,5,0,-22,(0,-43),(36,-48))
    line(K,47,-3,-10,(-3,8));line(gold,42,-3,-10,(-3,8))
    box(-16,-23,4,45,'ef7733');e(3,-4,9,9,coral);e(3,-4,5,5,white)
    pop()
def airport():
    sky()
    box(0,330,360,210,'83bdc8')
    for x in range(0,360,60):box(x,268,4,152,white)
    box(0,418,360,230,'e7d5b6')
    for j in range(5):box(0,438+j*38,360,2,'bead9f')
    for i in range(4):box(i*110,0,7,418,navy)
    box(0,151,360,8,navy)
    label(180,100,221,'АСТРАХАНЬ')
    box(269,206,120,216,navy);box(280,220,88,198,'4489b8')
    label(301,185,159,'ДУБАЙ  →')
    x=-28+122*t
    y=456-6*abs(sin(t*14))
    art.shadow(x,505,96,13,.6)
    case(x-76,472+3*sin(28*t),1)
    kitty(x,y,1.02,'happy' if t<1.8 else 'thrilled',True,look=(.7,-.55))
    box(346,203,25,217,navy)
def plane(x,y,z,angle,gear=False):
    push(x,y,angle,z,z)
    if gear:
        for a in [-26,67]:
            line(navy,5,a,10,(a,46));e(a,47,10,10,navy);e(a,47,4,4,'adbccc')
    p(coral,navy,3,-101,-7,(-136,-86),(-110,-86),(-48,-23))
    p('cee7f3',navy,3,-58,-12,(-100,-63),(-70,-63),(17,-18))
    p(white,navy,3,-137,-23,(-59,-29,43,-60,86,-27),(153,10,90,34,20,32),(-49,31,-131,12,-137,-23))
    p('55c9e0',None,0,-115,-2,(-7,29,68,12,112,6),(87,43,-49,40,-115,-2))
    p(navy,None,0,62,-28,(83,-26),(100,-13),(70,-13))
    for a in [-87,-65,41]:e(a,-11,6,9,navy)
    e(-8,-11,31,28,'73b8d7',navy,4)
    push();c.arc(-8,-11,26,0,2*pi);c.clip()
    kitty(-9,-1,.42,'delighted',look=(.5,.8));pop()
    p('a9d6ed',navy,3,12,19,(-53,80),(-88,77),(-42,16))
    e(-7,43,27,12,coral,navy,2);e(13,43,8,11,navy)
    pop()
def fly():
    sky(97)
    for j in range(7):cloud((195*j-179*t)%850-200,470+54*sin(j),1.35)
    x=-165+348*ease(3.5,5)+380*ease(7.15,8.25)
    plane(x,445-152*ease(3.5,5)-129*ease(7.2,8.3)+12*sin(4*t),1+1.72*leap(t,5,7.28),-.25+.25*ease(4,5.3)-.3*ease(7.2,8))
    for i in range(3):cloud((350*i-385*t)%960-210,580,2.2)
def land():
    sky(24);towers((t-9)*19)
    box(0,376,360,264,'f9d989');box(0,412,360,138,'666988')
    for i in range(6):box(i*98-t*322%98,495,53,6,white)
    x=-150+334*ease(8.25,9.85)+340*ease(10,11.5)
    y=217+185*ease(8.32,10)-14*leap(t,10,10.37)
    art.shadow(x,460,154,16,.62*ease(9,10))
    plane(x,y,1,.13-.13*ease(9,10),True)
    label(180,70,156,'ДУБАЙ')
def water(y,col,amp=5):
    c.move_to(-1,650)
    for j in range(-2,365,4):c.line_to(j,y+amp*sin(j*.058+5*t)+amp*.4*sin(j*.11-4*t))
    c.line_to(366,650);m.end(col,None,0)
def ocean():
    sky(7);towers(31)
    art.wash(360,280,'1293c5','32e9d7','0196b9')
    for j in range(44):
        x=(53*j+18*sin(2*t+j))%389
        e(x,366+(j*31)%269,5+5*abs(sin(j+t)),1.4,'9bfcf7')
def sprint():
    ocean();box(0,396,360,250,'ffde96')
    dist=(t-11.5)*215
    for i in range(6):palm(i*315-dist+70,426,.96)
    for i in range(22):
        x=i*72-dist
        e(x,555+38*sin(i*21),14,3,'eeb56a')
    if t<13.1:
        label(245-dist,292,157,'ПЛЯЖ  →')
        box(242-dist,313,7,90,'834338')
        case(91-dist,466,1.13)
    x=136+345*ease(15.54,16.72)
    h=leap(t,15.55,16.9)
    for i in range(7):
        f=(t*2.6+i/7)%1
        e(x-45-127*f,490-f*24,14*(1-f),9*(1-f),'fff2c9')
    art.shadow(x,498,101,17,.56)
    kitty(x,433-11*abs(sin(t*20))-160*h,1.26,'thrilled',True,h,-.03+.44*h)
    if t>13.5:palm(815-dist,654,1.8)
def spray(x,y,a):
    if 0<a<1:
        for i in range(34):
            vx=sin(i*3.72)*(75+6*(i%20))
            vy=210+29*(i%13)
            e(x+vx*a,y-vy*a+554*a*a,3+i%7,6+i%10,white if i%2 else '63ebfe',r=vx/205)
def duck(x,y,z):
    push(x,y,.14*sin(t*6),z,z)
    e(0,4,28,15,'ffbd0d',K,2)
    e(14,-12,16,16,'ffdb32',K,2)
    e(27,-8,10,4,'ff7336',K,1.5);e(18,-16,3,4,K)
    e(-7,2,13,7,'ffe66b',r=.2);pop()
def splash():
    ocean()
    water(389,'1bd9d5')
    x=-104+263*ease(16.5,17.55)+41*sin(2*t)*ease(17.9,19)
    y=174+374*ease(16.55,17.72)-142*ease(17.85,18.6)+159*ease(20.05,20.85)-176*ease(21.5,22.45)+7*sin(7*t)
    z=1.18+.48*ease(18,19)
    if t<20.55:duck(304+10*sin(t*4),417+5*cos(t*5),1.1)
    if 18.38<t<20.28 or t>22.2:
        for j in [-1,1]:
            e(x+j*91,y+15+9*j*sin(15*t),19,14,W,K,3)
            spray(x+j*97,440,((t*2+j*.25)%1)*.86+.1)
    mood='bracing' if t<18.15 else 'happy' if t<19.62 else 'alarmed' if t<22.9 else 'laughing'
    kitty(x,y,z,mood,air=1,tilt=.94*(1-ease(17.45,18.14)),look=(.55,-.95 if t>22 else 0))
    if t>21.3:duck(x,y-133+10*abs(sin(t*9)),1.53)
    water(433,'eafff6',8);water(443,'18bfcb',8)
    spray(150,441,t-17.23)
    if 19.8<t<22:
        h=leap(t,19.8,22)
        water(452-h*311,'edffff',h*23)
        water(467-h*311,'05a6cb',h*23)
        water(530-h*288,'1eced0',h*18)
    water(546,'109ebc',9)
    water(592,'117fa8',12)
def frame(i):
    global t,c
    t=m.t=i/24
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=C.Context(s);m.painter=art.paint
    c.scale(3,3);c.set_line_cap(1);c.set_line_join(1)
    (airport if t<3.5 else fly if t<8.25 else land if t<11.5 else sprint if t<16.5 else splash)()
    return bytes(s.get_data())
if __name__=='__main__':
    for i in range(600):sys.stdout.buffer.write(frame(i))
