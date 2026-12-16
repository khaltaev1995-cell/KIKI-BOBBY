"""Original 6/8 courtyard tune and 4/4 fountain dance with close recorded calls."""
import os
import subprocess
import numpy as np
from orchestra import Mixer,R,tau
from scooter.band import synth
from scooter.timing import LINES
from voices import mix_scene,master

def band(story):
    city=story['uzbekistan']=='city'
    bars=([50,55,47,57,50,55,52,57,47,55,57,50,55,57,50] if city else
          [50,50,55,57,50,55,57,50,53,55,50,57,50,50,55,57,50,50])
    beats=8 if city else 6
    unit=story['duration']/(len(bars)*beats)
    events=[]
    def play(ch,pos,n,vel,d):
        a=round(pos*unit*R)
        events.extend([(a,vel,ch,n),(a+round(unit*d*R),0,ch,n)])
    for bar,r in enumerate(bars):
        m=bar*beats
        minor=r in ((47,52) if city else (50,55))
        third=3 if minor else 4
        chord=[r,r+third,r+7]
        if bar==len(bars)-1:
            for i,n in enumerate(chord+[r+12]):
                play(0,m+.18*i,n+12,68,beats-1)
                play(6,m,n+12,47,beats-1)
            play(12,m+1,r+24,58,2.4)
            break
        if city:
            for i in [0,4]:
                play(1,m+i,r-12+(7 if i else 0),74,1.22)
                play(9,m+i,36,58,.73)
                play(9,m+i+2,37,59,.37)
                for n in chord:play(2,m+i+2,n+12,61,1.36)
            for j,p in enumerate([0,7,third+12,7]):
                play(0,m+j*2+1,r+p,56,1.36)
            seq=[[(0,7,1),(1,9,.78),(2,12,2.4),(5,7,.79),(6,12,1.52)],
                 [(0,12+third,1.55),(2,12,1.47),(4,7,2.69)],
                 [(0,7,.88),(1,third,.85),(2,2,1.92),(5,0,1.51)]][bar%3]
            for i,p,d in seq:
                play([10,5,3,10,5][bar//3],m+i,r+12+p,65,d)
                if bar in (0,4,11,12):play(12,m+i,r+12+p,45,d*.65)
            if bar>9:
                for n in chord:play(6,m,n+12,49,7.88)
        else:
            for i in [0,3]:
                play(1,m+i,r-12 if not i else r-5,64,1.63)
                play(9,m+i,41 if not i else 47,62,.7)
            for i in [2,4.1,5]:play(9,m+i,64,52 if i!=5 else 43,.5)
            for i,n in enumerate([0,7,12+third,7,12,7]):
                play(8,m+i,r+n,70 if i%3==0 else 54,.89)
            motif=[[(0,12,.83),(1,14,.77),(2,15,.95),(3,19,1.67),(5,17,.74)],
                   [(0,15,1.74),(2,14,.64),(3,12,2.34)],
                   [(0,10,1.86),(2,12,.81),(3,10,.6),(3.7,9,.98),(5,7,.79)],
                   [(0,9,1.91),(2,7,.82),(3,6,1.61),(5,11,.81)]][bar%4]
            for i,n,d in motif:
                pitch=62+n-12
                if bar in (8,9):pitch=chord[int(i)%3]+12
                for ch,vol in ([(5,60),(2,45)] if bar//4 in (1,3) else [(2,70),(3,47)]):
                    play(ch,m+i,pitch+12,vol,d)
                if d>1.7:play(8,m+i+.06,pitch+12,53,d-.22)
    y=synth(events,round(R*story['duration']))
    return y*(.043/max(.001,np.sqrt(np.mean(y*y))))

def recording(source,offset,length):
    """Read just the selected stereo passage. Never import pictures or metadata."""
    raw=subprocess.check_output([
        'ffmpeg','-nostdin','-v','error','-ss',str(offset),'-i',source,
        '-t',str(length),'-map','0:a:0','-ac','2','-ar',str(R),
        '-af','highpass=f=40','-f','f32le','-'])
    y=np.frombuffer(raw,dtype='<f4').reshape(-1,2).copy()
    if len(y)!=round(R*length):
        raise ValueError('The selected music passage is too short')
    y*=.048/max(.001,np.sqrt(np.mean(y*y)))
    t=np.arange(len(y))/R
    y*=np.interp(t,[0,.042,length-.46,length],[0,1,1,0])[:,None]
    return y

def score(story,path):
    length=story['duration']
    source=os.getenv('KIKI_TEA_AUDIO') if story['uzbekistan']=='tea' else None
    bed=recording(source,story['music_start'],length) if source else band(story)
    fx=Mixer(length)
    city=story['uzbekistan']=='city'
    def clock(d):return np.arange(round(d*R))/R
    time=clock(length)
    low=.45 if source else .15
    for a,b in ([(5.04,5.46),(12.9,13.76),(15.68,16.44)] if city else
                [(3.36,3.89),(7.74,8.3),(10.11,11.3),(19.5,20.04)]):
        bed*=np.interp(time,[a-.14,a,b,b+.24],[1,low,low,1])[:,None]
    def bubble(at,f,vol,pan):
        t=clock(.17)
        fx.add(at,np.sin(tau*f*(t+3.14*t*t))*np.exp(-23*t)*(1-np.exp(-450*t)),vol,pan)
    if city:
        for a,b in [(0,4.91),(11.51,12.6),(20.48,22.49)]:
            for j,at in enumerate(np.arange(a,b,.315)):
                fx.clip(at,'step'+str(j%3),.15,-.27,1.12)
                if a!=11.51:fx.clip(at+.123,'step'+str((j+1)%3),.12,.31,.91)
        for at,height,index in story['jets']:
            if height<42:continue
            t=clock(1.07)
            fx.add(at,fx.air(t,155,1120)*np.sin(np.pi*t/1.07)**1.32,.018*height/150,.13)
            for i in range(5):
                bubble(at+.055*i,340+index*72+58*i,.063,np.sin(i+at)*.64)
    for j,(at,name) in enumerate(story['fx']):
        pan=.31*np.sin(j*7)
        if name=='quack':continue
        if name=='china':
            t=clock(.58)
            f=[918,1096,1228][j%3]
            sound=sum(v*np.sin(tau*f*r*t)*np.exp(-a*t) for r,v,a in [(1,1,12),(1.63,.47,22),(2.58,.2,31)])
            fx.add(at,sound*(1-np.exp(-890*t)),.135,pan)
        elif name=='drip':bubble(at,453,.22,0)
        elif name=='rain':
            for i in range(19):bubble(at+i*.054,455+226*np.sin(i*7.4),.083,.68*np.cos(13*i))
        elif name=='giggle':fx.clip(at,'giggle',.39,pan,1.04+np.sin(j)*.064)
        elif name=='twinkle':
            for i,p in enumerate((62,65+int(city),69,74,77+int(city),81)):
                fx.note(at+.091*i,p,.144,-.48+.16*i)
        elif name=='bell':
            for i,p in enumerate([74,77+int(city),81]):fx.note(at+i*.086,p,.138,.25)
        else:fx.play(at,name)
    lead,backing=mix_scene(story['calls'],LINES,story['fx'],bed,fx.bus,int(city))
    master(path,lead+backing)
