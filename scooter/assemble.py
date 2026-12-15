"""Build review chapters and a continuous full-length YouTube master."""
import json
import wave
import subprocess as sp
from pathlib import Path

BUILD=Path('build/scooter')
CUTS=Path('scooter/chapters')
MASTER=Path('Kiki_Bobby_Scooter_Race.mp4')

def verify(path,seconds):
    data=json.loads(sp.check_output(['ffprobe','-loglevel','error','-show_streams','-of','json',str(path)]))
    v,a=data['streams']
    assert (v['width'],v['height'],v['pix_fmt'],v['codec_name'],v['avg_frame_rate'])==(1920,1080,'yuv420p','h264','24/1')
    assert int(v['nb_frames'])==seconds*24
    assert (a['codec_name'],a['sample_rate'],a['channels'])==('aac','48000',2)
    assert max(abs(float(x['duration'])-seconds) for x in (a,v))<.001

def ff(*args):
    sp.run(['ffmpeg','-loglevel','error','-y',*map(str,args)],check=True)

def assemble(build=BUILD,cuts=CUTS,master=MASTER,count=12,prefix='ride',audio_rate='192k'):
    cuts.mkdir(parents=True,exist_ok=True)
    build.mkdir(parents=True,exist_ok=True)
    playlist=build/'list.ffconcat'
    mix=build/'music.wav'
    codec=['-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a',audio_rate,'-movflags','+faststart']
    with wave.open(str(mix),'wb') as full,playlist.open('w') as listing:
        full.setparams((2,2,48000,0,'NONE',''))
        for i in range(count):
            clip=cuts/f'{prefix}_{i+1:02}.mp4'
            v=build/f'v{i:02}.mp4'
            a=build/f's{i:02}.wav'
            if a.exists() and v.exists():
                ff('-i',v,'-i',a,*codec,clip)
                with wave.open(str(a)) as src:
                    full.writeframes(src.readframes(720000))
            else:
                # Reassemble a checkout containing only the review chapters.
                raw=sp.check_output(['ffmpeg','-v','error','-i',str(clip),'-vn','-f','s16le','-'])
                full.writeframes(raw[:720000*4])
            verify(clip,15)
            listing.write(f"file '../../{clip}'\nduration 15.0\n")
    ff('-itsoffset','-0.021333333','-f','concat','-safe','0','-i',playlist,'-i',mix,*codec,master)
    verify(master,15*count)
    print(master,master.stat().st_size)

if __name__=='__main__':
    assemble()
