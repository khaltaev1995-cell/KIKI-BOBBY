"""Original pearl-white feline vocalist, handheld microphone and reversible stage costume."""
from .dancer import *

SATIN='da0758'
HAIR='54204c'
PUFF='eb4232'
GOLD='ffdc6c'
COLORS.update({SATIN:('ffb0df','ff4186','de0752','940747','620d50'),
               HAIR:('ce6a78','7d2e58','441942','290e30','743556'),
               PUFF:('ffe283','ff8c36','f33422','b91646','881344')})

def coat(gap=0):
    # Local origin at collar. Panels separate symmetrically as the paws pull.
    for j in (-1,1):
        push(j*gap*45,4*gap,-gap*j*.22,j,1)
        p(PUFF,INKCAT,2.6,0,0,(18,-13),(39,-4,58,9,49,32),
          (56,46,55,72,44,79),(0,79))
        for y in (29,51,68):
            line('992442',1.8,3,y,(13,y+3,34,y+3,48,y-3))
            line('ff9860',1.5,4,y+3,(14,y+6,27,y+6,42,y+2))
        p('3a1732',INKCAT,1.8,0,0,(13,-14),(46,-7),(32,10),(10,20))
        line('ffbc53',3,3,1,(32,7),(43,-5))
        line('fff095',2,4,14,(4,78))
        panel(0,71,46,11,4,'612246',INKCAT,2)
        line(GOLD,2,4,77,(42,77))
        line('8c1236',5,34,43,(19,56))
        line('ffc97b',2,35,44,(20,57))
        if j==1:star(26,25,12)
        pop()

def sleeve(ax,ay,elbow,u,v):
    for col,w in ((INKCAT,35),(PUFF,30),('ff9248',14)):
        line(col,w,ax,ay,elbow,(u,v))
    for k in (.23,.46,.70,.89):
        x=ax+(elbow[0]-ax)*2*k if k<.5 else u+(elbow[0]-u)*2*(1-k)
        y=ay+(elbow[1]-ay)*2*k if k<.5 else v+(elbow[1]-v)*2*(1-k)
        e(x,y,16,15,PUFF,'b42a37',1.4)
    e(u,v,16,14,'442038',INKCAT,1.8)
    e(u,v,14,11,GOLD)

def loose(gap,flap):
    # A single back and collar remain visible between the open panels.
    wide=45*gap+33
    panel(-wide,-1,wide*2,83,11,'771e46',INKCAT,2.6)
    panel(-wide+5,6,wide*2-10,66,6,'432447',GOLD,2)
    for i in range(3):
        line('885064',1.6,-wide+6,20+17*i,(wide-6,20+17*i))
    for j in (-1,1):
        sleeve((wide-7)*j,7,((wide+24)*j,24+24*sin(flap+j)),j*(wide+40),46+29*sin(flap+j))
    coat(gap)

def vowel(t):
    # Relative to the 8.185 s pickup of the supplied concert recording.
    keys=[(0,.1),(.18,.86),(.34,.28),(.57,.68),(.76,0),(.94,.51),(1.07,.2),
          (1.29,.94),(1.46,.44),(1.61,.9),(1.79,.2),(2.03,.77),(2.23,.33),
          (2.46,.68),(2.67,.23),(2.84,.72),(3.32,.52),(3.51,.05),(3.72,.8),
          (3.9,.32),(4.18,.64),(4.29,.16),(4.50,.67),(4.68,.32),(4.83,.69),
          (5.01,.21),(5.2,.76),(5.41,.18),(5.61,.72),(5.8,.21),(6.02,.76),
          (6.29,.28),(6.47,.75),(6.9,.38),(7.26,.16),(7.49,0),(7.76,.21),
          (8.02,1),(8.26,.88),(8.41,.24),(8.59,1),(8.84,.77),(8.99,.23),
          (9.19,.82),(9.72,.6),(9.98,0)]
    return track(t,*keys)

def face(t,sing,tilt,party):
    push(0,0,tilt)
    for j in (-1,1):
        push(j*45,-28,.11*j,j,1)
        p(MILK,INK,2.8,-29,-5,(7,-53,27,-66,23,17))
        p('fd8baf','aa496b',1.5,-14,-9,(15,-40,18,-44,16,4))
        pop()
    p(MILK,INK,2.8,-62,-3,(-58,-69,54,-80,62,-6),
      (92,17,63,47,32,45),(18,55,-21,55,-36,45),(-68,46,-86,19,-62,-3))
    shut=max(m.eyelids(t,(1.42,5.47,7.19,8.84,22.19)),
             ease(t,7.72,8)-ease(t,8.5,8.86))
    for j in (-1,1):
        push(j*27,-1,0,j,1)
        e(15,20,21,13,'ffd5cd')
        e(16,20,15,9,'ff99a5')
        for k in range(3):line('ffcebd',2,8+k*6,21,(11+6*k,17))
        m.eye(0,1,18,19,(-.28+.32*sin(3*t))*j,.22,True,shut)
        h=-13+shut*17
        line('28122c',3.6,-15,h+4,(-5,h-7,14,h-6,22,h-10))
        line('28122c',2.3,14,h-3,(23,h-5))
        line(HAIR,3.2,-15,-22-4*sing,(-6,-29-4*sing,5,-27,12,-23))
        pop()
        push(65*j,19,.16*sin(t*6+j))
        e(0,0,5,5,BRASS,INK,1.2)
        line(GOLD,2,0,4,(0,13))
        p(JADE,GOLD,2,0,8,(-19,29,19,29,0,8))
        shine(-2,17,3)
        pop()
    e(0,23,24,14,'fff8ed')
    p('ee6185','a03863',1.5,-7,13,(-9,8,9,8,7,13),(2,21,-1,21,-7,13))
    shine(-3,12,2)
    surprise=ease(t,14.08,14.41)-ease(t,15.01,15.37)
    push(0,26,0,(1-.26*sing)*(1-.45*surprise),.26+.8*sing+.76*surprise)
    p('58152f','be1e58',2,-14,-1,(-9,-5,8,-5,14,-1),(11,19,-10,19,-14,-1))
    p('ffffff',None,0,-11,-1,(-6,-3,6,-3,11,-1),(7,3,-6,3,-11,-1))
    e(0,8,7.3,3.5,'ff7093')
    pop()
    # Sculpted side part, curls and a sapphire comb.
    p(HAIR,INK,2.6,-64,8,(-78,-55,-12,-82,24,-55),
      (57,-67,71,-32,62,6),(51,-9,39,-32,21,-35),
      (7,-12,-31,-19,-54,-8),(-52,-17,-46,-23,-42,-26),(-56,-21,-62,-1,-64,8))
    for i in (0,1):
        line('b75876',2.3,-48+13*i,-31,( -25,-56+13*i,-6,-52+12*i,8,-48+9*i))
    for i in range(5):
        x=31+i*5
        e(x,-46+(i-2)*2,3.3,3.3,MILK,'c38128',1)
    star(38,-50,13,BRASS,.15)
    e(38,-50,5,5,JADE,'fff8ed',1)
    spark(39,-53,4+4*sin(6*t))
    if party:glasses(0,0,1,0,.5+.5*sin(13*t))
    pop()

def singer(t,x,y,z,party=False,beat=0):
    groove=sin(beat*pi if party else t*6.8)
    pulse=abs(groove)
    sway=sin(beat*pi if party else t*3.4)
    high=ease(t,6.9,8.1)-ease(t,9.45,10.25)
    sx=(11 if party else 6)*sway
    sy=-150+4*groove-high*8
    jump=party*pulse**2*22
    shadow(x,y,105*z,14*z,.88)
    push(x,y-jump,0,z,z)
    # Long curls follow the face and fall behind the dress.
    for j in (-1,1):
        push(sx+j*44,sy-54,.12*sin(4*t+j),j,1)
        p(HAIR,INK,3,-27,-37,(39,-63,15,-3,38,26),(70,50,18,80,51,94),
          (27,127,-13,99,-18,41))
        line('a74a6c',2.7,24,12,(59,50,20,78,36,91))
        pop()
    push(0,0,0,1,1+groove*.015)
    p(SATIN,INK,2.9,-28,-112,(-22,-64,-72,-30,-87,-11),
       (-59,12,52,9,86,-9),(63,-28,28,-65,26,-112))
    for i in range(-3,4):
        q=i*19
        line('ffa1b4' if i%2 else 'b30956',2.5,q,-9,(q*.62,-39,q*.44,-66,q*.35,-92))
        rosette(q,-14+abs(i)*1.5,.53,BRASS,SATIN)
        spark(q,-34+sin(i*7)*10,3+3*sin(6*t+i))
    line(GOLD,2.4,-79,-10,(-33,6,38,5,79,-9))
    pop()
    raise_arm=.35+.35*sin(3.4*t)+.43*high if not party else .5+.46*groove
    u,v=sx+78+20*sin(t*3),sy+48-115*raise_arm
    if party:
        u,v=sx+88+7*groove,sy-19-64*groove
    mx,my=sx-41+7*groove,sy+13-5*high
    if party:mx,my=sx-91,sy-24+56*groove
    catch=ease(t,14.02,14.44)-ease(t,15.5,16)
    u+=(sx+61-u)*catch
    v+=(sy+25-v)*catch
    mx+=(sx-61-mx)*catch
    my+=(sy+25-my)*catch
    for j,tx,ty in [(-1,mx,my),(1,u,v)]:
        ax,ay=sx+j*29,sy+10
        elbow=(sx+60*j,sy+40+(ty-sy-32)*.48)
        if party:sleeve(ax,ay,elbow,tx,ty)
        else:
            for col,w in [(INK,21),(MILK,16)]:line(col,w,ax,ay,elbow,(tx,ty))
            e(ax,ay,17,16,SATIN,INK,2)
    push(sx,sy)
    p(SATIN,INK,2.3,-27,-6,(-48,9,-31,32,-30,58),(27,58),(43,26,35,4,26,-8))
    if party:coat(.29)
    else:
        for i in range(-4,5):
            e(i*6,12+13*cos(i*.37),3.8,3.8,MILK,'c57152',1)
        e(0,32,6,9,JADE,GOLD,2)
        line(GOLD,5,-28,55,(0,60),(28,55))
    push(0,-47)
    face(t,.74 if party else vowel(t),.108*sin(3.4*t+.46)-.19*high,party)
    pop();pop()
    if not party and t<14:
        push(mx,my,.49+.08*groove)
        panel(-6,-21,12,50,5,NAVY,INK,1.8)
        panel(-6,16,12,5,2,GOLD)
        e(0,-25,12,14,BLACK,GOLD,2.2)
        for i in (-1,0,1):
            for k in (-1,0,1):e(i*5,-25+5*k,1.5,1.5,'afadd0')
        pop()
    if catch>0:
        push(sx+136*(1-catch),sy+21-164*(1-catch)+13*leap(t,14.45,.3,1),1.54*(1-catch),.90,.90)
        loose(.46,t*8)
        pop()
    for tx,ty in [(mx,my),(u,v)]:
        m.paw(tx,ty,12,MILK)
        if not party: e(tx-6,ty+8,5,4,JADE,GOLD,1.4)
    pop()
