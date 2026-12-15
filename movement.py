"""World-space paths with finite acceleration, foot phase and camera following."""
from dataclasses import dataclass
from math import hypot,pi,cos,sin
from motion import leap,track

@dataclass(frozen=True)
class Move:
    start:float
    end:float
    x:float
    y:float
    ramp:float=.18
    def __post_init__(self):
        if self.end<=self.start or not 0<self.ramp<=.5:
            raise ValueError('Invalid duration or ramp')
    def fraction(self,t):
        u=max(0,min(1,(t-self.start)/(self.end-self.start)))
        r=self.ramp
        if u<r:return u*u/(2*r*(1-r))
        if u>1-r:return 1-(1-u)**2/(2*r*(1-r))
        return (u-r/2)/(1-r)

class Path:
    def __init__(self,x,y,*moves):
        if any(a.end>b.start for a,b in zip(moves,moves[1:])):
            raise ValueError('Overlapping moves')
        self.origin=x,y
        self.moves=moves
    def sample(self,t):
        x,y=self.origin
        distance=0
        for m in self.moves:
            f=m.fraction(t)
            distance+=hypot(m.x-x,m.y-y)*f
            x,y=x+(m.x-x)*f,y+(m.y-y)*f
            if f<1:break
        return x,y,distance
    def pose(self,t,stride):
        x,y,d=self.sample(t)
        speed=(self.sample(t+.01)[2]-self.sample(t-.01)[2])*50
        return x,y,d/stride,speed

def follow(a,b,width=360,margin=85):
    """Fit both actors while keeping the horizon in frame."""
    scale=min(1,width/(abs(a-b)+2*margin))
    return (a+b)/2-width/(2*scale),scale

def pivot(t,start,duration,initial):
    u=min(1,max(0,(t-start)/duration))
    return (-initial if u>=.5 else initial),1-.36*sin(pi*u),.26<=u<=.74
