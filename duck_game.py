"""Where's the Duckling? Directed action with a shared JSON beat sheet."""
from math import sin, cos, pi
import art
import characters as m
from characters import C, push, pop, line, e, K, W, clamp
from coast import animal
from motion import leap, track, settle
from movement import Move
from rig import FACES
from pail import positions, pail, burst, sparkle
from kb_shore import shore
from director import camera


def validate(s):
    if not 20 <= s['duration'] <= 25 or s['duration']*24%1:
        raise ValueError('Use 20–25 seconds on a frame boundary')
    b=s['beats']
    times=[b[k] for k in 'hide choose pop tiptoe run spring land peek return home'.split()]
    if not all(0<a<c for a,c in zip(times,times[1:]+[s['duration']])):
        raise ValueError('Check beat order')
    last=b['hide']
    for a,c,i,j in s['swaps']:
        if not last <= a < c < b['choose'] or i==j or not {i,j} <= {0,1,2}:
            raise ValueError('Check pail swap')
        last=c
    if [v[0] for v in positions(b['choose'],s['swaps'])]!=['blue','mint','red']:
        raise ValueError('Final blocking requires blue, mint, red from left')
    for actor in ('kiki','bobby'):
        last=-1
        for at,mood in s[actor]:
            if not last<at<s['duration'] or mood not in FACES:
                raise ValueError(f'Invalid acting cue {actor} {at}')
            last=at


def draw(s,t,width=1080):
    t %= s['duration']
    b=s['beats']
    hide,tap,boom,feet,run,jump,land,peek,back,home = (
        b[k] for k in 'hide choose pop tiptoe run spring land peek return home'.split())
    def k(*pairs):
        return track(t,*pairs)
    def ease(a,end):
        return k((a,0),(end,1))
    def mood(actor):
        return next(name for at,name in reversed(s[actor]) if at<=t)
    cat,dog=mood('kiki'),mood('bobby')
    surf=C.ImageSurface(C.FORMAT_RGB24,width,width*16//9)
    c=m.c=C.Context(surf)
    c.scale(width/360,width/360)
    c.set_line_cap(1)
    c.set_line_join(1)
    m.painter=art.paint
    m.t=t if t<run else t-s['duration']
    # A continuous shot from the last landing through the first close-up.
    wrap=t if t<run else t-s['duration']
    wide=track(wrap,(home-s['duration']-.52,1),(home-s['duration']+.02,0),
               (.87,0),(1.77,1))
    d=1550*Move(run,land,0,0,.145).fraction(t)
    if 7.72<=t<9.66:
        camera(c,204,355,1.32+.24*ease(8.79,9.24))
    elif 9.66<=t<11.05:
        camera(c,163,339,1.29)
    elif 11.05<=t<run:
        camera(c,287,406,1.81+.34*ease(11.1,11.89)-.52*ease(12.24,run))
    elif run<=t<jump:
        camera(c,k((run,180),(13.95,197),(14.71,188),(15.85,180)),
               383,1.01+.023*leap(t,13.52,2.17,1))
    elif jump<=t<17.52:
        camera(c,180,324,1.03)
    elif 17.52<=t<19.42:
        camera(c,239,256,1.67+.13*ease(17.53,18.32)-.22*ease(peek,peek+.46))
    elif 1.8<=t<7.72:
        camera(c,180,364,1.025+.047*ease(5.66,7.14))
    else:
        camera(c,180,396-72*wide,1.03+1.28*(1-wide))
    shore(m.t,d if t<land else 0)
    # Feet, pupils, tail and ears are animated independently from camera motion.
    chasing=run<=t<land
    ax=k((0,91),(1.65,91),(2.15,104),(3.56,80),(5.44,94),(7,87),
          (8.51,70),(9.84,91),(10.53,118),(11.6,89),(12.75,75),
          (13.66,60),(14.5,68),(15.43,60),(16.56,95),(17.3,74),(18.62,91),
          (19.9,106),(21.39,91))
    bx=k((0,263),(2.45,263),(3.6,248),(5.46,270),(6.73,256),(7.21,242),
          (8.24,242),(8.64,281),(9.9,262),(11,254),(12.75,223),
          (13.42,183),(14.76,196),(15.57,182),(16.25,184),(17.08,252),
          (18,247),(19.95,239),(21.38,263))
    stride=clamp((d+1)/83)*clamp((1550-d)/96) if chasing else 0
    # Mirror only across cuts so the silhouette never collapses.
    direction=1 if run<=t<17.52 else -1
    phase_a=(d+ax)/138
    phase_b=(d+bx)/143
    # Small weight shifts and actual steps for longer sideways moves.
    def stepping(a,z):
        return clamp((t-a)/.13)*clamp((z-t)/.13)
    sa=stepping(2.16,3.56)+stepping(9.77,10.53)+stepping(10.56,11.6)
    sb=stepping(3.68,5.46)+stepping(5.8,6.69)+stepping(9.17,9.92)
    if sa:
        phase_a=(ax-80)/59
    if sb:
        phase_b=(270-bx)/53
    cat_lift=leap(t,8.26,.57,45)+leap(t,16.03,.64,48)+leap(t,19.48,.62,37)
    dog_lift=leap(t,boom,.69,67)+leap(t,14.09,.61,45)
    chase_floor=k((12.14,399),(run,449),(jump,449),(land,399))
    ay=chase_floor+29*stride-cat_lift-7*stride*abs(sin(2*pi*phase_a))
    by=chase_floor-dog_lift-8*stride*abs(sin(2*pi*phase_b))
    az=1.33-.27*stride
    bz=.68-.126*stride
    ah=1+.016*sin(5*m.t)+.07*(cat=='laughing')*sin(22*t)
    ah+=.1*settle(t,8.83)+.11*settle(t,16.67)+.14*settle(t,20.10)
    bh=1+.014*sin(5*m.t+1)+.057*(dog=='laughing')*sin(21*t)
    bh+=.13*settle(t,boom+.69)-.17*settle(t,land)-.1*leap(t,15.68,.36,1)
    # Look at the moving star until Bobby decides on the middle pail.
    shells=positions(t,s['swaps'])
    target=next(item[1] for item in shells if item[0]=='red')
    eye_x=k((5.57,0),(5.98,-204),(6.46,-2),(6.84,-111),
            (10.34,-111),(10.86,0))+target
    up=k((0,.72),(1.36,.6),(1.68,-.1),(2.3,.86),(8.21,.86),(8.56,.18),
         (8.86,.95),(12.88,.76),(15.9,.47),(16.29,-1),(20.39,-1),(21.4,.72))
    art.shadow(ax-9,chase_floor+29*stride,az*74,11,.55/(1+cat_lift/48))
    art.shadow(bx+7,chase_floor,bz*128,13,.6/(1+dog_lift/48))
    if stride>.08:
        for xx,yy in [(ax,ay+2),(bx,by),(291,474)]:
            for i in range(6):
                u=(d/114+i/6)%1
                e(xx-24-67*u,yy-50*u*(1-u)+i%3*2,4.7*(1-u),2.8*(1-u),'fff0bd')
    # Kiki
    reach=leap(t,10.07,1.12,1)
    gesture='giggle' if cat=='laughing' else 'scheme' if 1.55<t<2.28 else None
    push(ax,ay,0,az/ah**.5,az*ah)
    m.cat(0,-48,1,stride,cat_lift/100,0,0,reach=(28+57*reach,26+27*reach) if reach else None,look=(min(1,(eye_x-ax)/84),up),
          mood=cat,tail=.54+.36*sin(4*m.t),gesture=gesture,
          lean=.1*sin(4*m.t)+.24*settle(t,boom)-.13*leap(t,1.51,.75,1),
          phase=phase_a if stride>.03 or sa else None,
          blink=m.eyelids(t,(1.45,3.79,6.09,10.91,13.76,17.79,20.24)))
    pop()
    # Bobby
    tilt=.1*sin(3*m.t)+.21*leap(t,5.85,.91,1)-.15*leap(t,7.6,.61,1)
    tilt+=.19*settle(t,boom)+.18*settle(t,land)
    head=by-178*bz*bh
    push(bx,by,0,direction*bz/bh**.5,bz*bh)
    paw=None
    if 6.78<t<7.68:
        f=ease(6.78,7.14)-ease(7.36,7.68)
        u=53*(1-f)+(bx-180)*bh**.5/bz*f
        v=143*(1-f)+(389-head+10*settle(t,tap))/(bz*bh)*f
        paw=(u,v-51*leap(t,6.78,.43,1)-26*leap(t,7.36,.32,1))
    m.dog(0,-178,1,stride,tilt,0,mood=dog,reach=paw,
          ear=.63*settle(t,land)+.47*settle(t,boom)+.25*leap(t,17.73,.6,1),
          look=(1 if chasing else (bx-eye_x)/80 if t<run else .16+.84*ease(back,home),up),
          cross=land<=t<19.28,phase=phase_b if stride>.03 or sb else None,
          blink=m.eyelids(t,(1.24,3.88,5.68,7.56,9.52,10.23,14.9,17.11,20.18)))
    pop()
    if t<run or t>back:
        # Empty shells in the next round enter as the camera tracks back to Ducky.
        if t>back:
            shells=positions(0,s['swaps'])
        for name,x,y,z,rot in shells:
            if name=='red':
                continue
            if t>back:
                x+=(1-ease(back+.16,home))*(180 if x>180 else -180)
            if name=='mint' and boom<=t<run:
                age=t-boom
                x-=256*ease(9.22,10.66)
                art.shadow(x,476,64,10,.49)
                animal('crab',x,476-leap(t,boom,.65,60),.85,phase=age*4,
                       run=ease(9.23,9.48),flap=.5+.5*sin(17*age),action=.5+.5*sin(21*age),
                       gaze=.93,up=-.84,mood='wink' if .48<age<1.13 else 'proud')
                if age<.96:
                    pail(name,x-271*age,476-690*age+460*age**2,1,-age*7)
                burst(180,440,age)
            else:
                art.shadow(x,y,61*z,10,.52)
                wiggle=0 if t>back else leap(t,7.58,.59,.08)*sin(t*35)
                pail(name,x,y,z,rot+(wiggle if name=='mint' else 0),
                     1-.13*settle(t,tap) if name=='mint' and t<run else 1)
    # The duck and the red shell share an anchor even in flight.
    if t<feet:
        _,x,y,z,r=next(v for v in shells if v[0]=='red')
        lift=72*(1-ease(hide-.32,hide))
        art.shadow(x,y,62*z,11,.54)
        if t<hide:
            animal('duck',x,y,.83,flap=.035,action=.42+.35*sin(17*t),
                   mood='wink' if .08<=t<.39 else 'amazed',tilt=.19*sin(8*t))
        pail('red',x,y-lift,z,r+.13*sin(8*t)*(lift/72)+.13*settle(t,hide),
             1-.19*settle(t,hide))
        burst(x,y-12,t-hide)
        if 5.51<t<6.64:
            sparkle(x+31,y-68,10*leap(t,5.51,1.13,1))
    else:
        # Tiptoe, sprint, arc onto the head, then open the shell like a hat.
        travel=ease(jump,land)
        end=ease(back,home)
        x=k((feet,291),(12,276),(12.48,295),(run,306),(13.39,271),
            (14.14,313),(14.88,293),(15.78,305),(jump,284))
        crown=head-84*bz*bh
        x=(1-travel)*x+travel*(bx+5*direction)+21*leap(t,jump,land-jump,1)
        x=x*(1-end)+180*end
        y=476+(crown-476)*travel-leap(t,jump,land-jump,137)
        y=y*(1-end)+476*end-leap(t,back,home-back,101)
        if t<jump or t>back:
            art.shadow(x,476,59,10,.57/(1+abs(476-y)/70))
        walk=ease(feet,feet+.32)-ease(jump-.15,jump+.03)
        lift=17*walk+72*ease(peek,peek+.35)
        phase=(d+x)/95 if t>run else (t-feet)*2.5
        if walk>.001:
            for side in (-1,1):
                u=side*sin(phase*2*pi)
                fx=x+side*13+u*13
                fy=y-5-9*max(0,side*cos(phase*2*pi))
                line(K,7,x+side*11,y-32,(fx,fy))
                line('ff9224',4,x+side*11,y-32,(fx,fy))
                e(fx+3,fy,11,4.3,'ff9224',K,1.8,-u*.36)
        if t>=peek:
            animal('duck',x,y,.83,flap=.035+.57*leap(t,back,home-back,1),action=.42+.35*sin(17*m.t),
                   mood='laughing' if 19.09<t<20.3 else 'amazed',tilt=.19*sin(8*m.t))
        rot=.1*walk*sin(phase*2*pi)+.18*settle(t,land)+.13*sin(8*m.t)*ease(peek,peek+.35)
        rot+=.085*sin(28*t)*leap(t,17.63,.72,1)
        pail('red',x,y-lift,1,rot,1-.17*settle(t,land)-.11*settle(t,home))
        burst(x,y-10,t-land)
        burst(x,y-36,t-peek)
    return surf
