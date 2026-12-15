"""Local coordinates, y down. One stride per phase cycle."""
from math import pi, cos, sin, hypot, sqrt
from motion import settle

# Six mouth shapes by five brow/eye poses.
FACES = {name:(row,col) for row,group in enumerate([
    'calm happy curious stunned sad focused',
    'proud delighted amazed thrilled relieved eager',
    'smug teasing suspicious alarmed jealous determined',
    'shy hopeful worried terrified heartbroken nervous',
    'sleepy laughing whistling yelling crying bracing'
]) for col,name in enumerate(group.split())}

def joint(root, tip, length, bend):
    x,y=root
    dx,dy=tip[0]-x,tip[1]-y
    distance=hypot(dx,dy)
    if distance==0:
        return x+bend*length,y
    k=bend*sqrt(max(0,length**2-(distance/2)**2))/distance
    return x+dx/2-dy*k,y+dy/2+dx*k

def stride(phase, side, speed):
    u=(phase+(side>0)*.5)%1
    stance=.62-.26*speed
    if u<stance:
        return 1-2*u/stance,0
    f=(u-stance)/(1-stance)
    return -cos(pi*f),sin(pi*f)

def rebound(t, height, gravity=950, restitution=.48):
    if not 0<=restitution<1 or gravity<=0 or height<0:
        raise ValueError('Invalid collision parameters')
    t=max(t,0)
    while height>.25:
        duration=sqrt(8*height/gravity)
        if t<duration:
            return gravity*t*(duration-t)/2
        t-=duration
        height*=restitution**2
    return 0

def wall(t, origin, velocity, limit, elasticity=.55, drag=380):
    """Linear approach, then a reflected glide to rest."""
    if velocity<=0 or limit<origin or drag<=0 or not 0<=elasticity<=1:
        raise ValueError('Invalid approach')
    dt=t-(limit-origin)/velocity
    if dt<0:
        return origin+velocity*t,dt
    v=velocity*elasticity
    u=min(dt,v/drag)
    return limit-v*u+drag*u*u/2,dt

def squash(dt):
    width=1-.52*settle(dt,0,28,8)
    return width,1/width
