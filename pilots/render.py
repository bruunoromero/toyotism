import os
from PIL import Image,ImageDraw,ImageFont
import math,random,json,subprocess,sys,textwrap,functools
i=int(sys.argv[1]); lines=json.load(open('scripts.json'))[i]
bg,fg,ac,mid=(('#10253a','#fcf3db','#ffb560','#213f55') if i else ('#101b24','#fff9ee','#ccf76d','#263746'))
head=[['Full lot. Good news?','Every space pays.','Raise the price.','Same money.','One more car…','Almost full.','The difference','When it backfires','The unknown','One empty space.'],['Ice in July?','Lake Superior','Saving winter','Cut. Load. Haul.','Inside the icehouse','Snow in the gaps','The outer layer','Sawdust.','Slowing the heat','Winter, on ice.']][i]
labels=[['10 / 10','10 × $4 = $40','8 × $5','8 × $5 = $40','8 to 9','9 × $5 = $45','+12.5%','7 × $5 = $35','7, 8 or 9?','$45 > $40'],['FEB to JUL','Hokenson Bros.','Months later','2 × 4 × 2 ft','Ice blocks','Snow','Wood shavings','Sawdust','Less heat in','Lake trout']][i]
labels[6]='Workshop waste' if i else labels[6]
@functools.lru_cache(None)
def font(n):return ImageFont.truetype(os.getenv('LATO_FONT','/usr/share/fonts/truetype/artifacts/lato/Lato_700Bold.ttf'),n)
def txt(x,y,s,n,c=fg):d.text((x,y),s,font=font(n),fill=c,anchor='mm')
def r(x,y,w,h,c,a=8): d.rounded_rectangle((x,y,x+w,y+h),a,fill=c)
def car(x,y,k):
 c=['#58c4c4','#ff916f','#8ebffb','#f8d778','#e0edf1'][k%5]
 r(x-39,y-68,78,146,'#0a141b',18);r(x-37,y-70,74,140,c,19)
 for j in (-1,1):
  r(x-30,y+34*j-11,60,22,'#17293b')
  r(x+22*j-6,y-66,12,6,'#fff8c5')
  r(x+22*j-6,y+60,12,5,'#fc4646')
 r(x-25,y-20,50,42,c)
def ice(x,y,w=104,h=64):
 r(x,y,w,h,'#68adc9',5);r(x,y,w,h-9,'#a7e3ee',5)
 d.polygon([(x+4,y+3),(x+w*.68,y+3),(x+4,y+h*.72)],'#e2faff')
def fish(x,y):
 d.polygon([(x-102,y),(x-165,y-56),(x-155,y),(x-165,y+56)],'#fa9a68')
 d.ellipse((x-127,y-48,x+127,y+48),'#63bfc3');d.chord((x-124,y-46,x+124,y+46),0,180,'#fee3b7')
 d.ellipse((x+71,y-23,x+87,y-7),bg)
 for j in range(7):d.ellipse((x-85+j*19,y-18-j%2*8,x-78+j*19,y-11-j%2*8),mid)
out=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 20 -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p v%d.mp4'%i,shell=True,stdin=-1)
for f in range(1400):
 t=f/20;k=f//140;u=t%7
 im=Image.new('RGB',(720,1280),bg);d=ImageDraw.Draw(im)
 txt(360,107,['THE PRICE OF THINGS    /    01','FIELD NOTES    /    01'][i],21,ac)
 txt(360,201,head[k],65 if len(head[k])<16 else 55)
 r(54,287,612,524,mid,27)
 if not i:
  for j in range(6):
   for y in (310,605):r(80+j*112,y,3,180,'#657785',1)
  for j in range(10):r(84+j*56,544,27,5,'#84969e',1)
  n=[10,10,8,8,9,9,9,7,7+int(u/1.55)%3,9][k]
  for j in range(10):
   x=137+(j%5)*112;y=398+j//5*295
   if j<n:
    if k==4 and j==8:y+=690*max(0,1-u/2)**2
    if y<740:car(x,y,j)
   elif k==2 and u<1.5:car(x,y-112*u/1.5,j)
   else:txt(x,y,'+',44,ac)
  txt(360,515,['CAPACITY','PER HOUR','$5 PER HOUR','BREAK-EVEN REVENUE','ARRIVAL','PER HOUR','$40 TO $45','BELOW $40','DEMAND','PER HOUR'][k],19,ac)
 else:
  rng=random.Random(7)
  for j in range(60):
   x=rng.randint(70,646);y=303+(rng.randint(0,470)+t*24)%480
   d.ellipse((x,y,x+3,y+3),'#90b4cd')
  if k in [0,1,9]:
   for a in range(4):ice(132+116*a,654+6*math.sin(t+a))
   fish(350+53*math.sin(t),535+17*math.cos(t))
   for j in range(4):d.arc((120+120*j,720,240+120*j,755),0,180,'#73bcd3',4)
  elif k==3:
   x=120+u*16;r(x,570,388,42,ac);r(x+285,458,103,142,ac);r(x+303,477,74,59,bg)
   for a in (55,320):
    d.ellipse((x+a-38,579,x+a+38,655),bg);r(x+a-13,604,26,26,fg,13)
   for a in range(2):
    for b in range(2):ice(x+13+a*126,432+b*69,122)
  else:
   d.polygon([(96,454),(360,322),(624,454)],'#cb8358')
   r(116,449,488,305,'#a86344',1);r(132,461,456,277,bg,1)
   if k>=6:
    for a in range(int(2400*min(1,u/2)) if k==6 else 2400):
     x=rng.randint(135,582);y=rng.randint(465,732);d.line((x,y,x+3,y+2),rng.choice(['#e6aa5b','#935433','#fcc378']),3)
   r(190,492,340,225,fg if k>=5 else bg,1)
   for a in range(3):
    for b in range(3):ice(195+112*a,498+72*b)
   if k==8:
    for x in [210,360,510]:d.polygon([(x-12,385+u*13%49),(x+12,385+u*13%49),(x,404+u*13%49)],fg)
 txt(360,884,labels[k],63,ac)
 words=textwrap.wrap(lines[k],32)
 for j,w in enumerate(words):txt(360,1024+44*j,w,33)
 for j in range(10):r(73+58*j,1193,52,5,ac if j<k else mid,2)
 r(73+58*k,1193,max(1,52*u/7),5,ac,2)
 out.stdin.write(im.tobytes())
out.stdin.close();out.wait()
