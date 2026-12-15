"""Shot boundaries use frame numbers. Camera units are scene coordinates."""
from motion import track,settle

def camera(c, x, y, zoom):
    zoom=max(1,zoom)
    c.scale(zoom,zoom)
    for size,center in [(360,x),(640,y)]:
        offset=max(0,min(size-size/zoom,center-size/(2*zoom)))
        if size==360:
            c.translate(-offset,0)
        else:
            c.translate(0,-offset)

def spring_cut(c,t,scroll):
    frame=round(t*24)
    if frame<18:
        camera(c,242,194,track(t,(0,2.65),(.75,3.35)))
        return 507
    if frame<43:
        camera(c,154,380,track(t,(.75,1.64),(1.77,1.94)))
    elif frame<77:
        kick=settle(t,2.4,63,12)
        camera(c,180+11*kick,328+7*kick,track(t,(1.79,1.1),(2.32,1.02),(2.44,1.16),(2.9,1)))
    elif frame<98:
        camera(c,96,366,track(t,(3.2,1.87),(4.08,2.04)))
    else:
        camera(c,179,335,track(t,(4.08,1.16),(4.95,1.02)))
    return scroll
