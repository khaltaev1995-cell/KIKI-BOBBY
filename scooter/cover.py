"""Render a YouTube cover directly with the episode rigs."""
from PIL import Image
import art
import characters as m
from .art import backdrop, rider, balloon

def cover():
    s=m.C.ImageSurface(m.C.FORMAT_RGB24,1280,720)
    c=m.c=m.C.Context(s)
    c.scale(2,2)
    c.set_line_join(1)
    c.set_line_cap(1)
    m.t=t=.61
    m.painter=art.paint
    backdrop(0,t,40,1,2)
    rider('p',t,310,279,1.27,'happy')
    balloon(370,111,t,1.16,(347,204))
    rider('k',t,138,348,1.91,'thrilled',roll=-.075,gaze=(.9,-.44),voice=.54)
    rider('b',t,503,348,1.91,'thrilled',face=-1,gaze=(.93,-.35),roll=.05,voice=.78)
    frame=Image.frombytes('RGB',(1280,720),bytes(s.get_data()),'raw','BGRX')
    frame.save('Kiki_Bobby_Scooter_Cover.jpg',quality=95,subsampling=0)

if __name__=='__main__':
    cover()
