from functools import partial
from landscape import N, FPS, LENGTH, cli, render as render_clip, sheet as sheet_clips
from .assemble import BUILD
from .film import draw
from .cast import CALLS as TITLES
MAXRATE,BUFSIZE='4650k','6400k'
render=partial(render_clip,draw=draw,build=BUILD,maxrate=MAXRATE,bufsize=BUFSIZE)
sheet=partial(sheet_clips,draw=draw,build=BUILD)

if __name__=='__main__':
    cli(draw,BUILD,len(TITLES),MAXRATE,BUFSIZE)
