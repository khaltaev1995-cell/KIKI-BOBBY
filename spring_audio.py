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
for i in range(14):
    chirp(.24*i-.006*i*i,.092,170,68,.17)
for i in range(12):
    f=[392,494,587,659][i%4]
    chirp(i*.18,.12,f,f*.97,.09)
chirp(2.39,.13,240,40,.46)
chirp(2.43,.64,800,158,.2)
for i in range(6):
    chirp(2.48+i*.105,.098,320+i*40,640-i*70,.12)
for i in range(9):
    chirp(3.26+i*.18,.128,970+(i%3)*210,810,.115)
    chirp(3.32+i*.18,.125,470,316,.11)
with wave.open('build/spring.wav','wb') as f:
    f.setparams((1,2,rate,0,'NONE',''))
    f.writeframes((mix*28000).astype('<i2').tobytes())
