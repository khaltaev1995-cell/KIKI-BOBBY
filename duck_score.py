"""Plucked strings, a soft wooden marimba, sea wash and foley on the same clock."""
from orchestra import Mixer, R, np, tau
from movement import Move


def score(story, output):
    b=story['beats']
    m=Mixer(story['duration'])

    def time(d):
        return np.arange(round(d*R))/R

    def sweep(at,d,vol,pan=0,band=(280,2900)):
        u=time(d)
        env=np.sin(np.pi*u/d)**2
        m.add(at,m.air(u,*band)*env,vol,pan)

    def wood(at,n,vol=.17,pan=0):
        f=440*2**((n-69)/12)
        u=time(.66)
        y=sum(level*np.sin(tau*r*f*u)*np.exp(-decay*u)
              for r,level,decay in [(1,1,7),(3.98,.34,24),(6.94,.11,45)])
        m.add(at,y*(1-np.exp(-970*u)),vol,pan)

    def plop(at,f,pan):
        u=time(.29)
        v=tau*f*(u-.031*(1-np.exp(-26*u)))
        m.add(at,(np.sin(v)+.22*np.sin(2*v))*(1-np.exp(-410*u))*np.exp(-19*u),.31,pan)

    def quack(at,pan):
        u=time(.19)
        phase=tau*np.cumsum(304+85*np.sin(23*u)+14*np.sin(133*u))/R
        y=sum(a*np.sin(phase*i) for i,a in enumerate([0,.23,.48,.46,.21,.16,.07]))
        m.add(at,(y+.09*m.air(u,550,2150))*np.sin(np.pi*u/.19)**1.5,.175,pan)

    # Deliberate rests for guessing, crab reveal and duck reveal.
    u=time(story['duration'])
    for side in [-.68,.68]:
        env=(.57+.28*np.sin(1.9*u+side)+.15*np.sin(3*u))*np.minimum(1,u*16)
        m.add(0,m.air(u,200,2200)*env,.019,side)
    # Two related phrases in F and a double-time chase.
    bars=[(41, [72,76,77,0,81,0,77,0]), (46,[74,0,77,79,77,0,74,0]),
          (43,[70,0,74,77,79,0,0,0]), (48,[72,0,67,0,0,0,0,0]),
          (41,[0,65,69,72,77,0,76,72]),(46,[74,0,70,0,0,0,0,0]),
          (48,[67,72,76,0,79,76,72,0]), (41,[69,72,77,81,79,77,72,69]),
          (43,[70,74,77,79,0,0,0,0]), (48,[0,0,72,76,79,0,84,0]),
          (41,[81,0,77,0,72,0,69,0])]
    for i,(root,seq) in enumerate(bars):
        for j,n in enumerate(seq):
            at=i*2+j*.25
            if 6.83<=at<8.21 or 11.2<=at<12.73 or 16.88<=at<18.37:
                continue
            if j in (0,4) or (i in (6,7,8) and j%2==0):
                m.note(at,root+(7 if j in (2,4) else 0),.133,-.14,True)
            if n:
                wood(at,n,.114 if j%2 else .152,.17)
            if j in (2,6) or (i in (6,7) and j%2==1):
                m.note(at,root+19,.077,-.43)
                sweep(at,.091,.025,.41,(4200,9500))
    quack(.09,.06)
    quack(.34,.06)
    for a,end,i,j in story['swaps']:
        sweep(a,end-a,.061,np.linspace(.48,-.48,len(time(end-a)))*np.sign(i-j))
        plop(end,495,(j-1)*.43)
    for at,name,speed,pan in [(b['hide'],'step0',.67,0),(b['choose'],'step1',.84,0),
                              (b['pop']+.65,'step2',1.12,-.12),(b['land'],'step0',.68,.35),
                              (b['home'],'step1',.99,0)]:
        m.clip(at,name,.42,pan,speed)
    plop(b['hide'],381,0)
    wood(b['choose'],65,.28)
    for j in range(3):
        m.clip(b['pop']-.58+j*.119,'step2',.11+j*.024,0,1.31)
    m.play(b['pop'],'boing')
    sweep(b['pop'],.45,.09,-.4)
    for a in [8.89,9.11,9.35]:
        m.clip(a,'step1',.25,-.26,1.83)
    for a,pan,speed in [(1.7,-.37,1.12),(9.03,-.27,1.16),(9.54,-.33,1.04),
                        (19.11,.37,1.25),(19.47,-.26,.98),(19.97,.16,1.12)]:
        m.clip(a,'giggle',.31,pan,speed)
    for i in range(6):
        a=b['tiptoe']+.13+i*.2
        m.clip(a,'step'+str(i%3),.27,.46,1.44)
    # Trigger impacts from half-stride crossings, including acceleration.
    motion=Move(b['run'],b['land'],0,0,.145)
    for stride,pan,pitch in [(143,.08,.86),(138,-.46,1.23),(95,.58,1.65)]:
        prev=0
        for frame in range(round(b['run']*24),round(b['land']*24)):
            a=frame/24
            count=int(2*1550*motion.fraction(a)/stride)
            if count>prev and not (stride==95 and a>=b['spring'] or
                                   stride==143 and 14.09<a<14.7 or
                                   stride==138 and 16.03<a<16.67):
                m.clip(a,'step'+str(count%3),.135,pan,pitch)
            prev=count
    sweep(b['spring']-.08,.59,.081,.39)
    for i,n in enumerate([65,69,72,77,81]):
        wood(b['spring']+i*.099,n,.14,.35)
    plop(b['land'],293,.37)
    for i in range(2):
        wood(b['peek']-.61+.21*i,63+i*2,.11,.22)
    plop(b['peek'],667,.29)
    quack(b['peek']+.3,.31)
    quack(b['peek']+.54,.31)
    sweep(b['return'],.67,.073,.18)
    for i,n in enumerate([81,77,72,69]):
        wood(b['return']+.11+i*.149,n,.134,.25-i*.08)
    plop(b['home'],438,0)
    m.save(output)
