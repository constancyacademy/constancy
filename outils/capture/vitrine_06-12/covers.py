from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os
SRC={'L':Image.open('/root/w/vi/cov/cov_cl_000.png').convert('RGB'),'P':Image.open('/root/w/vi/cov/cov_cp_000.png').convert('RGB'),'S':Image.open('/root/w/vi/cov/cov_cs_000.png').convert('RGB')}
FONT='/tmp/fnt/ebg600.ttf'
OUT='/root/w/vi/img'
def crop_to(im,w,h,fx=0.5,fy=0.5):
  W,H=im.size; r=w/h
  if W/H>r: cw,ch=int(H*r),H
  else: cw,ch=W,int(W/r)
  x=int((W-cw)*fx); y=int((H-ch)*fy)
  return im.crop((x,y,x+cw,y+ch)).resize((w,h),Image.LANCZOS)
def title(im,ty,tw,glow=True):
  W,H=im.size; im=im.convert('RGBA')
  t='Constancy'; fs=200; f=ImageFont.truetype(FONT,fs); b=f.getbbox(t)
  fs=int(fs*tw*W/(b[2]-b[0])); f=ImageFont.truetype(FONT,fs); b=f.getbbox(t)
  x=(W-(b[2]-b[0]))//2-b[0]; y=int(ty*H)-(b[3]+b[1])//2
  # voile sombre doux derrière le titre
  v=Image.new('L',(W,H),0); ImageDraw.Draw(v).ellipse((x+b[0]-fs*0.6,y+b[1]-fs*0.45,x+b[2]+fs*0.6,y+b[3]+fs*0.45),fill=150)
  v=v.filter(ImageFilter.GaussianBlur(fs*0.35)); dark=Image.new('RGBA',(W,H),(8,4,14,255)); dark.putalpha(v); im=Image.alpha_composite(im,dark)
  if glow:
    g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).text((x,y),t,font=f,fill=(255,70,180,150)); im=Image.alpha_composite(im,g.filter(ImageFilter.GaussianBlur(max(2,fs*0.10))))
  s=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(s).text((x+max(1,fs//40),y+max(1,fs//28)),t,font=f,fill=(0,0,0,210)); im=Image.alpha_composite(im,s.filter(ImageFilter.GaussianBlur(max(1,fs*0.03))))
  ImageDraw.Draw(im).text((x,y),t,font=f,fill=(246,240,230,255))
  return im.convert('RGB')
# nom, source, w, h, focus x, focus y, titre y, largeur du titre
J=[
 ('CrazyGames · Paysage 1920x1080','L',1920,1080,.5,.5,.17,.46),
 ('CrazyGames · Portrait 800x1200','P',800,1200,.5,.5,.13,.80),
 ('CrazyGames · Carré 800x800','S',800,800,.5,.5,.15,.70),
 ('CrazyGames · Vignette 800x470','L',800,470,.5,.5,.17,.50),
 ('Y8 · Portrait promo 1080x1920','P',1080,1920,.5,.5,.12,.82),
 ('Y8 · Vignette 512x384','S',512,384,.5,.62,.16,.66),
 ('GamePix · Icône 256x256','S',256,256,.5,.5,.16,.84),
 ('GamePix · Icône 512x512','S',512,512,.5,.5,.15,.74),
 ('GamePix · Couverture 1360x850','L',1360,850,.5,.5,.16,.50),
 ('GamePix · Couverture 1280x720','L',1280,720,.5,.5,.17,.46),
 ('itch.io · Couverture 630x500','S',630,500,.5,.6,.15,.66),
 ('itch.io · Bannière 1920x640','L',1920,640,.5,.62,.22,.34),
 ('Game Jolt · Miniature 1280x720','L',1280,720,.5,.5,.17,.46),
 ('Game Jolt · Bannière 2400x600','L',2400,600,.5,.62,.22,.30),
 ('Newgrounds · Icône 800x600','S',800,600,.5,.6,.15,.62),
 ('Newgrounds · Bannière 3000x600','L',3000,600,.5,.62,.22,.26),
 ('Playgama · Icône 512x512','S',512,512,.5,.5,.15,.74),
 ('Playgama · Couverture 1920x1080','L',1920,1080,.5,.5,.17,.46),
 ('Playgama · Portrait 1080x1620','P',1080,1620,.5,.5,.13,.80),
 ('Poki · Carré 628x628','S',628,628,.5,.5,.15,.72),
]
for nm,s,w,h,fx,fy,ty,tw in J:
  im=title(crop_to(SRC[s],w,h,fx,fy),ty,tw)
  im.save(f'{OUT}/Constancy · Vitrine 6-12 · {nm}.png',optimize=True)
print(len(J))
