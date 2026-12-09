# Surimpression devineprix_b3 (cartouche du prix opaque 222, la flèche de la tour ne traverse plus les chiffres) : « ? $ » géant qui pulse (plan 1), petit « ? $ » sur les indices, puis le vrai prix qui tombe avec un impact
import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; total=float(sys.argv[2]); c1,c4,land=[float(x) for x in sys.argv[3:6]]; os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'; PINK=(255,63,164,255)
def word(t,fs,glow=170,stroke=4):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype(FG,fs); b=d.textbbox((0,0),t,font=f)
  tw,th=b[2]-b[0],b[3]-b[1]; x=(W-tw)//2-b[0]; y=(H-th)//2-b[1]
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((x+5,y+10),t,font=f,fill=(0,0,0,230)); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(10)))
  gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).text((x,y),t,font=f,fill=(255,63,164,glow)); im=Image.alpha_composite(im,gl.filter(ImageFilter.GaussianBlur(22)))
  d=ImageDraw.Draw(im); d.text((x,y),t,font=f,fill=PINK,stroke_width=stroke,stroke_fill=(20,8,24,255)); print('largeur',t,fs,tw); return im
Q=word('? $',400,190,6); QS=word('? $',150,150,3); B0=word('25 000 000 $',158)
pl=Image.new('RGBA',(W,H),(0,0,0,0)); bb=B0.getchannel('A').point(lambda v:255 if v>60 else 0).getbbox(); ImageDraw.Draw(pl).rounded_rectangle((bb[0]-46,bb[1]-30,bb[2]+46,bb[3]+30),radius=40,fill=(10,8,16,222)); pl=pl.filter(ImageFilter.GaussianBlur(3)); B=Image.alpha_composite(pl,B0)
empty=Image.new('RGBA',(W,H),(0,0,0,0)); cache={}
def place(src,sc,cy,alpha=1.0):
  im=src.resize((int(W*sc),int(H*sc)),Image.LANCZOS) if abs(sc-1)>1e-4 else src
  if alpha<1: im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*alpha)))
  img=Image.new('RGBA',(W,H),(0,0,0,0)); ox=(W-im.width)//2; oy=(H-im.height)//2+int(H*(cy-0.5)); img.paste(im,(ox,oy),im); return img
PER=0.45
n=round(total*60)
for i in range(n):
  t=i/60; dst=f'{out}/f{i:04d}.png'
  if os.path.exists(dst): os.remove(dst)
  if t<c1:
    ph=(t%PER)/PER; k=math.exp(-ph*5.5); key=('Q',round(1.0+0.075*k,3)); args=(Q,1.0+0.075*k,0.47)
  elif t>=land-0.2:
    u=t-(land-0.2)
    if u<0.2: k=(u/0.2)**2; sc=1.6-0.6*k; al=min(1,0.3+k*1.0); dy=0
    elif u<0.4: v=(u-0.2)/0.2; sc=1.0-0.06*math.sin(math.pi*v); al=1; dy=0
    else: sc=1.0; al=1; dy=0
    key=('b',round(sc,4),round(al,3)); args=(B,sc,0.42,al)
  else:
    key='e'; args=None
  if key not in cache:
    (place(*args) if args else empty).save(dst); cache[key]=dst
  else: os.link(cache[key],dst)
print('ok',n,len(cache))
