"""A winter waltz and a polka. The recordings use the dry Office V2 bus."""
import numpy as np
from orchestra import Mixer,R,tau
from scooter.band import synth
from scooter.timing import LINES
from voices import mix_scene,master

def band(story):
    run=story['paris']=='sled'
    prog=([50,57,55,50,47,52,57,50,55,50,52,57,55,57,50] if run else
          [48,55,48,53,50,55,48,48,45,52,53,48,50,55,48,48])
    beats=4 if run else 3
    beat=story['duration']/(len(prog)*beats)
    events=[]
    def note(ch,pos,length,n,v):
        a=round(pos*beat*R)
        events.extend([(a,v,ch,n),(a+round(length*beat*R),0,ch,n)])
    for bar,root in enumerate(prog):
        b=bar*beats
        minor=root in ([47,52] if run else [45,50,52])
        third=3 if minor else 4
        quiet=not run and 7<=bar<=10
        chord=[0,third,7]
        if bar==len(prog)-1:
            for j,n in enumerate(chord+[12]):
                note(0,b+j*.1,1.84,root+12+n,62)
                note(6,b,beats-.14,root+12+n,54)
            note(12,b+.22,1.24,root+24,64)
            continue
        if quiet:
            for j,u in enumerate([0,7,12,12+third,19,12+third]):
                note(0,b+j*.5,.97,root+u,47)
            for n in chord:note(6,b,2.93,root+n+12,45)
        else:
            for i in range(beats):
                if i==0 or run and i==2:
                    note(1,b+i,.64,root-12+(7 if i else 0),74)
                    note(2,b+i,.41,root+(7 if i else 0),67)
                else:
                    for n in chord:note(8,b+i,.49 if run else .66,root+n+12,58)
                if run:
                    note(9,b+i,.17,36 if i%2==0 else 37,64)
                    note(9,b+i+.53,.12,42,36)
        if run:
            seq=[[(0,7,.25),(.5,9,.36),(1,12,.78),(2,7,.23),(2.5,12,.28),(3,12+third,.76)],
                 [(0,7,.38),(.5,third,.46),(1,2,.29),(1.5,0,.37),(2,third,1.32)],
                 [(0,12,.72),(1,7,.32),(1.5,9,.33),(2,12,.6),(3,7,.74)]][bar%3]
            lead=[14,14,4,10,2][bar//3]
        else:
            seq=[[(0,7,.56),(.67,9,.24),(1,12,1.26),(2.5,7,.36)],
                 [(0,third,1.28),(1.5,2,.43),(2,0,.84)],
                 [(0,12,.68),(1,7,.48),(1.5,third,.37),(2,7,.74)],
                 [(0,7,1.43),(1.5,9,.39),(2,7,.58)]][bar%4]
            lead=0 if quiet else [14,4,10,14][bar//4]
        for a,n,length in seq:
            note(lead,b+a,length,root+12+n,51 if quiet else 64)
            if bar%4==0 and not quiet:note(3,b+a,length*.66,root+12+n,49)
        if bar in (0,6,12):note(12,b,1.16,root+24,52)
    y=synth(events,round(R*story['duration']))
    y*=.045/max(.001,np.sqrt(np.mean(y*y)))
    return y

def score(story,path):
    length=story['duration']
    bed=band(story)
    fx=Mixer(length)
    run=story['paris']=='sled'
    fx.rng=np.random.default_rng(992+int(run))
    def clock(d):return np.arange(round(d*R))/R
    time=clock(length)
    for a,b in ([(2.7,3.5),(5.24,5.99),(16,16.78),(18.39,18.93)] if run else
                [(1.07,1.35),(5.77,6.2),(10.45,12.2),(17.26,18.19),(18.98,19.2)]):
        bed*=np.interp(time,[a-.12,a,b,b+.22],[1,.22,.22,1])[:,None]
    if run:
        for i in range(41):
            at=.375*i
            if any(a<at<b for a,b in [(.1,.83),(2.5,3.53),(8.6,9.3),(12.2,13.1)]):continue
            t=clock(.39)
            fx.add(at,fx.air(t,95,620)*np.sin(t*np.pi/.39)**.67,.029,-.23)
            fx.note(at+(.18 if i%2 else .0),[81,88,86,81][i%4],.029,.48)
    for j,(at,name) in enumerate(story['fx']):
        pan=.31*np.sin(j*7)
        if name=='quack':continue
        if name=='snow' or name=='trudge':
            t=clock(.44)
            a=fx.air(t,115,970)
            y=a*np.sin(t*np.pi/.44)**.5*np.exp(-6*t)
            fx.add(at,y,.19 if name=='snow' else .08,pan)
            fx.clip(at,'step'+str(j%3),.17,pan,.89)
        elif name=='swirl':
            t=clock(.9)
            ph=tau*np.cumsum(395+242*np.sin(4.1*t))/R
            fx.add(at,(np.sin(ph)+.26*fx.air(t,330,1750))*np.sin(t*np.pi/.9)**1.9,.066,-.64+1.3*t)
        elif name=='giggle':fx.clip(at,'giggle',.39,pan,1.03+np.sin(j)*.07)
        elif name=='twinkle':
            for i,p in enumerate((72,76,79,84,88,91)):
                fx.note(at+.077*i,p+2*run,.153,-.48+.16*i)
        elif name=='pluck':fx.note(at,69+2*(j%3),.25,pan,True)
        elif name=='drop':
            t=clock(.62)
            fx.add(at,np.sin(tau*(805*t-428*t*t))*np.sin(t*np.pi/.62),.097,pan)
        elif name=='bell':
            for k,p in enumerate([72,76,79]):fx.note(at+k*.069,p+2*run,.17,.24)
        else:fx.play(at,name)
    lead,backing=mix_scene(story['calls'],LINES,story['fx'],bed,fx.bus,int(run))
    master(path,lead+backing)

