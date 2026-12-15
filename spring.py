"""Five-second walk, sprint and impact study."""
import sys
from math import sin,cos,pi
import characters as m
from characters import C
from rig import wall,rebound,squash
from motion import track,settle

def draw(t, sunset=False, director=None):
    import art
    m.painter=art.paint if sunset else None
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=C.Context(s)
    m.t=t
    c.scale(3,3)
    c.set_line_join(1)
    c.set_line_cap(1)
    speed=track(t,(.55,0),(1.12,1))
    clock=t+.32*max(0,t-.65)**2
    x,dt=wall(t,0,255,612,.68,280)
    scroll=min(507,78*t+177*max(0,t-.72)+22.44*min(1,t))
    if director:
        scroll=director(c,t,scroll)
    pole=744-scroll
    if sunset:
        art.scene(scroll)
        art.shadow(pole+15,502,109,18,.81)
    else:
        g=C.LinearGradient(0,0,0,480)
        g.add_color_stop_rgb(0,.16,.52,.76)
        g.add_color_stop_rgb(1,1,.94,.68)
        c.set_source(g);c.paint()
        m.e(85,136,53,53,'ffebae')
        for i in range(9):
            a=i*110-scroll*.3
            m.e(a,401,105,141+44*cos(i*4),'67c29e')
            m.e(a-14,411,85,125+44*cos(i*4),'419d88')
        m.box(0,453,360,190,'ffd895')
        for i in range(16):
            a=i*72-scroll
            m.box(a,385,69,70,'f5b96f')
            m.box(a+3,385,5,70,'ffda91')
            m.e(a+20,403,4,4,'be7643')
            m.e(a+29,540+30*sin(i),19,4,'eba866')
        m.box(0,372,360,17,'ae6349')
        m.box(0,372,360,6,'ffd7a1')
        m.e(pole,499,69,12,'dc995d')
    wobble=settle(dt,0,18,4)
    m.push(pole,500,.16*wobble)
    m.box(-16,-229,32,228,'583851')
    for j in range(6):
        m.e(0,-15-j*12,30,10,'9cc6cd',m.K,3,-.17)
    m.box(-39,-242,78,157,'ed4954')
    for y in (-242,-85):m.e(0,y,39,15,'fc7070',m.K,3)
    for j in [-1,1]:m.line(m.K,3,j*39,-242,(j*39,-85))
    m.line('ff9984',7,-27,-221,(-27,-106))
    for y in (-203,-146):m.box(-38,y,38*2,13,'fff3ce')
    m.push(0,-287-rebound(dt,45),0,.72,.72)
    if sunset:art.shadow(0,46,57,9,.7)
    m.cat(0,0,-1,0,0,0,0,blink=bool(director and .29<t<.39),look=(.8,.8),mood='smug' if dt<0 else 'amazed' if dt<.65 else 'laughing')
    m.pop();m.pop()
    # Stop the tracking camera as the bumper enters the frame.
    dogx=105+32*min(1,t/.72) if scroll<507 else 137+x-612
    lift=rebound(dt,89) if dt>=0 else abs(sin(clock*9))*9
    w,h=squash(dt)
    if dt<0:w,h=1+.09*speed,1-.06*speed
    if sunset:
        art.shadow(dogx+26,504,105+lift*.12,15,.68-lift*.004)
        art.shadow(dogx,501,61,7,.87*max(0,1-lift/25))
    else:
        m.e(dogx,501,65-lift*.21,9,'da975b')
    m.push(dogx,502-lift,0,.69*w,.69*h)
    roll=track(dt,(0,0),(.63,-2*pi))
    m.push(0,-88,roll)
    mood='curious' if t<.7 else 'determined' if dt<-.15 else 'terrified' if dt<0 else 'bracing' if dt<.4 else 'stunned'
    m.dog(0,-90,1,speed if dt<0 else 0,0,0,phase=clock*1.55 if dt<0 else None,
          ear=wobble*.84,mood=mood,look=(.85 if dt<.65 else sin(12*t),-.65))
    m.pop();m.pop()
    if dt>.6:
        for j in range(3):
            a=7*t+j*2*pi/3
            m.push(dogx+55*cos(a),270+11*sin(a),a)
            pts=[((16 if i%2==0 else 7)*cos(i*pi/5),(16 if i%2==0 else 7)*sin(i*pi/5)) for i in range(10)]
            m.p('ffe143','a45229',2,*pts[0],*pts[1:])
            m.pop()
    m.painter=None
    return s

if __name__=='__main__':
    from director import spring_cut
    for i in range(120):
        surface=draw(i/24,"--sunset" in sys.argv,spring_cut if "--cut" in sys.argv else None)
        sys.stdout.buffer.write(surface.get_data())
