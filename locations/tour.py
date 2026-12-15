"""A 2-second camera pass per stage, in registry order, for visual QA."""
from pathlib import Path
import subprocess as sp
import tempfile
from math import sin,pi
from kb_render import verify
from orchestra import Mixer
from .preview import draw
from . import LOCATIONS


def tour(dest):
    frames=len(LOCATIONS)*48
    score=Mixer(frames/24)
    with tempfile.TemporaryDirectory() as tmp:
        wav=Path(tmp)/'time.wav'
        for i,k in enumerate(LOCATIONS):
            root=(48,45,41,43,48,45,41,43,41,48)[i%10]
            for j,n in enumerate((0,4,7,12,7,4)):
                at=i*2+(0,.25,.5,1,1.25,1.5)[j]
                score.note(at,root+12+n,.131,.24)
                if j%3==0:
                    score.note(at,root,.15,-.12,True)
            if 'scooters' in LOCATIONS[k].extra:
                score.play(2*i+.79,'bell')
        score.save(wav)
        cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra',
             '-s','1080x1920','-r','24','-i','pipe:0','-i',str(wav),
             '-c:v','libx264','-preset','fast','-threads','5','-crf','22',
             '-tune','animation','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k',
             '-movflags','+faststart',str(dest)]
        with sp.Popen(cmd,stdin=sp.PIPE) as ff:
            with ff.stdin:
                for name in LOCATIONS:
                    for i in range(48):
                        u=i/48
                        s=draw(name,.4+2*u,-14*sin(2*pi*u),1080)
                        ff.stdin.write(s.get_data())
        if ff.returncode:
            raise RuntimeError('Tour export failed')
        verify(dest,1080,frames)

if __name__=='__main__':
    Path('build').mkdir(exist_ok=True)
    tour(Path('build/DubaiTour.mp4'))
