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
 push(x,y,0,a/16,b/17)
 if closed>=.94:
  line(K,3.5,-13,3,(-6,-6,7,-6,13,3))
  pop();return
 natural=getattr(painter,'rim',False) and closed>0
 if natural:
  push()
  c.translate(0,closed*2)
  c.scale(1,1-closed)
  c.arc(0,0,16.6,0,2*pi)
  c.clip()
  c.scale(1,1/(1-closed))
  c.translate(0,-closed*2)
 else:
  c.translate(0,closed*2)
  c.scale(1,1-closed)
 e(0,0,16,17,'fffdf4',K,2.3)
 push()
 c.scale(15,16);c.arc(0,0,1,0,2*pi);c.clip();c.scale(1/15,1/16)
 push(max(-1,min(1,dx))*6,max(-1,min(1,dy))*6)
 e(0,0,10.4,12.6,'148e84' if cat else '935133',K,1.6)
 e(0,3,9.1,8.9,'6df5bf' if cat else 'ffc061')
 e(0,-1,6.8 if cat else 7.8,9,K)
 e(-3.1,-5.3,3.4,3.8,'ffffff')
 e(3.9,3,1.45,1.55,'fffff2')
 pop();pop()
 if natural:
  pop()
  e(0,closed*2,16.2,16.75*(1-closed),None,K,2.25)
  c.translate(0,closed*2)
  c.scale(1,1-closed)
 if cat:line(K,1.8,-10,-13,(-2,-19,10,-18,14,-8))
 pop()

def paw(x,y,a,f):
 e(x,y,a,a*.82,f,K,3)
 for j in [-1,1]:line(K,1.6,x+j*a*.31,y+a*.69,(x+j*a*.29,y+a*.4))
def cat(x,y,face,run,air,point,tickle,*,look=(.1,.6),blink=False,laugh=False,mood=None,phase=None,gesture=None,lean=0,tail=0,reach=None,kick=None,helmet=None,voice=0):
 push(x,y,.08*sin(15*t)*run,face,1)
 # The tip follows the same path as the tail, including the tickle pose.
 q=sin(6*t)
 if phase is not None:
  c.translate(0,-3*abs(sin(2*pi*phase)))
 if tickle>0:
  path=(20,26,(110,10,56+49*tickle,56+100*tickle,68+8*q,32+120*tickle))
 else:
  path=(-24,11,(-115,58,-101,-79+13*q-65*tail,-117+33*tail,-33+16*q-71*tail+tail*9*sin(19*t)))
 for k,w in [(K,23),(A,17)]:
  line(k,w,*path)
 push()
 c.set_dash([15,7,8,6,9,1000])
 x1,y1,x2,y2,tx,ty=path[-1]
 c.move_to(tx,ty);c.curve_to(x2,y2,x1,y1,*path[:2])
 color(L);c.set_line_width(16);c.set_line_cap(0);c.stroke()
 pop()
 e(tx,ty,8.6,8.6,W)
 e(-10,13,47,29,A,K,4);e(3,22,29,16,L)
 for j in [-1,1]:
  u=j*(29+run*21*sin(23*t)+air*26);v=39+run*9*cos(23*t)*j-air*20
  if kick is not None and j<0:
   u,v=-26-30*kick,39-23*kick
   limb((-20,17),(u,v),17,A,-1,17)
  elif phase is not None:
   dx,dy=stride(phase,j,run)
   u=j*25+dx*(9+12*run);v=39-dy*(8+9*run)
   limb((j*20,17),(u,v),17,A,j,16)
  else:line(K,17,j*20,17,(u,v));line(A,12,j*20,17,(u,v))
  paw(u,v,11,W)
 # A loose scarf knot trails behind the head.
 push(-32,19,.16*sin(6*t)+.16*run*sin(17*t))
 p('df213d',K,2,-3,0,(-18,-2,-28,7,-44,-4),(-38,6),(-45,11),(-22,17,-14,10,-3,8))
 line('ff9866',2,-11,5,(-25,11,-31,7,-34,7))
 pop()
 p('fb3449',K,2.5,-41,5,(-11,16,19,15,39,5),(35,21),(9,31),(-3,40),(-36,22))
 line('ff8870',2,-18,23,(-1,31),(15,24))
 e(-36,17,8,8,'ff4754',K,2)
 push(4,-18,.055*sin(5*t)-.14*point+lean)
 for j in [-1,1]:
  twitch=.17*max(0,sin(4*t+j))**12
  push(j*34,-24,j*(twitch+.06*run*sin(t*17)),j,1)
  p(A,K,3.3,-23,-6,(13,-38,23,-39,18,12),(7,17))
  p('f990a1',None,0,-9,-4,(13,-26,14,-29,12,3),(5,7))
  p(L,None,0,7,6,(13,-5),(8,-3),(6,-10),(-3,1))
  pop()
 p(A,K,3.5,-46,-11,(-46,-40,29,-58,46,-15),(49,-6,52,-4,57,-2),(51,2),(58,9),(52,10),(54,15),(34,46,-28,45,-53,16),(-48,13),(-57,8),(-51,5),(-57,0),(-46,-2))
 push(-1,-37,.065*sin(7*t))
 p(A,K,2.8,-18,1,(-11,-19,13,-28,22,-10),(12,-16,8,-9,7,-5),(14,-9,20,-3,20,1),(9,0,-3,4,-18,1))
 if getattr(painter,'rim',False):
  p('9970d8',None,0,-17,-1,(-6,1,11,-3,19,0),(6,6,-7,6,-17,-1))
  line('ebccff',1.7,-12,-6,(-6,-16,7,-19,10,-16))
 else:p(A,None,0,-18,0,(20,0),(16,6),(-10,6))
 line('b19edf',2.5,-10,-5,(-4,-13,5,-17,11,-14))
 pop()
 for j in [-1,1]:
  push(0,0,0,j,1)
  p(D,None,0,9,-38,(18,-37),(11,-29))
  p(D,None,0,42,0,(52,0),(41,6))
  p(D,None,0,40,8,(50,9),(39,13))
  pop()
 p(W,None,0,-33,13,(-23,1,-6,12,5,10),(16,10,32,4,38,14),(36,39,-19,44,-33,13))
 for j in [-1,1]:
  e(j*34,15,7,3,'ff99a0')
  for dot in range(3):e(j*(21+3*dot),15+dot%2*3,.93,.93,'c48278')
  for v in [0,7]:line(K,1.5,j*29,15+v,(j*63,9+v*2+2*sin(t*5)))
 expression(mood or ('laughing' if laugh else 'smug'),4,-5,1,look,blink)
 p('fb8192',K,1.9,-2,12,(-1,9,10,9,11,12),(10,15,6,17,5,17),(2,17,-1,15,-2,12))
 e(2,12,1.7,.8,'fff6de')
 mouth(mood or ('laughing' if laugh else 'smug'),5,22,.86,voice)
 if (not voice) and (laugh or mood in ('laughing','thrilled','delighted','smug','teasing')):
  for j in (-1,1):
   a=5+j*7
   p('fffdf4',K,.65,a-2,22,(a+2,22),(a,26))

 if callable(helmet): helmet()
 elif helmet: sport_cap(1,-31,.86,helmet)
 pop()
 if gesture=='scheme':
  for j in [-1,1]:
   waving=j*4*sin(t*25)
   paw(5+j*8,22+waving,10,W)
 elif gesture=='giggle':
  line(K,16,-22,27,(-2,12));line(A,12,-22,27,(-2,12))
  paw(1,11+sin(t*19)*2,11,W)
 elif reach is not None:
  u,v=reach
  line(K,17,24,27,(u,v));line(A,12,24,27,(u,v));paw(u,v,11,W)
 elif point:
  u=30+78*point;line(K,18,22,25,(u,19));line(A,13,22,25,(u,19));paw(u,19,12,W);line(K,10,u+5,14,(u+18,14));line(W,6,u+5,14,(u+18,14))
 pop()
def dog(x,y,face,run,tilt,sneeze,*,look=(.3,.2),blink=False,pant=False,ear=0,cross=False,mood=None,phase=None,reach=None,kick=None,helmet=None,voice=0):
 push(x,y,0,face,1)
 a=sin(21*t);b=cos(21*t)
 if not run:a=sin(7*t)
 for k,w in [(K,24),(G,17)]:line(k,w,-43,107,(-105,127,-99,55+22*a,-123,70+24*a))
 e(-122,70+24*a,10,11,W,K,2)
 for j in [-1,1]:
  u=j*(35+39*a*run);v=158+j*b*17*run
  if kick is not None and j<0:
   u,v=-35-68*kick,158-44*kick
   limb((-28,107),(u,v),36,B,1,38)
  elif phase is not None:
   dx,dy=stride(phase+0,j,run)
   u=j*28+dx*(14+22*run);v=158-dy*(18+17*run)
   limb((j*28,107),(u,v),36,B,1,33)
  else:  line(K,36,j*28,107,(u,v));line(B,29,j*28,107,(u,v))
  paw(u+7,v,23,W)
 e(-6,101,62,55,G,K,4);e(9,110,37,40,W)
 for j in [-1,1]:
  if j==1 and reach is not None:continue
  u=j*(48-37*a*run);v=143-j*b*23*run
  if phase is not None:
   dx,dy=stride(phase+0.5,j,run)
   u=j*39+dx*(14+22*run);v=161-dy*(18+17*run)
   limb((j*39,90),(u,v),29,G,-1,40)
  else:  line(K,29,j*39,90,(u,v));line(G,22,j*39,90,(u,v))
  paw(u+5,v,19,W)
 e(0,70,63,21,'15bfae',K,4)
 line('91ffce',2,-46,77,(-13,88,35,84,47,78))
 push(15,96,.17*sin(t*9)*(run+.25))
 e(0,-8,4,6,'ffcf38',K,1.5)
 e(0,3,14,14,'ffcf38',K,2.6)
 points=[((10 if i%2==0 else 5)*sin(pi*i/5),3-(10 if i%2==0 else 5)*cos(pi*i/5)) for i in range(10)]
 p('fff8c1','b56223',1,*points[0],*points[1:])
 pop()
 push(0,0,tilt)
 e(64,-33,31,50,B,K,4,-.4-run*.6-ear)
 p(G,K,4,-76,-22,(-65,-105,67,-103,78,-26),(82,-8,76,3,84,18),(86,59,47,75,2,75),(-60,76,-91,48,-76,-22))
 p(G,K,3,-41,-71,(-37,-81,-31,-89,-13,-90),(-19,-83),(1,-98,16,-92,25,-83),(12,-83),(22,-79),(28,-72))
 if getattr(painter,'rim',False):
  p('ffbf35',None,0,-41,-69,(-27,-77,6,-77,28,-69),(5,-61,-25,-60,-41,-69))
  line('fff898',3,-26,-78,(-15,-85,-6,-83,8,-86))
 else:p(G,None,0,-42,-68,(-27,-81,7,-81,28,-70),(26,-54),(-30,-52))
 line('ffdc8c',3,-28,-77,(-12,-87,4,-85,9,-86))
 push(-59,-55,.35+run*(.93+.18*a)+.1*sin(8*t)+ear)
 p(B,K,4,-18,1,(-10,-19,14,-12,17,11),(18,38,43,78,14,100),(-14,123,-46,96,-36,56),(-30,35,-29,17,-18,1))
 line('ee8c53',4,-13,3,(-27,24,-42,78,-24,91))
 pop()
 p(B,None,0,-43,-27,(-41,-74,17,-61,22,-20),(26,10,9,27,-21,22),(-40,19,-47,2,-43,-27))
 expression(mood or ('thrilled' if run or pant else 'curious'),21,-19,1.51,look,max(blink,float(sneeze>.35)),cross)
 e(26,43,42,26,W,K,2.6)
 mouth(mood or ('thrilled' if run or pant else 'curious'),28,52,1.48,voice)
 e(34,25,58,23,W,K,3)
 e(-23,30,9,5,'f89164')
 p(K,None,0,33,9,(34,-5,83,-7,85,9),(86,19,70,32,61,33),(48,34,32,19,33,9))
 e(53,6,12,4,'776282',r=-.13);e(47,5,4,2,'fff7e5')
 e(76,16,3,2,'927994')
 for m,n in [(6,21),(15,29),(-2,30)]:e(m,n,2,2,B)
 if callable(helmet): helmet()
 elif helmet: sport_cap(-4,-59,1.48,helmet)
 pop()
 if reach is not None:
  # Front paw target in head-origin local coordinates (also works mirrored).
  u,v=reach
  limb((39,90),(u-5,v),29,G,-1,40)
  paw(u,v,19,W)
 pop()

from rig import FACES, stride, joint

def limb(root, tip, width, fill, bend, length):
    mid=joint(root,tip,length,bend)
    for col,w in [(K,width),(fill,width-5)]:
        line(col,w,*root,mid,tip)

def eyelids(time, beats):
    """Fast closing, a two-frame hold and a slower reopening."""
    from motion import track
    return max((track(time,(a-.095,0),(a-.015,1),(a+.055,1),(a+.19,0))
                for a in beats if abs(time-a)<.2),default=0)

def expression(name,x,y,size,look,blink,cross=False):
 row,col=FACES[name]
 catlike=size==1
 # Callers can pass explicit 0.0 for wide eyes during a timed reaction.
 if blink is False:
  blink=eyelids(t%8,(1.3,4.6,6.95) if catlike else (.68,3.0,3.38,6.25))
 push(x,y,0,size,size)
 for j in [-1,1]:
  b=[16,17,14,16,15][row]
  eye(j*18,0,17 if catlike else 16,b+1 if catlike else b,look[0]-(j*.8 if cross else 0),look[1],catlike,max(blink,float(row==4)))
  if catlike and not blink and row!=4:
   line(K,2,j*32,-8,(j*37,-12))
   line(K,1.6,j*33,-5,(j*38,-7))
  if name=="sad":row=3
  outer=[-21,-22,-25,-19,-20][row]
  inner=[-22,-26,-18,-27,-19][row]
  if name in ('smug','teasing','curious') and j<0:inner-=4;outer-=2
  if catlike and name in ("smug","teasing") and j==1:inner+=3;outer+=4
  outer+=2*sin(t*4+j)+blink*4;inner+=2*sin(t*4)+blink*4
  line(K,2.8,j*29,outer,(j*24,outer-4,j*17,inner-2,j*10,inner))
 pop()

def mouth(name,x,y,size,voice=0):
 row,col=FACES[name]
 push(x,y,0,size,size)
 if voice>.03:
  h=3+10*voice
  e(0,3,6+6*voice,h*.68,K)
  e(0,3+h*.36,3+2*voice,1.6,'ff829f')
 elif name in ('laughing','thrilled','delighted','yelling'):
  h=12+2*sin(t*17)
  p(K,K,2,-14,-2,(-6,0,7,0,14,-2),(9,h+3,-8,h+3,-14,-2))
  e(1,h*.59,6.3,2.45,'ff8191')
 elif name in ('terrified','stunned','alarmed'):
  e(0,2,6 if col==2 else 9,7,K)
  e(1,5,3,1.6,'ff91a3')
 elif name=="sad":line(K,2.6,-10,1,(-7,-8,7,-8,10,1))
 elif col==2:
  e(0,2,4,4,K)
 elif name in ('smug','proud','teasing'):
  line(K,2.4,-11,1,(-4,6,10,4,15,-4))
  line(K,2,13,-5,(17,-3))
 elif col==5:
  line(K,2.8,-11,0,(11,0))
 else:
  h=-6 if col==4 else 8 if col==1 else 4
  line(K,2.5,-12,-1,(-6,h,6,h,12,-1))
 pop()


def sport_cap(x,y,z,fill):
    # Draw in the head coordinate system, after the ears.
    push(x,y,0,z,z)
    p(fill,K,3.2,-49,3,(-47,-50,31,-48,46,-3),(55,0),
      (56,6),(7,1,-21,4,-43,9),(-49,3))
    line('fff6c4',3,-33,-20,(-22,-33,2,-35,15,-29))
    for u in (-26,-15,-4):
        line('442f5d',4,u,-14,(u+4,-9))
    e(27,-11,8,8,'fffdf1',K,1.7)
    p('ffbb19',None,0,27,-18,(22,-10),(27,-10),(24,-5),(33,-13),(28,-13))
    pop()
