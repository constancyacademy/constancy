# avis_note_b1 : surimpressions 60 i/s (accroche géante, carte de la note CrazyGames, compteur de joueurs)
import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; total=float(sys.argv[2]); os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'; FG6='/tmp/fnt/ebg600.ttf'; FI='/tmp/fnt/inter600.ttf'
PINK=(255,63,164,255); WHITE=(255,255,255,255); GOLD=(201,185,138,255); NB=' '
NOTE='8,8'; VOTES=66; JOUEURS=2600
def shadow_text(im,items):
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh)
  for t,fo,x,y,c,sw in items: ds.text((x+3,y+7),t,font=fo,fill=(0,0,0,230))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(7))); d=ImageDraw.Draw(im)
  for t,fo,x,y,c,sw in items: d.text((x,y),t,font=fo,fill=c,stroke_width=sw,stroke_fill=(15,10,25,255))
  return im
def hook():
  im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
  f1=ImageFont.truetype(FG,92); f2=ImageFont.truetype(FG,260)
  t1='Ce jeu gratuit a'; t2=NOTE+'/10.'
  b1=d.textbbox((0,0),t1,font=f1); b2=d.textbbox((0,0),t2,font=f2)
  w2=b2[2]-b2[0]; assert w2<1020,w2
  cy=int(H*0.18); h1=b1[3]-b1[1]; h2=b2[3]-b2[1]; gap=34; tot=h1+gap+h2; y0=cy-tot//2
  x1=(W-(b1[2]-b1[0]))//2-b1[0]; x2=(W-w2)//2-b2[0]
  pl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((min(x2+b2[0],x1+b1[0])-46,y0-30,max(x2+b2[2],x1+b1[2])+46,y0+tot+40),radius=40,fill=(10,8,16,150))
  im=Image.alpha_composite(im,pl.filter(ImageFilter.GaussianBlur(2)))
  return shadow_text(im,[(t1,f1,x1,y0-b1[1],WHITE,2),(t2,f2,x2,y0+h1+gap-b2[1],PINK,3)])
def card(k):
  im=Image.new('RGBA',(W,H),(0,0,0,0))
  cw,ch=880,590; x0=(W-cw)//2; cy=int(H*0.255); y0=cy-ch//2
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+12,x0+cw,y0+ch+12),radius=44,fill=(0,0,0,150))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(16))); d=ImageDraw.Draw(im)
  d.rounded_rectangle((x0,y0,x0+cw,y0+ch),radius=44,fill=(12,10,16,232),outline=(255,63,164,255),width=5)
  fl=ImageFont.truetype(FI,40); fb=ImageFont.truetype(FG,210); fs=ImageFont.truetype(FG,104); fv=ImageFont.truetype(FG6,64); fsrc=ImageFont.truetype(FI,34)
  def ct(t,f,y,c):
    b=d.textbbox((0,0),t,font=f); d.text(((W-(b[2]-b[0]))//2-b[0],y-b[1]),t,font=f,fill=c); return b[3]-b[1]
  ct('NOTE DES JOUEURS',fl,y0+44,GOLD)
  # 8,8 (rose) + /10 (blanc) sur la même ligne de base
  b1=d.textbbox((0,0),NOTE,font=fb,anchor='ls'); b2=d.textbbox((0,0),'/10',font=fs,anchor='ls')
  tw=(b1[2]-b1[0])+14+(b2[2]-b2[0]); xb=(W-tw)//2; base=y0+300
  d.text((xb-b1[0],base),NOTE,font=fb,fill=PINK,anchor='ls'); d.text((xb+(b1[2]-b1[0])+14-b2[0],base),'/10',font=fs,fill=WHITE,anchor='ls')
  bx0=x0+120; bx1=x0+cw-120; by=y0+362
  d.rounded_rectangle((bx0,by,bx1,by+24),radius=12,fill=(255,255,255,46))
  fx=bx0+(bx1-bx0)*0.88*k
  if fx>bx0+24: d.rounded_rectangle((bx0,by,int(fx),by+24),radius=12,fill=PINK)
  ct(str(VOTES)+NB+'votes',fv,y0+424,WHITE)
  ct('CrazyGames · relevé le 3/12',fsrc,y0+516,(190,180,200,255))
  return im
def fmt(v): return ('{:,}'.format(v)).replace(',',NB)
def counter(v):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
  lines=[('+'+fmt(v)+NB+'joueurs',140,PINK if v==JOUEURS else WHITE,FG),('ont déjà joué.',84,WHITE,FG)]
  fs=[ImageFont.truetype(f,s) for (t,s,c,f) in lines]; hs=[int(s*1.12) for (t,s,c,f) in lines]
  y0=int(H*0.135)-sum(hs)//2; items=[]; y=y0
  for (t,s,c,f),fo,h in zip(lines,fs,hs):
    tw=d.textlength(t,font=fo); assert tw<=1000; items.append((t,fo,(W-tw)/2,y,c,2)); y+=h
  bx0=min(x for _,_,x,_,_,_ in items)-44; bx1=max(x+d.textlength(t,font=fo) for t,fo,x,_,_,_ in items)+44
  pl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((bx0,y0-22,bx1,y+18),radius=34,fill=(10,8,16,165))
  im=Image.alpha_composite(im,pl)
  return shadow_text(im,items)
C1,C2,C3=1.8,3.6,5.4
def state(t):
  if t<C1 or t>=total-0.2: return ('h',hook)
  if t<C2:
    k=min(1,(t-C1)/0.5); k=1-(1-k)**3; q=round(k*30); return ('c%d'%q,lambda q=q: card(q/30))
  if t<C3:
    k=min(1,(t-C2)/1.0); k=1-(1-k)**3; v=int(round(JOUEURS*k/10))*10; return ('j%d'%v,lambda v=v: counter(v))
  return ('n',lambda: Image.new('RGBA',(W,H),(0,0,0,0)))
n=round(total*60); cache={}
for i in range(n):
  t=(i+0.5)/60; key,fn=state(t)
  if key not in cache:
    p=f'{out}/k{len(cache)}.png'; fn().save(p); cache[key]=p
  dst=f'{out}/f{i:04d}.png'
  if os.path.exists(dst): os.remove(dst)
  os.link(cache[key],dst)
print('frames',n,'states',len(cache))
