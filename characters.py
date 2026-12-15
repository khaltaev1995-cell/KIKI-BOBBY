import cairo as C
from math import *
K='321c35';G='f29b31';B='9e4528';W='fff2cf';A='514779';L='9083bb';D='33284e'
def color(f):c.set_source_rgb(*(int(f[i:i+2],16)/255 for i in (0,2,4)))
def push(x=0,y=0,r=0,a=1,b=1):c.save();c.translate(x,y);c.rotate(r);c.scale(a,b)
def pop():c.restore()
painter=None
def end(f,k,w):
 if f:(painter or color)(f);c.fill_preserve()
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
def eye(x,y,a,b,dx,dy,cat=False,closed=False):
 if closed:line(K,4,x-a,y+3,(x,y-9,x+a,y+3,x+a,y+3));return
 e(x,y,a,b,'fffdf4',K,2.6);x+=dx*a*.45;y+=dy*b*.4
 if cat:e(x,y,a*.57,b*.62,'77e7bb',K,1.6)
 e(x,y,a*.35 if cat else a*.49,b*.5,K);e(x+2,y-4,2.8,3,'ffffff')
def paw(x,y,a,f):
 e(x,y,a,a*.82,f,K,3)
 for j in [-1,1]:line(K,1.6,x+j*a*.31,y+a*.69,(x+j*a*.29,y+a*.4))
def cat(x,y,face,run,air,point,tickle,*,look=(.1,.6),blink=False,laugh=False,mood=None,phase=None):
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
  if phase is not None:
   dx,dy=stride(phase,j,run)
   u=j*25+dx*(9+12*run);v=39-dy*(8+9*run)
   limb((j*20,17),(u,v),17,A,j,16)
  else:line(K,17,j*20,17,(u,v));line(A,12,j*20,17,(u,v))
  paw(u,v,11,W)
 push(4,-16,.09*sin(5*t)-.14*point)
 for j in [-1,1]:
  p(A,K,4,j*48,-8,(j*52,-52),(j*16,-32));p('ff93a4',None,0,j*42,-21,(j*46,-42),(j*29,-29))
 p(A,K,4,-47,-17,(-38,-51,42,-49,48,-12),(55,6),(48,6),(55,14),(35,46,-38,43,-54,14),(-47,9),(-54,6))
 for j in [-1,1]:
  e(j*12+5,17,17,12,W)
  if not mood:eye(5+j*18,-3,16,16,*look,True,blink)
  if not mood:line(K,3,j*30,-25,(j*14,-21-j*5))
  for v in [0,7]:line(K,1.8,j*31,15+v,(j*62,10+v*2))
 if painter:
  for j in [-1,1]:
   line(D,4,j*14,-34,(j*12,-29))
   e(32*j,12,7,3,'e58aa6')
  line(D,5,0,-36,(0,-27))
 if mood:expression(mood,5,-3,1,look,blink)
 p('f58492',K,2,0,12,(12,12),(6,18))
 if mood:mouth(mood,6,23,.9)
 elif laugh:e(6,26,12,8,K);e(6,30,7,3,"ff8391")
 else:line(K,2.5,-3,21,(3,25,6,19,6,18),(9,25,18,23,21,17))
 pop()
 if point:
  u=30+78*point;line(K,18,22,25,(u,19));line(A,13,22,25,(u,19));paw(u,19,12,W);line(K,10,u+5,14,(u+18,14));line(W,6,u+5,14,(u+18,14))
 pop()
def dog(x,y,face,run,tilt,sneeze,*,look=(.3,.2),blink=False,pant=False,ear=0,cross=False,mood=None,phase=None):
 push(x,y,0,face,1)
 a=sin(21*t);b=cos(21*t)
 for k,w in [(K,24),(G,17)]:line(k,w,-43,107,(-105,127,-99,55+22*a,-123,70+24*a))
 e(-122,70+24*a,10,11,W,K,2)
 for j in [-1,1]:
  u=j*(35+39*a*run);v=158+j*b*17*run
  if phase is not None:
   dx,dy=stride(phase+0,j,run)
   u=j*28+dx*(14+22*run);v=158-dy*(18+17*run)
   limb((j*28,107),(u,v),36,B,1,33)
  else:  line(K,36,j*28,107,(u,v));line(B,29,j*28,107,(u,v))
  paw(u+7,v,23,W)
 e(-6,101,62,55,G,K,4);e(9,110,37,40,W)
 for j in [-1,1]:
  u=j*(48-37*a*run);v=143-j*b*23*run
  if phase is not None:
   dx,dy=stride(phase+0.5,j,run)
   u=j*39+dx*(14+22*run);v=161-dy*(18+17*run)
   limb((j*39,90),(u,v),29,G,-1,40)
  else:  line(K,29,j*39,90,(u,v));line(G,22,j*39,90,(u,v))
  paw(u+5,v,19,W)
 e(0,69,62,16,'15bfae',K,4);e(16,85,12,12,'ffcf38',K);e(13,81,3,3,W)
 push(0,0,tilt)
 e(64,-33,31,50,B,K,4,-.4-run*.6-ear)
 e(0,-3,83,83,G,K,5);e(-24,-62,32,12,'ffbd57',None,0,-.29)
 p(G,K,3,-32,-79,(-35,-96),(-17,-85),(-18,-99),(5,-85))
 e(-68,-18,31,67,B,K,4,.36+run*(.96+.29*a)+.13*sin(8*t)+ear);e(-78,-16,9,30,'bf5732',None,0,.32)
 e(-6,-17,33,42,B)
 if painter:
  for i in range(3):
   line('ffcd68',3,-43+i*6,17,(-46+i*6,23))
  e(-20,-76,19,3,'ffe894',r=-.29)
 if mood:expression(mood,22,-17,1.48,look,blink)
 else:
  for j in [-1,1]:
   eye(22+27*j,-17,24,32,(look[0]-j*.8 if cross else look[0]),look[1],False,blink or sneeze>.35)
   line(K,5,22+j*34,-57,(22+j*16,-61+6*sin(t*5)))
 e(30,40,39,27,K)
 if mood:e(30,40,37,25,W);mouth(mood,32,55,1.6)
 elif run or pant:
  e(36,62,19,21+6*a,'ff657b',K,3);line('bb3651',2,36,53,(36,67))
 elif sneeze<.4:e(28,45,34,14,W);e(34,51,11,10,K)
 e(36,25,59,26,W,K,3);e(64,15,26,17,K);e(57,10,10,4,'806477')
 if painter:
  e(74,12,4,2,'c494a4',r=.26)
  line('fff6bf',2,32,17,(37,12))
 for m,n in [(6,21),(15,29),(-2,30)]:e(m,n,2,2,B)
 pop();pop()

from rig import FACES, stride, joint

def limb(root, tip, width, fill, bend, length):
    mid=joint(root,tip,length,bend)
    for col,w in [(K,width),(fill,width-5)]:
        line(col,w,*root,mid,tip)

def expression(name,x,y,size,look,blink):
    row,col=FACES[name]
    push(x,y,0,size,size)
    for j in [-1,1]:
        eye(j*18,0,16,[16,18,13,17,15][row],*look,bool(painter and size==1),blink or row==4)
        line(K,3,j*31,-22-row%2*4,(j*9,[-22,-29,-16,-31,-20][row]))
    pop()

def mouth(name,x,y,size):
    col=FACES[name][1]
    push(x,y,0,size,size)
    if col in (2,3):
        e(0,0,6 if col==2 else 14,8,K)
        if col==3:e(0,4,9,4,'ff8496')
    else:
        h=[2,10,0,0,-9,0][col]
        line(K,3,-11,0,(-6,h,6,h,11,0))
    pop()
