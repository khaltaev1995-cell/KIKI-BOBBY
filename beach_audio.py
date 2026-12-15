from soundtrack import Score,chirrup
from orchestra import np,R
s=Score(25)
def surf(a,d,v,pan=0):
    x=np.arange(round(R*d))/R
    s.add(a,s.air(x,140,3900)*np.sin(np.pi*x/d)**1.5,v,pan)
def quack(at,f):
    x=np.arange(round(R*.25))/R
    phase=2*np.pi*f*(x+.013*np.sin(15*x))
    s.add(at,np.tanh(2*np.sin(phase)+.7*np.sin(2*phase))*np.sin(4*np.pi*x)**2,.20,.15)
def splash(at):
    surf(at,.32,.123);surf(at+.08,.65,.06)
    for i in range(10):
        f=s.rng.uniform(350,1100)
        x=np.arange(4000)/R
        s.add(at+.05*i,np.sin(2*np.pi*f*x*(1+4*x))*np.sin(np.pi*x*12),.035,s.rng.uniform(-1,1))
for i in range(12):surf(i*2,2.93,.015,(-1)**i*.6)
for i in range(100):
    at=i*.25
    if 5.3<at<8.2 or 12.3<at<18.1 or 21.5<at<22.4:continue
    root=[48,45,41,43][i//8%4]
    if i%4==0:s.note(at,root,.17,-.14,True)
    if i%4==2:
        for n in [7,15 if root==45 else 16,19]:s.note(at,root+n,.071,.28)
    if i%2:surf(at,.068,.017,.35)
for at in [0,3.06,10.57,18.25,22.52]:s.motif(at,.167)
for at in [1.7,6.22,9.45,19.76]:s.bobby(at,at>12)
for i,t in enumerate([.60,1.62,2.59,3.48,4.26,21.98]):
    s.play(t-.02,'pop')
    s.clip(t,'step1',.17,(-1)**(i+1)*.4,.7)
s.play(4.53,'zip')
for t in [5.49,8,14.05,17.01,18.29]:splash(t)
chirrup(s,7.24,.85)
s.play(8.49,'zip')
s.play(9.34,'boing')
for t in [9.72,10.05,18.84,19.2,23.85,24.17]:quack(t,720 if t<11 or t>23 else 190)
for t in [10.77,11.67,22.86]:s.clip(t,'giggle',.31,.48,1.09)
surf(12.12,.68,.058)
surf(12.85,.25,.14)
s.play(12.91,'zip')
chirrup(s,14.81,.78)
for i,n in enumerate([43,47,50,55,59,62,67,71]):
    s.voice(15.35+i*.17,n,.36,.135,'reed')
surf(15.62,2.58,.088)
quack(16.32,156);quack(16.66,160)
s.chord(18.23,[48,55,64,69],2.6)
s.play(21.41,'zip')
s.play(22.05,'oops')
for i,k in enumerate([48,55,60,64,67,72,84]):s.voice(24.32+i*.044,k,.38,.094,'bell')
s.save('build/beach.wav')
