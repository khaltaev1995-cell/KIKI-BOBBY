import kiki, art
from kiki import m,C
s=C.ImageSurface(C.FORMAT_RGB24,1800,1200)
c=m.c=C.Context(s);m.painter=art.paint
c.scale(3,3);c.set_line_cap(1);c.set_line_join(1)
m.box(0,0,600,400,'fff1df')
for i,(name,action,tilt,gaze) in enumerate([
    ('teasing','scheme',-.13,(.65,.3)),('smug',None,.13,(0,0)),
    ('amazed',None,-.12,(.2,-.7)),('worried',None,.22,(0,0)),
    ('happy',None,-.17,(.75,-.54)),('laughing','giggle',.15,(0,0))]):
    x=119+i%3*200;y=120+i//3*190
    m.t=.4+i*.67
    art.shadow(x,y+48,78,11,.44)
    kiki.cat(m.t,x,y,.99,name,action,tilt=tilt,gaze=gaze,tail=.9 if i in (0,1,5) else .32)
s.write_to_png('Kiki.png')
