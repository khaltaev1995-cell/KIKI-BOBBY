from orchestra import Mixer,R,np
s=Mixer(8)
def swoop(time,length,pan,gain):
    t=np.arange(round(length*R))/R
    s.add(time,s.air(t,200,4300)*np.sin(np.pi*t/length)**2,gain,pan)
for i in range(4):swoop(i*1.9,2.2,.16*(-1)**i,.022)
for at in [0,.24,.5,.78,1.01,1.9,2.26,2.6,5.93,6.21,6.45,7.51,7.75]:
    swoop(at,.22,.35,.065)
for at in [.44,1.48,2.24,2.42,3.14,3.39,4.48,5.29,5.39,6.23]:
    s.clip(at,'step'+str(int(at*10)%3),.27,.1,1.31 if at<3 else .87)
for at in [2.34,5.48]:swoop(at,.53,.32,.14)
s.clip(4.56,'giggle',.24,.09,1.15)
s.clip(6.31,'giggle',.31,-.4,1.08)
s.save('build/reactions.wav')
