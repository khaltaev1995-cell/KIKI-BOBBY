"""Build the thumbnail from the actual episode palette, models and props."""
from PIL import Image
from .film import *

def draw_cover():
    t=3.2
    s=start(t,1920)
    background(0,t,3)
    actor(0,t,'k',148,340,2.24,'teasing',tilt=.1,look=(.84,-.23),sh=False)
    actor(0,t,'b',493,351,2.12,'stunned',tilt=.058,look=(.91,-.51),sh=False)
    desk(309)
    printer(321,345,1.22,t,buzz=1)
    duck(t,314,184,1.56,'amazed',tilt=-.16,flap=.86,sh=False,up=-.03)
    photo('b',87,65,.56,-.29)
    photo('d',578,55,.51,.26)
    forearm(211,285,272,215)
    spark(463,55,13);spark(249,113,10);spark(370,51,14)
    pencils(619,359,1.16)
    finish(t)
    return s

if __name__=='__main__':
    surface=draw_cover()
    im=Image.frombytes('RGB',(1920,1080),bytes(surface.get_data()),'raw','BGRX')
    im.resize((1280,720),Image.Resampling.LANCZOS).save('Kiki_Bobby_Office_Cover.jpg',quality=95,subsampling=0)

