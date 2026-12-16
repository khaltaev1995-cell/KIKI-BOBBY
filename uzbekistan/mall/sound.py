"""A brisk walk becomes a hesitant pizzicato motif at the counter."""
import numpy as np
from scipy.signal import resample_poly
from orchestra import Mixer,R,tau
from scooter.band import synth
from scooter.timing import LINES
from voices import mix_scene,master,voice

def music(length):
    events=[]
    def note(ch,a,pitch,vel,d):
        events.extend([(round(R*a),vel,ch,pitch),(round(R*(a+d)),0,ch,pitch)])
    # Two seconds per bar, with the location cuts on downbeats.
    for bar,root in enumerate([48,55,53,55,45,50,52,45,53,55,52,48]):
        at=bar*2
        third=3 if root in (45,50,52) else 4
        quiet=4<=bar<=10
        for n in (0,1):
            note(1,at+n,root-12+7*n,66,.36)
            if not quiet:
                note(9,at+n,36,61,.21)
                note(9,at+n+.47,37,55,.13)
                note(9,at+n+.77,42,31,.13)
            for step in (0,third,7):
                note(8 if not quiet else 2,at+n+.5,root+12+step,57 if not quiet else 49,.26)
        if not quiet:
            melody=[(0,7,.21),(.24,9,.22),(.5,12,.38),(1,7,.18),(1.27,12,.2),(1.51,third+12,.42)]
            if bar%2:melody=[(0,12,.34),(.5,7,.32),(.88,third,.19),(1.15,2,.26),(1.5,0,.41)]
            for pos,key,d in melody:
                note(5 if bar==2 else 3,at+pos,root+12+key,63,d)
                note(0,at+pos,root+key,57,d)
        else:
            for pos,key,d in [(0,7,.3),(.38,third,.2),(.75,0,.34),(1.46,7,.25),(1.72,12,.19)]:
                note(4 if bar%2==0 else 2,at+pos,root+12+key,56,d)
            if bar in (4,7,10):
                for j in range(3):note(10,at+.09*j,root+[12,12+third,19][j],48,.73)
    y=synth(events,round(length*R))
    return y*(.042/max(.001,np.sqrt(np.mean(y*y))))

def score(story,path):
    length=story['duration']
    bed=music(length)
    time=np.arange(len(bed))/R
    fx=Mixer(length)
    for a,b,level in [(3.87,4.05,.38),(9.57,11.34,.34),(12.07,13.12,.16),(14.41,15.34,.29),
                      (17.22,18.55,.28),(20.04,21.87,.12)]:
        bed*=np.interp(time,[a-.12,a,b,b+.18],[1,level,level,1])[:,None]
    def tone(at,f,g,d,level,pan=0):
        t=np.arange(round(d*R))/R
        y=np.sin(tau*(f*t+(g-f)*t*t/(2*d)))*np.sin(t*np.pi/d)**1.15
        fx.add(at,y,level,pan)
    for i,t in enumerate(np.arange(.11,8.82,.291)):
        if .1<t<.66 or 3.77<t<4.08 or 6.55<t<7.08:continue
        fx.clip(t,'step'+str(i%3),.14,.34,1.02)
        fx.clip(t+.142,'step'+str((i+1)%3),.128,-.29,1.24)
    for i,t in enumerate(story['catch']):
        n=[72,76,79,76,84][i]
        fx.note(t,n,.16,-.18,True)
        fx.note(t+.066,n+12,.092,.22)
    for t in story['bell']:
        u=np.arange(round(.81*R))/R
        y=sum(v*np.sin(tau*f*u)*np.exp(-k*u) for v,f,k in [(1,1057,6),(.36,1715,11),(.26,2614,16)])
        fx.add(t,y*(1-np.exp(-750*u)),.143)
        fx.clip(t,'step0',.22,.07,1.5)
    for t,key in story['fx']:
        if key=='sparkle':
            for i,p in enumerate([72,76,79,84,88]):fx.note(t+.074*i,p,.121,-.42+.2*i)
        elif key in ('entry','chord','idea'):
            for i,p in enumerate([72,79,84] if key=='entry' else [76,79,83]):
                fx.note(t+.094*i,p,.152,-.17)
        elif key=='hop':tone(t,201,524,.24,.095)
        elif key=='flick':tone(t,510,283,.12,.064,-.37)
        elif key=='slide':
            u=np.arange(round(.65*R))/R
            fx.add(t,fx.air(u,91,611)*np.sin(u*np.pi/.65)**1.6,.058,-.55+u*1.46)
        elif key=='tap':fx.clip(t,'step1',.25,-.05,1.65)
        elif key=='plink':fx.note(t,79,.17,0)
        elif key=='ring':
            for j,n in enumerate((76,79,84,79)):
                fx.note(t+.085*j,n,.145,0,True)
        elif key=='hangup':
            tone(t,623,594,.084,.13)
            tone(t+.086,419,331,.17,.14)
        elif key=='giggle':fx.clip(t,'giggle',.43,.03,1.035)
        else:fx.play(t,key)
    # Keep the two lead voices and the same ducking envelopes for all three.
    lead,back=mix_scene(story['calls'],LINES,story['fx'],bed,fx.bus,7)
    for j,(at,who,key) in enumerate(story['calls']):
        if who!='s':continue
        src=voice(key,LINES[key][0],49+j)
        deep=resample_poly(src,9,8)[:len(src)]
        deep[-1200:]*=np.linspace(1,0,1200)
        i=round(at*R)
        lead[i:i+len(src)]+=(deep-src)[:,None]/np.sqrt(2)
    master(path,lead+back)

