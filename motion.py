"""Time is in seconds. Tracks hold their first and last poses."""
from math import exp, sin

def track(t, *keys):
    for (start, a), (end, b) in zip(keys, keys[1:]):
        if t <= end:
            u = max(0, (t-start)/(end-start))
            return a+(b-a)*u*u*(3-2*u)
    return keys[-1][1]

def leap(t, start, duration, height):
    u = min(1, max(0, (t-start)/duration))
    return 4*height*u*(1-u)

def settle(t, hit, speed=24, damping=7):
    dt = max(0, t-hit)
    return exp(-damping*dt)*sin(speed*dt)

def bounce(t, start, duration, height):
    """Vertical lift, stretch multiplier and delayed ear rotation."""
    end = start+duration
    stretch = track(t,(start-.25,1),(start-.04,.72),(start+.07,1.18),
                    (start+duration*.5,1),(end-.04,1.12),(end+.06,.67),(end+.22,1))
    return (leap(t,start,duration,height), stretch+.09*settle(t,end+.18),
            -.5*settle(t,start,14,4)+.95*settle(t,end,19,5))
