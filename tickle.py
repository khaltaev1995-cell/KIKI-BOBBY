"""Episode 02: Don't sneeze!"""
from math import sin,cos,pi
import sys
import characters as m, art
from characters import C, K, W, e, p, line, push, pop, eyelids, clamp
from director import camera
from motion import track,settle,leap
from trip import palm

def key(*keys):return track(t,*keys)
def beat(*poses):
    return next(value for end,value in poses if t<end)
def wings(x,y,size,angle=0,hue=0):
    push(x,y,angle,size,size)
    for j in (-1,1):
        push(0,0,0,j*(.38+.64*abs(sin(14*t+.7*hue))),1)
        a,b=[('ff4a77','ffd852'),('4ddcef','a874fb'),('ff903b','fff07a')][hue%3]
        e(12,-8,11,17,a,K,2,.65)
        e(10,6,9,10,b,K,2,.3)
        e(16,-14,4,5,W)
        line(K,1.4,0,-7,(6,-16))
        pop()
    e(0,0,3,10,K);pop()
def flower(x,y,z,col):
    push(x,y,0,z,z)
    line('388c53',3,0,0,(0,21))
    for j in range(6):e(7*cos(j*pi/3),7*sin(j*pi/3),5,5,col)
    e(0,0,5,5,'ffb42e');pop()
def meadow():
    art.wash(0,640,'55b5e4','fff3c7','ffe491')
    art.glow(276,106,92,'ffda77',.9);e(276,106,40,40,'fff7be')
    for j in range(6):
        e(j*90-32,367,142,103+42*sin(j*3.6),'75be9f')
    for j in range(9):
        e(j*58-38,429,82,88+30*cos(j*3),'32968b')
    art.wash(457,190,'a3d674','ffe89c','fac47a')
    for j in range(15):
        flower(j*29,445+12*sin(9*j),.74,[W,'ff9e94'][j%2])
    for j in range(12):
        flower((j*87)%390,573+22*sin(j),1+.45*sin(j*5),[W,'ff9b64','fa86ac'][j%3])
    for j in range(25):
        e((j*109+t*8)%380,130+305*(.5+.47*sin(j*8+.19*t)),1.35,1.35,'fffde3')

def draw(time):
    global t
    m.t=t=time
    image=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=C.Context(image)
    c.scale(3,3);c.set_line_cap(1);c.set_line_join(1)
    m.painter=art.paint
    if t<2.5:camera(c,125,319,key((0,1.77),(2.5,1.45)))
    elif 4.55<t<7.7:camera(c,125,335,key((4.55,1.65),(7.7,2.16)))
    elif 7.7<=t<9.4:camera(c,260,404,2.12)
    elif 9.4<=t<12:camera(c,125,349,key((9.4,1.67),(11.9,2.28)))
    elif 14.15<t<16.3:camera(c,125,345,1.76)
    elif 16.3<=t<19.4:camera(c,254,398,key((16.3,1.84),(19.4,2.26)))
    else:camera(c,180+8*settle(t,12.43,48),378,1.05+.1*settle(t,12.43,24))
    meadow()
    # Breathing, staggered anticipation, recoil and ear follow-through.
    inhale=key((5.6,0),(6.44,1),(6.78,0),(9.44,0),(10.2,.64),(10.53,.14),(11.88,1.23),(12.39,1.42),(12.53,0))
    snap=settle(t,12.38,14,5)
    shake=sin(t*52)*inhale
    pitch=-.3*inhale+.82*snap+.064*sin(t*3)+.024*shake+key((0,-.22),(1.7,.12),(3.1,-.28),(4.42,0),(14,0),(15.4,.25),(17,-.08),(19,.14),(23.8,-.11))
    x=94+4*sin(t*2)+shake*2+13*snap
    y=353+3*sin(4*t)-22*inhale+25*snap-abs(sin(15*t))*6*(19.6<t<21)
    dogblink=eyelids(t,(.51,1.97,3.71,4.92,5.25,6.97,8.83,9.91,11.1,13.12,13.46,14.89,15.27,16.8,18.48,21.4,22.92,23.18,24.55))
    catblink=eyelids(t,(.9,2.92,4.29,5.95,7.96,9.58,10.91,12.6,13.85,14.19,16.61,17.43,17.78,18.94,20.58,22.14,23.69))
    bx=x+.85*(73*cos(pitch)+7*sin(pitch))
    by=y+.85*(73*sin(pitch)-7*cos(pitch))
    kx=250+33*settle(t,12.58,9,3)+3*sin(t*3)
    ky=448+3*sin(5*t)-6*abs(sin(17*t))*(7.7<t<9.4)-leap(t,12.6,.73,72)-leap(t,21,.55,56)
    kt=.092*sin(3*t)+.67*settle(t,12.58,11,3)+key((16,0),(17.1,-.18),(19,.15),(20.92,-.4),(21.14,.4),(21.6,0))
    # Follow the butterfly from nose to nose.
    fx=key((0,153),(.84,42),(1.62,200),(2.41,261),(3.2,98),(3.66,165),(4.22,bx),(12.43,bx),(13.08,274),(13.86,348),(14.7,390),(15.55,380),(16.44,299),(17.18,kx-19),(21,kx-19),(21.4,168),(22,145),(22.7,bx),(26,bx))
    fy=key((0,309),(.84,218),(1.62,198),(2.41,278),(3.2,201),(3.66,245),(4.22,by),(12.43,by),(13.08,180),(13.86,249),(14.7,162),(15.55,390),(16.44,348),(17.18,ky-10),(21,ky-10),(21.4,205),(22,225),(22.7,by),(26,by))
    if t<4.2 or 12.5<t<17:fy+=7*sin(13*t)
    dm=beat((.9,'amazed'),(2.9,'delighted'),(4.6,'curious'),(5.66,'stunned'),(6.23,'worried'),(6.69,'bracing'),(8.45,'relieved'),(9.44,'nervous'),(10.39,'alarmed'),(10.8,'bracing'),(11.5,'terrified'),(12.88,'bracing'),(14.6,'stunned'),(15.68,'sad'),(17.5,'curious'),(19.6,'teasing'),(21,'laughing'),(22.54,'amazed'),(25.1,'terrified'))
    km=beat((4.25,'curious'),(6.76,'amazed'),(7.72,'teasing'),(9.4,'laughing'),(10.55,'smug'),(12.56,'alarmed'),(13.41,'bracing'),(14.62,'stunned'),(16.51,'suspicious'),(17.25,'curious'),(18.33,'stunned'),(20.26,'worried'),(21.48,'bracing'),(22.75,'amazed'),(25.1,'laughing'))
    glancing=13.46<t<16 or 18<t<21
    look=(.96,.58) if glancing else ((fx-x-16)/65,(fy-y+18)/68)
    if 14.91<t<15.45:look=(0,0)
    art.shadow(94,503,94,16,.75);art.shadow(264,503,79,13,.61)
    push(x,y,0,.85,.85)
    m.dog(0,0,1,0,pitch,0,look=look,blink=dogblink,cross=4.22<t<12.45 or t>22.63,ear=.23*sin(t*4)-.43*inhale+1.45*settle(t,12.53,15,4),mood=dm)
    pop()
    kl=((kx-fx)/68,(fy-ky+17)/65) if t<5 or 15.62<t<22.5 else (.86,-.72)
    if 13.65<t<14.32 or 18.22<t<18.85:kl=(0,0)
    push(kx,ky,0,1.03,1.03)
    m.cat(0,0,-1,0,0,0,0,mood=km,gesture='giggle' if km=='laughing' else None,look=kl,lean=kt,blink=catblink,tail=.78+.18*sin(t*4))
    pop()
    for start,ox,oy in [(12.45,159,359),(21,247,422)]:
        d=t-start
        if 0<d<.42:
            for j in range(9):
                u=ox+(1 if start<15 else -1)*d*(220+38*j)
                e(u,oy+sin(j*6.9)*d*177,9*(1-d),2,W)
    wings(fx,fy,.77+.08*sin(t*6),.13*sin(t*6))
    if t>21.31:
        for i,(ox,oy) in enumerate([(-53,-60),(9,-82),(62,-44),(-77,-16)]):
            u=clamp((t-21.31-.21*i)/1.36)
            wings((1-u)*(370-94*i)+u*(x+ox),(1-u)*(100-52*i)+u*(y+oy)+14*sin(12*t+i)*(1-u),.72,.32*sin(i+t),i+1)
    return image

if __name__=='__main__':
    for i in range(600):
        surface=draw(i/24)
        sys.stdout.buffer.write(surface.get_data())
