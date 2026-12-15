"""Original instrumental score. Offline renderer via libfluidsynth's C API."""
import ctypes as ct
from ctypes.util import find_library
import os
from pathlib import Path
import numpy as np

RATE=48000
SF=Path(os.environ.get('KIKI_SOUNDFONT','/usr/share/sounds/sf2/TimGM6mb.sf2'))

def synth(events,samples):
    if not SF.is_file(): raise FileNotFoundError(SF)
    lib=ct.CDLL(find_library('fluidsynth') or 'libfluidsynth.so.3')
    P,I,S,F=ct.c_void_p,ct.c_int,ct.c_char_p,ct.c_double
    def func(key,ret,*args):
        fn=getattr(lib,key)
        fn.argtypes=args
        fn.restype=ret
        return fn
    settings=func('new_fluid_settings',P)()
    setnum=func('fluid_settings_setnum',I,P,S,F)
    setnum(settings,b'synth.sample-rate',RATE)
    setnum(settings,b'synth.gain',.55)
    func('fluid_settings_setint',I,P,S,I)(settings,b'synth.chorus.active',0)
    sf=func('new_fluid_synth',P,P)(settings)
    try:
        if func('fluid_synth_sfload',I,P,S,I)(sf,os.fsencode(SF),1)<0:
            raise RuntimeError('Could not load sound font')
        for ch,program in enumerate((0,32,45,12,71,73,48,56,24,0,11,68,9,40,21)):
            if ch!=9:func('fluid_synth_program_change',I,P,I,I)(sf,ch,program)
        for ch,pan in [(2,42),(3,87),(4,56),(5,74),(6,58),(7,71),(8,93),(10,38),(11,89)]:
            func('fluid_synth_cc',I,P,I,I,I)(sf,ch,10,pan)
        play=func('fluid_synth_noteon',I,P,I,I,I)
        stop=func('fluid_synth_noteoff',I,P,I,I)
        render=func('fluid_synth_write_float',I,P,I,P,I,I,P,I,I)
        arr=np.zeros((samples,2),np.float32)
        last=0
        for when,v,ch,pitch in sorted(events)+[(samples,0,0,0)]:
            when=min(when,samples)
            if when>last:
                ptr=arr.ctypes.data+last*8
                render(sf,when-last,ptr,0,2,ptr,1,2)
                last=when
            if when>=samples:break
            if v:play(sf,ch,pitch,v)
            else:stop(sf,ch,pitch)
        return arr
    finally:
        func('delete_fluid_synth',None,P)(sf)
        func('delete_fluid_settings',None,P)(settings)

# Four-beat bars. Melody degrees are relative to each chord.
PROG=[(0,5,0,7,0,5,7,0),(0,0,5,7,0,9,5,7),(5,7,0,9,5,2,7,0),
      (0,9,2,7,0,5,7,0),(5,0,7,0,9,2,7,7),(0,7,9,5,2,9,2,7),
      (0,9,5,2,7,7),(9,5,0,7,2,7),(2,7,0,5,9,5,7,0),
      (5,0,9,7,5,2,7,7),(0,7,9,5,0,7,5,7,7,0),(5,7,0,9,5,7,0,0)]
PHRASES=[
 [(0,0,.45),(.75,4,.2),(1,7,.6),(2,12,.39),(2.75,7,.45),(3.5,4,.25)],
 [(0,7,.8),(1,4,.28),(1.5,2,.28),(2,0,1.4)],
 [(0,12,.37),(.5,7,.32),(1,12,.39),(1.5,14,.39),(2,16,.8),(3.5,7,.25)],
 [(0,4,.37),(.5,7,.3),(1,9,.9),(2.5,7,.34),(3,4,.72)],
 [(0,7,1.46),(1.5,4,.33),(2,2,.85),(3,0,.84)],
 [(0,0,.62),(1,7,1.39),(2.5,4,.41),(3,2,.8)],
 [(0,0,.35),(.5,4,.32),(1,7,.34),(1.5,12,.39),(2,7,.58),(3,4,.25),(3.5,7,.3)]
]
DIPS=[[(4.71,6.3),(7.8,10.25)],[(10.38,11.25)],[(6.85,7.55),(8.7,9.94)],[(6.4,8.3)],
      [(5.24,6.68),(8,9.28)],[(7.14,8.34)],[(3.74,5.43)],[(9.83,10.99)],
      [(7.62,8.54)],[(2.93,3.53)],[],[(10.58,11.91)]]

def music(n):
    prog=PROG[n]
    events=[]
    beat=15/(4*len(prog))
    def note(ch,b,length,pitch,vel):
        at=round(b*beat*RATE)
        if at>=RATE*15:return
        events.extend([(at,vel,ch,pitch),(at+round(length*beat*RATE),0,ch,pitch)])
    for i,offset in enumerate(prog):
        minor=offset in (2,9)
        chord=[0,3 if minor else 4,7]
        root=48+offset-(12 if offset>=8 else 0)
        b=4*i
        slow=n in (6,7,9) or n==5 and i>=4
        lead=[4,3,5,10,14,4,11,0,2,5,7,4][n]
        if slow:
            if n==5:lead=0
            for j,v in enumerate(chord):
                note(6,b,3.88,root+v+12,45)
            for j,v in enumerate((0,7,12,12+chord[1],19,12+chord[1],12,7)):
                note(0,b+j*.5,.81,root+v,55-j)
            note(1,b,2.8,root-12,55)
            if i in (1,3,5):note(12,b,2,root+24,53)
        else:
            for j in range(8):
                pos=b+j/2
                note(9,pos,.19,42 if j!=7 else 46,39+(j%2)*14)
                if j in (0,4,7):note(9,pos,.23,36,80 if j!=7 else 55)
                if j in (2,6):note(9,pos,.22,38 if n in (1,4,10) else 37,68)
                if j in (0,3,4,6):note(1,pos,.39,root-12+(7 if j==4 else 0),84)
                if j in (1,5):
                    for v in chord:note(8,pos,.29,root+v+12,63)
                if j in (2,6):
                    note(2,pos,.26,root+chord[1]+12,63)
            if i%4==0:note(9,b,.25,49,54)
            if i%4==3:
                for j in range(3):note(9,b+3.25+j*.25,.19,45-j,56+6*j)
        phrase=(4+i%2) if slow else (i+n*2)%4
        if n==10 and i in (0,4,8):phrase=6
        if n==11 and i==7:
            for v in [0,4,7,12]:note(0,b,3.61,root+12+v,68)
            note(7,b,2.2,root+24,72)
            continue
        for pos,v,dur in PHRASES[phrase]:
            v-=int(minor and v%12==4)
            p=root+12+v
            note(lead,b+pos,dur,p,62 if slow else 78)
            if (i+n)%3==0 and not slow:
                note(3 if lead!=3 else 2,b+pos,dur*.78,p-12,64)
    mix=synth(events,RATE*15)
    rms=np.sqrt(np.mean(mix**2))
    mix*= (.040 if n in (6,7,9) else .051)/max(.001,rms)
    u=np.arange(len(mix))/RATE
    for a,c in DIPS[n]:
        mix*=np.interp(u,[a-.19,a,c,c+.21],[1,.12,.12,1])[:,None]
    mix*=np.interp(u,[0,.035,14.79,15],[.2,1,1,0])[:,None]
    return mix
