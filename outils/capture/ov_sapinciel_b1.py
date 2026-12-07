# Surimpression sapinciel_b1 : « +850 $ » et « Le cadeau du jour. » qui apparaissent SUR PLACE à l'atterrissage (zoom 0 → 110 % → 100 % en 0,2 s), au-dessus du sapin.
# usage : python3 ov_sapinciel_b1.py <dossier> <durée totale> <t impact> <fin> <cy>
import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; total=float(sys.argv[2]); TB=float(sys.argv[3]); TE=float(sys.argv[4]); CY=float(sys.argv[5]); os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'
PINK=(255,63,164,255); GOLD=(255,211,110,255)
def big():
  im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
  f=ImageFont.truetype(FG,230); t='+850 $'; b=d.textbbox((0,0),t,font=f)
  tw,th=b[2]-b[0],b[3]-b[1]; x=(W-tw)//2-b[0]; y=(H-th)//2-b[1]
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((x+5,y+10),t,font=f,fill=(0,0,0,230))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(10)))
  gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).text((x,y),t,font=f,fill=(255,63,164,170))
  im=Image.alpha_composite(im,gl.filter(ImageFilter.GaussianBlur(22)))
  d=ImageDraw.Draw(im); d.text((x,y),t,font=f,fill=PINK,stroke_width=5,stroke_fill=(20,8,24,255))
  f2=ImageFont.truetype(FG,92); s='Le cadeau du jour.'; b2=d.textbbox((0,0),s,font=f2)
  w2,h2=b2[2]-b2[0],b2[3]-b2[1]; x2=(W-w2)//2-b2[0]; y2=y+th+95
  pl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((x2+b2[0]-44,y2+b2[1]-30,x2+b2[0]+w2+44,y2+b2[1]+h2+34),radius=34,fill=(10,8,16,215))
  im=Image.alpha_composite(im,pl); d=ImageDraw.Draw(im); d.text((x2,y2),s,font=f2,fill=GOLD,stroke_width=2,stroke_fill=(20,8,24,255))
  return im
B=big(); empty=Image.new('RGBA',(W,H),(0,0,0,0)); cache={}
def place(src,sc,dy):
  im=src.resize((max(2,int(W*sc)),max(2,int(H*sc))),Image.LANCZOS); img=Image.new('RGBA',(W,H),(0,0,0,0))
  ox=(W-im.width)//2; oy=(H-im.height)//2+int(H*dy); img.paste(im,(ox,oy),im); return img
n=round(total*60); ep=out+'/e.png'; empty.save(ep)
for i in range(n):
  t=i/60; dst=f'{out}/f{i:04d}.png'
  if os.path.exists(dst): os.remove(dst)
  if TB<=t<TE:
    u=t-TB
    if u<0.13: sc=max(0.04,1.10*(u/0.13)**0.8)
    elif u<0.2: v=(u-0.13)/0.07; sc=1.10-0.10*(0.5-0.5*math.cos(math.pi*v))
    else: sc=1.0
    a=1.0
    if t>TE-0.1: a=max(0.0,(TE-t)/0.1)
    key=(round(sc,4),round(a,2))
    if key not in cache:
      im=place(B,sc,CY-0.5)
      if a<1: 
        import numpy as np; A=np.array(im); A[:,:,3]=(A[:,:,3]*a).astype('uint8'); im=Image.fromarray(A)
      p=f'{out}/c{len(cache)}.png'; im.save(p); cache[key]=p
    os.link(cache[key],dst)
  else: os.link(ep,dst)
print('ok',n)
