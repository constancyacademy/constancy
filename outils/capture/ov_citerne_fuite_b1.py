# Surimpressions citerne_fuite_b1 : la barre du jeu « ARRÊTE LA CITERNE » (mêmes couleurs que #ctBar) et « +1 200 $ » en gros
import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; total=float(sys.argv[2]); tstop=float(sys.argv[3]); tend=float(sys.argv[4]); os.makedirs(out,exist_ok=True)
# fill : liste de points (t, remplissage 0-1, secondes affichées)
KEY=[tuple(map(float,p.split(':'))) for p in sys.argv[5].split(',')]
W,H=1080,1920; S=2.77
FI='/tmp/fnt/inter600.ttf'; FG='/tmp/fnt/ebg700.ttf'
def interp(t):
  for (a,fa,sa),(b,fb,sb) in zip(KEY,KEY[1:]):
    if a<=t<=b:
      k=(t-a)/(b-a) if b>a else 0; return fa+(fb-fa)*k, sa+(sb-sa)*k
  return KEY[-1][1],KEY[-1][2]
fo=ImageFont.truetype(FI,int(12*S))
def bar(fill,sec):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
  bw=int(280*S); x0=(W-bw)//2; y0=int(H*0.31); ph=int(8*S); pw=int(12*S)
  bh=ph*2+int(15*S)+int(5*S)+int(7*S)
  d.rounded_rectangle((x0,y0,x0+bw,y0+bh),radius=int(14*S),fill=(14,10,24,209),outline=(255,138,61,153),width=max(2,int(1*S)))
  ty=y0+ph; d.text((x0+pw,ty),'ARRÊTE LA CITERNE',font=fo,fill=(255,255,255,255))
  s='%d s'%sec; tw=d.textlength(s,font=fo); d.text((x0+bw-pw-tw,ty),s,font=fo,fill=(255,255,255,255))
  by=ty+int(15*S)+int(5*S); bx0=x0+pw; bx1=x0+bw-pw; bhh=int(7*S)
  d.rounded_rectangle((bx0,by,bx1,by+bhh),radius=int(5*S),fill=(255,255,255,38))
  fw=int((bx1-bx0)*max(0,min(1,fill)))
  if fw>2:
    g=Image.new('RGBA',(fw,bhh)); gd=ImageDraw.Draw(g)
    for x in range(fw):
      k=x/max(1,(bx1-bx0)); c=(int(255),int(138+(63-138)*k),int(61+(164-61)*k),255); gd.line([(x,0),(x,bhh)],fill=c)
    m=Image.new('L',(fw,bhh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,fw-1,bhh-1),radius=int(5*S),fill=255)
    im.paste(g,(bx0,by),m)
  return im
def cash(k):
  # « +1 200 $ » qui tombe et s'écrase (échelle 1,35 -> 1 en 0,12 s), espaces resserrés
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sz=int(210*(1+0.35*max(0,1-k/0.12)))
  f=ImageFont.truetype(FG,sz); d=ImageDraw.Draw(im); parts=['+1','200','$']; gap=int(sz*0.2)
  ws=[d.textlength(p,font=f) for p in parts]; tw=sum(ws)+gap*2
  x=(W-tw)/2; y=H*0.28-sz*0.55; pos=[]
  for p,w in zip(parts,ws): pos.append((x,p)); x+=w+gap
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh)
  for xx,p in pos: ds.text((xx+4,y+8),p,font=f,fill=(0,0,0,230))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(9))); d=ImageDraw.Draw(im)
  for xx,p in pos: d.text((xx,y),p,font=f,fill=(255,63,164,255),stroke_width=4,stroke_fill=(20,8,24,255))
  return im
n=round(total*60); cache={}
for i in range(n):
  t=i/60
  if t<tstop:
    fl,sec=interp(t); key=('b',round(fl*200),int(math.ceil(sec)))
    mk=lambda fl=fl,sec=sec: bar(fl,int(math.ceil(sec)))
  elif t<tend:
    k=t-tstop; key=('c',min(8,int(k*60)))
    mk=lambda k=k: cash(k)
  else:
    fl,sec=interp(t); key=('b',round(fl*200),int(math.ceil(sec)))
    mk=lambda fl=fl,sec=sec: bar(fl,int(math.ceil(sec)))
  if key not in cache:
    p=f'{out}/k{len(cache)}.png'; mk().save(p); cache[key]=p
  dst=f'{out}/f{i:04d}.png'
  if os.path.exists(dst): os.remove(dst)
  os.link(cache[key],dst)
print('frames',n,'states',len(cache))
