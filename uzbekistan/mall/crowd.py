"""Mall visitors, two balconies and the front row."""
from .dancer import *

def shopper(i,x,y,z,t,beat,dance,balcony=False):
    variant=i%6
    fur=(MILK,BREAD,WOOD,MINT,MILK,LILAC)[variant]
    shirt=(PINK,BLUE,TEAL,CORAL,VIO,SUN)[variant]
    phase=beat*pi+.32*i
    pulse=.5+.5*cos(phase*2)
    cheer=ease(t,2+i%4*.32,2.7+i%4*.32)
    gaze=clamp((180-x)/85+.5)*2-1
    bounce=dance*(4+13*pulse)+3*leap(t,2.2+(i%5)*.34,.36,3)
    if not balcony:shadow(x,y,48*z,7*z,.51)
    push(x,y-bounce,.11*dance*sin(phase),z,z)
    for j in (-1,1):
        e(13*j,-7,9,7,fur,INK,1.9)
        up= .5+.5*sin(phase+j)
        v=-16-10*cheer-dance*(22+40*up)
        u=j*(22+7*cheer+dance*13)
        line(INK,10,j*14,-31,(u,v))
        line(fur,6.3,j*14,-31,(u,v))
        e(u,v,6,7,fur,INK,1.8)
    panel(-20,-47,40,35,12,shirt,INK,2)
    line('ffeedb',2,-14,-19,(14,-19))
    push(0,-55,.11*sin(t*4+i)+.16*(1-cheer)*gaze)
    for j in (-1,1):
        if variant==0:
            e(14*j,-25,8,19,fur,INK,2,r=j*.29)
            e(15*j,-27,3.5,12,'ff92b6',r=j*.29)
        elif variant in (1,4):
            e(20*j,-17,10,10,BLACK if variant==4 else fur,INK,2)
            e(20*j,-17,5,5,'fc9995' if variant==1 else '505777')
        elif variant==3:
            e(14*j,-16,13,13,fur,INK,2)
        else:
            push(18*j,-16,.29*j,j,1)
            p(fur,INK,2,-15,0,(3,-21,13,-21,10,10))
            p('ff98ae',None,0,-5,-1,(6,-12),(7,2))
            pop()
    e(0,0,28,22,fur,INK,2)
    e(0,10,16,10,CREAM)
    for j in (-1,1):
        if variant==4:e(12*j,-1,10,11,BLACK,r=.3*j)
        if (t*1.2+i*1.47)%4<.105 or dance and i%3==1 and sin(phase)>.38:
            line(INK,2.5,11*j-6,0,(11*j-3,-6,11*j+4,-6,11*j+6,0))
        else:
            dy=3.7 if balcony else .64
            e(11*j,-2,7.8,8.6,MILK,INK,1.3)
            e(11*j+gaze*2,-2+dy,5.4,6.25,INKCAT)
            e(11*j+gaze*2-1.8,-4+dy,1.95,2,'ffffff')
        e(20*j,7,4.5,2.4,'fd839c')
    e(0,5,4,2.7,INK)
    if dance:
        p(INK,INK,1,-9,10,(9,10),(6,21,-5,21,-9,10))
        e(0,15,4.5,2.2,'ff879c')
    elif cheer>.62:
        e(0,13,3.3,4,INK)
    else:line(INK,1.6,-4,11,(0,15,4,11,4,11))
    pop();pop()

def watchers(t,beat,party):
    # Turn heads and part to leave the centre aisle clear.
    for i in range(8):
        x=19+i*46
        shopper(i,x,164,.64+.036*cos(i*9),t,beat,party,True)
    panel(-6,145,372,6,1,BLUE if party else WOOD,INK,1.4)
    for i in range(19):
        x=i*20
        line('73f7ff' if party else 'edd3bb',2,x,151,(x,172))
    slab(0,151,360,22,'704dba' if party else '97dcff',.48)
    panel(-6,168,372,8,1,BLUE if party else BRASS,INK,1.4)
    if party:line('62ffff',1.9,0,148,(360,148))
    for j in (-1,1):
        for n in range(3):
            x=180+j*([99,149,120][n]+ease(t,.52,1.87)*(23 if n==0 else 13))
            y=(337,385,429)[n]
            shopper((n*2+int(j>0)+2)%6,x,y,(.89,1.01,1.14)[n],t,beat,party)
    if 3.3<t<4.15 or 6.57<t<7.23:
        rays(33,267,t)
        push(325,272,0,-1,1);rays(0,0,t);pop()

def friends(story,t,beat,party):
    phase=beat*pi
    react=ease(t,4.96,5.28)-ease(t,6.34,6.68)
    for tag in ('k','b'):
        cat=tag=='k'
        j=-1 if cat else 1
        x=180+j*(114-31*react)+party*8*sin(phase)
        y=534+15*(not cat)+react*7
        z=.99+.28*react
        gaze=-.74 if t<5 or t>6.53 else .03
        if t<2.17:mood='curious'
        elif t<5:mood='amazed'
        elif t<6.39:mood='suspicious' if cat else 'worried'
        elif t<8.75:mood='stunned'
        elif t<22.27:
            mood='laughing' if 15.74<t<16.68 else ('thrilled' if cat else 'delighted')
            if 15.28<t<15.72:mood='amazed'
            gaze=-.16+.34*cos(phase*.5)
        else:mood='stunned' if t<23.34 else 'laughing'
        hop=0
        if party:hop=24*abs(sin(phase+.38*j))**2
        tip=.15*sin(t*4+j) if not party else .21*sin(phase+j)
        shadow(x,y,57*z,8*z,.59/(1+hop/23))
        reach=None
        if party:
            high=.5+.5*cos(phase*j+1)
            reach=(x-j*(50+5*high),y-hop-40-36*high)
        hero(story,t,tag,x,y-hop,z,mood,sh=False,look=(.68,gaze),run=party*.43,
             phase=beat*.5+.23*j,tilt=tip,reach=reach,
             squeeze=1-.083*party*cos(phase*2),roll=.08*party*sin(phase+.4*j),
             hit=2.34 if t<6 else 22.28)
        if 5.27<t<5.76 and not cat:rays(x+24,y-198,t)
    if t>14.85:
        rise=ease(t,14.85,15.33)
        bottom=702-134*rise
        frozen=15.28<t<15.72
        flap=.98 if frozen else .46+.36*sin(phase*2)
        lift=0 if frozen else 20*(1+sin(2*phase)) if party or t>23.03 else 0
        duck(t,180,bottom,.83,'stunned' if frozen or 22.27<t<23.02 else 'laughing',
             1,flap,.17*sin(phase),.5*party,lift=lift,up=-.4)
        if frozen:rays(215,bottom-52,t)

