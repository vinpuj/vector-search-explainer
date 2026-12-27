import cairocffi as C, math,sys,random
from math import *
W,H=1920,1080
bg='101226';white='FAF8F4';soft='AFB6D1';mint='64ECCA';gold='FFD16E';purple='B09BFF';pink='FC8DA3';grid='303550';panel='1B203A'
colors=[mint,purple,pink]; names=['Repair a punctured tire','Adjust the brakes','Plan a route']
def color(k,a=1):c.set_source_rgba(*(int(k[i:i+2],16)/255 for i in (0,2,4)),a)
def line(x,y,X,Y,k=grid,w=2,a=1):
 color(k,a);c.set_line_width(w);c.move_to(x,y);c.line_to(X,Y);c.stroke()
def dot(x,y,r,k,w=0,a=1):
 color(k,a);c.arc(x,y,r,0,tau);c.set_line_width(w or 1);c.stroke() if w else c.fill()
def box(x,y,w,h,k=panel,r=20,stroke=0):
 color(k)
 for i,(u,v) in enumerate([(x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r)]):c.arc(u,v,r,(i-1)*pi/2,i*pi/2)
 c.close_path();c.set_line_width(stroke or 1);c.stroke() if stroke else c.fill()
def txt(x,y,s,z=36,k=white,b=0,align=0,a=1):
 c.select_font_face('DejaVu Sans Mono' if b==2 else 'OpenAI Sans',0,int(b==1));c.set_font_size(z);color(k,a);w=c.text_extents(s)[4];c.move_to(x-w*align,y);c.show_text(s);c.new_path();return w
def ease(x):
 x=max(0,min(x,1));return x*x*(3-2*x)
def E(start,d=.7):return ease((t-start)/d)
def arrow(x,y,r,d,k,w=9):
 if r<3:return
 c.save();c.translate(x,y);c.rotate(-radians(d));line(0,0,r-16,0,k,w);color(k);c.move_to(r,0);c.line_to(r-32,-15);c.line_to(r-32,15);c.fill();c.restore()
def wheel(x,y,r):
 c.save();c.translate(x,y);c.scale(r/300,r/300);c.rotate(T*.28)
 for i in range(32):
  c.rotate(tau/32);line(0,0,253,0,soft,2,.55);line(278,0,294,7,mint,6,.56)
 dot(0,0,270,mint,8);dot(0,0,249,white,5);dot(0,0,32,purple);dot(0,0,15,bg);dot(0,0,7,white)
 line(246,0,215,0,gold,9);c.restore()
def query(x,y,w,s):
 box(x,y,w,105,panel,52);box(x,y,w,105,gold,52,3);dot(x+54,y+48,16,gold,5);line(x+66,y+60,x+79,y+73,gold,5);txt(x+110,y+69,s,48,gold,1)
def header(label):
 txt(105,86,'VECTOR SEARCH',28,mint,2);txt(1810,86,'0%d   /   05'%(j+1),28,soft,2,1);line(105,122,1810,122);line(105,122,105+1705*T/85,122,mint,4)
 txt(100,234,label,78,white,1)
def icon(x,y,i):
 k=colors[i];dot(x,y,34,k,3)
 if i==0:dot(x,y,19,k,4);dot(x,y,5,k)
 if i==1:
  for a in [-1,1]:line(x+a*15,y-13,x+a*15,y+13,k,6)
  line(x,y-22,x,y+22,k,3)
 if i==2:
  line(x-17,y+12,x-2,y-11,k,4);line(x-2,y-11,x+16,y+7,k,4);dot(x-17,y+12,5,k);dot(x+16,y+7,5,k)
def draw():
 if j==0:
  header('How vector search works')
  for i in range(5):dot(1400,590,327+(i*39+T*16)%195,mint,2,.25*(1-(i*39+T*16)%195/195))
  wheel(1400,590,320)
  txt(110,365,'BIKE REPAIR   /   SEARCH',28,soft,2)
  query(110,402,760,'fix a flat'[:int(10*E(.35,2))]+('|' if t<3 and int(t*3)%2 else ''))
  if t>4:
   y=634+90*(1-E(4));txt(110,y,'TOP RESULT',28,mint,2);txt(107,y+89,names[0],59,white,1)
   if t>8.4:
    for x,Y,z,b,s in [(220,471,48,1,'fix '),(107,y+89,59,1,'Repair ')]:
     c.set_font_size(z);x+=c.text_extents(s)[4];line(x,Y+13,x+z*.55,Y+13,gold,6,E(8.4))
    txt(110,845,'One shared word',42,gold,0,0,E(9))
   txt(110,946,'Why does this match?',52,mint,1,0,E(12))
 elif j==1:
  header('Turn guides into vectors')
  for x,s,h in [(110,'GUIDES',0),(909,'EMBEDDING MODEL',1),(1220,'VECTOR INDEX',0)]:txt(x,344,s,29,soft,2,h)
  box(789,389,240,502,panel,35);box(789,389,240,502,purple,35,3)
  for i in range(3):
   y=465+i*175;k=colors[i];x=106-500*(1-E(.25+i*.45))
   icon(x+39,y,i);txt(x+105,y+14,names[i],39,white,1)
   line(677,y,789,y);line(1029,y,1180,y)
   if t>1+i*.45:dot(677+112*((t-1-i*.45)%1),y,7,k)
   for l in range(5):
    h=18+65*(.5+.5*sin(T*3+l*2+i));box(831+l*35,y-h/2,14,h,k,7)
   p=E(4.5+i*1.25,1)
   if p:
    dot(1029+151*p,y,7,k)
    s=['[ 0.87,  0.50, … ]','[ 0.42,  0.91, … ]','[-0.34,  0.94, … ]'][i]
    txt(1210,y+15,s[:int(len(s)*p)],47,k,2)
  txt(110,983,'Related passages tend to get similar vectors.',43,mint,1,0,E(10))
 elif j in [2,3]:
  header(['Embed the query','Compare directions'][j-2])
  X,Y,R=1120,904,490
  for i in range(-3,7):
   line(X+i*100,310,X+i*100,964,grid,2)
   if i>=0:line(820,Y-i*100,1780,Y-i*100)
  line(X,310,X,964,soft,3);line(820,Y,1780,Y,soft,3)
  txt(X-24,Y+40,'0',27,soft,2);txt(1770,Y+39,'x',32,soft,2);txt(X-40,330,'y',32,soft,2)
  if j==2:
   query(105,355,566,'fix a flat')
   txt(109,552,'QUERY VECTOR',29,gold,2,0,E(2))
   txt(102,643,'[0.94, 0.34'+(', …' if t<9 else '')+']',61,white,2,0,E(2.8))
   txt(110,747,'Illustrative 2D example',37,soft,0,0,E(8))
   a=E(10.7,2);b=E(13.2,1.7);dx=R*cos(radians(20));dy=R*sin(radians(20))
   line(X,Y,X+dx*a,Y,gold,7);line(X+dx,Y,X+dx,Y-dy*b,gold,7)
   txt(X+dx/2,Y+48,'0.94',33,gold,2,.5,a);txt(X+dx+20,Y-dy/2+12,'0.34',33,gold,2,0,b)
   arrow(X,Y,R*E(14.5,1),20,gold)
   for i,d in enumerate([30,65,110]):arrow(X,Y,R*E(7+i*.6,1),d,colors[i],6)
   for i in range(14):
    z=E(3+i*.08)* (1-E(8.6+i*.04));h=z*(85+47*cos(i*6.7+t*2))
    if h>12:box(110+i*42,894-h/2,22,h,gold,6)
  else:
   d=90-80*E(7.7,3.8)
   k=pink if d>65 else purple if d>25 else mint
   txt(106,372,'COSINE SIMILARITY',31,soft,2)
   txt(100,510,'cos(%d°)'%round(d),91,white,1)
   txt(95,720,'%.2f'%cos(radians(d)),178,k,1)
   for i,(s,col) in enumerate([('Search query',gold),('Guide vector',k)]):
    y=835+i*80;arrow(112,y,85,0,col,6);txt(228,y+13,s,40,col)
   color(k,.14);c.move_to(X,Y);c.arc(X,Y,280,-radians(20+d),-radians(20));c.close_path();c.fill()
   color(k);c.arc(X,Y,225,-radians(20+d),-radians(20));c.set_line_width(6);c.stroke()
   arrow(X,Y,R,20,gold);arrow(X,Y,R,20+d,k)
   if d==10:txt(1560,611,'Tire guide',33,mint,1,0,E(12.25))
  dot(X,Y,10,white)
 else:
  header('Return the closest matches')
  query(108,312,682,'fix a flat')
  txt(111,501,'GUIDE',28,soft,2);txt(1040,501,'SCORE',28,soft,2,1)
  for i,v in enumerate([.98,.71,0]):
   y=587+i*139+([2,0,1][i]-i)*139*(1-E(1.6,1.2))
   k=colors[i];p=E(.3,.95)
   box(105,y-58,969,116,panel);icon(165,y,i);txt(230,y+11,names[i],42,white,1);txt(1039,y+11,'%.2f'%(v*p),43,k,2,1)
   line(232,y+37,232+617*v*p,y+37,k,6)
   if i<2 and t>3+i*.5:box(105,y-58,969,116,mint,20,3*E(3+i*.5))
  if t<5.4 or t>11.8:
   wheel(1472,570,233)
   txt(1472,916,'Top 2 results' if t<5.4 else 'Best match',48,mint,1,.5)
   if t>11.8:box(105,529,969,116,mint,20,5);line(1075,587,1200,587,mint,4)
  else:
   txt(1470,382,'APPROXIMATE SEARCH',30,mint,2,.5)
   random.seed(5)
   for _ in range(520):
    x=random.uniform(1170,1770);y=random.uniform(438,820);dist=hypot(x-1510,y-573)
    dot(x,y,4,mint if dist<134*E(6,2.5) else soft,0,1 if dist<134 else .38)
   dot(1510,573,134*E(6,2.5),mint,3);dot(1510,573,12,gold)
   txt(1470,915,'Fewer comparisons',40,mint,1,.5);txt(1470,972,'Some matches may be missed',32,soft,0,.5,E(9.5))
def frame(n):
 global c,T,t,j
 T=n/24;j=int(T/17);t=T%17
 s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.set_line_cap(C.LINE_CAP_ROUND)
 color(bg);c.paint();draw()
 color(bg,.95*(1-ease(min(t,17-t)/.32)) if j or t>1 else 0);c.paint()
 return s
if len(sys.argv)>1:
 from PIL import Image
 m=Image.new('RGB',(1440,5*270))
 for i,T0 in enumerate([2,7,13,19,25,32,38,44,50,57,61,66,72,77,83]):
  s=frame(T0*24);m.paste(Image.frombytes('RGB',(W,H),bytes(s.get_data()),'raw','BGRX').resize((480,270)),(480*(i%3),270*(i//3)))
 m.save('proof.png')
else:
 for n in range(85*24):sys.stdout.buffer.write(frame(n).get_data())
