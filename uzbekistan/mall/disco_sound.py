"""Cut the supplied track on transients. Leave the source recording external."""
from pathlib import Path
import subprocess as sp
import os
import numpy as np
from scipy.signal import resample_poly
from orchestra import Mixer,R,tau
from scooter.timing import LINES
from voices import mix_scene,master,voice

def passages(story,source):
    raw=sp.check_output(['ffmpeg','-nostdin','-v','error','-i',source,'-map','0:a:0',
                         '-ar',str(R),'-ac','2','-f','f32le','-'])
    pcm=np.frombuffer(raw,dtype='<f4').reshape(-1,2)
    bed=np.zeros((round(story['duration']*R),2))
    for start,stop,key,rms in [('intro','lights_out','opening',.053),('drop','lights_on','drop',.070)]:
        first,last=round(R*story[start]),round(R*story[stop])
        n=last-first
        offset=round(R*story['music'][key])
        part=pcm[offset:offset+n]
        if len(part)!=n:raise ValueError('Recording is shorter than the selected passage')
        gain=rms/max(.001,np.sqrt(np.mean(part**2)))
        ramp=np.interp(np.arange(n),[0,.003*R,n-.028*R,n-1],[0,1,1,0])
        bed[first:last]=part*(gain*ramp[:,None])
    return bed

def score(story,path):
    source=os.getenv('KIKI_DISCO_AUDIO')
    if not source:
        # A clean checkout can render the original cut using its finished soundtrack.
        movie=Path(__file__).resolve().parents[2]/'MallDisco.mp4'
        if not movie.exists():raise ValueError('Set KIKI_DISCO_AUDIO to the source recording')
        sp.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(movie),'-map','0:a:0',
                '-ar',str(R),'-ac','2','-t',str(story['duration']),str(path)],check=True)
        return
    bed=passages(story,source)
    fx=Mixer(story['duration'])
    for j,(at,key) in enumerate(story['fx']):
        if key=='quack':continue
        if key=='giggle':
            fx.clip(at,'giggle',.39,.09,1.06)
        elif key=='doors':
            t=np.arange(round(.56*R))/R
            fx.add(at,fx.air(t,125,730)*np.sin(t*np.pi/.56)**2,.061,-.52+t*1.66)
            for n in (77,84):fx.note(at+.08+.014*(n-77),n,.103,.04)
        elif key=='switch':
            t=np.arange(round(.24*R))/R
            fx.clip(at,'step1',.45,.13,1.3)
            fx.add(at,np.sin(tau*(197*t-324*t*t))*np.sin(t*np.pi/.24)*np.exp(-10*t),.26)
        elif key=='swipe':
            t=np.arange(round(.21*R))/R
            fx.add(at,np.sin(tau*(568*t-715*t*t))*np.sin(t*np.pi/.21),.047,-.21)
        elif key=='foot':fx.clip(at,'step'+str(j%3),.24,(-1)**j*.2,1.02)
        else:fx.play(at,key)
    lead,back=mix_scene(story['calls'],LINES,story['fx'],bed,fx.bus,7)
    for j,(at,who,key) in enumerate(story['calls']):
        if who!='s':continue
        src=voice(key,LINES[key][0],49+j)
        deep=resample_poly(src,9,8)[:len(src)]
        deep[-1200:]*=np.linspace(1,0,1200)
        i=round(at*R)
        lead[i:i+len(src)]+=(deep-src)[:,None]/np.sqrt(2)
    master(path,lead+back)

