# Essai B [V3] : la V1 (11 s, batterie à 2 % au lieu de 12 %), puis batterie à 1 %, « Juste deux minutes. », écran noir ; usage : filmB2.py <1re image de la suite> [images de contrôle]
import subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; R='/root/w/n28/'; GP='/root/w/n26/gp/r3/f_%04d.jpg'; F='/tmp/fnt/inter600.ttf'; ft=lambda s:ImageFont.truetype(F,s)
S0=int(sys.argv[1]); N1=660; OFF_=864; N=984; want=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
V1='/root/monteur/out/reel_essaionglet_b1_q.mp4'; LUT='lut3d=/root/w/n24/neige.cube:interp=tetrahedral'
ease=lambda u:(lambda x:x*x*(3-2*x))(max(0,min(1,u)))
def layer(draw,blur=9):
  o=Image.new('RGBA',(W,H),(0,0,0,0)); s=o.copy(); draw(ImageDraw.Draw(s),ImageDraw.Draw(o)); return Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)),o)
def cap(t,y=1411,f=54):
  L=t.split('\n'); y0=y-len(L)*33
  def d(a,b):
    for i,l in enumerate(L):
      x=(W-b.textlength(l,font=ft(f)))/2; a.text((x,y0+i*70+2),l,font=ft(f),fill=(0,0,0,255),stroke_width=6,stroke_fill=(0,0,0,255)); b.text((x,y0+i*70),l,font=ft(f),fill=(255,255,255,255),stroke_width=2,stroke_fill=(20,20,34,230))
  return layer(d)
c1=cap("Juste deux minutes."); c2=cap("J’aurais dû fermer\nles onglets avant.",y=1180)
# avis de batterie (dessin neutre, aucune marque)
PW,PH=760,400; pop=Image.new('RGBA',(PW,PH),(0,0,0,0)); d=ImageDraw.Draw(pop); d.rounded_rectangle((0,0,PW-1,PH-1),52,fill=(40,40,50,250))
for t,s,y,c in (("Batterie faible",58,54,(255,255,255)),("Il reste 1 %.",46,146,(214,214,224))): d.text(((PW-d.textlength(t,font=ft(s)))/2,y),t,font=ft(s),fill=c)
d.line([(0,262),(PW,262)],fill=(84,84,98),width=3); d.text(((PW-d.textlength("OK",font=ft(56)))/2,296),"OK",font=ft(56),fill=(122,176,255))
def black(n):
  im=Image.new('RGB',(W,H),(0,0,0)); t=(n-OFF_)/60
  if t>.45:
    d=ImageDraw.Draw(im); x,y=W//2-120,800; on=int((t-.45)/.42)%2==0 or t>1.3
    d.rounded_rectangle((x,y,x+220,y+110),26,outline=(150,150,160),width=8); d.rounded_rectangle((x+230,y+36,x+244,y+74),6,fill=(150,150,160))
    if on: d.rounded_rectangle((x+20,y+20,x+42,y+90),6,fill=(255,70,70))
  if t>.6: im.paste(c2,(0,0),c2)
  return im
def frame(n,g):
  t=n/60; p=ease((t-11.0)/.16)*(1-ease((t-12.62)/.14))
  if p>0:
    g=Image.blend(g,Image.new('RGB',(W,H),(0,0,0)),.45*p); s=.88+.12*p; q=pop.resize((int(PW*s),int(PH*s)),Image.LANCZOS); q.putalpha(q.getchannel('A').point(lambda v:int(v*p))); x,y=(W-q.width)//2,(H-q.height)//2-120; g.paste(q,(x,y),q)
    if 12.2<t<12.68: # le doigt
      dn=t>12.46; r=62 if dn else 72; o=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(o); cx,cy=W//2,H//2-120+131; dd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(255,255,255,70 if dn else 30),outline=(255,255,255,235),width=6); g.paste(o,(0,0),o)
  if 12.8<=t<OFF_/60: g.paste(c1,(0,0),c1)
  return g
# batterie de la barre du navigateur : 2 % (même mouvement que la barre de la V1, filmB.py)
f32=ft(32); wt=ImageDraw.Draw(pop).textlength; BX=(852,20,946,64)
def bat(n,im):
  t=n/60; b=ease((t-2.6)/.45)*(1-ease((t-9.15)/.45)); z=ease((t-5.35)/.6)*(1-ease((t-9.0)/.5))
  if b<=0 or z>.18: return im
  p=Image.new('RGB',(BX[2]-BX[0],BX[3]-BX[1]),(30,30,38)); ImageDraw.Draw(p).text((862+wt("12 %",font=f32)-wt("2 %",font=f32)-BX[0],24-BX[1]),"2 %",font=f32,fill=(240,240,245))
  s=1+(461/W-1)*z; y0=int(((H-469/(461/W))*.42)*z); y=BX[1]+int(-208*(1-b))
  cut=max(0,y0-y) if z>0 else 0
  if cut>=p.height: return im
  p=p.crop((0,cut,p.width,p.height)); y+=cut
  p=p.resize((max(1,round(p.width*s)),max(1,round(p.height*s))),Image.LANCZOS); im.paste(p,(round(572*z+BX[0]*s),round(922*z+(y-y0)*s)))
  return im
rd=lambda a:subprocess.Popen(['ffmpeg','-v','error']+a+['-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
from PIL import ImageChops
MK=Image.new('L',(W,H),0); ImageDraw.Draw(MK).rectangle((0,0,860,690),fill=255); ImageDraw.Draw(MK).rectangle((0,130,W,690),fill=255); MK=MK.filter(ImageFilter.GaussianBlur(24))
def raccord(n,g,last):  # les feux d'artifice de la V1 s'éteignent en 16 images au lieu de disparaître d'un coup
  k=1-(n-N1+1)/17
  if k<=0: return g
  return Image.composite(ImageChops.lighter(g,last.point(lambda v:int(v*k))),g,MK)
raw2=lambda b:Image.frombytes('RGB',(W,H),b)
if want:
  for n in want:
    if n<N1: bat(n,raw2(rd(['-i',V1,'-vf',f'select=eq(n\\,{n})','-vsync','0','-frames:v','1']).stdout.read())).crop((540,0,1080,400)).save(R+f'kb_{n:04d}.png'); continue
    im=black(n) if n>=OFF_ else frame(n,raw2(rd(['-i',GP%(S0+n-N1),'-vf',f'scale={W}:{H},'+LUT]).stdout.read())); im.resize((360,640)).save(R+f'kb_{n:04d}.jpg')
else:
  out='/root/monteur/out/reel_essaionglet_b3_q.mp4'
  P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i',R+'aB2.wav','-t',f'{N/60:.4f}','-c:v','libx264','-preset','medium','-crf','17','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
  G=rd(['-i',V1,'-frames:v',str(N1)])
  for n in range(N1): b=G.stdout.read(W*H*3); P.stdin.write(bat(n,raw2(b)).tobytes() if 150<n<370 or 535<n<580 else b)
  last=raw2(b)
  G=rd(['-framerate','60','-start_number',str(S0),'-i',GP,'-frames:v',str(OFF_-N1),'-vf',f'scale={W}:{H},'+LUT])
  G0=rd(['-framerate','60','-start_number',str(S0),'-i',GP,'-frames:v',str(OFF_-N1),'-vf',f'scale={W}:{H}'])
  # sous l'avis de batterie, la neige repasse au violet du jeu (sans filtre) : l'Esplanade reste une vraie nuit
  mel=lambda n,a,b:Image.blend(a,b,ease((n-664)/26))
  for n in range(N1,OFF_): P.stdin.write(frame(n,raccord(n,mel(n,raw2(G.stdout.read(W*H*3)),raw2(G0.stdout.read(W*H*3))),last)).tobytes())
  for n in range(OFF_,N): P.stdin.write(black(n).tobytes())
  P.stdin.close(); P.wait(); print(out,round(N/60,2))
