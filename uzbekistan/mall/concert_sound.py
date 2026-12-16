"""Two source cues. Open the door from a distant, right-panned beat to full stereo."""
import os
import subprocess as sp
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfilt
from orchestra import Mixer,R,tau
from voices import master

def cut(src,offset,n,level):
    raw=sp.check_output(['ffmpeg','-nostdin','-v','error','-ss',str(offset),'-i',str(src),
                         '-t',str(n/R+.05),'-ar',str(R),'-ac','2','-f','f32le','-'])
    y=np.frombuffer(raw,dtype='<f4').reshape(-1,2)[:n]
    if len(y)<n:raise ValueError('Short music cue')
    return y*(level/np.sqrt(np.mean(y*y)))

def score(s,path):
    a,b=os.getenv('KIKI_CONCERT_AUDIO'),os.getenv('KIKI_DISCO_AUDIO')
    if not (a and b):
        movie=Path(__file__).resolve().parents[2]/'ConcertEscape.mp4'
        if not movie.exists():raise ValueError('Provide KIKI_CONCERT_AUDIO and KIKI_DISCO_AUDIO')
        sp.run(['ffmpeg','-v','error','-y','-i',str(movie),'-vn','-ar',str(R),'-ac','2',str(path)],check=True)
        return
    mix=Mixer(s['duration'])
    bus=mix.bus
    drop=s['drop']
    intro=drop-8*s['beat']
    offsets=s['music']
    n=round(10.32*R)
    bus[:n]=cut(a,offsets['concert'],n,.076)*np.interp(np.arange(n)/R,[9.59,9.93,10.32],[1,.51,0])[:,None]
    i,j=round(intro*R),round(drop*R)
    v=cut(b,offsets['hallway'],j-i,.077)
    u=np.arange(j-i)/R+intro
    blend=np.interp(u,[intro,10.86,12.31],[0,.14,1])[:,None]
    muffled=sosfilt(butter(2,820,fs=R,output='sos'),v,axis=0)
    gain=np.interp(u,[intro,9.88,10.55,12.58,12.87],[0,.7,1,1,0])
    bus[i:j]=bus[i:j]+gain[:,None]*(v*blend+muffled*[.57,1.33]*(1-blend))
    bus[j:]=cut(b,offsets['floor'],len(bus)-j,.078)
    # Audience claps, zip teeth, fabric crossing left, running shoes and a comic pause.
    for at in (3.29,3.75,4.21,4.67,5.13):
        t=np.arange(round(.12*R))/R
        mix.add(at,mix.air(t,440,3600)*np.exp(-38*t),.046,-.18)
    t=np.arange(round(.48*R))/R
    mix.add(12.35,mix.air(t,380,4130)*(.55+.45*np.sin(tau*(47*t+89*t*t)))*
            np.sin(t*np.pi/.48)**1.4,.076,.03)
    for at,d,pan in [(13.08,.39,1),(13.52,.52,-1),(14.18,.32,1),(18.04,.39,1),(20.12,.33,-1)]:
        t=np.arange(round(d*R))/R
        mix.add(at,mix.air(t,146,1100)*np.sin(np.pi*t/d)**2,.042,pan*(t/d*1.7-.85))
    for k in range(13):
        mix.clip(15.42+k*s['beat']/2,'step'+str(k%3),.25,-.3+.038*k,1.19)
    for at in (13.27,18.48,20.22):
        for k in range(3):mix.note(at+k*.049,79+[0,4,9][k],.062,.27)
    mix.clip(14.45,'step1',.34,.15,.9)
    mix.note(14.48,84,.088,.12)
    mix.clip(19.84,'step2',.26,.2,.82)
    mix.clip(20.61,'giggle',.28,-.12,1.05)
    master(path,bus)
