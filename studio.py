"""Render a timeline of actors, props, camera keys and stereo cues."""
import json, sys, math
from rig import FACES
from motion import track, bounce

FPS=24
FIELDS={
    'camera': {'x':180,'y':320,'zoom':1,'scroll':0},
    'ball': {'x':180,'y':320,'scale':1,'angle':0},
}
for kind in ('cat','dog'):
    FIELDS[kind]=dict(x=180,y=500,scale=1,face=1,mood='calm',blink=False,
                      gaze=0,up=0,run=0,phase=None,angle=0,
                      **({'point':0} if kind=='cat' else {'tilt':0}))
for kind in ('duck','gull','crab'):
    FIELDS[kind]=dict(x=180,y=500,scale=1,face=1,phase=0,run=0,flap=0,
                      gaze=0,up=0,blink=False,mood='calm',tilt=0,action=0,angle=0)
SOUNDS={'roll':(), 'thump':(),
    'pop':(.13,300,930,.26),'zip':(.31,750,135,.22,0,.52),
    'step':(.11,180,55,.25,0,.26),'boing':(.58,423,88,.33,0,0,2),
    'bell':(.32,1100,1080,.15),'laugh':(.15,802,400,.18),
    'oops':(.45,330,95,.28)
}

def number(x):
    return type(x) in (int,float) and math.isfinite(x)

def validate(s):
    if not {'duration','actors'}<=set(s)<= {'duration','actors','camera','sounds','music','location','live','riders'}:
        raise ValueError('Expected duration, actors, optional camera and sounds')
    if 'location' in s:
        from locations import LOCATIONS
        if not isinstance(s['location'],str) or s['location'] not in LOCATIONS:
            raise ValueError('Unknown location. See locations/README.md')
    for flag in ('live','riders'):
        if flag in s and ('location' not in s or type(s[flag]) is not bool):
            raise ValueError(flag+' requires a location and a boolean')
    d=s['duration']
    if not number(d) or not 0<d<=180 or not (d*FPS%1==0):
        raise ValueError('Use whole frames at 24 fps, up to 180 seconds')
    for kind,obj in [('camera',s.get('camera',{}))]+[(a['kind'],a) for a in s['actors']]:
        if kind not in FIELDS or (kind=='camera' and 'kind' in obj):
            raise ValueError('Invalid actor')
        for k,v in obj.items():
            if k=='kind': continue
            if k=='jump' and kind in ('cat','dog'):
                if len(v)!=3 or not all(map(number,v)) or not (0<=v[0]<d and v[1]>.15 and v[2]>=0):
                    raise ValueError('Invalid jump')
                continue
            if k not in FIELDS[kind]: raise ValueError(k)
            keys=v if isinstance(v,list) else [[0,v]]
            if not keys: raise ValueError(k)
            last=-1
            for at,val in keys:
                if not number(at) or not 0<=at<=d or at<=last: raise ValueError(k+' timing')
                last=at
                if k=='mood': ok=val in FACES
                elif k=='blink': ok=type(val)==bool
                elif k=='face': ok=val in (-1,1)
                else: ok=number(val) and (k not in ('scale','zoom') or val>0)
                if not ok: raise ValueError(k+' value')
    for at,name in s.get('sounds',[]):
        if name not in SOUNDS or not number(at) or not 0<=at<d: raise ValueError('Invalid cue')
    for at,n in s.get("music",[]):
        if not number(at) or not 0<=at<d or type(n)!=int or not 24<=n<=96: raise ValueError("Invalid note")
    return int(d*FPS)

def sample(obj,kind,t):
    out=FIELDS[kind].copy()
    for key in out:
        if key not in obj: continue
        v=obj[key]
        if not isinstance(v,list): out[key]=v
        elif key in ('mood','face','blink'):
            out[key]=next((x for at,x in reversed(v) if at<=t),v[0][1])
        else: out[key]=track(t,*v)
    return out

def sound(s):
    import orchestra
    orchestra.render(s,"build/story.wav")

def frame(s,t):
    import art,characters as m
    from director import camera
    C=m.C
    image=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
    c=m.c=C.Context(image)
    m.t=t
    m.painter=art.paint
    c.scale(3,3)
    c.set_line_cap(1)
    c.set_line_join(1)
    view=sample(s.get('camera',{}),'camera',t)
    camera(c,view['x'],view['y'],view['zoom'])
    if 'location' in s:
        from locations import background
        background(t,s['location'],view['scroll'],live=s.get('live',True),
                   riders=s.get('riders',True))
    else:
        art.scene(view['scroll'])
    for obj in s['actors']:
        kind=obj['kind']
        a=sample(obj,kind,t)
        x,y,k=a['x'],a['y'],a['scale']
        if kind in ('duck','gull','crab'):
            from coast import animal
            animal(kind,**a)
            continue
        if kind=='ball':
            m.push(x,y,a['angle'],k,k)
            m.e(0,0,26,26,'fc7070',m.K,2)
            m.line('ffdf8a',5,-23,-8,(-4,7,5,6,23,-8))
            m.e(-10,-13,6,3,'fffdea',r=-.45)
            m.pop()
            continue
        lift,h,ear=bounce(t,*obj['jump']) if 'jump' in obj else (0,1,0)
        art.shadow(x,y,92*k,13*k,.69/(1+lift/65))
        m.push(x,y-lift,a['angle'],k/h**.5,k*h)
        args=dict(look=(a['gaze'],a['up']),blink=a['blink'],phase=a['phase'],mood=a['mood'])
        if kind=='cat':
            m.cat(0,-48,a['face'],a['run'],min(1,lift/65),a['point'],0,**args)
        else:
            m.dog(0,-178,a['face'],a['run'],a['tilt'],0,ear=ear,**args)
        m.pop()
    m.painter=None
    return image

if __name__=='__main__':
    with open(sys.argv[1]) as f: story=json.load(f)
    count=validate(story)
    if sys.argv[2]=='sound': sound(story)
    elif sys.argv[2]=='frames':
        for i in range(count):
            surface=frame(story,i/FPS)
            sys.stdout.buffer.write(surface.get_data())
