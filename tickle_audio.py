from soundtrack import Score,chirrup
from orchestra import np,R
s=Score(25)
def breath(t,d,volume,low,high,pan):
    x=np.arange(round(R*d))/R
    s.add(t,s.air(x,low,high)*np.sin(np.pi*x/d)**1.4,volume,pan)
def sneeze(t,pitch,pan):
    breath(t,.18,.16,650,5900,pan)
    breath(t+.065,.48,.103,370,2840,pan)
    x=np.arange(round(.37*R))/R
    a=2*np.pi*pitch*(x-.86*x*x)
    y=np.sin(a)+.33*np.sin(3*a)+.24*np.sin(4*a)
    s.add(t,y*np.sin(np.pi*x/.37)**1.6,.3,pan)
def flutter(t,d,pan):
    x=np.arange(round(R*d))/R
    s.add(t,s.air(x,1700,7100)*np.sin(16*x)**6*np.sin(np.pi*x/d),.052,pan)
for t in (0,2.02,13.15,21.45):
    flutter(t,1.9,-.22)
for i in range(100):
    t=i/4
    if 5.98<t<6.99 or 9.3<t<13.71 or 18.68<t<21.7 or t>24.35:continue
    n=(48,45,41,43)[i//8%4]
    if i%4==0:s.note(t,n,.173,-.12,True)
    if i%4==2:
        for k in [7,15 if n==45 else 16]:s.note(t,n+k,.1,.16)
for t in (0,2.38,7.48,15.89):s.motif(t,.168)
for t in (1.28,4.43,13.61,18.03):s.bobby(t)
for t in [.51,1.97,4.92,5.25,13.12,13.46,17.43,17.78,22.92,23.18]:
    s.voice(t,81,.09,.055,'bell')
for t in (4.23,17.14,22.58):s.play(t,'bell')
for t in [5.72,9.52,10.8,19.69]:
    high=t>19
    breath(t,.67,.057,620,3050,.28 if high else -.3)
    s.voice(t,71 if high else 56,.61,.14,'reed',.28 if high else -.3,-.38)
breath(11.36,.68,.07,480,3200,-.2)
s.voice(11.31,62,.72,.145,'reed',-.25,-.28)
sneeze(12.39,456,-.24)
sneeze(21,725,.3)
s.play(12.61,'zip')
s.play(13.35,'step')
for t in (8.04,8.7,23.42):s.clip(t,'giggle',.37,.3,1.12)
chirrup(s,3.42,.95)
chirrup(s,15.29,.8)
s.play(6.77,'oops')
s.play(19.6,'oops')
s.voice(20.13,49,.34,.16,'reed')
for i,k in enumerate([72,76,79,84,88,91]):
    s.voice(21.41+i*.25,k,.55,.124,'bell',-.37)
s.voice(24.21,56,.64,.17,'reed',-.3,-.4)
s.save('build/tickle.wav')
