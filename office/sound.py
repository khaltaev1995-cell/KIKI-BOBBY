"""Swing score with syncopated copier, keys, shutter and wheel Foley."""
import numpy as np
from pathlib import Path
from orchestra import Mixer,R,tau
from scooter.band import synth
from scooter.sound import voice,clock
from .cast import CALLS,LINES

CUES=[
[(.22,'tap'),(.32,'ding'),(2.15,'keys'),(3.68,'bell'),(4.31,'keys'),(5.55,'tap'),(5.85,'print'),(6.66,'print'),(7.28,'paper'),(8.13,'pop'),(8.23,'boing'),(9.04,'oops'),(11.1,'squeak'),(12.73,'laugh'),(13.84,'laugh')],
[(.92,'boing'),(1.86,'thump'),(2.5,'oops'),(3.61,'paper'),(4.56,'laugh'),(5.45,'laugh'),(6.48,'tap'),(6.97,'tap'),(7.38,'tap'),(7.76,'tap'),(8,'print'),(8.63,'print'),(9.13,'print'),(9.96,'thump'),(10.21,'paper'),(11.3,'print'),(12.44,'paper'),(13.96,'zip')],
[(.1,'paper'),(1.9,'squeak'),(3.52,'paper'),(4.6,'boing'),(5.39,'thump'),(6.82,'zip'),(7.51,'thump'),(8.67,'squeak'),(10.22,'squeak'),(10.61,'thump'),(10.93,'boing'),(11.74,'paper'),(12.61,'pop'),(12.95,'quack')],
[(.39,'paper'),(1.7,'tap'),(2.45,'bell'),(3.16,'quack'),(5.09,'quack'),(6.71,'drop'),(8.2,'pop'),(9.73,'quack'),(11.3,'shine'),(12.67,'thump'),(13.18,'boing'),(13.92,'laugh')],
[(.01,'bell'),(1.46,'roll'),(2.43,'roll'),(3.44,'boing'),(4.41,'tap'),(4.89,'zip'),(5.78,'shine'),(6.91,'quack'),(8.22,'boing'),(8.86,'pop'),(9.5,'quack'),(10.51,'zip'),(10.87,'tap'),(11.39,'ding'),(12.24,'ding'),(13.04,'ding'),(13.95,'ding')],
[(.11,'quack'),(1.42,'boing'),(2.21,'ding'),(2.65,'boing'),(3.01,'ding'),(3.53,'boing'),(3.8,'ding'),(4.67,'snap'),(5.12,'quack'),(6.6,'oops'),(8.24,'paper'),(9.11,'quack'),(9.92,'drop'),(11.63,'quack'),(13.12,'bell'),(14.41,'pop')],
[(.47,'squeak'),(1.26,'quack'),(2.19,'boing'),(2.74,'step'),(3.52,'quack'),(4.18,'zip'),(5.21,'boing'),(5.86,'squeak'),(6.37,'bell'),(7.3,'quack'),(7.59,'ding'),(8.32,'ding'),(9.18,'ding'),(9.96,'snap'),(10.47,'shine'),(11.34,'laugh'),(12.68,'quack'),(14.05,'bell')],
[(.26,'shine'),(2.53,'boing'),(3.46,'quack'),(4.36,'squeak'),(5.27,'zip'),(6.13,'boing'),(7.03,'tap'),(7.25,'print'),(7.98,'print'),(8.47,'paper'),(9.62,'pop'),(9.91,'pop'),(10.62,'quack'),(11.36,'quack'),(12.23,'paper'),(12.83,'laugh'),(13.54,'laugh'),(14.12,'shine')]]

def music(n):
    # Eight bars at 128 BPM. The same short pickup returns in different voices.
    events=[]
    beat=15/32
    def note(ch,pos,d,p,v):
        a=round(R*beat*pos)
        events.extend([(a,v,ch,p),(a+round(R*d*beat),0,ch,p)])
    warm=n==3
    chords=[(48,4),(53,4),(52,3),(45,3),(50,3),(43,4),(48,4),(43,4)]
    if warm:chords=[(45,3),(52,3),(53,4),(48,4),(50,3),(43,4),(53,4),(43,4)]
    if n==7:chords[-2:]=[(43,4),(48,4)]
    lead=[4,3,2,0,5,11,4,7][n]
    for i,(root,third) in enumerate(chords):
        b=i*4
        if n==7 and i==7:
            for step in (0,4,7,12,16):note(0,b,2.98,root+step+12,75)
            note(1,b,2,36,81);note(7,b,2,72,76)
            continue
        quiet=warm or (n==5 and i>=4) or (n==6 and i<=2)
        if quiet:
            for j,k in enumerate((0,7,12+third,19,16,12+third,7,12)):
                note(0,b+.5*j,.86,root+(k if j!=4 else 12+third),56)
            for k in (7,12+third,19):note(6,b,3.81,root+k,46)
            note(1,b,2.6,root-12,61)
        else:
            for j in range(4):
                note(1,b+j,.63,root-12+(0,third,7,9)[j],78 if j%2==0 else 68)
                note(9,b+j,.19,36 if j%2==0 else 37,70)
                note(9,b+j+.63,.12,42,41)
                if j==3:note(9,b+j+.79,.12,46,38)
            for j in (.64,2,3.63):
                for k in (third,7,12,21):note(8,b+j,.19,root+k,62)
            for j in (1,3):
                for k in (12,12+third,19):note(0,b+j,.3,root+k,49)
        seq=[(0,7,.54),(.67,9,.23),(1,12,.82),(2.62,7,.27),(3,third,.48)]
        if i%2:seq=[(0,12+third,.81),(1,12,.37),(1.67,9,.27),(2,7,1.31)]
        if quiet:seq=[(0,12,1.45),(1.67,7,.31),(2,third,1.76)]
        for pos,pitch,d in seq:
            note(lead,b+pos,d,root+12+pitch,61 if quiet else 75)
            if i%3==0:note(3,b+pos,d,root+pitch,60)
    out=synth(events,R*15)
    out*=.045/max(.001,np.sqrt(np.mean(out**2)))
    return out

def score(n):
    m=Mixer(15)
    m.rng=np.random.default_rng(821+n)
    m.bus[:]=music(n)
    time=clock(15)
    for at,tag,key in CALLS[n]:
        end=at+LINES[key][0]
        m.bus*=np.interp(time,[at-.18,at,end,end+.17],[1,.49,.49,1])[:,None]
    for at in [[8.13],[3.8,9.3],[10.66],[6.68],[10.91],[4.67,9.63],[5.2,9.96],[9.62]][n]:
        m.bus*=np.interp(time,[at-.58,at-.22,at+.17,at+.49],[1,.09,.09,1])[:,None]
    m.bus+=m.air(time,160,580)[:,None]*.0019
    if n==2:
        for j in range(11):m.play(j,'roll')
    if n in (2,4,5,6):
        start,end=[(0,10.5),(.16,3.18),(0,1.47),(5.12,6.64)][[2,4,5,6].index(n)]
        for j,a in enumerate(np.arange(start,end,.223)):
            m.clip(a,'step'+str(j%3),.151,(-1)**j*.29,1.12+.13*(j%2))
    if n==1:
        for i in range(24):m.clip(8.24+i*.238,'step1',.21,.3*np.sin(i),1.54)
    for at,tag,key in CALLS[n]:
        m.add(at,voice(m,tag,key),1,-.24 if tag=='k' else .24)
    for j,(at,name) in enumerate(CUES[n]):
        pan=.32*np.sin(j)
        def fx(d,v,fn):
            t=clock(d)
            m.add(at,fn(t)*np.minimum(t*200,1)*np.minimum((d-t)*36,1),v,pan)
        def freq(f):return tau*np.cumsum(f)/R
        if name=='print':
            fx(.65,.057,lambda t:np.sin(tau*(136*t+3*np.sin(5*t)))*(.73+.27*np.sin(91*t))+.54*m.air(t,810,3150)*(.65+.35*np.sin(76*t)))
            m.clip(at+.53,'step0',.23,pan,1.56)
        elif name=='keys':
            for i in range(5):m.clip(at+i*.088,'step'+str(i%3),.22,pan,1.45+.22*(i%2))
        elif name=='snap':
            m.clip(at,'step0',.62,pan,1.32);m.clip(at+.112,'step2',.43,pan,1.97)
            fx(.31,.095,lambda t:m.air(t,1900,8400)*(np.exp(-39*t)+.68*np.exp(-61*abs(t-.115))))
        elif name=='quack':
            fx(.27,.127,lambda t:sum(np.sin(k*freq(296+128*np.sin(16*t)+11*np.sin(118*t)))/k**.6 for k in (1,2,3,4))*np.sin(np.pi*t/.27)**.77)
        elif name=='laugh':m.clip(at,'giggle',.38,pan,1.05+.096*np.cos(j))
        elif name=='squeak':fx(.39,.086,lambda t:np.sin(freq(450+357*np.sin(11*t)+18*np.sin(123*t)))*np.sin(t*np.pi/.39)**1.2)
        elif name=='tap':m.clip(at,'step1',.43,pan,1.34)
        elif name=='paper':fx(.6,.056,lambda t:m.air(t,740,6980)*np.sin(t*np.pi/.6)**1.2*(.65+.35*np.sin(t*52)))
        elif name=='ding':m.note(at,84,.2,pan)
        elif name=='drop':fx(.31,.12,lambda t:np.sin(tau*(500*t+1100*t*t))*np.exp(-14*t))
        elif name=='shine':
            for i,k in enumerate((72,76,79,84,88,91)):m.note(at+i*.068,k,.153,-.38+.15*i)
        else:m.play(at,name)
    m.bus*=np.interp(time,[0,.018,14.84,15],[.1,1,1,0])[:,None]
    m.save(Path('build/office')/f's{n:02}.wav')

if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    Path('build/office').mkdir(exist_ok=True,parents=True)
    with ProcessPoolExecutor(3) as pool:list(pool.map(score,range(8)))

