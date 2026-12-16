"""Gold filigree, velvet, tile work, moving spotlights and concert audience."""
from .soloist import *
from .crowd import shopper

def arch(x,y,z):
    push(x,y,0,z,z)
    for w,c in [(28,'431744'),(24,BRASS),(18,'11547c'),(11,'00aabb'),(7,'153972')]:
        line(c,w,-135,350,(-135,144),(-135,64,-42,62,0,0),
             (42,62,135,64,135,144),(135,350))
    for j in (-1,1):
        for i in range(10):
            rosette(j*135,148+21*i,.74,'ffc158','ce3764')
        for u,v in [(128,110),(115,88),(96,72),(76,58),(56,46),(35,32),(17,18)]:
            rosette(j*u,v,.71,'fff2a1','e5487a')
    pop()

def velvet(x,y,w,h):
    for i in range(13):
        rect(x+w*i/13,y,w/13+.7,h,'3d0b38','9c164b','ed3854','891343','36072e',side=True)

@lru_cache(4)
def backdrop(front,res):
    def base():
        rect(0,0,360,640,'100a32','371262','ab3476','ff9246')
        if front:
            glow(179,231,241,'ee307c',.67)
            arch(180,43,1.05)
            for i in range(88):
                u=50+i*87%260;v=65+i*71%322
                e(u,v,1+i%2,1+i%2,'ffc078')
            for j in (-1,1):
                push(180,0,0,j,1)
                p(SATIN,'700c43',3,189,-6,(189,375),(150,345,168,247,167,206),
                  (122,158,105,39,65,-6))
                for i in range(3):
                    line('ff8661',2,94+i*32,0,(123+i*19,105,141+i*12,126,171+i*3,185))
                line(GOLD,10,161,186,(185,178))
                for i in range(4):
                    x=57+23*i
                    y=124+26*i
                    line('f3a465',1.5,x,0,(x,y))
                    star(x,y,9+3*(i%2),BRASS)
                pop()
            rect(0,368,360,273,'351044','6f265e','231344','120b32')
            for i in range(3):
                y=458-17*i
                e(180,y,233-i*24,41-i*2,NAVY,BRASS,4)
                for j in range(-10,11):
                    e(180+(226-24*i)*sin(j*.129),y+(39-i*2)*cos(j*.129),3,3,'ffe499')
            e(180,412,184,37,PLUM,GOLD,3)
            e(180,410,154,28,'7c1d60','ffba86',2)
        else:
            velvet(0,0,360,250)
            for y in (61,161):
                for i in range(5):
                    x=i*80
                    line('ffc47e',2,x,y-72,(x+7,y-36,x+69,y-36,x+80,y-72))
                panel(-10,y,380,45,5,PLUM,BRASS,3)
                for i in range(15):
                    rosette(12+i*24,y+21,.81,BRASS,SATIN)
                line('ffe584',4,0,y+3,(360,y+3))
                line('ffb54f',4,0,y+39,(360,y+39))
            rect(0,207,360,438,'501240','ae245d','300f40','230b33')
    return cache_layer(res,360,base)

def light(t,front,res):
    paste(backdrop(front,res),res)
    for i in range(4):
        x=24+i*104
        u=180+145*cos(t*1.8+i*1.86)
        hue=('ffd76e','f7adff','58f9ff','ffd885')[i]
        g=C.LinearGradient(x,30,u,451)
        for k,a in [(0,.85),(.46,.18),(1,.02)]:g.add_color_stop_rgba(k,*rgb3(hue),a)
        m.c.move_to(x-5,0);m.c.line_to(x+5,0);m.c.line_to(u+74,449)
        m.c.line_to(u-74,449);m.c.close_path();m.c.set_source(g);m.c.fill()
        glow(x,0,36,hue,.85)
        if front:glow(u,418,68,hue,.51)
    for i in range(27):
        x=(i*123.56+16*cos(t*2+i))%360
        y=(i*89-23*t)%412
        spark(x,y,3.4+3.2*sin(t*4+i),'fff6cb')
    if not front:
        for i in range(6):
            shopper(i,30+i*60,208,.91,t,t/.462,True,True)
        for i in range(6):
            shopper((i+3)%6,16+i*66,319,1.19,t,t/.462,True,True)
        slab(0,0,360,640,'280d47',.31)
        for j in (-1,1):
            for i in range(2):
                x=180+j*(119+i*55)
                panel(x-48,311+47*i,96,159,35,PLUM,'581336',3)
                shopper(i+2*(j+1),x,451+51*i,1.39+.14*i,t,t/.462,.7,True)
        panel(79,276,202,226,49,'791738',GOLD,3)
        panel(87,287,186,206,42,PLUM,'990e4a',3)
        panel(78,461,204,48,20,SATIN,INK,3)
        glow(180,320,209,'ffbe53',.47)
        for i in range(5):panel(i*93-48,571+14*sin(i),101,155,37,PLUM,'590d39',3)

def concert_view(t,res):
    light(t,True,res)
    z=1.01+.08*ease(t,6,9)
    singer(t,180+10*sin(t*1.76),411,z)
    for i in range(12):
        x=i*32
        h=465+6*sin(t*6+i)
        glow(x,h,14,'ff994b',.8)
        e(x,h,4,2.4,'fffbc8')
    for i in range(8):
        x=i*53
        y=531+6*sin(t*7+i)
        e(x,y,33,29,'351333')
        for j in (-1,1):e(x+17*j,y-17,12,15,'351333')
        if i%3:
            push(x,y,.32*sin(t*6+i))
            line('351333',12,17,23,(24,-36))
            line('fff6ac' if i%2 else '50ffed',6,24,-42,(24,-79))
            glow(24,-62,24,'fff59e',.7)
            pop()
    for j in (-1,1):
        x=180+143*j
        e(x,624,79,93,'2d123b')
        e(x,558,62,52,NAVY,INKCAT,3)
        for a in (-1,1):e(x+a*43,518,21,26,NAVY,INKCAT,3)
    if t>14:return
    push(180,548,.054*sin(6.81*t),1.12,1.12)
    for j in (-1,1):
        dy=21+18*sin(6.8*t+j)
        sleeve(j*32,29,(j*57,27),j*78,-dy)
        mitt(j*78,-dy,15)
    coat()
    back_head(t,.1*sin(3.4*t))
    pop()
