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

def assemble():
    CUTS.mkdir(parents=True,exist_ok=True)
    BUILD.mkdir(parents=True,exist_ok=True)
    playlist=BUILD/'list.ffconcat'
    mix=BUILD/'music.wav'
    codec=['-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart']
    with wave.open(str(mix),'wb') as full,playlist.open('w') as listing:
        full.setparams((2,2,48000,0,'NONE',''))
        for i in range(12):
            clip=CUTS/f'ride_{i+1:02}.mp4'
            v=BUILD/f'v{i:02}.mp4'
            a=BUILD/f's{i:02}.wav'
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
    ff('-itsoffset','-0.021333333','-f','concat','-safe','0','-i',playlist,'-i',mix,*codec,MASTER)
    verify(MASTER,180)
    print(MASTER,MASTER.stat().st_size)

if __name__=='__main__':
    assemble()
