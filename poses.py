import characters as m
from characters import C
s=C.ImageSurface(C.FORMAT_ARGB32,1500,930)
c=m.c=C.Context(s)
c.set_line_cap(1);c.set_line_join(1)
for i in range(3):
 m.t=[4,8,20][i]
 m.push(250+i*500,185,0,1.52,1.52)
 m.cat(0,0,1,0,0,i==1,0,blink=i==2)
 m.pop()
 m.push(250+i*500,545,0,1.68,1.68)
 m.dog(0,0,1,i==1,[0,-.27,.26][i],0,blink=i==2)
 m.pop()
s.write_to_png('Kiki-Bobby.png')
