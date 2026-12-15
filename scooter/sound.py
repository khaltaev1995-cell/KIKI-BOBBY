"""Voiced animal calls with moving formants, foley, orchestral ducking."""
import numpy as np
from scipy.signal import iirpeak,lfilter
from scipy.interpolate import PchipInterpolator
from orchestra import Mixer,R,tau
from .band import music
from .timing import LINES,VOICES

def clock(d):return np.arange(round(R*d))/R

def voice(m,tag,key):
    # Shape changing vocal-tract resonances independently of pitch.
    dur,pitch=LINES[key]
    t=clock(dur)
    u=t/dur
    cat=tag=='k'
    long=key in ('whine','soft','howl')
    f=PchipInterpolator([0,.35 if cat else .23,.56,1],pitch)(u)
    breath=m.air(t,420,6800)
    f*=1+.026*np.sin(tau*(6.3 if cat else 9)*t)+.009*m.air(t,40,180)
    phi=tau*np.cumsum(f)/R
    def reson(y,formants):
        return sum(lfilter(*iirpeak(hz,q,fs=R),y)*level for hz,q,level in formants)
    raw=sum(np.sin(k*phi+.12*k)/(k**.88) for k in range(1,15))
    if cat:
        raw+=.039*breath
        nasal=reson(raw,[(415,2,1.4),(880,6,.61),(2670,6,.33)])
        bright=reson(raw,[(695,2,1.1),(2010,5,.88),(3080,8,.52)])
        open_a=reson(raw,[(1030,2.8,1.53),(1520,4,.92),(3170,6,.42)])
        round_o=reson(raw,[(530,2.2,1.13),(926,4,.65),(2405,6,.23)])
        y=sum(src*np.interp(u,[0,.14,.27,.5,.73,.91,1],mix)
              for src,mix in [(nasal,[1,.75,0,0,0,0,0]),(bright,[0,.25,1,0,0,0,0]),
                              (open_a,[0,0,0,1,.6,0,0]),(round_o,[0,0,0,0,.4,1,1])])
        if key=='purr':y*=.78+.22*np.sin(26*tau*t)
        env=np.interp(u,[0,.08,.28,.54,.76,.94,1],[0,.41,.73,1,.69,.18,0])
    else:
        raw+=.27*np.sin(.51*phi)+(.26 if long else .55)*breath
        raw*=1+.18*np.sin(tau*38*t)
        first=reson(raw,[(493,2.4,1.35),(873,4,.59),(2530,4,.33)])
        vowel=reson(raw,[(884,2.5,1.58),(1370,4,.82),(2780,5,.52)])
        mix=np.interp(u,[0,.12,.36,.64,1],[0,.58,1,.41,0])
        y=first*(1-mix)+vowel*mix
        y+=.11*breath*np.exp(-((u-.68)/.18)**2)
        env=np.interp(u,[0,.04,.15,.38,.78,1],[0,.59,1,.89,.21,0])
        if long:env=np.sin(np.pi*u)**.76
    y=np.tanh(y*1.9)*env
    y/=(np.sqrt((y*y).mean())+1e-9)
    y*=.114 if key in ('whine','purr','hush','soft') else .146 if cat else .167
    return y

CUES=[
 [(.28,'ding'),(1.9,'ding'),(2.12,'ding'),(5.03,'honk'),(5.35,'whoosh'),(6.84,'tap'),(7,'laugh'),(8.11,'tick'),(9.1,'tick'),(10.1,'bell'),(10.51,'whoosh'),(13.26,'laugh')],
 [(1.73,'whoosh'),(3.89,'open'),(4.32,'jet'),(6.11,'whoosh'),(7.29,'laugh'),(10.67,'open'),(11.75,'rise'),(13.73,'jet')],
 [(.04,'jet'),(3.23,'flutter'),(4.68,'laugh'),(6.34,'quack'),(7.45,'zip'),(7.81,'drop'),(9.12,'splash'),(10.26,'drops'),(12.5,'laugh'),(13.89,'laugh')],
 [(.6,'flutter'),(2.37,'bell'),(4.41,'flutter'),(5.78,'sniff'),(6.34,'sniff'),(7.97,'sneeze'),(8.37,'whoosh'),(9.28,'flutter'),(10.83,'pop'),(12.62,'laugh'),(13.2,'flutter')],
 [(.43,'jet'),(3.14,'ding'),(4.42,'brake'),(5.56,'thump'),(5.94,'laugh'),(7.36,'tap'),(8.09,'boing'),(8.74,'snap'),(9.37,'snap'),(11.37,'laugh'),(12.82,'zip')],
 [(.37,'whoosh'),(3.61,'ding'),(4.44,'jet'),(6.62,'wind'),(7.26,'pop'),(7.92,'wind'),(8.81,'brake'),(10.37,'whoosh'),(12.27,'drop1'),(13.67,'drop1')],
 [(1.53,'bell'),(3.36,'brake'),(6.68,'chime'),(8.28,'tap'),(8.91,'thump'),(9.19,'tap'),(9.82,'thump'),(10.62,'jet'),(11.16,'whoosh'),(13.04,'whoosh')],
 [(.54,'brake'),(2.87,'brake'),(4.58,'drop1'),(6.63,'boing'),(7.52,'tap'),(8.39,'boing'),(9.49,'thump'),(12.32,'chime'),(13.29,'ding')],
 [(1.25,'open'),(2.15,'ding'),(3.03,'brake'),(5.06,'rise'),(7.95,'honk'),(8.24,'wind'),(9.33,'flutter'),(10.13,'chime'),(12.13,'laugh'),(13.58,'laugh')],
 [(.21,'flutter'),(1.54,'ding'),(3.23,'chime'),(5.31,'bell'),(6.73,'laugh'),(7.68,'chime'),(9.35,'tap'),(10.76,'whoosh'),(11.7,'jet'),(13.19,'laugh')],
 [(.07,'jet'),(2,'ding'),(3.76,'whoosh'),(5.49,'bell'),(6.12,'zip'),(7.86,'thump'),(9.35,'rise'),(10.62,'party'),(11.27,'bell'),(12.43,'laugh'),(13.42,'laugh')],
 [(.07,'quack'),(.65,'bell'),(2.85,'ding'),(3.5,'rise'),(5.74,'chime'),(7.94,'party'),(8.12,'bell'),(9.88,'quack'),(11.19,'honk'),(11.45,'boing'),(12.85,'laugh'),(13.42,'laugh'),(14.1,'bell')]
]

def score(n,path):
    m=Mixer(15)
    m.rng=np.random.default_rng(1417+n)
    m.bus[:]=music(n)
    u=clock(15)
    for at,actor,key in VOICES[n]:
        d=LINES[key][0]
        m.bus*=np.interp(u,[at-.13,at,at+d,at+d+.14],[1,.46,.46,1])[:,None]
    if n in (0,1,2,3,4,5,6,9,10):
        speed={0:[(0,0),(10.25,0),(11.83,1)],4:[(4,1),(5.63,0),(12,0),(13.65,1)],
               5:[(7,1),(10,0)],6:[(3,1),(4.8,0),(10.6,0),(12,1)],9:[(10,0),(12,1)]}.get(n,[(0,1),(15,1)])
        v=np.interp(u,*zip(*speed))
        y=m.air(u,120,580)+.4*m.air(u,1460,4310)
        m.add(0,y*v*(.8+.12*np.sin(55*u)+.08*np.sin(87*u)),.015,.21*np.sin(4*u))
        for j,at in enumerate(np.arange(.16,14.91,.54)):
            if v[int(at*R)]>.26:
                m.clip(at,'step'+str(j%3),.092,j%2-.5,.91+.11*(j%3))
    if n in (1,2,5,6,7,8,9,10,11):
        m.add(0,m.air(u,290,2130)*(.61+.34*np.cos(u*1.8)),.011,-.24)
    for at,actor,key in VOICES[n]:
        m.add(at,voice(m,actor,key),1,-.2 if actor=='k' else .2)
    def effect(d,vol,fn,pan=0):
        t=clock(d)
        m.add(at,fn(t)*np.minimum(1,t*153)*np.minimum(1,(d-t)*16),vol,pan)
    def phase(f):return tau*np.cumsum(f)/R
    for j,(at,name) in enumerate(CUES[n]):
        if name=='ding':
            effect(.83,.12,lambda t:(np.sin(1283*tau*t)+.42*np.sin(1916*tau*t))*np.exp(-5*t),-.21)
        elif name=='tick':m.note(at,72,.26)
        elif name=='tap':m.clip(at,'step2',.37,0,.87)
        elif name=='laugh':m.clip(at,'giggle',.38,(-1)**j*.28,1.03+.085*sin(j+n))
        elif name=='chime':
            for i,note in enumerate((72,76,79,84,88)):m.note(at+i*.086,note,.15,-.41+i*.2)
        elif name=='honk':
            def bulb(t):
                ph=phase(348+121*np.exp(-24*t)-98*(t/.61)**3+8*np.sin(t*41))
                return sum(level*np.sin(ph*i) for i,level in enumerate((0,1,.71,.45,.32,.15)))*np.sin(np.pi*t/.61)**.38
            effect(.61,.123,bulb,.18)
        elif name in ('jet','whoosh','wind','flutter'):
            d={'jet':1.49,'whoosh':.53,'wind':1.24,'flutter':1.13}[name]
            effect(d,.045 if name=='flutter' else .062,
                   lambda t:m.air(t,140,3030)*np.sin(np.pi*t/d)**2*(.65+.35*np.sin(63*t) if name=='flutter' else 1),
                   np.linspace(-.63,.63,len(clock(d))))
        elif name=='open':
            m.clip(at,'step0',.37,.24,.66)
            effect(.38,.095,lambda t:m.air(t,370,4100)*np.exp(-7*t))
        elif name=='brake':
            effect(.62,.082,lambda t:(np.sin(phase(925-738*t+88*np.sin(47*t)))+.49*m.air(t,440,4100))*np.sin(t*np.pi/.62))
        elif name in ('drop','rise'):
            effect(.91,.088,lambda t:np.sin(phase(310+660*t**2 if name=='rise' else 890-751*t))*np.sin(t*np.pi/.91))
        elif name in ('drops','drop1','splash'):
            if name=='splash':
                m.play(at,'thump')
                effect(1.56,.117,lambda t:(m.air(t,78,1012)+.8*m.air(t,1609,6701))*np.exp(-2.71*t))
            for i in range({'drops':6,'splash':35,'drop1':1}[name]):
                t=clock(.114)
                f=m.rng.uniform(410,1450)
                m.add(at+i*(.03 if name=='splash' else .11),np.sin(tau*f*(t+3*t*t))*np.sin(np.pi*t/.114)**4,.072,m.rng.uniform(-.62,.62))
        elif name=='quack':
            effect(.23,.13,lambda t:sum(np.sin(k*phase(294+121*np.sin(18*t)+12*np.sin(111*t)))/k**.5 for k in (1,2,3,4))*np.sin(t*np.pi/.23))
        elif name=='sniff':
            effect(.25,.07,lambda t:m.air(t,720,3300)*np.sin(t*np.pi/.25))
        elif name=='sneeze':
            effect(.62,.137,lambda t:(m.air(t,380,4200)+.82*np.sin(phase(490-522*t)))*np.exp(-4.36*t))
        elif name=='snap':m.clip(at,'step1',.42,.33,1.75)
        elif name=='party':
            effect(1.33,.063,lambda t:m.air(t,460,6900)*np.exp(-2*t))
            for i in range(18):
                m.clip(at+i*.059,'step2',.12,np.sin(i)*.68,m.rng.uniform(.8,1.8))
        else:m.play(at,name)
    m.bus[:480]*=np.linspace(0,1,480)[:,None]
    m.save(path)

from math import sin
if __name__=='__main__':
    from pathlib import Path
    from concurrent.futures import ProcessPoolExecutor
    root=Path('build/scooter')
    root.mkdir(exist_ok=True,parents=True)
    with ProcessPoolExecutor(3) as pool:
        list(pool.map(score,range(12),[root/f's{i:02}.wav' for i in range(12)]))
