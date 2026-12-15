"""Kiki's two-note chirrup, small purr and giggle."""
import numpy as np
from orchestra import Mixer, R
from scipy.signal import iirpeak,lfilter

def chirrup(mix,at,pitch=1):
    for dt,d,base,span in [(0,.153,420,160),(.15,.32,540,240)]:
        u=np.arange(round(R*d))/R/d
        f=pitch*(base+span*np.sin(u*2.6)-128*u+6*np.sin(34*u))
        a=2*np.pi*np.cumsum(f)/R
        raw=sum(np.sin(n*a)/n for n in range(1,11))
        y=.55*raw+sum(lfilter(*iirpeak(v,4,fs=R),raw) for v in (965,2390))
        mix.add(at+dt,y*np.sin(np.pi*u)**.84,.15,-.3)

def purr(mix,at,d):
    x=np.arange(round(R*d))/R
    y=mix.air(x,85,300)*(.7+.3*np.sin(2*np.pi*26*x))
    mix.add(at,y*np.sin(np.pi*x/d)**2,.043,-.35)

if __name__=='__main__':
    mix=Mixer(7)
    for i,n in enumerate([72,76,79,84,79,76,72,67]):
        mix.note(.05+i*.183,n,.104)
    chirrup(mix,.33)
    mix.play(1.43,'zip')
    mix.clip(2,'step1',.2,-.45,.84)
    mix.note(2.38,50,.22,.3,True)
    mix.note(2.66,65,.15,.3)
    mix.note(2.98,62,.12,.3)
    chirrup(mix,3.39,.76)
    mix.play(4.3,'zip')
    mix.clip(5.12,'step2',.19,.28,.98)
    for i,n in enumerate([60,64,67,72,76,79,84,88]):
        mix.note(5.24+i*.095,n,.14)
    purr(mix,5.28,1.64)
    mix.clip(6.39,'giggle',.33,-.23,1.1)
    mix.save('build/kiki.wav')
