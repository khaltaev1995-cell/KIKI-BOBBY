from orchestra import Mixer,R,np
for name in ('Volley','Flutter'):
    s=Mixer(8)
    def air(at,d,gain,pan=0):
        t=np.arange(round(d*R))/R
        s.add(at,s.air(t,390,5100)*np.sin(np.pi*t/d)**2,gain,pan)
    for j in range(4):air(2*j,2,.018)
    if name=='Volley':
        for i,a in enumerate([.45,1.24,2,3]):
            s.clip(a,'bounce',.33,(-1)**(i+1)*.45,1.38-i*.15)
            air(a+.03,.35,.09)
        for i,n in enumerate([60,64,67,72,71,67,64,62,60,64,67,72,76,79]):
            s.note(.22*i,n,.1)
        air(3.11,.68,.1)
        air(4.14,.13,.45)
        s.clip(4.18,'step0',.65,.27,1.43)
        for i in range(15):
            a=4.25+.21*i
            s.note(a,[79,76,72,67,64,60,67,72][i%8],.12)
            if i>3:s.clip(a,'bounce',.15,np.sin(i)*.6,1.4+i*.05)
        s.clip(5.96,'giggle',.34,-.3,1.13)
    else:
        for i,n in enumerate([74,78,81,86,81,78,76,74,73,76,81,85,81,76,73,69,66,64,62,0,74,78,81,86,88,86,81,78,76,81,85,86]):
            if n:s.note(.24*i,n,.088)
            if i%4==0:s.note(.24*i,[50,57,49,57,47,50,45,50][i//4],.095,bass=True)
        for a in [.24,.46,.69,1,2.4,2.65,2.91,3.14,4.71,5.08,5.42,5.6,5.75,5.94,6.09,6.26,6.46,6.71,7.05,7.26,7.55]:
            air(a,.19,.066,np.sin(7*a)*.45)
        for a in [1,1.22,3.21,3.43,5.6,7.08]:s.clip(a,'step1',.32,.1,1.3)
        s.clip(3.54,'giggle',.22,.4,.98)
        s.clip(6.72,'giggle',.33,-.4,1.23)
    s.save('build/'+name+'.wav')
