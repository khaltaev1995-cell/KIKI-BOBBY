import characters as m, art
from coast import animal
from characters import C
s=C.ImageSurface(C.FORMAT_RGB24,1800,1100)
c=m.c=C.Context(s);c.set_line_cap(1);c.set_line_join(1);m.painter=art.paint
m.box(0,0,1800,1100,'fff1d8')
for i,kind in enumerate(('duck','gull','crab')):
    for j in (0,1):
        x=300+600*i;y=464+501*j
        m.t=.6+.75*j
        z=[4.1,3.45,3.34][i]
        art.shadow(x,y,246,39,.38)
        animal(kind,x,y,z,face=1 if i!=1 else -1,run=0,phase=.25,flap=j,
               mood=[['happy','laughing'],['smug','stunned'],['determined','laughing']][i][j],
               action=.65*j,gaze=.64,up=-.22,tilt=.09*(-1)**i)
s.write_to_png('Coast.png')
