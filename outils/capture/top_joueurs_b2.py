# Compteur pour joueurs_b2 : « +0 → +2 400 joueurs » en 1,2 s dès l'image 1, puis les plateformes, fin de boucle sur « +2 400 »
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; total=float(sys.argv[2]); N=int(sys.argv[3]); os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'; FG6='/tmp/fnt/ebg600.ttf'
PINK=(255,63,164,255); WHITE=(255,255,255,255); NB=' '
CY=0.135
def frame(lines):
  im=Image.new('RGBA',(W,H),(0,0,0,0))
  if not lines: return im
  d=ImageDraw.Draw(im)
  fs=[ImageFont.truetype(f,s) for (t,s,c,f) in lines]
  hs=[int(s*1.12) for (t,s,c,f) in lines]
  y0=int(H*CY)-sum(hs)//2
  items=[]; y=y0
  for (t,s,c,f),fo,h in zip(lines,fs,hs):
    tw=d.textlength(t,font=fo); assert tw<=1000,(t,tw); items.append((t,fo,(W-tw)/2,y,c)); y+=h
  bx0=min(x for _,_,x,_,_ in items)-44; bx1=max(x+d.textlength(t,font=fo) for t,fo,x,_,_ in items)+44
  pl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((bx0,y0-22,bx1,y+18),radius=34,fill=(10,8,16,165))
  im=Image.alpha_composite(im,pl)
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh)
  for t,fo,x,yy,c in items: ds.text((x+3,yy+6),t,font=fo,fill=(0,0,0,220))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(6))); d=ImageDraw.Draw(im)
  for t,fo,x,yy,c in items: d.text((x,yy),t,font=fo,fill=c,stroke_width=2,stroke_fill=(15,10,25,255))
  return im
SUB='Et toi'+NB+'?'
def fmt(v): return ('{:,}'.format(v)).replace(',',NB)
def L1(v,c): return [('+'+fmt(v)+NB+'joueurs',140,c,FG),(SUB,84,WHITE,FG)]
def state(t):
  if t<1.2:
    k=t/1.2; k=1-(1-k)**3; v=int(round(N*k)); return ('c%d'%v,L1(v,PINK if v==N else WHITE))
  if t<3.1: return ('h',L1(N,PINK))
  if t<4.6: return ('p',[('Ils jouent déjà sur',76,WHITE,FG),('CrazyGames · Y8 · itch.io.',62,PINK,FG)])
  if t<total-0.15: return ('none',None)
  return ('h',L1(N,PINK))
n=round(total*60); cache={}
for i in range(n):
  t=i/60; key,st=state(t)
  if key not in cache:
    p=f'{out}/k{len(cache)}.png'; frame(st).save(p); cache[key]=p
  dst=f'{out}/f{i:04d}.png'
  if os.path.exists(dst): os.remove(dst)
  os.link(cache[key],dst)
print('frames',n,'states',len(cache))
