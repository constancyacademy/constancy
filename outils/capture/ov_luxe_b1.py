# Surimpression luxe_b1 : « 25 000 000 $ » moyen sur le plan 1, puis le prix qui tombe en gros avec un impact
import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; total=float(sys.argv[2]); a0,a1,b0,b1=[float(x) for x in sys.argv[3:7]]; os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'
PINK=(255,63,164,255)
def price(fs,glow=170):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
  f=ImageFont.truetype(FG,fs); t='25 000 000 $'; b=d.textbbox((0,0),t,font=f)
  tw,th=b[2]-b[0],b[3]-b[1]; x=(W-tw)//2-b[0]; y=(H-th)//2-b[1]
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((x+5,y+10),t,font=f,fill=(0,0,0,230))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(10)))
  gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).text((x,y),t,font=f,fill=(255,63,164,glow))
  im=Image.alpha_composite(im,gl.filter(ImageFilter.GaussianBlur(20)))
  d=ImageDraw.Draw(im); d.text((x,y),t,font=f,fill=PINK,stroke_width=4,stroke_fill=(20,8,24,255))
  print('largeur',fs,tw); return im
M=price(118,140); B=price(168)
empty=Image.new('RGBA',(W,H),(0,0,0,0))
n=round(total*60); keyp={}
def place(src,sc,cy,alpha=1.0):
  im=src.resize((int(W*sc),int(H*sc)),Image.LANCZOS) if abs(sc-1)>1e-4 else src
  if alpha<1: im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*alpha)))
  img=Image.new('RGBA',(W,H),(0,0,0,0)); ox=(W-im.width)//2; oy=(H-im.height)//2+int(H*(cy-0.5)); img.paste(im,(ox,oy),im); return img
for i in range(n):
  t=i/60; dst=f'{out}/f{i:04d}.png'
  if os.path.exists(dst): os.remove(dst)
  if a0<=t<a1:
    u=t-a0; k=min(1,u/0.25); k=k*k*(3-2*k); key=('m',round(k,3))
    if key not in keyp: place(M,0.92+0.08*k,0.285+0.02*(1-k),k).save(dst); keyp[key]=dst; continue
  elif b0<=t<b1:
    u=t-b0
    if u<0.2: k=(u/0.2)**2; dy=(-0.55)*(1-k); sc=1.25-0.25*k
    elif u<0.38: v=(u-0.2)/0.18; dy=-0.025*math.sin(math.pi*v); sc=1.0+0.06*math.sin(math.pi*v)
    else: dy=0; sc=1.0
    key=('b',round(dy,4),round(sc,4))
    if key not in keyp: place(B,sc,0.67+dy).save(dst); keyp[key]=dst; continue
  else:
    key='e'
    if key not in keyp: empty.save(dst); keyp[key]=dst; continue
  os.link(keyp[key],dst)
print('ok',n,len(keyp))
