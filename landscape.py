"""Run from repo root. Independent video chapters allow quick retakes."""
import argparse
import subprocess as sp
from concurrent.futures import ProcessPoolExecutor
from functools import partial


FPS=24
LENGTH=15
N=FPS*LENGTH


def render(n,*,draw,build,maxrate,bufsize):
    dest=build/f'v{n:02}.mp4'
    with sp.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-s','1920x1080',
               '-r','24','-pix_fmt','bgra','-i','pipe:0','-c:v','libx264','-preset','veryfast',
               '-crf','18','-maxrate',maxrate,'-bufsize',bufsize,'-threads','2',
               '-pix_fmt','yuv420p','-g','48',str(dest)],stdin=sp.PIPE) as enc:
        with enc.stdin:
            for i in range(N):
                s=draw(n,i/FPS)
                enc.stdin.write(s.get_data())
    if enc.returncode: raise RuntimeError(dest)
    print(dest,dest.stat().st_size,flush=True)


def sheet(chapters,times,*,draw,build):
    from PIL import Image,ImageDraw
    w=288
    out=Image.new('RGB',(len(times)*w,174*len(chapters)),'#292242')
    pen=ImageDraw.Draw(out)
    for row,n in enumerate(chapters):
        for j,tm in enumerate(times):
            s=draw(n,tm,640)
            frame=Image.frombytes('RGB',(640,360),bytes(s.get_data()),'raw','BGRX')
            out.paste(frame.resize((w,162),Image.Resampling.LANCZOS),(w*j,row*174))
            pen.text((w*j+6,row*174+161),f'{n:02}    {tm:.1f}',fill='white')
    out.save(build/'sheet.jpg',quality=91)


def cli(draw,build,count,maxrate='5400k',bufsize='7200k'):
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['sheet','video'])
    p.add_argument('chapters',nargs='*',type=int)
    p.add_argument('--times',nargs='+',type=float,default=[1.1,4.7,7.5,10.2,13.8])
    p.add_argument('--jobs',type=int,default=3)
    a=p.parse_args()
    build.mkdir(exist_ok=True,parents=True)
    parts=a.chapters or list(range(count))
    if any(n<0 or n>=count for n in parts):p.error('chapter outside episode')
    if any(t<0 or t>=LENGTH for t in a.times):p.error('expected local seconds in [0,15)')
    if a.mode=='sheet':sheet(parts,a.times,draw=draw,build=build)
    else:
        with ProcessPoolExecutor(a.jobs) as pool:list(pool.map(partial(render,draw=draw,build=build,maxrate=maxrate,bufsize=bufsize),parts))
