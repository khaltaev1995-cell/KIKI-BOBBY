"""Stereo cartoon cues. Pan ranges from -1 (left) to +1 (right)."""
import numpy as np
import wave
rate=48000
mix=np.zeros((rate*5,2))
rng=np.random.default_rng(27)

def cue(t,duration,freq,end,volume,pan=0,noise=0,wobble=0):
    start=round(rate*t)
    x=np.arange(round(rate*duration))/rate
    phase=2*np.pi*(x*freq+(end-freq)*x*x/(2*duration)+wobble*np.sin(51*x)*np.exp(-4*x))
    y=np.sin(phase)+.28*np.sin(2*phase)+.17*np.sin(3*phase)
    if noise:
        y=(1-noise)*y+noise*np.convolve(rng.normal(size=len(x)),np.ones(24)/5,mode='same')
    y*=volume*np.sin(np.pi*x/duration)**.7
    mix[start:start+len(x)]+=y[:,None]*np.sqrt([(1-pan)/2,(1+pan)/2])

if __name__ == "__main__":
    for i,f in enumerate([523,659,784]):
        cue(.04+i*.126,.16,f,f*.98,.18,.3)
    cue(.6,.26,190,640,.19,-.3,.81)
    for i in range(11):
        cue(.77+.165*i-.003*i*i,.085,172,61,.29,-.28,.24)
        if i%2==0:
            f=[330,392,494,587,659,784][i//2]
            cue(.78+.165*i-.003*i*i,.13,f,f*.96,.13)
    cue(2.38,.119,224,37,.69,.14,.23)
    cue(2.406,.83,445,92,.37,.12,wobble=3.6)
    cue(2.54,.42,770,161,.14,-.4,.72)
    cue(3.212,.11,173,41,.32,-.48,.17)
    for i in range(5):
        cue(3.28+i*.14,.24,1320+i%3*330,1300+i%3*330,.103,(-1)**i*.5)
    for i in range(5):
        cue(4.105+i*.17,.154,755+i%2*140,408,.21,.42,.045,.16)
    cue(4.73,.26,377,128,.18,-.4)
    with wave.open('build/cut.wav','wb') as out:
        out.setparams((2,2,rate,0,'NONE',''))
        out.writeframes((np.tanh(mix*1.45)*31000).astype('<i2').tobytes())
