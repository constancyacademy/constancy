# Surimpression avent_b2 (verdict du 7/12 23h05) : compteur « date · +montant » qui grimpe à chaque coupe, puis « +1 500 $ » et « Le 24 décembre. » qui apparaissent SUR PLACE (zoom 0 → 110 % → 100 % en 0,2 s, au centre du sapin), jamais depuis le haut du cadre.
# L'accroche est dessinée ici (même style que render60_q) pour disparaître en fondu 0,1 s avant l'impact, et revient sur le dernier plan de boucle (même image que l'image 1).
# usage : python3 ov_avent_b2.py <dossier> <durée totale> <cy compteur> <t gros montant> <fin gros montant> <accroche.png> <début boucle>
import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; total=float(sys.argv[2]); CY=float(sys.argv[3]); TB=float(sys.argv[4]); TE=float(sys.argv[5]); HOOK=Image.open(sys.argv[6]).convert('RGBA'); TL=float(sys.argv[7]); os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'; FR='/tmp/fnt/ebg600.ttf'
PINK=(255,63,164,255); GOLD=(255,211,110,255); WHITE=(242,240,236,255)
SEG=[(0.0,1.0167,'1er décembre','+350 $'),(1.0167,2.0333,'6 décembre','+600 $'),(2.0333,3.05,'12 décembre','+900 $'),(3.05,TB,'24 décembre','…')]
def chip(date,amt):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
  f1=ImageFont.truetype(FR,64); f2=ImageFont.truetype(FG,120)
  b1=d.textbbox((0,0),date,font=f1); b2=d.textbbox((0,0),amt,font=f2)
  w=max(b1[2]-b1[0],b2[2]-b2[0])+110; h=(b1[3]-b1[1])+(b2[3]-b2[1])+95
  x0=(W-w)//2; y0=int(H*CY)-h//2
  pl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((x0,y0,x0+w,y0+h),radius=38,fill=(10,8,16,200))
  im=Image.alpha_composite(im,pl); d=ImageDraw.Draw(im)
  d.text(((W-(b1[2]-b1[0]))//2-b1[0],y0+30-b1[1]),date,font=f1,fill=GOLD)
  d.text(((W-(b2[2]-b2[0]))//2-b2[0],y0+30+(b1[3]-b1[1])+30-b2[1]),amt,font=f2,fill=PINK,stroke_width=3,stroke_fill=(20,8,24,255))
  return im
def big():
  im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
  f=ImageFont.truetype(FG,220); t='+1 500 $'; b=d.textbbox((0,0),t,font=f)
  tw,th=b[2]-b[0],b[3]-b[1]; x=(W-tw)//2-b[0]; y=(H-th)//2-b[1]
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((x+5,y+10),t,font=f,fill=(0,0,0,230))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(10)))
  gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).text((x,y),t,font=f,fill=(255,63,164,170))
  im=Image.alpha_composite(im,gl.filter(ImageFilter.GaussianBlur(22)))
  d=ImageDraw.Draw(im); d.text((x,y),t,font=f,fill=PINK,stroke_width=5,stroke_fill=(20,8,24,255))
  f2=ImageFont.truetype(FG,96); s='Le 24 décembre.'; b2=d.textbbox((0,0),s,font=f2)
  w2,h2=b2[2]-b2[0],b2[3]-b2[1]; x2=(W-w2)//2-b2[0]; y2=y+th+95
  pl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((x2+b2[0]-44,y2+b2[1]-30,x2+b2[0]+w2+44,y2+b2[1]+h2+34),radius=34,fill=(10,8,16,215))
  im=Image.alpha_composite(im,pl); d=ImageDraw.Draw(im); d.text((x2,y2),s,font=f2,fill=GOLD,stroke_width=2,stroke_fill=(20,8,24,255))
  return im
C=[chip(s[2],s[3]) for s in SEG]; B=big(); empty=Image.new('RGBA',(W,H),(0,0,0,0)); cache={}
def place(src,sc,dy=0.0,cy=0.5):
  im=src.resize((int(W*sc),int(H*sc)),Image.LANCZOS); img=Image.new('RGBA',(W,H),(0,0,0,0))
  ox=(W-im.width)//2; oy=(H-im.height)//2+int(H*dy)+int((1-sc)*H*(cy-0.5)); img.paste(im,(ox,oy),im); return img
n=round(total*60)
for i in range(n):
  t=i/60; dst=f'{out}/f{i:04d}.png'
  if os.path.exists(dst): os.remove(dst)
  key=None
  for k,(a,b,_,_) in enumerate(SEG):
    if a<=t<b:
      u=t-a; sc=1.0+0.12*math.exp(-u/0.07)*math.cos(u*25) if u<0.3 else 1.0
      key=('c',k,round(sc,3))
      if key not in cache: cache[key]=place(C[k],sc,cy=CY)
  if TB<=t<TE:
    u=t-TB
    if u<0.13: sc=max(0.04,1.10*(u/0.13)**0.8)
    elif u<0.2: v=(u-0.13)/0.07; sc=1.10-0.10*(0.5-0.5*math.cos(math.pi*v))
    else: sc=1.0
    key=('b',round(sc,4))
    if key not in cache: cache[key]=place(B,sc,0.42-0.5)
  ha=0.0
  if t<TB-0.1: ha=1.0
  elif t<TB: ha=math.cos((t-(TB-0.1))/0.1*math.pi/2)**2
  if t>=TL: ha=1.0
  if ha>0:
    base=cache[key] if key is not None else empty
    if isinstance(base,str): base=Image.open(base)
    hk=HOOK if ha>=1 else Image.fromarray(__import__('numpy').concatenate([__import__('numpy').array(HOOK)[:,:,:3],(__import__('numpy').array(HOOK)[:,:,3:]*ha).astype('uint8')],2))
    k2=('h',key,round(ha,3))
    if k2 not in cache: cache[k2]=Image.alpha_composite(base,hk)
    key=k2
  if key is None: key=('e',); cache.setdefault(key,empty)
  if isinstance(cache[key],str): os.link(cache[key],dst)
  else: cache[key].save(dst); cache[key]=dst
print('ok',n)
