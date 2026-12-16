"""Render previews, keyframes and masters for the JSON studio and directed shorts."""
import argparse
import json
import subprocess as sp
import tempfile
from pathlib import Path

FPS = 24


def renderers(story, width):
    if 'uzbekistan' in story:
        if story['uzbekistan']=='concert':
            from uzbekistan.mall.concert import draw
            from uzbekistan.mall.concert_sound import score
            return lambda t: draw(story,t,width),lambda path: score(story,path),width
        if story['uzbekistan']=='disco':
            from uzbekistan.mall.disco import draw
            from uzbekistan.mall.disco_sound import score
            return lambda t: draw(story,t,width),lambda path: score(story,path),width
        if story['uzbekistan']=='mall':
            from uzbekistan.mall.film import draw
            from uzbekistan.mall.sound import score
            return lambda t: draw(story,t,width),lambda path: score(story,path),width
        if story['uzbekistan'] in ('outside','inside'):
            from uzbekistan.chorsu.film import draw
            from uzbekistan.chorsu.sound import score
            return lambda t: draw(story,t,width),lambda path: score(story,path),width
        from uzbekistan.film import draw
        from uzbekistan.music import score
        if story['uzbekistan'] not in ('tea','city'):
            raise ValueError('Unknown Uzbekistan reel')
        return lambda t: draw(story,t,width),lambda path: score(story,path),width
    if 'paris' in story:
        from paris.film import draw
        from paris.music import score
        if story['paris'] not in ('scarf','sled'):
            raise ValueError('Unknown Paris reel')
        return lambda t: draw(story,t,width), lambda path: score(story,path), width
    if 'short' in story:
        from importlib import import_module
        from shorts.stage import validate
        if story['short'] not in ('arcade','photo','perfume'):
            raise ValueError('Unknown short')
        validate(story)
        scene = import_module('shorts.'+story['short'])
        def soundtrack(path):
            from shorts.music import score
            score(story,path)
        return lambda t: scene.draw(story,t,width),soundtrack,width
    if 'actors' in story:
        import studio
        def render(s, path):
            from orchestra import render as mix
            mix(s, path)
        studio.validate(story)
        return lambda t: studio.frame(story, t), lambda path: render(story, path), 1080
    from duck_game import draw, validate
    def score(s, path):
        from duck_score import score as mix
        mix(s, path)
    validate(story)
    return lambda t: draw(story, t, width), lambda path: score(story, path), width


def sheet(draw, times, path):
    from PIL import Image, ImageDraw
    cols = min(6, len(times))
    out = Image.new('RGB', (cols*189, ((len(times)+cols-1)//cols)*352), '#201832')
    pen = ImageDraw.Draw(out)
    for i, at in enumerate(times):
        frame = round(at*FPS)
        s = draw(frame/FPS)
        img = Image.frombytes('RGB', (s.get_width(), s.get_height()),
                              bytes(s.get_data()), 'raw', 'BGRX')
        x, y = (i%cols)*189, (i//cols)*352
        out.paste(img.resize((189,336), Image.Resampling.LANCZOS), (x,y))
        pen.text((5+x,336+y), f'{frame/FPS:.2f} s', fill='white')
    out.save(path, quality=92)


def verify(movie, width, count):
    probe = sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(movie)])
    streams = json.loads(probe)['streams']
    v,a = streams
    if (v['codec_name'],v['width'],v['height'],v['pix_fmt'],
            v['avg_frame_rate'],int(v['nb_frames'])) != (
                'h264',width,width*16//9,'yuv420p',f'{FPS}/1',count):
        raise ValueError('Unexpected video format or frame count')
    if (a['codec_name'],int(a['sample_rate']),a['channels']) != ('aac',48000,2):
        raise ValueError('Expected AAC stereo at 48 kHz')
    if any(abs(float(stream['duration'])-count/FPS) > .025 for stream in streams):
        raise ValueError('Duration differs from script. Render again after timing changes.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('script', type=Path)
    parser.add_argument('mode', choices=['sheet','draft','final','remix'])
    parser.add_argument('--times', type=float, nargs='+', help='Sheet only, in seconds')
    args = parser.parse_args()
    story = json.loads(args.script.read_text(encoding='utf8'))
    name, mode = args.script.stem, args.mode
    build = Path('build')
    build.mkdir(exist_ok=True)
    width = 1080 if mode == 'final' else 360
    draw, audio, src = renderers(story, width)
    n = round(story['duration']*FPS)
    if mode == 'sheet':
        times = args.times or story.get('frames') or [i*(n-1)/(12*FPS) for i in range(12)]
        if not all(0 <= round(t*FPS) < n for t in times):
            parser.error('Frame outside story')
        sheet(draw, times, build/(name+'.jpg'))
        return
    master = (build if 'actors' in story else Path('.'))/(name+'.mp4')
    dest = master if mode == 'final' else build/(name+'-'+mode+'.mp4')
    with tempfile.TemporaryDirectory(dir=build) as tmp:
        wav, movie = Path(tmp)/'score.wav', Path(tmp)/'render.mp4'
        audio(wav)
        if mode == 'remix':
            video = ['-i',str(master)]
            codec = ['-c:v','copy']
        else:
            video = ['-f','rawvideo','-s',f'{src}x{src*16//9}','-r',str(FPS),
                     '-pix_fmt','bgra','-i','pipe:0']
            codec = ['-vf',f'scale={width}:-2','-c:v','libx264','-threads','5',
                     '-preset','veryfast' if mode=='draft' else 'medium','-tune','animation',
                     '-crf','23' if mode=='draft' else ('22' if 'short' in story else '20'),'-pix_fmt','yuv420p']
            if mode == 'final' and ('paris' in story or 'uzbekistan' in story):
                codec += ['-maxrate','3500k' if story.get('uzbekistan') in ('mall','disco') else '3660k','-bufsize','4850k']
            if mode == 'final' and story.get('short') == 'perfume':
                # Limit bursts from the flower arch during fast camera moves.
                codec += ['-maxrate','4200k','-bufsize','6400k']
        cmd = ['ffmpeg','-v','error',*video,'-i',str(wav),'-map','0:v:0','-map','1:a:0',
               *codec,'-c:a','aac','-b:a','256k' if 'paris' in story or 'uzbekistan' in story else '192k','-ar','48000','-ac','2',
               '-movflags','+faststart',str(movie)]
        if mode=='remix':
            sp.run(cmd,check=True)
        else:
            with sp.Popen(cmd, stdin=sp.PIPE) as proc:
                with proc.stdin:
                    for i in range(n):
                        frame = draw(i/FPS)
                        proc.stdin.write(frame.get_data())
            if proc.returncode:
                raise RuntimeError(f'ffmpeg returned {proc.returncode}')
        verify(movie, 360 if mode=='draft' else 1080, n)
        movie.replace(dest)
    print(dest)


if __name__=='__main__':
    main()
