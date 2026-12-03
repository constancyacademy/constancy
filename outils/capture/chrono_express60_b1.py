# chrono + « ×2 » qui tombe, 60 i/s, PNG RGBA 1080x1920
import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
d=sys.argv[1]; T=float(sys.argv[2]); os.makedirs(d,exist_ok=True); W,H=1080,1920
B=0.414; c1=1.65; c2=2.9; c3=4.15; STOP=float(sys.argv[3]); END=float(sys.argv[4]); TAIL=float(sys.argv[5])
CY=0.305
f=ImageFont.truetype('/tmp/fnt/inter600.ttf',114); fx=ImageFont.truetype('/tmp/fnt/inter600.ttf',190)
PINK=(255,63,164,255)
def val(t):
  if t<c1: return 59.84-t
  if t<c2: return 41.30-(t-c1)
  if t<STOP: return 19.40-(t-c2)
  if t<END: return 19.40-(STOP-c2)
  if t>=TAIL: return 60.0-(t-TAIL)
  return None
blank=Image.new('RGBA',(W,H),(0,0,0,0)); n=int(round(T*60))
wbox=580; hbox=164; x0=(W-wbox)//2; y0=int(H*CY)-hbox//2
sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+8,x0+wbox,y0+hbox+8),radius=42,fill=(0,0,0,120)); sh=sh.filter(ImageFilter.GaussianBlur(12))
for i in range(n):
  t=(i+0.5)/60; v=val(t); p=f"{d}/f{i:04d}.png"
  if v is None: blank.save(p); continue
  im=sh.copy(); dr=ImageDraw.Draw(im)
  done=STOP<=t<END
  fill=(255,63,164,235) if done else (12,10,16,215)
  dr.rounded_rectangle((x0,y0,x0+wbox,y0+hbox),radius=42,fill=fill,outline=(255,255,255,255) if done else PINK,width=5)
  txt="%d:%05.2f"%(int(v//60),v%60); col=(255,255,255,255) if (done or v>=20) else (255,120,190,255)
  cw=74; tw=sum(cw if ch.isdigit() else 34 for ch in txt); x=(W-tw)//2
  for ch in txt:
    w_=cw if ch.isdigit() else 34
    dr.text((x+w_//2,y0+hbox//2+42),ch,font=f,fill=col,anchor='ms'); x+=w_
  if done:
    u=t-STOP
    # chute avec rebond : arrive en 0,28 s, rebond amorti
    yt=y0+hbox+150
    if u<0.28: y=yt-(1-(u/0.28)**2)*700
    else: y=yt-abs(math.sin((u-0.28)*14))*60*math.exp(-(u-0.28)*7)
    sc=1.0 if u>0.28 else 1.0
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    ld.text((W//2+8,int(y)+10),"×2",font=fx,fill=(0,0,0,150),anchor='mm')
    lay=lay.filter(ImageFilter.GaussianBlur(6)); ld=ImageDraw.Draw(lay)
    ld.text((W//2,int(y)),"×2",font=fx,fill=(255,214,90,255),anchor='mm',stroke_width=8,stroke_fill=PINK)
    im=Image.alpha_composite(im,lay)
  im.save(p)
print(n)
