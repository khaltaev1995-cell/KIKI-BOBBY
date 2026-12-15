"""Snow along the Seine. Layers are cached independently of the camera."""
from office.studio import *
from shorts.stage import start as portrait
from math import floor

ICE='dbfaff'
RASP='f02563'
PEACOCK='0486c2'
SNOW='ffffff'
COLORS.update({
    ICE:('ffffff','f8feff','daefff','abbcfb','9386cf'),
    RASP:('ffbb94','ff4e67','ed1e52','a40948','da1765'),
    PEACOCK:('72fcff','1bd1e6','126ad4','32308d','5e6bed')})

def tower(x,y,z,night):
    push(x,y,0,z,z)
    dark='512953' if night else '504578'
    iron='ff943b' if night else 'ae6380'
    gold='ffed8e' if night else 'ffc693'
    if night:glow(0,-152,160,'ff9343',.41)
    line(dark,3,0,-243,(0,-283))
    line(gold,1,0,-240,(0,-282))
    e(0,-280,2.4,2.4,'fff4ae')
    glow(0,-279,12,'fff579',.95)
    # Outer and inner coordinates along each leg, including taper above deck two.
    stages=[(0,66,43),(-23,52,32),(-48,40,22),(-65,34,17),(-88,26,12),(-108,20,8),
            (-131,16,6),(-160,12,4),(-193,8,2),(-223,6,1),(-249,5,0)]
    for side in (-1,1):
        push(0,0,0,side,1)
        for (a,u,v),(b,r,s) in zip(stages,stages[1:]):
            p(iron,dark,1.3,u,a,(r,b),(s,b),(v,a))
            for i in range(2):
                j=i*.5
                k=j+.5
                def pt(h,m,n):return m+(n-m)*h
                for start,end in ((u,s),(v,r)):
                    x1,x2=(u,r) if start==u else (v,s)
                    x3,x4=(v,s) if start==u else (u,r)
                    line(dark,.94,pt(j,x1,x2),pt(j,a,b),(pt(k,x3,x4),pt(k,a,b)))
                e(pt(j,u,r)-1,pt(j,a,b),1.2,1.15,gold)
            line(gold,1,u-1,a,(r-1,b))
        p(iron,dark,1.6,48,-6,(44,-35,24,-41,0,-41),(0,-52),(37,-52))
        for i in range(7):line(dark,.85,5*i,-50,(5*i,-41+((i/6)**3)*10))
        pop()
    for h,w in [(-51,88),(-108,48),(-248,17)]:
        panel(-w*.5,h-4,w,8,1.5,dark)
        line(gold,2,-w*.5,h-2,(w*.5,h-2))
        line(SNOW,1.6,-w*.5,h-5,(w*.5,h-5))
        for j in range(int(w/5)):
            e(-w*.5+3+j*5,h+1.2,1,1,'ffdf69')
    box(-5,-259,10,7,dark)
    e(0,-259,5,2,gold)
    pop()

def maison(x,y,z,k):
    push(x,y,0,z,z)
    wall=['ffc299','ffdcac','f6a28f','ffc39a','ffebc8'][k%5]
    rect(-35,-99,70,99,wall,'cf7896',side=True)
    box(-33,-99,6,99,wall)
    box(20,-138,10,29,'a65476')
    panel(18,-141,14,5,1,SNOW)
    p('564778','372c67',1,-40,-98,(-27,-129),(26,-129),(39,-98))
    line(SNOW,4,-28,-129,(26,-129))
    for j in (-1,0,1):
        u=21*j
        e(u,-112,6,9,wall)
        e(u,-112,3,6,'523e76')
        line(ICE,2,u-7,-117,(u,-123),(u+7,-117))
        for i in range(3):
            v=-92+i*26
            panel(u-6,v,12,19,3,'603461')
            rect(u-4.7,v+1.2,9.4,16,*(['ff964d','ffed8e'] if (k+i*3+j)%4 else ['6e70ae','aeccff']))
            line('83557a',.8,u,v,(u,v+17))
            line('83557a',.8,u-5,v+6,(u+5,v+6))
            line('422458',1,u-8,v+12,(u+8,v+12))
            for r in (-6,0,6):line('422458',.8,u+r,v+12,(u+r,v+19))
            line(SNOW,2,u-8,v+19,(u+8,v+19))
    panel(-33,-17,66,17,2,'524067')
    for i in range(7):box(i*9-31,-14,7,13,'ffcd67')
    for i in range(12):panel(-36+i*6,-23,6,9,2,RASP if i%2 else W)
    line(SNOW,3,-36,-23,(35,-23))
    pop()

def lamp(x,y,z):
    push(x,y,0,z,z)
    shadow(0,0,29,6,.29)
    line('392c61',7,0,-7,(0,-145))
    line('8f80be',1,-1,-15,(-1,-137))
    for h,w in [(-12,11),(-24,7),(-100,5),(-128,9)]:
        panel(-w,h,2*w,6,2,NAVY,INK,1)
        line('e58a4b',1,-w,h,(w,h))
    p('ffde76',INK,2,-10,-127,(-16,-157),(16,-157),(10,-127))
    line('603660',2,0,-126,(0,-157))
    p(NAVY,INK,2,-19,-157,(0,-175),(19,-157))
    line('fffaff',5,-17,-160,(0,-174),(17,-160))
    glow(0,-143,49,'ffaf35',.68)
    glow(0,-143,22,'fffca8',.83)
    e(0,-143,4,8,'fffce1')
    pop()

def fir(x,y,z):
    push(x,y,0,z,z)
    shadow(0,0,54,9,.3)
    box(-4,-40,8,41,'634066')
    for j in range(4):
        v=-11-28*j
        w=54-j*8
        p('116486','384c86',1.2,-w,v,(0,v-72),(w,v),(w*.52,v+8,0,v+10,-w,v))
        p(ICE,None,0,-w,v-3,(-w*.4,v-29,-10,v-50,0,v-74),(17,v-38,w*.63,v-28,w,v-3),
          (.68*w,v-8,.47*w,v+2,.25*w,v-12),(-.04*w,v-2,-.27*w,v-2,-.33*w,v-12),(-.64*w,v+2,-.79*w,v-10,-w,v-3))
        for i in range(4):
            a=(i-1.5)*w*.45
            glow(a,v+1,11,'ffd042',.67)
            e(a,v,2.3,2.3,['fff6a3','ff5183','6cffff'][int(i+j)%3])
    pop()

@lru_cache(maxsize=4)
def layer(kind,res):
    old=m.c
    s=C.ImageSurface(C.FORMAT_RGB24,620*res,640*res)
    c=m.c=C.Context(s)
    c.scale(res,res);c.set_line_cap(1);c.set_line_join(1)
    night=kind==1
    if night:
        rect(0,0,620,370,'24277a','6446c5','ff64a1','ffb56a')
        glow(372,89,72,'ffcd91',.6)
        e(372,89,24,24,'fffbd8')
        for i in range(105):e(139*i%620,(71*i+int(18*sin(i*7)))%231,.48+.38*abs(sin(i)),.84,'fffbc5')
    else:
        rect(0,0,620,380,'177cf0','51dbff','ffd1b5','fff3ae')
        glow(373,173,117,'fff49c',.89)
        e(373,173,31,31,'ffffdc')
        for i in range(9):
            x=68*i+11;y=82+55*sin(13*i+1)
            for dx,dy,r in [(-19,0,21),(2,-4,27),(24,0,18),(7,4,47)]:e(x+dx,y+dy,r,r*.31,'fff2e6')
    for i in range(19):
        x=i*36
        h=27+33*abs(sin(i*7))
        box(x,311-h,35,h,'9778b9' if night else 'aba1c8')
        e(x+15,311-h,14,11,'8965a5' if night else '989aca')
    for i in range(13):
        maison(i*50,320,.66+.135*sin(i*2.89),i)
    mist=C.LinearGradient(0,193,0,317)
    mist.add_color_stop_rgba(0,1,.76,.81,0);mist.add_color_stop_rgba(1,1,.79,.89,.28)
    c.set_source(mist);c.rectangle(0,190,620,127);c.fill()
    tower(310,317,1,night)
    # Lighted stone bridge and reflections under the arches.
    rect(0,317,620,136,*(['573aa7','cc74c0','4746b8'] if night else ['3789e1','8ceaff','418bd7']))
    for i in range(290):
        x=193*i%620;y=320+71*abs(sin(2.13*i))
        e(x,y,6+4*sin(i*2),.7,(['ffa084','f8d188','baa3f9'] if night else ['fff4d8','d3faff','4aaffb'])[i%3])
    for x in range(-20,685,110):
        p('a5618c','613663',1,x,306,(x+110,306),(x+110,351),(x+101,351),(x+98,310,x+10,310,x+8,351),(x,351))
        line('ffca99',2,x+7,347,(x+12,309,x+99,309,x+103,347))
        for j in range(11):line('6f4675',1.2,x+10*j,301,(x+10*j,308))
        lamp(x,308,.24)
        glow(x+55,325,26,'ffe060',.46)
    line('593677',3,0,300,(620,300))
    line(ICE,2,0,298,(620,298))
    for x,z in [(60,1.59),(165,1.28),(452,1.23),(550,1.64)]:
        maison(x,340,z,int(x/11))
    if not night:
        fir(219,392,.8);fir(409,390,.89)
    rect(0,395,620,245,*(['b2caff','fef7ff','c2daff','7d82df'] if night else ['ffffff','c6ebff','ffffff','88c4ff']))
    for i in range(24):
        x=i*31
        e(x,404,56,8+13*abs(sin(i)),ICE)
    for i in range(101):
        e(113*i%620,414+53*i%229,12+7*cos(i),1+.37*sin(i),'d4e1ff' if night else 'ccedff')
    m.c=old
    return s

def rails(x):
    for i in range(14):
        u=34*i-35-x%34
        line('523a71',3,u,395,(u,351))
        line('8a6c97',1,u+1,395,(u+1,351))
        line('544371',2,u,372,(u+16,345,u+32,377,u+15,377),(u+10,377,u+6,369,u+14,368))
    for y in (352,390):
        line('42315d',5,0,y,(360,y));line(SNOW,4,0,y-3,(360,y-3))

def sky(kind,t,res,d=0):
    shift=130+(86*sin(.00077*d-1.1) if kind else 6*sin(t*.57))
    push(0,0,0,1/res,1/res)
    m.c.set_source_surface(layer(kind,res),-shift*res,0)
    m.c.paint();pop()
    if kind:
        for j in range(7):
            h=(j*.155+.09*t)%1
            spark(310-shift+(1 if j%2 else -1)*(3+42*h*h*h),69+h*235,2+3*sin(h*pi))
    rails(d*.6)
    for i in range(3):
        x=32+310*i-(d*.6)%620
        if -40<x<400:lamp(x,410,1 if not kind else .85)
        if kind and -90<x+85<445:fir(x+85,408,.79)
    for i in range(10):
        u=i*60-62-d%60
        e(u,404,46,10+2*sin(i*3.14),ICE)
    for i in range(39):
        x=(i*131-d*.94)%430-33
        y=421+(i*77)%223
        e(x,y,5+5*abs(sin(4*i)),1,'a6b6ee' if kind else '95ceee')

def snowfall(t,d,near=False):
    c=m.c
    for j in range(2 if near else 3):
        c.new_path()
        for i in range(11 if near else 35):
            a=13*j+2*i+4*near
            r=(2.3+1.3*cos(a)) if near else (1.05+.72*sin(a))
            y=(i*151+67*j+t*(29+18*j+7*cos(a)+near*49))%685-23
            x=(i*103+j*61+t*(9+4*j)+16*sin(1.41*t+i*12+j)-d*(1.23 if near else .22+.05*j))%396-18
            c.new_sub_path();c.arc(x,y,r,0,2*pi)
        alpha('ffffff',(.46 if j else .65) if near else .68+.11*j)
        c.fill()

def view(story,t,w,focus,d):
    surface=portrait(t,w)
    m.painter=paint
    x,y,z=focus
    z*=1+.012*(1+sin(t*2.78))
    x=min(360-180/z,max(180/z,x))
    y=min(640-320/z,max(320/z,y))
    push(180,320,0,z,z);m.c.translate(-x,-y)
    sky(int(story['paris']=='sled'),t,3 if w>600 else 2,d)
    snowfall(t,d)
    return surface

def finish(t,d):
    pop()
    snowfall(t,d,True)
    g=C.RadialGradient(180,310,184,180,314,370)
    g.add_color_stop_rgba(0,.16,.05,.33,0)
    g.add_color_stop_rgba(1,.16,.05,.33,.24)
    m.c.set_source(g);m.c.paint()

