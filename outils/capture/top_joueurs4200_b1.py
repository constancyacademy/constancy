# Surimpressions joueurs4200_b1 : compteur 4 000 -> 4 200 (0-1,5 s), « 4 200 » figé en grand (surprise), accroche en boucle à la fin
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; total=float(sys.argv[2]); A1,d0,d1=[float(v) for v in sys.argv[3].split(',')]; os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'
PINK=(255,63,164,255); WHITE=(255,255,255,255); NB=' '
def block(lines,cy,plate=True):
  im=Image.new('RGBA',(W,H),(0,0,0,0))
  d=ImageDraw.Draw(im); fs=[ImageFont.truetype(FG,s) for (t,s,c) in lines]; hs=[int(s*1.12) for (t,s,c) in lines]
  y0=int(H*cy)-sum(hs)//2; items=[]; y=y0
  for (t,s,c),fo,h in zip(lines,fs,hs):
    tw=d.textlength(t,font=fo); assert tw<=1000,(t,tw); items.append((t,fo,(W-tw)/2,y,c)); y+=h
  if plate:
    bx0=min(x for _,_,x,_,_ in items)-44; bx1=max(x+d.textlength(t,font=fo) for t,fo,x,_,_ in items)+44
    pl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((bx0,y0-22,bx1,y+18),radius=34,fill=(10,8,16,165)); im=Image.alpha_composite(im,pl)
  sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh)
  for t,fo,x,yy,c in items: ds.text((x+3,yy+6),t,font=fo,fill=(0,0,0,220))
  im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(6))); d=ImageDraw.Draw(im)
  for t,fo,x,yy,c in items: d.text((x,yy),t,font=fo,fill=c,stroke_width=2,stroke_fill=(15,10,25,255))
  return im
def fmt(v): return ('{:,}'.format(v)).replace(',',NB)
def acc(v,c): return [('Ils sont',78,WHITE),(fmt(v),150,c),('dans cette ville.',78,WHITE),('Et toi'+NB+'?',78,WHITE)]
def state(t):
  if t<A1:
    k=min(1,t/1.05); k=1-(1-k)**3; v=4000+int(round(200*k)); return ('a%d'%v,acc(v,PINK if v==4200 else WHITE),0.15,True)
  if d0<=t<d1: return ('big',[(fmt(4200),230,PINK),('joueurs.',96,WHITE)],0.40,True)
  if t>=total-0.15: return ('a4000',acc(4000,WHITE),0.15,True)
  return ('none',None,0,False)
n=round(total*60); cache={}
for i in range(n):
  key,st,cy,pl=state(i/60)
  if key not in cache:
    p=f'{out}/k{len(cache)}.png'; (block(st,cy,pl) if st else Image.new('RGBA',(W,H),(0,0,0,0))).save(p); cache[key]=p
  dst=f'{out}/f{i:04d}.png'
  if os.path.exists(dst): os.remove(dst)
  os.link(cache[key],dst)
print('frames',n,'states',len(cache))
