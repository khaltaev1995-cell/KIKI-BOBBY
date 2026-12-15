from orchestra import Mixer,R,np,tau
s=Mixer(20)
def sound(a,d,v,p,fn):
    t=np.arange(round(d*R))/R
    s.add(a,fn(t)*np.minimum(1,t*60)*np.minimum(1,(d-t)*18),v,p)
def zipby(a,d,p):
    sound(a,d,.12,p,lambda t:s.air(t,240,3700)*np.sin(np.pi*t/d)**2)
def tone(f):return np.sin(tau*np.cumsum(f)/R)
for i in range(2):
    def motor(t):
        f=72+21*np.sin(4*t+i)+19*i+13*np.sin(7*t)
        return (.6*tone(f)+.35*tone(f*2)+.4*s.air(t,60,210))*np.interp(t,[0,4.6,5.1,7.3,8,16.6,18],[1,1,1-i,1-i,1,1,0])
    sound(0,18,.068,i-.5,motor)
for j in range(100):
    a=j*.2
    if 6.27<a<7.36 or 13.75<a<14.35 or 15.9<a<16.55:continue
    root=[45,45,41,43,45,40,41,43,45,47,48,50,52][j//8]
    if j%2==0:
        s.note(a,root+(12 if j%4 else 0),.122,0,True)
        sound(a,.16,.26,0,lambda t:np.sin(tau*(112*t-211*t*t))*np.exp(-22*t))
    if j%4==2:sound(a,.13,.092,.22,lambda t:s.air(t,750,4400)*np.exp(-24*t))
    sound(a,.06,.036,-.22,lambda t:s.air(t,5300,10500)*np.exp(-54*t))
    if j%8 in (0,2,3,5,6):s.note(a,root+[24,0,31,27,0,24,34,0][j%8],.087,.19)
for a in [.12,1.57,2.53,3.12,3.52,5.51,7.41,8.64,9.66,10.53,11.39,12.64,14.16,16.57]:zipby(a,.48,.3*np.cos(a))
sound(4.58,.74,.09,.32,lambda t:tone(990-530*t+71*np.sin(57*t))*np.sin(np.pi*t/.74))
for a,n in [(6.48,68),(6.67,56),(7.29,81),(16.56,72),(16.72,76),(16.88,79),(17,84)]:s.note(a,n,.19)
sound(12.66,.88,.11,.14,lambda t:tone(200+270*t+65*np.sin(49*t)))
s.clip(14.17,'bounce',.5,.2,1.31)
s.clip(15.08,'step1',.46,.48,1.18)
sound(15.1,2.7,.041,.45,lambda t:s.air(t,300,1350)*(.6+.4*np.cos(122*t)))
for a,p,r in [(4.74,.3,.97),(5.68,-.27,1.27),(17.96,.34,1.22),(18.72,-.3,.96)]:s.clip(a,'giggle',.28,p,r)
s.save('build/race.wav')
