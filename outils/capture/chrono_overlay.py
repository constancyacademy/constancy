# chrono.py <dossier> <durée totale s> <segments "t0:t1:depart_s;..."> [cy]
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
d,T,segs=sys.argv[1],float(sys.argv[2]),sys.argv[3]; cy=float(sys.argv[4]) if len(sys.argv)>4 else 0.30
os.makedirs(d,exist_ok=True); W,H=1080,1920
S=[tuple(map(float,x.split(':'))) for x in segs.split(';')]
f=ImageFont.truetype('/tmp/fnt/inter600.ttf',88)
blank=Image.new('RGBA',(W,H),(0,0,0,0))
cache={}
n=int(round(T*60))
for i in range(n):
  t=i/60; txt=None
  for a,b,s0 in S:
    if a<=t<b: v=max(0,s0-(t-a)); txt="%d:%05.2f"%(int(v//60),v%60); break
  p=f"{d}/f{i:04d}.png"
  if txt is None: blank.save(p); continue
  im=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(im)
  # largeur fixe (chiffres tabulaires approchés)
  wbox=440; hbox=128; x0=(W-wbox)//2; y0=int(H*cy)-hbox//2
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+8,x0+wbox,y0+hbox+8),radius=40,fill=(0,0,0,110))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(12))); dr=ImageDraw.Draw(im)
  dr.rounded_rectangle((x0,y0,x0+wbox,y0+hbox),radius=40,fill=(12,10,16,215),outline=(255,63,164,255),width=5)
  # dessin caractère par caractère, chasse fixe pour les chiffres
  cw=58; tw=sum(cw if ch.isdigit() else 26 for ch in txt); x=(W-tw)//2; 
  for ch in txt:
    w_=cw if ch.isdigit() else 26
    dr.text((x+w_//2, y0+hbox//2+32), ch, font=f, fill=(255,255,255,255), anchor='ms'); x+=w_
  im.save(p)
print(d,n)
