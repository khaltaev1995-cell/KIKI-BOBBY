from orchestra import Mixer,R,np,tau
s=Mixer(20)
for j in range(10):
    t=np.arange(R*3)/R
    s.add(j*2,s.air(t,240,3600)*np.sin(t*np.pi/3)**2,.037,.33*(-1)**j)
for i in range(90):
    a=i*.22
    if 6.68<a<7.45 or 13.11<a<13.8:continue
    n=[50,55,47,52,50,55,57,54][i//8%8]
    if i%2==0:
        s.note(a,n,.117,-.21,True)
        t=np.arange(R//6)/R
        s.add(a,np.sin(tau*(112*t-190*t*t))*np.exp(-26*t),.19)
    if i%8 in [0,2,3,5,6]:s.note(a,n+[24,0,28,31,0,33,31,0][i%8],.092,.23)
    t=np.arange(R//12)/R
    s.add(a,s.air(t,3800,9700)*np.exp(-43*t),.049)
for a in [.19,.42,2.57,2.77,4.54,9.81,11.64,15.21,18.86,19.12]:
    t=np.arange(R)/R
    s.add(a,sum(np.sin(tau*t*f) for f in [1319,1976,2660])*(1-np.exp(-1700*t))*np.exp(-7*t),.076,np.sin(a)*.5)
for a in [1,2.1,3.67,5.1,6.84,9.15,12.68,14.28,16.87]:
    t=np.arange(R*3//4)/R
    s.add(a,s.air(t,250,2400)*np.sin(t*np.pi/.75)**2,.087)
for a,p,r in [(2.69,-.24,1.25),(4.35,.3,1),(14.94,-.4,1.29),(17,.32,.94),(17.53,-.4,1.17)]:s.clip(a,'giggle',.26,p,r)
for a in [6.92,13.58]:s.clip(a,'bounce',.34,0,1.38)
for j in range(6):s.note(6.94+j*.11,69+2*j,.125)
s.save('build/ride.wav')
