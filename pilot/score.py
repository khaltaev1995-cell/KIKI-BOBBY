import numpy as np
from scipy.io.wavfile import write
R=44100
out=np.zeros(R*25)
def tone(t,f,d,a,b=0,k=4):
 i=int(t*R);x=np.arange(min(int(d*R),len(out)-i))/R
 p=6.283185*(f*x+b*x*x/d/2)
 out[i:i+len(x)]+=a*np.minimum(1,x*180)*np.exp(-k*x/d)*np.minimum(1,(d-x)*100)*(np.sin(p)+.19*np.sin(2*p)+.08*np.sin(3*p))
def hz(n):return 440*2**((n-69)/12)
from scipy.signal import butter,sosfilt
rng=np.random.default_rng(45)
def hiss(t,d,a,l,h):
 x=np.arange(int(R*d))/R;i=int(t*R)
 out[i:i+len(x)]+=a*np.sin(np.pi*x/d)*sosfilt(butter(2,[l,h],fs=R,output='sos',btype='bandpass'),rng.normal(size=len(x)))
def slide(t,d,a,f,g):
 x=np.arange(int(d*R))/R;i=int(t*R)
 phase=2*np.pi*(x*f+(g-f)*x*x/(2*d)+.07*np.sin(38*x))
 out[i:i+len(x)]+=a*(np.sin(phase)+.29*np.sin(phase*2)+.17*np.sin(phase*3))*np.sin(np.pi*x/d)**.5
for i in range(160):
 t=i*.15625
 if 17.4<t<21.5 or 3.4<t<4.1:continue
 base=[50,55,57,50,47,52,57,50][i//8%8]
 if i%4==0:tone(t,hz(base-12),.29,.19,0,3)
 if i%4==2:
  for n in (0,7,16):tone(t,hz(base+n),.1,.066)
 if i%8 in [0,1,2,4,6] and (t<3 or 8.9<t<13.5 or t>22.8):
  n=[74,78,81,83,86,81,78,76,76,79,83,85,88,81,73,69][i%16]
  tone(t,hz(n),.18,.085,-8,3)
for a,b in [(0,2.5),(9,10.8),(11.6,13.4),(23,24.8)]:
 for t in np.arange(a,b,.149):
  hiss(t,.07,.115,300,2400);tone(t,160,.08,.115,-85)
for t in [.2,.5,1.62,9,11.64,23.08,23.42]:
 slide(t,.09,.17,235,430);slide(t+.085,.135,.18,430,145);hiss(t,.165,.135,230,950)
slide(2.42,.54,.135,460,1480);slide(3,.51,.125,1480,295)
for t in [3.51,21.45]:
 tone(t,230,.31,.33,-190);tone(t,95,.2,.25,-40);hiss(t,.12,.19,250,3200)
for t in [3.91,6.14,21.97]:
 slide(t,.29,.13,190,425);tone(t+.32,1180,.35,.085)
for t in [7.56,10.87]:
 slide(t,.11,.16,500,1230);tone(t+.11,1320,.27,.12)
for t in [10.68,13.32]:slide(t,.29,.11,1130,330);hiss(t,.27,.11,2000,6000)
for t in [15.48,16.1,16.6,17.05,17.46]:
 hiss(t,.14,.19,600,3800);slide(t,.12,.065,630,980)
for t,d in [(17.78,.31),(18.23,.61)]:
 slide(t,d,.15,195,495);hiss(t,d,.145,500,3100)
hiss(18.99,.19,.46,1200,9000);hiss(19.09,.47,.34,400,5200);slide(19.04,.38,.24,550,98)
slide(19.28,.84,.095,580,1590);slide(20.23,1.2,.099,1590,240)
for j in range(4):tone(24.33+j*.116,hz([74,78,81,86][j]),.32,.14)
write('score.wav',R,(np.tanh(out*1.9)*31000).astype('int16'))
