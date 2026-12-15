import numpy as np
import wave
rate=48000
mix=np.zeros(rate*5)
def chirp(at,d,a,b,volume):
    x=np.arange(round(rate*d))/rate
    p=2*np.pi*(x*a+(b-a)*x*x/(2*d))
    i=round(at*rate)
    mix[i:i+len(x)]+=volume*np.sin(np.pi*x/d)*(
        np.sin(p)+.36*np.sin(2*p)+.23*np.sin(3*p))
for i,n in enumerate([392,523,659,523,440,587,698,587]):
    chirp(i*.23,.14,n,n*.98,.13)
chirp(2.19,.37,182,981,.18)
for t in [2.64,3.07]:
    chirp(t,.21,370,198,.33)
    chirp(t,.19,373,210,.17)
chirp(3.05,.13,130,43,.23)
for j in range(6):
    chirp(3.65+j*.184,.139,820+j%2*100,530,.15)
with wave.open('build/prank.wav','wb') as f:
    f.setparams((1,2,rate,0,'NONE',''))
    f.writeframes((mix*28000).astype('<i2').tobytes())
