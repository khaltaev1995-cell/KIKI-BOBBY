"""Character reference sheet rendered by the production rig."""
import characters as m
import art
from characters import C
s=C.ImageSurface(C.FORMAT_RGB24,1800,1100)
c=m.c=C.Context(s)
c.set_line_cap(1);c.set_line_join(1)
m.painter=art.paint
m.box(0,0,1800,1100,'f7ecd9')
for i,(k,b) in enumerate([('smug','curious'),('teasing','delighted'),('laughing','stunned')]):
    m.t=[1.3,2.5,4.1][i]
    x=338+i*578
    art.shadow(x,387,208,29,.3)
    m.push(x,278,0,2.35,2.35)
    m.cat(0,0,1,0,0,i==1,0,mood=k,look=(.65,.2))
    m.pop()
    art.shadow(x,1030,235,40,.34)
    m.push(x,688,0,1.94,1.94)
    m.dog(0,0,1,0,[-.12,.07,-.22][i],0,mood=b,look=(.35,-.47))
    m.pop()
s.write_to_png('Cast.png')
