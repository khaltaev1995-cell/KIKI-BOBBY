from orchestra import Mixer,R,np
s=Mixer(9)
def rustle(at,d,v,pan,lo=280,hi=3200):
    x=np.arange(round(d*R))/R
    s.add(at,s.air(x,lo,hi)*np.sin(np.pi*x/d)**1.65,v,pan)
for i in range(5):rustle(i*1.85,2.9,.027,(-1)**i*.55)
for i in range(14):
    rustle(.87+.225*i,.21,.067,-.8+.11*i)
for i in range(8):
    s.clip(.22*i,'step'+str(i%3),.15,-.46,1.23)
for i in range(3):
    for j in range(2):s.clip(4.15+i*1.52+.1*j,'step1',.24,.28,1.7+.22*j)
rustle(2.45,.34,.145,-.19)
rustle(4.52,.71,.083,.32)
s.clip(5.35,'step2',.3,.24,.78)
s.clip(5.67,'step0',.22,.26,.71)
for i in range(9):rustle(5.75+i*.3,.24,.053,.59)
s.clip(7.13,'giggle',.26,-.48,1.16)
s.clip(8.13,'giggle',.23,-.37,1.09)
s.save('build/hat.wav')
