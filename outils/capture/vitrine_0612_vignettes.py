# Miniatures des plateformes à partir des 3 images du jeu (W 16:9, T portrait, Q carré)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os
SRC={'W':'/root/w/vt/st/W2_000.png','T':'/root/w/vt/st/T2_000.png','Q':'/root/w/vt/st/Q2_000.png'}
OUT='/root/w/vt/out/vignettes'; os.makedirs(OUT,exist_ok=True)
FT='/tmp/fnt/ebg600.ttf'; FS='/tmp/fnt/inter600.ttf'
IV='#F2F0EC'
def banner(im,w,h,fy=0.6):
  H=int(h*1.15); r=H/im.height; im2=im.resize((round(im.width*r),H),Image.LANCZOS)
  y=round((H-h)*fy); im2=im2.crop((0,y,im2.width,y+h))
  bg=im.resize((w,h),Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
  x=w-im2.width
  mk=Image.new('L',im2.size,255); dm=ImageDraw.Draw(mk); fw=int(im2.width*0.22)
  for i in range(fw): dm.line([(i,0),(i,h)],fill=int(255*i/fw))
  bg.paste(im2,(x,0),mk)
  g=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(g); fade=int(w*0.62)
  for i in range(fade):
    a=int(235*(1-i/fade)**1.2); d.line([(i,0),(i,h)],fill=(8,4,16,a))
  return Image.alpha_composite(bg.convert('RGBA'),g).convert('RGB')
def cover(im,w,h,fx=0.5,fy=0.5):
  if w/h>2.2: return banner(im,w,h,fy)
  r=max(w/im.width,h/im.height); im2=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
  x=round((im2.width-w)*fx); y=round((im2.height-h)*fy); return im2.crop((x,y,x+w,y+h))
def title(im,pos='top',scale=1.0,sub=True):
  w,h=im.size; im=im.convert('RGBA')
  # dégradé sombre derrière le titre
  g=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(g)
  band=int(h*0.42) if w/h<=2.2 else 0
  for i in range(band):
    a=int(170*(1-i/band)**1.6)
    y=i if pos=='top' else h-1-i
    d.line([(0,y),(w,y)],fill=(8,4,16,a))
  im=Image.alpha_composite(im,g)
  m=min(w,h); fs=max(14,int(m*0.17*scale))
  if w/h>2.2: fs=int(h*0.25*scale)
  f=ImageFont.truetype(FT,fs); d=ImageDraw.Draw(im)
  t='Constancy'; b=d.textbbox((0,0),t,font=f); tw=b[2]-b[0]; th=b[3]-b[1]
  while tw>w*0.82: fs=int(fs*0.93); f=ImageFont.truetype(FT,fs); b=d.textbbox((0,0),t,font=f); tw=b[2]-b[0]; th=b[3]-b[1]
  x=(w-tw)//2-b[0]; y=(int(h*0.07) if pos=='top' else h-int(h*0.10)-th)-b[1]
  if w/h>2.2: y=(h-th)//2-b[1]; x=int(w*0.06)-b[0]
  sh=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(sh).text((x+max(1,fs//40),y+max(2,fs//25)),t,font=f,fill=(0,0,0,200))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(max(1,fs//18))))
  gl=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(gl).text((x,y),t,font=f,fill=(255,63,164,110))
  im=Image.alpha_composite(im,gl.filter(ImageFilter.GaussianBlur(max(2,fs//10))))
  d=ImageDraw.Draw(im); d.text((x,y),t,font=f,fill=IV)
  if sub and m>=300:
    s2='Free · No download'; f2=ImageFont.truetype(FS,max(12,int(fs*0.24)))
    b2=d.textbbox((0,0),s2,font=f2); x2=(w-(b2[2]-b2[0]))//2-b2[0] if not w/h>2.2 else x+b[0]+4
    y2=y+b[3]+int(fs*0.12)
    d.text((x2,y2),s2,font=f2,fill=(255,211,110,235))
  return im.convert('RGB')
JOBS=[
 ('CrazyGames - 1920x1080','W',1920,1080,0.5,0.5,'top'),
 ('CrazyGames - 800x470','W',800,470,0.5,0.5,'top'),
 ('CrazyGames - 800x1200','T',800,1200,0.5,0.45,'top'),
 ('CrazyGames - 800x800','Q',800,800,0.5,0.5,'top'),
 ('16-9 - 1280x720','W',1280,720,0.5,0.5,'top'),
 ('Y8 - Portrait 1080x1920','T',1080,1920,0.5,0.5,'top'),
 ('GamePix - Couverture 1360x850','W',1360,850,0.5,0.5,'top'),
 ('GamePix - Icone 256x256','Q',256,256,0.5,0.5,'top'),
 ('itch.io - Couverture 630x500','W',630,500,0.5,0.5,'top'),
 ('itch.io - Banniere 1920x640','W',1920,640,0.5,0.62,'top'),
 ('Game Jolt - Banniere 2400x600','W',2400,600,0.5,0.62,'top'),
 ('Newgrounds - Banniere 3000x600','W',3000,600,0.5,0.62,'top'),
 ('Carre 512x512','Q',512,512,0.5,0.5,'top'),
 ('Poki - Carre 628x628','Q',628,628,0.5,0.5,'top'),
]
src={k:Image.open(v).convert('RGB') for k,v in SRC.items()}
for name,k,w,h,fx,fy,pos in JOBS:
  im=cover(src[k],w,h,fx,fy); im=title(im,pos,1.0 if w>=300 else 1.15, sub=(w>=600))
  p=f'{OUT}/Constancy - {name}.png'; im.save(p,optimize=True); print(p,im.size,os.path.getsize(p))
