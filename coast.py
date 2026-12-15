"""Beach cast. Foot origin, local +x forward, gait phase in cycles."""
from math import sin,cos,pi
import characters as m
from characters import K,W,p,e,push,pop,line,eye,eyelids,clamp
from art import PALETTE
Y='ffcd24';R='fa4b3a';O='ff9224';B='a0c3da';F='fffcf5'
PALETTE.update({Y:('fff8a5','ffdc27','f48b0c'),R:('ff9964','fa5041','c52350'),
                O:('ffd153','ff7a18','d94732'),B:('ebf7ff','99bedb','6384a8'),
                F:('ffffff','fffdf5','c3dbf2')})

def eyes(x,y,z,gaze,up,blink,mood):
    push(x,y,0,z,z)
    for j in (-1,1):
        lid=max(blink,float(mood=='laughing'))
        if mood in ('smug','proud'):lid=max(lid,.35 if j==1 else .12)
        if mood=='wink' and j==-1:lid=1
        wide=mood in ('stunned','panic','amazed')
        eye(j*17,0,15,19 if wide else 17,gaze,up,False,lid)
        if mood in ('sad','worried'):
            e(j*21,10,5,2.6,'9ce6f9')
        if mood=='panic' and j==1:
            e(35,-11,3,6,'8ae3ff',K,1)
            e(34,-12,1,2,W)
        slope={'smug':j*5,'proud':j*6,'panic':-7,'wink':j*6,'angry':6,'determined':6,'worried':-6,'sad':-7}.get(mood,0)
        yb=-23-6*wide+2*blink
        line(K,3,j*28,yb-slope*.65,(j*22,yb-3,j*15,yb+slope,j*10,yb+slope))
    pop()

def bird(gull,phase,run,flap,gaze,up,blink,mood,tilt,open_beak):
    t=m.t
    feather=F if gull else Y
    foot=sin(2*pi*phase)*run
    for j in (-1,1):
        a=j*(14+12*foot)
        b=-6-10*max(0,j*run*cos(2*pi*phase))-flap*23
        line(K,7,j*11,-28,(a,b));line(O,4,j*11,-28,(a,b))
        e(a+4,b,13,5,O,K,2,-j*foot*.38)
    push(0,-34+3*abs(foot),.115*foot)
    wing_angle=.25+flap*(.08+sin(t*20)*.93)
    if gull:
        push(10,-5,-wing_angle)
        p(B,K,3,0,0,(22,-22,65,-27,90,-15),(66,-11,45,15,4,12))
        pop()
    p(feather,K,3,-30,-7,(-56,-17),(-48,10,-34,27,0,26),(40,26,44,-9,18,-19))
    push(4,-23,tilt+.043*sin(t*5))
    e(0,0,39,35,feather,K,3)
    p(feather,K,2.5,-18,-29,(-27,-45,-12,-45,-6,-36),(-8,-47,3,-43,7,-34))
    e(-22,10,8,4,'ffac86')
    eyes(6,-3,.77,gaze,up,blink,mood)
    gape=open_beak+(.7 if mood in ('laughing','stunned','amazed') else 0)
    if mood in ('determined','angry'):
        e(-22,9,12,8,'ff8560')
        for i in range(3):line('e65840',1.3,-28+5*i,11,(-26+5*i,7))
    if gull:
        if mood in ('panic','stunned','amazed'):
            e(31,19,15,10,K)
            e(30,24,8,4,'ff839d')
            gape=1.45
        p(O,K,2.6,15,9,(35,2,58,7,61,18),(48,14,36,23,17,18))
        p(O,K,2,15,16,(50,17),(31,25+9*gape),(18,21+6*gape))
        e(31,10,2,1,K)
    else:
        if mood in ('angry','determined','sad'):gape=0
        if mood=='laughing':gape=1.25+.22*sin(t*23)
        if mood in ('angry','determined','sad'):
            p(O,K,2.2,-5,19,(5,4,23,4,31,19),(24,24,5,24,-5,19))
            line(K,2.25,0,19,(6,13,21,13,26,19))
        else:
            e(13,19,15,5+gape*6,K)
            e(13,21+gape*5,11,4,'ff8359')
            p(O,K,2.2,-6,13,(1,16,8,9,15,10),(22,10,28,16,33,13),(30,25,1,25,-6,13))
        e(12,14,2,1.4,'983836')
    pop()
    push(-16,0,wing_angle if gull else .18+.5*flap*sin(17*t))
    p(B if gull else Y,K,2.8,10,-5,(-2,-18,-29,-6,-(82 if gull else 33),-15),
      (-36 if gull else -31,15,-10,20,11,9))
    if gull:p('334866',None,0,-77,-13,(-49,-9),(-46,2))
    else:line('fff4a5',3,-19,0,(-10,4,0,3,2,-1))
    pop();pop()

def crab(phase,run,flap,gaze,up,blink,mood,tilt,snap):
    for j in (-1,1):
        for i in range(4):
            x=j*(14+i*10);a=2*pi*phase+i*pi+j
            for col,w in [(K,8),(R,4)]:
                line(col,w,x*.72,-20,(x,-14),(x+j*6+8*run*sin(a),-4-7*run*max(0,cos(a))))
    push(0,-30+run*2*sin(phase*4*pi),tilt)
    e(0,0,43,23,R,K,3)
    e(0,8,26,12,'ff9462')
    for j in (-1,1):
        for col,w in [(K,12),(R,7)]:line(col,w,j*13,-11,(j*14,-34))
        push(j*51,-14-15*flap,j*.44)
        line(K,10,-j*13,19,(0,4))
        line(R,6,-j*13,19,(0,4))
        e(0,0,15,13,R,K,2)
        for k in [-1,1]:
            push(k*7,-6,k*(.04+.55*(1-snap)),k,1)
            p(R,K,2,-4,0,(-7,-10,2,-26,5,-24),(11,-15,12,-3,6,2))
            pop()
        pop()
    for j in (-1,1):e(15*j,-35,15,17,W,K,1.8)
    eyes(0,-35,.87,gaze,up,blink,mood)
    if mood in ('stunned','laughing','panic'):
        e(0,3,10,8+2*sin(m.t*26),K);e(0,7,6,3,'f98591')
    elif mood in ('smug','proud','wink'):
        p(W,K,2,-16,-2,(-5,2,9,2,17,-5),(12,14,-7,17,-16,-2))
        line(K,1,5,1,(5,7))
    elif mood=='sad':line(K,3,-10,7,(-3,-1,4,-1,11,7))
    else:line(K,2.8,-9,3,(1,8,9,5,12,-1))
    pop()

def animal(kind,x,y,scale=1,face=1,phase=0,run=0,flap=0,gaze=0,up=0,
           blink=False,mood='calm',tilt=0,action=0,angle=0):
    offsets={'duck':.3,'gull':1.6,'crab':2.44}
    lid=max(float(blink),eyelids((m.t+offsets[kind])%5,(1,3.6)))
    if mood=="wink":lid=float(blink)
    push(x,y,angle,scale*face,scale)
    args=(phase,run,flap,gaze,up,lid,mood,tilt,action)
    if kind=='crab':crab(*args)
    else:bird(kind=='gull',*args)
    pop()
