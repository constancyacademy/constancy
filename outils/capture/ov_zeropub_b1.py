# Surimpressions zeropub_b1 : compteur 4 000 -> 4 200 + « Zéro pub. » (0-A1), accroche pour la boucle à la fin
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; total=float(sys.argv[2]); A1=float(sys.argv[3]); os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'
PINK=(255,63,164,255); WHITE=(255,255,255,255); NB=' '
def block(lines,cy):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
  fs=[ImageFont.truetype(FG,s) for (t,s,c) in lines]; hs=[int(s*1.1) for (t,s,c) in lines]
  y0=int(H*cy)-sum(hs)//2; items=[]; y=y0
  for (t,s,c),fo,h in zip(lines,fs,hs):
    tw=d.textlength(t,font=fo); assert tw<=1000,(t,tw); items.append((t,fo,(W-tw)/2,y,c)); y+=h
  bx0=min(x for _,_,x,_,_ in items)-44; bx1=max(x+d.textlength(t,font=fo) for t,fo,x,_,_ in items)+44
  pl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((bx0,y0-22,bx1,y+18),radius=34,fill=(10,8,16,165)); im=Image.alpha_composite(im,pl)
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh)
  for t,fo,x,yy,c in items: ds.text((x+3,yy+6),t,font=fo,fill=(0,0,0,220))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(6))); d=ImageDraw.Draw(im)
  for t,fo,x,yy,c in items: d.text((x,yy),t,font=fo,fill=c,stroke_width=2,stroke_fill=(15,10,25,255))
  return im
def fmt(v): return ('{:,}'.format(v)).replace(',',NB)
def acc(v): return [(fmt(v),190,PINK if v==4200 else WHITE),('joueurs.',96,WHITE),('Zéro pub.',112,WHITE)]
def state(t):
  if t<A1:
    k=min(1,t/1.0); k=1-(1-k)**3; v=4000+int(round(200*k)); return ('a%d'%v,acc(v),0.2)
  if t>=total-0.15: return ('a4000',acc(4000),0.2)
  return ('none',None,0)
n=round(total*60); cache={}
for i in range(n):
  key,st,cy=state(i/60)
  if key not in cache:
    p=f'{out}/k{len(cache)}.png'; (block(st,cy) if st else Image.new('RGBA',(W,H),(0,0,0,0))).save(p); cache[key]=p
  dst=f'{out}/f{i:04d}.png'
  if os.path.exists(dst): os.remove(dst)
  os.link(cache[key],dst)
print('frames',n,'states',len(cache))
