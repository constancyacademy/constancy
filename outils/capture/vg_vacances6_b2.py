# vignettes vacances6_b2 : plage (rush b1), stade au ras du terrain, tour + lettres CONSTANCY
import sys,os
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
SD=sys.argv[1]; SDC=tuple(int(v) for v in sys.argv[2].split(',')); os.makedirs('/root/w/j6/vg',exist_ok=True)
W,H=1080,1920; VW,VH=320,569; XS=[30,380,730]; Y0=676
def vin(path,crop):
  im=Image.open(path).convert('RGB')
  x,y,w,h=crop; return im.crop((x,y,x+w,y+h)).resize((VW,VH),Image.LANCZOS)
mask=Image.new('L',(VW,VH),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,VW-1,VH-1),radius=22,fill=255)
for i in range(132):
  bg=Image.open('/root/w/j6/fullT2/j6_T0b_%03d.png'%min(83,20+i//3)).convert('RGB').resize((270,480)).filter(ImageFilter.GaussianBlur(6)).resize((W,H))
  bg=ImageEnhance.Brightness(bg).enhance(0.45)
  vs=[vin('/root/w/j6/fullG/j6_G8_%03d.png'%min(139,8+i),(60,40,960,1707)),
      vin(SD%min(139,30+i//2),SDC),
      vin('/root/w/j6/fullT2/j6_T0b_%03d.png'%min(83,int(i*0.6)),(300,300,780,1387))]
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh)
  for x in XS: d.rounded_rectangle((x+4,Y0+12,x+VW+4,Y0+VH+12),radius=24,fill=(0,0,0,170))
  bg=bg.convert('RGBA'); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
  d=ImageDraw.Draw(bg)
  for x,v in zip(XS,vs):
    d.rounded_rectangle((x-5,Y0-5,x+VW+4,Y0+VH+4),radius=26,fill=(255,255,255,255))
    bg.paste(v,(x,Y0),mask)
  bg.convert('RGB').save('/root/w/j6/vg/v%03d.png'%i)
