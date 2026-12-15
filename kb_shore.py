"""Jumeirah. Parallax uses world travel, independent of lens and actor layers."""
from math import sin, cos, pi
import art
import trip
import characters as m
from characters import C, e, p, line, box, push, pop
from pail import star

def shore(t,d):
    c = trip.c = m.c
    trip.t = t
    art.wash(0,300,'4397eb','6cdeff','ffeeb7')
    art.glow(282,87,103,'fff1a0',.91)
    e(282,87,32,32,'fff8c9')
    for i,(x,y,z) in enumerate([(37,87,.72),(132,119,.39),(321,166,.85),(119,37,.46)]):
        trip.cloud(x-25*sin(2*pi*d/1550)+4*sin(t*.43+i),y,z)
    # Sail hotel, distant causeway, teal facets and cantilevered helipad.
    push(173-48*sin(2*pi*d/1550),269,0,.86,.86)
    e(0,-1,92,6,'70b8bf')
    p('f8ffff','669ab3',1.7,-44,0,(1,-204),(52,-166,85,-66,45,0))
    p('4cb9cf',None,0,-37,-1,(1,-191),(43,-145,59,-54,36,0))
    p('268dbd',None,0,5,-182,(49,-119,44,-24,25,0),(14,0))
    for j in range(12):
        line('cefcff',2.8,-35+j*3,-8-j*14,(37-j*j*.21,-8-j*14))
    for j in (0,1,2):
        line('f2fcff',3,-37+j*13,-1,(2+j*6,-180+23*j))
    line('ffffff',5,-47,0,(2,-216))
    line('ffffff',5,-6,-154,(-34,-154))
    e(-34,-157,14,3,'3884aa','ffffff',1.7)
    line('efffff',4,35,-136,(62,-136))
    pop()
    art.wash(269,126,'128fc0','20d5d8','9df9d7')
    for i in range(44):
        x=(i*83-d*(405/1550)+5*sin(t*2.2+i))%405-22
        y=275+(i*23)%81
        e(x,y,5+i%9,1.1+.4*cos(t*3+i),'b0fff2')
    for y,col in [(362,'fcffff'),(370,'ffde90')]:
        trip.water(y,col,4)
    art.wash(380,260,'ffde90','ffcb82','f99962')
    for i in range(75):
        x=(i*79-d*(390/1550)*(3+i%2))%390-15
        y=384+(i*59)%254
        e(x,y,1+i%5,.95+i%2*.4,'efb769' if i%3 else 'fff1b7')
    for i in range(4):
        tx=i*372-15-d*.48
        if -138<tx<498:
            trip.palm(tx,361,.93+.18*(i%2))
    # Shells and starfish in the near foreground.
    for i in range(7):
        x=(i*153+94-d*(2142/1550))%1071-42
        push(x,576+27*sin(i*9),-.42+i,1,1)
        if i%2==0:
            star(0,0,21,'f77a59','dc6348')
            for j in range(5):
                e(9*sin(j*2*pi/5),-9*cos(j*2*pi/5),1.5,1.5,'ffca84')
        else:
            for j in range(-2,3):
                e(j*5,-7+1.3*j*j,5,11,'ffe5c8','ec9964',1.1,.39*j)
            e(0,3,8,3,'ffeedb')
        pop()
