# overlay 60 i/s vacances6_b3 : étiquette présente dès l arrivée de la pastille (correction 4 du verdict du 9/12 23h40)
import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'; ROSE=(255,63,164,255); R=62
CUTS=[0,108,222,300,432]
LAB=["La plage.","La boîte.","La tour, 318 m."]
BY=int(H*0.305); BX=120
VX=[190,540,890]; VY=1318
def badge(im,cx,cy,n,s=1.0):
  r=int(R*s); sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).ellipse((cx-r+4,cy-r+10,cx+r+4,cy+r+10),fill=(0,0,0,140))
  im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
  d=ImageDraw.Draw(im); d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=ROSE,outline=(255,255,255,255),width=max(3,int(6*s)))
  ff=ImageFont.truetype(FG,max(10,int(R*1.55*s))); t=str(n); b=d.textbbox((0,0),t,font=ff)
  d.text((cx-(b[0]+b[2])/2,cy-(b[1]+b[3])/2),t,font=ff,fill=(255,255,255,255))
fl=ImageFont.truetype(FG,66)
def label(im,txt,a):
  if a<=0: return
  l=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l)
  b=d.textbbox((0,0),txt,font=fl); x=BX+R+34; y=BY-(b[1]+b[3])//2
  d.rounded_rectangle((x-24,BY-52,x+b[2]+26,BY+52),radius=26,fill=(10,8,16,150))
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((x+3,y+5),txt,font=fl,fill=(0,0,0,220))
  l.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5))); d=ImageDraw.Draw(l)
  d.text((x,y),txt,font=fl,fill=(255,255,255,255),stroke_width=2,stroke_fill=(15,10,25,255))
  if a<1: l.putalpha(l.getchannel('A').point(lambda v:int(v*a)))
  im.alpha_composite(l)
def pop(u): return 1.0 if u>=0.2 else (0.0 if u<0 else 0.6+0.4*math.sin(math.pi/2*u/0.2)+0.25*math.sin(math.pi*u/0.2))
for fr in range(CUTS[-1]):
  im=Image.new('RGBA',(W,H),(0,0,0,0))
  for p in range(3):
    if CUTS[p]<=fr<CUTS[p+1]:
      u=(fr-CUTS[p])/60; label(im,LAB[p],min(1,max(0,(u-0.03)/0.05))); badge(im,BX,BY,p+1,pop(u-0.03))
  if fr>=CUTS[3]:
    for i in range(3):
      u=(fr-CUTS[3])/60-0.12*i; s=pop(u)
      if s>0: badge(im,VX[i],VY,i+1,s*0.9)
  im.save('%s/f%04d.png'%(out,fr+1))
print('ok')
