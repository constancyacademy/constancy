# Surimpression sousapin_b1 : « 1 000 000 $ » qui tombe en gros avec un impact, « Constancy City. » en dessous (E1 du plan de Noël)
import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; total=float(sys.argv[2]); t0=float(sys.argv[3]); t1=float(sys.argv[4]); os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'; FI='/tmp/fnt/inter600.ttf'
PINK=(255,63,164,255); GOLD=(255,211,110,255)
def base():
  im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
  f=ImageFont.truetype(FG,186); t='1 000 000 $'; b=d.textbbox((0,0),t,font=f)
  tw,th=b[2]-b[0],b[3]-b[1]; x=(W-tw)//2-b[0]; y=(H-th)//2-b[1]
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((x+5,y+10),t,font=f,fill=(0,0,0,230))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(10)))
  gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).text((x,y),t,font=f,fill=(255,63,164,170))
  im=Image.alpha_composite(im,gl.filter(ImageFilter.GaussianBlur(22)))
  d=ImageDraw.Draw(im); d.text((x,y),t,font=f,fill=PINK,stroke_width=4,stroke_fill=(20,8,24,255))
  f2=ImageFont.truetype(FG,84); s='Constancy City.'; b2=d.textbbox((0,0),s,font=f2)
  w2,h2=b2[2]-b2[0],b2[3]-b2[1]; x2=(W-w2)//2-b2[0]; y2=y+th+105
  pl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((x2+b2[0]-44,y2+b2[1]-30,x2+b2[0]+w2+44,y2+b2[1]+h2+34),radius=34,fill=(10,8,16,215))
  im=Image.alpha_composite(im,pl); d=ImageDraw.Draw(im)
  d.text((x2,y2),s,font=f2,fill=GOLD,stroke_width=2,stroke_fill=(20,8,24,255))
  return im
B=base(); empty=Image.new('RGBA',(W,H),(0,0,0,0))
cy=float(sys.argv[5]) if len(sys.argv)>5 else 0.42
n=round(total*60); keyp={}
for i in range(n):
  t=i/60; dst=f'{out}/f{i:04d}.png'
  if os.path.exists(dst): os.remove(dst)
  if t<t0 or t>=t1: key='e'; img=empty
  else:
    u=t-t0
    if u<0.2:  # chute + écrasement
      k=u/0.2; k=k*k; dy=(-0.55)*(1-k); sc=1.1-0.1*k
    elif u<0.38:  # rebond
      v=(u-0.2)/0.18; dy=-0.025*math.sin(math.pi*v); sc=1.0+0.06*math.sin(math.pi*v)
    else: dy=0; sc=1.0
    key=(round(dy,4),round(sc,4))
    if key in keyp: os.link(keyp[key],dst); continue
    im=B.resize((int(W*sc),int(H*sc)),Image.LANCZOS); img=Image.new('RGBA',(W,H),(0,0,0,0))
    ox=(W-im.width)//2; oy=(H-im.height)//2+int(H*(dy+cy-0.5)); img.paste(im,(ox,oy),im)
  if key in keyp: os.link(keyp[key],dst); continue
  img.save(dst); keyp[key]=dst
print('ok',n,len(keyp))
