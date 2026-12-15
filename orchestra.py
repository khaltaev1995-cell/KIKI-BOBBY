"""Seeded stereo Foley, pitched resonators and a small plucked ensemble."""
import wave
from pathlib import Path
from functools import lru_cache
from scipy.io.wavfile import read

@lru_cache(maxsize=16)
def sample(name):
    rate,y=read(Path(__file__).parent/"audio"/(name+".wav"))
    y=y.astype(float)
    return rate,y/max(1,abs(y).max())
import numpy as np
from scipy.signal import butter,sosfilt,iirpeak,lfilter
R=48000
tau=2*np.pi

class Mixer:
    def __init__(self,seconds):
        self.rng=np.random.default_rng(81)
        self.bus=np.zeros((round(seconds*R),2))

    def add(self,at,y,vol,pan=0):
        i=round(at*R)
        n=min(len(y),len(self.bus)-i)
        if n<=0:return
        p=np.broadcast_to(pan,len(y))[:n]
        self.bus[i:i+n]+=vol*y[:n,None]*np.sqrt(np.stack((1-p,1+p),axis=1)/2)

    def air(self,t,lo,hi):
        y=sosfilt(butter(2,[lo,hi],fs=R,btype='band',output='sos'),self.rng.normal(size=len(t)))
        return y/(y.std()+1e-9)

    def note(self,at,n,vol=.12,pan=0,bass=False):
        f=440*2**((n-69)/12)
        t=np.arange(round(R*.58))/R
        y=np.zeros_like(t)
        for ratio,level in ([(1,1),(2,.64),(3,.32),(4,.2)] if bass else [(1,1),(2,.16),(4.01,.32),(9.12,.12)]):
            y+=level*np.sin(tau*f*ratio*(t+.00017*(1-np.exp(-150*t))))*np.exp(-(7+ratio*2)*t)
        self.add(at,y*(1-np.exp(-480*t)),vol,pan)

    def clip(self,at,name,vol,pan,speed=1):
        rate,y=sample(name)
        positions=np.arange(0,len(y),rate*speed/R)
        self.add(at,np.interp(positions,np.arange(len(y)),y),vol,pan)

    def play(self,at,name):
        r=self.rng
        t=np.arange(R)/R
        if name=='step':
            f=r.uniform(115,165)
            y=.85*np.sin(tau*f*t)*np.exp(-43*t)+.38*self.air(t,180,770)*np.exp(-36*t)
            y+=.2*self.air(t,1100,3300)*np.exp(-85*t)
            y+=.21*np.sin(tau*440*t)*np.exp(-31*t)
            self.add(at,y*(1-np.exp(-1800*t)),.34,r.uniform(-.56,-.22))
        elif name=='zip':
            self.add(at,self.air(t,300,4000)*np.exp(-((t-.16)/.067)**2),.072,.67-1.3*np.minimum(1,t/.3))
        elif name=='bell':
            for n in (72,76,79):self.note(at+.052*(n-72)/4,n,.1,.35)
        elif name=='laugh':
            u=np.minimum(t/.147,1)
            f=r.uniform(415,475)+137*np.sin(u*np.pi)-114*u
            phase=tau*np.cumsum(f)/R
            source=sum(np.sin(k*phase)/k**.7 for k in range(1,14))
            source+=self.air(t,600,4200)*(.11+.42*np.exp(-42*t))
            voice=sum(lfilter(*iirpeak(v,q,fs=R),source) for v,q in [(820,3),(1550,6),(2850,9)])
            self.add(at,voice*np.sin(np.pi*u)**1.6,.22,.36)
        elif name in ('boing','pop','thump'):
            f={'boing':79,'pop':315,'thump':63}[name]
            phase=tau*f*(t+.047*(1-np.exp(-43*t))+.007*np.sin(55*t)*np.exp(-6*t))
            y=(np.sin(phase)+.54*np.sin(2*phase)+.23*np.sin(3*phase))*np.exp(-t*(9 if name=='boing' else 24))
            y+=.53*self.air(t,200,1600)*np.exp(-62*t)
            self.add(at,y*(1-np.exp(-1200*t)),.26)
        elif name=='roll':
            u=np.minimum(1,t/.97)
            y=(self.air(t,55,250)+.28*self.air(t,250,950))*(.75+.25*np.cos(t*65))
            self.add(at,y*np.sin(np.pi*u)**.7,.102,u-.86)
        elif name=='oops':
            f=196-96*np.minimum(t/.35,1)+3*np.sin(39*t)
            phase=tau*np.cumsum(f)/R
            y=sum(np.sin(k*phase)*a for k,a in enumerate([0,.72,.54,.44,.27,.11,.1]))
            self.add(at,y*np.sin(np.pi*np.minimum(t/.44,1))**.6,.15,-.22)
        else:raise ValueError(name)

    def save(self,path):
        y=self.bus.copy()
        for delay,v in [(.031,.095),(.053,.07),(.097,.048),(.161,.026)]:
            n=round(delay*R)
            y[n:]+=v*self.bus[:-n,::-1]
        y[-960:]*=np.linspace(1,0,min(len(y),960))[:,None]
        with wave.open(str(path),'wb') as out:
            out.setparams((2,2,R,0,'NONE',''))
            out.writeframes((np.tanh(y*2.3)*30000).astype('<i2').tobytes())

def render(story,path):
    mix=Mixer(story['duration'])
    steps=0
    last_laugh=-1
    for at,name in sorted(story.get('sounds',[])):
        if name=='step':
            mix.clip(at,'step'+str(steps%3),.31,-.35 if steps<4 else -.5+.18*(steps-4),.9+.08*(steps%3))
            steps+=1
        elif name=='laugh':
            if at-last_laugh>.56:
                mix.clip(at,'giggle',.36,.35,1.06)
                last_laugh=at
        elif name=='thump':
            mix.clip(at,'bounce',.43,.08,.84)
        else:
            mix.play(at,name)
    for at,n in story.get('music',[]):
        mix.note(at,n,.17 if n<55 else .115,-.15 if n<55 else .18,n<55)
    mix.save(path)
