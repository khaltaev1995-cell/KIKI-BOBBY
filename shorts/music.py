"""Per-story themes, resonances, organic effects and stereo cues."""
from orchestra import Mixer,np,tau,R


def score(story,path):
    s=Mixer(story['duration'])
    name=story['short']
    def clock(d):
        return np.arange(round(d*R))/R
    def osc(f):
        return np.sin(tau*np.cumsum(f)/R)
    def fx(at,d,level,pan,fn):
        u=clock(d)
        env=np.minimum(1,u*110)*np.minimum(1,(d-u)*18)
        s.add(at,env*fn(u),level,pan)
    def felt(at,n,vol,pan,length=1.72):
        u=clock(length)
        f=440*2**((n-69)/12)
        y=sum(a*np.sin(tau*f*k*u)*np.exp(-u*(2+.8*k))
              for k,a in [(1,1),(1.0015,.25),(2.001,.29),(3.005,.09),(4.011,.05)])
        s.add(at,y*(1-np.exp(-175*u))*np.minimum(1,(length-u)*8),vol,pan)
    if name=='photo':
        # Two versions of the same theme. A music box joins in the memory.
        chords=[(50,57,62,66),(47,54,59,62),(43,50,59,62),(45,52,61,64),
                (50,57,62,66),(47,54,59,62),(43,50,59,62),(45,52,61,64),
                (47,54,59,62),(43,50,59,62),(50,57,62,66)]
        for j,chord in enumerate(chords):
            for k,n in enumerate(chord):
                at=j*2+k*.5
                felt(at,n,.078 if k else .12,-.3)
                if 4<at<11 or 15<at<20:
                    s.note(at,n+12,.053,.36)
            for k,n in enumerate([(74,73,71),(69,0,66),(67,71,74),(76,0,73)][j%4]):
                if n and j!=10:
                    felt(j*2+k*.7,n,.116,.19)
        felt(20,74,.13,.09)
        fx(0,22,.014,.1,lambda u:s.air(u,180,2600)*(.6+.38*np.sin(2*u)))
    else:
        game=name=='arcade'
        roots=([45,41,48,43,45,41,48,43,45,48] if game else
               [50,45,46,48,50,43,45,46,48,50])
        for i in range(80):
            at=i*.25
            if any(a<=at<b for a,b in story['rests']):
                continue
            root=roots[i//8]
            j=i%8
            if not j%2:
                s.note(at,root+(7 if j==4 else 0),.141,-.12,True)
                if game:
                    fx(at,.15,.15,0,lambda u:np.sin(tau*(116*u-214*u*u))*np.exp(-25*u))
            if game:
                n=[24,31,0,27,24,0,19,22][j]
                if n:
                    s.note(at,root+n,.103,.24)
                fx(at,.09,.026,.12,lambda u:s.air(u,5100,9500)*np.exp(-40*u))
                if j in (2,6):
                    fx(at,.14,.061,-.25,lambda u:s.air(u,900,4600)*np.exp(-26*u))
            else:
                n=[24,0,19,24,0,27,31,0][j]
                if n:
                    felt(at,root+n,.091,.32,.62)
                    s.note(at,root+n,.055,-.3)
                if j in (2,5):
                    s.note(at,root+12,.081,.23)
    for i,(at,key,*args) in enumerate(story['fx']):
        if key=='giggle':
            s.clip(at,'giggle',.31,args[0],1.14 if args[0]<0 else .98)
        elif key=='tap':
            s.clip(at,'step1',.31,0,1.54)
        elif key=='steps':
            duration,spacing=args
            for j,a in enumerate(np.arange(at,at+duration,spacing)):
                s.clip(float(a),'step'+str(j%3),.21,(-1)**j*.2,1.12+.06*(j%3))
        elif key=='quack':
            def quack(u):
                f=281+111*np.sin(21*u)+9*np.sin(167*u)
                return (.33*osc(f)+.69*osc(2*f)+.4*osc(3*f)+.18*osc(4*f))*np.sin(np.pi*u/.19)
            fx(at,.19,.2,.1,quack)
        elif key=='motor':
            def motor(u):
                f=79+19*np.sin(3.2*u)+9*np.sin(7*u)+4*np.cos(40*u)
                return osc(f)+.46*osc(2*f)+.21*osc(3*f)+.31*s.air(u,70,230)
            fx(at,args[0],.055,.12,motor)
        elif key=='skid':
            fx(at,.78,.069,-.19,lambda u:osc(769-429*u+63*np.sin(53*u))*np.sin(np.pi*u/.78))
        elif key=='snap':
            for j in range(2):
                s.clip(at+j*.13,'step'+str(j),.55,0,1.42-j*.56)
                fx(at+j*.13,.078,.106,0,lambda u:s.air(u,780,6800)*np.exp(-40*u))
        elif key=='spray':
            s.clip(at,'step2',.3,-.28,1.57)
            fx(at,.49,.091,-.21,lambda u:s.air(u,2600,9000)*np.exp(-4*u))
        elif key=='sniff':
            for j in range(2):
                fx(at+j*.25,.18,.076,.28,lambda u:s.air(u,500,2850)*np.sin(np.pi*u/.18)**1.5)
        elif key=='sneeze':
            fx(at,.48,.115,.21,lambda u:(s.air(u,400,5100)+.76*osc(430-420*u))*np.exp(-4.5*u))
        elif key=='flutter':
            fx(at,args[0],.032,-.16,lambda u:s.air(u,900,4300)*(.5+.43*np.cos(61*u)))
        elif key=='chime':
            for j,n in enumerate((74,78,81,86)):
                felt(at+j*.089,n,.09,j*.21-.31,.93)
        else:
            s.play(at,key)
    s.save(path)
