"""Rear walk for the two entries, with the same coats, collar, scarf and doppi."""
from .sets import *

def enter(t,cat,x,y,z):
    phase=t*12.4+1.69*cat
    lift=abs(cos(phase))*4
    shadow(x,y,64*z,9*z,.6)
    push(x,y-lift,.037*sin(phase),z,z)
    fur=A if cat else G
    for j in (-1,1):
        dy=max(0,j*cos(phase))
        toe= -8-11*dy
        hoof=j*19+3*sin(phase)
        line(K,20,15*j,-29,(hoof,toe))
        line(fur,15,15*j,-29,(hoof,toe))
        e(hoof,toe,11,9,W,K,2)
        if dy>.38:e(hoof,toe,6,4,'ed8d94')
        e(j*29,-23-6*j*sin(phase),9,11,W,K,2)
    e(0,-33 if cat else -44,33,29 if cat else 40,fur,K,3)
    push(0,-17,.52*sin(phase-.65))
    if cat:
        for c,r in ((K,16),(A,11)):line(c,r,0,0,(-15,5,-54,3,-48,-23))
        e(-48,-23,6.7,7,L,K,2)
    else:
        for c,r in ((K,14),(G,10)):line(c,r,1,0,(23,3,43,-7,36,-24))
        e(36,-24,6,7,W,K,2)
    pop()
    if cat:
        p('fb3449',K,2,-34,-44,(35,-44),(0,-12))
        line('ff9496',2,-18,-33,(0,-19),(23,-35))
        push(0,-68,.03*sin(phase))
        for j in (-1,1):
            push(32*j,-24,j*.13,j,1)
            p(A,K,3,-27,-4,(20,-46,20,-46,19,17))
            pop()
        e(0,0,51,36,A,K,3)
        for i in (-1,0,1):
            x=i*14
            p(D,None,0,x-5,-31,(x,-12-3*abs(i)),(x+5,-31))
        push(0,4,0,-1,1)
        doppi(True)
        pop();pop()
    else:
        panel(-32,-57,64,13,6,TEAL,K,2)
        push(0,-89,.038*sin(phase))
        e(0,0,43,43,G,K,3)
        for j in (-1,1):
            e(j*40,-1,15,31,B,K,2.5,r=j*(.21+.17*sin(phase)))
        push(0,-1,0,-.51,.51)
        doppi(False)
        pop();pop()
    pop()
