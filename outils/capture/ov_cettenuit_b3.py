# overlay 60 i/s : pastille numérotée par plan + numéros sous les vignettes
import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'; ROSE=(255,63,164,255)
CUTS=[0,84,169,253,363]
POS=[tuple(map(int,p.split(':'))) for p in sys.argv[2].split(',')]   # x:y du centre de la pastille pour plans 1,2,3
VX=[int(x) for x in sys.argv[3].split(',')]; VY=int(sys.argv[4]); R=int(sys.argv[5]) if len(sys.argv)>5 else 78
f=ImageFont.truetype(FG,int(R*1.55))
def badge(im,cx,cy,n,s=1.0):
  r=int(R*s); sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).ellipse((cx-r+4,cy-r+10,cx+r+4,cy+r+10),fill=(0,0,0,140))
  im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
  d=ImageDraw.Draw(im); d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=ROSE,outline=(255,255,255,255),width=max(3,int(6*s)))
  ff=ImageFont.truetype(FG,max(10,int(R*1.55*s))); t=str(n); b=d.textbbox((0,0),t,font=ff)
  d.text((cx-(b[0]+b[2])/2,cy-(b[1]+b[3])/2),t,font=ff,fill=(255,255,255,255))
def pop(u): return 1.0 if u>=0.2 else (0.0 if u<0 else 0.6+0.4*math.sin(math.pi/2*u/0.2)+0.25*math.sin(math.pi*u/0.2))
for fr in range(CUTS[-1]):
  im=Image.new('RGBA',(W,H),(0,0,0,0))
  for p in range(3):
    if CUTS[p]<=fr<CUTS[p+1]:
      u=(fr-CUTS[p])/60; badge(im,POS[p][0],POS[p][1],p+1,pop(u-0.05))
  if fr>=CUTS[3]:
    for i in range(3):
      u=(fr-CUTS[3])/60-0.12*i; s=pop(u)
      if s>0: badge(im,VX[i],VY,i+1,s*0.85)
  im.save('%s/f%04d.png'%(out,fr+1))
print('ok')
