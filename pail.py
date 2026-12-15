"""Three beach pails. The contents follow the same perspective arcs as the shells."""
from math import sin, cos, pi
import art
import characters as m
from characters import e, p, line, K, push, pop
from motion import track

SLOTS = (69,180,291)
COLORS = {
    'mint': ('aaffc0','18d698','009577','006876'),
    'red': ('ff9c67','ff3e47','ec1644','a60c4a'),
    'blue': ('94eeff','159ffa','3466e8','312388')
}
for name, shades in COLORS.items():
    art.PALETTE[name] = shades


def positions(t, swaps):
    order = list(COLORS)
    for a,b,i,j in swaps:
        if t >= b:
            order[i],order[j] = order[j],order[i]
            continue
        result = []
        for slot, name in enumerate(order):
            f = track(t,(a,0),(b,1))
            z = (1 if slot==i else -1 if slot==j else 0)
            depth = z*sin(pi*f)
            x = SLOTS[slot]+z*(SLOTS[j]-SLOTS[i])*f
            result.append((name,x,476+52*depth,1+.095*depth,-.14*depth))
        return sorted(result,key=lambda value:value[2])
    return [(name,x,476,1,0) for name,x in zip(order,SLOTS)]


def star(x,y,r,fill,edge=None):
    pts = [(x+sin(i*pi/5)*r*w,y-cos(i*pi/5)*r*w)
           for i,w in enumerate([1,.53]*5)]
    p(fill,edge,1.7,*pts[0],*pts[1:])


def pail(name,x,y,z=1,angle=0,h=1):
    light,_,dark,deep = COLORS[name]
    push(x,y,angle,z/h**.45,z*h)
    p(name,K,2.4,-45,-8,(-34,-77),(-33,-85,33,-85,34,-77),
      (45,-8),(24,-2,-24,-2,-45,-8))
    e(0,-77,34,5,light,K,2)
    e(0,-77,28,2.6,dark)
    line(light,4,-28,-68,(-31,-46))
    line(light,3,-32,-40,(-32.6,-36))
    line(deep,3,35,-22,(31,-51))
    for color,w in [(K,6),('fff6cd',3.2)]:
        line(color,w,-39,-23,(-69,-88,69,-88,39,-23))
    for j in (-1,1):
        e(j*39,-23,5,5,'ffcf38',K,1.6)
        e(j*39-1,-24,2,2,'fff7b0')
    p(name,K,2.6,-47,-13,(-26,-8,26,-8,47,-13),(51,-13,51,-2,47,-2),
      (26,3,-26,3,-47,-2),(-51,-2,-51,-13,-47,-13))
    line(light,2.1,-43,-9,(-30,-7,-11,-7,8,-7))
    if name=='red':
        star(0,-36,19,'ffcf38',deep)
        line('fffecc',2,-10,-39,(-4,-40),(0,-48))
    elif name=='mint':
        for i in range(3):
            e((-9,8,0)[i],(-31,-42,-24)[i],(9,7,4)[i],(9,7,4)[i],'e1fff5',deep,1.4)
    else:
        p('fff4bd',deep,1.6,-16,-36,(0,-51),(16,-36),(0,-21))
        e(-3,-39,3,3,'ffffff')
    pop()


def sparkle(x,y,r):
    if r<.1:
        return
    push(x,y,0,r,r)
    p('fffef0','ffb914',.08,0,-1,(.1,-.21,.2,-.15,.8,0),
      (.2,.09,.11,.21,0,1),(-.11,.21,-.2,.09,-.8,0),(-.2,-.15,-.1,-.21,0,-1))
    pop()


def burst(x,y,age,n=9):
    if not 0<age<.47:
        return
    f=age/.47
    for i in range(n):
        a=pi*(.07+.86*i/(n-1))
        r=(33+55*f)*(1+.23*sin(13*i))
        sparkle(x+r*cos(a),y-r*sin(a)+28*f*f,(6+3*cos(i*7))*sin(pi*f)**.6)
