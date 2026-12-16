"""Chorsu music and foley. Use the shared dry centre bus for recorded calls."""
import numpy as np
from orchestra import Mixer,R,tau
from scooter.timing import LINES
from scooter.band import synth
from voices import mix_scene,master

def band(inside,duration):
    roots=([50,57,50,55,53,55,57,50,53,55,50,57,50,55,57,50] if inside else
           [55,50,55,52,48,50,55,50,52,48,55,50,48,50,55])
    events=[]
    span=6 if inside else 8
    scale=duration*R/(len(roots)*span)
    def play(ch,time,n,v,length):
        events.extend([(round(time*scale),v,ch,n),(round((time+length)*scale),0,ch,n)])
    for bar,r in enumerate(roots):
        start=span*bar
        third=3 if (inside and r in (50,55) or not inside and r==52) else 4
        chord=(0,third,7)
        if bar==len(roots)-1:
            for i,p in enumerate((*chord,12)):
                play(8,start+i*.12,r+p,74,span-.65)
                play(0,start+i*.09,r+12+p,55,span-.51)
            play(12,start+.35,r+24,62,2.5)
            break
        for i in range(2):
            beat=start+i*span/2
            play(1,beat,r-12+7*i,68,1.32)
            play(9,beat,43 if inside else 36,60,.41)
            play(9,beat+2,64 if inside else 37,56,.39)
            if inside:
                for j,n in enumerate(chord):play(8,beat+j,r+7+n if r==50 and j==0 else r+12+n,58,.93)
            else:
                for n in chord:play(8,beat+2,r+n+12,57,.72)
                play(2,beat+1,r+7,66,.69)
                play(2,beat+3,r+12,60,.61)
        if inside:
            seq=[[(0,12,.72),(1,14,.43),(1.47,12,.45),(2,7,1.42),(4,third,.88),(5,7,.8)],
                 [(0,12+third,1.55),(2,12,.74),(3,7,2.21)],
                 [(0,7,1.55),(2,12,.65),(3,12+third,.75),(4,12,1.57)]][bar%3]
            lead=(3,4,5,10)[bar//4]
        else:
            seq=[[(0,7,1.32),(2,12,1.32),(4,12+third,.64),(5,14,.71),(6,12,1.5)],
                 [(0,14,.63),(1,12,.8),(2,7,1.42),(4,third,2.5)],
                 [(0,12,1.42),(2,7,.73),(3,9,.68),(4,7,1.28),(6,12,.7),(7,14,.73)]][bar%3]
            lead=(5,3,4,0,5)[bar//3]
        for pos,n,d in seq:
            play(lead,start+pos,r+12+n,65,d)
            if not bar%2:play(2,start+pos,r+n,61,d*.8)
        if bar>=len(roots)-4:
            for n in chord:play(6,start,r+12+n,48,span-.1)
    y=synth(events,round(duration*R))
    return y*(.043/max(.001,np.sqrt(np.mean(y*y))))

def score(story,path):
    inside=story['uzbekistan']=='inside'
    length=story['duration']
    bed=band(inside,length)
    fx=Mixer(length)
    def clock(d):return np.arange(round(d*R))/R
    time=clock(length)
    quiet=([(6.62,7),(10.44,11.18),(13.12,13.56),(17.44,18.35)] if inside else
           [(.69,1.19),(2.5,3.13),(10.44,10.83),(12.79,13.53),(17.11,17.61)])
    for a,b in quiet:
        bed*=np.interp(time,[a-.18,a,b,b+.28],[1,.19,.19,1])[:,None]
    if not inside:
        for a,b in [(1.19,1.97),(4.32,5.71),(6.56,7.44),(8.55,9.78),(11.39,12.69),(14.6,15.47),(19.44,19.97)]:
            for j,start in enumerate(np.arange(a,b,.225)):
                fx.clip(start,'step'+str(j%3),.17,.34*(-1)**j,1.17 if a>11 else .95)
    for j,(at,name) in enumerate(story['fx']):
        pan=.31*np.sin(j*7)
        if name=='quack':continue
        if name=='giggle':fx.clip(at,'giggle',.42,pan,1.05+np.sin(j)*.046)
        elif name=='twinkle':
            for i,n in enumerate((67,71,74,79,83,86) if not inside else (62,65,69,74,77,81)):
                fx.note(at+i*.079,n,.129,-.49+.18*i)
        elif name in ('unfold','hop','zip'):
            d={'unfold':.87,'hop':.4,'zip':.51}[name]
            t=clock(d)
            f=342+373*np.sin(t*1.76/d)+30*np.sin(41*t)
            if name=='zip':f=620-408*t/d
            y=np.sin(tau*np.cumsum(f)/R)*np.sin(np.pi*t/d)**2
            fx.add(at,y,.069,-.4+.8*t/d)
        elif name=='flutter':
            for i,n in enumerate((81,84,86,89,86)):
                fx.note(at+.09*i,n,.073,.58*np.sin(j+i*.4))
        elif name in ('plink','clang'):
            f=880 if name=='plink' else 475
            t=clock(.64)
            y=sum(v*np.sin(tau*f*r*t)*np.exp(-a*t) for r,v,a in [(1,1,9),(2.17,.33,16),(3.12,.21,18)])
            fx.add(at,y*(1-np.exp(-970*t)),.136,pan)
        elif name.startswith('drop'):
            fx.note(at,[62,65,69][int(name[-1])-1],.23,.33,True)
            fx.clip(at,'step0',.23,.3,.74)
        elif name=='bell':
            for i,n in enumerate([74,77,81] if inside else [71,74,79]):fx.note(at+i*.082,n,.148,.23)
        else:fx.play(at,name)
    lead,backing=mix_scene(story['calls'],LINES,story['fx'],bed,fx.bus,3+int(inside))
    master(path,lead+backing)
