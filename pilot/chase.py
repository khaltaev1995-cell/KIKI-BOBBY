import cairocffi as C,sys,random
from math import *
K='321c35';G='f29b31';B='9e4528';W='fff2cf';A='514779';L='9083bb';D='33284e'
def color(f):c.set_source_rgb(*(int(f[i:i+2],16)/255 for i in (0,2,4)))
def push(x=0,y=0,r=0,a=1,b=1):c.save();c.translate(x,y);c.rotate(r);c.scale(a,b)
def pop():c.restore()
def end(f,k,w):
 if f:color(f);c.fill_preserve()
 if k:color(k);c.set_line_width(w);c.stroke()
 c.new_path()
def e(x,y,a,b,f,k=None,w=3,r=0):
 push(x,y,r,a,b);c.arc(0,0,1,0,2*pi);pop();end(f,k,w)
def p(f,k,w,x,y,*ps):
 c.move_to(x,y)
 for q in ps:(c.line_to if len(q)==2 else c.curve_to)(*q)
 if f:c.close_path()
 end(f,k,w)
def line(k,w,*q):p(None,k,w,*q)
def box(x,y,a,b,f):color(f);c.rectangle(x,y,a,b);c.fill()
def clamp(a):return max(0,min(1,a))
def s(a,b):return .5-.5*cos(pi*clamp((t-a)/(b-a)))
def jump(a,b):
 u=clamp((t-a)/(b-a));return 4*u*(1-u)
def eye(x,y,a,b,dx,dy,cat=False,closed=False):
 if closed:line(K,4,x-a,y+3,(x,y-9,x+a,y+3,x+a,y+3));return
 e(x,y,a,b,'fffdf4',K,2.6);x+=dx*a*.45;y+=dy*b*.4
 if cat:e(x,y,a*.57,b*.62,'77e7bb',K,1.6)
 e(x,y,a*.35 if cat else a*.49,b*.5,K);e(x+2,y-4,2.8,3,'ffffff')
def paw(x,y,a,f):
 e(x,y,a,a*.82,f,K,3)
 for j in [-1,1]:line(K,1.6,x+j*a*.31,y+a*.69,(x+j*a*.29,y+a*.4))
def cat(x,y,face,run,air,point,tickle):
 push(x,y,.08*sin(15*t)*run,face,1)
 # tail
 q=sin(6*t)
 for k,w in [(K,21),(A,15)]:
  if tickle>0:line(k,w,20,26,(110,10,56+49*tickle,56+100*tickle,68+8*q,32+120*tickle))
  else:line(k,w,-24,11,(-91,34,-98,-65+18*q,-123,-28+13*q))
 if tickle>0:e(68+8*q,32+120*tickle,9,10,W,K,2)
 e(-10,13,47,29,A,K,4);e(3,22,29,16,L)
 for j in [-1,1]:
  u=j*(29+run*21*sin(23*t)+air*26);v=39+run*9*cos(23*t)*j-air*20
  line(K,17,j*20,17,(u,v));line(A,12,j*20,17,(u,v));paw(u,v,11,W)
 push(4,-16,.09*sin(5*t)-.14*point)
 for j in [-1,1]:
  p(A,K,4,j*48,-8,(j*52,-52),(j*16,-32));p('ff93a4',None,0,j*42,-21,(j*46,-42),(j*29,-29))
 p(A,K,4,-47,-17,(-38,-51,42,-49,48,-12),(55,6),(48,6),(55,14),(35,46,-38,43,-54,14),(-47,9),(-54,6))
 for j in [-1,1]:
  e(j*12+5,17,17,12,W)
  eye(5+j*18,-3,16,16,.65 if run or point else .1,.6,True,18.95<t<19.55 or t>23.4)
  line(K,3,j*30,-25,(j*14,-21-j*5))
  for v in [0,7]:line(K,1.8,j*31,15+v,(j*62,10+v*2))
 p('f58492',K,2,0,12,(12,12),(6,18))
 line(K,2.5,-3,21,(3,25,6,19,6,18),(9,25,18,23,21,17))
 pop()
 if point:
  u=30+78*point;line(K,18,22,25,(u,19));line(A,13,22,25,(u,19));paw(u,19,12,W);line(K,10,u+5,14,(u+18,14));line(W,6,u+5,14,(u+18,14))
 pop()
def dog(x,y,face,run,tilt,sneeze):
 push(x,y,0,face,1)
 a=sin(21*t);b=cos(21*t)
 for k,w in [(K,24),(G,17)]:line(k,w,-43,107,(-105,127,-99,55+22*a,-123,70+24*a))
 e(-122,70+24*a,10,11,W,K,2)
 for j in [-1,1]:
  u=j*(35+39*a*run);v=158+j*b*17*run
  line(K,36,j*28,107,(u,v));line(B,29,j*28,107,(u,v));paw(u+7,v,23,W)
 e(-6,101,62,55,G,K,4);e(9,110,37,40,W)
 for j in [-1,1]:
  u=j*(48-37*a*run);v=143-j*b*23*run
  line(K,29,j*39,90,(u,v));line(G,22,j*39,90,(u,v));paw(u+5,v,19,W)
 e(0,69,62,16,'15bfae',K,4);e(16,85,12,12,'ffcf38',K);e(13,81,3,3,W)
 push(0,0,tilt)
 e(64,-33,31,50,B,K,4,-.4-run*.6)
 e(0,-3,83,83,G,K,5);e(-24,-62,32,12,'ffbd57',None,0,-.29)
 p(G,K,3,-32,-79,(-35,-96),(-17,-85),(-18,-99),(5,-85))
 e(-68,-18,31,67,B,K,4,.36+run*(.96+.29*a)+.13*sin(8*t));e(-78,-16,9,30,'bf5732',None,0,.32)
 e(-6,-17,33,42,B)
 for j in [-1,1]:
  eye(22+27*j,-17,24,32,.56 if run else (-.25 if 14<t<19 else .3),-1 if 5<t<7 or 14<t<21 else .2,False,sneeze>.35 or 19<t<21.45 or t%4.6<.12)
  line(K,5,22+j*34,-57,(22+j*16,-61+6*sin(t*5)))
 e(30,40,39,27,K)
 if run or t>21.6:
  e(36,62,19,21+6*a,'ff657b',K,3);line('bb3651',2,36,53,(36,67))
 elif sneeze<.4:e(28,45,34,14,W);e(34,51,11,10,K)
 e(36,25,59,26,W,K,3);e(64,15,26,17,K);e(57,10,10,4,'806477')
 for m,n in [(6,21),(15,29),(-2,30)]:e(m,n,2,2,B)
 pop();pop()
def draw(i):
 global t,c
 t=i/24;surf=C.ImageSurface(C.FORMAT_RGB24,720,1280);c=C.Context(surf);c.scale(1.8,1.8);c.set_line_cap(1);c.set_line_join(1)
 z=1+.33*s(4,5)-.33*s(8,9)+.4*s(13,14)-.4*s(18,18.8)+.26*s(21.6,23)
 push(200,356+9*sin(80*t)*jump(19,19.4),0,z,z);c.translate(-200,-356)
 speed=220*min(t,3.2)+235*max(0,min(t-9,1.8))-235*max(0,min(t-11.6,1.8))+220*max(0,t-23)
 g=C.LinearGradient(0,0,0,480);g.add_color_stop_rgb(0,.3,.76,.88);g.add_color_stop_rgb(1,1,.96,.73);c.set_source(g);c.paint()
 for j in range(5):
  x=j*230-speed*.12%230
  for h in (-1,1,0):e(x+h*39,110+63*(j%2)+h*h*18,46,32,'fffaf0')
 for j in range(-1,6):
  x=j*115-speed*.36%115;e(x,410,95,145+j%3*28,'68bf9a');e(x-22,368,65,109+j%3*28,'8dd690')
 for j in range(12):
  x=j*46-speed%46;y=390+5*sin(j*7)
  p('e1ac69',None,0,x,510,(x,y),(x+20,y-18),(x+41,y),(x+41,510));box(x+4,y,4,100,'faca89')
 box(0,460,400,260,'a3d660');box(0,507,400,154,'f9ce89');box(0,514,400,137,'ffe0a3')
 for j in range(30):
  x=(j*137-speed)%460-30;e(x,526+j*31%119,8+j%4*4,2,'efbf80')
  if j%2:e(x,469+j%9*4,5,4,'fff5d5')
  else:e(x,670+j%5*8,11,4,'7ebe59')
 run=float(t<3.3 or 9<t<10.8 or 11.6<t<13.4 or t>23)
 face=-1 if 6.1<t<7.35 or 11.05<t<13.65 else 1
 x=124+80*s(2.5,3.4)+39*s(9,10.8)-91*s(11.6,13.4)+46*s(13.5,14.2)+run*7*sin(15*t)+370*s(23.4,24.9)
 sneeze=jump(18.85,19.45)
 y=399-19*abs(sin(10.5*t))*run+9*sin(5*t)+23*sneeze+12*jump(3.4,3.72)
 tilt=.05*sin(6*t)-.3*jump(4.4,6.1)-.18*jump(6.1,7.3)-.32*jump(17.7,18.95)+.62*sneeze-.4*jump(19.5,21.25)
 e(x,567,91,12,'e8ac70')
 dog(x,y,face,run,tilt,sneeze)
 u=s(2.42,3.52);h=jump(2.42,3.52);flight=jump(19,21.45)
 cx=(302+11*sin(t*12))*(1-u)+(x+tilt*85*face)*u+44*sin(2*pi*clamp((t-19)/2.45))
 cy=(515-23*abs(sin(t*11)))*(1-u)+(y-135)*u-183*h-201*flight
 if u<1:e(cx,564,50*(1-u),7,'e8ac70')
 point=jump(7.42,8.99)+jump(10.81,11.6)
 cat(cx,cy,-1 if 1.4<t<2.8 or 10.8<t<13.6 else 1,1-u,max(h,flight),min(1,point*2),s(14,15.4)-s(18.9,19.15))
 if 3.65<t<5.25 or 21.52<t<22.9:
  push(x+111,y-73,.14*sin(7*t))
  for k,w in [(K,15),('fff6d2',9)]:line(k,w,-14,-17,(-14,-40,23,-38,14,-17),(9,-8,0,-13,0,1))
  e(0,17,7,7,'fff6d2',K,3);pop()
 if 19<t<19.5:
  for j in range(8):e(x+56+(t-19)*(200+j*55),y+50+(t-19)*(j*75-130),9,4,'ffffff',None,0,.4)
 pop();return bytes(surf.get_data())
if __name__=='__main__':
 import multiprocessing as mp
 with mp.Pool(5) as pool:
  for z in pool.imap(draw,range(600)):sys.stdout.buffer.write(z)
