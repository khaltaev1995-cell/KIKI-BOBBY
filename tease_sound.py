"""No electronic stings; filtered surf, cloth and recorded giggles."""
from orchestra import Mixer,R,np
s=Mixer(7)
def rustle(a,d,v,low,high,pan):
    x=np.arange(round(d*R))/R
    s.add(a,s.air(x,low,high)*np.sin(np.pi*x/d)**1.5,v,pan)
for i in range(4):rustle(i*1.8,2.64,.027,220,4200,.46*(-1)**i)
s.clip(1.52,'giggle',.31,.35,1.07)
rustle(.74,.39,.066,280,1050,.38)
rustle(2.94,.57,.058,240,1350,-.25)
rustle(3.48,.48,.123,190,2600,.16)
rustle(3.8,.24,.074,900,3600,.3)
s.clip(4.01,'step2',.115,.2,1.26)
rustle(5.55,.18,.045,500,2600,-.25)
s.clip(6.19,'giggle',.32,.39,1.09)
s.clip(6.31,'giggle',.2,-.45,.9)
s.save('build/tease.wav')
