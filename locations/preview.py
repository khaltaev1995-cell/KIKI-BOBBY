"""python3 -m locations.preview [place] [--clean] [--cast]"""
from pathlib import Path
import argparse
from PIL import Image
import characters as m
import art
from .scenes import background,LOCATIONS

def draw(name,t=1,d=0,width=540,live=True,cast=False):
    s=m.C.ImageSurface(m.C.FORMAT_RGB24,width,width*16//9)
    c=m.c=m.C.Context(s)
    c.scale(width/360,width/360)
    c.set_line_cap(1)
    c.set_line_join(1)
    m.painter=art.paint
    m.t=t
    y=background(t,name,d,live=live)
    if cast:
        from acting import act
        for x,kind,z,face,state in [(91,'cat',1.34,1,'scheme'),(259,'dog',.69,-1,'watch')]:
            art.shadow(x,y,89,12,.5)
            act(kind,t,x,y,z,face,[(0,state)],[])
    return s

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('place',choices=[*LOCATIONS,'all'],nargs='?',default='all')
    parser.add_argument('--clean',action='store_true')
    parser.add_argument('--cast',action='store_true')
    parser.add_argument('--width',type=int,default=1080)
    parser.add_argument('--out',type=Path,default=Path('build/locations'))
    args=parser.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    if args.width<90 or args.width%9:
        parser.error('width must be a multiple of nine and at least 90')
    atlas=Image.new('RGB',(5*288,2*512))
    for i,key in enumerate(LOCATIONS):
        if args.place not in (key,'all'):
            continue
        surface=draw(key,t=1.35,width=args.width,live=not args.clean,cast=args.cast)
        surface.write_to_png(str(args.out/(key+'.png')))
        img=Image.frombytes('RGB',(args.width,args.width*16//9),bytes(surface.get_data()),'raw','BGRX')
        atlas.paste(img.resize((288,512),Image.Resampling.LANCZOS),((i%5)*288,i//5*512))
    if args.place=='all':
        atlas.save(args.out/'catalog.jpg',quality=94,subsampling=0)

if __name__=='__main__':
    main()
