# Surimpression du bandeau de mission du jeu (livraison express) + réussite, 60 i/s, PNG RGBA 1080x1920
# usage : python3 ov_chrono.py <dossier> <durée> <json segments chrono> <t_reussite>
import sys,os,math,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
d=sys.argv[1]; D=float(sys.argv[2]); SEG=json.loads(sys.argv[3]); TS=float(sys.argv[4]); TE=float(sys.argv[5]); os.makedirs(d,exist_ok=True)
W,H=1080,1920; CY=float(os.environ.get("CY","0.255"))
AN='/root/fnt/package/files/anton-latin-400-normal.woff'
fK=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',38)
fT=ImageFont.truetype(AN,124)
fS1=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',112)
fS2=ImageFont.truetype(AN,150)
emo=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
ei=Image.new('RGBA',(140,140),(0,0,0,0)); ImageDraw.Draw(ei).text((70,70),"⏱",font=emo,embedded_color=True,anchor='mm'); ei=ei.crop(ei.getbbox()).resize((104,104),Image.LANCZOS)
RED=(255,45,85,255); CASH=(126,224,138,255)
def spaced(dr,x,y,txt,font,fill,sp):
  ws=[dr.textlength(c,font=font) for c in txt]; tw=sum(ws)+sp*(len(txt)-1); x0=x-tw/2
  for c,w in zip(txt,ws): dr.text((x0,y),c,font=font,fill=fill,anchor='ls'); x0+=w+sp
def chrono_val(t):
  for a,b,v0 in SEG:
    if a<=t<b: return v0-(t-a)
  return None
cache={}
def hud(n,alpha=1.0,sc=1.0):
  key=(n,round(alpha,2),round(sc,3))
  if key in cache: return cache[key]
  L=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
  yk=int(H*CY)-78; spaced(dr,W/2,yk+2,"MISSION · LIVRAISON EXPRESS",fK,(0,0,0,255),7); spaced(dr,W/2,yk,"MISSION · LIVRAISON EXPRESS",fK,RED,7)
  txt="%d s · ×2"%n; tw=dr.textlength(txt,font=fT); gap=22; tot=104+gap+tw; x0=W/2-tot/2; yb=int(H*CY)+62
  dr.text((x0+104+gap,yb+6),txt,font=fT,fill=(0,0,0,255),anchor='ls'); dr.text((x0+104+gap,yb),txt,font=fT,fill=(255,255,255,255),anchor='ls')
  L.alpha_composite(ei,(int(x0),yb-104-8))
  # halo sombre discret derrière le bandeau pour la lisibilité
  bb=L.getbbox(); G=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(G).rounded_rectangle((bb[0]-40,bb[1]-30,bb[2]+40,bb[3]+30),radius=60,fill=(0,0,0,95)); G=G.filter(ImageFilter.GaussianBlur(26))
  G.alpha_composite(L); L=G
  if sc!=1.0:
    cx,cy=W/2,H*CY; L2=L.resize((int(W*sc),int(H*sc)),Image.LANCZOS); L=Image.new('RGBA',(W,H),(0,0,0,0)); L.alpha_composite(L2,(int(cx-cx*sc),int(cy-cy*sc)))
  if alpha<1: a=L.getchannel('A').point(lambda v:int(v*alpha)); L.putalpha(a)
  cache[key]=L; return L
def success(u):
  L=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(L)
  yc=int(H*CY)
  a1=min(1,u/0.15)
  dr.text((W/2,yc-60+5),"Express réussi.",font=fS1,fill=(0,0,0,int(255*a1)),anchor='ms'); dr.text((W/2,yc-60),"Express réussi.",font=fS1,fill=(255,255,255,int(255*a1)),anchor='ms',stroke_width=2,stroke_fill=(0,0,0,int(200*a1)))
  # somme qui tombe avec rebond amorti
  yt=yc+150
  if u<0.26: y=yt-(1-(u/0.26)**2)*520
  else: y=yt-abs(math.sin((u-0.26)*13))*46*math.exp(-(u-0.26)*7)
  lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
  ld.text((W/2+6,int(y)+10),"+1 200 $ · ×2",font=fS2,fill=(0,0,0,170),anchor='ms'); lay=lay.filter(ImageFilter.GaussianBlur(7)); ld=ImageDraw.Draw(lay)
  ld.text((W/2,int(y)),"+1 200 $ · ×2",font=fS2,fill=CASH,anchor='ms',stroke_width=6,stroke_fill=(10,40,18,255))
  G=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(G).rounded_rectangle((80,yc-190,W-80,yc+190),radius=70,fill=(0,0,0,int(90*a1))); G=G.filter(ImageFilter.GaussianBlur(30))
  G.alpha_composite(L); G.alpha_composite(lay); return G
N=int(round(D*60)); blank=Image.new('RGBA',(W,H),(0,0,0,0)); prev=None
for i in range(N):
  t=(i+0.5)/60; p=f"{d}/f{i:04d}.png"
  if TS<=t<TE:
    u=t-TS
    if u<0.12: im=hud(1,alpha=1-u/0.12)
    else:
      im=success(u-0.12)
      if TE-t<0.15:
        a=max(0,(TE-t)/0.15); im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    im.save(p); continue
  v=chrono_val(t)
  if v is None: blank.save(p); continue
  n=max(1,math.ceil(v-1e-9))
  # léger « tic » à chaque changement de seconde (1,06 → 1 en 0,15 s)
  frac=n-v; sc=1.0+0.06*max(0,1-frac/0.15) if frac<0.15 else 1.0
  hud(n,1.0,sc).save(p)
print(N)
