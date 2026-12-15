from orchestra import Mixer,R,np,tau
s=Mixer(20)
for i in range(64):
    a=i*.305
    if 9.24<a<12 or 13<a<15.8:continue
    n=[60,64,67,72,71,67,64,62,65,69,72,76,74,72,69,65][i%16]
    s.note(a,n,.093,.2)
    if i%2==0:s.note(a,36+[0,5,7,0][i//8%4],.1,-.22,True)
for j in range(17):s.clip(j*.24,'step'+str(j%2),.25,.3*(-1)**j,1.18)
for a in [3.31,3.79]:
    t=np.arange(R)/R
    s.add(a,sum(np.sin(tau*f*t)*np.exp(-5*t) for f in [810,1215,2025])*(1-np.exp(-600*t)),.096)
for i in range(15):
    t=np.arange(int(R*.135))/R
    s.add(6.98+i*.15,s.air(t,1500,6100)*np.sin(np.pi*t/.135)**2,.051,.5*(-1)**i)
for a in (9.86,11.32):
    s.clip(a,'step0',.43,0,.8)
    for i,n in enumerate([76,79,84]):s.note(a+.07+i*.08,n,.16)
for a in (1.7,13.24,14.54,18.04):s.clip(a,'bounce',.28,0,1.29)
for a,v,p,r in [(5.54,.13,-.3,1.32),(13.91,.17,-.35,1.22),(15.73,.34,.4,.91),(16.02,.32,-.4,1.19),(17.97,.3,-.4,1.23),(18.36,.28,.4,.99)]:s.clip(a,'giggle',v,p,r)
s.note(19.55,84,.16)
s.save('build/school.wav')
