"""Short orchestral phrases for Kiki and Bobby. Times in seconds, MIDI pitches."""
import numpy as np
from orchestra import Mixer,R
from kiki_voice import chirrup,purr

class Score(Mixer):
    def voice(self,at,key,d,v,kind='reed',pan=.15,bend=0):
        x=np.arange(round(R*d))/R
        f=440*2**((key-69)/12)
        phase=2*np.pi*f*(x+.00011*np.sin(33*x)*np.minimum(x*6,1)
                          +bend*.055*(1-np.exp(-x/.055)))
        tail=np.clip((d-x)/min(.115,.42*d),0,1)
        if kind=='reed':
            a=(1-np.exp(-68*x))*tail**1.5
            y=np.sin(phase)+.12*np.sin(2*phase)+.31*np.sin(3*phase)+.053*np.sin(5*phase)
            y+=.023*self.air(x,600,3200)
        elif kind=='strings':
            a=(1-np.exp(-9*x))*np.minimum(1,(d-x)/.31)**1.5
            y=sum(np.sin(k*phase)*np.cos(k*f*.014*x)/k**1.48 for k in range(1,9))
        else:
            a=(1-np.exp(-560*x))*np.exp(-5*x)*tail
            y=np.sin(phase)+.35*np.sin(2.003*phase)*np.exp(-4*x)+.21*np.sin(5.18*phase)*np.exp(-9*x)
        self.add(at,y*a,v,pan)

    def motif(self,at,unit,base=72):
        # Short-short-long, with the last note landing on the sixth.
        for i,(step,key,length) in enumerate([(0,4,.8),(1,7,.78),(2,9,1.5),(4,7,.75),(5,4,1.9)]):
            t=at+step*unit
            self.voice(t,base+key,length*unit,.115,'reed',-.28,-.022)
            self.voice(t+.009,base+key,.49,.085,'bell',.34)
            if i in (0,2,4): self.note(t,base+key-12,.083,-.44)

    def bobby(self,at,major=False):
        for offset,key,length in [(0,57,.28),(.27,55,.24),(.5,52 if major else 53,.51)]:
            self.voice(at+offset,key,length,.142,'reed',.25,.056)
    def chord(self,t,notes,d):
        for i,key in enumerate(notes):
            self.voice(t+i*.009,key,d,.047,'strings',(-1)**i*.56)

def music():
    s=Score(7)
    s.motif(.035,.156)
    for t,k in [(0,48),(.47,55),(1,45),(1.38,52),(1.84,43),(2.34,38),(4.14,43),(4.72,50),(5.15,48),(5.64,55),(6.15,48)]:
        s.note(t,k,.184,-.08,True)
    for t,k in [(1.03,72),(1.18,76),(1.36,81),(1.91,74),(2.02,71)]:
        s.voice(t,k,.38,.127,'bell')
    s.chord(2.32,[50,57,60,65],1.18)
    s.bobby(2.34)
    s.chord(3.93,[53,59,62,69],1.32)
    for i,k in enumerate([62,65,67,71,74]):
        s.voice(4.04+.176*i,k,.52,.091,'bell',-.38+i*.18)
    s.chord(5.13,[48,55,64,69,74],1.72)
    s.bobby(5.15,True)
    s.motif(5.15,.148)
    for i,k in enumerate([60,67,72,76,84]):
        s.voice(6.18+i*.026,k,.69,.089,'bell')
    # Early and diffuse room reflections on instruments only.
    dry=s.bus.copy()
    for n in range(36):
        delay=.028+n*.011+s.rng.uniform(0,.009)
        k=int(delay*R)
        s.bus[k:]+=dry[:-k,::(-1 if n%2 else 1)]*(.095*np.exp(-6*delay))
    return s

if __name__=='__main__':
    s=music()
    s.save('build/theme.wav')
    chirrup(s,.38,.96)
    s.play(1.43,'zip')
    s.clip(2,'step1',.19,-.45,.84)
    chirrup(s,3.42,.76)
    s.play(4.3,'zip')
    s.clip(5.12,'step2',.19,.28,.98)
    purr(s,5.28,1.64)
    s.clip(6.39,'giggle',.33,-.23,1.1)
    s.save('build/scene.wav')
