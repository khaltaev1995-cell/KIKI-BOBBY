from orchestra import Mixer,R,np
from math import pi
mix=Mixer(25)
def texture(at,d,lo,hi,v,pan=0):
    x=np.arange(round(d*R))/R
    mix.add(at,mix.air(x,lo,hi)*np.sin(pi*x/d)**1.5,v,pan)
def whistle(at,d,f,b,v):
    t=np.arange(round(R*d))/R
    mix.add(at,np.sin(2*pi*(t*f+(b-f)*t*t/(2*d)))*np.sin(pi*t/d)**1.3,v)
for i in range(96):
    t=i*.25
    if 16.2<t<17.73 or 19.65<t<22.15: continue
    chord=[[48,64,67,72,76],[45,64,69,72,76],[41,65,69,72,77],[43,62,67,71,74]][(i//8)%4]
    if i%4==0:mix.note(t,chord[0],.145,-.08,True)
    if i%4==2:
        for n in chord[1:4]:mix.note(t,n,.048,.3)
    n=[3,2,1,0,2,3,4,0,4,0,3,2,1,0,2,0][i%16]
    if n:mix.note(t,chord[n],.097,-.2)
    if 11.5<t<16.2:texture(t,.09,4300,7900,.018)
for a,b in [(.2,3.37),(11.56,15.65)]:
    for i,at in enumerate(np.arange(a,b,.1667)):
        mix.clip(at,'step'+str(i%3),.19,(at/4-.5) if a<1 else -.22,1.08+.14*(i%2))
mix.play(.04,'bell')
mix.play(3.28,'zip')
texture(3.27,5.2,65,450,.047)
texture(3.44,2.49,330,3800,.033)
whistle(3.56,1.92,140,468,.038)
mix.clip(5.86,'giggle',.26,.14,1.08)
texture(7.14,3.98,80,510,.049)
texture(7.25,1.32,350,2600,.04)
whistle(7.2,1.16,540,121,.044)
mix.play(8.47,'bell')
for a in (10,10.36):
    texture(a-.05,.21,50,340,.079)
    mix.clip(a,'step0',.2,0,.67)
for j in range(8):
    texture(11.12+j*1.7,2.6,380,3600,.019,(-1)**j*.42)
mix.play(11.59,'pop')
mix.play(15.55,'boing')
whistle(15.74,.78,390,1180,.084)
whistle(16.55,.84,1180,169,.076)
for at,vol in [(17.27,1),(18.68,.32),(19.22,.32),(20.06,1.15),(21.7,.7),(22.6,.31),(23.64,.29)]:
    texture(at,.42,100,1600,.125*vol)
    texture(at+.08,.75,1100,8700,.06*vol)
    for i in range(11):
        f=mix.rng.uniform(290,1160)
        whistle(at+mix.rng.uniform(0,.62),.067,f,f*1.65,.047*vol)
texture(19.64,2.49,140,2400,.07)
for at in (22.32,22.54):
    whistle(at,.17,1030,610,.143)
    whistle(at,.17,1970,1150,.044)
mix.clip(23.06,'giggle',.4,.12)
for i,n in enumerate([60,64,67,72,84]):
    mix.note(23.98+.103*i,n,.18)
mix.save('build/trip.wav')
