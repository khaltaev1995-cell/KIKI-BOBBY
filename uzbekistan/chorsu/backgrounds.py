"""Run python3 -m uzbekistan.chorsu.backgrounds from the repository root."""
from pathlib import Path
from .market import start,place,m,paint
from .props import counter

def background(name,width=1080,t=0):
    s=start(t,width)
    m.painter=paint
    place(name,max(2,(width+359)//360),t)
    if name=='inside':counter()
    return s

if __name__=='__main__':
    for name in ('outside','inside'):
        background(name).write_to_png(str(Path(__file__).with_name(name+'.png')))
