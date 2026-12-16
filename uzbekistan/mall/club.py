"""Lighting rig, mirrored sphere, moving beams and a perspective tile floor."""
from .dancer import *

NEON=('40faff','f95bff','8652ff','ff3d8e','00e7bd','558cff')
def mirror(x,y,r,t):
    line('121337',4,x,0,(x,y))
    line('a2fbff',1,x-1,0,(x-1,y))
    glow(x,y,r*2.2,'ff8cf7',.69)
    e(x,y,r,r,'1f274c','a9e2ff',2)
    push(x,y)
    m.c.arc(0,0,r,0,2*pi);m.c.clip()
    def point(theta,phi):
        return r*cos(phi)*sin(theta), r*sin(phi)
    for row in range(12):
        v=-pi/2+pi*row/12
        for col in range(18):
            u=(col+(t*2.8)%1)*pi/17-pi/2
            if u>=pi/2:continue
            d=min(u+.166,pi/2)
            lum=sin(u*3+v*2+t*2)+cos(v*8-u*5+t*3)
            c=NEON[(row*23+col+int(t*2.8))%6] if lum>-.45 else '524ca5'
            if lum>1.02:c='e3ffff'
            p(c,None,0,*point(u,v),point(d,v),point(d,v+.232),point(u,v+.232))
    pop()
    for j in range(4):
        a=t*1.8+j*2.36
        spark(x+r*.86*cos(a),y+r*.82*sin(a),4+7*abs(sin(a*1.7)))

def club(t,beat):
    phase=pi*beat
    pulse=(1+cos(2*phase))/2
    slab(0,0,360,641,'150939',.85)
    for i in range(10):
        u=i*40
        line('8758bb',1.4,u,177,(u,411))
    for y in (183,254,340,403):
        line('5538d6',5,0,y,(360,y))
        line('ff63e9' if y%2 else '48eaff',1.2,0,y,(360,y))
    for i in range(7):
        x=16+i*55
        h=18+22*sin(6*t+i*.91)**2
        for j in range(6):
            col=NEON[(i+j)%6]
            panel(x+j*7,391-h*(.62+.38*cos(beat+j)),4,h*(.62+.38*cos(beat+j)),1,col)
    rect(0,403,360,240,'3e1461','0a1052','1a093a')
    for i in range(8):
        y=406+i*12+2.52*i*i
        b=406+(i+1)*12+2.52*(i+1)**2
        def pos(j,h):
            return 180+(j+.5)*(25+(h-406)*.234)
        for j in range(-8,7):
            x0,x1,x2,x3=pos(j,y),pos(j+1,y),pos(j+1,b),pos(j,b)
            if x3<0 or x0>360:continue
            c=NEON[(i+abs(j+1))%6]
            m.c.move_to(x0+1,y+1);m.c.line_to(x1-1,y+1)
            m.c.line_to(x2-1,b-1);m.c.line_to(x3+1,b-1);m.c.close_path()
            alpha(c,.23+.39*(.5+.5*cos(phase-1.1*i-abs(j+1)*.66)))
            m.c.fill_preserve();alpha(c,.83);m.c.set_line_width(1.13);m.c.stroke()
    for i in range(6):
        x=12+67*i
        hue=NEON[(i+1)%6]
        y=39+16*(i%2)
        endx=x+(190 if i<3 else -190)+138*sin(1.63*t+i*5)
        width=48+22*cos(2*t+i)
        g=C.LinearGradient(x,y,endx,486)
        for u,a in [(0,.89),(.43,.241),(1,.035)]:
            g.add_color_stop_rgba(u,*rgb3(hue),a)
        m.c.move_to(x-5,y);m.c.line_to(x+5,y);m.c.line_to(endx+width,469)
        m.c.line_to(endx-width,469);m.c.close_path();m.c.set_source(g);m.c.fill()
        glow(x,y,33,hue,.9)
        e(x,y,8,5,'ffffff')
        glow(endx,466,80,hue,.41)
    for j in (-1,1):
        for i in range(3):
            x=180+j*(178-16*i)
            y=211+61*i
            glow(x,y,40,NEON[(i+j)%6],.56)
            e(x,y,9,9,INK,'76cfff',1)
            e(x,y,5+2*pulse,5+2*pulse,NEON[(i+j)%6])
    glow(180,303,148,'b933f9',.51)
    mirror(180,55+3*sin(t*4),40,t)

def confetti(t,beat):
    for i in range(61):
        x=(67*i+24*sin(3*t+i))%391-15
        y=(i*37+t*(53+i%7*11))%706-28
        if 84<x<273 and 208<y<583:continue
        if i%6==0:spark(x,y,3+4*abs(sin(beat+i)))
        else:
            push(x,y,i+4*t)
            box(-1,-3,2.9,2+4*abs(cos(i+t*8)),NEON[i%6])
            pop()

def darkness(t):
    rect(0,0,360,645,'080720','0f0c21','05051a')
    for i,(x,y,z) in enumerate([(180,312,1.3),(58,464,.89),(295,446,1),
        (47,271,.46),(321,254,.46),(69,110,.4),(224,112,.32),(290,108,.4),(28,364,.54),(326,365,.53)]):
        dy=.15+.85*(1-leap(t,8.02+i*.041,.24,1))
        push(x,y,.1*cos(t*12+i),z,z)
        for j in (-1,1):
            e(j*17,0,14,16*dy,'fff0a4' if not i else 'eefaff')
            e(j*17+5*sin(13*t+i),1,8,10*dy,INKCAT)
            e(j*17+4*sin(13*t+i),-3*dy,2.4,2*dy,'ffffff')
        pop()

