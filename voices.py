"""Dry, close animal calls. Audio/voices contains edited, mono CC0 recordings."""
from functools import lru_cache
import numpy as np
from scipy.io.wavfile import write
from scipy.ndimage import maximum_filter1d, gaussian_filter1d
from scipy.signal import resample_poly
from orchestra import R, Mixer, sample

# Source, in/out points, start/end playback rates and active RMS before panning.
# A single speed curve carries pitch and timing together, without a vocoder.
TAKES={
 'chirp':('kiki_down',.107,.421,1.00,.95,.102),
 'tease':('kiki_up',0,.516,.70,.825,.109),
 'oops':('kiki_down',.006,.471,1,.76,.105),
 'ask':('kiki_soft',0,.492,.731,.96,.099),
 'purr':('kiki_soft',0,.598,.735,.68,.082),
 'cheer':('kiki_down',0,.516,.765,.82,.108),
 'call':('kiki_up',0,.546,.73,.68,.103),
 'hush':('kiki_soft',.018,.56,.83,.67,.081),
 'woof':('bobby_woof',0,.239,.79,.67,.117),
 'arf':('bobby_yap',0,.216,.9,.81,.112),
 'yip':('bobby_yip',0,.188,.85,.95,.107),
 'whine':('bobby_whine',0,.631,.86,1.03,.084),
 'soft':('bobby_whine',.09,.477,1.01,.79,.077),
 'yay':('bobby_arf',.012,.271,.74,.81,.108),
 'quack':('ducky',0,.221,1.08,1.11,.089)
}

@lru_cache(maxsize=16)
def _source(name):
    rate,y=sample('voices/'+name)
    return resample_poly(y,R,rate)

def take(key,variant=0):
    name,a,b,first,last,rms=TAKES[key]
    data=_source(name)
    factor=(1.,.961,1.03,.979,1.046)[variant%5]
    length=round((b-a)*R*2/(first+last)/factor)
    t=np.arange(length)
    pos=a*R+factor*(first*t+.5*(last-first)*t*t/length)
    y=np.interp(pos,np.arange(len(data)),data)
    fade=np.sin(np.minimum(1,t/(.008*R))*np.pi/2)**2
    y*=fade*np.sin(np.minimum(1,t[::-1]/(.036*R))*np.pi/2)**2
    y*=min(rms/np.sqrt(np.mean(y*y)),.52/np.max(abs(y)))
    return y

def voice(key,duration,variant=0):
    size=round(R*duration)
    y=np.zeros(size)
    if key=='howl':
        # A double answer for the longer open-mouth pose.
        pairs=[(.025,'woof',.92),(.4,'yay',.95)]
    else:
        pairs=[(0,key,1.)]
    for start,k,gain in pairs:
        part=take(k,variant)*gain
        i=round(start*R)
        if not i:i=max(0,(size-len(part))//2)
        z=min(len(part),size-i)
        y[i:i+z]=part[:z]
    ramp=np.sin(np.minimum(1,np.arange(size)/(.012*R))*np.pi/2)**2
    return y*ramp*ramp[::-1]

def mix_scene(calls,lengths,events,score,fx,n):
    """Keep dialogue in the centre. Music and effects yield independently."""
    lead=Mixer(len(score)/R)
    t=np.arange(len(score))/R
    space=np.zeros_like(t)
    for j,(at,who,key) in enumerate(calls):
        duration=lengths[key][0]
        lead.add(at,voice(key,duration,n*7+j),1,0)
        space=np.maximum(space,np.interp(t,[at-.095,at,at+duration,at+duration+.17],[0,1,1,0]))
    for j,(at,name) in enumerate(events):
        if name=='quack':
            lead.add(at,take(name,n+j),1,0)
            space=np.maximum(space,np.interp(t,[at-.08,at,at+.19,at+.33],[0,1,1,0]))
    sides=score*(1-.54*space[:,None])+fx*(.62-.36*space[:,None])
    return lead.bus, sides

def master(path,total):
    """Stereo-linked lookahead gain. No reverb, no saturation or hard clipping."""
    y=total*2.13
    peak=maximum_filter1d(np.max(np.abs(y),axis=1),size=round(R*.028))
    g=np.minimum(1,.787/np.maximum(1e-6,peak))
    y*=gaussian_filter1d(g,R*.0032,truncate=3)[:,None]
    duration=len(y)/R
    y*=np.interp(np.arange(len(y))/R,[0,.016,duration-.13,duration],[0,1,1,0])[:,None]
    assert np.isfinite(y).all() and np.max(abs(y))<.79
    write(path,R,np.rint(y*32767).astype('<i2'))

