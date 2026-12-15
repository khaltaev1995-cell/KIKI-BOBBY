from orchestra import Mixer,R,np
s=Mixer(11)
def sand(at,d,v,pan):
    x=np.arange(round(d*R))/R
    s.add(at,s.air(x,180,2800)*np.sin(np.pi*x/d)**1.2,v,pan)
for i in range(6):
    sand(i*1.83,2.68,.023,.45*(-1)**i)
for a,b,step,pan,pitch in [(0,1.1,.3,.45,1.2),(2.31,4.98,.15,.53,1.3),
                          (2.77,6.68,.18,-.53,.8),(9.52,10.56,.15,-.24,1.1)]:
    for i,t in enumerate(np.arange(a,b,step)):
        if pitch==.8 and 4.16<t<4.77:continue
        sand(t,.087,.065,pan)
        s.clip(t,'step'+str(i%3),.12,pan,pitch)
for t in [1.28,1.63,2.28,4.79,5.86,7.51,8.45,10.4,10.57]:
    s.clip(t,'step1',.22,0,.76)
    sand(t,.18,.105,0)
for t in [1.64,4.97,6.64,7.22,9.41]:
    sand(t,.41,.091,-.15)
s.clip(2.19,'giggle',.18,.5,1.15)
s.clip(8.21,'giggle',.34,-.42,1.11)
s.clip(10.38,'giggle',.27,.42,.8)
s.save('build/chase5.wav')
