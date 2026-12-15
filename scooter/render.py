from functools import partial
from landscape import N, FPS, LENGTH, cli, render as render_clip, sheet as sheet_clips
from .assemble import BUILD
from .film import draw
from .timing import TITLES
MAXRATE,BUFSIZE='5400k','7200k'
render=partial(render_clip,draw=draw,build=BUILD,maxrate=MAXRATE,bufsize=BUFSIZE)
sheet=partial(sheet_clips,draw=draw,build=BUILD)

if __name__=='__main__':
    cli(draw,BUILD,len(TITLES),MAXRATE,BUFSIZE)
